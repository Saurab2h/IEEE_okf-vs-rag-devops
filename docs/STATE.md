# STATE.md — Session Log

## Current Phase
**Phase A — Foundations**
**Current Gate: G0 (STOP) — Literature protocol, novelty risks, pre-registration**

## Free-Resource Inventory (confirmed 2026-11-21)
- **Hardware:** Apple Silicon Mac (M-series), 16 GB RAM, 512 GB SSD, no discrete GPU
- **GPU notebooks:** Both Kaggle (~30 GPU-h/week) and Google Colab (free tier)
- **Annotators:** 1 primary annotator (human, ≤10 hours) + 1 volunteer annotator (≤3 hours for 35-item kappa subset)
- **Domain:** Domain 1 only — Kubernetes/Docker/deployment/rollback/incident response
- **OKF compilation:** Local LLM (Ollama), fully automated
- **Target venue:** Not yet decided — candidate search at G12

## Implications for Design
- **Apple Silicon with 16 GB RAM & 512 GB SSD** → models up to ~7B-8B Q4 (~4.5–5 GB RAM) or 3B-4B Q4 (~2–2.5 GB RAM) can run comfortably alongside OS and system processes without swap thrashing. Two families: Llama family and Qwen family. Exact model digests and sizing pinned at G1.5 calibration.
- **1 annotator (≤10 h) + 1 volunteer (≤3 h)** → Pre-registered human-time budget table (§5.1) caps human tasks at 10.0 h with a pilot-triggered test size adaptation rule (§5.2, floor $N_{\text{floor}} = 70$). 35-item kappa subset double-annotated blind by volunteer.
- **Kaggle + Colab** → Kaggle is primary (reliable ~30 GPU-h/week); Colab is fallback for small jobs.
- **B-plain** → keep (automated, zero extra human cost).
- **Domain 2** → deferred. Not attempted.

## Status
- [x] G0: Free-Resource Inventory received & confirmed (macOS, 16 GB RAM, 512 GB SSD)
- [x] G0: Search protocol written (`docs/search_protocol.md`)
- [x] G0: Related-work matrix built (`docs/related_work_matrix.csv`) — 13 entries, all VERIFIED
- [x] G0: Novelty risks assessed (`docs/novelty_risks.md`) — 6 unique contributions survive
- [x] G0: Random Nd simulation power analysis executed (`src/analysis/power_analysis.py`, `runs/power/power_results.json`) for $n=90$, clustered RQ2, and RQ5 slices
- [x] G0: Registration tracking created (`docs/registration_record.md`) — deposit strictly held pending approval
- [x] G0: Pre-registration v2.4 finalized (`docs/preregistration.md`) with uncompressed human-time table, two-tier benchmark, Horvitz-Thompson two-phase fidelity audit, paired cluster bootstrap RQ2, descriptive RQ5a/b, and gap-free agreement rules
- [ ] G0: Human review and approval of Pre-Registration v2.4 — STOP ← **HERE**
- [ ] G1: Repo and environment setup (lockfile, configs, smoke test)

## Last Session
**Date:** 2026-11-21
**Done (Revision 2.4):**
- Recomputed human-time budget table as units $\times$ unit time without squeezing (total 563.5 min = 9.39 h, strictly within $\le 10$ h cap)
- Established two-tier benchmark: Tier 1 (40–50 hand-validated natural items) + Tier 2 (60–70 programmatic items with gold by construction, 10% human spot-check); strata reported separately and pooled; expected test size 100–120 items; reconciled 70-item floor (30 natural + 40 programmatic)
- Confirmed `power_analysis.py` draws $N_d \sim \text{Binomial}(n, \pi_d)$ randomly per simulation; re-ran simulation (seed 42, $S=20,000$); computed analytical SE and 90% CI for equivalence
- Designated RQ5a ($n=20$) and RQ5b ($n\ge 15$) as descriptive analyses with exact intervals; removed confirmatory significance claims
- Upgraded RQ3 to design-aware Horvitz-Thompson double-sampling estimator with cluster bootstrap resampling concept files and sampling step
- Fixed paired cluster bootstrap as primary RQ2 estimator; small-sample bias-corrected GEE as sensitivity analysis
- Fixed agreement decision table gap: assigned ($\kappa \ge 0.70$ or $\text{AC}_1 \ge 0.75$ with $80\% \le P_o < 85\%$) to Tier 2
- Formulated ties and explicit Case 4 formula in H4b break-even model; designated generative LLM tokens as primary cost metric; embedding tokens secondary
- Stratified pilot at G3 across question types; added mid-course timing check after 25 Tier 1 natural items
- Updated platform text to "macOS, 16GB RAM"
- Created `docs/gates/G0_addendum_rev2.4.md`

**Next (STOP — awaiting human approval):**
1. Human reviews `docs/preregistration.md` v2.4 and gives approval
2. Record commit SHA in `docs/registration_record.md`
3. Advance to G1 (Repo and environment setup)

**Resume command:**
```
cat docs/STATE.md
cat docs/preregistration.md
```

**Next (STOP — awaiting human approval):**
1. Human reviews `docs/preregistration.md` v2.2 and gives approval
2. Record commit SHA in `docs/registration_record.md`
3. Deposit on OSF Registries
4. Proceed to G1 (Repo and environment setup)

**Resume command:**
```
cat docs/STATE.md
cat docs/preregistration.md
```

## Session History
| Date | Gate | Action | Notes |
|------|------|--------|-------|
| 2026-11-21 | G0 | Scaffold created | Awaiting Free-Resource Inventory |

## UNVERIFIED Items
- All cited papers (to be fetched and verified at G0 and G13)

## Frozen Hashes
*(none yet — test set hash frozen at G3)*
