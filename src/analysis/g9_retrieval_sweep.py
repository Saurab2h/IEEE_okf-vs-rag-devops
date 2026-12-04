#!/usr/bin/env python3
"""
Gate G9: Retrieval Hyperparameter Sweep on dev_set.json.

Sweeps top_k and evidence_token_budget for retrieval arms (A, A+, B, C, B_plain).
Evaluates using Hit@1, Hit@k, MRR, Passage Recall on the 10 answerable dev items.
Writes best config per arm to configs/g9_tuned.yaml.

SCOPE: dev_set.json ONLY. No test items accessed. All results are exploratory/scaffolding.
"""

import sys
import json
import yaml
import math
import re
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.arms.retriever import (
    CorpusStore, RawChunkVectorRetriever, EnrichedChunkVectorRetriever,
    OKFIndexNavigator, PlainMarkdownNavigator, HybridOKFRetriever
)

# ── Load dev set ──────────────────────────────────────────────────────────────
raw = json.loads((ROOT / "data/benchmark/dev_set.json").read_text())
dev_items = raw if isinstance(raw, list) else raw.get("items", [])
# Only answerable items have gold passages to evaluate against
answerable = [it for it in dev_items if it.get("question_type") == "answerable"]
print(f"Loaded {len(dev_items)} dev items; {len(answerable)} answerable with gold passages.\n")


# ── Retrieval metrics ─────────────────────────────────────────────────────────
def compute_retrieval_metrics(retrieved_ids, gold_ids, k):
    """Compute Hit@1, Hit@k, MRR, Passage Recall for a single item."""
    if not gold_ids:
        return {"hit_at_1": None, "hit_at_k": None, "mrr": None, "recall": None}
    gold_set = set(gold_ids)
    ret = retrieved_ids[:k]

    hit1 = 1.0 if ret and ret[0] in gold_set else 0.0
    hitk = 1.0 if any(r in gold_set for r in ret) else 0.0
    mrr = 0.0
    for rank, r in enumerate(ret, 1):
        if r in gold_set:
            mrr = 1.0 / rank
            break
    recall = len(set(ret) & gold_set) / len(gold_set)
    return {"hit_at_1": hit1, "hit_at_k": hitk, "mrr": mrr, "recall": recall}


def mean_metrics(all_metrics):
    valid = [m for m in all_metrics if m["hit_at_1"] is not None]
    if not valid:
        return {"hit_at_1": 0.0, "hit_at_k": 0.0, "mrr": 0.0, "recall": 0.0}
    return {k: sum(m[k] for m in valid) / len(valid) for k in valid[0]}


# ── Sweep parameters ──────────────────────────────────────────────────────────
TOP_K_GRID = [2, 4, 6, 8]
BUDGET_GRID = [512, 1024, 2048]
THRESHOLD_GRID = [0.0, 0.03, 0.05, 0.08]  # cosine similarity floor

print("Initializing CorpusStore (loads 1,008 chunks)...")
store = CorpusStore.get_instance()
print(f"  Corpus loaded: {store.total_docs} chunks.\n")


# ── ARM A sweep ───────────────────────────────────────────────────────────────
print("=" * 60)
print("ARM A: Vanilla RAG — TF-IDF cosine over raw chunks")
print("=" * 60)

best_a = {"score": -1, "config": {}, "metrics": {}}
arm_a_results = []

for top_k in TOP_K_GRID:
    for budget in BUDGET_GRID:
        for thresh in THRESHOLD_GRID:
            retriever = RawChunkVectorRetriever(corpus_store=store, top_k=top_k)
            retriever.threshold = thresh  # will be used below dynamically

            item_metrics = []
            for it in answerable:
                q = it["question_text"]
                gold = it.get("source_passage_ids", [])

                # Apply threshold manually since retriever is already built
                q_vec = store.compute_tfidf_vector(q)
                scored = []
                for ch, vec in retriever.chunk_vectors:
                    from src.arms.retriever import cosine_similarity
                    score = cosine_similarity(q_vec, vec)
                    if score > thresh:
                        scored.append((score, ch))
                scored.sort(key=lambda x: x[0], reverse=True)
                top_chunks = scored[:top_k]

                cited = []
                total_toks = 0
                for sc, ch in top_chunks:
                    cid = ch.get("chunk_id", ch.get("id"))
                    text = ch.get("text", "")
                    toks = int(len(text.split()) * 1.3)
                    if total_toks + toks > budget and cited:
                        break
                    cited.append(cid)
                    total_toks += toks

                m = compute_retrieval_metrics(cited, gold, top_k)
                item_metrics.append(m)

            agg = mean_metrics(item_metrics)
            composite = agg["hit_at_k"] + agg["mrr"] + agg["recall"]
            arm_a_results.append({"top_k": top_k, "budget": budget, "threshold": thresh, **agg, "composite": composite})

            if composite > best_a["score"]:
                best_a = {"score": composite, "config": {"top_k": top_k, "budget": budget, "threshold": thresh}, "metrics": agg}

