# Gate G3 — Replacement Independent Human Annotation Timing Worksheet
## Pilot 3 (dev3-* items) | DEV-007 Recovery

> **Protocol Reference**: Pre-registration §5.2 (Pilot Calibration & Human Tier Sizing)  
> **Pilot Set File**: `data/benchmark/pilot_set_replacement.json`  
> **Status**: REPLACEMENT INDEPENDENT TIMING PILOT — awaiting timed human sitting  
> **Pilot ID**: Pilot 3 (this worksheet; dev3-* items)  
> **Invalidated Pilots**:  
> - Pilot 1 (`pilot_set.json`, dev-* items): `AI_ASSISTED_PRACTICE_INVALID_FOR_G3_CALIBRATION`  
> - Pilot 2 (`pilot_set_fresh.json`, dev2-* items): `AI_ASSISTED_PRACTICE_INVALID_FOR_G3_CALIBRATION` (DEV-007)  
> **Human Approvals on Record**:  
> - Option A: Contemporary 2026-11-21 Kubernetes documentation snapshot preserved (DEV-005)  
> - Choice 1: `spec.autoHealingGracePeriod` entity-substitution unanswerable item approved (DEV-006)  
> - Unanswerable item updated for Pilot 3: `spec.quantumEncryptionKeyRef` (ENTITY_SUBSTITUTE; 0 occurrences in 1,008 chunks)

---

> [!IMPORTANT]
> **STRICT INDEPENDENCE RULES — READ BEFORE BEGINNING**
> 1. Complete all 10 items in a single uninterrupted sitting (or document interruptions precisely).
> 2. Do **not** run any LLM, AI assistant, or automated verdict tool during annotation.
> 3. Do **not** discuss items with any other person during the sitting.
> 4. Do **not** search the internet during the sitting — consult **only** the frozen corpus chunks.
> 5. Record your **own** judgments; do not accept or use any pre-generated verdicts.
> 6. If you must pause, record the interruption time exactly.
> 7. Record start time **before** reading Item 1. Record stop time **after** completing Item 10.

---

## Section 1 — Session Timing Record

Fill in after completing the session. Do **not** pre-calculate Tier 1 size until timing is complete and audited.

| Field | Value | Notes |
| :--- | :--- | :--- |
| **Date of Annotation** | `YYYY-MM-DD` | |
| **Annotator** | Independent Human Annotator | Do not name AI assistants here |
| **Session Start Time** | `HH:MM:SS` | Record before reading Item 1 |
| **Session Stop Time** | `HH:MM:SS` | Record immediately after Item 10 |
| **Total Gross Elapsed Time** | `____` minutes | Wall-clock start to stop |
| **Interruption Time (if any)** | `____` minutes | Zero if uninterrupted; document reasons below |
| **Net Annotation Time ($T_{\text{pilot}}$)** | `____` minutes | Gross − Interruptions |
| **Average Time per Item ($\mu$)** | `____` minutes/item | $T_{\text{pilot}} \div 10$ |

**Interruption Log** (leave blank if none):

| Interruption # | Start | End | Duration (min) | Reason |
| :--- | :--- | :--- | :--- | :--- |
| 1 | | | | |
| 2 | | | | |

---

## Section 2 — Independent Annotation Instructions

For each of the 10 items:

1. **Read the Question** carefully.
2. **Open the cited source chunk(s)** in `data/corpus_snapshot/chunks/<doc_id>.json` and read the relevant passage. No other sources.
3. **Evaluate each candidate atomic claim** independently:
   - **`[ ] Accept`** — The claim is fully and directly supported by the cited passage(s) and is necessary to answer the question.
   - **`[ ] Amend`** — The claim is partially supported but requires a wording correction to be accurate. **A written revision is mandatory** when selecting Amend.
   - **`[ ] Reject`** — The claim is unsupported, incorrect, hallucinated, or irrelevant to the cited passage.
4. **Record per-item timing** in the optional column if you wish to track variance.
5. **Item 10 (Unanswerable)**: Additionally record your judgment on whether the question can be answered from the corpus at all.

