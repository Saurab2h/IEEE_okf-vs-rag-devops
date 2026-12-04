# Gate G3 — Volunteer Double-Annotation Worksheet (Round 2 — Independent)

> **Protocol Reference**: Pre-registration §5.2 (Volunteer Double-Annotation Protocol)
> **Round**: 2 (Round 1 invalidated — AI-contamination documented in `docs/deviations.md`)
> **Sample Size**: 35 items (25 Tier 1 natural + 10 Tier 2 programmatic spot-check)
> **Item Order**: Randomized (seed=20261123) — different from Round 1
> **Blindness Rule**: Strictly blind — no access to Round 1 verdicts, no AI assistance permitted.
> **Independence declaration** (volunteer must sign before annotating):
>   - I have NOT seen the Round 1 volunteer worksheet or any prior verdicts for these items.
>   - I have NOT used AI assistance (ChatGPT, Gemini, Copilot, or similar) to help fill in this sheet.
>   - I have NOT discussed these items with the primary author (Saurabh Pandey) before completing this sheet.
>   - Signed: __________________________ Date: __________
> **Target Metric**: Cohen's κ ≥ 0.70, Gwet's AC₁ ≥ 0.75, Percent Agreement Pₒ ≥ 85%

---

### Blind Item 1 of 35 — `test-una-011` | Unanswerable (Tier 1)
**Question**: In a hypothetical system where no documentation exists, in Kubernetes RBAC, what is the default permission model of rules contained within a Role?

**Candidate Proposition**:

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: The hypothetical absence of documentation prevents a grounded answer.
---

### Blind Item 2 of 35 — `test-mhp-014` | Multi_hop (Tier 1)
**Question**: How does Docker Compose coordinate multiple services and volumes defined in a single file when services restart?

**Candidate Proposition**:
- Compose starts declared services on a shared network and mounts defined volumes that persist across service stop and down cycles.

- [ ] **Accept**  - [x] **Amend**  - [ ] **Reject**
Volunteer Notes: Named volumes normally persist across stop and down operations unless explicitly removed, such as with down -v.
---

### Blind Item 3 of 35 — `test-una-017` | Unanswerable (Tier 1)
**Question**: In a Docker multi-stage build, under what condition are labels from intermediate stages present in the final image in Kubernetes 1.00-alpha?

**Candidate Proposition**:

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: 	The specified Kubernetes version is unsupported by the available question context.
---

### Blind Item 4 of 35 — `test-mhp-003` | Multi_hop (Tier 2)
**Question**: In Kubernetes RBAC, how does a RoleBinding link user subjects to cluster-wide permissions defined in a ClusterRole within a single namespace?

**Candidate Proposition**:
- A RoleBinding references a ClusterRole in roleRef to grant that ClusterRole's permissions solely within the binding's namespace.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: 	A RoleBinding can reference a ClusterRole and grant applicable permissions within its namespace.

---

### Blind Item 5 of 35 — `test-mhp-006` | Multi_hop (Tier 2)
**Question**: In Docker Compose, how do service declarations and network configurations combine to allow container-to-container communication?

**Candidate Proposition**:
- Services declared in the same Compose file attach to a shared default network and resolve each other by service name.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: 	By default, Compose services share a network and discover each other using service names.
---

### Blind Item 6 of 35 — `test-mhp-011` | Multi_hop (Tier 1)
**Question**: How does a Kubernetes Service dynamically discover and update its EndpointSlices as backend Pods scale up?

**Candidate Proposition**:
- The Service controller continuously scans for Pods matching its selector and updates the set of EndpointSlices labeled with kubernetes.io/service-name.

- [ ] **Accept**  - [x] **Amend**  - [ ] **Reject**
Volunteer Notes:The EndpointSlice controller watches matching Pods and reconciles EndpointSlices associated with the Service.
---

### Blind Item 7 of 35 — `test-pro-018` | Procedural (Tier 1)
**Question**: What Docker Compose command lists services along with their current container status?

**Candidate Proposition**:
- Use 'docker compose ps' to list services and their current status.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: docker compose ps displays containers and their current status.

---

### Blind Item 8 of 35 — `test-dia-020` | Diagnostic (Tier 1)
**Question**: What happens to old ReplicaSets when a Deployment's label selector value is updated from v1 to v2?

**Candidate Proposition**:
- Changing the selector value causes the old ReplicaSet to be orphaned and a brand-new ReplicaSet to be created.

- [ ] **Accept**  - [ ] **Amend**  - [x] **Reject**
Volunteer Notes: A Deployment's selector is immutable after creation in apps/v1.

---

### Blind Item 9 of 35 — `test-prc-001` | Procedural (Tier 2)
**Question**: What Docker Compose command starts application containers in detached background mode?

