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
- [x] G0: Pre-registration v2.0 written (`docs/preregistration.md`) — SESOI=10pp, MDE=~10pp, 110 test items, kappa plan, change-probe plan
- [ ] G0: **Human approves pre-registration v2.0 → agent commits + records SHA** ← STOP HERE
- [ ] G1: Repo and environment setup

## Last Session
**Date:** 2026-11-21
**Done (this sub-session):**
- Verified arXiv:2608.21829 = "Training a Knowledge Base: Supervised Structure Learning for Agent-Curated Document Stores" (Pan & Yu)
- Verified doi:10.3390/app16136793 = "Agentic Knowledge Curation Versus Full-Context Retrieval…" (Martín et al., Applied Sciences 2026)
- Updated `docs/related_work_matrix.csv` (all 13 entries now HUMAN_VERIFIED or SEARCH_VERIFIED)
- Updated `docs/novelty_risks.md` (all UNVERIFIED rows resolved; 6 unique contributions survive)
- Rewrote `docs/preregistration.md` v2.0: SESOI=10pp, MDE≈10pp at n=110, 100–120 test items, 60 dev, 35-item kappa subset, change-probe gold-answer plan
- Added `docs/gates/G0_addendum_rev2.md`

**Next (STOP — awaiting human):**
1. Human reads `docs/preregistration.md` and says "approved"
2. Agent commits with SHA and records it in preregistration.md
3. Proceed to G1 (repo and environment)

**Open problems:**
- Full text of all 13 papers still to be read (before G13 / Related Work section)
- Venue decision deferred to G12
- MDE update if pilot discordance < 15%

**Resume command:**
```
cat docs/STATE.md
cat docs/preregistration.md
```
Then await human approval of pre-registration v2.0.

## Session History
| Date | Gate | Action | Notes |
|------|------|--------|-------|
| 2026-11-21 | G0 | Scaffold created | Awaiting Free-Resource Inventory |

## UNVERIFIED Items
- All cited papers (to be fetched and verified at G0 and G13)

## Frozen Hashes
*(none yet — test set hash frozen at G3)*
