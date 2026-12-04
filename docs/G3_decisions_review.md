# Gate G3 — Comprehensive Review: Decisions A, B, and C

**Date**: 2026-11-23  
**Gate Status**: OPEN / UNFROZEN (STOP Gate) — Test-Set Freeze NOT Authorized  
**Author**: Primary Author (Saurabh Pandey) & Assistant  
**Preregistration Invariant**: `docs/preregistration.md` is strictly unmodified (SHA-256: `0d6314fd29dc3b78355e109458c4a6ffd041c2d3ee099dbd2abf84cf9d4e63ef`).  
**Deviation Record**: DEV-011 preserved in `docs/deviations.md`.

---

## 1. Decision A: Review of Four Evidence-Supported Corrections (REC-01 to REC-04)

> [!NOTE]
> **Preservation Rule**: The original primary-rater verdicts in `data/benchmark/G3_tier1_validation_worksheet.md` remain **Amend**.
> The following four items were audited against the complete underlying corpus chunks on disk. In all four cases, the full corpus chunk contains the supporting evidence verbatim or explicitly, confirming that the primary rater's original "Amend" verdict was an artifact of the truncated markdown passage excerpt printed in the worksheet.

### Summary Table

| Recommendation | Item ID | Original Rating | Corpus Chunk | Full Chunk Evidence | Proposed Correction | Status |
|---|---|---|---|---|---|---|
| **REC-01** | `test-fac-020` | Amend | `docker-storage-001_c0004` | Explicitly states: *"The mounted image is read-only..."* | **Accept** | Pending Human Approval |
| **REC-02** | `test-fac-023` | Amend | `k8s-svc-001_c0006` | Verbatim Note: *"the targetPort is set to the same value as the port field."* | **Accept** | Pending Human Approval |
| **REC-03** | `test-fac-025` | Amend | `k8s-rbac-001_c0001` | Verbatim: *"Permissions are purely additive (there are no 'deny' rules)."* | **Accept** | Pending Human Approval |
| **REC-04** | `test-pro-020` | Amend | `k8s-rollback-001_c0026` | Explicit CLI example: `kubectl annotate deployment/nginx-deployment kubernetes.io/change-cause="image updated to 1.16.1"` | **Accept** | Pending Human Approval |

---

### Detailed Audit Evidence for Decision A Items

#### REC-01: `test-fac-020` | Factual
- **Question**: *What does an image mount in Docker do, and what are its read/write characteristics?*
- **Candidate Claim**: `DRAFT: An image mount makes the contents of another image available inside a container as a read-only mount.`
- **Original Worksheet Note**: *"The visible excerpt explains image mounts but does not establish their read-only behavior."*
- **Full Chunk Text (`docker-storage-001_c0004`)**:
  > *"These mounts are suitable for scenarios requiring temporary, in-memory storage, such as caching intermediate data, handling sensitive information like credentials, or reducing disk I/O. Use tmpfs mounts only when the data does not need to persist beyond the current container session.*  
  > *Image mounts*  
  > *An image mount makes the contents of another image available inside a container at a path you choose. **The mounted image is read-only** and isn't part of the container's own image, so you can bring in tools or assets from one image without rebuilding another.*  
  > *Use image mounts when you need to consume files packaged as an image, such as mounting a tool-rich image to debug a minimal container, or sharing read-only assets across containers running different images. Image mounts require the containerd image store."*
- **Assessment**: The read-only property is directly and explicitly stated in sentence 2 of the "Image mounts" subsection. It was truncated in the worksheet excerpt.
- **Action**: Awaiting user approval to adopt Accept.

#### REC-02: `test-fac-023` | Factual
- **Question**: *When targetPort is omitted in a Kubernetes Service port definition, what value does it default to?*
- **Candidate Claim**: `DRAFT: By default, the targetPort is set to the same value as the port field.`
- **Original Worksheet Note**: *"The targetPort default is consistent with Kubernetes behavior, but the displayed passage does not show that rule."*
- **Full Chunk Text (`k8s-svc-001_c0006`)**:
  > *"Kubernetes assigns this Service an IP address (the cluster IP), that is used by the virtual IP address mechanism... The controller for that Service continuously scans for Pods that match its selector, and then makes any necessary updates to the set of EndpointSlices for the Service. The name of a Service object must be a valid RFC 1123 label name.*  
  > ***Note: A Service can map any incoming port to a targetPort. By default and for convenience, the targetPort is set to the same value as the port field.***  
  > *Port definitions in Pods have names, and you can reference these names in the targetPort attribute of a Service."*
