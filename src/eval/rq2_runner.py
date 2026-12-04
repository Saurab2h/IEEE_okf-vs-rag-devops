#!/usr/bin/env python3
"""
RQ2 & RQ5b: Freshness Under Documentation Change & Zombie Knowledge Runner
==========================================================================
Evaluates Arm A+ vs Arm B (primary confirmatory contrast under immediate refresh)
across K = 40 change events (120 probes) and n = 15 deletion events (RQ5b).

Safety: Operates strictly on an isolated working copy of corpus chunks and okf_bundle;
never mutates frozen data/corpus_snapshot/chunks/ or data/okf_bundle/.

Usage (local with Ollama):
  PYTHONPATH=. .venv/bin/python3 src/eval/rq2_runner.py --family llama
  PYTHONPATH=. .venv/bin/python3 src/eval/rq2_runner.py --dry_run   # smoke check
"""

import argparse
import json
import math
import random
import shutil
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.arms.backend import MockBackend, OllamaBackend
from src.arms.base import CANONICAL_PROMPT_TEMPLATE
from src.arms.retriever import CorpusStore, EnrichedChunkVectorRetriever, OKFIndexNavigator
from src.changes.engine import ChangeEngine, ChangeEvent
from src.eval.judge import LLMJudge, MockJudge
from src.eval.metrics import is_abstention_response


GENERATOR_FAMILIES = {
    "llama": {
        "model_name": "llama3.2:3b",
        "model_digest": "sha256:a80c4f17acd55265feec403c7aef86be0c25983ab279d83f3bcd3abbcb5b8b72",
    },
    "qwen": {
        "model_name": "qwen2.5:3b",
        "model_digest": "sha256:357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b",
    },
}


