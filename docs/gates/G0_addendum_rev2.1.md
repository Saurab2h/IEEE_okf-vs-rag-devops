# G0 Gate Report — Addendum (Revision 2.1)

**Date:** 2026-11-21  
**Triggered by:** Human feedback on Pre-Registration Revision 2.0

---

## Summary of Completed Changes in v2.1

| Change Item | Implementation Detail | Location in `docs/preregistration.md` |
|---|---|---|
| **1. Exact Simulation MDE** | Executed 20,000 Monte Carlo runs (`src/analysis/power_analysis.py`). Inserted exact empirical table. At $n=110$, MDE is **14.0 to 16.0 pp** for realistic discordance ($\pi_d \in [0.20, 0.30]$). | §4.2 |
| **2. Confirmatory Contrasts** | Strictly restricted to 4 confirmatory pairs: **A vs B**, **A vs C**, **B vs C**, **A vs A+** with Holm correction. A0 designated as baseline sanity check; others exploratory. | §1.1, §3.1 |
| **3. Equivalence via Estimation** | Replaced hypothesis tests with paired 90% CIs. Equivalence claimed only if the full CI falls inside $[-10\text{ pp}, +10\text{ pp}]$. Explicitly noted limited power. Removed 7 pp sensitivity. | §1.2 (RQ1, RQ2), §3.1 |
| **4. Clustered Analysis for Probes** | Structured change probes into clusters (change events). Calculated effective sample size ($N_{\text{eff}} \approx 67$). Specified GEE / GLMM and cluster bootstrap (10,000 iterations). | §3.2, §4.3 |
| **5. Honest Annotation Accounting** | Synthetic changes validated by construction (0 human hours); real-diff changes hand-validated (48 probes $\times$ 2 min = 1.6h). Total human time calculated at **~9.1 hours**. | §4.3, §5.1 |
| **6. Unanswerable Item Count** | Increased to **$\ge 30$ items**, composed of deletion-derived ($n \ge 15$) and perturbation/out-of-scope ($n \ge 15$). | §4.1, §4.4 |
| **7. RQ3 Estimation Framing** | Replaced "differs from zero" with parameter estimation using Wilson 95% score interval over $\ge 300$ audited claims, plus paired pre/post linter risk reduction. | §1.2 (RQ3), §3.3 |
| **8. Harmonized Agreement Metrics** | Added Percent Agreement ($P_o$) and Gwet's $\text{AC}_1$ alongside Cohen's $\kappa$. Stated clear operational thresholds ($\kappa \ge 0.70$ or $\text{AC}_1 \ge 0.75$, $P_o \ge 85\%$). | §5.2 |
| **9. Volunteer Blinding Protocol** | Volunteer annotator double-annotates 35 items strictly blind to LLM candidate drafts, arm names, and model outputs. Pinned drafting model logged. | §5.1 |
| **10. Contamination, H2c, & Registration** | Formalized item-level A0 contamination rule ($\ge 50\%$ gold claims). Reworded H2c for automated LLM recompilation latency. Added OSF/Zenodo pre-registration plan before G3. | §1.2 (H2c), §6.2, §8 |

---

## Power Simulation Artifacts

- Simulation script: `src/analysis/power_analysis.py`
- Output log / JSON: `runs/power/power_results.json`
- Commit SHA: pending immediate commit.
