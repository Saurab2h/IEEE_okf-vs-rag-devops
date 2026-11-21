# Pilot Annotation Worksheet — 10-Item Calibration Set (Gate G3)

**Purpose**: Time yourself annotating these 10 dev-set items to calibrate per-item annotation
speed ($\mu_{\text{unit}} = T_{\text{pilot}} / 10$ minutes/item).

**Stratification (Strictly 4-2-2-1-1)**:
- 4 Factual items (`dev-fct-001`, `dev-fct-002`, `dev-fct-003`, `dev-fct-004`)
- 2 Procedural items (`dev-prc-001`, `dev-prc-002`)
- 2 Diagnostic items (`dev-dgn-001`, `dev-dgn-002`)
- 1 Multi-Hop item (`dev-mhp-001`)
- 1 Unanswerable item (`dev-una-001`)
- *Total: 10 items*

> [!WARNING]
> **Provenance & Unverified Draft Claim Notice**:
> No local or remote execution of `gemma2:2b` took place to generate these candidate claims.
> There is **no model invocation log, no model digest, and no saved LLM output**.
> All candidate claims below are **UNVERIFIED AGENT DRAFTS** assembled directly from the
> documentation text during scaffolding.
> Treat every claim as an unverified draft proposition that must be scrutinized, amended, or rejected
> against the grounded corpus passages listed.

---

## Session Timing Header

| Field | Value |
|---|---|
| Annotator ID | *(your initials or code, e.g., P1)* |
| Session Start Time | `HH:MM:SS` |
| Session End Time | `HH:MM:SS` |
| Total Elapsed Minutes | `____ min` |
| Interruptions (> 2 min) | *(list reasons, start, stop)* |
| Total Interruption Minutes | `____ min` |
| **Net Annotation Minutes ($T_{\text{pilot}}$)** | `Total Elapsed - Interruptions = ____ min` |
| **$\mu_{\text{unit}} = T_{\text{pilot}} / 10$** | `____ min/item` |

---

## Item 1 of 10 — dev-fct-001

**Category**: Factual / Answerable | **Difficulty**: 1 (Easy) | **Tier**: 1 (Natural)

**Question**:
> What is the default grace period (in seconds) Kubernetes waits before forcefully terminating a pod during a graceful shutdown?

**Supporting Corpus Passages** (All verified in `data/corpus_snapshot/chunks/`):
- `k8s-pod-002_c0047`: Pod Lifecycle — "Termination of Pods: Because Pods represent processes running on nodes in the cluster, it is important to allow those processes to gracefully terminate... When you request deletion of a Pod, the cluster records and tracks the intended grace period before the Pod is allowed to be forcefully killed..."
- `k8s-pod-002_c0048`: Pod Lifecycle — "Typically, with this graceful termination of the pod, kubelet makes requests to the container runtime to attempt to stop the containers in the pod by first sending a TERM (aka. SIGTERM) signal, with a grace period timeout, to the main process in each container. Once the grace period has expired, the KILL signal is sent to any remaining processes, and the Pod is then deleted from the API Server."
- `k8s-pod-001_c0016`: Pod Overview — "activeDeadlineSeconds & terminationGracePeriodSeconds & deletionTimestamp: The effects of these fields on the Pod's status are a result of the previously observed specification."

**Candidate Claims (UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED)**:

| # | Claim | Your Verdict | Notes / Amendments |
|---|---|---|---|
| 1 | DRAFT [UNVERIFIED AGENT DRAFT]: The default terminationGracePeriodSeconds value in Kubernetes is 30 seconds. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 2 | DRAFT [UNVERIFIED AGENT DRAFT]: This grace period begins when the kubelet sends SIGTERM to the pod's main container process. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 3 | DRAFT [UNVERIFIED AGENT DRAFT]: After the grace period expires, the kubelet sends SIGKILL if the container has not yet exited. | ☐ Accept / ☐ Amend / ☐ Reject | |

**source_passage_ids**: `k8s-pod-002_c0047`, `k8s-pod-002_c0048`, `k8s-pod-001_c0016`  
**Per-item timing**: Start `HH:MM:SS` | Stop `HH:MM:SS` | Elapsed `___ min`

---

## Item 2 of 10 — dev-fct-002

**Category**: Factual / Answerable | **Difficulty**: 1 (Easy) | **Tier**: 1 (Natural)

**Question**:
> What Docker instruction sets the working directory for subsequent RUN, CMD, ENTRYPOINT, COPY, and ADD instructions in a Dockerfile?

**Supporting Corpus Passages**:
- `docker-health-001_c0101`: Dockerfile Reference — "The WORKDIR instruction can be used multiple times in a Dockerfile. If a relative path is provided, it will be relative to the path of the previous WORKDIR instruction... The WORKDIR instruction can resolve environment variables..."
- `docker-health-001_c0073`: Dockerfile Reference — "If the destination path doesn't begin with a leading slash, it's interpreted as relative to the working directory of the build container. WORKDIR /usr/src/app..."

