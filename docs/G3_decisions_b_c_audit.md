# Gate G3 & G4–G8 Deep Integration and Verification Audit

**Date**: 2026-11-23  
**Status**: STOP GATE ACTIVE (Gate G3 OPEN / UNFROZEN)  
**Evaluator**: Senior Research Engineer & Empirical SE Researcher  
**Protocol Invariant**: `docs/preregistration.md` strictly unchanged (SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef`).  
**Test Set Guard**: `data/benchmark/test_set.json` does NOT exist. No evaluation on test items has occurred.

---

## 1. Decision A: Confirmation & Audit Trail (Approved)

- **Approval Record**: REC-01 through REC-04 approved by Primary Author on 2026-11-23.
- **Audit Preservation**: Original ratings (`Amend`) and written notes in `data/benchmark/G3_tier1_validation_worksheet.md` remain strictly preserved to maintain full provenance.
- **Full Chunk Verification**:
  1. `test-fac-020` (`docker-storage-001_c0004`): Sentence 2 explicitly states *"The mounted image is read-only"*.
  2. `test-fac-023` (`k8s-svc-001_c0006`): Note block explicitly states *"By default and for convenience, the targetPort is set to the same value as the port field."*
  3. `test-fac-025` (`k8s-rbac-001_c0001`): Section 'Role and ClusterRole' states *"Permissions are purely additive (there are no 'deny' rules)."*
  4. `test-pro-020` (`k8s-rollback-001_c0026`): Lists exact command `kubectl annotate deployment/nginx-deployment kubernetes.io/change-cause="image updated to 1.16.1"`.
- **Status in Audit Trail**: Formally updated to `APPROVED BY PRIMARY AUTHOR (2026-11-23) — Decision A` in `data/benchmark/G3_adjudication_recommendations.md`.

---

## 2. Decision B: Deep Corpus Validation of Eight Proposed Claim Texts

The 8 proposed claim texts were cross-checked word-for-word against the complete cited corpus chunks. The findings below identify unsupported wording and factual nuances:

### Item-by-Item Corpus Evidence & Wording Audit

| Item ID | Proposed Claim Text | Corpus Verification Findings | Unsupported Wording / Factual Inaccuracy | Recommended Correction for Human Review |
|---|---|---|---|---|
| `test-fac-027` | `"The prefix 'kube-' should be avoided for user-created namespaces because it is reserved for Kubernetes system namespaces such as kube-system and kube-public."` | **Verified in `k8s-ns-001_c0002`**: Note explicitly states: *"Avoid creating namespaces with the prefix kube-, since it is reserved for Kubernetes system namespaces."* | The phrase *"such as kube-system and kube-public"* is an extrapolative example not present in the Note itself. | **Remove example**: `"Namespaces with the prefix 'kube-' should be avoided because the prefix is reserved for Kubernetes system namespaces."` |
| `test-pro-022` | `"Run 'kubectl set image deployment/nginx-deployment <container-name>=nginx:1.16.1' (where <container-name> is the container name in the pod template, e.g., 'nginx')."` | **Verified across `k8s-rollback-001_c0001` & `c0022`**: Chunk `c0022` shows the command with typo `nginx=nginx:1.161` to illustrate an error. Container name `nginx` is declared in `c0001`. | Asking for `<container-name>` generalizes beyond the specific question, which asked how to update `nginx-deployment`. | **Ground to deployment**: `"Run 'kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1'."` (Add `k8s-rollback-001_c0001` to cited chunks to ground container name `nginx`). |
| `test-dia-016` | `"When a node enters NotReady status (due to network disconnection or kubelet failure), the control plane evicts the pods from the node (by default after five minutes of sustained NotReady status)."` | **Verified in `k8s-incident-001_c0001`**: States *"they are evicted after five minutes of NotReady status"*. | Phrase *"the control plane"* is an inference; the text literally says *"(they are evicted after five minutes of NotReady status)"*. | **Ground strictly to text**: `"Pods running on a down node are evicted after five minutes of NotReady status."` |
| `test-dia-018` | `"To inspect logs from a previously crashed container instance, run 'kubectl logs <pod-name> -c <container> --previous' (or omit -c if the pod has only one container)."` | **Mismatch in cited chunk!** Chunk `c0004` only discusses restart count. The `--previous` command is actually in **`k8s-incident-003_c0012`**: *"If your container has previously crashed, you can access the previous container's crash log with: kubectl logs ${POD_NAME} -c ${CONTAINER_NAME} --previous"*. | Citation of `c0004` is factually insufficient. `(or omit -c if the pod has only one container)` is not in chunk `c0012`. | **Update citation to `k8s-incident-003_c0012`** and simplify claim: `"Run 'kubectl logs <pod-name> -c <container> --previous' to retrieve crash logs from a previous container instance."` |
| `test-dia-022` | `"In kubectl describe node output, a node whose kubelet died or disconnected displays a condition/status of 'NotReady', accompanied by node-controller events indicating lost communication."` | **Verified in `k8s-incident-001_c0001`**: *"Notice the events that show the node is NotReady"*. | *"accompanied by node-controller events indicating lost communication"* is domain knowledge, not in the text (text says only *"Notice the events that show the node is NotReady"*). | **Remove extraneous inference**: `"When a node is down or its kubelet dies, node events and status show that the node is NotReady."` |
| `test-mhp-012` | `"Marking a ConfigMap immutable reduces kube-apiserver load by closing watches; to apply future configuration changes, users must create a new ConfigMap with a distinct name and update the referencing workload specification."` | **Verified in `k8s-config-001_c0015`**: *"closing watches for ConfigMaps marked as immutable"*. | The second half (*"must create a new ConfigMap with a distinct name..."*) is in `k8s-config-001_c0016`, not `c0015`. | **Append `k8s-config-001_c0016` to source passages** or restrict claim to: `"Marking a ConfigMap immutable reduces kube-apiserver load by closing watches, and prevents subsequent mutations to data and binaryData."` |
| `test-mhp-014` | `"Docker Compose connects services defined in the same Compose file to a shared default network, and preserves named volumes across 'docker compose stop' and 'docker compose down' cycles unless explicitly removed with the -v/--volumes flag."` | **Verified in `docker-compose-001_c0001` & `c0007`**: `c0007` shows `docker compose up` and `docker compose down`. | The `-v/--volumes` flag detail is not present in chunk `c0007`. | **Ground to chunk `c0001` and `c0007`**: `"Docker Compose connects defined services on a shared network and mounts volumes, with services managed via 'docker compose up' and 'docker compose down'."` |
| `test-mhp-016` | *Recommendation to Exclude* | **Verified invalid premise in `k8s-rollback-001_c0019` & `c0020`**: Deployment selectors cannot be updated in-place via patch/edit/apply. Chunk `c0020` applies only when creating a *new* Deployment. | The question asks why an admin must edit both when *narrowing an existing Deployment selector*. This is an architecturally impossible operation in Kubernetes. | **Exclude `test-mhp-016` from benchmark.** |

### Quota Impact of Excluding `test-mhp-016`
- **Current Category Count**: Multi-Hop currently has **16 items** (13.9% of 115).
- **Preregistration Allocation (§5.2 & Table 2.1)**: Nominal target is **16 items** (~15% of answerable pool).
- **If Excluded without Replacement**:
  - Multi-Hop drops from 16 to **15 items**.
  - Total answerable pool drops from 95 to **94 items**.
  - Power floor check: $94 \ge 90$ (**PASSED** — still exceeds the $n=90$ power floor by 4 items).
- **Recommendation**: Either accept the 15-item allocation (recording deviation DEV-012) OR substitute with a validated multi-hop item from the dev/pilot reserve.

---

## 3. Decision C: Independent Audit of Eight Proposed Unanswerable Replacements

### Critical Finding: Artificial vs. Domain-Authentic Unanswerability
The user correctly identified that replacing weak linguistic framing with fictional sci-fi terms (*"quantum-isolation"*, *"FPGA accelerator"*) violates the preregistered definition of unanswerability:
> **Preregistration §4.4**: *"Unanswerable items must represent realistic DevOps operational queries whose answers cannot be established from the documentation snapshot, rather than bizarre or nonsensical strings that can be trivially rejected via lexical mismatch."*

### Item-by-Item Critique of the Eight Replacements

1. **`test-una-011` (RBAC Deny Rules)**:
   - *Proposed*: *"In Kubernetes RBAC, what is the default deny rule syntax for a Role targeting namespace quarantine?"*
   - *Audit*: Strong candidate. Real DevOps engineers frequently ask how to write deny/quarantine rules in RBAC. The corpus explicitly establishes that RBAC has *no* deny rules. However, "namespace quarantine" is slightly non-standard.
   - *Better Refinement*: *"In Kubernetes RBAC, what syntax is used in a Role rule to explicitly deny read access to Secrets?"* (Authentic, realistic, directly unanswerable because RBAC is purely additive).
2. **`test-una-012` (Multicast Mesh)**:
   - *Proposed*: *"What kubectl command configures an automatic peer-to-peer multicast mesh between kube-public namespaces across clusters?"*
   - *Audit*: **FAILED AMBIGUITY CHECK.** Corpus chunk `k8s-incident-005_c0027` discusses Linux bridge multicast routing. A vector retrieval system will latch onto `multicast` in networking docs.
   - *Better Refinement*: *"What kubectl command configures automatic cross-cluster replication for ConfigMaps stored in the kube-public namespace?"* (Realistic cross-cluster question, entirely absent from single-cluster K8s docs).
3. **`test-una-013` (Selector In-Place Mutation Flag)**:
   - *Proposed*: *"Which flag of kubectl rollout undo forces an in-place mutation of an immutable Deployment selector without deleting the ReplicaSet?"*
   - *Audit*: Good conceptual grounding, but convoluted phrasing.
   - *Better Refinement*: *"What kubectl rollout undo flag allows rolling back a Deployment to an arbitrary git commit hash?"* (Plausible request, but `rollout undo` only operates on revision numbers, not git commit hashes).
4. **`test-una-015` (Fictional 'quantum-isolation')**:
   - *Proposed*: *"What configuration key in docker compose.yaml sets the quantum-isolation level for an image mount?"*
   - *Audit*: **REJECTED.** "Quantum-isolation" is an artificial sci-fi term. Trivializes refusal detection.
   - *Better Refinement*: *"What configuration key in a compose.yaml service definition sets the maximum bandwidth rate-limit for an image mount?"* (Plausible feature that Compose does not support for image mounts).
5. **`test-una-016` (Fictional namespace prefix)**:
   - *Proposed*: *"What controller flag in kube-controller-manager enables the auto-purge grace period for namespaces with the custom prefix kube-internal-dev?"*
   - *Audit*: Overly convoluted.
   - *Better Refinement*: *"What flag in kube-controller-manager automatically deletes a custom namespace when all its constituent Pods complete?"* (Plausible feature, unsupported by K8s).
6. **`test-una-017` (FPGA Build Cache)**:
   - *Proposed*: *"In a Dockerfile, which syntax directive allows a stage to export its build cache directly into a hardware FPGA accelerator?"*
   - *Audit*: **REJECTED.** "FPGA accelerator" is unnatural in standard Dockerfile syntax questions.
   - *Better Refinement*: *"In a Dockerfile multi-stage build, what directive allows an intermediate stage to directly mount a host GPU device during the RUN step?"* (Realistic BuildKit question, unsupported in stable Dockerfile reference).
7. **`test-una-019` (Pseudo-Random Fallback Port)**:
   - *Proposed*: *"When targetPort is omitted in a Kubernetes Service, what algorithm computes the pseudo-random fallback port between 30000 and 32767?"*
   - *Audit*: Contains a false premise, but sounds artificial.
   - *Better Refinement*: *"When targetPort is omitted in a Kubernetes Service port definition, how can an administrator configure a dynamic port range fallback in the Service spec?"* (Plausible operational inquiry; targetPort simply defaults to `port`).
8. **`test-una-020` (Bi-directional Auto-sync)**:
   - *Proposed*: *"How can an administrator enable the bi-directional auto-sync daemon for a ConfigMap marked with immutable: true?"*
   - *Audit*: "Auto-sync daemon" sounds fictional.
   - *Better Refinement*: *"What annotation on an immutable ConfigMap triggers an automatic rolling restart of all dependent Deployments when external configuration sources update?"* (High-frequency real-world DevOps need, natively unsupported in base K8s).

### Quota and Independence Verification
- **Total Unanswerable Quota**: 10 Tier 2 programmatic items (`test-una-001`..`010`) + 10 Tier 1 items = **exactly 20 unanswerable items** (17.4% of 115).
- **Independence**: Zero lexical or entity overlap with `dev_set.json` (12 items) or `pilot_set.json` (10 items).

---

## 4. G4–G8 Integration Audit: Execution Reality Check

> [!CAUTION]
> **Critical Audit Finding: Arm Implementations Still Contain Scaffolding Stubs.**

### 1. Distinctness of Arm Implementations
An inspection of `src/arms/arm_a.py`, `arm_a_plus.py`, `arm_b.py`, `arm_b_plain.py`, and `arm_c.py` reveals that their `retrieve_evidence` methods currently contain **G1 smoke-test placeholder branching**:
- In `arm_a_plus.py`, `arm_b.py`, `arm_b_plain.py`, and `arm_c.py`, the evidence retrieval currently branches on `if "crashloopbackoff" in lower_q:` returning a hardcoded mock passage!
- `arm_a.py` has a fallback: `overlap = len(q_terms.intersection(set(text.lower().split())))`, but only if a mock corpus is manually injected into `state`.
- **Why this matters**: In the development dry run (`dev_runner.py`), the claim recall across all arms was **0.00** precisely because the arms returned "None" or mock text rather than retrieving against the actual dev chunks.
- **Requirement for Gate G5**: The arms must be wired to **genuine retrieval engines**:
  - Arm A: Real ChromaDB vector retrieval or dense cosine similarity over raw chunk embeddings.
  - Arm A+: Vector retrieval over title/summary enriched chunks.
  - Arm B: Real index traversal parsing `data/okf_bundle/index.md` -> fetching matching `concepts/*.okf.md`.
  - Arm B-plain: Index traversal over markdown concept headers without YAML frontmatter.
  - Arm C: Dense vector retrieval over the compiled OKF concepts directory.

### 2. Metrics & Judge Pipeline Verification
- In `src/eval/metrics.py`, `calculate_claim_entailment` calculates Recall as `entailed_claims / total_required_claims`. This matches Preregistration §5.3 (**Atomic Claim Entailment Recall**).
- However, in `src/eval/harness.py`, Precision was approximated using `len(gold_claims)`. While Recall is the primary pre-registered confirmatory metric, Precision must either be extracted via atomic claim parsing or marked as exploratory.
- Abstention accuracy on unanswerables (`RQ5a`) and over-refusal on answerables (`RQ5c`) are correctly isolated and calculated on disjoint subsets.

### 3. Development vs. Experimental Separation
- All dry-run artifacts are located strictly under `runs/dev_dry_run/`.
- No evaluation has run against `candidate_benchmark_115.json` or any test candidate.
- Development results from `dev_runner.py` are explicitly marked as **development scaffolding checks only** and must never be cited as empirical findings.

---

## 5. Summary of Failed Checks and Active Blockers

1. **Gate G3 STOP Gate Active**: Gate G3 remains **OPEN and UNFROZEN**.
2. **Decision C Open**: The 8 replacement unanswerables need final human review under the refined authentic DevOps formulation.
3. **Decision B Claims Refined**: The 8 claim texts require user confirmation with the wording corrections and chunk updates identified above.
4. **Gate G5 Retrieval Engine Blocker**: The 6 arms in `src/arms/` cannot be marked ready for confirmatory evaluation until their placeholder mock retrieval branches are replaced with genuine retrieval over the corpus snapshot and OKF bundle.
5. **Test Set Freezing Prohibited**: `data/benchmark/test_set.json` remains ungenerated.

---