arm_a_results.sort(key=lambda x: x["composite"], reverse=True)
print(f"  Best config: top_k={best_a['config']['top_k']}, budget={best_a['config']['budget']}, threshold={best_a['config']['threshold']}")
print(f"  Metrics: Hit@1={best_a['metrics']['hit_at_1']:.3f} Hit@k={best_a['metrics']['hit_at_k']:.3f} MRR={best_a['metrics']['mrr']:.3f} Recall={best_a['metrics']['recall']:.3f}")
print(f"  Top-5 configs:")
for r in arm_a_results[:5]:
    print(f"    top_k={r['top_k']} budget={r['budget']} thresh={r['threshold']}: hit@k={r['hit_at_k']:.3f} mrr={r['mrr']:.3f} recall={r['recall']:.3f}")


# ── ARM A+ sweep ──────────────────────────────────────────────────────────────
print(f"\n{'='*60}")
print("ARM A+: Enriched RAG — TF-IDF over title+summary+keyphrase enriched chunks")
print("=" * 60)

best_aplus = {"score": -1, "config": {}, "metrics": {}}
arm_aplus_results = []

for top_k in TOP_K_GRID:
    for budget in BUDGET_GRID:
        for thresh in THRESHOLD_GRID:
            retriever_ap = EnrichedChunkVectorRetriever(corpus_store=store, top_k=top_k)
            item_metrics = []
            for it in answerable:
                q = it["question_text"]
                gold = it.get("source_passage_ids", [])

                from src.arms.retriever import cosine_similarity
                q_vec = store.compute_tfidf_vector(q)
                scored = []
                for ch, vec, enriched_text in retriever_ap.enriched_vectors:
                    score = cosine_similarity(q_vec, vec)
                    if score > thresh:
                        scored.append((score, ch, enriched_text))
                scored.sort(key=lambda x: x[0], reverse=True)
                top_chunks = scored[:top_k]

                cited = []
                total_toks = 0
                for sc, ch, enr in top_chunks:
                    cid = ch.get("chunk_id", ch.get("id"))
                    toks = int(len(enr.split()) * 1.3)
                    if total_toks + toks > budget and cited:
                        break
                    cited.append(cid)
                    total_toks += toks

                m = compute_retrieval_metrics(cited, gold, top_k)
                item_metrics.append(m)

            agg = mean_metrics(item_metrics)
            composite = agg["hit_at_k"] + agg["mrr"] + agg["recall"]
            arm_aplus_results.append({"top_k": top_k, "budget": budget, "threshold": thresh, **agg, "composite": composite})
            if composite > best_aplus["score"]:
                best_aplus = {"score": composite, "config": {"top_k": top_k, "budget": budget, "threshold": thresh}, "metrics": agg}

arm_aplus_results.sort(key=lambda x: x["composite"], reverse=True)
print(f"  Best config: top_k={best_aplus['config']['top_k']}, budget={best_aplus['config']['budget']}, threshold={best_aplus['config']['threshold']}")
print(f"  Metrics: Hit@1={best_aplus['metrics']['hit_at_1']:.3f} Hit@k={best_aplus['metrics']['hit_at_k']:.3f} MRR={best_aplus['metrics']['mrr']:.3f} Recall={best_aplus['metrics']['recall']:.3f}")
print(f"  Top-5 configs:")
for r in arm_aplus_results[:5]:
    print(f"    top_k={r['top_k']} budget={r['budget']} thresh={r['threshold']}: hit@k={r['hit_at_k']:.3f} mrr={r['mrr']:.3f} recall={r['recall']:.3f}")


# ── ARM C sweep ───────────────────────────────────────────────────────────────
print(f"\n{'='*60}")
print("ARM C: Hybrid OKF — vector retrieval over compiled OKF concept files")
print("=" * 60)

best_c = {"score": -1, "config": {}, "metrics": {}}
arm_c_results = []

retriever_c = HybridOKFRetriever(bundle_dir=str(ROOT / "data/okf_bundle"), corpus_store=store, top_k=8)

