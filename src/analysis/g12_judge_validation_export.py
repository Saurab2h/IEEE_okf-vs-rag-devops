#!/usr/bin/env python3
"""
Post-hoc (EXPLORATORY, not pre-registered) judge-validation export + Tier 1 re-annotation export.

Two outputs, both from frozen artefacts (no model calls):

1. 50-claim two-rater judge-validation worksheets (rater1 / rater2, same items, different order).
   Unit = (item, arm, family, gold claim). The per-claim LLM-judge verdict is *reconstructed from the
   judge cache* (key = sha256(model_digest::prompt::params)), so no re-run is needed. Any cache miss
   aborts the export. Sample is balanced 25 ENTAILS / 25 DOES_NOT_ENTAIL by the judge, round-robin
   across (arm, family) buckets, answerable + non-abstained predictions only.
   Arm, family and judge verdict are hidden from raters; they live only in the key JSON.

2. Untruncated Tier 1 re-annotation worksheet for the 19 overlapping Tier 1 items (full chunk text).

Usage:
    PYTHONPATH=. python3 src/analysis/g12_judge_validation_export.py
"""

import argparse
import json
import random
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.analysis.g12_human_review_export import redact_arm_leakage  # noqa: E402
from src.arms.backend import compute_cache_key  # noqa: E402
from src.arms.retriever import CorpusStore  # noqa: E402
from src.eval.judge import JUDGE_PROMPT_TEMPLATE  # noqa: E402

SEED = 20261205
N_ITEMS = 50
JUDGE_PARAMS = {"max_tokens": 10, "temperature": 0.0, "seed": 42}
BENCH = ROOT / "data" / "benchmark"
RUN_DIR = ROOT / "runs" / "g10_confirmatory_final"

# The 19 Tier 1 answerable items scored by both raters in Round 2 (kappa n=19).
TIER1_OVERLAP_IDS = [
    "test-dia-017", "test-dia-018", "test-dia-020", "test-dia-022",
    "test-fac-019", "test-fac-020", "test-fac-023", "test-fac-024", "test-fac-025", "test-fac-026",
    "test-mhp-011", "test-mhp-013", "test-mhp-014",
    "test-pro-018", "test-pro-019", "test-pro-020", "test-pro-022", "test-pro-025", "test-pro-027",
]


def load_judge_cache() -> Dict[str, Any]:
    return json.loads((RUN_DIR / "cache" / "judge" / "llm_cache.json").read_text())


def judge_verdict(cache: Dict[str, Any], digest: str, question: str, claim: str, answer: str):
    prompt = JUDGE_PROMPT_TEMPLATE.format(question=question, claim=claim, predicted_answer=answer)
    entry = cache.get(compute_cache_key(digest, prompt, JUDGE_PARAMS))
    if entry is None:
        return None
    t = entry["text"].upper()
    return "ENTAILS" in t and "DOES_NOT_ENTAIL" not in t


def collect_pool(test_items, cache, digest):
    pool, misses, scanned = [], 0, 0
    for pf in sorted(RUN_DIR.glob("predictions_arm_*.json")):
        d = json.loads(pf.read_text())
        ev = {e["item_id"]: e for e in d["item_evaluations"]}
        for p in d["predictions"]:
            it = test_items[p["item_id"]]
            if not it.get("is_answerable", True) or not it.get("required_claims"):
                continue
            if ev[p["item_id"]]["abstained"]:
                continue
            for ci, claim in enumerate(it["required_claims"]):
                scanned += 1
                v = judge_verdict(cache, digest, it["question_text"], claim, p["predicted_answer"])
                if v is None:
                    misses += 1
                    continue
                pool.append({
                    "item_id": p["item_id"], "arm_id": d["arm_id"], "family": d["family"],
                    "claim_idx": ci, "claim": claim, "question": it["question_text"],
                    "answer": p["predicted_answer"], "judge_entails": v,
                })
    return pool, scanned, misses


def balanced_sample(pool: List[Dict[str, Any]], n: int, rng: random.Random):
    out = []
    for label in (True, False):
        buckets: Dict[str, List[Dict[str, Any]]] = {}
        for r in pool:
            if r["judge_entails"] is label:
                buckets.setdefault(f"{r['arm_id']}__{r['family']}", []).append(r)
        for b in buckets.values():
            rng.shuffle(b)
        keys = sorted(buckets)
        rng.shuffle(keys)
        picked, seen_items = [], set()
        target = n // 2
        while len(picked) < target and any(buckets.values()):
            for k in keys:
                # prefer items not yet used, to diversify
                b = buckets[k]
                if not b:
                    continue
                idx = next((i for i, r in enumerate(b) if r["item_id"] not in seen_items), 0)
                r = b.pop(idx)
                seen_items.add(r["item_id"])
                picked.append(r)
                if len(picked) == target:
                    break
        out.extend(picked)
    return out


