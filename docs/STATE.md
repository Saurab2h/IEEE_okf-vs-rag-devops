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
- [x] G0: Exact simulation power analysis executed (`src/analysis/power_analysis.py`, `runs/power/power_results.json`) with script SHA256 recorded
- [x] G0: Registration tracking created (`docs/registration_record.md`) — human will register committed protocol themselves
- [x] G0: Pre-registration v2.6 finalized (`docs/preregistration.md`) with deletion event unit of analysis, strict Holm headline power, floor cap override, zero-tolerance programmatic spot-check, exploratory interaction test, 5 min/item volunteer time, and dev-set pilot origin
- [ ] G0: Human review and approval of Pre-Registration v2.6 — STOP ← **HERE**
- [ ] G1: Repo and environment setup (lockfile, configs, smoke test)

## Last Session
**Date:** 2026-11-21
**Done (Revision 2.6):**
- Reconciled deletion events ($n=15$ events: 4 real, 11 synthetic) as unit of analysis for RQ5b across all sections; removed "$\ge 7$ extra deletion probes" line
- Fixed simulation line formatting in `power_analysis.py`; computed script hash (`102aefd094491722e1cfd106c494e1fe9c8c3c522d602733d94ba6ffa55bf6d0`) and saved in `runs/power/power_results.json`; pasted terminal output into §4.2; strictest Holm threshold ($\alpha=0.0125$) is headline; RQ2 power labeled as approximate
- Reworded hours cap so the 70-item floor (30 natural + 40 programmatic) can override the 10.0h ceiling if pilot unit speed is delayed, with logging in `docs/deviations.md`
- Pre-registered zero-tolerance programmatic spot-check failure rule (1 error = batch rejection/regeneration) and required automated unit tests for generators
- Labeled arm-by-stratum interaction test as exploratory and low-power; volunteer unit time updated to 5.0 min/item (2.92 h $\le 3$ h); stated 10 pilot items come from dev set
- Created `docs/gates/G0_addendum_rev2.6.md`

**Next (STOP — awaiting human approval):**
1. Human confirms edits in `docs/preregistration.md` v2.6
2. Human registers committed version on OSF / Zenodo themselves
3. Proceed to Gate G1 (Repo and environment setup)

**Resume command:**
```
cat docs/STATE.md
cat docs/preregistration.md
```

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