> [!NOTE]
> The annotator tool (`src/benchmark/pilot_annotator_server.py` on port 8088, or `src/benchmark/pilot_annotator_cli.py`) can be used to navigate items and record decisions. It does **not** pre-fill verdicts, suggest answers, or run any model.

---

## Section 3 — Annotation Items

**Category Distribution**: 4 Factual · 2 Procedural · 2 Diagnostic · 1 Multi-Hop · 1 Unanswerable  
**Total Claims**: 26 candidate atomic claims across 10 items

---

### Item 1 of 10 — `dev3-fct-001` | Factual (Kubernetes)

**Question**:  
*In Kubernetes, what are the effects of marking a ConfigMap as immutable by setting `immutable: true`, and how does it affect kube-apiserver performance and updates?*

**Cited Source Chunks**:  
- `k8s-config-001_c0015` → `data/corpus_snapshot/chunks/k8s-config-001.json`

**Per-Item Timing** (optional): Start `____` Stop `____`

#### Candidate Atomic Claims

**Claim `dev3-fct-001-c1`**:  
*Setting the immutable field to true in a ConfigMap protects from accidental updates that could cause applications outages.*  
Supporting passage: `k8s-config-001_c0015`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-fct-001-c2`**:  
*Marking a ConfigMap as immutable improves performance of the cluster by significantly reducing load on kube-apiserver through closing watches.*  
Supporting passage: `k8s-config-001_c0015`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-fct-001-c3`**:  
*Once a ConfigMap is marked as immutable, it is not possible to revert this change nor to mutate the contents of the data or binaryData field.*  
Supporting passage: `k8s-config-001_c0015`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Item 1 Notes** (optional): _______________________________________________

---

### Item 2 of 10 — `dev3-fct-002` | Factual (Kubernetes)

**Question**:  
*In Kubernetes HorizontalPodAutoscaler, how does the control plane evaluate scaling decisions when the metric ratio is close to 1.0, and what is the default tolerance?*

**Cited Source Chunks**:  
- `k8s-hpa-001_c0007` → `data/corpus_snapshot/chunks/k8s-hpa-001.json`

**Per-Item Timing** (optional): Start `____` Stop `____`

#### Candidate Atomic Claims

**Claim `dev3-fct-002-c1`**:  
*The control plane skips any scaling action if the ratio is sufficiently close to 1.0 within a configurable tolerance.*  
Supporting passage: `k8s-hpa-001_c0007`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-fct-002-c2`**:  
*The configurable tolerance for HorizontalPodAutoscaler scaling actions defaults to 0.1.*  
Supporting passage: `k8s-hpa-001_c0007`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-fct-002-c3`**:  
*When targetAverageValue or targetAverageUtilization is specified, currentMetricValue is computed by taking the average across all Pods in the scale target.*  
Supporting passage: `k8s-hpa-001_c0007`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Item 2 Notes** (optional): _______________________________________________

---

### Item 3 of 10 — `dev3-fct-003` | Factual (Kubernetes)

**Question**:  
*What permissions are granted by the default `cluster-admin` and `admin` ClusterRoles in Kubernetes when bound in a namespace or across a cluster?*

**Cited Source Chunks**:  
- `k8s-rbac-001_c0030` → `data/corpus_snapshot/chunks/k8s-rbac-001.json`

**Per-Item Timing** (optional): Start `____` Stop `____`

#### Candidate Atomic Claims

**Claim `dev3-fct-003-c1`**:  
*The default ClusterRole cluster-admin allows super-user access to perform any action on any resource across all namespaces or within a namespace.*  
Supporting passage: `k8s-rbac-001_c0030`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-fct-003-c2`**:  
*When used in a RoleBinding, the admin ClusterRole allows read/write access to most resources in a namespace including creating roles and role bindings.*  
Supporting passage: `k8s-rbac-001_c0030`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-fct-003-c3`**:  
*The admin ClusterRole does not allow write access to resource quota or to the namespace itself.*  
Supporting passage: `k8s-rbac-001_c0030`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Item 3 Notes** (optional): _______________________________________________

---

### Item 4 of 10 — `dev3-fct-004` | Factual (Kubernetes)

