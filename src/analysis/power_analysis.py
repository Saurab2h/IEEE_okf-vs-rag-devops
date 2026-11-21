"""
power_analysis.py
-----------------
Exact simulation-based power analysis for the pre-registered McNemar contrasts.

Design:
  - 4 confirmatory pairwise McNemar contrasts: A vs B, A vs C, B vs C, A vs A+
  - Holm correction across the 4 tests (family-wide alpha = 0.05)
  - Outcome variable: binary correct/incorrect per question (paired across arms)
  - MDE = smallest absolute difference in correctness rate detectable at ≥80% power

Method:
  For a McNemar test on n paired observations with discordance rate pi_d:
    n_d = round(n * pi_d)  discordant pairs
    Under H_alt with true effect delta (pp difference in correctness):
      p_alt = 0.5 + delta / (2 * pi_d)   <- prob that discordant pair favours arm A
      (requires p_alt <= 1, i.e., delta <= pi_d)
  Exact McNemar: test statistic B ~ Binomial(n_d, 0.5) under H0.
  Two-sided rejection: p = 2 * min(P(B<=b), P(B>=b)) where b is observed count.
  Power = E[reject | p_alt, n_d] over B ~ Binomial(n_d, p_alt).

Holm simulation:
  For each of S=20000 simulated datasets:
    Draw 4 independent McNemar test statistics (one per contrast).
    Compute exact two-sided p-values.
    Apply Holm step-down correction.
    Record per-contrast rejection indicators.
  Per-contrast power = fraction of simulations where that contrast is rejected.
  Family-wise power = fraction of simulations where at least one true contrast is rejected.

Outputs:
  - Printed table of (n, pi_d, delta, per-contrast power, family-wise power)
  - MDE per scenario (smallest delta with >= 80% per-contrast power)
  - JSON results saved to runs/power/power_results.json
"""

import json
import os
import sys
import numpy as np

RNG_SEED = 42
N_SIM = 20_000
ALPHA_FAMILY = 0.05
N_CONFIRMATORY = 4  # A vs B, A vs C, B vs C, A vs A+
POWER_TARGET = 0.80

# Grid of scenarios
N_VALUES = [100, 110, 120]
PI_D_VALUES = [0.15, 0.20, 0.25, 0.30, 0.35]
DELTA_VALUES = [d / 100 for d in range(2, 42, 2)]  # 0.02 to 0.40 in 0.02 steps


def exact_mcnemar_pvalue(b: int, n_d: int) -> float:
    """
    Exact two-sided McNemar p-value.
    b = number of discordant pairs favouring arm A (the larger arm).
    n_d = total discordant pairs.
    H0: B ~ Binomial(n_d, 0.5)
    Returns two-sided p-value.
    """
    if n_d == 0:
        return 1.0
    # P(B >= b) under Binomial(n_d, 0.5) using normal approximation for speed
    # For exact: use numpy's binomial PMF sum
    k = np.arange(0, n_d + 1)
    pmf = _binomial_pmf(k, n_d, 0.5)
    p_observed = _binomial_pmf(np.array([b]), n_d, 0.5)[0]
    # Two-sided: sum all PMF values <= p_observed
    p_val = float(np.sum(pmf[pmf <= p_observed + 1e-10]))
    return min(p_val, 1.0)


def _binomial_pmf(k: np.ndarray, n: int, p: float) -> np.ndarray:
    """Binomial PMF via log to avoid overflow."""
    from numpy import log, exp
    log_coef = (
        _log_factorial(n) - _log_factorial_arr(k) - _log_factorial_arr(n - k)
    )
    result = exp(log_coef + k * log(p + 1e-300) + (n - k) * log(1 - p + 1e-300))
    return result


_lf_cache: dict[int, float] = {}


def _log_factorial(n: int) -> float:
    if n not in _lf_cache:
        _lf_cache[n] = float(np.sum(np.log(np.arange(1, n + 1)))) if n > 0 else 0.0
    return _lf_cache[n]


def _log_factorial_arr(arr: np.ndarray) -> np.ndarray:
    return np.array([_log_factorial(int(x)) for x in arr])


def holm_reject(pvals: np.ndarray, alpha: float) -> np.ndarray:
    """
    Holm step-down procedure.
    Returns boolean array: True if hypothesis is rejected.
    """
    m = len(pvals)
    order = np.argsort(pvals)
    sorted_p = pvals[order]
    rejected = np.zeros(m, dtype=bool)
    for i, p in enumerate(sorted_p):
        threshold = alpha / (m - i)
        if p <= threshold:
            rejected[order[i]] = True
        else:
            break  # Holm: once we fail to reject, stop
    return rejected


