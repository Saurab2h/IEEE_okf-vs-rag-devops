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
- [ ] G0: Search protocol written + literature fetched
- [ ] G0: Related-work matrix built
- [ ] G0: Novelty risks assessed
- [ ] G0: Pre-registration drafted and committed

## Last Session
**Date:** 2026-11-21
**Done:** Repository scaffolded. AGENTS.md, PROJECT_PROMPT.md, STATE.md, docs/gates/ created. G0 initiated — Free-Resource Inventory question asked to human.
**Next:** Await human answers to Free-Resource Inventory, then begin literature search and pre-registration.
**Open problems:** None yet.
**Resume command:** `cat docs/STATE.md` then proceed with G0 tasks once human responds.

## Session History
| Date | Gate | Action | Notes |
|------|------|--------|-------|
| 2026-11-21 | G0 | Scaffold created | Awaiting Free-Resource Inventory |

## UNVERIFIED Items
- All cited papers (to be fetched and verified at G0 and G13)

## Frozen Hashes
*(none yet — test set hash frozen at G3)*
