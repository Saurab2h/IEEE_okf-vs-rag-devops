# STATE.md — Session Log

## Current Phase
**Phase A — Foundations**
**Current Gate: G3 (STOP) — Benchmark Scaffolding & Pilot Set Annotation — Preparation**

## Free-Resource Inventory (confirmed 2026-11-22)
- **Hardware:** Apple Silicon Mac (M-series), 16 GB RAM, 512 GB SSD, no discrete GPU
- **GPU notebooks:** Kaggle (~30 GPU-h/week free; T4 x2 bills 2.0 GPU-h/wall-h, max 15.0 elapsed h/wk) and Google Colab (free tier)
- **Annotators:** 1 primary annotator (human, ≤10 hours) + 1 volunteer (≤3 hours for 35-item kappa subset)
- **Domain:** Domain 1 only — Kubernetes/Docker/deployment/rollback/incident response
- **Ollama:** Installed and operational on local Mac; models pulled: `llama3.2:3b`, `qwen2.5:3b`, `mistral:7b`, `llama3.1:8b`, `qwen2.5:7b`

## Status
- [x] G0: Pre-registration v2.6 finalized (`docs/preregistration.md`) — commit `d8633a0`, tag `prereg-v2.6`
- [x] G1: Repo layout, locked dependencies, arm scaffolding, caching backend, run logger, smoke test (19 tests pass, 60 smoke queries) — commit `9c85d81`
- [x] G1.5: Compute calibration complete — Approved 3B tier (`llama3.2:3b`, `qwen2.5:3b` on Kaggle T4 x2, `mistral:7b` secondary judge on Mac). Kaggle GPU telemetry verified (SHA-256: `28abc95142a8e82dfbd967aca1d73ef3df3fe4d5fc5a39416aca21ee2dd8c813`).
- [x] G2: Corpus snapshot & manifest sign-off — 39 docs (16.15 MB HTML) verified, licenses confirmed, persistent archive created (`6b72df097521a0ac71e3dab08c43b2da392ec138991f521b7b99c42565fc4320`).
- [ ] **G3 STOP — Benchmark Scaffolding & Pilot Set Annotation**: Benchmark item scaffolding, 110 static items specification, pilot set annotation, and test-set freeze.

## Human Actions Required to Unblock G1.5

1. `brew install ollama` (one-time)
2. `ollama serve &`
3. `ollama pull llama3.2:3b && ollama pull qwen2.5:3b && ollama pull llama3.1:8b && ollama pull qwen2.5:7b && ollama pull mistral:7b`
4. `python src/analysis/benchmark_inference.py` → paste output into `docs/gates/G1.5_compute_calibration.md` Section 2
5. Tell the agent: measured tok/s, chosen model tier (3B or 7-8B), execution route (Kaggle or local)
6. `python src/corpus/fetch_corpus.py` → seeds G2 corpus snapshot

## Last Session (2026-11-21)

**Done:**
- G1 complete and committed (`9c85d81`)
- G1.5 partial: compute budget analysis, inference benchmark script, corpus manifest (39 docs, real K8s/Docker URLs), G3 benchmark scaffolding (schema, pilot set, kappa calculator, annotation guide, perturbation generator, adjudication sheet, 19/19 unit tests), deviations log started
- G1.5 gate report rewritten with explicit UNVERIFIED labels on all unmeasured items
- `docs/deviations.md` created: DEV-001 (Ollama not installed), DEV-002 (swarm worker quota hit)

**Not done (blocked):**
- Actual tok/s measurements (need Ollama + models)
- Model digest pinning
- Corpus fetch (needs network)

**Resume command:**
```bash
cat docs/STATE.md
make test    # should show 19 passed
```

## Session History
| Date | Gate | Action | Notes |
|------|------|--------|-------|
| 2026-11-21 | G0 | Literature & Pre-reg v2.6 | Frozen at commit `d8633a0` |
| 2026-11-21 | G1 | Repo and Environment | 6 arms, caching, smoke test |
| 2026-11-21 | G1.5 | Compute calibration (partial) | Blocked on Ollama install |

## UNVERIFIED Items
- Measured tok/s for all 5 candidate models on local Mac (DEV-001)
- Measured tok/s on Kaggle GPU (DEV-001)
- All 5 model SHA-256 digests (DEV-001)
- Corpus fetch (39 docs), token counts, SHA-256 per doc
- Number of real-diff change events confirmed from K8s/Docker changelogs

## Frozen Hashes
- Pre-registration v2.6 protocol SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` (commit `d8633a0b340157e65e2a979e279a86d599abe0fc`)
- Power analysis script SHA-256: `102aefd094491722e1cfd106c494e1fe9c8c3c522d602733d94ba6ffa55bf6d0`
- `preregistration.md` NOT modified since v2.6
