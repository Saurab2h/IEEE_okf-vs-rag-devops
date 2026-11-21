# G0 Gate Report — Addendum (Revision 2.3)

**Date:** 2026-11-21  
**Triggered by:** Human feedback on Pre-Registration Revision 2.2

---

## Detailed Summary of Refinements in v2.3

| Requirement | Implementation Detail | Location in `docs/preregistration.md` |
|---|---|---|
| **1. Hardware & Path Cleaning** | Confirmed machine: **Apple Silicon Mac, 16 GB RAM, 512 GB SSD**. Removed "8GB RAM" and removed all absolute `file:///` URLs. | §6.1, `docs/STATE.md` |
| **2. RQ1 Outcome Defined on Answerable Items** | Defined claim-level correctness outcome strictly on the **$n = 90$ answerable items**. Recomputed exact power simulation: MDE = $15.0\text{--}17.0$ pp at $\pi_d \in [0.20, 0.25]$. | §1.2 (RQ1), §4.2 |
| **3. H5a Contrast & Explicit Multiplicity Families** | H5a restricted to **one primary contrast: Arm A+ vs. Arm B**. Stated explicit correction family for each RQ (RQ1: 4 contrasts with Holm $\alpha=0.05$; RQ2: single primary contrast $\alpha=0.05$; RQ5a,b,c: single primary contrasts; RQ3, RQ4: estimation/descriptive). | §1.1, §1.2, §3.5 |
| **4. Human Time at 5 min/item & Pilot Adaptation Rule** | Replanned baseline at 5.0 min/item. Pre-registered exact adaptation rule: after 10-item pilot at G3, if projected hours $> 10.0$ h, scale down test set to $N_{\text{test}}^{\text{adapted}} = \max(70, \lfloor (10.0 - 3.67)/\mu_{\text{unit}} \rfloor)$ and recompute MDE before freezing. | §5.1, §5.2 |
| **5. RQ3 Claim Fidelity Upgrades** | Oversampled auditor-flagged claims for human review (100% of flags + random cleared sample = 60 claims). Evaluated auditor sensitivity/specificity, applied Rogan-Gladen adjusted prevalence estimator, and computed 95% CIs via cluster bootstrap across OKF concept files. | §1.2 (RQ3), §3.3 |
| **6. H4b 2D Break-Even Space (Total Tokens Primary)** | Designated **total LLM tokens** as single primary cost metric. Formalized break-even as a 2D region over $(N, Q)$ with 4 exhaustive cases defined (Case 1: query-driven amortization; Case 2: RAG dominance/empty break-even; Case 3: OKF dominance; Case 4: update-driven amortization). | §1.2 (H4b), §3.4 |
| **7. RQ2 Multi-Arm Cluster & Bias-Corrected GEE** | Cluster defined as Change Event $k$ containing all arms' probe responses. Primary estimation: small-sample bias-corrected GEE (Kauermann-Carroll / Mancl-DeRouen) or paired cluster bootstrap. | §1.2 (RQ2), §3.2 |
| **8. Decoupled Planned Contrasts & Table Relabeling** | Relabeled power table column to "Any-Contrast Power". Decoupled planned pairwise contrasts from omnibus test. Marked equivalence margin $\pm 10$ pp as approximate ($|\hat{\Delta}| \le 1\text{--}2$ pp required). | §1.1, §1.2, §3.1, §4.2 |
| **9. No Pre-Registration Deposit Before Approval** | Pre-registration registration on OSF/Zenodo is held until explicit human approval. | §8, `docs/registration_record.md` |

---

## Artifacts Updated
- `docs/preregistration.md` (Revision 2.3)
- `src/analysis/power_analysis.py` (v2.3 simulation script)
- `runs/power/power_results.json` (Exact simulation numbers)
- `docs/registration_record.md`
- `docs/STATE.md`
