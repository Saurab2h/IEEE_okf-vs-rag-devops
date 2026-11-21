# Search Protocol — G0

**Version:** 1.0
**Date:** 2026-11-21
**Gate:** G0
**Status:** Initial protocol. To be re-run before G13 (manuscript submission).

---

## 1. Objective

Identify all published and preprint work that substantially overlaps with or informs this study on update propagation, compilation fidelity, and maintenance cost of RAG vs. compiled knowledge (OKF) for DevOps assistants.

## 2. Databases

| Database | Access method | Notes |
|---|---|---|
| arXiv | Direct URL + search API | Primary for preprints; mark all as non-peer-reviewed |
| ACL Anthology | aclanthology.org search | NLP papers (ACL, EMNLP, NAACL, EACL, COLING) |
| IEEE Xplore | ieeexplore.ieee.org | Requires login for full text; abstracts free |
| ACM DL | dl.acm.org | Abstracts free; full text via institution or open access |
| Scopus | scopus.com | Accessible to human via institution if available; agent uses web search |
| Semantic Scholar | semanticscholar.org | Secondary cross-check and citation graph |
| Google Scholar | scholar.google.com | Secondary cross-check only; no structured API |

## 3. Search Strings

### Primary cluster: RAG freshness and temporal knowledge
```
("retrieval-augmented generation" OR RAG) AND (staleness OR freshness OR "temporal knowledge" OR "knowledge update" OR "outdated information")
("knowledge base" OR "knowledge bundle" OR "compiled knowledge") AND (update OR maintenance OR staleness)
```

### Primary cluster: Compiled knowledge / LLM-wiki / OKF
```
("compiled knowledge" OR "LLM wiki" OR "open knowledge format" OR OKF) AND (RAG OR retrieval OR QA)
("knowledge compilation" OR "knowledge distillation") AND (documentation OR DevOps OR QA)
```

### Primary cluster: Abstention and unanswerable questions
```
LLM AND (abstention OR "refuse to answer" OR "I don't know" OR unanswerable) AND (RAG OR grounding)
("zombie knowledge" OR "deleted knowledge" OR "knowledge deletion") AND LLM
```

### Primary cluster: Knowledge conflicts
```
("knowledge conflict" OR "conflicting information") AND (RAG OR "language model")
("context-memory conflict" OR "inter-document conflict") AND LLM
```

### Primary cluster: DevOps QA / technical documentation QA
```
("question answering" OR QA) AND (Kubernetes OR Docker OR DevOps OR "technical documentation")
("documentation change" OR "version drift" OR "version-specific") AND (QA OR LLM OR RAG)
```

### Primary cluster: Benchmark methodology
```
("benchmark" OR "evaluation framework") AND ("knowledge freshness" OR "knowledge staleness" OR "temporal QA")
("inter-annotator agreement" OR kappa) AND ("QA benchmark" OR "NLP benchmark")
```

## 4. Date Range

**Primary window:** January 2023 – November 2026 (current month)
**Extended:** January 2020 – December 2022 for foundational/background work only (not counted toward novelty search)

## 5. Inclusion Criteria

- Directly measures or evaluates knowledge freshness, staleness, or update propagation in RAG or related architectures
- Proposes a compiled or structured knowledge format as an alternative to raw-chunk RAG
- Evaluates abstention, refusal, or unanswerable-question handling in RAG/grounded systems
- Studies knowledge conflicts in multi-document retrieval
- Proposes DevOps, technical documentation, or operational QA benchmarks
- Empirical papers with reproducible methodology (benchmark paper, system paper, or ablation study)

## 6. Exclusion Criteria

- Papers on general LLM evaluation with no freshness/staleness dimension
- Pure model architecture papers with no retrieval/knowledge component
- Short workshop papers < 4 pages (unless they introduce a dataset still in use)
- Papers behind closed paywalls with no accessible preprint version (flag and note)
- Duplicate entries (keep the most recent peer-reviewed version)

## 7. Screening Log

| Step | Count | Notes |
|---|---|---|
| Initial search results | TBD (re-run at G13) | |
| After title/abstract screen | TBD | |
| After full-text screen | TBD | |
| Included | TBD | Logged in `related_work_matrix.csv` |
| Excluded (reason) | TBD | Logged in this file |

*The agent reads every included paper in full (via arXiv PDF or ACL Anthology) before characterizing it. No paraphrasing from abstracts alone.*

## 8. Re-run Schedule

- **G0:** Initial run (this document) — baseline matrix built
- **G13:** Re-run all search strings; update matrix; re-verify all citations; fix any new overlaps

## 9. Known Papers (Mandatory Reads)

| Paper ID | Venue/Source | Priority | Status |
|---|---|---|---|
| Zenodo 10.5281/zenodo.20697152 | Zenodo (preprint) | P0 | Search verified; full read pending |
| ACL 2025 — 2025.acl-long.301 | ACL Anthology (peer-reviewed) | P0 | Search verified; full read pending |
| arXiv:2604.14227 | arXiv (preprint) | P0 | Search verified; full read pending |
| arXiv:2506.08500 | arXiv (preprint) | P0 | Search verified; full read pending |
| arXiv:2510.08109 | arXiv (preprint) | P0 | Search verified; full read pending |
| ACL 2026 — 2026.acl-long.1180 | ACL Anthology (peer-reviewed) | P0 | Search verified; full read pending |
| arXiv:2502.11371 | arXiv (preprint) | P0 | Search verified; full read pending |
| doi:10.3390/app16136793 | Applied Sciences (peer-reviewed) | P0 | **UNVERIFIED — not found in search** |
| arXiv:2506.09038 | arXiv (preprint) | P0 | Search verified; full read pending |
| arXiv:2510.10390 | arXiv (preprint) | P0 | Search verified; full read pending |
| arXiv:2608.21829 | arXiv (preprint) | P0 | **UNVERIFIED — search returned 2603.25737 instead** |

> [!CAUTION]
> Two mandatory papers are UNVERIFIED. Human must check these IDs directly at arxiv.org and doi.org before the related-work section can be finalized.