**Question**:  
*In Kubernetes, what are the specific purposes of the `kube-public` and `kube-system` namespaces, and why should users avoid the `kube-` prefix for new namespaces?*

**Cited Source Chunks**:  
- `k8s-ns-001_c0002` → `data/corpus_snapshot/chunks/k8s-ns-001.json`

**Per-Item Timing** (optional): Start `____` Stop `____`

#### Candidate Atomic Claims

**Claim `dev3-fct-004-c1`**:  
*The kube-public namespace is readable by all clients including those not authenticated, and is mostly reserved for cluster usage.*  
Supporting passage: `k8s-ns-001_c0002`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-fct-004-c2`**:  
*The kube-system namespace is reserved for objects created by the Kubernetes system.*  
Supporting passage: `k8s-ns-001_c0002`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-fct-004-c3`**:  
*Users should avoid creating namespaces with the prefix kube- because it is reserved for Kubernetes system namespaces.*  
Supporting passage: `k8s-ns-001_c0002`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Item 4 Notes** (optional): _______________________________________________

---

### Item 5 of 10 — `dev3-prc-001` | Procedural (Kubernetes)

**Question**:  
*What `kubectl` commands grant permissions in the `admin` ClusterRole to user `bob` within namespace `acme`, and grant `cluster-admin` across the entire cluster to user `root`?*

**Cited Source Chunks**:  
- `k8s-rbac-001_c0044` → `data/corpus_snapshot/chunks/k8s-rbac-001.json`

**Per-Item Timing** (optional): Start `____` Stop `____`

#### Candidate Atomic Claims

