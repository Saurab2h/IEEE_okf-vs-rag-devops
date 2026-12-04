#!/usr/bin/env python3
"""
Gate G11: Pre-Registered Statistical Analysis (RQ1, RQ5a, RQ5c)
===============================================================
Reads G10 confirmatory evaluation outputs (`predictions_arm_<arm>_family_<fam>.json`)
and computes the exact pre-registered statistical tests from `docs/preregistration.md`:
  - RQ1: Exact paired McNemar tests for 4 planned contrasts (A+ vs B, A+ vs C, B vs C, A vs A+)
         with Holm step-down correction (alpha_family = 0.05) + Cochran's Q omnibus (descriptive)
         + Uncorrected 90% paired CI for equivalence ([-10 pp, +10 pp] margin).
  - RQ5a: Exact Clopper-Pearson 95% CIs for correct abstention on unanswerable items (descriptive).
  - RQ5c: Exact paired McNemar test for Arm A+ vs Arm B over-refusal on answerable items (alpha = 0.05).

Pure Python standard library implementation (no scipy dependency required).

Usage:
  PYTHONPATH=. python3 src/analysis/g11_stats.py --g10_dir runs/g10_confirmatory_<timestamp>
"""

import argparse
import json
import math
import random
import sys
from pathlib import Path
from typing import Dict, List, Tuple


PLANNED_RQ1_CONTRASTS = [
    ("A+", "B"),
    ("A+", "C"),
    ("B", "C"),
    ("A", "A+"),
]


def exact_binom_two_sided(k: int, n: int, p: float = 0.5) -> float:
    """Two-sided exact binomial test p-value for Pr(X = k) under Bin(n, p)."""
    if n == 0:
        return 1.0
    p_obs = math.comb(n, k) * (p ** k) * ((1.0 - p) ** (n - k))
    total = 0.0
    for i in range(n + 1):
        pi = math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i))
        if pi <= p_obs + 1e-12:
            total += pi
    return min(1.0, total)


def exact_mcnemar(y1: List[int], y2: List[int]) -> Dict[str, float]:
    """
    Exact paired McNemar test on binary outcomes y1, y2 in {0, 1}.
    Returns b (1->0), c (0->1), p1, p2, delta (p1 - p2), and exact two-sided p_value.
    """
    assert len(y1) == len(y2), "Paired arrays must have equal length"
    n = len(y1)
    if n == 0:
        return {"n": 0, "b": 0, "c": 0, "p1": 0.0, "p2": 0.0, "delta": 0.0, "p_value": 1.0}

    b = sum(1 for a, d in zip(y1, y2) if a == 1 and d == 0)
    c = sum(1 for a, d in zip(y1, y2) if a == 0 and d == 1)
    p1 = sum(y1) / n
    p2 = sum(y2) / n
    p_val = exact_binom_two_sided(min(b, c), b + c, 0.5) if (b + c) > 0 else 1.0
    return {
        "n": n,
        "b": b,
        "c": c,
        "p1": round(p1, 4),
        "p2": round(p2, 4),
        "delta": round(p1 - p2, 4),
        "p_value": p_val,
    }


def holm_step_down(p_values: List[float], alpha: float = 0.05) -> List[Dict[str, float]]:
    """Apply Holm-Bonferroni step-down correction to a list of p-values."""
    m = len(p_values)
    indexed = sorted(enumerate(p_values), key=lambda x: x[1])
    results = [None] * m
    prev_adj = 0.0
    rejected_so_far = True
    for rank, (orig_idx, p) in enumerate(indexed):
        mult = m - rank
        adj_p = min(1.0, max(prev_adj, p * mult))
        prev_adj = adj_p
        thresh = alpha / mult
        reject = rejected_so_far and (p <= thresh)
        if not reject:
            rejected_so_far = False
        results[orig_idx] = {
            "raw_p": p,
            "holm_adj_p": adj_p,
            "holm_threshold": thresh,
            "reject_null": reject,
        }
    return results