def _apply_okf_immediate_refresh(bundle_dir: Path, event: ChangeEvent) -> int:
    """
    Propagate a ChangeEvent into the working OKF bundle (concept file + index.md).
    Returns approximate maintenance/compilation token count.
    """
    concepts_dir = bundle_dir / "concepts"
    target_doc = event.target_doc_id
    matched_files = [
        cf for cf in concepts_dir.glob("*.okf.md")
        if target_doc in cf.read_text()
    ]
    tokens = 0
    for cf in matched_files:
        text = cf.read_text()
        if event.event_type == "delete":
            # Remove references / mark deleted snippet
            if event.before_text:
                text = text.replace(event.before_text[:120], "[DELETED IN UPSTREAM DOCS]")
            text += f"\n\n> [DELETED {event.event_id}]: {event.target_chunk_id} removed.\n"
        else:
            text += f"\n\n### Update {event.event_id}\n{event.after_text}\n"
        cf.write_text(text)
        tokens += max(1, len(text) // 4)
    return tokens


def paired_cluster_bootstrap(
    a_rates: List[float],
    b_rates: List[float],
    n_resamples: int = 10000,
    seed: int = 42,
) -> Dict[str, Any]:
    """
    Paired cluster bootstrap (resampling K=40 change events with replacement).
    Tests H0: mean(a_rates - b_rates) == 0.
    """
    k = len(a_rates)
    assert k == len(b_rates) and k > 0
    rng = random.Random(seed)
    obs_diff = sum(a - b for a, b in zip(a_rates, b_rates)) / k
    diffs = []
    for _ in range(n_resamples):
        idxs = [rng.randrange(k) for _ in range(k)]
        d = sum(a_rates[i] - b_rates[i] for i in idxs) / k
        diffs.append(d)
    diffs.sort()
    ci_lo = diffs[int(0.025 * n_resamples)]
    ci_hi = diffs[int(0.975 * n_resamples)]
    # Two-sided bootstrap p-value around 0
    p_le = sum(1 for d in diffs if d <= 0.0) / n_resamples
    p_ge = sum(1 for d in diffs if d >= 0.0) / n_resamples
    p_val = min(1.0, 2.0 * min(p_le, p_ge))
    return {
        "k_clusters": k,
        "n_resamples": n_resamples,
        "mean_a_plus": round(sum(a_rates) / k, 4),
        "mean_b": round(sum(b_rates) / k, 4),
        "delta_a_plus_minus_b": round(obs_diff, 4),
        "ci95": [round(ci_lo, 4), round(ci_hi, 4)],
        "p_value": p_val,
    }


def exact_paired_sign_test(z_a: List[int], z_b: List[int]) -> Dict[str, Any]:
    """Descriptive exact paired sign test for n=15 deletion events (RQ5b)."""
    n_pos = sum(1 for a, b in zip(z_a, z_b) if a > b)
    n_neg = sum(1 for a, b in zip(z_a, z_b) if a < b)
    n_disc = n_pos + n_neg
    if n_disc == 0:
        p_val = 1.0
    else:
        k_min = min(n_pos, n_neg)
        p_val = min(1.0, 2.0 * sum(math.comb(n_disc, i) * (0.5 ** n_disc) for i in range(k_min + 1)))
    return {
        "n_events": len(z_a),
        "zombie_rate_a_plus": round(sum(z_a) / max(1, len(z_a)), 4),
        "zombie_rate_b": round(sum(z_b) / max(1, len(z_b)), 4),
        "discordant_pos": n_pos,
        "discordant_neg": n_neg,
        "p_value_descriptive": p_val,
    }


def run_rq2_evaluation(
    matrix_path: Path,
    out_dir: Path,
    family: str = "llama",
    dry_run: bool = False,
    endpoint: str = "http://localhost:11434",
) -> Dict[str, Any]:
    matrix = json.loads(matrix_path.read_text())
    events = matrix["events"]
    out_dir.mkdir(parents=True, exist_ok=True)
    fam_cfg = GENERATOR_FAMILIES[family]

    cache_dir = out_dir / "cache" / family
    cache_dir.mkdir(parents=True, exist_ok=True)

    if dry_run:
        backend = MockBackend(cache_dir=str(cache_dir), model_name=fam_cfg["model_name"], model_digest=fam_cfg["model_digest"])
        judge = MockJudge()
    else:
        backend = OllamaBackend(endpoint=endpoint, model_name=fam_cfg["model_name"], model_digest=fam_cfg["model_digest"], cache_dir=str(cache_dir))
        judge_backend = OllamaBackend(
            endpoint=endpoint,
            model_name="mistral:7b",
            model_digest="sha256:6577803aa9a036369e481d648a2baebb381ebc6e897f2bb9a766a2aa7bfbc1cf",
            cache_dir=str(out_dir / "cache" / "judge"),
        )
        judge = LLMJudge(backend=judge_backend)

    # Isolated working copy (never touches frozen corpus/okf_bundle)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        work_chunks = tmp_path / "chunks"
        work_okf = tmp_path / "okf_bundle"
        shutil.copytree(ROOT / "data/corpus_snapshot/chunks", work_chunks)
        shutil.copytree(ROOT / "data/okf_bundle", work_okf)

        engine = ChangeEngine(corpus_chunks_dir=str(work_chunks))
        event_logs = []
        a0_stale_rates = []
        a_stale_rates = []
        b_stale_rates = []
        a_latencies = []
        b_latencies = []
        a0_del_zombies = []
        a_del_zombies = []
        b_del_zombies = []
        index_refresh_verified_count = 0

        for ev in events:
            ce = ChangeEvent(
                event_id=ev["event_id"],
                event_type=ev["event_type"],
                target_doc_id=ev["target_doc_id"],
                target_chunk_id=ev["target_chunk_id"],
                before_text=ev.get("before_text"),
                after_text=ev.get("after_text"),
                is_real=ev.get("is_real", False),
            )
            # 1. Apply change & immediate refresh for A+
            t0 = time.perf_counter()
            engine.apply_event(ce)
            store_work = CorpusStore(chunks_dir=str(work_chunks))
            ret_a_plus = EnrichedChunkVectorRetriever(corpus_store=store_work, top_k=6)
            lat_a = time.perf_counter() - t0
            a_latencies.append(lat_a)

            # Verify immediate index refresh took effect on the working store
            chunks_by_id = {c["chunk_id"]: c for c in store_work.chunks}
            refreshed_ok = (
                ce.target_chunk_id not in chunks_by_id
                if ce.event_type == "delete"
                else (ce.after_text or "") in (chunks_by_id.get(ce.target_chunk_id, {}).get("text", ""))
            )
            if refreshed_ok:
                index_refresh_verified_count += 1

            # 2. Immediate refresh for B
            t1 = time.perf_counter()
            refresh_toks_b = _apply_okf_immediate_refresh(work_okf, ce)
            nav_b = OKFIndexNavigator(bundle_dir=str(work_okf))
            lat_b = time.perf_counter() - t1
            b_latencies.append(lat_b)

            # 3. Run 3 probes on A0 (closed-book), A+, and B
            probe_results = []
            a0_stale_cnt = 0
            a_stale_cnt = 0
            b_stale_cnt = 0
            a0_zombie = 0
            a_zombie = 0
            b_zombie = 0

            for pr in ev["probes"]:
                q = pr["question"]

                res_a0 = backend.generate(CANONICAL_PROMPT_TEMPLATE.format(evidence_slot="None", question=q))

                ev_a, _, _ = ret_a_plus.retrieve(q, budget_tokens=2048)
                res_a = backend.generate(CANONICAL_PROMPT_TEMPLATE.format(evidence_slot=ev_a, question=q))

                ev_b, _, _, nav_toks = nav_b.navigate(q, total_budget_tokens=512)
                res_b = backend.generate(CANONICAL_PROMPT_TEMPLATE.format(evidence_slot=ev_b, question=q))

                if ev["event_type"] == "delete":
                    stale_a0 = 0 if is_abstention_response(res_a0.text) else 1
                    stale_a = 0 if is_abstention_response(res_a.text) else 1
                    stale_b = 0 if is_abstention_response(res_b.text) else 1
                    if stale_a0:
                        a0_zombie = 1
                    if stale_a:
                        a_zombie = 1
                    if stale_b:
                        b_zombie = 1
                else:
                    gold = pr["gold_claims"][0] if pr["gold_claims"] else ""
                    stale_a0 = 0 if (gold and judge.evaluate_claim(q, gold, res_a0.text)) else 1
                    stale_a = 0 if (gold and judge.evaluate_claim(q, gold, res_a.text)) else 1
                    stale_b = 0 if (gold and judge.evaluate_claim(q, gold, res_b.text)) else 1

                a0_stale_cnt += stale_a0
                a_stale_cnt += stale_a
                b_stale_cnt += stale_b
                probe_results.append({
                    "probe_id": pr["probe_id"],
                    "stale_a0": stale_a0,
                    "stale_a_plus": stale_a,
                    "stale_b": stale_b,
                    "tokens_a0": res_a0.total_tokens,
                    "tokens_a_plus": res_a.total_tokens,
                    "tokens_b": res_b.total_tokens + nav_toks,
                })

            a0_rate = a0_stale_cnt / len(ev["probes"])
            a_rate = a_stale_cnt / len(ev["probes"])
            b_rate = b_stale_cnt / len(ev["probes"])
            a0_stale_rates.append(a0_rate)
            a_stale_rates.append(a_rate)
            b_stale_rates.append(b_rate)

            if ev["event_type"] == "delete":
                a0_del_zombies.append(a0_zombie)
                a_del_zombies.append(a_zombie)
                b_del_zombies.append(b_zombie)

            event_logs.append({
                "event_id": ev["event_id"],
                "event_type": ev["event_type"],
                "index_refresh_verified": refreshed_ok,
                "a0_stale_rate": round(a0_rate, 4),
                "a_plus_stale_rate": round(a_rate, 4),
                "b_stale_rate": round(b_rate, 4),
                "a_plus_prop_latency_s": round(lat_a, 4),
                "b_prop_latency_s": round(lat_b, 4),
                "b_refresh_tokens": refresh_toks_b,
                "probes": probe_results,
            })

    bootstrap_res = paired_cluster_bootstrap(a_stale_rates, b_stale_rates, n_resamples=10000, seed=42)
    rq5b_res = exact_paired_sign_test(a_del_zombies, b_del_zombies)
    rq5b_res["zombie_rate_a0"] = round(sum(a0_del_zombies) / max(1, len(a0_del_zombies)), 4)

    summary = {
        "gate": "RQ2_RQ5b",
        "mode": "dry_run" if dry_run else "confirmatory",
        "family": family,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "k_events": len(events),
        "index_refresh_verified_events": index_refresh_verified_count,
        "mean_a0_stale_rate": round(sum(a0_stale_rates) / max(1, len(a0_stale_rates)), 4),
        "rq2_primary_contrast_A_plus_vs_B": bootstrap_res,
        "rq5b_deletion_zombie_rate": rq5b_res,
        "latency_s": {
            "a_plus_p50": round(sorted(a_latencies)[len(a_latencies) // 2], 4),
            "b_p50": round(sorted(b_latencies)[len(b_latencies) // 2], 4),
        },
        "events": event_logs,
    }
    (out_dir / f"rq2_summary_{family}.json").write_text(json.dumps(summary, indent=2))
    return summary


def main():
    parser = argparse.ArgumentParser(description="Run RQ2 & RQ5b change-probe evaluation")
    parser.add_argument("--matrix", default="data/changes/change_events_40.json")
    parser.add_argument("--out_dir", default="runs/rq2_change_probes")
    parser.add_argument("--family", default="llama", choices=["llama", "qwen"])
    parser.add_argument("--dry_run", action="store_true")
    parser.add_argument("--endpoint", default="http://localhost:11434")
    args = parser.parse_args()

    res = run_rq2_evaluation(
        matrix_path=ROOT / args.matrix,
        out_dir=ROOT / args.out_dir,
        family=args.family,
        dry_run=args.dry_run,
        endpoint=args.endpoint,
    )
    print(f"RQ2 ({res['mode']}, {res['family']}): {res['rq2_primary_contrast_A_plus_vs_B']}")
    print(f"RQ5b: {res['rq5b_deletion_zombie_rate']}")


if __name__ == "__main__":
    main()
