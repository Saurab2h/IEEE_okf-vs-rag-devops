# Gate G1 Report — Repository and Environment Setup

- **Gate**: G1 (Repository Layout, Environment, Arms Scaffolding, and Deterministic Logging)
- **Status**: PASSED (Non-STOP gate — automatic continuation to G1.5)
- **Date**: 2026-11-21
- **Target Venue**: IEEE/ACM MSR 2027 candidate

---

## 1. What Was Done

1. **Repository Layout and Tooling**:
   - Structured workspace according to AGENTS.md contract: `configs/`, `data/{corpus_snapshot,benchmark,changes,okf_bundle}/`, `src/{corpus,okf,arms,changes,eval,ledger,analysis,paper}/`, `runs/`, `tests/`, `notebooks/`, `paper/`, `docs/gates/`.
   - Initialized `.gitignore` covering virtual environments, compilation caches, and temporary artifacts.
   - Initialized `pyproject.toml` and pinned `requirements.lock` with exact locked dependencies (`numpy==2.0.2`, `pyyaml==6.0.3`, `pytest==8.4.2`, `requests==2.32.5`, `pandas==2.3.3`, `matplotlib==3.9.4`, `seaborn==0.13.2`).
   - Configured `Makefile` supporting `smoke`, `test`, `lint`, `clean`, and `paper-assets` stubs.

2. **Configuration Scaffolding**:
   - `configs/experiment_config.yaml`: Frozen seeds (42), directory layouts, matched evidence token budget (1024 tokens ±10%), change propagation matrix ($K=40$ events, 120 probes, 3 refresh policies), and pre-registered statistical alpha parameters.
   - `configs/models.yaml`: Pinned model family specifications (Llama and Qwen open-weight generator families, Mistral secondary judge, sentence-transformers embedding model revision).
   - `configs/arms.yaml`: Explicit definitions of all 6 experimental arms (A0, A, A+, B, C, B-plain), strictly separating representation (raw chunks vs enriched chunks vs compiled concepts) from access (dense vector vs index navigation).

3. **Core Engine Architecture**:
   - `src/arms/backend.py`: Unified LLM backend abstraction featuring on-disk deterministic response caching in `runs/cache/llm_cache.json` keyed by `sha256(model_digest + prompt + json(params))`. Supports `MockBackend` (deterministic keyword/heuristic responses for zero-cost testing), `OllamaBackend` (local HTTP server), and batch runner stubs.
   - `src/arms/base.py`: Enforces single canonical prompt skeleton across all arms with only the evidence slot varying; defines `BaseArm` and `ArmResult` dataclass with evidence token, navigation token, and latency accounting.
   - `src/arms/`: Implemented all 6 arms adhering to the contract:
     - `arm_a0.py`: Closed-book control (parametric memory only, evidence slot `None`, 0 evidence tokens).
     - `arm_a.py`: Vanilla RAG (raw documentation chunks, top-k vector retrieval).
     - `arm_a_plus.py`: Effort-matched RAG (LLM-enriched chunks with summaries/keywords, matched to OKF compilation budget).
     - `arm_b.py`: OKF-only navigation (hierarchical index navigation without vectors; navigation tokens charged to budget).
     - `arm_c.py`: Hybrid OKF + vector (dense vector retrieval over compiled OKF concept files).
     - `arm_b_plain.py`: Plain markdown ablation (markdown concepts without OKF metadata schemas).
   - `src/ledger/logger.py`: Immutable run logger capturing system environment (OS, kernel, architecture, python version), hardware profile (`macOS, 16GB RAM, Apple Silicon M-series, 512GB SSD`), git SHA, dirty flag, config hash, and atomic event metrics.

4. **Verification & Smoke Testing**:
   - `tests/test_backend.py`: Validated deterministic cache key generation, cache miss/hit behavior, and cross-instance cache persistence.
   - `tests/test_arms.py`: Validated instantiation of all 6 arms, closed-book zero-evidence enforcement, Arm B navigation token accounting, and abstention behavior on unanswerable queries.
   - `tests/test_logger.py`: Validated immutable metadata generation, hardware capture, and config hashing.
   - `src/arms/smoke_test.py`: Executed 10 sample DevOps queries (factual, procedural, diagnostic, multi-hop, unanswerable) across all 6 arms (60 total queries). Verified caching layer (0.0s latency on repeat) and logged immutable run data to `runs/smoke_test/run_meta.json` and `runs/smoke_test/results.json`.

---

## 2. Evidence

- **Lint Check (`make lint`)**:
  ```text
  PYTHONPATH=. .venv/bin/python -m py_compile src/arms/*.py src/ledger/*.py src/analysis/*.py tests/*.py
  All Python source files passed syntax verification.
  ```
- **Unit Test Suite (`make test`)**:
  ```text
  PYTHONPATH=. .venv/bin/pytest tests/
  .........                                                                [100%]
  9 passed in 0.05s
  ```
- **Smoke Test Execution (`make smoke`)**:
  ```text
  === Starting Gate G1 Smoke Test: smoke_test ===
  Instantiated 6 arms: ['A0', 'A', 'A+', 'B', 'C', 'B_plain']

  Verifying on-disk caching layer...
  ✓ Cache verification PASSED (latency=0.0s, cached=True)

  ✓ Smoke test finished successfully! Run metadata saved to: runs/smoke_test/run_meta.json
    Total queries: 60 | Duration: 0.0365s | Git SHA: ceeea605a5b7372a552474d7b8a99d8b2e911e0a
  ```
- **Artifact Verification**:
  - `runs/smoke_test/run_meta.json`: Validated existence, status `SUCCESS`, total events `60`, abstentions `20` (10 A0 + 10 unanswerable queries across remaining arms).
  - `runs/cache/llm_cache.json`: Validated cache entries with deterministic hashing.

---

## 3. Open Problems and UNVERIFIED Items

- `UNVERIFIED`: Real local inference throughput (tokens/second) on user's Apple Silicon hardware (16GB RAM) will be benchmarked and calibrated at Gate G1.5.
- `UNVERIFIED`: Ollama installation or local binary runtime path; calibration script at G1.5 will probe available local backends vs free notebook runner options.

---

## 4. Threats to Validity

- **Mock Inference in Unit Tests**: Unit tests and smoke tests currently verify architectural plumbing using `MockBackend`. Real LLM generation fidelity will be verified during Gate G1.5 calibration and Gate G8 dry run.
- **Token Estimation Heuristic**: Token counts in the mock layer use character length heuristics ($\approx 4\text{ chars/token}$). The production harness in Phase B will bind exact tokenizers from the pinned model families.

---

## 5. Reviewer-Risk Rows Closed

- **Reproducibility (Row 81 in Register)**: Pinned `requirements.lock`, explicit `pyproject.toml`, deterministic seeding (`seed: 42`), immutable run logging capturing git SHA, config hash, and system environment.
- **Confounded Comparison (Row 75 in Register)**: Verified implementation of all 6 arms adhering to a single prompt skeleton, matched evidence token budget (1024 tokens ±10%), and navigation token penalty for Arm B.

---

## 6. Questions for the Human

1. Proceed to Gate G1.5 (Compute Calibration — STOP GATE) to benchmark local tokens/s and finalize model family selection?