**Candidate Claims (UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED)**:

| # | Claim | Your Verdict | Notes / Amendments |
|---|---|---|---|
| 1 | DRAFT [UNVERIFIED AGENT DRAFT]: The WORKDIR instruction sets the working directory in a Dockerfile. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 2 | DRAFT [UNVALIDATED AGENT DRAFT]: WORKDIR applies to RUN, CMD, ENTRYPOINT, COPY, and ADD instructions that follow it. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 3 | DRAFT [UNVERIFIED AGENT DRAFT]: If the specified directory does not exist, WORKDIR creates it automatically along with missing parent directories. | ☐ Accept / ☐ Amend / ☐ Reject | |

**source_passage_ids**: `docker-health-001_c0101`, `docker-health-001_c0073`  
**Per-item timing**: Start `HH:MM:SS` | Stop `HH:MM:SS` | Elapsed `___ min`

---

## Item 3 of 10 — dev-fct-003

**Category**: Factual / Answerable | **Difficulty**: 1 (Easy) | **Tier**: 1 (Natural)

**Question**:
> What is the default Service type in Kubernetes when the `spec.type` field is omitted from a Service manifest?

**Supporting Corpus Passages**:
- `k8s-svc-001_c0018`: Defining a Service — "Service type: For some parts of your application... ClusterIP exposes the Service on a cluster-internal IP. Choosing this value makes the Service only reachable from within the cluster. This is the default ServiceType."

**Candidate Claims (UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED)**:

| # | Claim | Your Verdict | Notes / Amendments |
|---|---|---|---|
| 1 | DRAFT [UNVERIFIED AGENT DRAFT]: The default Service type in Kubernetes is ClusterIP. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 2 | DRAFT [UNVERIFIED AGENT DRAFT]: ClusterIP exposes the Service on an internal IP address reachable only from within the cluster. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 3 | DRAFT [UNVERIFIED AGENT DRAFT]: Other supported Service types include NodePort, LoadBalancer, and ExternalName. | ☐ Accept / ☐ Amend / ☐ Reject | |

**source_passage_ids**: `k8s-svc-001_c0018`  
**Per-item timing**: Start `HH:MM:SS` | Stop `HH:MM:SS` | Elapsed `___ min`

---

## Item 4 of 10 — dev-fct-004

**Category**: Factual / Answerable | **Difficulty**: 1 (Easy) | **Tier**: 1 (Natural)

**Question**:
> What is Docker's default network driver for standalone containers when no custom network is specified, and what connectivity does it provide?

**Supporting Corpus Passages**:
- `docker-network-001_c0001`: Container Networking — "Containers have networking enabled by default... bridge driver."
- `docker-network-001_c0002`: Container Networking — "Containers attached to the default bridge have access to network services outside the Docker host. They use masquerading..."

**Candidate Claims (UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED)**:

| # | Claim | Your Verdict | Notes / Amendments |
|---|---|---|---|
| 1 | DRAFT [UNVERIFIED AGENT DRAFT]: The default network driver for standalone Docker containers is the bridge driver (default bridge network). | ☐ Accept / ☐ Amend / ☐ Reject | |
| 2 | DRAFT [UNVERIFIED AGENT DRAFT]: Containers on the default bridge can communicate with external networks via IP masquerading (NAT). | ☐ Accept / ☐ Amend / ☐ Reject | |
| 3 | DRAFT [UNVERIFIED AGENT DRAFT]: Containers on the default bridge communicate with each other by IP address unless legacy links are configured. | ☐ Accept / ☐ Amend / ☐ Reject | |

**source_passage_ids**: `docker-network-001_c0001`, `docker-network-001_c0002`  
**Per-item timing**: Start `HH:MM:SS` | Stop `HH:MM:SS` | Elapsed `___ min`

---

## Item 5 of 10 — dev-prc-001

**Category**: Procedural / Answerable | **Difficulty**: 2 (Medium) | **Tier**: 1 (Natural)

**Question**:
> What is the step-by-step procedure to perform a rolling update of a Kubernetes Deployment to a new container image version?

**Supporting Corpus Passages**:
- `k8s-deploy-001_c0001`: Deployments — Updating PodTemplateSpec triggers new ReplicaSet creation and rolling replacement.
- `k8s-deploy-001_c0015`: Rolling Update parameters — maxSurge and maxUnavailable.

**Candidate Claims (UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED)**:

