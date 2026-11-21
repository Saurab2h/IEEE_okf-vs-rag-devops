"""
power_analysis.py
-----------------
Exact simulation-based power analysis for the pre-registered study (v2.4).
Seed: 42.

Methodological changes in v2.4:
  1. Discordant pair count Nd is sampled RANDOMLY per simulation run:
     Nd ~ Binomial(n, pi_d), and b ~ Binomial(Nd, p_alt) conditional on Nd.
     If Nd == 0, p-value = 1.0 (no rejection).
  2. RQ1 Confirmatory Contrasts: n=90 answerable test items, m=4 planned pairwise contrasts
     (A+ vs B, A+ vs C, B vs C, A vs A+). Holm step-down correction (alpha_family=0.05).
     Planned pairwise contrasts do NOT depend on the omnibus Cochran's Q test.
     "Any-contrast power" explicitly assumes all m=4 contrasts share the identical true effect delta
     (omnibus sensitivity); if only one contrast has true effect delta, any-contrast power equals per-contrast power.
  3. Equivalence Standard Error and 90% confidence interval margin of error computed and printed.
  4. RQ2 Primary Freshness Contrast: K=40 change clusters, m=3 probes per cluster (M=120 evaluations per arm).
     Effective sample size Neff under intra-cluster correlation rho in [0.20, 0.40, 0.60].
  5. RQ5c Over-Refusal on Answerable Items: n=90 answerable items, single primary contrast (alpha=0.05).
  6. RQ5a (n=20) and RQ5b (n=15) simulated to demonstrate that their small sample sizes yield
     underpowered tests (MDE > 30-40 pp), confirming the pre-registered decision to report them
     DESCRIPTIVELY with exact intervals and no confirmatory significance claims.
"""

import json
import os
import sys
import numpy as np

RNG_SEED = 42
N_SIM = 20_000
ALPHA_FAMILY = 0.05
POWER_TARGET = 0.80

_lf_cache: dict[int, float] = {}


def _log_factorial(n: int) -> float:
    if n not in _lf_cache:
        _lf_cache[n] = float(np.sum(np.log(np.arange(1, n + 1)))) if n > 0 else 0.0
    return _lf_cache[n]


def _log_factorial_arr(arr: np.ndarray) -> np.ndarray:
    return np.array([_log_factorial(int(x)) for x in arr])


def _binomial_pmf(k: np.ndarray, n: int, p: float) -> np.ndarray:
    from numpy import log, exp
    if n == 0:
        res = np.zeros_like(k, dtype=float)
        res[k == 0] = 1.0
        return res
    log_coef = _log_factorial(n) - _log_factorial_arr(k) - _log_factorial_arr(n - k)
    return exp(log_coef + k * log(p + 1e-300) + (n - k) * log(1 - p + 1e-300))


def exact_p_val(b: int, n_d: int, p_null: float = 0.5, one_sided: bool = False) -> float:
    if n_d == 0:
        return 1.0
    k_vals = np.arange(0, n_d + 1)
    pmf = _binomial_pmf(k_vals, n_d, p_null)
    if one_sided:
        return min(1.0, float(np.sum(pmf[b:])))
    else:
        p_obs = pmf[b]
        return min(1.0, float(np.sum(pmf[pmf <= p_obs + 1e-10])))


def holm_reject(pvals: np.ndarray, alpha: float) -> np.ndarray:
    m = len(pvals)
    order = np.argsort(pvals)
    sorted_p = pvals[order]
    rejected = np.zeros(m, dtype=bool)
    for i, p in enumerate(sorted_p):
        if p <= alpha / (m - i):
            rejected[order[i]] = True
        else:
            break
    return rejected