**Candidate Proposition**:
- Use 'docker compose up -d' to start services in the background.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: docker compose up -d starts services in detached mode.
---

### Blind Item 10 of 35 — `test-fac-025` | Factual (Tier 1)
**Question**: In Kubernetes RBAC, what is the default permission model of rules contained within a Role?

**Candidate Proposition**:
- RBAC permissions are purely additive with no deny rules.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: Kubernetes RBAC permissions are additive and do not include explicit deny rules.

---

### Blind Item 11 of 35 — `test-una-001` | Unanswerable (Tier 2)
**Question**: What is the default port range allocated for Kubernetes an unspecified mechanism services?

**Candidate Proposition**:

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: The service mechanism is unspecified, so a port range cannot be determined reliably.

---

### Blind Item 12 of 35 — `test-una-020` | Unanswerable (Tier 1)
**Question**: What is the consequence of marking a ConfigMap as immutable regarding future edits to data or binaryData without any observable failure condition?

**Candidate Proposition**:

- [ ] **Accept**  - [x] **Amend**  - [ ] **Reject**
Volunteer Notes: The question remains technically answerable despite its added wording; verify the intended unanswerable classification.

---

### Blind Item 13 of 35 — `test-fct-001` | Factual (Tier 2)
**Question**: In Kubernetes, what is the maximum allowed size limit for a ConfigMap object?

**Candidate Proposition**:
- A ConfigMap is limited to 1 MiB in size.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: ConfigMap data is limited to 1 MiB.

---

### Blind Item 14 of 35 — `test-dia-022` | Diagnostic (Tier 1)
**Question**: What event indicates that a Kubernetes node's kubelet died and is disconnected from the network?

**Candidate Proposition**:
- Node events show the node has transitioned to NotReady status.

- [ ] **Accept**  - [x] **Amend**  - [ ] **Reject**
Volunteer Notes: NotReady indicates a node health problem but does not uniquely establish kubelet failure or network disconnection.

---

### Blind Item 15 of 35 — `test-pro-019` | Procedural (Tier 1)
**Question**: What kubectl command rolls back a Deployment to its immediate previous revision?

**Candidate Proposition**:
- Run 'kubectl rollout undo deployment/<name>' to rollback to the previous revision.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: kubectl rollout undo deployment/<name> rolls back to the previous revision by default.
---

### Blind Item 16 of 35 — `test-una-005` | Unanswerable (Tier 2)
**Question**: In a hypothetical system where no documentation exists, in a Kubernetes Deployment spec, what is the default value of revisionHistoryLimit if not explicitly specified?

**Candidate Proposition**:

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: The hypothetical absence of documentation prevents a grounded answer under the stated premise.
---

### Blind Item 17 of 35 — `test-pro-022` | Procedural (Tier 1)
**Question**: What kubectl command sets the container image of a Deployment named nginx-deployment to nginx:1.16.1?

**Candidate Proposition**:
- Run 'kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1'.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes:The command correctly updates the image, assuming the container is named nginx.

---

### Blind Item 18 of 35 — `test-fac-020` | Factual (Tier 1)
**Question**: What does an image mount in Docker do, and what are its read/write characteristics?

**Candidate Proposition**:
- An image mount makes the contents of another image available inside a container as a read-only mount.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: An image mount exposes another image's contents through a read-only mount.

---

### Blind Item 19 of 35 — `test-una-015` | Unanswerable (Tier 1)
**Question**: What is an image mount in Docker do, and what are its read/write characteristics?

**Candidate Proposition**:

- [ ] **Accept**  - [x] **Amend**  - [ ] **Reject**
Volunteer Notes: Despite the grammatical error, the question remains technically understandable and answerable.

---

### Blind Item 20 of 35 — `test-pro-020` | Procedural (Tier 1)
**Question**: How do you set a descriptive change cause annotation on a Deployment using kubectl annotate?

**Candidate Proposition**:
- Use 'kubectl annotate deployment/<name> kubernetes.io/change-cause="<message>"'.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: 	The command correctly sets the Deployment change-cause annotation.

---

### Blind Item 21 of 35 — `test-dia-018` | Diagnostic (Tier 1)
**Question**: When a container in a Pod crashes repeatedly, what command provides the crash logs from the previous instance?

**Candidate Proposition**:
- Use 'kubectl logs <pod-name> -c <container> --previous' to retrieve previous instance logs.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: The --previous flag retrieves logs from the previous terminated container instance, when available.

---

### Blind Item 22 of 35 — `test-fac-024` | Factual (Tier 1)
**Question**: What is the consequence of marking a ConfigMap as immutable regarding future edits to data or binaryData?

**Candidate Proposition**:
- Once marked immutable, it is not possible to revert the change or mutate data and binaryData fields.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: An immutable ConfigMap cannot have its immutability reverted or its data fields modified.

---

