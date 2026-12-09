# RQ3 — 20-Item Blinded Second-Rater Check (10 OKF + 10 Raw Chunks)

> **Instructions for Rater 2 (Abhash Tiwari or Mannat Kaur Bagga):**
> - Source labels (`OKF` vs. `Raw Chunk`) and Rater 1 verdicts are hidden and items are shuffled (`seed=20261209`).
> - For each item, mark **exactly one** verdict:
>   - `[x] Clean / Self-Contained (0)` — complete, factually self-contained technical statement/passage.
>   - `[x] Truncation / Boilerplate (1)` — truncated mid-clause, missing prerequisite/context, or website/UI/diagram boilerplate.
> - Do not consult Rater 1 or use AI tools.

**Rater Name:** `_______________________`

---

## BLIND-01
```text
Resizing an in-use PersistentVolumeClaim

Feature state:
Stable since Kubernetes v1.24

In this case, you don't need to delete and recreate a Pod or deployment that is using an existing PVC.
Any in-use PVC automatically becomes available to its Pod as soon as its file system has been expanded.
This feature has no effect on PVCs that are not in use by a Pod or deployment. You must create a Pod that
uses the PVC before the expansion can complete.

Similar to other volume types - FlexVolume volumes can also be expanded when in-use by a Pod.

Note:
FlexVolume resize is possible only when the underlying driver supports resize.

Recovering from Failure when Expanding Volumes

If a user specifies a new size that is too big to be satisfied by underlying
storage system, expansion of PVC will be continuously retried until user or
cluster administrator takes some action. This can be undesirable and hence
Kubernetes provides following methods of recovering from such failures.
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-02
```text
required, you could additionally configure third-party security controls, such
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-03
```text
Use TLS with gRPC probes

Feature state:
Alpha since Kubernetes v1.37; disabled by default

More information about this feature
To use this feature, you (or a cluster administrator) will need to enable the GRPCContainerProbeTLS feature gate for all relevant components in your cluster.

See Enable Or Disable Feature Gates for more information.

By default the kubelet connects to gRPC health endpoints over plaintext. If
your application serves gRPC only over TLS, you can add the mode field to the
grpc field in the probe specification and specify a value of TLS. This
requires the GRPCContainerProbeTLS
feature gate to
be enabled on both the kube-apiserver and the kubelet.

pods/probe/grpc-tls-liveness.yaml
```
- Verdict: `[X] Clean / Self-Contained (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-04
```text
If CMD is used to provide default arguments for the ENTRYPOINT instruction,
both the CMD and ENTRYPOINT instructions should be specified in the
exec form.

Note

Don't confuse RUN with CMD. RUN actually runs a command and commits
the result; CMD doesn't execute anything at build time, but specifies
the intended command for the image.

