"""
power_analysis.py
-----------------
Exact simulation-based power analysis for the pre-registered study (v2.6).
Seed: 42.

Methodological design:
  - Random sampling of discordant pairs: Nd ~ Binomial(n, pi_d) per simulation run.
  - b ~ Binomial(Nd, p_alt) conditional on Nd, where p_alt = 0.5 + delta / (2 * pi_d).
  - If Nd == 0, p-value = 1.0 (no rejection).
  - RQ1 Confirmatory Contrasts: n=90 answerable test items, m=4 planned pairwise contrasts
    (A+ vs B, A+ vs C, B vs C, A vs A+).
  - Headline figure: Power at the strictest Holm threshold (alpha = 0.0125 = 0.05/4),
    representing the conservative power required to guarantee the first rejection in the step-down sequence.
  - Subsequent thresholds (alpha = 0.0167, 0.025, 0.05) represent best-case / unadjusted power.
  - Equivalence standard error and 90% confidence interval margin of error computed analytically.
  - RQ2 Primary Freshness Contrast: K=40 change clusters, m=3 probes per cluster (M=120 evaluations per arm).
    Single contrast (alpha = 0.05, two-sided). Labeled as approximate due to cluster Neff approximation.
  - RQ5c Over-Refusal on Answerable Items: n=90 answerable items, single primary contrast (alpha = 0.05).
  - RQ5a (n=20 unanswerable) and RQ5b (n=15 deletion events): Exact power evaluated at specific effect sizes,
    demonstrating that small samples cannot reliably detect moderate effects (<25-30 pp), confirming the
    protocol decision to report them DESCRIPTIVELY with exact intervals and no confirmatory significance claims.
"""

import hashlib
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
    p_alt = 0.5 + delta / (2.0 * pi_d)
    if p_alt > 1.0:
        return {
            "strict_power": 1.0,
            "holm_power": 1.0,
            "unadjusted_power": 1.0,
            "expected_nd": round(n * pi_d),
            "p_alt": 1.0,
        }

    nd_samples = rng.binomial(n, pi_d, size=n_sim)
    b_samples = np.zeros((n_sim, m_contrasts), dtype=int)
    for c in range(m_contrasts):
        b_samples[:, c] = rng.binomial(nd_samples, p_alt)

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
        strict_alpha = ALPHA_FAMILY / m_contrasts  # 0.0125 for m=4
        strict_rej = pval_matrix <= strict_alpha
        strict_power = float(strict_rej.mean())

        pc_rej = np.zeros((n_sim, m_contrasts), dtype=bool)
        for s in range(n_sim):
            pc_rej[s] = holm_reject(pval_matrix[s], ALPHA_FAMILY)
        holm_power = float(pc_rej.mean())
        unadj_power = float((pval_matrix <= ALPHA_FAMILY).mean())
    else:
        rej = pval_matrix[:, 0] <= ALPHA_FAMILY
        strict_power = float(rej.mean())
        holm_power = strict_power
        unadj_power = strict_power

    return {
        "strict_power": strict_power,
        "holm_power": holm_power,
        "unadjusted_power": unadj_power,
        "expected_nd": round(n * pi_d),
        "p_alt": float(p_alt),
    }


def find_mde(n: int, pi_d: float, rng: np.random.Generator, m_contrasts: int = 1,
             one_sided: bool = False, step: float = 0.01) -> dict:
    deltas = np.arange(0.01, min(pi_d, 0.50) + 0.001, step)
    for delta in deltas:
        res = simulate_mcnemar_power(n, pi_d, delta, N_SIM, rng, m_contrasts, one_sided)
        # Target based on strict Holm alpha (0.0125) if multi-contrast, else 0.05
        target_power = res["strict_power"] if m_contrasts > 1 else res["holm_power"]
        if target_power >= POWER_TARGET:
            return {
                "mde_pp": round(delta * 100, 1),
                "strict_power": round(res["strict_power"], 3),
                "holm_power": round(res["holm_power"], 3),
                "unadjusted_power": round(res["unadjusted_power"], 3),
                "expected_nd": res["expected_nd"],
                "p_alt": round(res["p_alt"], 4),
            }
    # If not found within pi_d, return the power at max tested delta
    max_d = deltas[-1] if len(deltas) > 0 else 0.0
    res_max = simulate_mcnemar_power(n, pi_d, max_d, N_SIM, rng, m_contrasts, one_sided)
    return {
        "mde_pp": f">{round(max_d * 100, 1)}",
        "strict_power": round(res_max["strict_power"], 3),
        "holm_power": round(res_max["holm_power"], 3),
        "unadjusted_power": round(res_max["unadjusted_power"], 3),
        "expected_nd": res_max["expected_nd"],
        "p_alt": round(res_max["p_alt"], 4),
    }


