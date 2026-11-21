# docs/deviations.md — Deviations from Pre-Registered Protocol

This file records every deviation from `docs/preregistration.md` (v2.6, commit `d8633a0`).
Non-pre-registered analysis is labeled **exploratory**.

---

## DEV-001 — G1.5 STOP gate: Measured inference throughput not yet available

**Date**: 2026-11-21  
**Affected section**: §3.6 (Compute Design, model selection)  
**What happened**: Gate G1.5 (Compute Calibration) requires *measured* tokens/second from the actual hardware before model families are locked. As of this date, `ollama` is not installed on the user's machine (confirmed: `which ollama` returns nothing). Therefore the benchmarking script `src/analysis/benchmark_inference.py` could not be executed.  
**Impact**: Model family names appear in `configs/models.yaml` as candidates only (digest fields are `PLACEHOLDER`). They are NOT frozen. The pre-registration states models are fixed at G1.5 (§3.6); no evaluation has occurred, so no integrity violation.  
**Resolution required**: Human installs Ollama (`brew install ollama`), pulls the candidate models, runs `python src/analysis/benchmark_inference.py`, and reports the output table so the gate report can be sealed with real measurements.  
**Consequence if unresolved before G10**: Cannot proceed to full evaluation. G10 is a STOP gate that requires pinned model digests.

---

## DEV-002 — G3 benchmark swarm worker hit quota exhaustion

**Date**: 2026-11-21  
**What happened**: The swarm worker tasked with building G3 benchmark scaffolding hit a quota exhaustion error (HTTP 429) partway through its run. The worker produced the following files before stopping:
- `data/benchmark/schema.json` ✓
- `data/benchmark/pilot_set.json` ✓
- `data/benchmark/kappa_calculator.py` ✓
- `data/benchmark/annotation_guide.md` ✓
- `data/benchmark/adjudication_sheet_generator.py` ✓
- `data/benchmark/programmatic_generators/generator_base.py` ✓

The coordinator then built the remaining files directly:
- `data/benchmark/programmatic_generators/perturbation_generator.py` ✓
- `data/benchmark/programmatic_generators/README.md` ✓
- `tests/test_generators.py` ✓ (19/19 tests passing)

**Impact on protocol**: None. All pre-registered benchmark scaffolding is now present and tested. The G3 STOP gate report contains the complete specification.

---

## DEV-003 — G3 Pilot Set Stratification Mismatch vs Requested Pilot Proportions

**Date**: 2026-11-22  
**Affected section**: §5.2 (Pilot Calibration)  
**What happened**:  
The user request at Gate G3 specified the pilot set should have stratification
`4 factual, 2 procedural, 2 diagnostic, 1 multi_hop, 1 unanswerable`.
However:
- The preregistration (§5.2) specifies only that the 10-item pilot be drawn from the dev set with
  "proportional mix across DevOps topics" (§4.1 row for Static Dev Set). It does **not** specify
  an exact per-category count for the pilot.
- The schema-defined proportions (data/benchmark/schema.json) for 10 items would yield:
  `factual ~2.5, procedural ~2.5, diagnostic ~2.0, multi_hop ~1.5, unanswerable ~1.5`
- The current pilot_set.json contains:
  `2 factual, 2 procedural, 2 diagnostic, 2 multi_hop, 2 unanswerable`
  (exactly even at 2 each)

**Assessment**:  
The current 2-2-2-2-2 split is *approximately* proportional (all categories represented,
multi_hop and unanswerable are slightly over-represented relative to fractional targets).
The preregistration does NOT specify an exact pilot stratification — only that items be
drawn from the dev set with proportional mix. No single allocation is uniquely preregistered.

**Resolution**:  
Flagged to human for decision. Options:
1. Keep current 2-2-2-2-2 pilot (even, all categories covered, minor deviation from schema fractions).
2. Re-balance to 3 factual, 3 procedural, 2 diagnostic, 1 multi_hop, 1 unanswerable (closer to schema).
3. Keep as-is and document as an acceptable deviation.

The 2-2-2-2-2 split is **not an integrity violation** because the preregistration mandates only
"proportional mix", not exact counts, for the 10-item pilot. If the human approves option 1 or 3,
this deviation is closed. If option 2 is chosen, pilot_set.json must be updated and re-committed.

**Impact**: Low. The pilot is used only to calibrate annotation speed (mu_unit), not for confirmatory analysis.

---
