#!/usr/bin/env python3
"""
kappa_calculator.py — Inter-annotator agreement calculator for benchmark items.

Computes:
  - Percent Agreement (Po)
  - Cohen's Kappa (κ) with 95% bootstrap CI (10,000 replicates)
  - Gwet's AC1 (γ) with 95% bootstrap CI (10,000 replicates)

Implements the pre-registered 4-tier decision table (§5.3 of preregistration.md).

Usage:
    python data/benchmark/kappa_calculator.py <annotator_A.json> <annotator_B.json>

Each JSON file must be a list of objects with at minimum:
    {"item_id": "...", "difficulty": <int>, "required_claims": [...]}

The agreement variable is 'difficulty' (integer 1–3). Items are matched by item_id.

Exit codes:
    0 — High Agreement (Tier 1 or Tier 2 — benchmark can proceed)
    1 — Inadequate Agreement (STOP GATE triggered)
    2 — File/parse error
"""

import json
import sys
import os
import math

try:
    import numpy as np
    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False


# ---------------------------------------------------------------------------
# Agreement computation helpers
# ---------------------------------------------------------------------------

def load_annotations(path):
    """Load annotation file. Returns dict: item_id -> annotation dict."""
    if not os.path.isfile(path):
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        sys.exit(2)
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except json.JSONDecodeError as exc:
        print(f"ERROR: JSON parse error in {path}: {exc}", file=sys.stderr)
        sys.exit(2)
    if not isinstance(data, list):
        print("ERROR: File must contain a JSON list of items.", file=sys.stderr)
        sys.exit(2)
    return {item["item_id"]: item for item in data if "item_id" in item}


def extract_rating_pairs(ann_a, ann_b, field="difficulty"):
    """Return parallel lists (ratings_a, ratings_b) for items present in both."""
    common_ids = sorted(set(ann_a.keys()) & set(ann_b.keys()))
    if not common_ids:
        print("ERROR: No common item_ids found between the two files.", file=sys.stderr)
        sys.exit(2)

    ratings_a, ratings_b = [], []
    for iid in common_ids:
        va = ann_a[iid].get(field)
        vb = ann_b[iid].get(field)
        if va is None or vb is None:
            continue  # skip items missing the field in either annotation
        ratings_a.append(va)
        ratings_b.append(vb)
    return ratings_a, ratings_b, common_ids


def percent_agreement(a, b):
    """Compute Po = fraction of items where a[i] == b[i]."""
    n = len(a)
    if n == 0:
        return 0.0
    agree = sum(1 for x, y in zip(a, b) if x == y)
    return agree / n


def cohen_kappa(a, b):
    """Compute Cohen's kappa for two parallel rating lists (any hashable labels)."""
    n = len(a)
    if n == 0:
        return float("nan")

    categories = sorted(set(a) | set(b))
    po = percent_agreement(a, b)

    # Expected agreement Pe
    pe = 0.0
    for cat in categories:
        pa_k = sum(1 for x in a if x == cat) / n
        pb_k = sum(1 for y in b if y == cat) / n
        pe += pa_k * pb_k

    if pe >= 1.0:
        return 1.0  # edge case: all items same category
    return (po - pe) / (1.0 - pe)


def gwet_ac1(a, b):
    """Compute Gwet's AC1 for two parallel rating lists."""
    n = len(a)
    if n == 0:
        return float("nan")

    categories = sorted(set(a) | set(b))
    q = len(categories)
    po = percent_agreement(a, b)

    # Gwet's chance agreement formula
    # pi_k = (p_ak + p_bk) / 2  (marginal frequency for category k)
    # pe_gwet = sum_k pi_k * (1 - pi_k) / (q - 1)   [q categories]
    if q <= 1:
        return 1.0  # only one category, trivially perfect

    pe_gwet = 0.0
    for cat in categories:
        pa_k = sum(1 for x in a if x == cat) / n
        pb_k = sum(1 for y in b if y == cat) / n
        pi_k = (pa_k + pb_k) / 2.0
        pe_gwet += pi_k * (1.0 - pi_k)
    pe_gwet /= (q - 1)

    if pe_gwet >= 1.0:
        return 1.0
    return (po - pe_gwet) / (1.0 - pe_gwet)


def bootstrap_ci(a, b, stat_fn, n_boot=10000, ci=0.95, seed=42):
    """
    Bootstrap CI for stat_fn(a, b) using numpy only.
    Returns (lower, upper, se).
    """
    if not HAS_NUMPY:
        # Fallback: return NaN CI when numpy is unavailable
        return float("nan"), float("nan"), float("nan")

    rng = np.random.default_rng(seed)
    n = len(a)
    a_arr = np.array(a)
    b_arr = np.array(b)

    boot_stats = []
    for _ in range(n_boot):
        idx = rng.integers(0, n, size=n)
        boot_a = a_arr[idx].tolist()
        boot_b = b_arr[idx].tolist()
        boot_stats.append(stat_fn(boot_a, boot_b))

    boot_arr = np.array(boot_stats)
    alpha = 1.0 - ci
    lower = float(np.percentile(boot_arr, 100 * alpha / 2))
    upper = float(np.percentile(boot_arr, 100 * (1 - alpha / 2)))
    se = float(np.std(boot_arr, ddof=1))
    return lower, upper, se