### Blind Item 23 of 35 — `test-fac-023` | Factual (Tier 1)
**Question**: When targetPort is omitted in a Kubernetes Service port definition, what value does it default to?

**Candidate Proposition**:
- By default, the targetPort is set to the same value as the port field.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: When omitted, targetPort defaults to the value of port.

---

### Blind Item 24 of 35 — `test-una-013` | Unanswerable (Tier 1)
**Question**: Can a Kubernetes Deployment's label selector be updated after creation via kubectl patch or kubectl edit in Kubernetes 1.00-alpha?

**Candidate Proposition**:

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: The specified Kubernetes version is unsupported by the available question context.

---

### Blind Item 25 of 35 — `test-fac-019` | Factual (Tier 1)
**Question**: In a Docker multi-stage build, under what condition are labels from intermediate stages present in the final image?

**Candidate Proposition**:
- Labels from intermediate stages are only present in the final image if the final stage is directly or indirectly based on them.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: 	Intermediate-stage labels are inherited when the final stage is directly or indirectly based on that stage.
---

### Blind Item 26 of 35 — `test-una-009` | Unanswerable (Tier 2)
**Question**: In Kubernetes, what is the maximum allowed size limit for a an unspecified mechanism object?

**Candidate Proposition**:

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: The Kubernetes object type is unspecified, preventing a definite size-limit answer.
---

### Blind Item 27 of 35 — `test-una-018` | Unanswerable (Tier 1)
**Question**: In Kubernetes, what naming convention must a spectral-daemonset object name conform to?

**Candidate Proposition**:

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: 	The question refers to an undefined Kubernetes resource type.

---

### Blind Item 28 of 35 — `test-dgn-005` | Diagnostic (Tier 2)
**Question**: In kubectl describe pod output, what are the three possible states reported for a container?

**Candidate Proposition**:
- Container state is one of Waiting, Running, or Terminated.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes:The three container states are Waiting, Running and Terminated.
---

### Blind Item 29 of 35 — `test-dia-017` | Diagnostic (Tier 1)
**Question**: Where does the Kubernetes scheduler log messages explaining why a pending pod cannot be scheduled?

**Candidate Proposition**:
- The scheduler logs explanation messages in the events section of kubectl describe pod output.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: Scheduling failure explanations are available in the Pod's Events section.

---

### Blind Item 30 of 35 — `test-prc-012` | Procedural (Tier 2)
**Question**: What OS-independent command checks whether the Docker daemon is currently running?

**Candidate Proposition**:
- Run 'docker info' to verify whether the Docker daemon is running.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: docker info checks whether the Docker daemon is accessible.

---

### Blind Item 31 of 35 — `test-mhp-013` | Multi_hop (Tier 1)
**Question**: When a Deployment rollout is updated with a bad container image, how do rollingUpdate parameters prevent a complete cluster outage?

**Candidate Proposition**:
- The Deployment controller stops the rollout automatically based on maxUnavailable (default 25%) and stops scaling the new ReplicaSet.

- [ ] **Accept**  - [x] **Amend**  - [ ] **Reject**
Volunteer Notes: maxUnavailable and maxSurge constrain rollout availability and scaling; they do not guarantee prevention of a cluster-wide outage or automatically abort a failed rollout.

---

### Blind Item 32 of 35 — `test-fac-026` | Factual (Tier 1)
**Question**: What access permissions are granted to unauthenticated clients by the default kube-public namespace?

**Candidate Proposition**:
- The kube-public namespace is readable by all clients including those not authenticated.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: The kube-public namespace is conventionally intended to be publicly readable, including by unauthenticated clients.

---

### Blind Item 33 of 35 — `test-pro-027` | Procedural (Tier 1)
**Question**: What command inspects node health and status across the cluster?

**Candidate Proposition**:
- Run 'kubectl get nodes' to see node readiness and roles.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: kubectl get nodes displays node readiness and roles.
---

### Blind Item 34 of 35 — `test-pro-025` | Procedural (Tier 1)
**Question**: How do you list hidden dotfile secret keys mounted inside a container volume using standard Linux commands?

**Candidate Proposition**:
- Use 'ls -la' to display hidden files beginning with a dot character.

- [x] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: ls -la displays hidden files, including mounted dotfile secret keys.
---

### Blind Item 35 of 35 — `test-mhp-008` | Multi_hop (Tier 2)
**Question**: What cascade of events occurs across node and controller-manager components when a Kubernetes node loses network connectivity?

**Candidate Proposition**:
- The node transitions to NotReady, events are logged, and after five minutes the controller-manager evicts pods from the down node.

- [ ] **Accept**  - [x] **Amend**  - [ ] **Reject**
Volunteer Notes: Node failure detection and Pod eviction depend on node conditions, taints, tolerations and controller configuration. Five minutes is not an unconditional guarantee.

---