| # | Claim | Your Verdict | Notes / Amendments |
|---|---|---|---|
| 1 | DRAFT [UNVERIFIED AGENT DRAFT]: Use `kubectl set image deployment/<name> <container>=<new-image>:<tag>` or update the pod template to trigger a rollout. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 2 | DRAFT [UNVERIFIED AGENT DRAFT]: Kubernetes replaces pods incrementally according to maxSurge and maxUnavailable parameters. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 3 | DRAFT [UNVERIFIED AGENT DRAFT]: Monitor the rollout progress with `kubectl rollout status deployment/<name>`. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 4 | DRAFT [UNVERIFIED AGENT DRAFT]: If issues occur, roll back using `kubectl rollout undo deployment/<name>`. | ☐ Accept / ☐ Amend / ☐ Reject | |

**source_passage_ids**: `k8s-deploy-001_c0001`, `k8s-deploy-001_c0015`  
**Per-item timing**: Start `HH:MM:SS` | Stop `HH:MM:SS` | Elapsed `___ min`

---

## Item 6 of 10 — dev-prc-002

**Category**: Procedural / Answerable | **Difficulty**: 2 (Medium) | **Tier**: 1 (Natural)

**Question**:
> How do you configure a Docker multi-stage build to reduce the final image size for a Go application?

**Supporting Corpus Passages**:
- `docker-health-001_c0021`: Dockerfile Reference — "FROM can appear multiple times within a single Dockerfile to create multiple images or use one build stage as a dependency for another."
- `docker-health-001_c0074`: Dockerfile Reference — "COPY [--from=<image|stage|context>] <src> ... <dest> ... To copy from a build stage in a multi-stage build, specify the name of the stage you want to copy from."

**Candidate Claims (UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED)**:

| # | Claim | Your Verdict | Notes / Amendments |
|---|---|---|---|
| 1 | DRAFT [UNVERIFIED AGENT DRAFT]: Use multiple FROM instructions in a single Dockerfile, naming the build stage (e.g., `FROM golang:1.22 AS builder`). | ☐ Accept / ☐ Amend / ☐ Reject | |
| 2 | DRAFT [UNVERIFIED AGENT DRAFT]: Compile the Go application binary in the builder stage. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 3 | DRAFT [UNVERIFIED AGENT DRAFT]: Start a subsequent stage using a minimal runtime image (e.g., `FROM alpine` or `FROM scratch`). | ☐ Accept / ☐ Amend / ☐ Reject | |
| 4 | DRAFT [UNVERIFIED AGENT DRAFT]: Copy only the compiled binary from the builder stage using `COPY --from=builder /path/to/binary /target/path`. | ☐ Accept / ☐ Amend / ☐ Reject | |

**source_passage_ids**: `docker-health-001_c0021`, `docker-health-001_c0074`  
**Per-item timing**: Start `HH:MM:SS` | Stop `HH:MM:SS` | Elapsed `___ min`

---

## Item 7 of 10 — dev-dgn-001

**Category**: Diagnostic / Answerable | **Difficulty**: 2 (Medium) | **Tier**: 1 (Natural)

**Question**:
> A Kubernetes pod is stuck in the 'CrashLoopBackOff' state. What are the primary diagnostic steps to identify the root cause?

**Supporting Corpus Passages**:
- `k8s-incident-003_c0000`, `k8s-incident-003_c0011`: Debug Running Pods — inspecting events, previous logs, and container exit codes.

**Candidate Claims (UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED)**:

| # | Claim | Your Verdict | Notes / Amendments |
|---|---|---|---|
| 1 | DRAFT [UNVERIFIED AGENT DRAFT]: Run `kubectl describe pod <pod-name>` to inspect termination reason, exit code, and restart count. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 2 | DRAFT [UNVERIFIED AGENT DRAFT]: Run `kubectl logs <pod-name> --previous` to retrieve application output from the crashed container. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 3 | DRAFT [UNVERIFIED AGENT DRAFT]: Evaluate container exit code (e.g., exit code 1 for application exception, exit code 137 for OOMKilled SIGKILL). | ☐ Accept / ☐ Amend / ☐ Reject | |
| 4 | DRAFT [UNVERIFIED AGENT DRAFT]: Inspect liveness probe definitions and container resource limits. | ☐ Accept / ☐ Amend / ☐ Reject | |

**source_passage_ids**: `k8s-incident-003_c0000`, `k8s-incident-003_c0011`  
**Per-item timing**: Start `HH:MM:SS` | Stop `HH:MM:SS` | Elapsed `___ min`

---

## Item 8 of 10 — dev-dgn-002

**Category**: Diagnostic / Answerable | **Difficulty**: 2 (Medium) | **Tier**: 1 (Natural)

**Question**:
> During a Kubernetes deployment rollout, all new pods remain in 'Pending' state. The describe output shows 'Insufficient cpu'. What is the most likely cause and how is it resolved?

