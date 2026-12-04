# Gate G12 — Human Review & Error Taxonomy (Round 2)
## Status: COMPLETE / SEALED (2026-12-04)

**Reviewer**: Saurabh Pandey (Primary Researcher, blinded `seed=20261204`, `DEV-013` + `DEV-014`)  
**Verdicts File**: `data/benchmark/G12_round2_human_verdicts.json`  
**Unblinded Report**: `runs/g10_confirmatory_final/g12_unblinded_report.json`  
**Unblinding Script**: `src/analysis/g12_unblind.py`

---

## 1. Failure Taxonomy Summary (`REV2-FAIL-01..15`, Multi-Label)

| Error Mode | Count |
|---|---:|
| `Hallucination` | 5 |
| `Over-Refusal` | 5 |
| `Retrieval Miss` | 5 |
| `Synthesis/Reasoning Error` | 1 |
| `No Error` | 1 |
| `Other` | 1 |

---

## 2. Judge Disagreement Audit (`REV2-JUD-01..12`)

| Comparison | Agree | Disagree | Agreement Rate |
|---|---:|---:|---:|
| **Human vs `LLMJudge` (`mistral:7b`)** | **10** | **2** | **83.3%** |
| Human vs `MockJudge` (lexical overlap) | 2 | 10 | 16.7% |

This validates the `mistral:7b` secondary LLM judge over heuristic lexical overlap on items where the two judges diverged.