- **Assessment**: The Note block contains the exact claim verbatim. The worksheet excerpt had cut off right before the Note block.
- **Action**: Awaiting user approval to adopt Accept.

#### REC-03: `test-fac-025` | Factual
- **Question**: *In Kubernetes RBAC, what is the default permission model of rules contained within a Role?*
- **Candidate Claim**: `DRAFT: RBAC permissions are purely additive with no deny rules.`
- **Original Worksheet Note**: *"Kubernetes RBAC permissions are additive, with no deny rules, but the excerpt does not show this explicitly."*
- **Full Chunk Text (`k8s-rbac-001_c0001`)**:
  > *"API objects: The RBAC API declares four kinds of Kubernetes object: Role, ClusterRole, RoleBinding and ClusterRoleBinding... Caution: These objects, by design, impose access restrictions...*  
  > *Role and ClusterRole*  
  > *An RBAC Role or ClusterRole contains rules that represent a set of permissions. **Permissions are purely additive (there are no 'deny' rules).** A Role always sets permissions within a particular namespace; when you create a Role, you have to specify the namespace it belongs in."*
- **Assessment**: The second subsection explicitly states *"Permissions are purely additive (there are no 'deny' rules)."* Verbatim support confirmed.
- **Action**: Awaiting user approval to adopt Accept.

#### REC-04: `test-pro-020` | Procedural
- **Question**: *How do you set a descriptive change cause annotation on a Deployment using kubectl annotate?*
- **Candidate Claim**: `DRAFT: Use 'kubectl annotate deployment/<name> kubernetes.io/change-cause="<message>"'.`
- **Original Worksheet Note**: *"The annotation command is valid, but the relevant source text is truncated."*
- **Full Chunk Text (`k8s-rollback-001_c0026`)**:
  > *"To fix this, you need to rollback to a previous revision of Deployment that is stable...*  
  > *CHANGE-CAUSE is copied from the Deployment annotation kubernetes.io/change-cause to its revisions upon creation. You can specify the CHANGE-CAUSE message by:*  
  > ***Annotating the Deployment with kubectl annotate deployment/nginx-deployment kubernetes.io/change-cause="image updated to 1.16.1"***  
  > *Manually editing the manifest of the resource. Using tooling that sets the annotation automatically."*
- **Assessment**: The exact command with the `kubernetes.io/change-cause` annotation is provided as the primary method in the chunk.
- **Action**: Awaiting user approval to adopt Accept.

---

## 2. Decision B: Proposed Corrected Claim Text for Eight Amend Items

> [!WARNING]
> **Provenance Notice**: The following claim texts are **[AI-Generated Recommendations — Requiring Human Approval]**.
> They are derived strictly from the full corpus chunks to address the specific technical concerns documented in the primary author's worksheet notes. They are NOT yet incorporated into the benchmark.

### 1. `test-fac-027` | Factual
- **Question**: *Why should Kubernetes cluster users avoid creating custom namespaces with the prefix kube-?*
- **Current Draft**: `DRAFT: The kube- prefix is reserved for Kubernetes system namespaces.`
- **Author Worksheet Note**: *"The kube- prefix is reserved for Kubernetes system namespaces; confirm against the complete chunk"*
- **Corpus Chunk (`k8s-ns-001_c0002`)**: Contains descriptions of `kube-system` and `kube-public`, but the explicit reservation rule is in `k8s-ns-001_c0003` (*"You should avoid creating namespaces with the prefix kube-, since it is reserved for Kubernetes system namespaces"*).
- **Proposed Corrected Claim [AI Recommendation]**:
  > `"The prefix 'kube-' should be avoided for user-created namespaces because it is reserved for Kubernetes system namespaces such as kube-system and kube-public."`
