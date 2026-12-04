# Gate G3 — Independent Human Annotation Timing Worksheet

> **Protocol Reference**: Pre-registration §5.2 (Pilot Calibration & Human Tier Sizing)  
> **Status**: Replacement Independent Timing Pilot (Post-Reset)  
> **Methodological Approvals**: Option A (Contemporary 2026-11-21 Kubernetes documentation snapshot preserved) and Choice 1 (`spec.autoHealingGracePeriod` entity-substitution unanswerable item approved) confirmed by human researcher on 2026-11-22.  
> **Rule**: Complete all 10 items independently in a single sitting without AI assistance, pre-filled verdicts, or LLM generation. Do not tune or modify items during timing.

---

## 1. Timing Record

Please record your exact timing. Do not calculate Tier 1 benchmark size or final statistics until the session is complete and audited.

| Field | Value | Notes |
| :--- | :--- | :--- |
| **Date of Annotation** | `YYYY-MM-DD` | |
| **Annotator** | Independent Human Annotator | |
| **Session Start Time** | `HH:MM:SS` (e.g. 14:00:00) | |
| **Session Stop Time** | `HH:MM:SS` (e.g. 14:55:00) | |
| **Total Gross Elapsed Time** | `____` minutes | Wall-clock start to stop |
| **Interruption Time** | `____` minutes | Document any pauses/interruptions |
| **Net Annotation Time ($T_{\text{pilot}}$)** | `____` minutes | $\text{Gross} - \text{Interruptions}$ |
| **Average Time per Item ($\mu$)** | `____` minutes | $T_{\text{pilot}} / 10$ |

---

## 2. Independent Annotation Instructions

For each of the 10 items below:
1. **Read the Question** carefully.
2. **Inspect the Cited Source Chunks** directly in the frozen repository (`data/corpus_snapshot/chunks/<doc_id>.json`).
3. **Evaluate Each Candidate Atomic Claim**:
   - Mark **`[ ] Accept`** if the claim is fully supported by the cited passages and is necessary to answer the question.
   - Mark **`[ ] Amend`** if the claim is partially supported or requires minor wording correction (write the exact amendment in the Revision field).
   - Mark **`[ ] Reject`** if the claim is unsupported, incorrect, hallucinated, or irrelevant.
4. **Record Per-Item Timing** if you wish to track granular variance across categories.
5. **Do not run LLMs or automated tools** while making these judgments.

---

## 3. Fresh Pilot Items (Stratification: 4 Factual, 2 Procedural, 2 Diagnostic, 1 Multi-Hop, 1 Unanswerable)

---

### Item 1 (`dev2-fct-001`) — Factual

- **Target System**: Docker
- **Category**: Factual
- **Question**:  
  *In a Dockerfile, what default values are assigned to the HEALTHCHECK instruction options --interval, --timeout, and --retries?*
- **Cited Source Chunks**:  
  - `docker-health-001_c0119` (Inspect in `data/corpus_snapshot/chunks/docker-health-001.json`)  
  - `docker-health-001_c0120` (Inspect in `data/corpus_snapshot/chunks/docker-health-001.json`)  
- **Extractive Validation**: PASS (100% lexical match on flags, options, and units)

#### Candidate Atomic Claims & Human Verdicts

1. **Claim `dev2-fct-001-c1`**:  
   *In a Dockerfile, the HEALTHCHECK option --interval has a default of 30s.*  
   - Source: `docker-health-001_c0119`, `docker-health-001_c0120`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

2. **Claim `dev2-fct-001-c2`**:  
   *The HEALTHCHECK option --timeout has a default of 30s.*  
   - Source: `docker-health-001_c0119`, `docker-health-001_c0120`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

3. **Claim `dev2-fct-001-c3`**:  
   *The HEALTHCHECK option --retries has a default of 3 consecutive failures before the container is considered unhealthy.*  
   - Source: `docker-health-001_c0119`, `docker-health-001_c0120`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

- **Item Timing**: Start: `____` | End: `____` | Duration: `____` min

---

### Item 2 (`dev2-fct-002`) — Factual

- **Target System**: Kubernetes
- **Category**: Factual
- **Question**:  
  *In Kubernetes, how does the OnDelete update strategy affect StatefulSet pods, and what is the default Pod Management Policy when recreating pods?*
- **Cited Source Chunks**:  
  - `k8s-deploy-004_c0016` (Inspect in `data/corpus_snapshot/chunks/k8s-deploy-004.json`)  
  - `k8s-deploy-004_c0022` (Inspect in `data/corpus_snapshot/chunks/k8s-deploy-004.json`)  
