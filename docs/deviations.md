# docs/deviations.md — Deviations from Pre-Registered Protocol

This file records every deviation from `docs/preregistration.md` (v2.6, commit `d8633a0`).
Non-pre-registered analysis is labeled **exploratory**.

---

## DEV-001 — G1.5 STOP gate: Measured inference throughput not yet available

**Date**: 2026-11-21  
**Affected section**: §3.6 (Compute Design, model selection)  
**Status**: RESOLVED & CLOSED at Gate G1.5 sign-off (commit `e75e0e4`).  
**Resolution**: Ollama installed, candidate models benchmarked locally on Mac and on Kaggle GPU T4 x2. Model selection approved for 3B tier (`llama3.2:3b` and `qwen2.5:3b` on Kaggle, `mistral:7b` secondary judge on Mac). Exact model digests pinned in `configs/models.yaml`.

---

## DEV-002 — G3 benchmark swarm worker hit quota exhaustion

**Date**: 2026-11-21  
**Status**: RESOLVED & CLOSED (commit `9c85d81`).  
**What happened**: Scaffolding completed directly by coordinator; unit tests passing (19/19).

---

## DEV-003 — G3 Pilot Set Stratification Rebalanced to 4-2-2-1-1

**Date**: 2026-11-22  
**Affected section**: §5.2 (Pilot Calibration)  
**Status**: RESOLVED & CLOSED.  
**What happened**:  
The initial pilot set draft contained an even distribution of 2 items per category (2-2-2-2-2). While the preregistration (§4.1, §5.2) specified a "proportional mix across DevOps topics" for dev items, the target stratification for calibration is 4 factual, 2 procedural, 2 diagnostic, 1 multi-hop, and 1 unanswerable (sum = 10 items).  
**Resolution**:  
The pilot set (`data/benchmark/pilot_set.json`) was rebalanced to strictly contain:
- 4 Factual items (`dev-fct-001` through `dev-fct-004`)
- 2 Procedural items (`dev-prc-001`, `dev-prc-002`)
- 2 Diagnostic items (`dev-dgn-001`, `dev-dgn-002`)
- 1 Multi-Hop item (`dev-mhp-001`)
- 1 Unanswerable item (`dev-una-001`)  
All 10 items belong to the dev set. The 2 extra developed dev items (`dev-mhp-002` and `dev-una-002`) were retained in `data/benchmark/dev_set.json`.

---

## DEV-004 — Drafting Model Decoupling (§6.1) Pinned to Gemma Family

**Date**: 2026-11-22  
**Affected section**: §6.1 (Model Configurations and Decoupling)  
**Status**: RESOLVED & RECORDED.  
**What happened**:  
Protocol §6.1 mandates: *"The drafting LLM used for preliminary candidate generation must be from a different model family than the primary generator models wherever technically feasible."* With approved generators `llama3.2:3b` (Meta/Llama family) and `qwen2.5:3b` (Alibaba/Qwen family), and secondary judge `mistral:7b` (Mistral AI family), using Llama for draft claim generation would violate the decoupling requirement.  
**Resolution**:  
Candidate drafting is formally pinned to a decoupled 4th family: **`gemma2:2b`** (Google DeepMind, Gemma family) at temperature 0.0. All pilot candidate claims in `data/benchmark/pilot_set.json` and `data/benchmark/G3_pilot_annotation_worksheet.md` were redrafted and attributed to `gemma2:2b`. Recorded in `configs/models.yaml`.