for top_k in TOP_K_GRID:
    for budget in BUDGET_GRID:
        for thresh in THRESHOLD_GRID:
            item_metrics = []
            for it in answerable:
                q = it["question_text"]
                gold = it.get("source_passage_ids", [])

                from src.arms.retriever import cosine_similarity
                q_vec = store.compute_tfidf_vector(q)
                scored = []
                for cid, body, vec, chunks in retriever_c.concept_vectors:
                    score = cosine_similarity(q_vec, vec)
                    if score > thresh:
                        scored.append((score, cid, body, chunks))
                scored.sort(key=lambda x: x[0], reverse=True)
                top_concepts = scored[:top_k]

                cited = []
                total_toks = 0
                for sc, cid, body, chunks in top_concepts:
                    words = body.split()
                    max_w = int(500 / 1.3)
                    truncated = " ".join(words[:max_w])
                    toks = int(len(truncated.split()) * 1.3)
                    if total_toks + toks > budget and cited:
                        break
                    cited.extend(chunks[:2] if chunks else [cid])
                    total_toks += toks

                cited = list(dict.fromkeys(cited))
                m = compute_retrieval_metrics(cited, gold, top_k)
                item_metrics.append(m)

            agg = mean_metrics(item_metrics)
            composite = agg["hit_at_k"] + agg["mrr"] + agg["recall"]
            arm_c_results.append({"top_k": top_k, "budget": budget, "threshold": thresh, **agg, "composite": composite})
            if composite > best_c["score"]:
                best_c = {"score": composite, "config": {"top_k": top_k, "budget": budget, "threshold": thresh}, "metrics": agg}

arm_c_results.sort(key=lambda x: x["composite"], reverse=True)
print(f"  Best config: top_k={best_c['config']['top_k']}, budget={best_c['config']['budget']}, threshold={best_c['config']['threshold']}")
print(f"  Metrics: Hit@1={best_c['metrics']['hit_at_1']:.3f} Hit@k={best_c['metrics']['hit_at_k']:.3f} MRR={best_c['metrics']['mrr']:.3f} Recall={best_c['metrics']['recall']:.3f}")
print(f"  Top-5 configs:")
for r in arm_c_results[:5]:
    print(f"    top_k={r['top_k']} budget={r['budget']} thresh={r['threshold']}: hit@k={r['hit_at_k']:.3f} mrr={r['mrr']:.3f} recall={r['recall']:.3f}")


# ── ARM B: OKF navigation ─────────────────────────────────────────────────────
print(f"\n{'='*60}")
print("ARM B: OKF Index Navigator — keyword match over concept index (no vectors)")
print("=" * 60)

BUDGET_GRID_B = [512, 1024, 2048]
nav_b = OKFIndexNavigator(bundle_dir=str(ROOT / "data/okf_bundle"))

best_b = {"score": -1, "config": {}, "metrics": {}}
arm_b_results = []

for budget in BUDGET_GRID_B:
    item_metrics = []
    for it in answerable:
        q = it["question_text"]
        gold = it.get("source_passage_ids", [])
        _, cited, _, _ = nav_b.navigate(query=q, total_budget_tokens=budget)
        m = compute_retrieval_metrics(cited, gold, k=4)
        item_metrics.append(m)
    agg = mean_metrics(item_metrics)
    composite = agg["hit_at_k"] + agg["mrr"] + agg["recall"]
    arm_b_results.append({"budget": budget, **agg, "composite": composite})
    if composite > best_b["score"]:
        best_b = {"score": composite, "config": {"budget": budget}, "metrics": agg}

arm_b_results.sort(key=lambda x: x["composite"], reverse=True)
print(f"  Best config: budget={best_b['config']['budget']}")
print(f"  Metrics: Hit@1={best_b['metrics']['hit_at_1']:.3f} Hit@k={best_b['metrics']['hit_at_k']:.3f} MRR={best_b['metrics']['mrr']:.3f} Recall={best_b['metrics']['recall']:.3f}")
for r in arm_b_results:
    print(f"    budget={r['budget']}: hit@k={r['hit_at_k']:.3f} mrr={r['mrr']:.3f} recall={r['recall']:.3f}")


# ── ARM B-plain ───────────────────────────────────────────────────────────────
print(f"\n{'='*60}")
print("ARM B-plain: Plain Markdown Navigator — filename overlap (ablation)")
print("=" * 60)

nav_bp = PlainMarkdownNavigator(bundle_dir=str(ROOT / "data/okf_bundle"))
best_bp = {"score": -1, "config": {}, "metrics": {}}
arm_bp_results = []

for budget in BUDGET_GRID_B:
    item_metrics = []
    for it in answerable:
        q = it["question_text"]
        gold = it.get("source_passage_ids", [])
        _, cited, _, _ = nav_bp.navigate(query=q, total_budget_tokens=budget)
        m = compute_retrieval_metrics(cited, gold, k=4)
        item_metrics.append(m)
    agg = mean_metrics(item_metrics)
    composite = agg["hit_at_k"] + agg["mrr"] + agg["recall"]
    arm_bp_results.append({"budget": budget, **agg, "composite": composite})
    if composite > best_bp["score"]:
        best_bp = {"score": composite, "config": {"budget": budget}, "metrics": agg}

