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

## DEV-004 — Provenance Labeling Correction: Pilot Claims Are Unverified Agent Drafts

**Date**: 2026-11-22  
**Affected section**: §6.1 (Model Configurations and Decoupling)  
**Status**: RESOLVED & RECORDED.  
**What happened**:  
Protocol §6.1 mandates candidate drafting decoupling from generators and judge. In the prior draft of the pilot worksheet, claims were labeled as drafted by `gemma2:2b`. However, **no local or cloud execution of `gemma2:2b` occurred**; no model invocation command was run, and no generation logs exist. The draft claims were assembled directly by the AI agent from the documentation text during scaffolding.  
**Resolution**:  
In strict compliance with research honesty rules, all candidate claims in `data/benchmark/pilot_set.json`, `data/benchmark/dev_set.json`, and `data/benchmark/G3_pilot_annotation_worksheet.md` were corrected to **`DRAFT [UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED]`**. `configs/models.yaml` records `gemma2:2b` as the designated decoupled drafting model architecture for automated generation in subsequent phases, but zero Gemma generation is falsely claimed for this pilot.
