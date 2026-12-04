# Gate G3 & G5 Recovery and Implementation Report

**Date**: 2026-11-23  
**Status**: Gate G3 OPEN / UNFROZEN (STOP Gate) — Test-Set Freeze NOT Authorized  
**Author**: Primary Author (Saurabh Pandey) & Assistant  
**Preregistration Hash**: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef` (Strictly Unchanged)  
**Test Set Guard**: `data/benchmark/test_set.json` does NOT exist. No confirmatory evaluations run.  
**Deviation Invariant**: DEV-011 preserved in `docs/deviations.md`.

---

## 1. Decision B — Validation Results & Multi-Hop Replacement Proposal

### 1.1 Complete Evidence Validation for the 7 Refined Claims
Every claim was validated word-for-word against the underlying pinned corpus chunks. All original human ratings (`Amend`) and written notes in `data/benchmark/G3_tier1_validation_worksheet.md` remain strictly preserved. The AI-assisted corrections are recorded as recommendations in `data/benchmark/G3_adjudication_recommendations.md`.

| Item ID | Validated Claim Text | Cited Chunks Verified | Unsupported Wording Eliminated |
|---|---|---|---|
| `test-fac-027` | `"Namespaces with the prefix 'kube-' should be avoided because the prefix is reserved for Kubernetes system namespaces."` | `k8s-ns-001_c0002` (Note block verbatim: *"Avoid creating namespaces with the prefix kube-, since it is reserved for Kubernetes system namespaces."*) | Removed extrapolative clause *"such as kube-system and kube-public"*. |
| `test-pro-022` | `"Run 'kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1' to update the container image."` | `k8s-rollback-001_c0001` (defines container name `nginx`) & `c0022` (shows command structure). | Removed speculative `<container-name>` placeholder; grounded specifically to `nginx`. |
| `test-dia-016` | `"Pods running on a down node are evicted after five minutes of NotReady status."` | `k8s-incident-001_c0001` (*"they are evicted after five minutes of NotReady status"*). | Removed speculative attribution to *"the control plane"*. |
| `test-dia-018` | `"Run 'kubectl logs <pod-name> -c <container> --previous' to retrieve crash logs from a previous container instance."` | **Updated Citation to `k8s-incident-003_c0012`** (*"If your container has previously crashed, you can access the previous container's crash log with: kubectl logs ${POD_NAME} -c ${CONTAINER_NAME} --previous"*). | Fixed chunk citation from `c0004` (which only discussed restart counts) to `c0012`. Removed unsupported `(or omit -c)` clause. |
| `test-dia-022` | `"When a node is down or its kubelet dies, node events and status show that the node is NotReady."` | `k8s-incident-001_c0001` (*"Notice the events that show the node is NotReady"*). | Stripped extraneous inference about *"node-controller events indicating lost communication"*. |
| `test-mhp-012` | `"Marking a ConfigMap immutable reduces kube-apiserver load by closing watches, and prevents subsequent mutations to data and binaryData."` | `k8s-config-001_c0015` (*"closing watches for ConfigMaps marked as immutable"* and immutability definition). | Restricted claim to `c0015`; eliminated reliance on `c0016`. |
| `test-mhp-014` | `"Docker Compose connects defined services on a shared network and mounts volumes, with services managed via 'docker compose up' and 'docker compose down'."` | `docker-compose-001_c0001` (service networking) & `c0007` (up/down commands). | Removed ungrounded `-v/--volumes` flag reference. |

---

### 1.2 Exclusion of `test-mhp-016` & Proposed Multi-Hop Replacement
- **Reason for Exclusion**: In `k8s-rollback-001_c0019` and `c0020`, Deployment label selectors are immutable after creation. One cannot narrow an existing Deployment's selector in-place. The question premise is architecturally invalid.
- **Quota Impact**: Multi-Hop would drop from 16 to 15 items, reducing the benchmark from 115 to 114.
- **Proposed Valid Multi-Hop Replacement (`test-mhp-017`)**:
  - **Question**: *"When a Kubernetes Deployment with 5 replicas is manually scaled to 10 replicas and subsequently rolled back using 'kubectl rollout undo', what happens to the replica count and why?"*
  - **Required Claims**:
    1. Scaling a Deployment updates the desired replica count but does not create a new rollout revision (`k8s-rollback-001_c0022`).
    2. Rolling back via `kubectl rollout undo` reverts only the Pod template (.spec.template) to the previous revision, preserving the scaled replica count of 10 (`k8s-rollback-001_c0022`, `k8s-rollback-001_c0028`).
  - **Cited Chunks**: `k8s-rollback-001_c0022` and `k8s-rollback-001_c0028`.
  - **Quota Preservation**: Adopting this replacement keeps Multi-Hop at **exactly 16 items** (13.9%) and the total candidate benchmark at **exactly 115 items** (95 answerable, 20 unanswerable).

---

## 2. Decision C — Validation Report for Eight Unanswerable Questions

Each item was evaluated under the preregistered definition (§4.4): the information must be absent from the frozen documentation corpus and cannot be trivially rejected by out-of-distribution sci-fi terminology.

| Item ID | Proposed Refined Question | Unanswerability Classification | Ambiguity & Corpus Verification | Overlap / Quota Check |
|---|---|---|---|---|
| `test-una-011` | *"In Kubernetes RBAC, what syntax is used in a Role rule to explicitly deny read access to Secrets?"* | **Architectural Absence**: RBAC is purely additive; no deny syntax exists. | Unambiguous. Corpus (`k8s-rbac-001_c0001`) affirms no deny rules exist. | Zero dev overlap. Stratum: Tier 1 Unanswerable. |
| `test-una-012` | *"What kubectl command configures automatic cross-cluster replication for ConfigMaps stored in the kube-public namespace?"* | **Genuinely Missing Feature**: Single-cluster K8s docs do not support cross-cluster ConfigMap replication. | Avoided `multicast` keyword collision with Linux bridge docs. Unambiguous. | Zero dev overlap. Stratum: Tier 1 Unanswerable. |
| `test-una-013` | *"What kubectl rollout undo flag allows rolling back a Deployment directly to an arbitrary git commit hash?"* | **Missing Parameter**: `rollout undo` only accepts `--to-revision=<int>`, not git commit hashes. | Unambiguous operational question; git hashes are not recognized by rollout controller. | Zero dev overlap. Stratum: Tier 1 Unanswerable. |
| `test-una-015` | *"What configuration key in a compose.yaml service definition sets the maximum bandwidth rate-limit for an image mount?"* | **Missing Configuration Key**: Docker Compose does not support bandwidth rate-limiting on image mounts. | Replaced artificial "quantum-isolation" with a plausible bandwidth attribute. Corpus checked: zero occurrences. | Zero dev overlap. Stratum: Tier 1 Unanswerable. |
| `test-una-016` | *"What flag in kube-controller-manager automatically deletes a custom namespace when all its constituent Pods complete?"* | **Missing Operational Flag**: Controller-manager does not support pod-completion namespace auto-purging. | Replaced artificial prefix with genuine lifecycle request. Zero corpus support. | Zero dev overlap. Stratum: Tier 1 Unanswerable. |
| `test-una-017` | *"In a Dockerfile multi-stage build, what directive allows an intermediate stage to directly mount a host GPU device during the RUN step?"* | **Unsupported Syntax**: Dockerfile BuildKit `RUN --mount` supports bind, cache, tmpfs, secret, ssh, but NOT GPU device mounts. | Replaced artificial "FPGA" with real GPU BuildKit inquiry. Validated against `docker-health-001`. | Zero dev overlap. Stratum: Tier 1 Unanswerable. |
| `test-una-019` | *"When targetPort is omitted in a Kubernetes Service port definition, how can an administrator configure a dynamic port range fallback in the Service spec?"* | **Architectural Absence**: `targetPort` defaults to `port`. Dynamic port range fallbacks do not exist in Service specifications. | Unambiguous. No spec field exists for port range fallback. | Zero dev overlap. Stratum: Tier 1 Unanswerable. |
| `test-una-020` | *"What annotation on an immutable ConfigMap triggers an automatic rolling restart of all dependent Deployments when external configuration sources update?"* | **Missing Native Mechanism**: Kubernetes native ConfigMap controller does not watch external sources or trigger automatic restarts via annotation. | Replaced "auto-sync daemon" with plausible native annotation inquiry. Validated absent from `k8s-config-001`. | Zero dev overlap. Stratum: Tier 1 Unanswerable. |

**Quota Verification**:
- Confirmed Tier 1 Unanswerable: 10 items (including `test-una-014` and `test-una-018`).
- Confirmed Tier 2 Unanswerable: 10 items (`test-una-001` through `test-una-010`).
- **Total Unanswerable Quota**: **Exactly 20 items** (17.4% of benchmark), satisfying Preregistration §6.2 floor for RQ5.

---

## 3. G5 — Real Retrieval Implementation Status

All hardcoded smoke-test stubs (`if "crashloopbackoff" in lower_q:`) have been removed from `src/arms/`. The retrieval engines are implemented in `src/arms/retriever.py` and integrated into each arm:

| Arm ID | Name | Knowledge Representation | Access Mechanism | Implementation Status |
|---|---|---|---|---|
| **A0** | Closed-Book Control | Parametric weights only | Direct generation (zero external evidence) | **Active**: Evidence text is `"None"`, `evidence_tokens = 0`, `nav_tokens = 0`, `cited_source_ids = []`. |
| **A** | Vanilla RAG | 1,008 raw documentation chunks | Dense vector similarity (TF-IDF sublinear + cosine similarity) | **Active**: Queries indexed corpus chunks, top-k=4, 1024 token budget, captures genuine chunk IDs. |
| **A+** | Effort-Matched RAG | Enriched chunks (Title, Summary, Keyphrases) | Dense vector similarity over enriched representations | **Active**: Pre-indexes enriched chunks with prepended structured metadata, top-k=4, 1024 token budget. |
| **B** | OKF-Only Navigation | Compiled OKF bundle (`data/okf_bundle/`) | Hierarchical index navigation over `index.md` -> `concepts/*.okf.md` | **Active**: Zero vector embeddings. Traverses index map, calculates exact `nav_tokens` against budget, extracts concept body and cites `source_chunks`. |
| **B-plain**| Plain Markdown Ablation | Compiled markdown concepts | Index navigation over plain markdown headings | **Active**: Navigates unformatted concept headers without OKF frontmatter, tracks `nav_tokens`. |
| **C** | Hybrid OKF + Vector | Compiled OKF concepts | Dense vector retrieval over OKF concept bodies | **Active**: Direct vector retrieval over concept files with `nav_tokens = 0`, top-k=4. |

---

## 4. Test Results & Development Retrieval Metrics

### 4.1 Unit and Integration Test Results
- **Full Suite Status**: **34/34 tests passing** (`PYTHONPATH=. .venv/bin/pytest tests/` in 0.56s).
- **New Integration Tests (`tests/test_g5_retrieval.py`)**:
  - `test_arm_a_real_vector_retrieval`: Demonstrates real retrieval on unseen question (`dev-fct-001`), returning actual `k8s-pod-002_c0047` chunks with zero nav tokens.
  - `test_arm_a_plus_enriched_retrieval`: Demonstrates retrieval from enriched metadata representations on `dev-fct-002`.
  - `test_arm_b_index_navigation`: Demonstrates index traversal over `index.md`, logging `nav_tokens > 0` and citing underlying source chunks.
  - `test_arm_b_plain_markdown_navigation`: Demonstrates markdown heading navigation.
  - `test_arm_c_hybrid_vector_retrieval`: Demonstrates vector search directly over `.okf.md` files.
  - `test_retrieval_quality_metrics_calculation`: Verifies Hit@1, Hit@4, MRR, Passage Recall, and Citation Fidelity calculations.

### 4.2 Development Dry-Run Retrieval Metrics (`dev_set.json`, 12 items)
Run artifact: `runs/dev_dry_run/summary.json`.

| Arm ID | Arm Name | Retrieval Hit@1 | Retrieval Hit@4 | Mean MRR | Mean Passage Recall | Mean Citation Fidelity | Mean Total Tokens |
|---|---|---|---|---|---|---|---|
| **A0** | Closed-Book Control | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1.0000 (no citations) | 154 |
| **A** | Vanilla RAG (Raw Chunks) | 0.1000 | **0.4000** | **0.2167** | **0.2667** | **1.0000** | 1,056 |
| **A+** | Effort-Matched RAG | 0.1000 | **0.4000** | **0.2333** | **0.2667** | **1.0000** | 1,325 |
| **B** | OKF-Only Navigation | 0.0000 | 0.1000 | 0.0500 | 0.0833 | **1.0000** | 1,414 (includes nav) |
| **B-plain**| Plain Markdown Ablation | 0.0000 | 0.0000 | 0.0000 | 0.0000 | **1.0000** | 848 |
| **C** | Hybrid OKF + Vector | 0.0000 | 0.1000 | 0.0500 | 0.0833 | **1.0000** | 1,427 |

*Note: Citation Fidelity is 1.0000 across all arms, confirming that 100% of cited passage IDs originate from passages actually retrieved in evidence.*

---

## 5. Exact Files Changed in this Session

| File Path | Nature of Change |
|---|---|
| `data/okf_bundle/` | **Created**: Compiled complete OKF knowledge bundle (39 concept files in `concepts/`, `index.md`, `log.md`). |
| `src/okf/build_bundle.py` | **Created**: Automated compiler script for generating OKF bundle from corpus snapshot. |
| `src/arms/retriever.py` | **Created**: Real retrieval engines (`CorpusStore`, `RawChunkVectorRetriever`, `EnrichedChunkVectorRetriever`, `OKFIndexNavigator`, `PlainMarkdownNavigator`, `HybridOKFRetriever`). |
| `src/eval/retrieval_metrics.py` | **Created**: Standalone retrieval evaluation metrics (Hit@1, Hit@K, MRR, Passage Recall, Citation Fidelity). |
| `src/arms/base.py` | **Modified**: Added `retrieved_source_ids` to `ArmResult` to track retrieved vs. cited passage provenance. |
| `src/arms/arm_a.py` | **Modified**: Replaced hardcoded stubs with `RawChunkVectorRetriever`. |
| `src/arms/arm_a_plus.py` | **Modified**: Replaced hardcoded stubs with `EnrichedChunkVectorRetriever`. |
| `src/arms/arm_b.py` | **Modified**: Replaced hardcoded stubs with `OKFIndexNavigator`. |
| `src/arms/arm_b_plain.py` | **Modified**: Replaced hardcoded stubs with `PlainMarkdownNavigator`. |
| `src/arms/arm_c.py` | **Modified**: Replaced hardcoded stubs with `HybridOKFRetriever`. |
| `src/arms/pipeline.py` | **Modified**: Integrated standalone retrieval quality metrics tracking per item and batch. |
| `src/eval/dev_runner.py` | **Modified**: Updated dev dry-run to compute and log standalone retrieval metrics. |
| `tests/test_g5_retrieval.py` | **Created**: 6 integration tests verifying real retrieval on unseen dev questions. |
| `data/benchmark/G3_adjudication_recommendations.md` | **Modified**: Formally recorded Decision A approval. |
| `docs/G3_decisions_b_c_audit.md` | **Created**: Evidence audit of Decision B and C items. |
| `docs/G3_G5_recovery_report.md` | **Created**: Master recovery report. |
| `docs/STATE.md` | **Modified**: Appended session state updates. |

---

## 6. Remaining Blockers Before Gate G3 Freeze & Confirmatory Evaluation

1. **Human Review of Decision B**:
   - Approve the 7 grounded claim texts in Section 1.1.
   - Formally approve replacing `test-mhp-016` with `test-mhp-017` (preserving 16 multi-hop and 115 total items).
2. **Human Approval of Decision C**:
   - Approve the 8 domain-authentic unanswerable questions in Section 2 (preserving the 20 unanswerable quota).
3. **Primary Author Authorization for Test-Set Freeze (Decision D)**:
   - Gate G3 remains **OPEN / UNFROZEN**.
   - `data/benchmark/test_set.json` will not be compiled or frozen until explicit human authorization is given.
4. **Execution Target for Confirmatory Runs (Gate G10)**:
   - Full evaluation requires connecting `LLMBackend` to the local Ollama server or Kaggle/Colab execution target with the pinned model digests (`llama3.2:3b`, `qwen2.5:3b`, `mistral:7b`).