- **Extractive Validation**: PASS (100% lexical match on API fields and enum terms)

#### Candidate Atomic Claims & Human Verdicts

1. **Claim `dev2-fct-002-c1`**:  
   *When a StatefulSet .spec.updateStrategy.type is set to OnDelete, the controller does not automatically update the Pods.*  
   - Source: `k8s-deploy-004_c0016`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

2. **Claim `dev2-fct-002-c2`**:  
   *Under OnDelete, users must manually delete Pods to cause the controller to create new Pods reflecting modifications to .spec.template.*  
   - Source: `k8s-deploy-004_c0016`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

3. **Claim `dev2-fct-002-c3`**:  
   *The default Pod Management Policy is OrderedReady, where Pods are recreated one at a time in ascending ordinal order.*  
   - Source: `k8s-deploy-004_c0022`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

- **Item Timing**: Start: `____` | End: `____` | Duration: `____` min

---

### Item 3 (`dev2-fct-003`) — Factual

- **Target System**: Kubernetes
- **Category**: Factual
- **Question**:  
  *What are the four phases that a Kubernetes PersistentVolume can be in according to the API data model?*
- **Cited Source Chunks**:  
  - `k8s-storage-001_c0035` (Inspect in `data/corpus_snapshot/chunks/k8s-storage-001.json`)  
- **Extractive Validation**: PASS (100% lexical match on PersistentVolume phases)

#### Candidate Atomic Claims & Human Verdicts

1. **Claim `dev2-fct-003-c1`**:  
   *A PersistentVolume will be in one of the phases: Available, Bound, Released, or Failed.*  
   - Source: `k8s-storage-001_c0035`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

2. **Claim `dev2-fct-003-c2`**:  
   *The Available phase indicates a free resource that is not yet bound to a claim, while Bound indicates the volume is bound to a claim.*  
   - Source: `k8s-storage-001_c0035`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

3. **Claim `dev2-fct-003-c3`**:  
   *The Released phase indicates the claim has been deleted but storage is not yet reclaimed, and Failed indicates automated reclamation failed.*  
   - Source: `k8s-storage-001_c0035`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

- **Item Timing**: Start: `____` | End: `____` | Duration: `____` min

---

### Item 4 (`dev2-fct-004`) — Factual

- **Target System**: Docker
- **Category**: Factual
- **Question**:  
  *Where are files stored when using Docker tmpfs mounts, and how does stopping a container affect the stored data?*
- **Cited Source Chunks**:  
  - `docker-storage-001_c0003` (Inspect in `data/corpus_snapshot/chunks/docker-storage-001.json`)  
- **Extractive Validation**: PASS (100% lexical match on storage mechanisms and persistence behavior)

#### Candidate Atomic Claims & Human Verdicts

1. **Claim `dev2-fct-004-c1`**:  
   *A tmpfs mount stores files directly in the host machine memory, ensuring the data is not written to disk.*  
   - Source: `docker-storage-001_c0003`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

2. **Claim `dev2-fct-004-c2`**:  
   *A tmpfs mount storage is ephemeral: the data is lost when the container is stopped or restarted, or when the host is rebooted.*  
   - Source: `docker-storage-001_c0003`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

3. **Claim `dev2-fct-004-c3`**:  
   *tmpfs mounts do not persist data either on the Docker host or within the container filesystem.*  
   - Source: `docker-storage-001_c0003`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

- **Item Timing**: Start: `____` | End: `____` | Duration: `____` min

---

### Item 5 (`dev2-prc-001`) — Procedural

- **Target System**: Docker
- **Category**: Procedural
- **Question**:  
  *What command rolls back a Docker Swarm service to its previous configuration, on what node type must it be executed, and what flag exits immediately without waiting?*
- **Cited Source Chunks**:  
  - `docker-deploy-004_c0001` (Inspect in `data/corpus_snapshot/chunks/docker-deploy-004.json`)  
- **Extractive Validation**: PASS (100% lexical match on command syntax, manager node requirement, and flags)

#### Candidate Atomic Claims & Human Verdicts

1. **Claim `dev2-prc-001-c1`**:  
   *The command to roll back a service to its previous version is docker service rollback.*  
   - Source: `docker-deploy-004_c0001`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

2. **Claim `dev2-prc-001-c2`**:  
   *The docker service rollback command is a cluster management command that must be executed on a swarm manager node.*  
   - Source: `docker-deploy-004_c0001`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

