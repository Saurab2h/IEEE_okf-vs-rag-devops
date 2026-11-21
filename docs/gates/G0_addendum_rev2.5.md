# G0 Gate Report — Addendum (Revision 2.5)

**Date:** 2026-11-21  
**Triggered by:** Human feedback on Pre-Registration Revision 2.4

---

## Detailed Summary of Refinements in v2.5

| Requirement | Implementation Detail | Location in `docs/preregistration.md` |
|---|---|---|
| **1. Adaptation Formula Constant & Worked Example** | Corrected fixed-overhead constant to **$5.14\text{ hours}$** ($308.5\text{ minutes}$). Explicitly stated that the 70-item floor assumes **$N_{\text{tier2}} = 40\text{ programmatic items}$** and **$N_{\text{tier1}} = 30\text{ natural items}$**. Recomputed worked example at $\mu_{\text{unit}} = 6.0\text{ min/item}$ yielding **41 natural + 65 programmatic = 106 total test items**. | §5.2 |
| **2. Removal of "Fisher" for Paired Design** | Replaced "Fisher" with exact paired methods (paired exact sign test or Clopper-Pearson on discordant pairs) across all protocol sections. | §1.2 (H5b), §2.1, §3.5, §4.1 |
| **3. Exact Change Event Matrix** | Pre-registered exact matrix across 5 types $\times$ 8 events = 40 events (120 probes):<br>- Add: 3 real, 5 synthetic = 8<br>- Modify: 3 real, 5 synthetic = 8<br>- Delete: 4 real, 4 synthetic = 8<br>- Contradict: 3 real, 5 synthetic = 8<br>- Version: 3 real, 5 synthetic = 8<br>Total: 16 real-diff (48 probes) + 24 synthetic (72 probes) = 40 events (120 probes). | §4.1, §4.3 |
| **4. Volunteer Fallback Protocol** | Added self-reannotation fallback: blinded re-annotation of 35 items after $\ge 7$-day washout period; reported as intra-rater agreement (test-retest reliability) and labeled in *Threats to Validity* as a weaker reliability control. | §5.3 |
| **5. Primary Pooled Analysis & Interaction Test** | Pooled test set ($n = 90$ answerable items) pre-registered as primary confirmatory test. Tier 1 and Tier 2 strata reported separately. Pre-registered likelihood-ratio test of arm-by-stratum interaction via mixed-effects logistic regression. | §1.2 (RQ1), §3.1 |
| **6. Power Table Update & Simulation Output** | Removed "any-contrast power" from table. Documented explicit Holm-adjusted per-contrast power and unadjusted power ($\alpha = 0.05$). Pasted actual terminal output of `src/analysis/power_analysis.py` directly into document. | §4.2 |
| **7. H2c Latency Correction** | Corrected comparison arm from Arm A to **Arm A+** in H2c latency hypothesis. | §1.2 (H2c) |
| **8. RQ3 Precision Caveat** | Explicitly documented that the two-phase cluster-bootstrap confidence interval will be reported as computed and may be wide due to finite sample constraints ($n = 40\text{--}60$ claims). | §1.2 (RQ3), §3.3 |
| **9. Strict Hold on Registration** | Public registration on OSF/Zenodo is held until explicit human approval. | §8, `docs/registration_record.md` |

---

## Artifacts Updated
- `docs/preregistration.md` (Revision 2.5)
- `src/analysis/power_analysis.py` (v2.5 simulation script)
- `runs/power/power_results.json`
- `docs/registration_record.md`
- `docs/STATE.md`
