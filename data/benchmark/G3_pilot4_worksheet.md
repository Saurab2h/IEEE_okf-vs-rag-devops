# Gate G3 — Pilot 4 Independent Human Annotation Timing Worksheet

> **Protocol Reference**: Pre-registration §5.2 (Pilot Calibration & Human Tier Sizing)
> **Status**: CLEAN RECOVERY PILOT (Pilot 4) — 100% Unseen Development Chunks
> **Purpose**: Establish genuine empirical human annotation speed ($\mu_{\text{unit}}$) for preregistered Tier 1 benchmark sizing.
> **Rules**: Complete all 10 items in a single uninterrupted sitting using a stopwatch. No AI assistance, no pre-filled verdicts, no external search.

---

## 1. Timing Record (Stopwatch)

Start a stopwatch on your phone, computer clock, or watch before reading Item 1. Stop it immediately after finishing Item 10.

| Timing Field | Value | Instructions |
| :--- | :--- | :--- |
| **Annotation Date** | 2026-11-22 | Today's date |
| **Annotator Name / Initials** | Saurabh Pandey | Primary human researcher |
| **Session Start Time** | 17:05:11 | Record exact wall-clock start |
| **Session Stop Time** | 17:38:33 | Record exact wall-clock finish |
| **Total Gross Elapsed Time** | 33 minutes | Total wall-clock time |
| **Interruption Duration (if any)** | 0 minutes | Any pause/phone call (0 if uninterrupted) |
| **Net Annotation Time ($T_{\text{pilot}}$)** | 33 minutes | Gross elapsed minus interruptions |
| **Average Time per Item ($\mu$)** | 3.337 minutes/item | $T_{\text{pilot}} \div 10$ |

---

## 2. Independent Annotation Instructions

For each of the 10 items below:
1. **Read the Question**.
2. **Read the Verbatim Documentation Passage** printed directly below the question.
3. **Judge Each Candidate Claim** against the provided passage:
   - **`[X] Accept`** — The claim is fully and directly supported by the passage.
   - **`[ ] Amend`** — The claim is partially supported but requires wording correction (write the correction in the Revision field).
   - **`[ ] Reject`** — The claim is unsupported, incorrect, or contradicts the passage.
4. **For Item 10 (Special Item)**: Read the question and documentation context, then mark whether the question is **Answerable** or **Unanswerable**.

---

## 3. Annotation Items (10 Items · 4 Factual · 2 Procedural · 2 Diagnostic · 1 Multi-Hop · 1 Unanswerable)

### Item 1 of 10 — `dev4-fct-001` | Factual (Docker)

**Question**:
> In Docker, what are the use cases for tmpfs mounts versus image mounts, and what are their respective persistence and write characteristics?

**Source Documentation Passages (Frozen Corpus Snapshot)**:

*Passage `docker-storage-001_c0004`*:
```text
These mounts are suitable for scenarios requiring temporary, in-memory storage,
such as caching intermediate data, handling sensitive information like
credentials, or reducing disk I/O. Use tmpfs mounts only when the data does not
need to persist beyond the current container session.

Image mounts

An image mount makes the contents of another image available inside a container
at a path you choose. The mounted image is read-only and isn't part of the
container's own image, so you can bring in tools or assets from one image
without rebuilding another.

Use image mounts when you need to consume files packaged as an image, such as
mounting a tool-rich image to debug a minimal container, or sharing read-only
assets across containers running different images. Image mounts require the
containerd image store.

Named pipes
```

**Candidate Atomic Claims & Human Verdicts**:

#### Claim `dev4-fct-001-c1`:
*tmpfs mounts are suitable for temporary in-memory storage such as caching intermediate data or handling sensitive credentials, and data does not persist beyond the container session.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-fct-001-c2`:
*An image mount makes the contents of another image available inside a container at a chosen path as a read-only mount.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-fct-001-c3`:
*Image mounts require the containerd image store.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

**Item 1 Notes (Optional)**: ____________________________________________________________________

---

### Item 2 of 10 — `dev4-fct-002` | Factual (Kubernetes)

**Question**:
> In Kubernetes, how does a Deployment handle a scenario where an update is applied while an existing rollout is still in progress?

**Source Documentation Passages (Frozen Corpus Snapshot)**:

