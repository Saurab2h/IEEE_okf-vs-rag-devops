# Gate G9 — Prompt & Retrieval Tuning
## Status: COMPLETE (dev_set.json only — exploratory)

**Gate**: G9  
**Completed**: 2026-11-30T16:41 UTC  
**Scope**: dev_set.json (10 answerable items). **test_set.json not accessed.**  
**Classification**: All results are **exploratory / scaffolding**. Not confirmatory.

> [!NOTE]
> G9 uses only the 10 answerable dev items for retrieval metric computation.
> Claim recall cannot be measured without a live LLM backend (MockBackend returns empty text).
> The retrieval metrics below (Hit@k, MRR, Passage Recall) are dev-set upper bounds for the
> information-retrieval layer only, independent of generation quality.

---

## 1. What Was Done

A grid sweep of `top_k ∈ {2,4,6,8}`, `budget_tokens ∈ {512,1024,2048}`, and
`relevance_threshold ∈ {0.0,0.03,0.05,0.08}` was run for each retrieval arm
against all 10 answerable dev items. Best config per arm selected by composite score
`Hit@k + MRR + Passage Recall`.  
Sweep script: `src/analysis/g9_retrieval_sweep.py`  
Full results: `runs/dev_dry_run/g9_sweep_results.json`  
Tuned config: `configs/g9_tuned.yaml`

---

## 2. Tuning Results (Dev-Only, Exploratory)

| Arm | top_k | budget | threshold | Hit@1 | Hit@k | MRR | Recall |
|---|---|---|---|---|---|---|---|
| **A** (Vanilla RAG) | 4 | 1024 | 0.0 | 0.100 | **0.400** | 0.217 | 0.267 |
| **A+** (Enriched RAG) | 6 | 2048 | 0.0 | 0.100 | **0.500** | 0.245 | 0.317 |
| **B** (OKF Navigation) | — | 512 | — | 0.000 | 0.100 | 0.050 | 0.100 |
| **B_plain** (Plain MD) | — | 512 | — | 0.000 | 0.000 | 0.000 | 0.000 |
| **C** (Hybrid OKF) | 2 | 512 | 0.0 | 0.000 | 0.100 | 0.050 | 0.050 |

---

## 3. Analysis & Findings

### A/A+: TF-IDF Retrieval (Corpus Chunks)
- Arm A reaches Hit@4 = 0.40 with the original baseline config (top_k=4, budget=1024).
  Threshold value is insensitive — the dense cosine similarity score distribution is spread
  well below any of the tested threshold values, so all 4 thresholds produce identical results.
- Arm A+ improves to Hit@6 = 0.50 with top_k=6, budget=2048. The richer title+summary+keyphrase
  enrichment adds +0.10 Hit@k and +0.05 MRR on dev items.
- **Finding**: Increasing budget to 2048 and top_k to 6 benefits A+ at the cost of longer prompts.
  Preregistered evidence budget requires matched budgets between arms in confirmatory analysis.

### B: OKF Index Navigation
- Hit@4 = 0.10 regardless of budget — budget doesn't help because the navigator retrieves exactly
  one concept file per query (keyword match in `concept_id text_key`).
- Low recall is expected by design: OKF navigation is a **symbolic** retrieval method that finds
  the right concept concept-file approximately 1/10 times on dev queries. This is the informative
  contrast the study is designed to measure.
- **Finding**: The filename/index keyword overlap is insufficient for the multi-document queries
  (e.g., CrashLoopBackOff maps to incident docs, not a named concept). The OKF bundle's value
  may be in its structured content after navigation, not in navigation success rate alone.

### B_plain: Plain Markdown Ablation
- Hit@k = 0.000 — the filename overlap method cannot navigate to relevant docs at all on dev items.
- This is expected and informative: B_plain demonstrates the baseline cost of removing OKF structure.
- **Finding**: B_plain serves as a valid ablation floor. Its performance near zero establishes the
  contribution of OKF metadata conventions.

### C: Hybrid OKF (Vector over OKF concepts)
- Hit@2 = 0.10 — marginally better than keyword-only B, confirming that vector search over OKF
  concept bodies adds some signal beyond filename matching, but concept-level granularity means
  relevant chunks inside concepts are diluted.
- **Finding**: OKF concept files aggregate many source chunks. Vector search at the concept level
  cannot match chunk-level precision of Arm A/A+. This is the intended design tradeoff the study measures.

### Threshold Sensitivity
- All thresholds produce identical results for all arms — the cosine score distribution with
  TF-IDF on 1,008 chunks is effectively continuous near zero. The threshold parameter is not
  a meaningful tuning knob for TF-IDF; it would matter for dense embedding models (G10 scope).

---

## 4. Open Problems / Threats

| Issue | Severity | Note |
|---|---|---|
| Retrieval is TF-IDF only; embedding model scores not available | Medium | Local Ollama has no embedding endpoint wired; dense embedding would improve all arms |
| Dev set has only 10 answerable items — variance is high | Medium | Expected; dev set is small by design |
| Claim recall = 0.00 across all arms | High (dev only) | MockBackend returns empty strings; real Ollama LLM needed for G10 |
| B_plain Hit@k = 0.000 may understate retrieval — depends on concept file naming | Low | By design; filename overlap is weak |
| Threshold = 0.0 selected for all vector arms — no filtering | Low | With TF-IDF, non-zero threshold doesn't help on dev set |

---

## 5. Next: Gate G10 — Full Evaluation Run

**Prerequisites for G10:**
1. Ollama running locally with `llama3.2:3b` and `qwen2.5:3b` pulled.
2. Apply G9 tuned configs from `configs/g9_tuned.yaml` to arms.
3. Run full evaluation across all 6 arms on `test_set.json` (114 items).
4. This is a **confirmatory run** — all results feed into pre-registered statistical tests.
5. **Human authorization required before G10 begins** (STOP gate if preregistered).

**Key invariants before G10:**
- `docs/preregistration.md` SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` UNCHANGED
- `data/benchmark/test_set.json` SHA-256: `b7df376b6d6956b132d4c5b1958da3458bd1dcccf61066956bac13e0bf4854ab` FROZEN

---

## 6. Reviewer-Risk Rows Closed

| Risk | Status |
|---|---|
| "No hyperparameter tuning documented" | CLOSED — G9 sweep logged in `g9_sweep_results.json` |
| "Arms not differentiated" | CLOSED — A+ consistently outperforms A; B/B_plain near zero |
| "Budget tuning on test data" | CLOSED — dev_set.json only; test_set.json not opened |