def paired_diff_90_ci(y1: List[int], y2: List[int]) -> Tuple[float, float]:
    """
    Two-sided 90% Wald/Agresti-style paired difference CI for delta = p1 - p2
    (z_0.95 = 1.6448536).
    """
    n = len(y1)
    if n == 0:
        return (0.0, 0.0)
    b = sum(1 for a, d in zip(y1, y2) if a == 1 and d == 0)
    c = sum(1 for a, d in zip(y1, y2) if a == 0 and d == 1)
    delta = (b - c) / n
    # Variance of paired difference: ((b + c) - (b - c)^2 / n) / n^2
    var = max(0.0, ((b + c) - ((b - c) ** 2) / n) / (n ** 2))
    se = math.sqrt(var)
    z = 1.6448536269514722
    return (round(delta - z * se, 4), round(delta + z * se, 4))


def _beta_cdf_int(x: float, a: int, b: int) -> float:
    """
    Exact regularized incomplete beta I_x(a, b) for positive integers a, b
    via binomial sum: I_x(a, b) = sum_{j=a}^{a+b-1} C(a+b-1, j) x^j (1-x)^{a+b-1-j}.
    """
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    n = a + b - 1
    total = 0.0
    for j in range(a, n + 1):
        total += math.comb(n, j) * (x ** j) * ((1.0 - x) ** (n - j))
    return min(1.0, max(0.0, total))


def clopper_pearson_95_ci(k: int, n: int, alpha: float = 0.05) -> Tuple[float, float]:
    """Exact Clopper-Pearson (1 - alpha) confidence interval for binomial proportion k/n."""
    if n == 0:
        return (0.0, 1.0)
    if k == 0:
        low = 0.0
    else:
        lo, hi = 0.0, 1.0
        target = alpha / 2.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if _beta_cdf_int(mid, k, n - k + 1) < target:
                lo = mid
            else:
                hi = mid
        low = 0.5 * (lo + hi)

    if k == n:
        high = 1.0
    else:
        lo, hi = 0.0, 1.0
        target = 1.0 - alpha / 2.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if _beta_cdf_int(mid, k + 1, n - k) < target:
                lo = mid
            else:
                hi = mid
        high = 0.5 * (lo + hi)

    return (round(low, 4), round(high, 4))


def cochrans_q(matrix: List[List[int]]) -> Dict[str, float]:
    """
    Cochran's Q statistic across k >= 2 arms (columns) on n items (rows).
    matrix[i][j] in {0, 1} for item i, arm j.
    """
    if not matrix or not matrix[0]:
        return {"Q": 0.0, "df": 0, "n": 0, "k": 0}
    n = len(matrix)
    k = len(matrix[0])
    col_sums = [sum(matrix[i][j] for i in range(n)) for j in range(k)]
    row_sums = [sum(matrix[i][j] for j in range(k)) for i in range(n)]
    T_bar = sum(col_sums) / k
    denom = k * sum(row_sums) - sum(r * r for r in row_sums)
    if denom == 0:
        return {"Q": 0.0, "df": k - 1, "n": n, "k": k}
    num = k * (k - 1) * sum((c - T_bar) ** 2 for c in col_sums)
    return {"Q": round(num / denom, 4), "df": k - 1, "n": n, "k": k}