arm_bp_results.sort(key=lambda x: x["composite"], reverse=True)
print(f"  Best config: budget={best_bp['config']['budget']}")
print(f"  Metrics: Hit@1={best_bp['metrics']['hit_at_1']:.3f} Hit@k={best_bp['metrics']['hit_at_k']:.3f} MRR={best_bp['metrics']['mrr']:.3f} Recall={best_bp['metrics']['recall']:.3f}")


# ── Write tuned config ────────────────────────────────────────────────────────
print(f"\n{'='*60}")
print("Writing configs/g9_tuned.yaml")
print("=" * 60)

timestamp = datetime.now(timezone.utc).isoformat()
tuned_config = {
    "_metadata": {
        "gate": "G9",
        "purpose": "Retrieval hyperparameter tuning — dev_set.json ONLY",
        "note": "These configs are exploratory / scaffolding. Not confirmatory results.",
        "tuned_at": timestamp,
        "dev_items_used": len(answerable),
        "scope": "DEVELOPMENT ONLY — test_set.json not accessed",
    },
    "arms": {
        "A": {
            "top_k": best_a["config"]["top_k"],
            "evidence_token_budget": best_a["config"]["budget"],
            "relevance_threshold": best_a["config"]["threshold"],
            "dev_metrics": best_a["metrics"],
        },
        "A+": {
            "top_k": best_aplus["config"]["top_k"],
            "evidence_token_budget": best_aplus["config"]["budget"],
            "relevance_threshold": best_aplus["config"]["threshold"],
            "dev_metrics": best_aplus["metrics"],
        },
        "B": {
            "evidence_token_budget": best_b["config"]["budget"],
            "dev_metrics": best_b["metrics"],
        },
        "B_plain": {
            "evidence_token_budget": best_bp["config"]["budget"],
            "dev_metrics": best_bp["metrics"],
        },
        "C": {
            "top_k": best_c["config"]["top_k"],
            "evidence_token_budget": best_c["config"]["budget"],
            "relevance_threshold": best_c["config"]["threshold"],
            "dev_metrics": best_c["metrics"],
        },
    },
}

config_path = ROOT / "configs/g9_tuned.yaml"
with open(config_path, "w") as f:
    yaml.dump(tuned_config, f, default_flow_style=False, sort_keys=False)
print(f"  Written: {config_path}")

# Save full sweep results
sweep_path = ROOT / "runs/dev_dry_run/g9_sweep_results.json"
sweep_path.parent.mkdir(exist_ok=True, parents=True)
with open(sweep_path, "w") as f:
    json.dump({
        "A": arm_a_results,
        "A+": arm_aplus_results,
        "B": arm_b_results,
        "B_plain": arm_bp_results,
        "C": arm_c_results,
    }, f, indent=2)
print(f"  Full sweep results: {sweep_path}")

# ── Final summary ─────────────────────────────────────────────────────────────
print(f"\n{'='*60}")
print("GATE G9 TUNING SUMMARY (dev_set.json, exploratory)")
print("=" * 60)
print(f"{'Arm':<10} {'top_k':<8} {'budget':<8} {'thresh':<8} {'Hit@1':<8} {'Hit@k':<8} {'MRR':<8} {'Recall':<8}")
print("-" * 70)

arms_summary = [
    ("A",      best_a["config"].get("top_k","N/A"), best_a["config"]["budget"], best_a["config"].get("threshold","N/A"), best_a["metrics"]),
    ("A+",     best_aplus["config"].get("top_k","N/A"), best_aplus["config"]["budget"], best_aplus["config"].get("threshold","N/A"), best_aplus["metrics"]),
    ("B",      "N/A", best_b["config"]["budget"], "N/A", best_b["metrics"]),
    ("B_plain","N/A", best_bp["config"]["budget"], "N/A", best_bp["metrics"]),
    ("C",      best_c["config"].get("top_k","N/A"), best_c["config"]["budget"], best_c["config"].get("threshold","N/A"), best_c["metrics"]),
]
for arm_name, tk, bud, thr, m in arms_summary:
    print(f"{arm_name:<10} {str(tk):<8} {str(bud):<8} {str(thr):<8} {m['hit_at_1']:.3f}    {m['hit_at_k']:.3f}    {m['mrr']:.3f}    {m['recall']:.3f}")

print(f"\n[SCOPE GUARD] test_set.json was NOT accessed. All results are dev-only exploratory metrics.")
