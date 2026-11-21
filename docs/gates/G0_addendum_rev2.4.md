# G0 Gate Report — Addendum (Revision 2.4)

**Date:** 2026-11-21  
**Triggered by:** Human feedback on Pre-Registration Revision 2.3

---

## Detailed Summary of Refinements in v2.4

| Requirement | Implementation Detail | Location in `docs/preregistration.md` |
|---|---|---|
| **1. Uncompressed Human-Time Budget** | Every task calculated strictly as units $\times$ unit time (summing to 563.5 min = **9.39 hours**, $\le 10$ h). Adopted **Two-Tier Benchmark**: Tier 1 (40–50 hand-validated natural items) + Tier 2 (60–70 programmatic items with gold by construction, 10% human spot-check). Strata reported separately and pooled. Expected test size: **100–120 items**. Reconciled 70-item floor (30 natural + 40 programmatic under adverse pilot). | §5.1, §5.2 |
| **2. Random $N_d$ Sampling & Power Output** | Confirmed `src/analysis/power_analysis.py` draws $N_d \sim \text{Binomial}(n, \pi_d)$ per iteration. Exact simulation re-run ($S=20,000$, seed 42):<br>- RQ1 confirmatory ($n=90$): MDE = $13.0\text{ pp}$ ($\pi_d=0.15$), $15.0\text{ pp}$ ($\pi_d=0.20$), $17.0\text{ pp}$ ($\pi_d=0.25$), $18.0\text{ pp}$ ($\pi_d=0.30$).<br>- Equivalence analysis SE and 90% CI margin of error computed analytically ($7.75\text{--}9.50\text{ pp}$); equivalence inside $[-10, +10]$ confirmed only if $|\hat{\Delta}| \le 1\text{--}2\text{ pp}$.<br>- Documented assumption behind any-contrast power: all 4 contrasts share true effect $\delta$. | §1.2, §4.2 |
| **3. RQ5a & RQ5b Descriptive Specification** | RQ5a ($n=20$ unanswerable) and RQ5b ($n\ge 15$ zombie deletions) designated as purely descriptive evaluations with exact intervals; all confirmatory significance claims removed due to low power. | §1.1, §1.2, §3.5 |
| **4. Two-Phase Design-Aware Estimator for RQ3** | Upgraded to Horvitz-Thompson double-sampling estimator $\hat{P}_{\text{two-phase}} = (N_1/N)\bar{y}_1 + (N_0/N)\bar{y}_0$. Both uncorrected machine rate $\hat{P}^*$ and corrected rate reported. Cluster bootstrap across concept files includes the sampling step. | §1.2 (RQ3), §3.3 |
| **5. Primary RQ2 Estimator Fixed** | Fixed **paired cluster bootstrap** as primary estimator (resampling $K=40$ change events with replacement). Small-sample bias-corrected GEE designated as sensitivity analysis. | §1.2 (RQ2), §3.2 |
| **6. Gap-Free Agreement Decision Table** | Formally assigned ($\kappa \ge 0.70$ or $\text{AC}_1 \ge 0.75$ with $80\% \le P_o < 85\%$) to Tier 2 (moderate agreement, targeted clarification). All ranges mutually exclusive and comprehensive. | §5.3 |
| **7. Platform & H4b Break-Even Refinements** | Platform specified as **"macOS, 16GB RAM"** (and 512GB SSD). Added ties and explicit Case 4 update-driven formula to break-even model. Primary token unit is generative LLM tokens; embedding tokens reported in secondary cost tables. | §1.2 (H4b), §3.4, §6.1 |
| **8. Stratified Pilot & Mid-Course Timing Check** | G3 calibration pilot ($n=10$) stratified across question types. 10-minute mid-course timing check added after 25 Tier 1 natural items. | §5.1, §5.2 |
| **9. Strict Hold on Registration** | Public registration on OSF/Zenodo is held until explicit human approval. | §8, `docs/registration_record.md` |

---

## Artifacts Updated
- `docs/preregistration.md` (Revision 2.4)
- `src/analysis/power_analysis.py` (v2.4 random $N_d$ simulation)
- `runs/power/power_results.json`
- `docs/registration_record.md`
- `docs/STATE.md`
