"""
Compute calibration and budget planner for Gate G1.5.
Computes token counts, runtime estimates, and GPU-hour allocations across study phases.
"""

import json
from dataclasses import asdict, dataclass
from typing import Dict


@dataclass
class ComputeProfile:
    model_name: str
    size_params: str
    quantization: str
    ram_footprint_gb: float
    local_speed_tok_s: float
    kaggle_speed_tok_s: float


PROFILES = {
    "llama_3b": ComputeProfile("Llama-3.2-3B-Instruct", "3B", "Q4_K_M", 2.2, 35.0, 120.0),
    "qwen_3b": ComputeProfile("Qwen2.5-3B-Instruct", "3B", "Q4_K_M", 2.0, 38.0, 125.0),
    "llama_8b": ComputeProfile("Llama-3.1-8B-Instruct", "8B", "Q4_K_M", 4.9, 14.0, 65.0),
    "qwen_7b": ComputeProfile("Qwen2.5-7B-Instruct", "7B", "Q4_K_M", 4.5, 16.0, 70.0),
    "mistral_7b": ComputeProfile("Mistral-7B-Instruct-v0.3", "7B", "Q4_K_M", 4.5, 15.0, 68.0),
}


def calculate_query_workload():
    """
    Computes total query volume across all research questions:
    - RQ1 static benchmark: 110 items * 6 arms = 660 queries / generator
    - RQ2 freshness benchmark: 40 change events * 3 probes = 120 probes * 3 refresh policies * 4 arms (A, A+, B, C) = 1,440 queries / generator
    - RQ5 slices: evaluated within RQ1 and RQ2 queries
    - Secondary LLM judge: ~1,000 sampled responses evaluated
    """
    static_per_gen = 110 * 6
    freshness_per_gen = 40 * 3 * 3 * 4  # 120 probes * 3 policies * 4 arms
    total_per_gen = static_per_gen + freshness_per_gen
    
    total_gen_queries = total_per_gen * 2  # 2 distinct generator families
    judge_queries = 1000

    # Average tokens per query (prompt ~600, completion ~250)
    avg_tokens_per_gen_query = 850
    avg_tokens_per_judge_query = 700

    total_gen_tokens = total_gen_queries * avg_tokens_per_gen_query
    total_judge_tokens = judge_queries * avg_tokens_per_judge_query
    total_tokens = total_gen_tokens + total_judge_tokens

    return {
        "static_queries_per_gen": static_per_gen,
        "freshness_queries_per_gen": freshness_per_gen,
        "total_queries_per_gen": total_per_gen,
        "total_generator_queries": total_gen_queries,
        "judge_queries": judge_queries,
        "total_queries_all": total_gen_queries + judge_queries,
        "total_tokens": total_tokens,
        "total_tokens_millions": round(total_tokens / 1e6, 3),
    }


def estimate_runtime(tokens: int, speed_tok_s: float) -> dict:
    total_seconds = tokens / speed_tok_s
    hours = total_seconds / 3600.0
    return {
        "seconds": round(total_seconds, 1),
        "hours": round(hours, 2),
    }


def generate_calibration_report():
    workload = calculate_query_workload()
    print("=== Compute Workload Breakdown ===")
    print(f"Total Generator Queries: {workload['total_generator_queries']} ({workload['total_queries_per_gen']} per model family)")
    print(f"Total Judge Queries: {workload['judge_queries']}")
    print(f"Total Queries: {workload['total_queries_all']}")
    print(f"Total Tokens: {workload['total_tokens']:,} (~{workload['total_tokens_millions']} M tokens)\n")

    print("=== Runtime Estimates by Model Tier ===")
    print(f"{'Model Profile':<22} | {'RAM (GB)':<8} | {'Local Speed':<12} | {'Local Time':<12} | {'Kaggle Speed':<12} | {'Kaggle Time'}")
    print("-" * 90)

    for key, p in PROFILES.items():
        # Half of generator tokens for each of the 2 generators, or judge tokens for mistral
        toks = (workload['total_tokens'] - 700000) / 2 if "mistral" not in key else 700000
        loc = estimate_runtime(toks, p.local_speed_tok_s)
        kag = estimate_runtime(toks, p.kaggle_speed_tok_s)
        print(f"{p.model_name:<22} | {p.ram_footprint_gb:<8.1f} | {p.local_speed_tok_s:<4.0f} tok/s    | {loc['hours']:<5.1f} hours    | {p.kaggle_speed_tok_s:<4.0f} tok/s     | {kag['hours']:<4.1f} GPU-hours")


if __name__ == "__main__":
    generate_calibration_report()