LABEL
```
- Verdict: `[X] Clean / Self-Contained (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-05
```text
Kubernetes Debug Pods and ReplicationControllers operational reference and configuration parameters.
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-06
```text
Create the Deployment by running the following command:
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-07
```text
If you want to reuse other Compose files, or factor out parts of your application model into separate Compose files, you can also use
include. This is useful if your Compose application is dependent on another application which is managed by a different team, or needs to be shared with others.

CLI

The Docker CLI lets you interact with your Docker Compose applications through the docker compose command and its subcommands. If you're using Docker Desktop, the Docker Compose CLI is included by default.

Using the CLI, you can manage the lifecycle of your multi-container applications defined in the compose.yaml file. The CLI commands enable you to start, stop, and configure your applications effortlessly.

Key commands

To start all the services defined in your compose.yaml file:
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-08
```text
No non-terminal Pod references this PVC. The lastTransitionTime records when
the PVC became unused.

Unused with status "False" (reason PodUsingPVC)

At least one non-terminal Pod currently references this PVC. The
lastTransitionTime records when the PVC started being used.

A Pod is considered non-terminal if its phase is not Succeeded or Failed.
This means that a Pending Pod (even one that has not yet been scheduled) counts
as using the PVC.

The lastTransitionTime of the Unused condition can be used by cluster
administrators, monitoring tools, and external controllers to identify PVCs that
have been unused for a long time. For example, to find all PVCs that have been
unused for more than 30 days, you could query for PVCs where the Unused
condition has status: "True" and lastTransitionTime is older than 30 days.
```
- Verdict: `[X] Clean / Self-Contained (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-09
```text
a given date. You can specify the date as an RFC 3339 date, a UNIX
```
- Verdict: `[] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-10
```text
To do this, we introduce two new API resources: PersistentVolume and PersistentVolumeClaim.
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-11
```text
SucceededAll containers in the Pod have terminated in success, and will not be restarted.

FailedAll containers in the Pod have terminated, and at least one container has terminated in failure. That is, the container either exited with non-zero status or was terminated by the system, and is not set for automatic restarting.

UnknownFor some reason the state of the Pod could not be obtained. This phase typically occurs due to an error in communicating with the node where the Pod should be running.

Note:

When a pod is failing to start repeatedly, CrashLoopBackOff may appear in the Status field of some kubectl commands.
Similarly, when a pod is being deleted, Terminating may appear in the Status field of some kubectl commands.

Make sure not to confuse Status, a kubectl display field for user intuition, with the pod's phase.
Pod phase is an explicit part of the Kubernetes data model and of the
Pod API.
```
- Verdict: `[X] Clean / Self-Contained (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-12
```text
real storage, which is available for use by cluster users. They exist in the
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-13
```text
Kubernetes DaemonSet operational reference and configuration parameters.
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-14
```text
There are two reasons for this restriction:

Making roleRef immutable allows granting someone update permission on an existing binding
object, so that they can manage the list of subjects, without being able to change
the role that is granted to those subjects.

A binding to a different role is a fundamentally different binding.
Requiring a binding to be deleted/recreated in order to change the roleRef
ensures the full list of subjects in the binding is intended to be granted
the new role (as opposed to enabling or accidentally modifying only the roleRef
without verifying all of the existing subjects should be given the new role's
permissions).

The kubectl auth reconcile command-line utility creates or updates a manifest file containing RBAC objects,
and handles deleting and recreating binding objects if required to change the role they refer to.
See command usage and examples for more information.

Referring to resources
```
- Verdict: `[X] Clean / Self-Contained (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-15
```text
kube-public

This namespace is readable by all clients (including those not authenticated). This namespace is mostly reserved for cluster usage, in case that some resources should be visible and readable publicly throughout the whole cluster. The public aspect of this namespace is only a convention, not a requirement.

kube-system

The namespace for objects created by the Kubernetes system.

Working with Namespaces

Creation and deletion of namespaces are described in the
Admin Guide documentation for namespaces.

Note:
Avoid creating namespaces with the prefix kube-, since it is reserved for Kubernetes system namespaces.

Viewing namespaces

You can list the current namespaces in a cluster using:
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-16
```text
system:node-bootstrapperNoneAllows access to the resources required to perform
kubelet TLS bootstrapping.

system:node-problem-detectorNoneRole for the node-problem-detector component.

system:persistent-volume-provisionerNoneAllows access to the resources required by most dynamic volume provisioners.

system:monitoringsystem:monitoring groupAllows read access to control-plane monitoring endpoints (i.e. kube-apiserver liveness and readiness endpoints (/healthz, /livez, /readyz), the individual health-check endpoints (/healthz/*, /livez/*, /readyz/*), /metrics), and causes the kube-apiserver to respect the traceparent header provided with requests for tracing. Note that individual health check endpoints and the metric endpoint may expose sensitive information.

Roles for built-in controllers
```
- Verdict: `[X] Clean / Self-Contained (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-17
```text
The following kubectl command sets the spec with progressDeadlineSeconds to make the controller report
lack of progress of a rollout for a Deployment after 10 minutes:
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-18
```text
mechanisms to find the target it wants to connect to.
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-19
```text
you require custom update orchestration or don't require updates at all.
```
- Verdict: `[ ] Clean / Self-Contained (0)`  `[X] Truncation / Boilerplate (1)`
- Notes: ``

## BLIND-20
```text
Kubernetes Secrets are, by default, stored unencrypted in the API server's underlying data store
```
- Verdict: `[X] Clean / Self-Contained (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: ``

