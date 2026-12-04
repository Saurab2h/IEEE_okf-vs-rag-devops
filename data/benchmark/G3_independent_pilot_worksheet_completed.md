# Gate G3 — Completed Independent Human Annotation Timing Record

> **Execution Date**: 2026-11-22
> **Status**: COMPLETED & AUDITED
> **Start Time**: `2026-11-22T07:51:25.533965+00:00`
> **Stop Time**: `2026-11-22T07:52:33.917554+00:00`
> **Gross Duration**: 1.14 min
> **Interruption Time**: 0.0 min
> **Net Annotation Time ($T_{\text{pilot}}$)**: **1.14 min**
> **Mean Time per Item ($\mu$)**: **0.114 min/item**
> **Adapted Tier 1 Proposal**: **2551 items** (Nominal 40–50 range: False)

## Summary of Verdicts

- **Accept**: 26
- **Amend**: 0
- **Reject**: 0

---

## Recorded Decisions per Item

### dev3-fct-001 (FACTUAL)

**Question**: In Kubernetes, what are the effects of marking a ConfigMap as immutable by setting immutable: true, and how does it affect kube-apiserver performance and updates?

**Claims Decisions:**

- **dev3-fct-001-c1**: `accept`
- **dev3-fct-001-c2**: `accept`
- **dev3-fct-001-c3**: `accept`

### dev3-fct-002 (FACTUAL)

**Question**: In Kubernetes HorizontalPodAutoscaler, how does the control plane evaluate scaling decisions when the metric ratio is close to 1.0, and what is the default tolerance?

**Claims Decisions:**

- **dev3-fct-002-c1**: `accept`
- **dev3-fct-002-c2**: `accept`
- **dev3-fct-002-c3**: `accept`

### dev3-fct-003 (FACTUAL)

**Question**: What permissions are granted by the default cluster-admin and admin ClusterRoles in Kubernetes when bound in a namespace or across a cluster?

**Claims Decisions:**

- **dev3-fct-003-c1**: `accept`
- **dev3-fct-003-c2**: `accept`
- **dev3-fct-003-c3**: `accept`

### dev3-fct-004 (FACTUAL)

**Question**: In Kubernetes, what are the specific purposes of the kube-public and kube-system namespaces, and why should users avoid the kube- prefix for new namespaces?

**Claims Decisions:**

- **dev3-fct-004-c1**: `accept`
- **dev3-fct-004-c2**: `accept`
- **dev3-fct-004-c3**: `accept`

### dev3-prc-001 (PROCEDURAL)

**Question**: What kubectl commands grant permissions in the admin ClusterRole to user bob within namespace acme, and grant cluster-admin across the entire cluster to user root?

**Claims Decisions:**

- **dev3-prc-001-c1**: `accept`
- **dev3-prc-001-c2**: `accept`

### dev3-prc-002 (PROCEDURAL)

**Question**: In Docker Compose, what commands start services, stop and remove running services, view log output, and list services with current status?

**Claims Decisions:**

- **dev3-prc-002-c1**: `accept`
- **dev3-prc-002-c2**: `accept`
- **dev3-prc-002-c3**: `accept`

### dev3-dgn-001 (DIAGNOSTIC)

**Question**: When troubleshooting cluster issues, what command dumps cluster state, what node status indicates an unreachable node, and after what duration of this status are pods evicted?

**Claims Decisions:**

- **dev3-dgn-001-c1**: `accept`
- **dev3-dgn-001-c2**: `accept`
- **dev3-dgn-001-c3**: `accept`

### dev3-dgn-002 (DIAGNOSTIC)

**Question**: In Kubernetes application troubleshooting, what does it mean when a Pod is stuck in Pending, and what resource conditions cause this state?

**Claims Decisions:**

- **dev3-dgn-002-c1**: `accept`
- **dev3-dgn-002-c2**: `accept`
- **dev3-dgn-002-c3**: `accept`

### dev3-mhp-001 (MULTI-HOP)

**Question**: In Kubernetes RBAC, how are permissions scoped within a namespace using Role, and how does a RoleBinding connect subjects to either a Role or a ClusterRole within that namespace?

**Claims Decisions:**

- **dev3-mhp-001-c1**: `accept`
- **dev3-mhp-001-c2**: `accept`
- **dev3-mhp-001-c3**: `accept`

### dev3-una-001 (UNANSWERABLE)

**Question**: What is the default duration for the spec.quantumEncryptionKeyRef field in a Kubernetes Secret specification?

- **Unanswerable Verdict**: `accept_unanswerable`
- **Notes**: 

