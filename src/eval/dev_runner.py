"""
Dev Runner: Executes development dry-run (Gate G8) across all 6 arms using dev_set.json.
Generates structured run logs, standalone retrieval quality metrics, and generation evaluations.
"""

import os
import json
import argparse
from pathlib import Path
from datetime import datetime, timezone
from typing import Any, Dict, List

from src.arms.backend import MockBackend
from src.arms.pipeline import ArmPipeline
from src.eval.harness import EvaluationHarness
from src.eval.metrics import EvaluationMetrics


def run_development_dry_run(
    dev_set_path: str = "data/benchmark/dev_set.json",
    output_dir: str = "runs/dev_dry_run",
    arm_ids: List[str] = None,
) -> Dict[str, Any]:
    """Execute end-to-end dry-run across all arms on dev_set.json with real retrieval."""
    if arm_ids is None:
        arm_ids = ["A0", "A", "A+", "B", "B_plain", "C"]

    dev_path = Path(dev_set_path)
    if not dev_path.exists():
        raise FileNotFoundError(f"Dev set not found: {dev_set_path}")

    raw_dev = json.loads(dev_path.read_text())
    items = raw_dev if isinstance(raw_dev, list) else raw_dev.get("items", [])

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    cache_dir = out_dir / "cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    backend = MockBackend(cache_dir=str(cache_dir), model_name="mock-dev-runner", model_digest="sha256:dev_dry_run_real_retrieval")

    pipeline = ArmPipeline(backend=backend)
    harness = EvaluationHarness()

    summary_results = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "dev_set": str(dev_path),
        "total_items": len(items),
        "arms": {},
    }

    print("=" * 80)
    print("GATE G8: DEVELOPMENT DRY-RUN WITH REAL RETRIEVAL (dev_set.json)")
    print(f"Items: {len(items)} | Arms: {arm_ids} | Output: {out_dir}")
    print("=" * 80)

    for arm_id in arm_ids:
        print(f"--> Running Arm: {arm_id} ...", end=" ", flush=True)
        predictions = pipeline.run_arm_on_items(arm_id=arm_id, items=items)
        metrics, item_evals = harness.evaluate_batch(items=items, predictions=predictions)

        # Compute aggregate retrieval metrics over items that have gold passages
        eval_items_with_gold = [p for p in predictions if p.get("gold_source_passage_ids")]
        n_gold = len(eval_items_with_gold) or 1
        mean_hit1 = sum(p["retrieval_metrics"]["hit_at_1"] for p in eval_items_with_gold) / n_gold
        mean_hit4 = sum(p["retrieval_metrics"]["hit_at_k"] for p in eval_items_with_gold) / n_gold
        mean_mrr = sum(p["retrieval_metrics"]["mrr"] for p in eval_items_with_gold) / n_gold
        mean_recall = sum(p["retrieval_metrics"]["passage_recall"] for p in eval_items_with_gold) / n_gold
        mean_citation_fidelity = sum(p["citation_fidelity"] for p in predictions) / len(predictions)

        retrieval_summary = {
            "mean_hit_at_1": round(mean_hit1, 4),
            "mean_hit_at_4": round(mean_hit4, 4),
            "mean_mrr": round(mean_mrr, 4),
            "mean_passage_recall": round(mean_recall, 4),
            "mean_citation_fidelity": round(mean_citation_fidelity, 4),
        }

        arm_out_file = out_dir / f"predictions_arm_{arm_id}.json"
        arm_out_file.write_text(json.dumps({
            "arm_id": arm_id,
            "generation_metrics": metrics.__dict__,
            "retrieval_metrics": retrieval_summary,
            "predictions": predictions,
        }, indent=2))

        summary_results["arms"][arm_id] = {
            "generation_metrics": metrics.__dict__,
            "retrieval_metrics": retrieval_summary,
            "predictions_file": str(arm_out_file),
        }
        print(f"DONE | Retrieval Hit@4: {mean_hit4:.2f} | MRR: {mean_mrr:.2f} | Claim Recall: {metrics.mean_claim_recall:.2f} | Tokens: {metrics.mean_total_tokens:.0f}")

    # Write summary
    summary_path = out_dir / "summary.json"
    summary_path.write_text(json.dumps(summary_results, indent=2))
    print("=" * 80)
    print(f"Summary written to: {summary_path}")
    return summary_results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Gate G8 development dry-run")
    parser.add_argument("--dev_set", default="data/benchmark/dev_set.json")
    parser.add_argument("--output_dir", default="runs/dev_dry_run")
    args = parser.parse_args()
    run_development_dry_run(dev_set_path=args.dev_set, output_dir=args.output_dir)