def simulate_mcnemar_power(n: int, pi_d: float, delta: float, n_sim: int,
                           rng: np.random.Generator, m_contrasts: int = 1,
                           one_sided: bool = False) -> dict:
    """
    Simulates McNemar power where:
      Nd ~ Binomial(n, pi_d) is sampled randomly for each simulation.
      b ~ Binomial(Nd, p_alt) conditional on Nd.
    """
    p_alt = 0.5 + delta / (2.0 * pi_d)
    if p_alt > 1.0:
        return {"per_contrast_power": 1.0, "any_contrast_power": 1.0, "expected_nd": round(n * pi_d), "p_alt": 1.0}

    # Draw random Nd for each simulation: shape (n_sim,)
    nd_samples = rng.binomial(n, pi_d, size=n_sim)

    # For each contrast, draw b conditional on nd
    # Shape: (n_sim, m_contrasts)
    b_samples = np.zeros((n_sim, m_contrasts), dtype=int)
    for c in range(m_contrasts):
        b_samples[:, c] = rng.binomial(nd_samples, p_alt)

    # Compute p-values
    # Precomputing for speed: map (b, nd) -> p_val
    p_cache = {}
    pval_matrix = np.ones((n_sim, m_contrasts), dtype=float)
    for s in range(n_sim):
        nd = nd_samples[s]
        if nd == 0:
            continue
        for c in range(m_contrasts):
            b = b_samples[s, c]
            pair = (b, nd)
            if pair not in p_cache:
                p_cache[pair] = exact_p_val(b, nd, 0.5, one_sided=one_sided)
            pval_matrix[s, c] = p_cache[pair]

    if m_contrasts > 1:
        pc_rej = np.zeros((n_sim, m_contrasts), dtype=bool)
        for s in range(n_sim):
            pc_rej[s] = holm_reject(pval_matrix[s], ALPHA_FAMILY)
        pc_power = float(pc_rej.mean())
        any_power = float(pc_rej.any(axis=1).mean())
    else:
        rej = pval_matrix[:, 0] <= ALPHA_FAMILY
        pc_power = float(rej.mean())
        any_power = pc_power

    return {
        "per_contrast_power": pc_power,
        "any_contrast_power": any_power,
        "expected_nd": round(n * pi_d),
        "p_alt": float(p_alt),
    }


def find_mde(n: int, pi_d: float, rng: np.random.Generator, m_contrasts: int = 1,
             one_sided: bool = False, step: float = 0.01) -> dict:
    deltas = np.arange(0.01, min(pi_d, 0.60) + 0.001, step)
    for delta in deltas:
        res = simulate_mcnemar_power(n, pi_d, delta, N_SIM, rng, m_contrasts, one_sided)
        if res["per_contrast_power"] >= POWER_TARGET:
            return {
                "mde_pp": round(delta * 100, 1),
                "per_contrast_power": round(res["per_contrast_power"], 3),
                "any_contrast_power": round(res["any_contrast_power"], 3),
                "expected_nd": res["expected_nd"],
                "p_alt": round(res["p_alt"], 4),
            }
    return {"mde_pp": "> min(pi_d, 60)", "per_contrast_power": None, "any_contrast_power": None, "expected_nd": round(n * pi_d), "p_alt": None}


def compute_equivalence_intervals(n: int, pi_d_list: list[float], observed_deltas: list[float]):
    """
    Computes SE and two-sided 90% confidence interval half-width (margin of error)
    for paired McNemar risk difference:
      SE(delta) = sqrt( (pi_d - delta^2) / n )
      Margin of error = 1.6449 * SE
    """
    print(f"\n--- Equivalence Analysis Properties (n = {n}, 90% CI for TOST at alpha=0.05) ---")
    print(f"{'pi_d':>6} {'Observed Delta (pp)':>22} {'SE (pp)':>10} {'90% CI Half-Width (pp)':>24} {'Inside [-10, +10]?':>22}")
    print("-" * 88)
    for pi_d in pi_d_list:
        for delta_pp in observed_deltas:
            delta = delta_pp / 100.0
            if delta**2 > pi_d:
                continue
            se = np.sqrt((pi_d - delta**2) / n) * 100.0
            me = 1.644853 * se
            ci_lower = delta_pp - me
            ci_upper = delta_pp + me
            inside = "YES (Equivalence)" if (ci_lower >= -10.0 and ci_upper <= 10.0) else "NO (Inconclusive)"
            print(f"{pi_d:>6.2f} {delta_pp:>22.1f} {se:>10.2f} {me:>24.2f} {inside:>22}")