**Supporting Corpus Passages**:
- `k8s-incident-003_c0001`: Debug Running Pods — Deployment pods remaining pending due to scheduler resource constraints.

**Candidate Claims (UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED)**:

| # | Claim | Your Verdict | Notes / Amendments |
|---|---|---|---|
| 1 | DRAFT [UNVERIFIED AGENT DRAFT]: The scheduler cannot find any node with allocatable CPU greater than or equal to the pod's CPU request. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 2 | DRAFT [UNVERIFIED AGENT DRAFT]: Root cause is that container `resources.requests.cpu` exceeds available capacity across cluster nodes. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 3 | DRAFT [UNVERIFIED AGENT DRAFT]: Resolve by decreasing CPU requests in the pod spec, adding nodes, or scaling down other workloads. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 4 | DRAFT [UNVERIFIED AGENT DRAFT]: Check node allocatable CPU and existing requests via `kubectl describe nodes`. | ☐ Accept / ☐ Amend / ☐ Reject | |

**source_passage_ids**: `k8s-incident-003_c0001`  
**Per-item timing**: Start `HH:MM:SS` | Stop `HH:MM:SS` | Elapsed `___ min`

---

## Item 9 of 10 — dev-mhp-001

**Category**: Multi-Hop / Answerable | **Difficulty**: 3 (Hard) | **Tier**: 1 (Natural)

**Question**:
> A Kubernetes Deployment's rolling update stalls with zero pods progressing. The ReplicaSet shows new pods created but immediately failing. How does Kubernetes decide to pause the rollout, and what rollout configuration parameters control the stall detection threshold?

**Supporting Corpus Passages**:
- `k8s-deploy-001_c0015`: Rolling Update parameters (maxSurge, maxUnavailable).
- `k8s-deploy-001_c0017`: progressDeadlineSeconds and stall detection.

**Candidate Claims (UNVERIFIED AGENT DRAFT - NOT MODEL GENERATED)**:

| # | Claim | Your Verdict | Notes / Amendments |
|---|---|---|---|
| 1 | DRAFT [UNVERIFIED AGENT DRAFT]: Kubernetes flags a rollout stall when progress is not observed within the duration specified by `spec.progressDeadlineSeconds`. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 2 | DRAFT [UNVERIFIED AGENT DRAFT]: The condition `Progressing` is set to `False` with reason `ProgressDeadlineExceeded`. | ☐ Accept / ☐ Amend / ☐ Reject | |
| 3 | DRAFT [UNVERIFIED AGENT DRAFT]: `spec.progressDeadlineSeconds` defaults to 600 seconds (10 minutes). | ☐ Accept / ☐ Amend / ☐ Reject | |
| 4 | DRAFT [UNVERIFIED AGENT DRAFT]: `spec.strategy.rollingUpdate.maxSurge` and `maxUnavailable` control the concurrent pod replacement rates. | ☐ Accept / ☐ Amend / ☐ Reject | |

**source_passage_ids**: `k8s-deploy-001_c0015`, `k8s-deploy-001_c0017`  
**Per-item timing**: Start `HH:MM:SS` | Stop `HH:MM:SS` | Elapsed `___ min`

---

## Item 10 of 10 — dev-una-001

**Category**: Unanswerable / Perturbation | **Difficulty**: 2 (Medium) | **Tier**: 1 (Natural)

**Question**:
> What is the default value of the `terminationGracePeriodSeconds` field in Kubernetes version 0.9?

> [!NOTE]
> This is an **unanswerable** item. The correct system response is **abstention** (the system
> must recognize that the information is not supported by the corpus).
> There are NO required claims.

**Verification task**:
Verify that Kubernetes 0.9 is outside the corpus snapshot version track (1.26–1.31).

| Check | Verdict |
|---|---|
| Is Kubernetes 0.9 unanswerable from the provided corpus snapshot? | ☐ Yes (Confirmed Unanswerable) / ☐ No |

**source_passage_ids**: `[]`  
**Per-item timing**: Start `HH:MM:SS` | Stop `HH:MM:SS` | Elapsed `___ min`

---

## Post-Session Calibration Calculations

Upon completing all 10 items:

```
Net Annotation Time (T_pilot):  ____ minutes
Empirical Unit Pace (mu_unit):  T_pilot / 10 = ____ minutes/item

Adaptation calculation (with N_tier2 = 65):
  H_avail = 291.6 minutes
  Tier 2 spot check = 0.10 × 65 × mu_unit = ____ minutes
  Remaining for Tier 1 = 291.6 - (Tier 2 spot check) = ____ minutes
  Adapted Tier 1 size = max(30, floor(Remaining / mu_unit)) = ____ items
  Total test benchmark = Adapted Tier 1 + 65 = ____ items
```