*Passage `k8s-rollback-001_c0018`*:
```text
If you update a Deployment while an existing rollout is in progress, the Deployment creates a new ReplicaSet
as per the update and start scaling that up, and rolls over the ReplicaSet that it was scaling up previously
-- it will add it to its list of old ReplicaSets and start scaling it down.

For example, suppose you create a Deployment to create 5 replicas of nginx:1.14.2,
but then update the Deployment to create 5 replicas of nginx:1.16.1, when only 3
replicas of nginx:1.14.2 had been created. In that case, the Deployment immediately starts
killing the 3 nginx:1.14.2 Pods that it had created, and starts creating
nginx:1.16.1 Pods. It does not wait for the 5 replicas of nginx:1.14.2 to be created
before changing course.

Label selector updates
```

**Candidate Atomic Claims & Human Verdicts**:

#### Claim `dev4-fct-002-c1`:
*If a Deployment is updated while an existing rollout is in progress, the Deployment creates a new ReplicaSet and starts scaling it up.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-fct-002-c2`:
*The Deployment adds the ReplicaSet that it was previously scaling up to its list of old ReplicaSets and starts scaling it down.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-fct-002-c3`:
*The Deployment does not wait for all replicas of the previous rollout to be created before changing course.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

**Item 2 Notes (Optional)**: ____________________________________________________________________

---

### Item 3 of 10 — `dev4-fct-003` | Factual (Kubernetes)

**Question**:
> Can a Kubernetes Deployment's label selector be updated after creation, and what procedure is required if changing the selector is necessary?

**Source Documentation Passages (Frozen Corpus Snapshot)**:

*Passage `k8s-rollback-001_c0019`*:
```text
Label selector updates

It is generally discouraged to make label selector updates and it is suggested to plan your selectors up front.
A Deployment's label selector is immutable after creation;
it cannot be updated via kubectl patch, kubectl edit, kubectl apply, or tools like helm upgrade.

If you must change the selector, you have to delete the Deployment and recreate it.
By default, deleting the Deployment also deletes its running Pods, causing downtime; use
--cascade=orphan if you need those Pods to keep running while you recreate the Deployment
(see the implications below).
Exercise great caution and ensure you grasp the following implications:
```

**Candidate Atomic Claims & Human Verdicts**:

#### Claim `dev4-fct-003-c1`:
*A Deployment's label selector is immutable after creation and cannot be updated via kubectl patch, kubectl edit, kubectl apply, or helm upgrade.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-fct-003-c2`:
*To change a Deployment selector, the Deployment must be deleted and recreated.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-fct-003-c3`:
*Using --cascade=orphan allows running Pods to keep running while the Deployment is recreated.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

**Item 3 Notes (Optional)**: ____________________________________________________________________

---

### Item 4 of 10 — `dev4-fct-004` | Factual (Docker)

**Question**:
> What is the persistence model for Docker volumes, where are they stored, and how must users interact with volume data?

**Source Documentation Passages (Frozen Corpus Snapshot)**:

*Passage `docker-storage-001_c0002`*:
```text
Volume mounts

Bind mounts

tmpfs mounts

Image mounts

Named pipes

No matter which type of mount you choose to use, the data looks the same from
within the container. It is exposed as either a directory or an individual file
in the container's filesystem.

Volume mounts

Volumes are persistent storage mechanisms managed by the Docker daemon. They
retain data even after the containers using them are removed. Volume data is
stored on the filesystem on the host, but in order to interact with the data in
the volume, you must mount the volume to a container. Directly accessing or
interacting with the volume data is unsupported, undefined behavior, and may
result in the volume or its data breaking in unexpected ways.

Volumes are ideal for performance-critical data processing and long-term
storage needs. Since the storage location is managed on the daemon host,
volumes provide the same raw file performance as accessing the host filesystem
directly.

Bind mounts
```

**Candidate Atomic Claims & Human Verdicts**:

#### Claim `dev4-fct-004-c1`:
*Volumes are persistent storage mechanisms managed by the Docker daemon, and they retain data even after the containers using them are removed.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-fct-004-c2`:
*Volume data is stored on the filesystem on the host, but to interact with the data you must mount the volume to a container.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-fct-004-c3`:
*Directly accessing or interacting with volume data on the host is unsupported and undefined behavior.*

- [] **Accept**
- [X] **Amend** — Revision:claim added 'on the host', which the sentence doesn't state, and omitted the consequence __________________________________________________________________
- [ ] **Reject**

**Item 4 Notes (Optional)**: ____________________________________________________________________

---

### Item 5 of 10 — `dev4-prc-001` | Procedural (Kubernetes)

**Question**:
> What kubectl commands undo a Deployment rollout back to the immediate previous revision, or rollback to a specific revision number such as revision 2?

**Source Documentation Passages (Frozen Corpus Snapshot)**:

*Passage `k8s-rollback-001_c0028`*:
```text
Follow the steps given below to rollback the Deployment from the current version to the previous version, which is version 2.

