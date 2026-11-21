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