def simulate_power(n: int, pi_d: float, delta: float, n_sim: int, rng: np.random.Generator) -> dict:
    """
    Simulate per-contrast and family-wise power for N_CONFIRMATORY independent
    McNemar tests under the given effect size delta (absolute pp difference).
    All contrasts are assumed to have the same true effect size (worst case for
    family-wise power — if only one contrast has a true effect, family-wise = per-contrast).
    """
    n_d = max(1, round(n * pi_d))
    p_alt = 0.5 + delta / (2 * pi_d)  # prob discordant pair favours arm A

    if p_alt > 1.0:
        # Effect larger than discordance allows — always reject (saturated)
        return {
            "per_contrast_power": 1.0,
            "family_wise_power": 1.0,
            "n_d": n_d,
            "p_alt": 1.0,
            "saturated": True,
        }

    # Simulate B ~ Binomial(n_d, p_alt) for each simulation and each contrast
    # Shape: (n_sim, N_CONFIRMATORY)
    b_counts = rng.binomial(n_d, p_alt, size=(n_sim, N_CONFIRMATORY))

    # Compute exact p-values — vectorised over simulations and contrasts
    # For speed, precompute PMF table once for this (n_d, 0.5) scenario
    k_vals = np.arange(0, n_d + 1)
    pmf_h0 = _binomial_pmf(k_vals, n_d, 0.5)
    cumsum_sorted = np.sort(pmf_h0)  # for two-sided lookup

    # Two-sided p-value for each b: sum of PMF values <= PMF(b)
    # Precompute: p_val[b] for each b in 0..n_d
    p_val_table = np.zeros(n_d + 1)
    for b in range(n_d + 1):
        p_val_table[b] = min(1.0, float(np.sum(pmf_h0[pmf_h0 <= pmf_h0[b] + 1e-10])))

    # Vectorised lookup
    pval_matrix = p_val_table[b_counts]  # shape (n_sim, N_CONFIRMATORY)

    # Apply Holm per simulation
    per_contrast_reject = np.zeros((n_sim, N_CONFIRMATORY), dtype=bool)
    family_reject = np.zeros(n_sim, dtype=bool)

    for s in range(n_sim):
        rej = holm_reject(pval_matrix[s], ALPHA_FAMILY)
        per_contrast_reject[s] = rej
        family_reject[s] = rej.any()

    per_contrast_power = float(per_contrast_reject.mean())
    family_wise_power = float(family_reject.mean())

    return {
        "per_contrast_power": per_contrast_power,
        "family_wise_power": family_wise_power,
        "n_d": n_d,
        "p_alt": float(p_alt),
        "saturated": False,
    }


def find_mde(n: int, pi_d: float, rng: np.random.Generator) -> dict:
    """Find smallest delta (in pp) achieving >= 80% per-contrast power."""
    for delta in DELTA_VALUES:
        if delta > pi_d:
            continue
        result = simulate_power(n, pi_d, delta, N_SIM, rng)
        if result["per_contrast_power"] >= POWER_TARGET:
            return {
                "mde_pp": round(delta * 100, 1),
                "per_contrast_power_at_mde": round(result["per_contrast_power"], 3),
                "family_wise_power_at_mde": round(result["family_wise_power"], 3),
                "n_d": result["n_d"],
                "p_alt": round(result["p_alt"], 4),
            }
    return {"mde_pp": ">40 (underpowered)", "per_contrast_power_at_mde": None,
            "family_wise_power_at_mde": None, "n_d": None, "p_alt": None}


def main():
    rng = np.random.default_rng(RNG_SEED)
    results = {}
    rows = []

    print(f"\nPower analysis: N_SIM={N_SIM}, alpha_family={ALPHA_FAMILY}, "
          f"m_confirmatory={N_CONFIRMATORY} (Holm), power_target={POWER_TARGET}")
    print(f"{'n':>5} {'pi_d':>6} {'mde_pp':>8} {'pc_power':>10} {'fw_power':>10} {'n_d':>5} {'p_alt':>7}")
    print("-" * 55)

    for n in N_VALUES:
        results[n] = {}
        for pi_d in PI_D_VALUES:
            mde = find_mde(n, pi_d, rng)
            results[n][pi_d] = mde
            rows.append({"n": n, "pi_d": pi_d, **mde})
            print(f"{n:>5} {pi_d:>6.2f} {str(mde['mde_pp']):>8} "
                  f"{str(mde.get('per_contrast_power_at_mde', '')):>10} "
                  f"{str(mde.get('family_wise_power_at_mde', '')):>10} "
                  f"{str(mde.get('n_d', '')):>5} "
                  f"{str(mde.get('p_alt', '')):>7}")

    # Focus rows for the preregistration document
    print("\n--- Preregistration summary rows (n=110, primary scenario) ---")
    for pi_d in PI_D_VALUES:
        r = results[110][pi_d]
        print(f"  pi_d={pi_d:.2f}: MDE={r['mde_pp']} pp, "
              f"per-contrast power={r.get('per_contrast_power_at_mde')}, "
              f"family-wise power={r.get('family_wise_power_at_mde')}, "
              f"n_d={r.get('n_d')}")

    # Save results
    out_path = os.path.join(
        os.path.dirname(__file__), "..", "..", "runs", "power", "power_results.json"
    )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        json.dump({
            "metadata": {
                "n_sim": N_SIM,
                "alpha_family": ALPHA_FAMILY,
                "n_confirmatory_contrasts": N_CONFIRMATORY,
                "confirmatory_contrasts": ["A vs B", "A vs C", "B vs C", "A vs A+"],
                "power_target": POWER_TARGET,
                "rng_seed": RNG_SEED,
                "method": "exact_mcnemar_binomial_holm_simulation",
            },
            "results": rows,
        }, f, indent=2)
    print(f"\nResults saved to {out_path}")
    return rows


if __name__ == "__main__":
    main()
