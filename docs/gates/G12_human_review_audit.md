# Gate G12 — Pre-G12 Integrity Audit & Human Review Export
## Status: PHASE 1–2 COMPLETE — Awaiting Human Review (STOP / Human Action)

**Date**: 2026-12-01  
**Audit Target**: `runs/g10_confirmatory_final/`  
**Protocol Invariant**: `docs/preregistration.md` unchanged (`0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef`)

---

## Phase 1 — Pre-G12 Integrity Audit

| Check | Status | Verified Details |
|---|---|---|
| 1. All 12 arm × family runs complete | ✅ PASS | 6 arms (`A0, A, A+, B, B_plain, C`) × 2 families (`llama, qwen`) = 12 files, each with 114 aligned `predictions` and 114 `item_evaluations`. |
| 2. Reconcile 114 vs 115 items | ✅ PASS | `candidate_benchmark_115.json` had 115 items; `test-mhp-016` was excluded (`DEV-012`, invalid Deployment selector narrowing premise per `k8s-rollback-001_c0019,c0020`), yielding 114 frozen test items. |
| 3. Explain 94 answerable items | ✅ PASS | `114 total - 20 unanswerable = 94 answerable` (`29 factual + 28 procedural + 22 diagnostic + 15 multi_hop`), exceeding the pre-registered $n = 90$ power floor. |
| 4. Verify `test-pro-018` in `Arm C × qwen` | ✅ PASS | Recorded `[GENERATION ABORTED: Ollama token repeat limit reached]` (`prompt_tokens=770, completion_tokens=0, abstained=False, claim_recall=0.0`), preserving `temperature=0.0, seed=42` without silent exclusion. |
| 5. Verify G11 statistical implementation | ✅ PASS | Exact paired McNemar on item-level claim satisfaction (`claim_recall >= 0.999`) aligned across 94 items; Holm step-down across 4 planned contrasts per family ($\alpha=0.05$); uncorrected 90% paired CI for $\pm 10\text{ pp}$ equivalence; exact McNemar for RQ5c (`A+ vs B`); exact Clopper-Pearson 95% CI for RQ5a ($n=20$). |
| 6. Confirm frozen artifact hashes | ✅ PASS | `preregistration.md`: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef`; `test_set.json`: `b7df376b6d6956b132d4c5b1958da3458bd1dcccf61066956bac13e0bf4854ab`; `MANIFEST.json`: `9537731691608e115e23675a6db4961352978bcd446a757080d5e170303a9046`. |

**Discrepancy Note**: None requiring halt. All 12 runs, alignments, and hashes are intact.

---

## Phase 2 — Blinded Human Review Export

**Script**: `src/analysis/g12_human_review_export.py` (fixed RNG `seed=42`, stratified across `(arm_id, family)` excluding `A0`)  
**Exported Files**:
- Blinded Markdown Worksheet: `data/benchmark/G12_human_review_worksheet.md`
- Blinded JSON Export: `data/benchmark/G12_human_review_export.json`
- Sealed Unblinding Key: `runs/g10_confirmatory_final/g12_blinding_key.json`

**Sample Counts (matching `docs/preregistration.md` §5.2 table)**:
- **Failure Taxonomy Coding**: **15 items** (`REV-FAIL-01` .. `REV-FAIL-15`) sampled from `607` system failures.
- **Judge Disagreement Check**: **12 items** (`REV-JUD-01` .. `REV-JUD-12`) sampled from `299` `MockJudge` vs `LLMJudge` disagreements.

All exported items include anonymous review ID, question, candidate answer, full supporting corpus evidence from `data/corpus_snapshot/chunks/`, and blank human verdict/taxonomy/notes fields.

---

## Next Human Action
Complete the blinded review in `data/benchmark/G12_human_review_worksheet.md` (or `G12_human_review_export.json`) before proceeding to **G13 (`make paper-assets`)** / **RQ2 change-probe runs**.
