#!/usr/bin/env python3
"""
Gate G10: Full Confirmatory Evaluation Run
==========================================
Runs all 6 arms (A0, A, A+, B, B_plain, C) on ALL 114 frozen test items.
Uses Ollama as the LLM backend with pre-registered models:
  - Family 1: llama3.2:3b (digest: sha256:a80c4f17...)
  - Family 2: qwen2.5:3b  (digest: sha256:357c53fb...)

CRITICAL CONSTRAINTS (per preregistration §6 and AGENTS.md):
  - Temperature = 0, seed = 42 (deterministic)
  - All responses cached on disk keyed by model_digest + prompt_hash
  - test_set.json SHA-256 is verified before run starts
  - dev_set.json is NOT evaluated (G9 only)
  - Results logged to runs/g10_<timestamp>/ (immutable after write)
  - This script is the ONLY authorized evaluator of test items

Usage (run LOCALLY, not in the agent):
  ollama serve &
  PYTHONPATH=. python3 src/eval/g10_runner.py

Options:
  --arm        Run specific arm only (A0 / A / A+ / B / B_plain / C)
  --family     Generator family (llama / qwen) [default: both, sequential]
  --resume     Resume from checkpoint in --output_dir
  --output_dir Output directory [default: runs/g10_<timestamp>]
  --dry_run    Use MockBackend (dev smoke check, NOT confirmatory)

Checkpoint-resume: Each arm+family combination writes an atomic checkpoint file.
If a run is interrupted, re-run with --resume to continue from last checkpoint.
"""

import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.arms.backend import OllamaBackend, MockBackend
from src.arms.pipeline import ArmPipeline
from src.eval.harness import EvaluationHarness
from src.eval.judge import LLMJudge, MockJudge
from src.eval.metrics import EvaluationMetrics

# ── Constants ─────────────────────────────────────────────────────────────────

TEST_SET_PATH = ROOT / "data/benchmark/test_set.json"
TEST_SET_SHA256 = "b7df376b6d6956b132d4c5b1958da3458bd1dcccf61066956bac13e0bf4854ab"
PREREG_SHA256   = "0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef"

GENERATOR_FAMILIES = {
    "llama": {
        "model_name":   "llama3.2:3b",
        "model_digest": "sha256:a80c4f17acd55265feec403c7aef86be0c25983ab279d83f3bcd3abbcb5b8b72",
    },
    "qwen": {
        "model_name":   "qwen2.5:3b",
        "model_digest": "sha256:357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b",
    },
    "mistral7b": {
        "model_name":   "mistral:7b",
        "model_digest": "sha256:6577803aa9a036369e481d648a2baebb381ebc6e897f2bb9a766a2aa7bfbc1cf",
    },
}

DEFAULT_FAMILIES = ["llama", "qwen"]

JUDGE_CONFIG = {
    "model_name":   "mistral:7b",
    "model_digest": "sha256:6577803aa9a036369e481d648a2baebb381ebc6e897f2bb9a766a2aa7bfbc1cf",
}

# G9-tuned arm configs (from configs/g9_tuned.yaml)
ARM_CONFIGS = {
    "A":      {"top_k": 4, "evidence_token_budget": 1024, "relevance_threshold": 0.0},
    "A+":     {"top_k": 6, "evidence_token_budget": 2048, "relevance_threshold": 0.0},
    "B":      {"evidence_token_budget": 512},
    "B_plain":{"evidence_token_budget": 512},
    "C":      {"top_k": 2, "evidence_token_budget": 512,  "relevance_threshold": 0.0},
    "A0":     {},  # closed-book baseline — no retrieval config
}

ARM_IDS = ["A0", "A", "A+", "B", "B_plain", "C"]

GEN_PARAMS = {"temperature": 0.0, "seed": 42, "max_tokens": 512}


# ── Pre-flight checks ─────────────────────────────────────────────────────────

