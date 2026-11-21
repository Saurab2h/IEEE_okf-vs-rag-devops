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
- [x] G0: Pre-registration v2.5 finalized (`docs/preregistration.md`) with 5.14h adaptation constant, 40-item floor Tier 2, 6 min/item worked example, paired sign test for deletions, exact change matrix, volunteer fallback, pooled primary analysis with arm-by-stratum interaction, and printed simulation output
- [ ] G0: Human review and approval of Pre-Registration v2.5 — STOP ← **HERE**
- [ ] G1: Repo and environment setup (lockfile, configs, smoke test)

## Last Session
**Date:** 2026-11-21
**Done (Revision 2.5):**
- Corrected adaptation fixed-overhead constant to 5.14 hours ($308.5\text{ min}$); explicitly reconciled 70-item floor as 30 natural + 40 programmatic items; recomputed worked example at $\mu_{\text{unit}} = 6.0\text{ min/item}$ yielding $41\text{ natural} + 65\text{ programmatic} = 106\text{ items}$
- Replaced "Fisher" with exact paired methods (paired exact sign test or Clopper-Pearson on discordant pairs) throughout
- Pre-registered exact change event matrix across 5 types $\times$ 8 events = 40 events (16 real-diff, 24 synthetic)
- Added volunteer fallback: blinded self-reannotation after $\ge 7$-day washout period, reported as intra-rater agreement and labeled in Threats to Validity as weaker reliability control
- Pre-registered pooled analysis as primary confirmatory test, with Tier 1 and Tier 2 strata reported separately and a likelihood-ratio test of arm-by-stratum interaction
- Replaced "any-contrast power" with explicit Holm-adjusted per-contrast power and unadjusted power ($\alpha=0.05$); pasted actual terminal output of `src/analysis/power_analysis.py` into document
- Corrected Arm A to Arm A+ in H2c latency hypothesis
- Added caveat that RQ3 two-phase cluster-bootstrap CI will be reported as computed and may be wide due to finite sample size
- Created `docs/gates/G0_addendum_rev2.5.md`

**Next (STOP — awaiting human approval):**
1. Human reviews `docs/preregistration.md` v2.5 and gives approval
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
