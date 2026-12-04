#!/usr/bin/env python3
"""
kappa_calculator.py — Compute Cohen's κ, Gwet's AC₁, and Pₒ for inter-rater agreement.

Usage:
  python3 src/analysis/kappa_calculator.py \
      --rater1 data/benchmark/rater1_verdicts.json \
      --rater2 data/benchmark/rater2_verdicts.json \
      --output data/benchmark/kappa_results.json

Each verdict file must be a JSON list of objects with fields:
  { "item_id": str, "verdict": "ANSWERABLE" | "UNANSWERABLE" }

Gate G3 thresholds (preregistration §5.2):
  Cohen's κ  ≥ 0.70
  Gwet's AC₁ ≥ 0.75
  Pₒ         ≥ 0.85
"""

import argparse
import json
import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# Core agreement functions (pure NumPy-free — stdlib only)
# ---------------------------------------------------------------------------

def load_verdicts(path: str) -> dict[str, str]:
    """Load verdict file and return {item_id: verdict}."""
    data = json.loads(Path(path).read_text())
    if isinstance(data, dict) and "verdicts" in data:
        data = data["verdicts"]
    return {v["item_id"]: v["verdict"].upper() for v in data}


def compute_agreement(r1: dict[str, str], r2: dict[str, str]) -> dict:
    """
    Compute Pₒ (observed agreement), Cohen's κ, and Gwet's AC₁.

    Both raters must have rated the same item_ids; mismatches are reported as
    errors but analysis continues on the intersection.
    """
    ids1, ids2 = set(r1), set(r2)
    only_r1 = ids1 - ids2
    only_r2 = ids2 - ids1
    common = sorted(ids1 & ids2)

    warnings = []
    if only_r1:
        warnings.append(f"Items in rater1 only (n={len(only_r1)}): {sorted(only_r1)[:5]}{'…' if len(only_r1)>5 else ''}")
    if only_r2:
        warnings.append(f"Items in rater2 only (n={len(only_r2)}): {sorted(only_r2)[:5]}{'…' if len(only_r2)>5 else ''}")

    if not common:
        raise ValueError("No items in common between rater1 and rater2.")

    n = len(common)

    # Category counts
    categories = sorted(set(r1.values()) | set(r2.values()))
    # Confusion matrix: matrix[r1_cat][r2_cat] = count
    matrix = {c1: {c2: 0 for c2 in categories} for c1 in categories}
    agree = 0
    for iid in common:
        a, b = r1[iid], r2[iid]
        # Extend matrix for unseen categories
        for cat in (a, b):
            if cat not in matrix:
                matrix[cat] = {c: 0 for c in categories}
            for c in matrix:
                if cat not in matrix[c]:
                    matrix[c][cat] = 0
        matrix[a][b] += 1
        if a == b:
            agree += 1

    # Observed agreement
    p_o = agree / n

    # Marginal frequencies for Cohen's κ
    row_totals = {c: sum(matrix[c].values()) for c in matrix}
    col_totals = {c: sum(matrix[r][c] for r in matrix) for c in categories}

    # Cohen's κ
    p_e_cohen = sum(
        (row_totals.get(c, 0) / n) * (col_totals.get(c, 0) / n)
        for c in categories
    )
    if abs(1 - p_e_cohen) < 1e-12:
        kappa_cohen = 1.0  # perfect agreement, denominator is 0
    else:
        kappa_cohen = (p_o - p_e_cohen) / (1 - p_e_cohen)

    # Gwet's AC₁
    # π_k = (marginal_r1_k/n + marginal_r2_k/n) / 2
    q = len(categories)
    if q < 2:
        ac1 = 1.0  # trivial: only one category observed
    else:
        pi = {
            c: ((row_totals.get(c, 0) / n) + (col_totals.get(c, 0) / n)) / 2
            for c in categories
        }
        p_e_gwet = (1 / (q - 1)) * sum(pi[c] * (1 - pi[c]) for c in categories)
        if abs(1 - p_e_gwet) < 1e-12:
            ac1 = 1.0
        else:
            ac1 = (p_o - p_e_gwet) / (1 - p_e_gwet)

    # Thresholds
    KAPPA_THRESHOLD = 0.70
    AC1_THRESHOLD = 0.75
    PO_THRESHOLD = 0.85

    kappa_pass = kappa_cohen >= KAPPA_THRESHOLD
    ac1_pass = ac1 >= AC1_THRESHOLD
    po_pass = p_o >= PO_THRESHOLD
    gate_pass = kappa_pass and ac1_pass and po_pass

    # Discordant items
    discordant = [
        {"item_id": iid, "rater1": r1[iid], "rater2": r2[iid]}
        for iid in common
        if r1[iid] != r2[iid]
    ]

    result = {
        "n_items_rated": n,
        "n_agree": agree,
        "n_disagree": len(discordant),
        "p_o": round(p_o, 4),
        "cohen_kappa": round(kappa_cohen, 4),
        "gwet_ac1": round(ac1, 4),
        "p_e_cohen": round(p_e_cohen, 4),
        "p_e_gwet": round(p_e_gwet if q >= 2 else 1.0, 4),
        "categories": categories,
        "thresholds": {
            "cohen_kappa": KAPPA_THRESHOLD,
            "gwet_ac1": AC1_THRESHOLD,
            "p_o": PO_THRESHOLD,
        },
        "gate_checks": {
            "cohen_kappa_pass": kappa_pass,
            "gwet_ac1_pass": ac1_pass,
            "p_o_pass": po_pass,
            "all_pass": gate_pass,
        },
        "discordant_items": discordant,
        "warnings": warnings,
        "gate_G3_pass": gate_pass,
    }
    return result


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Inter-rater agreement for Gate G3")
    parser.add_argument("--rater1", required=True, help="Path to rater1 verdicts JSON")
    parser.add_argument("--rater2", required=True, help="Path to rater2 verdicts JSON")
    parser.add_argument("--output", default="data/benchmark/kappa_results.json",
                        help="Output path for results JSON")
    args = parser.parse_args()

    r1 = load_verdicts(args.rater1)
    r2 = load_verdicts(args.rater2)
    result = compute_agreement(r1, r2)

    # Pretty print
    print("=" * 60)
    print("INTER-RATER AGREEMENT — Gate G3 §5.2")
    print("=" * 60)
    print(f"  Items rated:        {result['n_items_rated']}")
    print(f"  Agreed:             {result['n_agree']}")
    print(f"  Disagreed:          {result['n_disagree']}")
    print(f"  Pₒ (observed):      {result['p_o']:.4f}  {'✓ PASS' if result['gate_checks']['p_o_pass'] else '✗ FAIL'} (≥{result['thresholds']['p_o']})")
    print(f"  Cohen's κ:          {result['cohen_kappa']:.4f}  {'✓ PASS' if result['gate_checks']['cohen_kappa_pass'] else '✗ FAIL'} (≥{result['thresholds']['cohen_kappa']})")
    print(f"  Gwet's AC₁:         {result['gwet_ac1']:.4f}  {'✓ PASS' if result['gate_checks']['gwet_ac1_pass'] else '✗ FAIL'} (≥{result['thresholds']['gwet_ac1']})")
    print("-" * 60)
    gate_label = "✓ GATE G3 AGREEMENT CHECK PASSED" if result["gate_G3_pass"] else "✗ GATE G3 AGREEMENT CHECK FAILED — revise guidelines and re-annotate"
    print(f"  {gate_label}")
    print("=" * 60)

    if result["warnings"]:
        print("\nWARNINGS:")
        for w in result["warnings"]:
            print(f"  ! {w}")

    if result["discordant_items"]:
        print(f"\nDISCORDANT ITEMS (n={len(result['discordant_items'])}) — must adjudicate:")
        for d in result["discordant_items"]:
            print(f"  {d['item_id']:40s}  rater1={d['rater1']:14s}  rater2={d['rater2']}")

    # Save JSON
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2))
    print(f"\nResults saved to: {out_path}")

    sys.exit(0 if result["gate_G3_pass"] else 1)


if __name__ == "__main__":
    main()
