# G0 Gate Report — Addendum (Revision 2.2)

**Date:** 2026-11-21  
**Triggered by:** Human feedback on Pre-Registration Revision 2.1

---

## Detailed Summary of Refinements in v2.2

| Requirement | Implementation Detail | Location in `docs/preregistration.md` |
|---|---|---|
| **1. Complete Human-Time Budget Table** | Itemized budget covering pilot calibration (0.5h), test validation (4.6h), real-diff probes (1.2h), synthetic probes (0.0h, by construction), claim audit sample (1.0h, 60 claims), failure taxonomy (1.0h, 30 errors), judge disagreements (0.8h, 25 items), dev review/adjudication (0.5h). Total: **9.6 hours** (fits $\le 10$ h). Calibrated by a 10-item pilot at G3. | §5.1, §5.2 |
| **2. Fixed Test Composition & Slicing** | Static test set: **90 answerable + 20 perturbation unanswerable = 110 items**. Deletion probes ($\ge 15$ events) moved to change set. | §4.1, §4.4 |
| **3. Exact Simulation MDE Across All Slices** | Recomputed with `src/analysis/power_analysis.py` (seed 42, $S=20,000$):<br>- RQ1 confirmatory ($n=110$): $14.0\text{--}16.0$ pp<br>- RQ2 primary clustered ($M=120, N_{\text{eff}} \in [55, 86]$): $17.0\text{--}22.0$ pp<br>- RQ5 answerable over-refusal ($n=90$): $9.0\text{--}13.0$ pp<br>- RQ5 perturbation abstention ($n=20$): $29.0\text{--}39.0$ pp<br>- RQ5 zombie deletion probes ($n=15$): $33.0\text{--}41.0$ pp | §4.2 |
| **4. Justified Confirmatory Contrasts** | Updated confirmatory contrasts to **A+ vs B**, **A+ vs C**, **B vs C**, and **A vs A+**. Justified by eliminating the offline preprocessing compute confound (comparing A+ to B isolates representation under matched compute). A vs B and A vs C designated exploratory. A0 is baseline floor. | §1.1 |
| **5. Equivalence Conditions** | Declared via uncorrected paired 90% CIs. Clarified that equivalence within $\pm 10$ pp mathematically requires an observed difference near zero ($|\hat{\Delta}| \le 1\text{--}2$ pp). | §1.2 (RQ1) |
| **6. Single Primary RQ2 Contrast** | Arm A+ vs Arm B under **immediate refresh, pooled across all change types**. Analyzed via clustered GEE/GLMM. All other slices exploratory. | §1.2 (RQ2), §3.2 |
| **7. Redesigned H5b (Zombie Knowledge)** | Tested under immediate/batch refresh with deletions propagated to each arm. Evaluated via directional paired exact test on $n \ge 15$ deletion probes; labeled low-power / exploratory. | §1.2 (H5b), §3.5 |
| **8. RQ5 Item-Level Paired Contrasts** | Confirmatory tests framed as binary item-level correct abstention and over-refusal. Precision and recall reported descriptively with bootstrap CIs. | §1.2 (RQ5), §3.5 |
| **9. Gap-Free Agreement Decision Table** | Full decision table covering all ranges of $\kappa$, $\text{AC}_1$, and $P_o$ with exact thresholds ($\ge 0.70$ / $[0.60, 0.70)$ / $< 0.60$) and required actions (accept, document limitation, STOP gate). Analytical 95% CIs reported. | §5.3 |
| **10. Blind Volunteer Protocol** | Volunteer annotates 35 items strictly blind to candidate drafts, model names, and arm identities. | §5.2 |
| **11. Model Decoupling** | Removed hard-coded model weights from pre-registration; fixed at G1.5 with drafting model distinct from generators. | §6.1 |
| **12. H4b Break-Even Formula & No Break-Even Rule** | Added per-query cost term $Q \cdot C_{\text{query}}$. Formalized "no break-even rule" ($N^* = \infty$) when OKF marginal change and query costs exceed RAG. | §1.2 (H4b), §3.4 |
| **13. Exact Odds Ratio Intervals** | Exact conditional Clopper-Pearson / Fisher exact intervals specified for discordant odds ratios. | §3.1 |
| **14. Typo Fix** | Corrected "upside index insertion" to "vector index insertion" in H2c. | §1.2 (H2c) |
| **15. Registration Tracking** | Created `docs/registration_record.md` with explicit plan for OSF/Zenodo deposit immediately post-approval, prior to G1. | §8, `docs/registration_record.md` |

---

## Commit Record
- Pre-registration protocol: `docs/preregistration.md` (v2.2)
- Registration tracking: `docs/registration_record.md`
- Power analysis script & output: `src/analysis/power_analysis.py`, `runs/power/power_results.json`
