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
- [x] G0: Related-work matrix built (`docs/related_work_matrix.csv`) — 12 entries, 2 UNVERIFIED
- [x] G0: Novelty risks assessed (`docs/novelty_risks.md`)
- [x] G0: Pre-registration drafted (`docs/preregistration.md`) — awaiting human approval + commit SHA
- [ ] G0: Human verifies 2 UNVERIFIED papers (arXiv:2608.21829, doi:10.3390/app16136793)
- [ ] G0: Human approves pre-registration — STOP ← **HERE**
- [ ] G1: Repo and environment setup

## Last Session
**Date:** 2026-11-21
**Done:**
- Scaffold created (SHA 822819a)
- Free-Resource Inventory received
- Literature searched (11 mandatory papers; 9 verified, 2 UNVERIFIED)
- `docs/search_protocol.md`, `docs/related_work_matrix.csv`, `docs/novelty_risks.md` written
- `docs/preregistration.md` drafted (all RQs, hypotheses, stats, SESOI, stopping rules)
- `docs/gates/G0_literature_novelty_preregistration.md` written
- All committed (SHA 9d924f4)

**Next (STOP — awaiting human):**
1. Human verifies arXiv:2608.21829 and doi:10.3390/app16136793
2. Human approves pre-registration (or requests changes)
3. Human answers annotation scale question (G0 Q4)
4. Agent commits pre-registration with approved SHA, then proceeds to G1

**Open problems:**
- 2 UNVERIFIED papers must be checked before Related Work is finalized
- Annotation scale decision needed before G3 (see G0 gate report Q4)
- Venue decision needed before G13 (recommendation: MSR 2027)

**Resume command:**
```
cat docs/STATE.md
cat docs/gates/G0_literature_novelty_preregistration.md
```
Then await human approval of pre-registration and verification of UNVERIFIED papers.

## Session History
| Date | Gate | Action | Notes |
|------|------|--------|-------|
| 2026-11-21 | G0 | Scaffold created | Awaiting Free-Resource Inventory |

## UNVERIFIED Items
- All cited papers (to be fetched and verified at G0 and G13)

## Frozen Hashes
*(none yet — test set hash frozen at G3)*
