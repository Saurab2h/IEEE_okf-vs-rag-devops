---
okf_version: '0.1'
concept_id: k8s-pod-001
title: Kubernetes Pods
domain: kubernetes
aliases:
- k8s-pod-001
- kubernetes pods
related_concepts: []
source_chunks:
- k8s-pod-001_c0000
- k8s-pod-001_c0001
- k8s-pod-001_c0002
- k8s-pod-001_c0003
- k8s-pod-001_c0004
- k8s-pod-001_c0005
- k8s-pod-001_c0006
- k8s-pod-001_c0007
- k8s-pod-001_c0008
- k8s-pod-001_c0009
- k8s-pod-001_c0010
- k8s-pod-001_c0011
- k8s-pod-001_c0012
- k8s-pod-001_c0013
- k8s-pod-001_c0014
- k8s-pod-001_c0015
- k8s-pod-001_c0016
- k8s-pod-001_c0017
- k8s-pod-001_c0018
- k8s-pod-001_c0019
- k8s-pod-001_c0020
- k8s-pod-001_c0021
- k8s-pod-001_c0022
- k8s-pod-001_c0023
- k8s-pod-001_c0024
- k8s-pod-001_c0025
- k8s-pod-001_c0026
last_compiled: '2026-11-23T14:09:05.284798+00:00'
---

## Overview
Kubernetes Pods operational reference and configuration parameters.

## Invariants & Rules

Pods

Pods are the smallest deployable units of computing that you can create and manage in Kubernetes.

A Pod (as in a pod of whales or pea pod) is a group of one or more
containers, with shared storage and network resources, and a specification for how to run the containers. A Pod's contents are always co-located and
co-scheduled, and run in a shared context. A Pod models an
application-specific "logical host": it contains one or more application
containers which are relatively tightly coupled.
In non-cloud contexts, applications executed on the same physical or virtual machine are analogous to cloud applications executed on the same logical host.

As well as application containers, a Pod can contain
init containers that run
during Pod startup. You can also inject
ephemeral containers
for debugging a running Pod.

What is a Pod?

Note:
You need to install a container runtime
into each node in the cluster so that Pods can run there.

What is a Pod?

Note:
You need to install a container runtime
into each node in the cluster so that Pods can run there.

The shared context of a Pod is a set of Linux namespaces, cgroups, and
potentially other facets of isolation - the same things that isolate a container. Within a Pod's context, the individual applications may have
further sub-isolations applied.

A Pod is similar to a set of containers with shared namespaces and shared filesystem volumes.

Pods in a Kubernetes cluster are used in two main ways:

Pods that run a single container. The "one-container-per-Pod" model is the
most common Kubernetes use case; in this case, you can think of a Pod as a
wrapper around a single container; Kubernetes manages Pods rather than managing
the containers directly.

Pods that run multiple containers that need to work together. A Pod can
encapsulate an application composed of
multiple co-located containers that are
tightly coupled and need to share resources. These co-located containers
form a single cohesive unit.

Grouping multiple co-located and co-managed containers in a single Pod is a
relatively advanced use case. You should use this pattern only in specific
instances in which your containers are tightly coupled.

You don't need to run multiple containers to provide replication (for resilience
or capacity); if you need multiple replicas, see
Workload management.

Using Pods

The following is an example of a Pod which consists of a container running the image nginx:1.14.2.

pods/simple-pod.yaml

```
apiVersion: v1
kind: Pod
metadata:
  name: nginx
spec:
  containers:
  - name: nginx
    image: nginx:1.14.2
    ports:
    - containerPort: 80

```

To create the Pod shown above, run the following command:

To create the Pod shown above, run the following command:

```
kubectl apply -f https://k8s.io/examples/pods/simple-pod.yaml

```

Pods are generally not created directly and are created using workload resources.
See Working with Pods for more information on how Pods are used
with workload resources.

Workload resources for managing pods

Usually you don't need to create Pods directly, even singleton Pods. Instead, create them using workload resources such as Deployment or Job.
If your Pods need to track state, consider the
StatefulSet resource.

Each Pod is meant to run a single instance of a given application. If you want to
scale your application horizontally (to provide more overall resources by running
more instances), you should use multiple Pods, one for each instance. In
Kubernetes, this is typically referred to as replication.
Replicated Pods are usually created and managed as a group by a workload resource
and its controller.

See Pods and controllers for more information on how
Kubernetes uses workload resources, and their controllers, to implement application
scaling and auto-healing.

Pods natively provide two kinds of shared resources for their constituent containers:
networking and storage.

Working with Pods

You'll rarely create individual Pods directly in Kubernetes—even singleton Pods. This
is because Pods are designed as relatively ephemeral, disposable entities. When
a Pod gets created (directly by you, or indirectly by a
controller), the new Pod is
scheduled to run on a Node in your cluster.
The Pod remains on that node until the Pod finishes execution, the Pod object is deleted,
the Pod is evicted for lack of resources, or the node fails.

Note:
Restarting a container in a Pod should not be confused with restarting a Pod. A Pod
is not a process, but an environment for running container(s). A Pod persists until
it is deleted.

The name of a Pod must be a valid
DNS subdomain
value, but this can produce unexpected results for the Pod hostname. For best compatibility,
the name should follow the more restrictive rules for a
DNS label.

Pod OS

Feature state:
Stable since Kubernetes v1.25

You should set the .spec.os.name field to either windows or linux to indicate the
operating system that the containers in that Pod require. These two are the only operating
systems supported for now by Kubernetes. In the future, this list may be expanded.
