#!/usr/bin/env python3
"""
benchmark_inference.py — MEASURE actual inference throughput on this machine.

Run this script AFTER installing Ollama and pulling the candidate models.
It prints measured tokens/second for each model on THIS hardware.

Usage (run from project root):
    ollama serve &        # Start Ollama daemon
    python src/analysis/benchmark_inference.py

Output is saved to runs/calibration/inference_benchmark.json.
The G1.5 gate report cannot be finalized until this script's output is recorded.

AGENTS.md honesty rule: Do NOT use estimated values in the gate report.
Run this script and paste its output.
"""

import hashlib
import json
import os
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional

try:
    import requests
except ImportError:
    print("ERROR: 'requests' not installed. Run: pip install requests")
    sys.exit(1)

OLLAMA_BASE = os.environ.get("OLLAMA_HOST", "http://localhost:11434")

# Candidate models for G1.5 calibration
CANDIDATE_MODELS = [
    {"name": "llama3.2:3b",   "family": "llama",   "size_class": "3B"},
    {"name": "qwen2.5:3b",    "family": "qwen",    "size_class": "3B"},
    {"name": "llama3.1:8b",   "family": "llama",   "size_class": "8B"},
    {"name": "qwen2.5:7b",    "family": "qwen",    "size_class": "7B"},
    {"name": "mistral:7b",    "family": "mistral", "size_class": "7B"},
]

# Standard benchmark prompt (~150 tokens prompt → ~100 token completion)
BENCH_PROMPT = """You are a DevOps assistant. Answer concisely.

Question: What command do you use to investigate a Kubernetes pod stuck in CrashLoopBackOff status, and what key fields should you examine in the output?

Answer:"""

BENCH_RUNS = 3  # Average over 3 runs to reduce variance


@dataclass
class ModelBenchResult:
    model_name: str
    model_digest: str  # sha256 from Ollama
    family: str
    size_class: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    latency_s: float
    tokens_per_second: float
    runs: int
    available: bool
    error: Optional[str] = None


def check_ollama_running() -> bool:
    try:
        r = requests.get(f"{OLLAMA_BASE}/api/tags", timeout=5)
        return r.status_code == 200
    except Exception:
        return False


def get_model_digest(model_name: str) -> str:
    """Fetch the actual SHA256 digest from the local Ollama library."""
    try:
        r = requests.post(f"{OLLAMA_BASE}/api/show", json={"name": model_name}, timeout=10)
        if r.status_code == 200:
            data = r.json()
            # Ollama returns model details including digest
            return data.get("details", {}).get("digest", data.get("digest", "UNAVAILABLE"))
        return f"HTTP_{r.status_code}"
    except Exception as e:
        return f"ERROR:{e}"


def benchmark_model(model_name: str, n_runs: int = BENCH_RUNS) -> Dict:
    latencies = []
    prompt_toks = []
    completion_toks = []
    digest = get_model_digest(model_name)

    for run in range(n_runs):
        try:
            payload = {
                "model": model_name,
                "prompt": BENCH_PROMPT,
                "stream": False,
                "options": {
                    "temperature": 0.0,
                    "seed": 42,
                    "num_predict": 128,
                }
            }
            t0 = time.perf_counter()
            r = requests.post(f"{OLLAMA_BASE}/api/generate", json=payload, timeout=300)
            elapsed = time.perf_counter() - t0
            r.raise_for_status()
            data = r.json()
            latencies.append(elapsed)
            prompt_toks.append(data.get("prompt_eval_count", 0))
            completion_toks.append(data.get("eval_count", 0))
        except Exception as e:
            return {"available": False, "error": str(e), "digest": digest}

    avg_latency = sum(latencies) / len(latencies)
    avg_prompt = sum(prompt_toks) / len(prompt_toks)
    avg_completion = sum(completion_toks) / len(completion_toks)
    avg_total = avg_prompt + avg_completion
    tps = avg_completion / avg_latency if avg_latency > 0 else 0

    return {
        "available": True,
        "digest": digest,
        "prompt_tokens": round(avg_prompt),
        "completion_tokens": round(avg_completion),
        "total_tokens": round(avg_total),
        "latency_s": round(avg_latency, 3),
        "tokens_per_second": round(tps, 1),
        "runs": n_runs,
        "error": None,
    }


def compute_budget(tps: float, total_study_tokens: int, slack: float = 0.30) -> Dict:
    """Compute wall-time and GPU-hour budget with stated slack."""
    tokens_with_slack = total_study_tokens * (1 + slack)
    seconds = tokens_with_slack / tps if tps > 0 else float("inf")
    hours = seconds / 3600
    kaggle_weeks = hours / 30  # 30 GPU-h/week free
    return {
        "tokens_studied": total_study_tokens,
        "tokens_with_30pct_slack": round(tokens_with_slack),
        "wall_hours_local": round(hours, 2),
        "kaggle_gpu_hours": round(hours, 2),
        "kaggle_weeks_needed": round(kaggle_weeks, 2),
    }


def main():
    print("=" * 70)
    print("IEEE Project — G1.5 Inference Benchmark")
    print(f"Ollama endpoint: {OLLAMA_BASE}")
    print("=" * 70)

    if not check_ollama_running():
        print(
            "\nERROR: Ollama daemon not reachable at", OLLAMA_BASE,
            "\nInstall Ollama: https://ollama.com/download",
            "\nThen run: ollama serve",
            "\nThen pull models: ollama pull llama3.2:3b && ollama pull qwen2.5:3b",
            "\n  etc.",
        )
        sys.exit(1)

    results = []
    print(f"\n{'Model':<22} | {'Digest':<15} | {'tok/s':<8} | {'Latency(s)':<11} | {'Available'}")
    print("-" * 75)

    for m in CANDIDATE_MODELS:
        res = benchmark_model(m["name"])
        row = {
            "model_name": m["name"],
            "family": m["family"],
            "size_class": m["size_class"],
            **res,
        }
        results.append(row)
        digest_short = str(res.get("digest", "?"))[:12]
        tps = res.get("tokens_per_second", 0) if res["available"] else "N/A"
        lat = res.get("latency_s", "N/A") if res["available"] else "N/A"
        status = "✓" if res["available"] else f"✗ {res.get('error','')[:30]}"
        print(f"{m['name']:<22} | {digest_short:<15} | {str(tps):<8} | {str(lat):<11} | {status}")

    # Save results
    out_dir = Path("runs/calibration")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "inference_benchmark.json"
    with open(out_file, "w") as f:
        json.dump({"models": results, "bench_prompt_chars": len(BENCH_PROMPT), "runs_per_model": BENCH_RUNS}, f, indent=2)

    print(f"\n✓ Results saved to {out_file}")
    print("\nPaste this output into docs/gates/G1.5_compute_calibration.md before sealing the gate.")


if __name__ == "__main__":
    main()