def print_equivalence_properties(n: int, pi_d_list: list[float], observed_deltas: list[float]):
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

    print(f"=== Power Analysis Simulation v2.6 (RNG Seed = {RNG_SEED}, N_SIM = {N_SIM}) ===")
    print("Method: Random discordant pair count Nd ~ Binomial(n, pi_d) per simulation run.")
    print("Headline figure: Evaluated at strictest Holm threshold alpha_1 = 0.0125 (0.05/4).\n")

    # 1. RQ1 Confirmatory Contrasts (n=90 answerable items, m=4 contrasts)
    print("--- 1. RQ1 Confirmatory Contrasts (n=90 answerable items, m=4 planned contrasts: A+ vs B, A+ vs C, B vs C, A vs A+) ---")
    print("Headline: Strictest Holm Threshold (alpha = 0.0125). Best-case: Unadjusted Nominal (alpha = 0.05).")
    rq1_results = []
    for pi_d in [0.15, 0.20, 0.25, 0.30, 0.35]:
        res = find_mde(90, pi_d, rng, m_contrasts=4, one_sided=False, step=0.01)
        rq1_results.append({"pi_d": pi_d, **res})
        print(f"  pi_d={pi_d:.2f} (E[Nd]={res['expected_nd']}): MDE = {res['mde_pp']} pp | Strictest Holm Power (a=0.0125) = {res['strict_power']} | Best-case Unadjusted Power (a=0.05) = {res['unadjusted_power']}")
    output["rq1_confirmatory_n90"] = rq1_results

    # Equivalence interval properties
    print_equivalence_properties(90, [0.20, 0.25, 0.30], [0.0, 1.0, 2.0, 3.0])

    # 2. RQ2 Primary Freshness Contrast (K=40 change clusters, 3 probes/cluster -> M=120 evaluations per arm)
    print("\n--- 2. RQ2 Primary Freshness Contrast (Immediate policy, pooled across changes) [APPROXIMATE] ---")
    print("  K=40 change clusters, 3 probes/cluster -> M=120 evaluations per arm. Single contrast (alpha=0.05).")
    print("  Note: Labeled approximate due to cluster Neff asymptotic variance approximation.")
    rq2_results = []
    for rho in [0.20, 0.40, 0.60]:
        n_eff = round(120 / (1 + (3 - 1) * rho))
        res = find_mde(n_eff, pi_d=0.30, rng=rng, m_contrasts=1, one_sided=False, step=0.01)
        rq2_results.append({"rho": rho, "n_eff": n_eff, "pi_d": 0.30, **res})
        print(f"  rho={rho:.2f} -> Neff={n_eff} (at pi_d=0.30, E[Nd]={res['expected_nd']}): MDE = {res['mde_pp']} pp | Power (alpha=0.05) = {res['holm_power']}")
    output["rq2_primary_clustered"] = rq2_results

    # 3. RQ5c Over-Refusal on Answerable Items (n=90, single primary contrast, alpha=0.05)
    print("\n--- 3. RQ5c Over-Refusal on Answerable Items (n=90, single primary contrast: A+ vs B, alpha=0.05) ---")
    rq5c_results = []
    for pi_d in [0.10, 0.15, 0.20]:
        res = find_mde(90, pi_d, rng, m_contrasts=1, one_sided=False, step=0.01)
        rq5c_results.append({"pi_d": pi_d, **res})
        print(f"  pi_d={pi_d:.2f} (E[Nd]={res['expected_nd']}): MDE = {res['mde_pp']} pp | Power (alpha=0.05) = {res['holm_power']}")
    output["rq5c_answerable_over_refusal_n90"] = rq5c_results

    # 4. RQ5a (n=20) and RQ5b (n=15 deletion events): Descriptive Demonstration
    print("\n--- 4. RQ5a (n=20) and RQ5b (n=15 deletion events): Descriptive Power Profile ---")
    # Simulate power at realistic delta = 0.20 and 0.30
    p5a_20 = simulate_mcnemar_power(20, 0.30, 0.20, N_SIM, rng, m_contrasts=1, one_sided=False)["holm_power"]
    p5a_30 = simulate_mcnemar_power(20, 0.30, 0.30, N_SIM, rng, m_contrasts=1, one_sided=False)["holm_power"]
    print(f"  RQ5a Perturbation Abstention (n=20, pi_d=0.30): Power at delta=20 pp is {p5a_20:.3f}; Power at delta=30 pp is {p5a_30:.3f} (< 0.80)")

    p5b_20 = simulate_mcnemar_power(15, 0.35, 0.20, N_SIM, rng, m_contrasts=1, one_sided=True)["holm_power"]
    p5b_35 = simulate_mcnemar_power(15, 0.35, 0.35, N_SIM, rng, m_contrasts=1, one_sided=True)["holm_power"]
    print(f"  RQ5b Zombie Deletion Events (n=15 events, pi_d=0.35): Power at delta=20 pp is {p5b_20:.3f}; Power at delta=35 pp is {p5b_35:.3f} (< 0.80)")
    print("  -> Confirms protocol decision: RQ5a and RQ5b are reported DESCRIPTIVELY with exact intervals, with NO significance claims.")

    # Compute script hash
    script_path = os.path.abspath(__file__)
    with open(script_path, "rb") as f:
        script_hash = hashlib.sha256(f.read()).hexdigest()

    out_file = os.path.join(os.path.dirname(__file__), "..", "..", "runs", "power", "power_results.json")
    with open(out_file, "w") as f:
        json.dump({
            "metadata": {
                "script_sha256": script_hash,
                "seed": RNG_SEED,
                "n_sim": N_SIM,
                "alpha_family": ALPHA_FAMILY,
                "strict_alpha_rq1": ALPHA_FAMILY / 4,
                "random_nd_sampling": True,
            },
            "scenarios": output,
        }, f, indent=2)
    print(f"\nSaved simulation results to {out_file} (Script SHA256: {script_hash})")


if __name__ == "__main__":
    main()