def write_rater_sheet(path: Path, rater: str, recs: List[Dict[str, Any]]):
    lines = [
        f"# Blinded Judge-Validation Worksheet — {rater} ({len(recs)} claim checks)",
        "",
        "> **Blindness rule:** arm, model family and automated-judge verdicts are hidden. **Do not use AI tools.**",
        "> **Do not consult the other rater.** Work independently.",
        "> **Task:** For each item, decide whether the Candidate Answer *contains and entails* the Required Gold Claim",
        "> (the same question the LLM judge was asked). Judge only that claim, not overall answer quality.",
        "> **Verdict:** mark exactly one box: `[x] Entails (1)` or `[x] Does not entail (0)`.",
        "> Citations/retrieval tags inside the answer are redacted; ignore them.",
        "",
        "---",
        "",
    ]
    for i, r in enumerate(recs, 1):
        lines += [
            f"### {r['review_id']}  (item {i} of {len(recs)})",
            f"**Question:** {r['question']}",
            "",
            f"**Required Gold Claim:** {r['claim']}",
            "",
            "**Candidate Answer:**",
            "```text",
            redact_arm_leakage(r["answer"]).strip(),
            "```",
            "",
            "- [ ] Entails (1)    - [ ] Does not entail (0)",
            "- Notes: ____________________________________________",
            "",
            "---",
            "",
        ]
    path.write_text("\n".join(lines))


def export_judge_validation(test_items):
    cache = load_judge_cache()
    first = next(iter(cache.values()))
    digest = first["model_digest"]
    pool, scanned, misses = collect_pool(test_items, cache, digest)
    if misses:
        sys.exit(f"ABORT: {misses}/{scanned} judge verdicts not reconstructable from cache.")
    rng = random.Random(SEED)
    sample = balanced_sample(pool, N_ITEMS, rng)
    if len(sample) != N_ITEMS:
        sys.exit(f"ABORT: only {len(sample)} items sampled (pool={len(pool)}).")
    rng.shuffle(sample)
    for i, r in enumerate(sample, 1):
        r["review_id"] = f"JV-{i:02d}"
    r1 = list(sample)
    r2 = list(sample)
    random.Random(SEED + 1).shuffle(r2)
    write_rater_sheet(BENCH / "G12_judge_validation_50_rater1.md", "Rater 1", r1)
    write_rater_sheet(BENCH / "G12_judge_validation_50_rater2.md", "Rater 2", r2)
    key = {
        "seed": SEED, "n": len(sample), "judge_model_digest": digest,
        "pool_size": len(pool), "design": "25 judge-ENTAILS + 25 judge-DOES_NOT_ENTAIL, round-robin over arm x family",
        "items": [
            {k: r[k] for k in ("review_id", "item_id", "arm_id", "family", "claim_idx", "judge_entails")}
            for r in sorted(sample, key=lambda x: x["review_id"])
        ],
    }
    (BENCH / "G12_judge_validation_50_key.json").write_text(json.dumps(key, indent=2))
    print(f"judge validation: pool={len(pool)} sampled={len(sample)} "
          f"entails={sum(r['judge_entails'] for r in sample)}")


def export_tier1(test_items):
    store = CorpusStore.get_instance()
    lines = [
        "# Tier 1 Untruncated Re-Annotation Worksheet (19 Overlapping Items)",
        "",
        "> **Purpose:** Re-annotate the 19 overlapping Tier 1 items using **full, untruncated source chunks**",
        "> (the earlier worksheet truncated passages).",
        "> **Instructions:** Rater 1 and Rater 2 score independently, without AI assistance and without seeing each",
        "> other's or any earlier verdicts. Accept = gold claims are correct and fully supported by the passage(s);",
        "> Amend = claims need correction or are not fully supported; Reject = item unusable.",
        "",
        "---",
        "",
    ]
    for i, iid in enumerate(TIER1_OVERLAP_IDS, 1):
        it = test_items[iid]
        lines += [f"### Item {i} of {len(TIER1_OVERLAP_IDS)} — `{iid}`",
                  f"**Question:** {it['question_text']}", "", "**Full Source Passage Evidence (Untruncated):**", ""]
        for pid in it.get("source_passage_ids", []):
            ch = store.chunk_by_id.get(pid)
            lines += [f"- `{pid}`:", "  ```text",
                      "  " + (ch["text"].strip() if ch else "[CHUNK NOT FOUND]").replace("\n", "\n  "),
                      "  ```"]
        lines += ["", "**Gold Claims:**", ""]
        lines += [f"- {c}" for c in it.get("required_claims", [])] or ["- *(none: unanswerable item)*"]
        lines += ["", "- [ ] **Accept**  - [ ] **Amend**  - [ ] **Reject**",
                  "- Notes: __________________________________________________", "", "---", ""]
    (BENCH / "G3_tier1_untruncated_reannotation.md").write_text("\n".join(lines))
    print(f"tier1 re-annotation: {len(TIER1_OVERLAP_IDS)} items")


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    test = json.loads((BENCH / "test_set.json").read_text())
    test_items = {it["item_id"]: it for it in test["items"]}
    missing = [i for i in TIER1_OVERLAP_IDS if i not in test_items]
    if missing:
        sys.exit(f"ABORT: unknown Tier 1 ids {missing}")
    export_judge_validation(test_items)
    export_tier1(test_items)


if __name__ == "__main__":
    main()