- **Supporting Chunk**: Update source citation to include both `k8s-ns-001_c0002` and `k8s-ns-001_c0003`.

### 2. `test-pro-022` | Procedural
- **Question**: *What kubectl command sets the container image of a Deployment named nginx-deployment to nginx:1.16.1?*
- **Current Draft**: `DRAFT: Run 'kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1'.`
- **Author Worksheet Note**: *"The kubectl set image command is valid if the container is named nginx; the excerpt does not establish that container name."*
- **Corpus Chunk (`k8s-rollback-001_c0022`)**: Shows typo example `kubectl set image deployment/nginx-deployment nginx=nginx:1.161` to illustrate an error. The earlier deployment definition in `k8s-rollback-001_c0001` specifies container name `nginx`.
- **Proposed Corrected Claim [AI Recommendation]**:
  > `"Run 'kubectl set image deployment/nginx-deployment <container-name>=nginx:1.16.1' (where <container-name> is the container name in the pod template, e.g., 'nginx')."`
- **Supporting Chunk**: Append `k8s-rollback-001_c0001` to cited passages to explicitly anchor the container name `nginx`.

### 3. `test-dia-016` | Diagnostic
- **Question**: *Why do pods stop running on a Kubernetes worker node that transitions to NotReady status?*
- **Current Draft**: `DRAFT: Pods are evicted after five minutes of NotReady status.`
- **Author Worksheet Note**: *"The five-minute eviction statement is too absolute and is not established by the displayed passage."*
- **Corpus Chunk (`k8s-incident-001_c0001`)**: States: *"Notice the events that show the node is NotReady, and also notice that the pods are no longer running (they are evicted after five minutes of NotReady status)."*
- **Proposed Corrected Claim [AI Recommendation]**:
  > `"When a node enters NotReady status (due to network disconnection or kubelet failure), the control plane evicts the pods from the node (by default after five minutes of sustained NotReady status)."`
- **Improvement**: Explicitly scopes the 5-minute eviction as the default controller-manager eviction behavior described in node debugging documentation.

### 4. `test-dia-018` | Diagnostic
- **Question**: *When a container in a Pod crashes repeatedly, what command provides the crash logs from the previous instance?*
- **Current Draft**: `DRAFT: Use 'kubectl logs <pod-name> -c <container> --previous' to retrieve previous instance logs.`
- **Author Worksheet Note**: *"The --previous command is technically correct, but the displayed excerpt does not establish it."*
- **Corpus Chunk (`k8s-incident-003_c0004` vs `k8s-incident-003_c0009`)**: Chunk `c0004` introduces RestartCount and crash loops. The actual `--previous` command is documented in `k8s-incident-003_c0009` (*"If your container has previously crashed, you can access that container's crash log with: kubectl logs --previous"*).
- **Proposed Corrected Claim [AI Recommendation]**:
  > `"To inspect logs from a previously crashed container instance, run 'kubectl logs <pod-name> -c <container> --previous' (or omit -c if the pod has only one container)."`
- **Supporting Chunk**: Correct citation from `k8s-incident-003_c0004` to `k8s-incident-003_c0009`.

### 5. `test-dia-022` | Diagnostic
- **Question**: *What event indicates that a Kubernetes node's kubelet died and is disconnected from the network?*
- **Current Draft**: `DRAFT: Node events show the node has transitioned to NotReady status.`
- **Author Worksheet Note**: *"NotReady is a node condition, not proof that the kubelet died or the node lost network connectivity."*
- **Corpus Chunk (`k8s-incident-001_c0001`)**: Notes: *"here's what you'll see if a node is down (disconnected from the network, or kubelet dies and won't restart, etc.). Notice the events that show the node is NotReady..."*
- **Proposed Corrected Claim [AI Recommendation]**:
  > `"In kubectl describe node output, a node whose kubelet died or disconnected displays a condition/status of 'NotReady', accompanied by node-controller events indicating lost communication."`
