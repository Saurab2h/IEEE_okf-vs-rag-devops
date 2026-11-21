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
- [x] G0: Exact simulation power analysis executed (`src/analysis/power_analysis.py`, `runs/power/power_results.json`)
- [x] G0: Pre-registration v2.1 finalized (`docs/preregistration.md`) with 10 reviewer-hardened updates
- [ ] G0: Human review and approval of Pre-Registration v2.1 — STOP ← **HERE**
- [ ] G1: Repo and environment setup (lockfile, configs, smoke test)

## Last Session
**Date:** 2026-11-21
**Done (this sub-session):**
- Built exact simulation-based power analysis script (`src/analysis/power_analysis.py`) and ran 20,000 Monte Carlo runs (`runs/power/power_results.json`)
- Produced `docs/preregistration.md` v2.1 with all 10 requested changes:
  1. Exact simulation MDE numbers ($14.0\text{--}16.0$ pp at realistic $\pi_d \in [0.20, 0.30]$)
  2. 4 confirmatory contrasts (A vs B, A vs C, B vs C, A vs A+) with Holm correction; A0 as sanity check; all other pairs exploratory
  3. Equivalence via paired 90% CIs strictly inside $\pm 10$ pp; 7 pp sensitivity removed
  4. Change-probe clustered analysis (GLMM / GEE / cluster bootstrap; $N_{\text{eff}} \approx 67$)
  5. Honest annotation breakdown: synthetic changes validated by construction; real diffs hand-validated; total $\approx 9.1$ hours
  6. Unanswerable items increased to $\ge 30$ (deletion-derived + perturbation-derived)
  7. RQ3 framed as parameter estimation (Wilson 95% CI over $\ge 300$ audited claims, pre/post lint risk reduction)
  8. Agreement metrics harmonized: Percent Agreement, Cohen's kappa, and Gwet's AC1
  9. Volunteer annotator strictly blinded to LLM candidate drafts; drafting model logged
  10. Item-level A0 contamination rule ($\ge 50\%$ claims); H2c reworded for automated recompilation; OSF/Zenodo registration plan
- Added `docs/gates/G0_addendum_rev2.1.md`

**Next (STOP — awaiting human approval):**
1. Human reviews `docs/preregistration.md` v2.1 and gives final approval
2. Agent records commit SHA in preregistration and proceeds to G1 (Repo and environment)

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
