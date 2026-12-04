# Gate G10 — Full Confirmatory Evaluation Run
## Status: COMPLETE (2026-12-01)

**Run Directory**: `runs/g10_confirmatory_final/`  
**Summary File**: `runs/g10_confirmatory_final/summary.json`  
**Test Set**: `data/benchmark/test_set.json` (114 items: 94 answerable, 20 unanswerable; SHA-256: `b7df376b6d6956b132d4c5b1958da3458bd1dcccf61066956bac13e0bf4854ab`)  
**Judge**: `mistral:7b` (`LLMJudge`, `temperature=0.0, seed=42`)  

---

## 1. Results Summary (All 12 Arm × Family Runs)

| Arm | Family | Claim Recall | Hit@4 | Abstain Acc (RQ5a) | Mean Tokens |
|---|---|---:|---:|---:|---:|
| `A0` | `llama` (`llama3.2:3b`) | 0.213 | 0.000 | 0.100 | 311 |
| `A` | `llama` (`llama3.2:3b`) | 0.585 | 0.606 | 0.650 | 1076 |
| `A+` | `llama` (`llama3.2:3b`) | 0.692 | 0.628 | 0.400 | 1888 |
| `B` | `llama` (`llama3.2:3b`) | 0.160 | 0.096 | 0.300 | 810 |
| `B_plain` | `llama` (`llama3.2:3b`) | 0.160 | 0.000 | 0.150 | 640 |
| `C` | `llama` (`llama3.2:3b`) | 0.287 | 0.149 | 0.300 | 820 |
| `A0` | `qwen` (`qwen2.5:3b`) | 0.128 | 0.000 | 0.150 | 194 |
| `A` | `qwen` (`qwen2.5:3b`) | 0.830 | 0.606 | 0.250 | 1150 |
| `A+` | `qwen` (`qwen2.5:3b`) | 0.819 | 0.628 | 0.300 | 1943 |
| `B` | `qwen` (`qwen2.5:3b`) | 0.479 | 0.096 | 0.500 | 828 |
| `B_plain` | `qwen` (`qwen2.5:3b`) | 0.330 | 0.000 | 0.200 | 575 |
| `C` | `qwen` (`qwen2.5:3b`) | 0.575 | 0.149 | 0.500 | 848 |

---

## 2. Operational Notes & Integrity

- **Repeat-limit abort**: 1 of 1,368 predictions (`test-pro-018` in `Arm C × qwen`) hit Ollama's deterministic greedy-decoding repeat limit (`{"error":"prediction aborted, token repeat limit reached"}`) and was recorded as `[GENERATION ABORTED: Ollama token repeat limit reached]` (scored 0).
- **Closed-book floor (`A0`)**: 0.213 (`llama`) and 0.128 (`qwen`), well below the 0.50 contamination threshold.
- **Invariants**: `docs/preregistration.md` SHA-256 (`0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef`) and `data/benchmark/test_set.json` SHA-256 unchanged.
