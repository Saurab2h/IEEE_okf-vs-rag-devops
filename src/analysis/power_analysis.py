"""
power_analysis.py
-----------------
Exact simulation-based power analysis for the pre-registered study (v2.3).
Seed: 42.

Simulated analyses:
  1. RQ1 Confirmatory Contrasts: n=90 answerable test items, m=4 planned pairwise contrasts
     (A+ vs B, A+ vs C, B vs C, A vs A+). Evaluated via exact McNemar tests with Holm step-down
     correction (alpha_family=0.05). Note: planned contrasts do not depend on the omnibus Cochran's Q.
  2. RQ2 Primary Freshness Contrast: single primary test (immediate policy, pooled across changes),
     clustered across K=40 change events with m=3 probes per event (M=120 evaluations per arm).
     Cluster unit encompasses all arms' probe responses for that event.
     Effective sample size Neff calculated under intra-cluster correlation rho in [0.20, 0.40, 0.60].
  3. RQ5a Unanswerable Correct Abstention: n=20 perturbation items, single primary contrast (alpha=0.05).
  4. RQ5b Zombie Knowledge Deletion Probes: n=15 deletion events, single directional contrast (alpha=0.05).
  5. RQ5c Answerable Over-Refusal: n=90 answerable test items, single primary contrast (alpha=0.05).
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
    log_coef = _log_factorial(n) - _log_factorial_arr(k) - _log_factorial_arr(n - k)
    return exp(log_coef + k * log(p + 1e-300) + (n - k) * log(1 - p + 1e-300))


def exact_p_table(n_d: int, p_null: float = 0.5, one_sided: bool = False) -> np.ndarray:
    k_vals = np.arange(0, n_d + 1)
    pmf = _binomial_pmf(k_vals, n_d, p_null)
    p_table = np.zeros(n_d + 1)
    for b in range(n_d + 1):
        if one_sided:
            p_table[b] = min(1.0, float(np.sum(pmf[b:])))
        else:
            p_obs = pmf[b]
            p_table[b] = min(1.0, float(np.sum(pmf[pmf <= p_obs + 1e-10])))
    return p_table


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
    n_d = max(1, round(n * pi_d))
    p_alt = 0.5 + delta / (2 * pi_d)
    if p_alt > 1.0:
        return {"per_contrast_power": 1.0, "any_contrast_power": 1.0, "n_d": n_d, "p_alt": 1.0}

    b_counts = rng.binomial(n_d, p_alt, size=(n_sim, m_contrasts))
    p_table = exact_p_table(n_d, 0.5, one_sided=one_sided)
    pval_matrix = p_table[b_counts]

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
        "n_d": n_d,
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
                "n_d": res["n_d"],
                "p_alt": round(res["p_alt"], 4),
            }
    return {"mde_pp": "> min(pi_d, 60)", "per_contrast_power": None, "any_contrast_power": None, "n_d": round(n * pi_d), "p_alt": None}


def main():
    rng = np.random.default_rng(RNG_SEED)
    output = {}

    print(f"=== Power Analysis Simulation v2.3 (RNG Seed = {RNG_SEED}, N_SIM = {N_SIM}) ===\n")

    # 1. RQ1 Confirmatory Contrasts (n=90 answerable items, m=4 contrasts, Holm)
    print("--- 1. RQ1 Confirmatory Contrasts (n=90 answerable items, m=4 planned contrasts: A+ vs B, A+ vs C, B vs C, A vs A+) ---")
    rq1_results = []
    for pi_d in [0.15, 0.20, 0.25, 0.30, 0.35]:
        res = find_mde(90, pi_d, rng, m_contrasts=4, one_sided=False, step=0.01)
        rq1_results.append({"pi_d": pi_d, **res})
        print(f"  pi_d={pi_d:.2f} (n_d={res['n_d']}): MDE = {res['mde_pp']} pp, Per-contrast power = {res['per_contrast_power']}, Any-contrast power = {res['any_contrast_power']}")
    output["rq1_confirmatory_n90"] = rq1_results

    # 2. RQ2 Primary Freshness Contrast (K=40 change clusters, 3 probes/cluster -> M=120 evaluations per arm)
    print("\n--- 2. RQ2 Primary Freshness Contrast (Immediate policy, pooled across changes) ---")
    print("  K=40 change clusters, 3 probes/cluster -> M=120 evaluations.")
    rq2_results = []
    for rho in [0.20, 0.40, 0.60]:
        n_eff = round(120 / (1 + (3 - 1) * rho))
        res = find_mde(n_eff, pi_d=0.30, rng=rng, m_contrasts=1, one_sided=False, step=0.01)
        rq2_results.append({"rho": rho, "n_eff": n_eff, "pi_d": 0.30, **res})
        print(f"  rho={rho:.2f} -> Neff={n_eff} (at pi_d=0.30, n_d={res['n_d']}): MDE = {res['mde_pp']} pp, Power = {res['per_contrast_power']}")
    output["rq2_primary_clustered"] = rq2_results

    # 3. RQ5a Unanswerable Correct Abstention (n=20 perturbation items, single primary contrast, alpha=0.05)
    print("\n--- 3. RQ5a Correct Abstention on Perturbation Unanswerables (n=20, single primary contrast: A+ vs B) ---")
    rq5a_results = []
    for pi_d in [0.20, 0.30, 0.40]:
        res = find_mde(20, pi_d, rng, m_contrasts=1, one_sided=False, step=0.02)
        rq5a_results.append({"pi_d": pi_d, **res})
        print(f"  pi_d={pi_d:.2f} (n_d={res['n_d']}): MDE = {res['mde_pp']} pp, Power = {res['per_contrast_power']}")
    output["rq5a_unanswerable_abstention_n20"] = rq5a_results

    # 4. RQ5b Zombie Knowledge Deletion Probes (n=15 deletion events, directional one-sided, alpha=0.05)
    print("\n--- 4. RQ5b Zombie Knowledge on Deletion Events (n=15 deletion events, directional one-sided) ---")
    rq5b_results = []
    for pi_d in [0.25, 0.35, 0.50]:
        res = find_mde(15, pi_d, rng, m_contrasts=1, one_sided=True, step=0.02)
        rq5b_results.append({"pi_d": pi_d, **res})
        print(f"  pi_d={pi_d:.2f} (n_d={res['n_d']}): MDE = {res['mde_pp']} pp, Power = {res['per_contrast_power']}")
    output["rq5b_zombie_deletion_n15"] = rq5b_results

    # 5. RQ5c Answerable Over-Refusal (n=90 answerable items, single primary contrast, alpha=0.05)
    print("\n--- 5. RQ5c Over-Refusal on Answerable Items (n=90, single primary contrast: A+ vs B) ---")
    rq5c_results = []
    for pi_d in [0.10, 0.15, 0.20]:
        res = find_mde(90, pi_d, rng, m_contrasts=1, one_sided=False, step=0.01)
        rq5c_results.append({"pi_d": pi_d, **res})
        print(f"  pi_d={pi_d:.2f} (n_d={res['n_d']}): MDE = {res['mde_pp']} pp, Power = {res['per_contrast_power']}")
    output["rq5c_answerable_over_refusal_n90"] = rq5c_results

    out_file = os.path.join(os.path.dirname(__file__), "..", "..", "runs", "power", "power_results.json")
    with open(out_file, "w") as f:
        json.dump({"metadata": {"seed": RNG_SEED, "n_sim": N_SIM, "alpha_family": ALPHA_FAMILY}, "scenarios": output}, f, indent=2)
    print(f"\nSaved simulation results to {out_file}")


if __name__ == "__main__":
    main()