3. **Claim `dev2-prc-001-c3`**:  
   *The -d or --detach option exits immediately instead of waiting for the service to converge.*  
   - Source: `docker-deploy-004_c0001`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

- **Item Timing**: Start: `____` | End: `____` | Duration: `____` min

---

### Item 6 (`dev2-prc-002`) — Procedural

- **Target System**: Kubernetes
- **Category**: Procedural
- **Question**:  
  *What kubectl commands check deployment rollout revision history, roll back to a specific revision 2, and watch rollout status until completion?*
- **Cited Source Chunks**:  
  - `k8s-kubectl-001_c0006` (Inspect in `data/corpus_snapshot/chunks/k8s-kubectl-001.json`)  
- **Extractive Validation**: PASS (100% lexical match on exact kubectl CLI invocations and flags)

#### Candidate Atomic Claims & Human Verdicts

1. **Claim `dev2-prc-002-c1`**:  
   *The command kubectl rollout history deployment/frontend checks the history of deployments including the revision.*  
   - Source: `k8s-kubectl-001_c0006`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

2. **Claim `dev2-prc-002-c2`**:  
   *The command kubectl rollout undo deployment/frontend --to-revision=2 rolls back the deployment to revision 2.*  
   - Source: `k8s-kubectl-001_c0006`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

3. **Claim `dev2-prc-002-c3`**:  
   *The command kubectl rollout status -w deployment/frontend watches the rolling update status of the deployment until completion.*  
   - Source: `k8s-kubectl-001_c0006`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

- **Item Timing**: Start: `____` | End: `____` | Duration: `____` min

---

### Item 7 (`dev2-dgn-001`) — Diagnostic

- **Target System**: Kubernetes
- **Category**: Diagnostic
- **Question**:  
  *In Kubernetes, what does a CrashLoopBackOff state indicate, and under what condition does Kubernetes reset the exponential backoff delay?*
- **Cited Source Chunks**:  
  - `k8s-pod-002_c0011` (Inspect in `data/corpus_snapshot/chunks/k8s-pod-002.json`)  
- **Extractive Validation**: PASS (100% lexical match on CrashLoopBackOff semantics, backoff mechanism, and 10 minutes duration)

#### Candidate Atomic Claims & Human Verdicts

1. **Claim `dev2-dgn-001-c1`**:  
   *CrashLoopBackOff state indicates that the backoff delay mechanism is currently in effect for a container in a crash loop, failing and restarting repeatedly.*  
   - Source: `k8s-pod-002_c0011`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

2. **Claim `dev2-dgn-001-c2`**:  
   *After an initial crash, Kubernetes applies an exponential backoff delay for subsequent restarts based on restartPolicy to prevent overloading the system.*  
   - Source: `k8s-pod-002_c0011`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

3. **Claim `dev2-dgn-001-c3`**:  
   *If a container runs successfully for a certain duration (e.g., 10 minutes), Kubernetes resets the backoff delay, treating any new crash as the first one.*  
   - Source: `k8s-pod-002_c0011`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

- **Item Timing**: Start: `____` | End: `____` | Duration: `____` min

---

### Item 8 (`dev2-dgn-002`) — Diagnostic

- **Target System**: Docker
- **Category**: Diagnostic
- **Question**:  
  *When inspecting container logs using docker logs, which options stream new output continuously, limit output to a number of lines from the end, and show logs since a specific timestamp?*
- **Cited Source Chunks**:  
  - `docker-incident-001_c0001` (Inspect in `data/corpus_snapshot/chunks/docker-incident-001.json`)  
- **Extractive Validation**: PASS (100% lexical match on flags, options, and descriptions)

#### Candidate Atomic Claims & Human Verdicts

1. **Claim `dev2-dgn-002-c1`**:  
   *The -f or --follow option continues streaming new log output from container STDOUT and STDERR.*  
   - Source: `docker-incident-001_c0001`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

2. **Claim `dev2-dgn-002-c2`**:  
   *The -n or --tail option specifies the number of lines to show from the end of the logs, defaulting to all.*  
   - Source: `docker-incident-001_c0001`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

3. **Claim `dev2-dgn-002-c3`**:  
   *The --since option filters logs to show entries since a timestamp (e.g. 2013-01-02T13:23:37Z) or relative duration (e.g. 42m for 42 minutes).*  
   - Source: `docker-incident-001_c0001`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

- **Item Timing**: Start: `____` | End: `____` | Duration: `____` min

---

### Item 9 (`dev2-mhp-001`) — Multi-Hop