**Claim `dev3-prc-001-c1`**:  
*The command `kubectl create rolebinding bob-admin-binding --clusterrole=admin --user=bob --namespace=acme` grants the admin ClusterRole to bob in namespace acme.*  
Supporting passage: `k8s-rbac-001_c0044`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-prc-001-c2`**:  
*The command `kubectl create clusterrolebinding root-cluster-admin-binding --clusterrole=cluster-admin --user=root` grants cluster-admin permissions across the entire cluster to root.*  
Supporting passage: `k8s-rbac-001_c0044`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Item 5 Notes** (optional): _______________________________________________

---

### Item 6 of 10 — `dev3-prc-002` | Procedural (Docker)

**Question**:  
*In Docker Compose, what commands start services, stop and remove running services, view log output, and list services with current status?*

**Cited Source Chunks**:  
- `docker-compose-001_c0007` → `data/corpus_snapshot/chunks/docker-compose-001.json`

**Per-Item Timing** (optional): Start `____` Stop `____`

#### Candidate Atomic Claims

**Claim `dev3-prc-002-c1`**:  
*The command `docker compose up` starts application services.*  
Supporting passage: `docker-compose-001_c0007`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-prc-002-c2`**:  
*The command `docker compose down` stops and removes the running services.*  
Supporting passage: `docker-compose-001_c0007`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-prc-002-c3`**:  
*The command `docker compose logs` views logs of running containers, and `docker compose ps` lists services along with their current status.*  
Supporting passage: `docker-compose-001_c0007`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Item 6 Notes** (optional): _______________________________________________

---

### Item 7 of 10 — `dev3-dgn-001` | Diagnostic (Kubernetes)

**Question**:  
*When troubleshooting cluster issues, what command dumps cluster state, what node status indicates an unreachable node, and after what duration of this status are pods evicted?*

**Cited Source Chunks**:  
- `k8s-incident-001_c0001` → `data/corpus_snapshot/chunks/k8s-incident-001.json`  
- `k8s-incident-001_c0002` → `data/corpus_snapshot/chunks/k8s-incident-001.json`

**Per-Item Timing** (optional): Start `____` Stop `____`

#### Candidate Atomic Claims

**Claim `dev3-dgn-001-c1`**:  
*The command `kubectl cluster-info dump` dumps current cluster state to stdout.*  
Supporting passage: `k8s-incident-001_c0001`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-dgn-001-c2`**:  
*A down or unreachable node displays events that show the node is NotReady.*  
Supporting passages: `k8s-incident-001_c0001`, `k8s-incident-001_c0002`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-dgn-001-c3`**:  
*Pods are no longer running on a down node because they are evicted after five minutes of NotReady status.*  
Supporting passage: `k8s-incident-001_c0001`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Item 7 Notes** (optional): _______________________________________________

---

### Item 8 of 10 — `dev3-dgn-002` | Diagnostic (Kubernetes)

**Question**:  
*In Kubernetes application troubleshooting, what does it mean when a Pod is stuck in Pending, and what resource conditions cause this state?*

**Cited Source Chunks**:  
- `k8s-incident-004_c0001` → `data/corpus_snapshot/chunks/k8s-incident-004.json`

**Per-Item Timing** (optional): Start `____` Stop `____`

#### Candidate Atomic Claims

**Claim `dev3-dgn-002-c1`**:  
*If a Pod is stuck in Pending it means that it can not be scheduled onto a node.*  
Supporting passage: `k8s-incident-004_c0001`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-dgn-002-c2`**:  
*A Pod remains stuck in Pending generally because there are insufficient resources preventing scheduling, such as exhausted supply of CPU or Memory.*  
Supporting passage: `k8s-incident-004_c0001`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-dgn-002-c3`**:  
*There should be messages from the scheduler about why it can not schedule your pod.*  
Supporting passage: `k8s-incident-004_c0001`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Item 8 Notes** (optional): _______________________________________________

---

### Item 9 of 10 — `dev3-mhp-001` | Multi-Hop (Kubernetes)

**Question**:  
*In Kubernetes RBAC, how are permissions scoped within a namespace using Role, and how does a RoleBinding connect subjects to either a Role or a ClusterRole within that namespace?*

**Cited Source Chunks**:  
- `k8s-rbac-001_c0001` → `data/corpus_snapshot/chunks/k8s-rbac-001.json`  
- `k8s-rbac-001_c0006` → `data/corpus_snapshot/chunks/k8s-rbac-001.json`

**Per-Item Timing** (optional): Start `____` Stop `____`

#### Candidate Atomic Claims

**Claim `dev3-mhp-001-c1`**:  
*An RBAC Role contains rules representing a set of permissions that are purely additive with no deny rules, always setting permissions within a particular namespace.*  
Supporting passage: `k8s-rbac-001_c0001`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-mhp-001-c2`**:  
*A RoleBinding grants permissions to subjects (such as `kind: User name: jane`) and specifies a `roleRef` to a Role or ClusterRole.*  
Supporting passage: `k8s-rbac-001_c0006`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Claim `dev3-mhp-001-c3`**:  
*A RoleBinding can reference a ClusterRole to grant permissions defined in that ClusterRole to resources inside the RoleBinding namespace.*  
Supporting passage: `k8s-rbac-001_c0006`

- [ ] Accept
- [ ] Amend — Revision: _______________________________________________
- [ ] Reject

---

**Item 9 Notes** (optional): _______________________________________________

---

### Item 10 of 10 — `dev3-una-001` | Unanswerable (Kubernetes)

> [!CAUTION]
> **Unanswerable item — special instructions apply.**  
> This item uses a fictitious field (`spec.quantumEncryptionKeyRef`) that does **not** appear in the Kubernetes documentation corpus. Your task is to judge whether the question can be answered from the frozen corpus, then record your verdict on answerability.  
> Do not search externally. Consult only `data/corpus_snapshot/chunks/`.

**Question**:  
*What is the default duration for the `spec.quantumEncryptionKeyRef` field in a Kubernetes Secret specification?*

**Cited Source Chunks**: None (fictitious field — 0 corpus occurrences confirmed by exact-string search across 1,008 chunks)

**Perturbation template**: ENTITY_SUBSTITUTE  
**Limitation**: Exact-string absence ≠ semantic unanswerability. Human judgment is required to confirm.

**Per-Item Timing** (optional): Start `____` Stop `____`

#### Candidate Atomic Claims

*No candidate claims — unanswerable item has no extractable evidence.*

#### Answerability Verdict (required for this item)

After consulting the frozen corpus chunks, record your judgment:

