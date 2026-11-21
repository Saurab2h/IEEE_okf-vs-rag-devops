# Novelty Risks — G0

**Version:** 1.0
**Date:** 2026-11-21
**Gate:** G0
**Status:** Initial assessment. Revisit at G12 after results are known.

> [!NOTE]
> Both previously unverified papers are now confirmed (2026-11-21). Characterizations below are from web-search summaries; full text must be read before G13 finalizes novelty claims.

---

## 1. What Prior Work Already Shows

| Risk | Paper | What it already shows |
|---|---|---|
| RAG staleness under updates is measurable | StaleBench (Zenodo 20697152) | Catch-up latency, recovery rate, position bias in RAG refresh; deterministic metrics via TempLAMA |
| Outdated context degrades RAG via distraction/misleading | HoH (ACL 2025) | Automated QA construction from diffs; two failure modes in mixed-freshness contexts |
| Re-rankers fail on recency | FRESCO (arXiv:2604.14227) | Persistent older-document bias in re-rankers; instruction optimization as mitigation |
| Inter-document conflict taxonomy | CONFLICTS (arXiv:2506.08500) | Five conflict types including freshness conflict; prompting improves resolution |
| Version-aware graph RAG for versioned docs | VersionRAG (arXiv:2510.08109) | Graph-based version indexing; VersionQA benchmark; 90% accuracy on 100-item benchmark |
| Recency-relevance dual encoding | Re3 (ACL 2026) | Time-aware encoder + conflict-aware filter; Re2Bench (1.3M items); 9.7% accuracy gain |
| GraphRAG vs. flat RAG trade-offs | RAG vs GraphRAG (arXiv:2502.11371) | Structured retrieval wins on multi-hop; flat RAG wins on localized facts; hybrid helps |
| LLMs fail at abstention on unanswerable | AbstentionBench (arXiv:2506.09038) | Reasoning fine-tuning degrades abstention by 24%; frontier models fail unanswerable |
| Refusal failures in grounded RAG | RefusalBench (arXiv:2510.10390) | Over/under-refusal; 176 perturbation strategies; refusal is a trainable skill |
| Compiled KB as offline preprocessing | WriteBack-RAG (arXiv:2603.25737) | Evidence distillation and write-back boosts QA; cross-method transfer of compiled units |
| OKF as a compiled knowledge standard | OKF v0.1 (Google Cloud) | Spec exists; traversable markdown bundle; not evaluated empirically |

---

## 2. What Remains Uniquely Ours

### 2a. Orthogonal dimensions not covered together by any single paper

| Our contribution | Closest prior | Gap |
|---|---|---|
| **OKF compilation fidelity audit** (claim-level error rate vs. sources) | WriteBack-RAG | WriteBack-RAG measures downstream QA accuracy, not claim-level fidelity of the compiled artifact itself |
| **Compiled knowledge under typed changes** (add/modify/delete/contradict/version) with matched-budget comparison | StaleBench, HoH | Neither studies compiled knowledge; StaleBench uses TempLAMA drift; HoH uses Wikipedia diffs; neither controls evidence-token budgets |
| **Maintenance cost quantification** (tokens + GPU-seconds + human-minutes + break-even model) | None | No prior work provides a full cost ledger comparing RAG vs. compiled knowledge under update |
| **Zombie-knowledge abstention** (questions whose supporting passage was deleted, testing whether compiled bundles retain "ghost" claims) | AbstentionBench, RefusalBench | Neither models deletion of a specific source passage and its effect on compiled vs. retrieved answers |
| **B-plain ablation** (compiled markdown without OKF frontmatter) | None | Separates the effect of format from content; not done in any prior work |
| **DevOps domain with version-specific procedures** | VersionRAG (partial) | VersionRAG's VersionQA is 100 auto-generated items, not human-validated; no abstention or cost measurement |
| **Pre-registered statistical plan with TOST equivalence** | None in this space | Null results are pre-specified as informative; most prior work lacks this |

### 2b. What would be threatened if the UNVERIFIED papers exist and cover these areas

| UNVERIFIED paper | Risk if it exists | Fallback |
|---|---|---|
| arXiv:2608.21829 (Pan & Yu, "Training a Knowledge Base: Supervised Structure Learning") | **CONFIRMED.** Models the document store as a non-parametric model trained by a curator-agent loop. Covers static QA quality (RQ1 partial). Does not study staleness, update propagation, maintenance cost, or abstention. Uses fiction-universe benchmarks (KBGym, PhantomWiki) not human-validated DevOps QA. | Difference table required: OKF is format-driven not supervision-driven; we measure staleness and cost; our benchmark is human-validated. |
| doi:10.3390/app16136793 (Martín et al., Applied Sciences) | **CONFIRMED.** Compares agentic curation vs. full-context retrieval on Spanish legal documents (RJusticia). Covers RQ1 analog in a legal domain. Does not study staleness, update cost, or abstention. Uses blind expert review, not gold-claim metrics. | Difference table required: DevOps domain, typed changes (RQ2), fidelity audit (RQ3), economics (RQ4), abstention (RQ5), pre-registered statistics. |

---

## 3. Remaining Unique Claims (after accounting for known overlaps)

1. **First empirical comparison** of RAG, compiled knowledge (OKF), and hybrid under *typed and controlled documentation changes* with matched evidence-token budgets.
2. **First claim-level fidelity audit** of an OKF-compiled bundle against its source passages.
3. **First maintenance cost model** quantifying the full economics of knowledge-base updates across representation types.
4. **First test of zombie-knowledge abstention** — whether compiled bundles answer questions from deleted passages.
5. **First pre-registered, TOST-equipped study** in this space, treating null results as informative.
6. **B-plain ablation** separating format from content in compiled knowledge.

---

## 4. Positioning Summary (for Introduction and Related Work)

> This study is **not** a replication of StaleBench, HoH, or VersionRAG. It extends the RAG-freshness literature in four orthogonal directions: (1) it adds a compiled-knowledge arm that none of these works study; (2) it uses a typed change taxonomy covering deletion and contradiction, not just temporal drift; (3) it quantifies full maintenance economics with a break-even model; and (4) it tests abstention specifically on zombie knowledge created by source deletion. It is also not a replication of RAG vs. GraphRAG (arXiv:2502.11371): OKF is not a typed knowledge graph, and we measure freshness and cost rather than static QA quality. Our study frames OKF as one instance of the compiled-knowledge class, with B-plain as a format-ablation to separate structure from content.

---

## 5. Open Problems and Actions Required

- [ ] **Human:** Verify arXiv:2608.21829 exists at arxiv.org and retrieve abstract + full text
- [ ] **Human:** Verify doi:10.3390/app16136793 at doi.org and retrieve full text
- [ ] **Agent (at G0 completion):** Read full text of all SEARCH_VERIFIED papers; update positioning notes
- [ ] **Agent (at G13):** Re-run search protocol; check for new overlapping papers published after G0
