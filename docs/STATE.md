# STATE.md — Session Log

## Current Phase
**Phase A — Foundations**
**Current Gate: G0 (STOP) — Literature protocol, novelty risks, pre-registration**

## Free-Resource Inventory (answered 2026-11-21)
- **Hardware:** Apple Silicon Mac (M1/M2/M3/M4), 8 GB RAM, no discrete GPU
- **GPU notebooks:** Both Kaggle (~30 GPU-h/week) and Google Colab (free tier)
- **Annotators:** 1 annotator (the human), ≤10 hours total
- **Domain:** Domain 1 only — Kubernetes/Docker/deployment/rollback/incident response
- **OKF compilation:** Local LLM (Ollama), fully automated
- **Target venue:** Not yet decided — will suggest after literature search

## Implications for Design
- **Small ARM CPU with 8 GB RAM** → primary generator must fit in RAM (Llama 3.2 3B Q4 ≈ 2 GB, Qwen2.5 3B Q4 ≈ 2 GB). Two families: Llama family (Meta) and Qwen family (Alibaba). Will calibrate at G1.5 with Kaggle for the larger secondary model.
- **1 annotator, ≤10 h** → stratified double annotation is not possible. Use Annotator 1 for all items; use the local judge as a second pass for discordance flagging; report this as a **stated limitation**; target the honest minimum double-annotation of 30% (all unanswerable + multi-hop). Consult the pre-registration note below.
- **Kaggle + Colab** → Kaggle is primary (reliable ~30 GPU-h/week); Colab is fallback for small jobs.
- **B-plain** → keep (automated, zero extra human cost).
- **Domain 2** → deferred. Not attempted.

## Status
- [x] G0: Free-Resource Inventory received from human
- [x] G0: Search protocol written (`docs/search_protocol.md`)
- [x] G0: Related-work matrix built (`docs/related_work_matrix.csv`) — 13 entries, all VERIFIED
- [x] G0: Novelty risks assessed (`docs/novelty_risks.md`) — 6 unique contributions survive
- [x] G0: Comprehensive exact simulation power analysis executed (`src/analysis/power_analysis.py`, `runs/power/power_results.json`)
- [x] G0: Registration tracking created (`docs/registration_record.md`)
- [x] G0: Pre-registration v2.2 finalized (`docs/preregistration.md`) with human-time budget table, unconfounded contrasts, gap-free agreement rules, and exact clustered/paired MDEs
- [ ] G0: Human review and approval of Pre-Registration v2.2 — STOP ← **HERE**
- [ ] G1: Repo and environment setup (lockfile, configs, smoke test)

## Last Session
**Date:** 2026-11-21
**Done (this sub-session):**
- Expanded `src/analysis/power_analysis.py` (seed 42, $S=20,000$) to simulate all distinct analytical slices: static RQ1 ($n=110$), clustered RQ2 ($M=120, N_{\text{eff}} \in [55, 86]$), RQ5 answerable over-refusal ($n=90$), RQ5 perturbation abstention ($n=20$), and RQ5 zombie deletion probes ($n=15$)
- Created `docs/registration_record.md` to track commit SHAs, public OSF/Zenodo pre-registration, and frozen benchmark hashes
- Finalized `docs/preregistration.md` (v2.2):
  1. Full human-time budget table (calibrated pilot + validation + descoped audits = 9.6h human, 1.75h volunteer)
  2. Fixed test composition: 90 answerable + 20 perturbation unanswerable ($n=110$); deletion probes ($\ge 15$) moved to change set
  3. Confirmatory contrasts updated to unconfounded set (A+ vs B, A+ vs C, B vs C, A vs A+); A0 as sanity floor
  4. Equivalence explicitly defined via uncorrected paired 90% CIs with observed difference near zero ($|\hat{\Delta}| \le 1\text{--}2$ pp)
  5. Single primary RQ2 contrast (immediate refresh, pooled across changes) with clustered GEE/GLMM analysis
  6. Redesigned H5b (zombie knowledge) under immediate/batch refresh with paired exact test on $n \ge 15$ deletion probes
  7. RQ5 confirmatory tests framed as item-level paired outcomes; precision/recall descriptive with bootstrap CIs
  8. RQ3 framed as parameter estimation with Wilson 95% CI over $\ge 300$ audited claims and pre/post lint risk reduction
  9. Gap-free agreement decision table with exact 95% CIs
  10. Volunteer annotator strictly blinded to LLM drafts
  11. Hard-coded model weights removed; fixed at G1.5 with drafting model decoupled from generators
  12. Per-query inference cost and "no break-even rule" ($N^* = \infty$) added to H4b
  13. Exact conditional confidence intervals specified for odds ratios
  14. Typo fixed in H2c
- Created `docs/gates/G0_addendum_rev2.2.md`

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
