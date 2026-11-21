# G0 Gate Report — Addendum (Revision 2.6)

**Date:** 2026-11-21  
**Triggered by:** Human approval subject to specific protocol edits (v2.6)

---

## Detailed Summary of Edits Applied in v2.6

| Edit | Implementation Detail | Location in `docs/preregistration.md` |
|---|---|---|
| **1. Deletion Event as Unit of Analysis & Reconciled Count** | Deletion event established as unit of analysis for RQ5b. Exactly 15 deletion events pre-registered (4 real-diff, 11 synthetic). Reconciled across §1.2, §3.5, §4.1, and §4.3; historical line "$\ge 7$ extra deletion probes" completely removed. | §1.2 (H5b), §3.5, §4.1, §4.3 |
| **2. Fixed Small-$n$ Power Simulation & Hash Recording** | Fixed simulation formatting in `src/analysis/power_analysis.py`; saved script SHA-256 hash (`102aefd094491722e1cfd106c494e1fe9c8c3c522d602733d94ba6ffa55bf6d0`) in `runs/power/power_results.json`. Actual terminal output pasted directly into §4.2. Strictest Holm threshold ($\alpha_1 = 0.0125$) made headline; RQ2 power labeled as approximate. | §4.2 |
| **3. Adaptation Fixed-Overhead Constant & Floor Override** | Fixed-overhead constant corrected to **$5.14\text{ hours}$** ($308.5\text{ minutes}$). Explicitly stated that the 70-item floor assumes **$N_{\text{tier2}} = 40\text{ programmatic items}$** and **$N_{\text{tier1}} = 30\text{ natural items}$**. Recomputed worked example at $\mu_{\text{unit}} = 6.0\text{ min/item}$ yielding **41 natural + 65 programmatic = 106 total test items**. Authorized the 70-item floor to override the 10.0-hour cap if pilot pace is severely delayed, requiring time overages to be logged in `docs/deviations.md`. | §5.1, §5.2 |
| **4. Zero-Tolerance Programmatic Spot-Check Failure Rule** | Mandated automated unit tests for all synthetic item generator scripts. Established zero-tolerance rule: 1 error in 10% spot-check triggers rejection of the programmatic batch, generator debugging, regeneration, and an expanded 20% spot-check before freezing. | §4.1, §4.4 |
| **5. Exploratory Interaction Test & Volunteer Timing** | Arm-by-stratum interaction test labeled explicitly as exploratory and low-power. Volunteer unit time updated to 5.0 min/item (35 items $\times$ 5 min = 175 min = 2.92 h $\le 3$ h). Stated that 10 pilot calibration items are drawn directly from the dev set. | §1.2, §3.1, §5.1, §5.2 |
| **6. Paired Exact Tests for Deletions** | Replaced all references to "Fisher" with paired exact methods (paired exact sign test or Clopper-Pearson on discordant pairs). | §1.2, §2.1, §3.5, §4.1 |
| **7. H2c Latency Arm** | Maintained comparison as Arm A+ vs. Arm B in H2c latency hypothesis. | §1.2 (H2c) |
| **8. RQ3 Precision Caveat** | Explicitly stated that the two-phase cluster-bootstrap confidence interval will be reported as computed and may be wide due to finite sample constraints. | §1.2, §3.3 |
| **9. Registration Policy** | Public registration on OSF/Zenodo is strictly held until explicit human approval. | §8, `docs/registration_record.md` |

---

## Artifacts Updated
- `docs/preregistration.md` (Revision 2.6)
- `src/analysis/power_analysis.py` (v2.6 simulation script with SHA-256 recording)
- `runs/power/power_results.json`
- `docs/registration_record.md`
- `docs/STATE.md`