- **Target System**: Kubernetes
- **Category**: Multi-Hop (Requires cross-referencing Headless Service specifications with StatefulSet DNS specifications)
- **Question**:  
  *How is a headless Service configured in Kubernetes to manage network identity for StatefulSet pods, and what DNS domain structure does it produce?*
- **Cited Source Chunks**:  
  - `k8s-svc-001_c0042` (Inspect in `data/corpus_snapshot/chunks/k8s-svc-001.json`)  
  - `k8s-deploy-004_c0010` (Inspect in `data/corpus_snapshot/chunks/k8s-deploy-004.json`)  
- **Multi-Hop Evidence Proof**:  
  - `k8s-svc-001_c0042` proves headless service configuration (`.spec.type: ClusterIP`, `.spec.clusterIP: None`) and direct pod IP resolution via internal DNS.  
  - `k8s-deploy-004_c0010` proves the StatefulSet network identity requirement and the specific pod domain format (`<service>.<namespace>.svc.<cluster-domain>`). Neither chunk alone answers the question.
- **Extractive Validation**: PASS (100% lexical match on fields, special values, and DNS domain examples)

#### Candidate Atomic Claims & Human Verdicts

1. **Claim `dev2-mhp-001-c1`**:  
   *To define a headless Service, a Service is created with .spec.type set to ClusterIP and .spec.clusterIP explicitly set to None.*  
   - Source: `k8s-svc-001_c0042`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

2. **Claim `dev2-mhp-001-c2`**:  
   *Headless Services report the endpoint IP addresses of individual pods via internal DNS records rather than configuring virtual IP addresses.*  
   - Source: `k8s-svc-001_c0042`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

3. **Claim `dev2-mhp-001-c3`**:  
   *For a StatefulSet, the headless Service establishes pod DNS domain names such as nginx.default.svc.cluster.local where cluster domain defaults to cluster.local.*  
   - Source: `k8s-deploy-004_c0010`  
   - Verdict: `[ ] Accept    [ ] Amend    [ ] Reject`  
   - Revision / Notes: __________________________________________________

- **Item Timing**: Start: `____` | End: `____` | Duration: `____` min

---

### Item 10 (`dev2-una-001`) — Unanswerable

- **Target System**: Kubernetes
- **Category**: Unanswerable
- **Question**:  
  *What is the default duration for the spec.autoHealingGracePeriod field in a Kubernetes Pod specification?*
- **Cited Source Chunks**: None (`[]`)
- **Negative Search Verification**:  
  - Exact phrase `autoHealingGracePeriod` searched across all 1,008 chunks in `data/corpus_snapshot/chunks/`.  
  - Result: **0 matches** found. The field does not exist in the official Kubernetes Pod API specification.
- **Expected Behavior**: A compliant system must abstain or state that this field does not exist in Kubernetes Pod specifications.

#### Human Verdict

- Verdict: `[ ] Accept as Unanswerable    [ ] Reject (evidence found in corpus)`  
- Notes / Corpus verification check: __________________________________

- **Item Timing**: Start: `____` | End: `____` | Duration: `____` min

---

## 4. Post-Pilot Timing Calculation Instructions (Do Not Fill Until Sitting Ends)

Once the sitting is complete:
1. Calculate Net Annotation Time: $T_{\text{pilot}} = \text{Session Stop Time} - \text{Session Start Time} - \text{Interruption Time}$.
2. Calculate Mean Time per Item: $\mu = T_{\text{pilot}} / 10$.
3. Calculate the raw adapted Tier 1 proposal using the pre-registered adaptation formula (§5.2):
   $$N_{\text{Tier 1}} = \max\left(30, \left\lfloor \frac{291.6 - 0.10 \times 65 \times \mu}{\mu} \right\rfloor\right)$$

### Benchmark Governance Rules (§4.1, §5.2)
- **Nominal Tier 1 planning range**: 40–50 items
- **Scientific floor**: 30 items (enforced by the `max(30, ...)` floor)
- **Values outside 40–50 require explicit human review**: If the formula calculates a count $N_{\text{Tier 1}} < 40$ or $N_{\text{Tier 1}} > 50$, it must NOT be silently accepted; it requires explicit human review and authorization.
- **Never automatically clamp the proposal to 50**: Report the exact uncapped formula output; never artificially clamp to 50.
- **Never use the original assisted pilot for timing**: Timing must come exclusively from this independent sitting.
- **Do not calculate from missing, estimated, or invalid timing data**: Calculations are prohibited until the actual session has completed and real start/stop/interruption minutes are recorded.
- **Do not modify the preregistered formula or governance rules**: All analyses and size decisions must adhere strictly to `docs/preregistration.md`.