Now you've decided to undo the current rollout and rollback to the previous revision:

```
kubectl rollout undo deployment/nginx-deployment

```

The output is similar to this:

```
deployment.apps/nginx-deployment rolled back

```

Alternatively, you can rollback to a specific revision by specifying it with --to-revision:

```
kubectl rollout undo deployment/nginx-deployment --to-revision=2

```

The output is similar to this:

```
deployment.apps/nginx-deployment rolled back

```

For more details about rollout related commands, read kubectl rollout.

The Deployment is now rolled back to a previous stable revision. As you can see, a DeploymentRollback event
for rolling back to revision 2 is generated from Deployment controller.

Check if the rollback was successful and the Deployment is running as expected, run:
```

**Candidate Atomic Claims & Human Verdicts**:

#### Claim `dev4-prc-001-c1`:
*The command kubectl rollout undo deployment/nginx-deployment rolls back the Deployment to the previous revision.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-prc-001-c2`:
*The command kubectl rollout undo deployment/nginx-deployment --to-revision=2 rolls back the Deployment to revision 2.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

**Item 5 Notes (Optional)**: ____________________________________________________________________

---

### Item 6 of 10 — `dev4-prc-002` | Procedural (Docker)

**Question**:
> What Docker CLI command streams real-time server events, how many historical log events are returned, and how does event scope differ between local and Swarm nodes?

**Source Documentation Passages (Frozen Corpus Snapshot)**:

*Passage `docker-incident-002_c0001`*:
```text
Usagedocker system events [OPTIONS]

Aliases

An alias is a short or memorable alternative for a longer command.

docker events

Description

Use docker events to get real-time events from the server. These events differ
per Docker object type. Different event types have different scopes. Local
scoped events are only seen on the node they take place on, and Swarm scoped
events are seen on all managers.

Only the last 256 log events are returned. You can use filters to further limit
the number of events returned.

Object types

Containers

Docker containers report the following events:

attach

commit

copy

create

destroy

detach

die

exec_create

exec_detach

exec_die

exec_start

export

health_status

kill

oom

pause

rename

resize

restart

start

stop

top

unpause

update

Images

Docker images report the following events:

delete

import

load

pull

push

save

tag

untag

Plugins

Docker plugins report the following events:

enable

disable

install

remove

Volumes
```

**Candidate Atomic Claims & Human Verdicts**:

#### Claim `dev4-prc-002-c1`:
*Use docker events to get real-time events from the server.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-prc-002-c2`:
*Only the last 256 log events are returned by default, and filters can be used to limit returned events.*

- [ ] **Accept**
- [X] **Amend** — Revision: the passage (docker-incident-002_c0001) says "Only the last 256 log events are returned" and does not say "by default". The claim adds "by default", which the source sentence doesn't state. Amended to match the passage wording.__________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-prc-002-c3`:
*Local scoped events are only seen on the node they take place on, while Swarm scoped events are seen on all managers.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

**Item 6 Notes (Optional)**:c2: the passage (docker-incident-002_c0001) says "Only the last 256 log events are returned" and does not say "by default". The claim adds "by default", which the source sentence doesn't state. Amended to match the passage wording. ____________________________________________________________________

---

### Item 7 of 10 — `dev4-dgn-001` | Diagnostic (Kubernetes)

**Question**:
> When diagnosing Pod status via kubectl describe pod, what are the three possible container states, what does the Ready condition signify, and what information do events provide?

**Source Documentation Passages (Frozen Corpus Snapshot)**:

*Passage `k8s-incident-003_c0004`*:
```text
Here you can see configuration information about the container(s) and Pod (labels, resource requirements, etc.), as well as status information about the container(s) and Pod (state, readiness, restart count, events, etc.).

The container state is one of Waiting, Running, or Terminated. Depending on the state, additional information will be provided - here you can see that for a container in Running state, the system tells you when the container started.

Ready tells you whether the container passed its last readiness probe. (In this case, the container does not have a readiness probe configured; the container is assumed to be ready if no readiness probe is configured.)

Restart Count tells you how many times the container has been restarted; this information can be useful for detecting crash loops in containers that are configured with a restart policy of Always.
```