def main():
    rng = np.random.default_rng(RNG_SEED)
    output = {}

    print(f"=== Power Analysis Simulation v2.4 (RNG Seed = {RNG_SEED}, N_SIM = {N_SIM}) ===")
    print("Confirmation: Discordant pair count Nd is sampled randomly: Nd ~ Binomial(n, pi_d).\n")

    # 1. RQ1 Confirmatory Contrasts (n=90 answerable items, m=4 contrasts, Holm)
    print("--- 1. RQ1 Confirmatory Contrasts (n=90 answerable items, m=4 planned contrasts: A+ vs B, A+ vs C, B vs C, A vs A+) ---")
    print("Note: Any-contrast power assumes all 4 contrasts share the identical true effect delta.")
    rq1_results = []
    for pi_d in [0.15, 0.20, 0.25, 0.30, 0.35]:
        res = find_mde(90, pi_d, rng, m_contrasts=4, one_sided=False, step=0.01)
        rq1_results.append({"pi_d": pi_d, **res})
        print(f"  pi_d={pi_d:.2f} (E[Nd]={res['expected_nd']}): MDE = {res['mde_pp']} pp, Per-contrast power = {res['per_contrast_power']}, Any-contrast power = {res['any_contrast_power']}")
    output["rq1_confirmatory_n90"] = rq1_results

    # Equivalence interval calculations
    compute_equivalence_intervals(90, [0.20, 0.25, 0.30], [0.0, 1.0, 2.0, 3.0, 5.0])

    # 2. RQ2 Primary Freshness Contrast (K=40 change clusters, 3 probes/cluster -> M=120 evaluations per arm)
    print("\n--- 2. RQ2 Primary Freshness Contrast (Immediate policy, pooled across changes) ---")
    print("  K=40 change clusters, 3 probes/cluster -> M=120 evaluations per arm.")
    rq2_results = []
    for rho in [0.20, 0.40, 0.60]:
        n_eff = round(120 / (1 + (3 - 1) * rho))
        res = find_mde(n_eff, pi_d=0.30, rng=rng, m_contrasts=1, one_sided=False, step=0.01)
        rq2_results.append({"rho": rho, "n_eff": n_eff, "pi_d": 0.30, **res})
        print(f"  rho={rho:.2f} -> Neff={n_eff} (at pi_d=0.30, E[Nd]={res['expected_nd']}): MDE = {res['mde_pp']} pp, Power = {res['per_contrast_power']}")
    output["rq2_primary_clustered"] = rq2_results

    # 3. RQ5c Over-Refusal on Answerable Items (n=90, single primary contrast: A+ vs B)
    print("\n--- 3. RQ5c Over-Refusal on Answerable Items (n=90, single primary contrast, alpha=0.05) ---")
    rq5c_results = []
    for pi_d in [0.10, 0.15, 0.20]:
        res = find_mde(90, pi_d, rng, m_contrasts=1, one_sided=False, step=0.01)
        rq5c_results.append({"pi_d": pi_d, **res})
        print(f"  pi_d={pi_d:.2f} (E[Nd]={res['expected_nd']}): MDE = {res['mde_pp']} pp, Power = {res['per_contrast_power']}")
    output["rq5c_answerable_over_refusal_n90"] = rq5c_results

    # 4. RQ5a & RQ5b Demonstration of Low Power (Justifying descriptive reporting)
    print("\n--- 4. RQ5a (n=20) and RQ5b (n=15): Demonstrating Underpowered Nature (Reported Descriptively) ---")
    res_5a = find_mde(20, 0.30, rng, m_contrasts=1, one_sided=False, step=0.02)
    print(f"  RQ5a Unanswerable Abstention (n=20, pi_d=0.30): MDE = {res_5a['mde_pp']} pp (Per-contrast power = {res_5a['per_contrast_power']})")
    res_5b = find_mde(15, 0.35, rng, m_contrasts=1, one_sided=True, step=0.02)
    print(f"  RQ5b Zombie Deletions (n=15, pi_d=0.35): MDE = {res_5b['mde_pp']} pp (Directional power = {res_5b['per_contrast_power']})")
    print("  -> Confirms protocol decision: RQ5a and RQ5b are reported DESCRIPTIVELY with exact intervals, with NO significance claims.")

    out_file = os.path.join(os.path.dirname(__file__), "..", "..", "runs", "power", "power_results.json")
    with open(out_file, "w") as f:
        json.dump({"metadata": {"seed": RNG_SEED, "n_sim": N_SIM, "alpha_family": ALPHA_FAMILY, "random_nd_sampling": True}, "scenarios": output}, f, indent=2)
    print(f"\nSaved simulation results to {out_file}")


if __name__ == "__main__":
    main()