# ---------------------------------------------------------------------------
# Decision table (pre-registered §5.3 of preregistration.md)
# ---------------------------------------------------------------------------

def decision_table(kappa, ac1, po_pct):
    """
    Implements the pre-registered 4-tier decision table.

    Table from §5.3:
      Tier 1 (Gold):     (κ ≥ 0.70 OR AC1 ≥ 0.75) AND Po ≥ 85%
      Tier 2 (Moderate): (0.60 ≤ κ < 0.70 OR 0.65 ≤ AC1 < 0.75) with Po ≥ 80%
                      OR (κ ≥ 0.70 OR AC1 ≥ 0.75) with 80% ≤ Po < 85%
      Tier 3 (Inadequate / STOP): (κ < 0.60 AND AC1 < 0.65) OR Po < 80%

    Note: This is the annotation agreement tier, distinct from benchmark tier (1/2).
    Returns (level, label, next_action, exit_code)
    """
    high_kappa_or_ac1 = (kappa >= 0.70) or (ac1 >= 0.75)
    moderate_kappa_or_ac1 = (0.60 <= kappa < 0.70) or (0.65 <= ac1 < 0.75)

    if high_kappa_or_ac1 and po_pct >= 85.0:
        return (
            "TIER 1 — High Agreement",
            "ACCEPT: Freeze benchmark annotations. Adjudicate minor disagreements only. "
            "Log in data/benchmark/adjudication.json.",
            0,
        )

    if (high_kappa_or_ac1 and 80.0 <= po_pct < 85.0) or \
       (moderate_kappa_or_ac1 and po_pct >= 80.0):
        return (
            "TIER 2 — Moderate Agreement",
            "PROCEED WITH CAUTION: Run adjudication_sheet_generator.py. "
            "Adjudicate all discordant items. Freeze after adjudication. "
            "Document lower agreement and 95% CIs in Threats to Validity.",
            0,
        )

    return (
        "TIER 3 — Inadequate Agreement → STOP GATE",
        "STOP: Do NOT freeze benchmark. Revise annotation guidelines. "
        "Schedule re-training session. Independently re-annotate the 35-item subset. "
        "Report to primary author immediately.",
        1,
    )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    if len(sys.argv) != 3:
        print("Usage: python data/benchmark/kappa_calculator.py <annotator_A.json> <annotator_B.json>")
        sys.exit(2)

    path_a, path_b = sys.argv[1], sys.argv[2]
    ann_a = load_annotations(path_a)
    ann_b = load_annotations(path_b)

    ratings_a, ratings_b, common_ids = extract_rating_pairs(ann_a, ann_b, field="difficulty")
    n = len(ratings_a)

    if n == 0:
        print("ERROR: No items with 'difficulty' field found in both files.", file=sys.stderr)
        sys.exit(2)

    po = percent_agreement(ratings_a, ratings_b)
    kappa = cohen_kappa(ratings_a, ratings_b)
    ac1 = gwet_ac1(ratings_a, ratings_b)

    # Bootstrap CIs (10,000 replicates, numpy only)
    kappa_lo, kappa_hi, kappa_se = bootstrap_ci(ratings_a, ratings_b, cohen_kappa, n_boot=10000)
    ac1_lo, ac1_hi, ac1_se = bootstrap_ci(ratings_a, ratings_b, gwet_ac1, n_boot=10000)

    po_pct = po * 100.0

    print("=" * 70)
    print("Inter-Annotator Agreement Report")
    print(f"  Annotator A: {path_a}")
    print(f"  Annotator B: {path_b}")
    print(f"  Agreement field: 'difficulty'")
    print(f"  Items in common: {len(common_ids)}  |  Items rated: {n}")
    print("=" * 70)
    print()
    print(f"Percent Agreement (Po)   : {po_pct:.2f}%")
    print()
    print(f"Cohen's Kappa (κ)        : {kappa:.4f}")
    if HAS_NUMPY:
        print(f"  95% Bootstrap CI       : [{kappa_lo:.4f}, {kappa_hi:.4f}]  (SE = {kappa_se:.4f})")
    else:
        print("  95% Bootstrap CI       : [numpy not available — CI not computed]")
    print()
    print(f"Gwet's AC1 (γ)           : {ac1:.4f}")
    if HAS_NUMPY:
        print(f"  95% Bootstrap CI       : [{ac1_lo:.4f}, {ac1_hi:.4f}]  (SE = {ac1_se:.4f})")
    else:
        print("  95% Bootstrap CI       : [numpy not available — CI not computed]")
    print()

    level, action, exit_code = decision_table(kappa, ac1, po_pct)
    print(f"Decision: {level}")
    print(f"Next action: {action}")
    print("=" * 70)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