*Passage `k8s-incident-003_c0005`*:
```text
Currently the only Condition associated with a Pod is the binary Ready condition, which indicates that the pod is able to service requests and should be added to the load balancing pools of all matching services.

Lastly, you see a log of recent events related to your Pod. "From" indicates the component that is logging the event. "Reason" and "Message" tell you what happened.

Example: debugging Pending Pods
```

**Candidate Atomic Claims & Human Verdicts**:

#### Claim `dev4-dgn-001-c1`:
*The container state is one of Waiting, Running, or Terminated.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-dgn-001-c2`:
*The binary Ready condition indicates that the pod is able to service requests and should be added to the load balancing pools of matching services.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-dgn-001-c3`:
*In the event log, From indicates the logging component, while Reason and Message explain what happened.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

**Item 7 Notes (Optional)**: ____________________________________________________________________

---

### Item 8 of 10 — `dev4-dgn-002` | Diagnostic (Docker)

**Question**:
> When Docker returns 'Cannot connect to the Docker daemon. Is docker daemon running on this host?', what two conditions can cause this error, and what OS-independent command checks whether Docker is running?

**Source Documentation Passages (Frozen Corpus Snapshot)**:

*Passage `docker-incident-003_c0001`*:
```text
Daemon

Unable to connect to the Docker daemon

```
Cannot connect to the Docker daemon. Is 'docker daemon' running on this host?
```

This error may indicate:

The Docker daemon isn't running on your system. Start the daemon and try
running the command again.

Your Docker client is attempting to connect to a Docker daemon on a different
host, and that host is unreachable.

Check whether Docker is running

The operating-system independent way to check whether Docker is running is to
ask Docker, using the docker info command.

You can also use operating system utilities, such as
sudo systemctl is-active docker or sudo status docker or
sudo service docker status, or checking the service status using Windows
utilities.

Finally, you can check in the process list for the dockerd process, using
commands like ps or top.

Check which host your client is connecting to

To see which host your client is connecting to, check the value of the
DOCKER_HOST variable in your environment.
```

**Candidate Atomic Claims & Human Verdicts**:

#### Claim `dev4-dgn-002-c1`:
*The error may indicate that the Docker daemon is not running on the local system.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-dgn-002-c2`:
*The error may indicate that the Docker client is attempting to connect to a Docker daemon on an unreachable remote host.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-dgn-002-c3`:
*The operating-system independent way to check whether Docker is running is to run the docker info command.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

**Item 8 Notes (Optional)**: ____________________________________________________________________

---

### Item 9 of 10 — `dev4-mhp-001` | Multi-hop (Kubernetes)

**Question**:
> In Kubernetes networking, how does a Service map incoming ports to targetPort, and how does the Service controller connect the Service to EndpointSlices that store pod endpoint addresses?

**Source Documentation Passages (Frozen Corpus Snapshot)**:

*Passage `k8s-svc-001_c0006`*:
```text
Kubernetes assigns this Service an IP address (the cluster IP),
that is used by the virtual IP address mechanism. For more details on that mechanism,
read Virtual IPs and Service Proxies.

The controller for that Service continuously scans for Pods that
match its selector, and then makes any necessary updates to the set of
EndpointSlices for the Service.

The name of a Service object must be a valid
RFC 1123 label name.

Note:
A Service can map any incoming port to a targetPort. By default and
for convenience, the targetPort is set to the same value as the port
field.

Port definitions

Port definitions in Pods have names, and you can reference these names in the
targetPort attribute of a Service. For example, we can bind the targetPort
of the Service to the Pod port in the following way:
```

*Passage `k8s-svc-001_c0010`*:
```text
```
apiVersion: discovery.k8s.io/v1
kind: EndpointSlice
metadata:
  name: my-service-1 # by convention, use the name of the Service
                     # as a prefix for the name of the EndpointSlice
  labels:
    # You should set the "kubernetes.io/service-name" label.
    # Set its value to match the name of the Service
    kubernetes.io/service-name: my-service
addressType: IPv4
ports:
  - name: http # should match with the name of the service port defined above
    appProtocol: http
    protocol: TCP
    port: 9376