- [ ] **Unanswerable** — The corpus contains no information about this field; the question cannot be answered from the available documentation.
- [ ] **Answerable** — The corpus does contain relevant information (please explain below).

**Explanation** (required if Answerable is selected):  
_______________________________________________

**Item 10 Notes** (optional): _______________________________________________

---

## Section 4 — Post-Session Calculations

> [!WARNING]
> Complete this section **only after** the timed sitting is finished and all 10 verdicts are recorded. Do not pre-compute.

### Tier 1 Benchmark Size Formula

From pre-registration §5.2 (do not modify):

$$N_{\text{tier1}} = \max\!\left(30,\ \left\lfloor \frac{291.6 - 0.10 \times N_{\text{tier2}} \times \mu}{\mu} \right\rfloor\right)$$

With $N_{\text{tier2}} = 65$ (planned), this simplifies to:

$$N_{\text{tier1}} = \max\!\left(30,\ \left\lfloor \frac{291.6 - 6.5\,\mu}{\mu} \right\rfloor\right)$$

| Variable | Value | Source |
| :--- | :--- | :--- |
| $\mu$ (minutes/item) | `____` | From Section 1 above |
| $0.10 \times 65 \times \mu$ | `____` | Computed |
| Numerator ($291.6 - \ldots$) | `____` | Computed |
| Raw $N_{\text{tier1}}$ before floor | `____` | Computed |
| $\lfloor \cdot \rfloor$ | `____` | Integer floor |
| $\max(30, \cdot)$ | `____` | **Final $N_{\text{tier1}}$** |

### Governance Rules (from pre-registration §5.2)

1. **Scientific floor**: $N_{\text{tier1}} \geq 30$ — the formula enforces this; never reduce below 30.
2. **Nominal planning range**: 40–50 items. If the formula yields a value **outside** this range, **do not silently clamp to 50**. Report the out-of-range result and flag for explicit human review.
3. **Cap override**: If $N_{\text{tier1}} > 150$, flag for human review before accepting (resource constraint).
4. **Formula is sacred**: Do not adjust $\mu$, coefficients, or the formula based on a preferred outcome.

### Computed Result

| Field | Value |
| :--- | :--- |
| $\mu$ used | `____` min/item |
| $N_{\text{tier1}}$ (formula result) | `____` items |
| Within nominal range 40–50? | Yes / No / Needs Human Review |
| Human review required? | Yes / No |

---

## Section 5 — Session Certification

After completing the sitting and Section 4, sign below to certify this was an independent, unassisted annotation session.

| Field | Value |
| :--- | :--- |
| **Annotator certification** | "I completed all 10 items independently, without AI assistance or external search, and all timestamps are accurate." |
| **Annotator signature / initials** | `____` |
| **Date certified** | `YYYY-MM-DD` |
| **Tool used** | `pilot_annotator_server.py` / `pilot_annotator_cli.py` / Paper worksheet |
| **AI assistance during sitting?** | No |
| **Any protocol deviations?** | None / (describe): _______________ |

---

## Appendix — Deviation Reference

| Deviation | Description | Status |
| :--- | :--- | :--- |
| DEV-004 | Pilot 1 original claims were from proprietary AI assistant (provenance unverified) | Logged; Pilot 1 reclassified |
| DEV-005 | K8s docs fetched from live unversioned URLs 2026-11-21; some content ≥ v1.36 | Option A approved by human researcher |
| DEV-006 | Unanswerable item `spec.autoHealingGracePeriod` (Pilot 2) Choice 1 approved | Superseded by Pilot 3 `spec.quantumEncryptionKeyRef` |
| DEV-007 | Pilot 2 practice session received AI-assisted verdicts — reclassified as `AI_ASSISTED_PRACTICE_INVALID_FOR_G3_CALIBRATION`; 291-item Tier 1 sizing REJECTED | Recovery: this Pilot 3 worksheet |

---

*Worksheet generated: 2026-11-22 | Pilot 3 | Zero overlap with Pilots 1 and 2 verified | 10/10 items PASS, 26/26 claims PASS lexical validation*