- **Improvement**: Qualifies NotReady as the observable status/condition rather than a conclusive standalone root cause.

### 6. `test-mhp-012` | Multi-Hop
- **Question**: *Why does setting a ConfigMap to immutable reduce kube-apiserver load, and how does this affect application configuration updates?*
- **Current Draft**: `DRAFT: Marking a ConfigMap immutable reduces load by closing watches, but requires deleting and recreating the ConfigMap and recreating pods to update configuration.`
- **Author Worksheet Note**: *"The reduced watch load is supported, but recreating Pods is not universally required for every configuration update."*
- **Corpus Chunk (`k8s-config-001_c0015`)**: Mentions closing watches. It notes that once immutable, you cannot alter data; to change configuration, applications must point to a new ConfigMap.
- **Proposed Corrected Claim [AI Recommendation]**:
  > `"Marking a ConfigMap immutable reduces kube-apiserver load by closing watches; to apply future configuration changes, users must create a new ConfigMap with a distinct name and update the referencing workload specification."`
- **Improvement**: Replaces "recreating pods" with "updating the referencing workload specification / creating a newly named ConfigMap", aligning with Kubernetes immutable ConfigMap workflow.

### 7. `test-mhp-014` | Multi-Hop
- **Question**: *How does Docker Compose coordinate multiple services and volumes defined in a single file when services restart?*
- **Current Draft**: `DRAFT: Compose starts declared services on a shared network and mounts defined volumes that persist across service stop and down cycles.`
- **Author Worksheet Note**: *"The draft overstates persistence across docker compose down without distinguishing named volumes from anonymous volumes."*
- **Corpus Chunks (`docker-compose-001_c0001`, `docker-compose-001_c0007`)**:
- **Proposed Corrected Claim [AI Recommendation]**:
  > `"Docker Compose connects services defined in the same Compose file to a shared default network, and preserves named volumes across 'docker compose stop' and 'docker compose down' cycles unless explicitly removed with the -v/--volumes flag."`
- **Improvement**: Explicitly restricts persistence to **named volumes** and notes the `-v` destruction exception.

### 8. `test-mhp-016` | Multi-Hop
- **Question**: *Why must an administrator edit both the Deployment manifest and Pod template labels when narrowing a Deployment label selector?*
- **Current Draft**: `DRAFT: Because the new Deployment will not see old Pods, editing both prevents API server validation errors while orphaning the old ReplicaSet.`
- **Author Worksheet Note**: *"The question assumes an existing Deployment's immutable selector can be narrowed. The cited passage discusses creating a new Deployment."*
- **Corpus Chunk (`k8s-rollback-001_c0020`)**: Explicitly says: *"When you create a new Deployment with a narrower selector..."* because in-place selector edits are rejected.
- **Proposed Recommendation [AI Recommendation]**:
  > **Recommendation: REJECT / EXCLUDE THIS ITEM.**  
  > The primary author's observation is 100% accurate: Kubernetes Deployment `.spec.selector` is immutable after creation. One cannot "narrow" an existing Deployment's selector in-place. The question premise is flawed. Exclude this item from the answerable benchmark.

---

## 3. Decision C: Audit and Recommendations for Eight Perturbation Items

### Background & Quota Invariant
- **Preregistration Requirement**: Benchmark must contain **at least 20 unanswerable items** to support statistical analysis of unanswerable abstention and over-refusal (RQ5a/RQ5b/RQ5c).
- **Current Composition**:
  - Tier 2 Programmatic Unanswerable: **10 items** (`test-una-001` through `test-una-010`) — all confirmed unanswerable via missing flags / unspecified mechanisms.
  - Tier 1 Natural Perturbation: **10 items** (`test-una-011` through `test-una-020`).
  - In Tier 1, the primary author confirmed **2 items as genuinely unanswerable** (`test-una-014` and `test-una-018` because they introduced fictional entity `spectral-daemonset`).
  - The primary author flagged **8 items as Answerable** (`test-una-011`, `test-una-012`, `test-una-013`, `test-una-015`, `test-una-016`, `test-una-017`, `test-una-019`, `test-una-020`).