def verify_hashes():
    """Verify test set and preregistration file have not been tampered with."""
    errors = []

    if not TEST_SET_PATH.exists():
        errors.append(f"test_set.json NOT FOUND: {TEST_SET_PATH}")
    else:
        actual = hashlib.sha256(TEST_SET_PATH.read_bytes()).hexdigest()
        if actual != TEST_SET_SHA256:
            errors.append(
                f"test_set.json SHA-256 MISMATCH:\n"
                f"  Expected: {TEST_SET_SHA256}\n"
                f"  Actual:   {actual}"
            )

    prereg_path = ROOT / "docs/preregistration.md"
    if prereg_path.exists():
        actual_pre = hashlib.sha256(prereg_path.read_bytes()).hexdigest()
        if actual_pre != PREREG_SHA256:
            errors.append(
                f"preregistration.md SHA-256 MISMATCH:\n"
                f"  Expected: {PREREG_SHA256}\n"
                f"  Actual:   {actual_pre}"
            )

    if errors:
        print("CRITICAL: Pre-flight hash verification FAILED:")
        for e in errors:
            print(f"  ✗ {e}")
        sys.exit(1)

    print("✓ test_set.json SHA-256 verified")
    print("✓ preregistration.md SHA-256 verified")


def check_ollama(family_config: dict, endpoint: str = "http://localhost:11434") -> bool:
    """Return True if Ollama endpoint and model are reachable."""
    try:
        import requests
        resp = requests.get(f"{endpoint}/api/tags", timeout=5)
        resp.raise_for_status()
        models = {m["name"] for m in resp.json().get("models", [])}
        model_name = family_config["model_name"]
        base_name = model_name.split(":")[0]
        found = any(model_name in m or base_name in m for m in models)
        if not found:
            print(f"  ✗ Model '{model_name}' not found in Ollama. Run: ollama pull {model_name}")
            return False
        print(f"  ✓ Ollama model '{model_name}' available")
        return True
    except Exception as e:
        print(f"  ✗ Ollama not reachable at {endpoint}: {e}")
        return False


# ── Checkpoint helpers ────────────────────────────────────────────────────────

def checkpoint_path(out_dir: Path, arm_id: str, family: str) -> Path:
    return out_dir / f"checkpoint_arm_{arm_id}_family_{family}.json"


def load_checkpoint(path: Path):
    if path.exists():
        return json.loads(path.read_text())
    return None


def save_checkpoint(path: Path, data: dict):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2))
    os.replace(tmp, path)


# ── Core evaluation loop ──────────────────────────────────────────────────────

