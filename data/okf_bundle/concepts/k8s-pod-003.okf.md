---
okf_version: '0.1'
concept_id: k8s-pod-003
title: Kubernetes Liveness, Readiness and Startup Probes
domain: kubernetes
aliases:
- k8s-pod-003
- kubernetes liveness, readiness and startup probes
related_concepts: []
source_chunks:
- k8s-pod-003_c0000
- k8s-pod-003_c0001
- k8s-pod-003_c0002
- k8s-pod-003_c0003
- k8s-pod-003_c0004
- k8s-pod-003_c0005
- k8s-pod-003_c0006
- k8s-pod-003_c0007
- k8s-pod-003_c0008
- k8s-pod-003_c0009
- k8s-pod-003_c0010
- k8s-pod-003_c0011
- k8s-pod-003_c0012
- k8s-pod-003_c0013
- k8s-pod-003_c0014
- k8s-pod-003_c0015
- k8s-pod-003_c0016
- k8s-pod-003_c0017
- k8s-pod-003_c0018
- k8s-pod-003_c0019
- k8s-pod-003_c0020
- k8s-pod-003_c0021
- k8s-pod-003_c0022
last_compiled: '2026-11-23T14:09:05.286605+00:00'
---

## Overview
Kubernetes Liveness, Readiness and Startup Probes operational reference and configuration parameters.

## Invariants & Rules

Configure Liveness, Readiness and Startup Probes

This page shows how to configure liveness, readiness and startup probes for
containers.

For more information about probes, see
Liveness, Readiness and Startup Probes.

Before you begin

You need to have a Kubernetes cluster, and the kubectl command-line tool must
be configured to communicate with your cluster. It is recommended to run this tutorial on a cluster with at least two nodes that are not acting as control plane hosts. If you do not already have a
cluster, you can create one by using
minikube
or you can use one of these Kubernetes playgrounds:

iximiuz Labs

Killercoda

KodeKloud

Define a liveness command

Many applications running for long periods of time eventually transition to
broken states, and cannot recover except by being restarted. Kubernetes provides
liveness probes to detect and remedy such situations.

In this exercise, you create a Pod that runs a container based on the
registry.k8s.io/busybox:1.27.2 image. Here is the configuration file for the Pod:

pods/probe/exec-liveness.yaml

```
apiVersion: v1
kind: Pod
metadata:
  labels:
    test: liveness
  name: liveness-exec
spec:
  containers:
  - name: liveness
    image: registry.k8s.io/busybox:1.27.2
    args:
    - /bin/sh
    - -c
    - touch /tmp/healthy; sleep 30; rm -f /tmp/healthy; sleep 600
    livenessProbe:
      exec:
        command:
        - cat
        - /tmp/healthy
      initialDelaySeconds: 5
      periodSeconds: 5

```

In the configuration file, you can see that the Pod has a single Container.
The periodSeconds field specifies that the kubelet should perform a liveness
probe every 5 seconds. The initialDelaySeconds field tells the kubelet that it
should wait 5 seconds before performing the first probe. To perform a probe, the
kubelet executes the command cat /tmp/healthy in the target container. If the
command succeeds, it returns 0, and the kubelet considers the container to be alive and
healthy. If the command returns a non-zero value, the kubelet kills the container
and restarts it.

When the container starts, it executes this command:

```
/bin/sh -c "touch /tmp/healthy; sleep 30; rm -f /tmp/healthy; sleep 600"

```

For the first 30 seconds of the container's life, there is a /tmp/healthy file.
So during the first 30 seconds, the command cat /tmp/healthy returns a success
code. After 30 seconds, cat /tmp/healthy returns a failure code.

Create the Pod:

Create the Pod:

```
kubectl apply -f https://k8s.io/examples/pods/probe/exec-liveness.yaml

```

Within 30 seconds, view the Pod events:

```
kubectl describe pod liveness-exec

```

The output indicates that no liveness probes have failed yet:

```
Type    Reason     Age   From               Message
----    ------     ----  ----               -------
Normal  Scheduled  11s   default-scheduler  Successfully assigned default/liveness-exec to node01
Normal  Pulling    9s    kubelet, node01    Pulling image "registry.k8s.io/busybox:1.27.2"
Normal  Pulled     7s    kubelet, node01    Successfully pulled image "registry.k8s.io/busybox:1.27.2"
Normal  Created    7s    kubelet, node01    Created container liveness
Normal  Started    7s    kubelet, node01    Started container liveness

```

After 35 seconds, view the Pod events again:

```
kubectl describe pod liveness-exec

```

After 35 seconds, view the Pod events again:

```
kubectl describe pod liveness-exec

```

At the bottom of the output, there are messages indicating that the liveness
probes have failed, and the failed containers have been killed and recreated.

```
Type     Reason     Age                From               Message
----     ------     ----               ----               -------
Normal   Scheduled  57s                default-scheduler  Successfully assigned default/liveness-exec to node01
Normal   Pulling    55s                kubelet, node01    Pulling image "registry.k8s.io/busybox:1.27.2"
Normal   Pulled     53s                kubelet, node01    Successfully pulled image "registry.k8s.io/busybox:1.27.2"
Normal   Created    53s                kubelet, node01    Created container liveness
Normal   Started    53s                kubelet, node01    Started container liveness
Warning  Unhealthy  10s (x3 over 20s)  kubelet, node01    Liveness probe failed: cat: can't open '/tmp/healthy': No such file or directory
Normal   Killing    10s                kubelet, node01    Container liveness failed liveness probe, will be restarted

```

Wait another 30 seconds, and verify that the container has been restarted:
