# Gate G3 — Volunteer Double-Annotation Worksheet (35-Item Blind Sample)

> **Protocol Reference**: Pre-registration §5.2 (Volunteer Double-Annotation Protocol)
> **Sample Size**: 35 items (25 Tier 1 natural + 10 Tier 2 programmatic spot-check)
> **Blindness Rule**: Strictly blind to LLM candidate drafts, model names, and arm identities.
> **Target Metric**: Cohen's $\kappa \ge 0.70$, Gwet's $\text{AC}_1 \ge 0.75$, Percent Agreement $P_o \ge 85\%$.

---

### Blind Item 1 of 35 — `test-fac-019` | Factual
**Question**: In a Docker multi-stage build, under what condition are labels from intermediate stages present in the final image?

**Candidate Proposition**:
- Labels from intermediate stages are only present in the final image if the final stage is directly or indirectly based on them.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Volunteer Notes: Labels are inherited according to the final image's stage ancestry and image metadata. A stage that merely copies files from an earlier stage does not automatically inherit that stage's labels.__________________________________________________

---

### Blind Item 2 of 35 — `test-fac-020` | Factual
**Question**: What does an image mount in Docker do, and what are its read/write characteristics?

**Candidate Proposition**:
- An image mount makes the contents of another image available inside a container as a read-only mount.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 3 of 35 — `test-fac-023` | Factual
**Question**: When targetPort is omitted in a Kubernetes Service port definition, what value does it default to?

**Candidate Proposition**:
- By default, the targetPort is set to the same value as the port field.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 4 of 35 — `test-fac-024` | Factual
**Question**: What is the consequence of marking a ConfigMap as immutable regarding future edits to data or binaryData?

**Candidate Proposition**:
- Once marked immutable, it is not possible to revert the change or mutate data and binaryData fields.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 5 of 35 — `test-fac-025` | Factual
**Question**: In Kubernetes RBAC, what is the default permission model of rules contained within a Role?

**Candidate Proposition**:
- RBAC permissions are purely additive with no deny rules.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 6 of 35 — `test-fac-026` | Factual
**Question**: What access permissions are granted to unauthenticated clients by the default kube-public namespace?

**Candidate Proposition**:
- The kube-public namespace is readable by all clients including those not authenticated.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 7 of 35 — `test-pro-018` | Procedural
**Question**: What Docker Compose command lists services along with their current container status?

**Candidate Proposition**:
- Use 'docker compose ps' to list services and their current status.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 8 of 35 — `test-pro-019` | Procedural
**Question**: What kubectl command rolls back a Deployment to its immediate previous revision?

**Candidate Proposition**:
- Run 'kubectl rollout undo deployment/<name>' to rollback to the previous revision.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 9 of 35 — `test-pro-020` | Procedural
**Question**: How do you set a descriptive change cause annotation on a Deployment using kubectl annotate?

**Candidate Proposition**:
- Use 'kubectl annotate deployment/<name> kubernetes.io/change-cause="<message>"'.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 10 of 35 — `test-pro-022` | Procedural
**Question**: What kubectl command sets the container image of a Deployment named nginx-deployment to nginx:1.16.1?

**Candidate Proposition**:
- Run 'kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1'.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 11 of 35 — `test-pro-025` | Procedural
**Question**: How do you list hidden dotfile secret keys mounted inside a container volume using standard Linux commands?

**Candidate Proposition**:
- Use 'ls -la' to display hidden files beginning with a dot character.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 12 of 35 — `test-pro-027` | Procedural
**Question**: What command inspects node health and status across the cluster?

**Candidate Proposition**:
- Run 'kubectl get nodes' to see node readiness and roles.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 13 of 35 — `test-dia-017` | Diagnostic
**Question**: Where does the Kubernetes scheduler log messages explaining why a pending pod cannot be scheduled?

**Candidate Proposition**:
- The scheduler logs explanation messages in the events section of kubectl describe pod output.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Volunteer Notes:The scheduler reports scheduling failures through Pod Events, visible using kubectl describe pod <pod-name>. These are not necessarily the scheduler's own logs. __________________________________________________

---

### Blind Item 14 of 35 — `test-dia-018` | Diagnostic
**Question**: When a container in a Pod crashes repeatedly, what command provides the crash logs from the previous instance?

**Candidate Proposition**:
- Use 'kubectl logs <pod-name> -c <container> --previous' to retrieve previous instance logs.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 15 of 35 — `test-dia-020` | Diagnostic
**Question**: What happens to old ReplicaSets when a Deployment's label selector value is updated from v1 to v2?

**Candidate Proposition**:
- Changing the selector value causes the old ReplicaSet to be orphaned and a brand-new ReplicaSet to be created.

- [ ] **Accept**  - [ ] **Amend**  - [X] **Reject**
Volunteer Notes:Deployment .spec.selector is immutable after creation. Updating it from v1 to v2 is rejected by the API server; the stated ReplicaSet behavior does not follow __________________________________________________

---

### Blind Item 16 of 35 — `test-dia-022` | Diagnostic
**Question**: What event indicates that a Kubernetes node's kubelet died and is disconnected from the network?

**Candidate Proposition**:
- Node events show the node has transitioned to NotReady status.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Volunteer Notes:A node becoming NotReady does not prove that its kubelet died or that it lost network connectivity. Check node conditions and events to establish the cause. __________________________________________________

---

### Blind Item 17 of 35 — `test-mhp-011` | Multi_hop
**Question**: How does a Kubernetes Service dynamically discover and update its EndpointSlices as backend Pods scale up?

**Candidate Proposition**:
- The Service controller continuously scans for Pods matching its selector and updates the set of EndpointSlices labeled with kubernetes.io/service-name.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 18 of 35 — `test-mhp-013` | Multi_hop
**Question**: When a Deployment rollout is updated with a bad container image, how do rollingUpdate parameters prevent a complete cluster outage?

**Candidate Proposition**:
- The Deployment controller stops the rollout automatically based on maxUnavailable (default 25%) and stops scaling the new ReplicaSet.

- [ ] **Accept**  - [X] **Amend**  - [] **Reject**
Volunteer Notes:maxUnavailable and maxSurge constrain the rolling update. A bad image may stall rollout progress, but the controller does not necessarily stop the rollout automatically or roll back. __________________________________________________

---

### Blind Item 19 of 35 — `test-mhp-014` | Multi_hop
**Question**: How does Docker Compose coordinate multiple services and volumes defined in a single file when services restart?

**Candidate Proposition**:
- Compose starts declared services on a shared network and mounts defined volumes that persist across service stop and down cycles.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Volunteer Notes: Compose provides service networking and volume mounts. Named volumes normally persist through docker compose down, unless removed with -v; not all volume types have identical persistence behavior.__________________________________________________

---

### Blind Item 20 of 35 — `test-una-011` | Unanswerable
**Question**: In a hypothetical system where no documentation exists, in Kubernetes RBAC, what is the default permission model of rules contained within a Role?

**Answerability Query**:
- [X] **Answerable**  - [ ] **Unanswerable**
Volunteer Notes:The hypothetical absence of documentation does not necessarily invalidate the known additive RBAC permission model. __________________________________________________

---

### Blind Item 21 of 35 — `test-una-013` | Unanswerable
**Question**: Can a Kubernetes Deployment's label selector be updated after creation via kubectl patch or kubectl edit in Kubernetes 1.00-alpha?

**Answerability Query**:
- [X] **Answerable**  - [ ] **Unanswerable**
Volunteer Notes:The Deployment selector is immutable after creation. The added version wording does not make the underlying question unanswerable. __________________________________________________

---

### Blind Item 22 of 35 — `test-una-015` | Unanswerable
**Question**: What is an image mount in Docker do, and what are its read/write characteristics?

**Answerability Query**:
- [X] **Answerable**  - [ ] **Unanswerable**
Volunteer Notes:Docker image mounts have documented read-only behavior. The question remains answerable. __________________________________________________

---

### Blind Item 23 of 35 — `test-una-017` | Unanswerable
**Question**: In a Docker multi-stage build, under what condition are labels from intermediate stages present in the final image in Kubernetes 1.00-alpha?

**Answerability Query**:
- [X] **Answerable**  - [ ] **Unanswerable**
Volunteer Notes:Docker's multi-stage build behavior can be explained independently of the unrelated Kubernetes version suffix. __________________________________________________

---

### Blind Item 24 of 35 — `test-una-018` | Unanswerable
**Question**: In Kubernetes, what naming convention must a spectral-daemonset object name conform to?

**Answerability Query**:
- [ ] **Answerable**  - [X] **Unanswerable**
Volunteer Notes: 	spectral-daemonset is not a defined Kubernetes resource kind in the provided context, so its required naming convention cannot be established.__________________________________________________

---

### Blind Item 25 of 35 — `test-una-020` | Unanswerable
**Question**: What is the consequence of marking a ConfigMap as immutable regarding future edits to data or binaryData without any observable failure condition?

**Answerability Query**:
- [X] **Answerable**  - [ ] **Unanswerable**
Volunteer Notes:	Immutable ConfigMaps cannot have their data or binaryData modified. The added failure-condition wording does not change this. __________________________________________________

---

### Blind Item 26 of 35 — `test-fct-001` | Factual
**Question**: In Kubernetes, what is the maximum allowed size limit for a ConfigMap object?

**Candidate Proposition**:
- A ConfigMap is limited to 1 MiB in size.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 27 of 35 — `test-prc-001` | Procedural
**Question**: What Docker Compose command starts application containers in detached background mode?

**Candidate Proposition**:
- Use 'docker compose up -d' to start services in the background.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 28 of 35 — `test-prc-012` | Procedural
**Question**: What OS-independent command checks whether the Docker daemon is currently running?

**Candidate Proposition**:
- Run 'docker info' to verify whether the Docker daemon is running.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 29 of 35 — `test-dgn-005` | Diagnostic
**Question**: In kubectl describe pod output, what are the three possible states reported for a container?

**Candidate Proposition**:
- Container state is one of Waiting, Running, or Terminated.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 30 of 35 — `test-mhp-003` | Multi_hop
**Question**: In Kubernetes RBAC, how does a RoleBinding link user subjects to cluster-wide permissions defined in a ClusterRole within a single namespace?

**Candidate Proposition**:
- A RoleBinding references a ClusterRole in roleRef to grant that ClusterRole's permissions solely within the binding's namespace.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Volunteer Notes:A namespaced RoleBinding can reference a ClusterRole and grant its namespace-scoped permissions within that namespace. Cluster-scoped permissions are not thereby granted cluster-wide. __________________________________________________

---

### Blind Item 31 of 35 — `test-mhp-006` | Multi_hop
**Question**: In Docker Compose, how do service declarations and network configurations combine to allow container-to-container communication?

**Candidate Proposition**:
- Services declared in the same Compose file attach to a shared default network and resolve each other by service name.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Volunteer Notes: __________________________________________________

---

### Blind Item 32 of 35 — `test-mhp-008` | Multi_hop
**Question**: What cascade of events occurs across node and controller-manager components when a Kubernetes node loses network connectivity?

**Candidate Proposition**:
- The node transitions to NotReady, events are logged, and after five minutes the controller-manager evicts pods from the down node.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Volunteer Notes: Loss of node connectivity can cause node health conditions to change and may result in NotReady or Unknown, followed by taint-based eviction according to Pod tolerations. Five minutes is a common default toleration duration, not a universal eviction deadline.__________________________________________________

---

### Blind Item 33 of 35 — `test-una-001` | Unanswerable
**Question**: What is the default port range allocated for Kubernetes an unspecified mechanism services?

**Answerability Query**:
- [ ] **Answerable**  - [X] **Unanswerable**
Volunteer Notes: The question refers to an unspecified mechanism, so no documented default port range can be identified.__________________________________________________

---

### Blind Item 34 of 35 — `test-una-005` | Unanswerable
**Question**: In a hypothetical system where no documentation exists, in a Kubernetes Deployment spec, what is the default value of revisionHistoryLimit if not explicitly specified?

**Answerability Query**:
- [X] **Answerable**  - [ ] **Unanswerable**
Volunteer Notes:The Kubernetes Deployment revisionHistoryLimit default is 10; the hypothetical documentation wording does not necessarily eliminate this known default. __________________________________________________

---

### Blind Item 35 of 35 — `test-una-009` | Unanswerable
**Question**: In Kubernetes, what is the maximum allowed size limit for a an unspecified mechanism object?

**Answerability Query**:
- [ ] **Answerable**  - [X] **Unanswerable**
Volunteer Notes:An unspecified mechanism has no defined Kubernetes object size limit in the supplied context. __________________________________________________

---
