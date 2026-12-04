#!/usr/bin/env python3
"""
RQ4: Maintenance Economics & 2D Break-Even Model Over (N, Q)
=============================================================
Computes total generative LLM tokens per arm under docs/preregistration.md §1.2:
  TotalTokens_arm(N, Q) = T_setup^arm + N * T_change^arm + Q * T_query^arm

Reads empirical T_query from runs/g10_confirmatory_final/summary.json and
(when available) T_change from runs/rq2_change_probes/rq2_summary_<family>.json.
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))


def total_tokens(t_setup: float, t_change: float, t_query: float, n_changes: int, q_queries: int) -> float:
    return t_setup + n_changes * t_change + q_queries * t_query


def compute_2d_breakeven(
    g10_summary_path: Path,
    rq2_summary_path: Path = None,
    n_grid: List[int] = None,
    q_grid: List[int] = None,
) -> Dict[str, Any]:
    g10 = json.loads(g10_summary_path.read_text())
    n_grid = n_grid or [0, 10, 25, 40, 100, 250]
    q_grid = q_grid or [50, 100, 250, 500, 1000, 5000]

    # Empirical mean query tokens per arm (averaged across families)
    t_query_by_arm: Dict[str, List[float]] = {}
    for key, val in g10["results"].items():
        arm, _ = key.split("__")
        t_query_by_arm.setdefault(arm, []).append(val["generation_metrics"]["mean_total_tokens"])
    mean_t_query = {arm: round(sum(vs) / len(vs), 2) for arm, vs in t_query_by_arm.items()}

    # Setup & per-change tokens (from OKF bundle / RQ2 logs if present, else deterministic proxy)
    t_setup = {"A": 0.0, "A+": 0.0, "B": 0.0, "B_plain": 0.0, "C": 0.0}
    okf_dir = ROOT / "data/okf_bundle/concepts"
    if okf_dir.exists():
        okf_tokens = sum(max(1, len(p.read_text()) // 4) for p in okf_dir.glob("*.okf.md"))
        t_setup["B"] = float(okf_tokens)
        t_setup["B_plain"] = float(okf_tokens)
        t_setup["C"] = float(okf_tokens)

    t_change = {"A": 0.0, "A+": 0.0, "B": 800.0, "B_plain": 600.0, "C": 800.0}
    if rq2_summary_path and rq2_summary_path.exists():
        rq2 = json.loads(rq2_summary_path.read_text())
        ev_toks = [e["b_refresh_tokens"] for e in rq2.get("events", []) if "b_refresh_tokens" in e]
        if ev_toks:
            t_change["B"] = round(sum(ev_toks) / len(ev_toks), 2)
            t_change["C"] = t_change["B"]

    grid = []
    for n_chg in n_grid:
        for q_qry in q_grid:
            costs = {
                arm: round(total_tokens(t_setup[arm], t_change[arm], mean_t_query.get(arm, 0.0), n_chg, q_qry), 1)
                for arm in ["A", "A+", "B", "B_plain", "C"]
                if arm in mean_t_query
            }
            winner = min(costs, key=costs.get)
            grid.append({
                "N_changes": n_chg,
                "Q_queries": q_qry,
                "total_tokens": costs,
                "lowest_token_arm": winner,
            })

    # Exact break-even query counts at N=40 changes (B vs A+ and B vs A)
    def _breakeven_q(okf_arm: str, rag_arm: str, n_chg: int = 40) -> float:
        fixed_diff = (t_setup[okf_arm] + n_chg * t_change[okf_arm]) - (t_setup[rag_arm] + n_chg * t_change[rag_arm])
        per_q_save = mean_t_query.get(rag_arm, 0.0) - mean_t_query.get(okf_arm, 0.0)
        if per_q_save <= 0:
            return float("inf")
        return round(fixed_diff / per_q_save, 1)

    breakeven_n40 = {
        "B_vs_A_plus": _breakeven_q("B", "A+", 40),
        "B_vs_A": _breakeven_q("B", "A", 40),
        "C_vs_A_plus": _breakeven_q("C", "A+", 40),
        "C_vs_A": _breakeven_q("C", "A", 40),
    }

    return {
        "gate": "RQ4",
        "mean_t_query": mean_t_query,
        "t_setup": t_setup,
        "t_change": t_change,
        "breakeven_n40_queries": breakeven_n40,
        "breakeven_grid": grid,
    }


def main():
    parser = argparse.ArgumentParser(description="Compute RQ4 2D (N, Q) maintenance economics")
    parser.add_argument("--g10_summary", default="runs/g10_confirmatory_final/summary.json")
    parser.add_argument("--rq2_summary", default="runs/rq2_change_probes/rq2_summary_llama.json")
    parser.add_argument("--output", default="runs/g10_confirmatory_final/rq4_economics.json")
    args = parser.parse_args()

    rq2_p = ROOT / args.rq2_summary if args.rq2_summary else None
    res = compute_2d_breakeven(ROOT / args.g10_summary, rq2_p)
    out_p = ROOT / args.output
    out_p.write_text(json.dumps(res, indent=2))
    print(f"RQ4 economics written to {out_p} | mean_t_query={res['mean_t_query']}")


if __name__ == "__main__":
    main()