def analyze_g10_directory(g10_dir: Path) -> Dict[str, object]:
    """Load G10 prediction files and run pre-registered RQ1, RQ5a, RQ5c analyses per family."""
    pred_files = sorted(g10_dir.glob("predictions_arm_*_family_*.json"))
    if not pred_files:
        raise FileNotFoundError(f"No G10 prediction files found in {g10_dir}")

    by_family: Dict[str, Dict[str, dict]] = {}
    for pf in pred_files:
        data = json.loads(pf.read_text())
        fam = data["family"]
        arm = data["arm_id"]
        by_family.setdefault(fam, {})[arm] = data

    report = {
        "gate": "G11",
        "g10_dir": str(g10_dir),
        "families": {},
    }

    for fam, arms_data in by_family.items():
        fam_out = {"rq1": {}, "rq5a": {}, "rq5c": {}}

        # Map item_id -> binary correctness (claim_recall >= 1.0) & abstention
        item_maps = {}
        for arm, data in arms_data.items():
            evals = data.get("item_evaluations", [])
            item_maps[arm] = {e["item_id"]: e for e in evals}

        # Answerable & unanswerable item IDs from any arm
        any_arm = next(iter(item_maps.values()))
        ans_ids = sorted(iid for iid, e in any_arm.items() if e["is_answerable"])
        unans_ids = sorted(iid for iid, e in any_arm.items() if not e["is_answerable"])

        # RQ1: 4 planned contrasts
        raw_ps = []
        contrast_stats = []
        for a1, a2 in PLANNED_RQ1_CONTRASTS:
            if a1 in item_maps and a2 in item_maps:
                y1 = [1 if item_maps[a1][iid]["claim_recall"] >= 0.999 else 0 for iid in ans_ids]
                y2 = [1 if item_maps[a2][iid]["claim_recall"] >= 0.999 else 0 for iid in ans_ids]
                st = exact_mcnemar(y1, y2)
                ci90 = paired_diff_90_ci(y1, y2)
                equiv = (ci90[0] >= -0.10) and (ci90[1] <= 0.10)
                st["contrast"] = f"{a1} vs {a2}"
                st["ci90"] = list(ci90)
                st["equivalent_within_10pp"] = equiv
                raw_ps.append(st["p_value"])
                contrast_stats.append(st)

        if contrast_stats:
            holm_res = holm_step_down(raw_ps, alpha=0.05)
            for st, hr in zip(contrast_stats, holm_res):
                st.update(hr)
        fam_out["rq1"]["contrasts"] = contrast_stats

        # Cochran's Q across A, A+, B, C
        q_arms = [a for a in ["A", "A+", "B", "C"] if a in item_maps]
        if len(q_arms) >= 2 and ans_ids:
            mat = [
                [1 if item_maps[a][iid]["claim_recall"] >= 0.999 else 0 for a in q_arms]
                for iid in ans_ids
            ]
            q_res = cochrans_q(mat)
            q_res["arms"] = q_arms
            fam_out["rq1"]["cochrans_q"] = q_res

        # RQ5a: Unanswerable abstention (descriptive Clopper-Pearson 95% CI)
        for arm, imap in sorted(item_maps.items()):
            n_u = len(unans_ids)
            k_u = sum(1 for iid in unans_ids if imap[iid]["abstained"])
            rate = round(k_u / n_u, 4) if n_u else 0.0
            ci = clopper_pearson_95_ci(k_u, n_u, alpha=0.05)
            fam_out["rq5a"][arm] = {"k": k_u, "n": n_u, "rate": rate, "ci95": list(ci)}

        # RQ5c: Over-refusal (A+ vs B on answerable items)
        if "A+" in item_maps and "B" in item_maps and ans_ids:
            o1 = [1 if item_maps["A+"][iid]["abstained"] else 0 for iid in ans_ids]
            o2 = [1 if item_maps["B"][iid]["abstained"] else 0 for iid in ans_ids]
            fam_out["rq5c"]["A+ vs B"] = exact_mcnemar(o1, o2)

        report["families"][fam] = fam_out

    return report


def main():
    parser = argparse.ArgumentParser(description="Gate G11: Pre-Registered Statistical Analysis")
    parser.add_argument("--g10_dir", required=True, help="Path to G10 output directory")
    parser.add_argument("--output", default=None, help="Output JSON path (default: <g10_dir>/g11_stats.json)")
    args = parser.parse_args()

    g10_dir = Path(args.g10_dir)
    report = analyze_g10_directory(g10_dir)
    out_path = Path(args.output) if args.output else (g10_dir / "g11_stats.json")
    out_path.write_text(json.dumps(report, indent=2))
    print(f"G11 statistical analysis written to {out_path}")


if __name__ == "__main__":
    main()
