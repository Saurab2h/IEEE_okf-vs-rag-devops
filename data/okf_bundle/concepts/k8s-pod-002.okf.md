---
okf_version: '0.1'
concept_id: k8s-pod-002
title: Kubernetes Pod Lifecycle
domain: kubernetes
aliases:
- k8s-pod-002
- kubernetes pod lifecycle
related_concepts: []
source_chunks:
- k8s-pod-002_c0000
- k8s-pod-002_c0001
- k8s-pod-002_c0002
- k8s-pod-002_c0003
- k8s-pod-002_c0004
- k8s-pod-002_c0005
- k8s-pod-002_c0006
- k8s-pod-002_c0007
- k8s-pod-002_c0008
- k8s-pod-002_c0009
- k8s-pod-002_c0010
- k8s-pod-002_c0011
- k8s-pod-002_c0012
- k8s-pod-002_c0013
- k8s-pod-002_c0014
- k8s-pod-002_c0015
- k8s-pod-002_c0016
- k8s-pod-002_c0017
- k8s-pod-002_c0018
- k8s-pod-002_c0019
- k8s-pod-002_c0020
- k8s-pod-002_c0021
- k8s-pod-002_c0022
- k8s-pod-002_c0023
- k8s-pod-002_c0024
- k8s-pod-002_c0025
- k8s-pod-002_c0026
- k8s-pod-002_c0027
- k8s-pod-002_c0028
- k8s-pod-002_c0029
- k8s-pod-002_c0030
- k8s-pod-002_c0031
- k8s-pod-002_c0032
- k8s-pod-002_c0033
- k8s-pod-002_c0034
- k8s-pod-002_c0035
- k8s-pod-002_c0036
- k8s-pod-002_c0037
- k8s-pod-002_c0038
- k8s-pod-002_c0039
- k8s-pod-002_c0040
- k8s-pod-002_c0041
- k8s-pod-002_c0042
- k8s-pod-002_c0043
- k8s-pod-002_c0044
- k8s-pod-002_c0045
- k8s-pod-002_c0046
- k8s-pod-002_c0047
- k8s-pod-002_c0048
- k8s-pod-002_c0049
- k8s-pod-002_c0050
- k8s-pod-002_c0051
- k8s-pod-002_c0052
last_compiled: '2026-11-23T14:09:05.285604+00:00'
---

## Overview
Kubernetes Pod Lifecycle operational reference and configuration parameters.

## Invariants & Rules

Pod Lifecycle

This page describes the lifecycle of a Pod. Pods follow a defined lifecycle, starting
in the Pending phase, moving through Running if at least one
of its primary containers starts OK, and then through either the Succeeded or
Failed phases depending on whether any container in the Pod terminated in failure.

While a Pod runs, the kubelet manages containers and translates the Pod's spec
for the container runtime. The kubelet also manages executing
probes that track the health of your application.

Like individual application containers, Pods are considered to be relatively
ephemeral (rather than durable) entities. Pods are created, assigned a unique
ID (UID), and scheduled
to run on nodes where they remain until termination (according to restart policy) or
deletion.
If a Node dies, the Pods running on (or scheduled
to run on) that node are marked for deletion. The control
plane marks the Pods for removal after a timeout period.

Pod lifetime

Pod lifetime

While a Pod is running, the kubelet is able to restart containers to handle
some kind of faults. Within a Pod, Kubernetes tracks different container
states and determines what action to take to make the Pod
healthy again. This is done in a polling
loop that periodically reconciles the
desired state (a Pod spec) with the actual state of the running containers.

In the Kubernetes API, Pods have both a specification and an actual status. The
status for a Pod object consists of a set of Pod conditions.
You can also inject custom readiness information into the
condition data for a Pod, if that is useful to your application.

Pods are only scheduled once in their lifetime;
assigning a Pod to a specific node is called binding, and the process of selecting
which node to use is called scheduling.
Once a Pod has been scheduled and is bound to a node, Kubernetes tries
to run that Pod on the node. The Pod runs on that node until it stops, or until the Pod
is terminated; if Kubernetes isn't able to start the Pod on the selected
node (for example, if the node crashes before the Pod starts), then that particular Pod
never starts.

You can use Pod Scheduling Readiness
to delay scheduling for a Pod until all its scheduling gates are removed. For example,
you might want to define a set of Pods but only trigger scheduling once all the Pods
have been created.

Pods and fault recovery

If one of the containers in the Pod fails, then Kubernetes may try to restart that
specific container.
Read How Pods handle problems with containers to learn more.

Pods can however fail in a way that the cluster cannot recover from, and in that case
Kubernetes does not attempt to heal the Pod further; instead, Kubernetes deletes the
Pod and relies on other components to provide automatic healing.

If a Pod is scheduled to a node and that
node then fails, the Pod is treated as unhealthy and Kubernetes eventually deletes the Pod.
A Pod won't survive an eviction due to
a lack of resources or Node maintenance.

Kubernetes uses a higher-level abstraction, called a
controller, that handles the work of
managing the relatively disposable Pod instances.

A given Pod (as defined by a UID) is never "rescheduled" to a different node; instead,
that Pod can be replaced by a new, near-identical Pod. If you make a replacement Pod, it can
even have same name (as in .metadata.name) that the old Pod had, but the replacement
would have a different .metadata.uid from the old Pod.

Kubernetes does not guarantee that a replacement for an existing Pod would be scheduled to
the same node as the old Pod that was being replaced.

Associated lifetimes

When something is said to have the same lifetime as a Pod, such as a
volume,
that means that the thing exists as long as that specific Pod (with that exact UID)
exists. If that Pod is deleted for any reason, and even if an identical replacement
is created, the related thing (a volume, in this example) is also destroyed and
created anew.

Figure 1.

A multi-container Pod that contains a file puller sidecar and a web server. The Pod uses an ephemeral emptyDir volume for shared storage between the containers.

Pod phase

A Pod's status field is a
PodStatus
object, which has a phase field.

Pod phase

A Pod's status field is a
PodStatus
object, which has a phase field.

The phase of a Pod is a simple, high-level summary of where the Pod is in its
lifecycle. The phase is not intended to be a comprehensive rollup of observations
of container or Pod state, nor is it intended to be a comprehensive state machine.

The number and meanings of Pod phase values are tightly guarded.
Other than what is documented here, nothing should be assumed about Pods that
have a given phase value.

Here are the possible values for phase:

ValueDescription

PendingThe Pod has been accepted by the Kubernetes cluster, but one or more of the containers has not been set up and made ready to run. This includes time a Pod spends waiting to be scheduled as well as the time spent downloading container images over the network.

RunningThe Pod has been bound to a node, and all of the containers have been created. At least one container is still running, or is in the process of starting or restarting.
