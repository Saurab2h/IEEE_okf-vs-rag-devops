# Replication Package — OKF vs. RAG for DevOps Assistants

This repository contains the complete, pre-registered empirical study, frozen datasets, logged LLM/judge outputs, statistical analysis scripts, and automated IEEEtran manuscript assets.

## 1. Environment Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.lock
```

## 2. Offline Verification (Tests, Lint, Stats, Paper Assets)
```bash
make test                                              # Run all 53 unit & integration tests
make lint                                              # Verify Python syntax
PYTHONPATH=. .venv/bin/python3 src/analysis/g11_stats.py --g10_dir runs/g10_confirmatory_final
PYTHONPATH=. .venv/bin/python3 src/analysis/g12_unblind.py
PYTHONPATH=. .venv/bin/python3 src/analysis/rq4_economics.py
make paper-assets                                      # Regenerate all LaTeX tables, macros & figures
PYTHONPATH=. .venv/bin/python3 src/paper/verify_replication.py
```

## 3. Re-Running Local Ollama Experiments (Optional — Cached Logs Included)
```bash
ollama serve &
ollama pull llama3.2:3b && ollama pull qwen2.5:3b && ollama pull mistral:7b
PYTHONPATH=. .venv/bin/python3 src/eval/g10_runner.py --judge llm --output_dir runs/g10_confirmatory_final --resume
PYTHONPATH=. .venv/bin/python3 src/eval/rq2_runner.py --family llama
PYTHONPATH=. .venv/bin/python3 src/eval/rq2_runner.py --family qwen
```

## 4. Key Integrity Invariants
- `docs/preregistration.md` SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef`
- `data/benchmark/test_set.json` SHA-256: `b7df376b6d6956b132d4c5b1958da3458bd1dcccf61066956bac13e0bf4854ab`
- Full checksum manifest: `docs/REPLICATION_MANIFEST.json`
- All protocol deviations (`DEV-001` through `DEV-014`) are transparently documented in `docs/deviations.md`.