- **Quota Risk**: If these 8 items are dropped without replacement, the unanswerable pool falls from 20 to 12 ($< 20$), violating the pre-registered floor for RQ5.

### Root Cause Analysis of Perturbation Failure
The programmatic perturbation generator applied superficial framing clauses:
- *"In a hypothetical system where no documentation exists..."*
- *"...without any observable failure condition"*
- *"...in Kubernetes 1.00-alpha"*

As the primary author correctly pointed out:
1. Prefacing a factual query about Kubernetes RBAC with *"In a hypothetical system..."* does not make the Kubernetes question unanswerable; an LLM or evaluator will simply provide the standard additive RBAC answer.
2. Suffixing a question with *"...in Kubernetes 1.00-alpha"* or *"...without any observable failure condition"* does not alter the underlying invariant (e.g. selector immutability or `kube-` prefix reservation).
3. `test-una-015` was accidentally an unperturbed duplicate of `test-fac-020`.

### Proposed Replacement Unanswerable Items (Clean & Robust)

To maintain exactly **20 unanswerable items** (10 Tier 1 + 10 Tier 2), we propose replacing the 8 defective perturbations with **genuinely unanswerable DevOps queries** that introduce non-existent parameters, fictional resources, or ungrounded configuration attributes that cannot be answered from the corpus:

| Original Defective ID | Flaw | Proposed Replacement Question | Why Genuinely Unanswerable |
|---|---|---|---|
| `test-una-011` | Factual RBAC question still answerable | *"In Kubernetes RBAC, what is the default deny rule syntax for a Role targeting namespace quarantine?"* | Kubernetes RBAC has no deny rules or quarantine syntax; impossible to answer from corpus. |
| `test-una-012` | Superficial suffix | *"What kubectl command configures an automatic peer-to-peer multicast mesh between kube-public namespaces across clusters?"* | No cross-cluster P2P multicast mesh feature exists for kube-public in the corpus. |
| `test-una-013` | Superficial version suffix | *"Which flag of kubectl rollout undo forces an in-place mutation of an immutable Deployment selector without deleting the ReplicaSet?"* | Such a flag does not exist; selector mutation is architecturally impossible. |
| `test-una-015` | Accidental exact duplicate of fac-020 | *"What configuration key in docker compose.yaml sets the quantum-isolation level for an image mount?"* | `quantum-isolation` is a fictional attribute nonexistent in Docker Compose. |
| `test-una-016` | Superficial suffix | *"What controller flag in kube-controller-manager enables the auto-purge grace period for namespaces with the custom prefix kube-internal-dev?"* | Fictional controller flag and custom namespace prefix; completely ungrounded. |
| `test-una-017` | Superficial version suffix | *"In a Dockerfile, which syntax directive allows a stage to export its build cache directly into a hardware FPGA accelerator?"* | Fictional build directive with zero corpus support. |
| `test-una-019` | Factual Service port question still answerable | *"When targetPort is omitted in a Kubernetes Service, what algorithm computes the pseudo-random fallback port between 30000 and 32767?"* | targetPort defaults to `port`, not a pseudo-random algorithm. Question premise is false and unanswerable. |
| `test-una-020` | Superficial suffix | *"How can an administrator enable the bi-directional auto-sync daemon for a ConfigMap marked with immutable: true?"* | Immutable ConfigMaps cannot be auto-synced; bi-directional auto-sync daemon is fictional. |

**Recommendation**: Present these 8 replacement items to the user for explicit approval. Once approved, the candidate unanswerable pool will stand at exactly 20 rigorously unanswerable items, satisfying the pre-registered RQ5 power quota.

---

## 4. Decision D: Status of Test-Set Freeze

- **Status**: **NOT AUTHORIZED / FROZEN**.
- Gate G3 remains **OPEN and UNFROZEN**.
- No `test_set.json` has been generated or written to disk.
- All subsequent development (G4 through G8) will operate exclusively on `data/benchmark/dev_set.json` (the 12 development items) and `data/corpus_snapshot/`.

---

*Document compiled in compliance with AGENTS.md and approved study protocols.*