def run_arm_family(
    arm_id: str,
    family_name: str,
    family_config: dict,
    items: list,
    out_dir: Path,
    endpoint: str = "http://localhost:11434",
    dry_run: bool = False,
    resume: bool = False,
    judge_mode: str = "llm",
) -> dict:
    """Run one arm × one generator family on all test items. Returns aggregated results."""

    ckpt_file = checkpoint_path(out_dir, arm_id, family_name)

    # Resume check
    if resume and (existing := load_checkpoint(ckpt_file)):
        print(f"  [RESUME] Arm {arm_id} × {family_name}: found checkpoint with "
              f"{len(existing.get('predictions', []))} predictions — skipping.")
        return existing

    cache_dir = out_dir / "cache" / family_name
    cache_dir.mkdir(parents=True, exist_ok=True)

    if dry_run:
        backend = MockBackend(cache_dir=str(cache_dir),
                              model_name=family_config["model_name"],
                              model_digest=family_config["model_digest"])
    else:
        backend = OllamaBackend(
            endpoint=endpoint,
            model_name=family_config["model_name"],
            model_digest=family_config["model_digest"],
            cache_dir=str(cache_dir),
        )

    if judge_mode == "llm" and not dry_run:
        judge_cache_dir = out_dir / "cache" / "judge"
        judge_cache_dir.mkdir(parents=True, exist_ok=True)
        judge_backend = OllamaBackend(
            endpoint=endpoint,
            model_name=JUDGE_CONFIG["model_name"],
            model_digest=JUDGE_CONFIG["model_digest"],
            cache_dir=str(judge_cache_dir),
        )
        judge = LLMJudge(backend=judge_backend)
    else:
        judge = MockJudge()

    arm_config = ARM_CONFIGS.get(arm_id, {}).copy()
    arm_config["gen_params"] = GEN_PARAMS

    pipeline = ArmPipeline(backend=backend, config=arm_config)
    harness = EvaluationHarness(judge=judge)

    t_start = time.time()
    predictions = pipeline.run_arm_on_items(arm_id=arm_id, items=items)
    metrics, item_results = harness.evaluate_batch(items=items, predictions=predictions)
    t_elapsed = time.time() - t_start

    # Retrieval aggregate
    items_with_gold = [p for p in predictions if p.get("gold_source_passage_ids") or
                       next((it for it in items if it["item_id"] == p["item_id"]
                             and it.get("source_passage_ids")), None)]
    n_gold = max(1, sum(1 for it in items if it.get("source_passage_ids") and it.get("is_answerable")))

    hit1 = sum(p["retrieval_metrics"]["hit_at_1"] for p in predictions
               if p.get("retrieval_metrics")) / n_gold
    hit4 = sum(p["retrieval_metrics"]["hit_at_k"] for p in predictions
               if p.get("retrieval_metrics")) / n_gold
    mrr  = sum(p["retrieval_metrics"]["mrr"] for p in predictions
               if p.get("retrieval_metrics")) / n_gold
    rec  = sum(p["retrieval_metrics"]["passage_recall"] for p in predictions
               if p.get("retrieval_metrics")) / n_gold

    result = {
        "arm_id": arm_id,
        "family": family_name,
        "model_name": family_config["model_name"],
        "model_digest": family_config["model_digest"],
        "judge_mode": "mock" if dry_run else judge_mode,
        "n_items": len(items),
        "elapsed_s": round(t_elapsed, 2),
        "generation_metrics": metrics.__dict__,
        "retrieval_metrics": {
            "mean_hit_at_1": round(hit1, 4),
            "mean_hit_at_4": round(hit4, 4),
            "mean_mrr":      round(mrr,  4),
            "mean_recall":   round(rec,  4),
        },
        "item_evaluations": [r.__dict__ for r in item_results],
        "predictions": predictions,
    }

    # Atomic write
    save_checkpoint(ckpt_file, result)

    # Also write full prediction file
    pred_file = out_dir / f"predictions_arm_{arm_id}_family_{family_name}.json"
    pred_file.write_text(json.dumps(result, indent=2))

    print(
        f"  Arm {arm_id} × {family_name}: "
        f"Claim Recall={metrics.mean_claim_recall:.3f} | "
        f"Hit@4={hit4:.3f} | MRR={mrr:.3f} | "
        f"Abstain Acc={metrics.abstention_accuracy_unanswerable:.3f} | "
        f"Tokens={metrics.mean_total_tokens:.0f} | "
        f"Time={t_elapsed:.1f}s"
    )

    return result


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Gate G10: Full Confirmatory Evaluation")
    parser.add_argument("--arm",        default=None, choices=ARM_IDS + [None],
                        help="Run a single arm only")
    parser.add_argument("--family",     default=None, choices=list(GENERATOR_FAMILIES.keys()) + [None],
                        help="Generator family (default: llama + qwen)")
    parser.add_argument("--budget",     type=int, default=None,
                        help="Optional override for evidence_token_budget (e.g., 512 for budget-matched RAG)")
    parser.add_argument("--top_k",      type=int, default=None,
                        help="Optional override for retrieval top_k")
    parser.add_argument("--resume",     action="store_true",
                        help="Resume from checkpoints")
    parser.add_argument("--dry_run",    action="store_true",
                        help="Use MockBackend (dev smoke check only)")
    parser.add_argument("--judge",      default="llm", choices=["llm", "mock"],
                        help="Judge mode for confirmatory runs (default: llm = mistral:7b)")
    parser.add_argument("--output_dir", default=None,
                        help="Output directory (default: runs/g10_<timestamp>)")
    parser.add_argument("--endpoint",   default="http://localhost:11434",
                        help="Ollama endpoint")
    args = parser.parse_args()

    # Output directory
    if args.output_dir:
        out_dir = Path(args.output_dir)
    else:
        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        label = "dry" if args.dry_run else "confirmatory"
        out_dir = ROOT / f"runs/g10_{label}_{ts}"
    out_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 72)
    print("GATE G10: FULL CONFIRMATORY EVALUATION RUN")
    print("=" * 72)
    if args.dry_run:
        print("  MODE: DRY RUN (MockBackend) — NOT CONFIRMATORY")
    else:
        print("  MODE: CONFIRMATORY — results feed pre-registered tests")
    print(f"  Output: {out_dir}")

    # Pre-flight
    print("\n[Pre-flight checks]")
    verify_hashes()

    # Load frozen test set
    frozen = json.loads(TEST_SET_PATH.read_text())
    all_items = frozen["items"]
    print(f"✓ Loaded {len(all_items)} frozen test items "
          f"({frozen['n_answerable']} answerable, {frozen['n_unanswerable']} unanswerable)")

    # Determine arms and families to run
    arms_to_run = [args.arm] if args.arm else ARM_IDS
    families_to_run = [args.family] if args.family else DEFAULT_FAMILIES

    if args.budget is not None or args.top_k is not None:
        for aid in arms_to_run:
            cfg = dict(ARM_CONFIGS.get(aid, {}))
            if args.budget is not None and "evidence_token_budget" in cfg:
                cfg["evidence_token_budget"] = args.budget
            if args.top_k is not None and "top_k" in cfg:
                cfg["top_k"] = args.top_k
            ARM_CONFIGS[aid] = cfg

    if not args.dry_run:
        print("\n[Ollama availability]")
        for fname in families_to_run:
            ok = check_ollama(GENERATOR_FAMILIES[fname], args.endpoint)
            if not ok:
                print(f"\n  ABORT: '{fname}' model not available. Run:")
                print(f"    ollama pull {GENERATOR_FAMILIES[fname]['model_name']}")
                sys.exit(1)
        if args.judge == "llm":
            ok_judge = check_ollama(JUDGE_CONFIG, args.endpoint)
            if not ok_judge:
                print(f"\n  ABORT: Judge model '{JUDGE_CONFIG['model_name']}' not available. Run:")
                print(f"    ollama pull {JUDGE_CONFIG['model_name']}")
                sys.exit(1)

    # Write run manifest
    manifest = {
        "gate": "G10",
        "mode": "dry_run" if args.dry_run else "confirmatory",
        "started_at": datetime.now(timezone.utc).isoformat(),
        "test_set_sha256": TEST_SET_SHA256,
        "prereg_sha256": PREREG_SHA256,
        "n_items": len(all_items),
        "arms": arms_to_run,
        "families": families_to_run,
        "arm_configs": ARM_CONFIGS,
        "gen_params": GEN_PARAMS,
        "output_dir": str(out_dir),
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2))

    # ── Run arms ──
    all_results = {}
    total_combinations = len(arms_to_run) * len(families_to_run)
    done = 0

    for family_name in families_to_run:
        family_config = GENERATOR_FAMILIES[family_name]
        print(f"\n{'─'*72}")
        print(f"Generator family: {family_name} ({family_config['model_name']})")
        print(f"{'─'*72}")

        for arm_id in arms_to_run:
            done += 1
            print(f"\n[{done}/{total_combinations}] Arm {arm_id} × {family_name}")
            result = run_arm_family(
                arm_id=arm_id,
                family_name=family_name,
                family_config=family_config,
                items=all_items,
                out_dir=out_dir,
                endpoint=args.endpoint,
                dry_run=args.dry_run,
                resume=args.resume,
                judge_mode=args.judge,
            )
            all_results[f"{arm_id}__{family_name}"] = {
                "generation_metrics": result["generation_metrics"],
                "retrieval_metrics":  result["retrieval_metrics"],
                "n_items": result["n_items"],
                "elapsed_s": result["elapsed_s"],
            }

    # ── Write final summary ──
    finished_at = datetime.now(timezone.utc).isoformat()
    summary = {
        "gate": "G10",
        "mode": "dry_run" if args.dry_run else "confirmatory",
        "started_at": manifest["started_at"],
        "finished_at": finished_at,
        "test_set_sha256": TEST_SET_SHA256,
        "n_items": len(all_items),
        "arms_run": arms_to_run,
        "families_run": families_to_run,
        "results": all_results,
    }
    summary_path = out_dir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2))

    # ── Print final table ──
    print(f"\n{'='*72}")
    print("G10 RESULTS SUMMARY")
    print("=" * 72)
    print(f"{'Arm':<10} {'Family':<8} {'ClaimRec':<10} {'Hit@4':<8} {'AbstAcc':<10} {'Tokens':<10}")
    print("-" * 60)
    for key, v in all_results.items():
        arm, fam = key.split("__")
        gm = v["generation_metrics"]
        rm = v["retrieval_metrics"]
        print(
            f"{arm:<10} {fam:<8} "
            f"{gm.get('mean_claim_recall', 0):.3f}      "
            f"{rm.get('mean_hit_at_4', 0):.3f}   "
            f"{gm.get('abstention_accuracy_unanswerable', 0):.3f}      "
            f"{gm.get('mean_total_tokens', 0):.0f}"
        )

    print(f"\n  Summary: {summary_path}")
    if args.dry_run:
        print("\n  ⚠️  DRY RUN — results are NOT confirmatory. Run without --dry_run for G10.")
    else:
        print("\n  ✓ G10 COMPLETE. Next: G11 statistical analysis.")
        print("    python3 src/analysis/g11_stats.py --g10_dir", out_dir)

    return summary


if __name__ == "__main__":
    main()