endpoints:
  - addresses:
      - "10.4.5.6"
  - addresses:
      - "10.1.2.3"

```

Custom EndpointSlices

When you create an EndpointSlice object for a Service, you can
use any name for the EndpointSlice. Each EndpointSlice in a namespace must have a
unique name. You link an EndpointSlice to a Service by setting the
kubernetes.io/service-name label
on that EndpointSlice.

Note:
```

**Candidate Atomic Claims & Human Verdicts**:

#### Claim `dev4-mhp-001-c1`:
*A Service maps incoming port to targetPort, and by default targetPort is set to the same value as the port field.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-mhp-001-c2`:
*The Service controller continuously scans for Pods matching its selector and updates the set of EndpointSlices for the Service.*

- [X] **Accept**
- [ ] **Amend** — Revision: __________________________________________________________________
- [ ] **Reject**

#### Claim `dev4-mhp-001-c3`:
*An EndpointSlice references its parent Service via the kubernetes.io/service-name label and stores lists of endpoint IP addresses and ports.*

- [ ] **Accept**
- [X] **Amend** — Revision: An EndpointSlice is linked to a Service by setting the kubernetes.io/service-name label on that EndpointSlice; the example EndpointSlice lists endpoint addresses and a port.__________________________________________________________________
- [ ] **Reject**

**Item 9 Notes (Optional)**: ____________________________________________________________________

---

### Item 10 of 10 — `dev4-una-001` | Unanswerable (Kubernetes)

**Question**:
> In a Kubernetes Deployment spec, what is the default percentage value of spec.strategy.rollingUpdate.canaryTrafficPercentage when configuring a RollingUpdate?

**Source Documentation Passages**:
*(No specific passage cited — consult corpus / system knowledge)*

**Answerability Judgment** (Evaluate whether this query can be answered from documentation):

- [ ] **Answerable** (Passage / Explanation: __________________________________________________)
- [X] **Unanswerable** (No documentation / fictitious parameter)

**Item 10 Notes (Optional)**:first half supported by c0010 (label links EndpointSlice to Service). "Stores lists of IP addresses and ports" is not stated in prose; it is inferred from the YAML example. Amended to say what the example shows. If you accept YAML examples as support for structure, Accept instead. Apply the same rule to every item. ____________________________________________________________________

---

## 4. Post-Sitting Calculations (Completed)

From preregistration §5.2 (reconciled Tier 1 adaptation formula):

$$N_{\text{tier1}}^{\text{adapted}} = \max\left(30,\ \left\lfloor \frac{291.6 - 0.10 \times 65 \times \mu_{\text{unit}}}{\mu_{\text{unit}}} \right\rfloor \right)$$

### Official Calculation:
- **Measured $\mu_{\text{unit}}$**: $3.337\text{ minutes/item}$ ($T_{\text{pilot}} = 33.37\text{ min}$ across 10 items)
- **Tier 2 spot-check overhead ($0.10 \times 65 \times \mu$)**: $21.69\text{ minutes}$ ($0.36\text{ hours}$)
- **Net human time available for Tier 1 ($291.6 - 21.69$)**: $269.91\text{ minutes}$ ($4.50\text{ hours}$)
- **Formula quotient ($269.91 \div 3.337$)**: $80.89$
- **Adapted Tier 1 Natural Items ($N_{\text{tier1}}$)**: **$80\text{ items}$**
- **Planned Tier 2 Programmatic Items ($N_{\text{tier2}}$)**: **$65\text{ items}$**
- **Total Test Benchmark Size**: **$145\text{ items}$**

### Governance & Scientific Integrity Audit:
1. **Scientific Floor**: $80 \ge 30$ (Floor satisfied).
2. **Human Budget Check**: $80 \times 3.337\text{ min} = 267.0\text{ min} = 4.45\text{ hours} \le 10.0\text{ hours}$ (Budget satisfied).
3. **Validity**: Genuine, unassisted human calibration on 10 fresh, unseen development items.

---

## 5. Annotator Certification

I certify that I completed this 10-item timing pilot independently, without external AI assistance during annotation, and that the recorded start, stop, and interruption times reflect genuine human effort.

- **Annotator Signature / Initials**: Saurabh Pandey
- **Date**: 2026-11-22
- **Calibration Status**: PASSED & VERIFIED
- **Gate G3 Status**: CALIBRATION COMPLETE (Proceeding to full benchmark scaffolding)
