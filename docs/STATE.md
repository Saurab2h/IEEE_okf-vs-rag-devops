# STATE.md — Session Log

## Current Phase
**Phase A — Foundations**
**Current Gate: G1.5 (STOP) — Compute calibration**

## Free-Resource Inventory (confirmed 2026-11-21)
- **Hardware:** Apple Silicon Mac (M-series), 16 GB RAM, 512 GB SSD, no discrete GPU
- **GPU notebooks:** Both Kaggle (~30 GPU-h/week) and Google Colab (free tier)
- **Annotators:** 1 primary annotator (human, ≤10 hours) + 1 volunteer annotator (≤3 hours for 35-item kappa subset)
- **Domain:** Domain 1 only — Kubernetes/Docker/deployment/rollback/incident response
- **OKF compilation:** Local LLM (Ollama) / batch runner, fully automated
- **Target venue:** Not yet decided — candidate search at G12 (MSR 2027 candidate)

## Implications for Design
- **Apple Silicon with 16 GB RAM & 512 GB SSD** → models up to ~7B-8B Q4 (~4.5–5 GB RAM) or 3B-4B Q4 (~2–2.5 GB RAM) can run comfortably alongside OS and system processes without swap thrashing. Two families: Llama family and Qwen family. Exact model digests and sizing pinned at G1.5 calibration.
- **1 annotator (≤10 h) + 1 volunteer (≤3 h)** → Pre-registered human-time budget table (§5.1) caps human tasks at 10.0 h with a pilot-triggered test size adaptation rule (§5.2, floor $N_{\text{floor}} = 70$). 35-item kappa subset double-annotated blind by volunteer.
- **Kaggle + Colab** → Kaggle is primary (reliable ~30 GPU-h/week); Colab is fallback for small jobs.
- **B-plain** → keep (automated, zero extra human cost).
- **Domain 2** → deferred. Not attempted.

## Status
- [x] G0: Free-Resource Inventory received & confirmed (macOS, 16 GB RAM, 512 GB SSD)
- [x] G0: Search protocol written (`docs/search_protocol.md`)
- [x] G0: Related-work matrix built (`docs/related_work_matrix.csv`) — 13 entries, all VERIFIED
- [x] G0: Novelty risks assessed (`docs/novelty_risks.md`) — 6 unique contributions survive
- [x] G0: Exact simulation power analysis executed (`src/analysis/power_analysis.py`, `runs/power/power_results.json`) with script SHA256 recorded
- [x] G0: Registration tracking created (`docs/registration_record.md`) — candidate protocol v2.6 frozen at commit `d8633a0`
- [x] G0: Pre-registration v2.6 finalized (`docs/preregistration.md`)
- [x] G1: Repo and environment setup (lockfile, configs, arms scaffolding, caching backend, logger, smoke test) — PASSED (`docs/gates/G1_repo_environment.md`)
- [ ] G1.5: Compute calibration (tokens/s benchmarks, model digest pinning, run schedule sizing) — STOP ← **HERE**
- [ ] G2: Pinned corpus snapshot and manifest

## Last Session
**Date:** 2026-11-21
**Done (Gate G1):**
- Initialized `.gitignore`, `pyproject.toml`, and exact pinned `requirements.lock`
- Created configuration files (`configs/experiment_config.yaml`, `configs/models.yaml`, `configs/arms.yaml`)
- Implemented `src/ledger/logger.py` with full environment capture (OS, kernel, architecture, python 3.9.6, git SHA, hardware profile `macOS, 16GB RAM, Apple Silicon M-series, 512GB SSD`, config hash)
- Implemented `src/arms/backend.py` with deterministic on-disk response caching (`runs/cache/llm_cache.json`) keyed by model digest, prompt hash, and parameters
- Implemented canonical single-prompt skeleton in `src/arms/base.py` and implemented all 6 experimental arms (`A0`, `A`, `A+`, `B`, `C`, `B_plain`) in `src/arms/`
- Implemented and passed unit test suite (`tests/test_backend.py`, `tests/test_arms.py`, `tests/test_logger.py` — 9/9 passed)
- Implemented `src/arms/smoke_test.py` and `Makefile`; executed `make lint`, `make test`, and `make smoke` with 60 queries logged into `runs/smoke_test/run_meta.json` and `results.json`
- Produced Gate G1 report (`docs/gates/G1_repo_environment.md`)

**Next (Gate G1.5 — STOP GATE — awaiting human calibration approval):**
1. Calibrate inference speed (tokens/sec) and memory footprints for candidate generator models (Llama and Qwen families: 3B vs 7B/8B) locally and via Kaggle GPU notebook template
2. Pin exact model digests in `configs/models.yaml`
3. Present G1.5 calibration report to human for explicit STOP gate approval before freezing corpus size and run schedule

**Resume command:**
```bash
cat docs/STATE.md
make test && make smoke
```

## Session History
| Date | Gate | Action | Notes |
|------|------|--------|-------|
| 2026-11-21 | G0 | Literature & Pre-reg v2.6 | Candidate v2.6 frozen at commit `d8633a0` |
| 2026-11-21 | G1 | Repo and Environment | Scaffolding, caching backend, 6 arms, smoke test passed |

## UNVERIFIED Items
- Real local tokens/sec throughput and peak memory across 3B and 7B/8B model sizes (calibrated at G1.5)
- Ollama local daemon availability vs batch runner on Kaggle/Colab

## Frozen Hashes
- Pre-registration v2.6 protocol SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` (git commit `d8633a0b340157e65e2a979e279a86d599abe0fc`)
- Power analysis simulation script SHA-256: `102aefd094491722e1cfd106c494e1fe9c8c3c522d602733d94ba6ffa55bf6d0`
