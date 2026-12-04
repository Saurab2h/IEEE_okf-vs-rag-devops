---
okf_version: '0.1'
concept_id: k8s-svc-001
title: Kubernetes Services
domain: kubernetes
aliases:
- k8s-svc-001
- kubernetes services
related_concepts: []
source_chunks:
- k8s-svc-001_c0000
- k8s-svc-001_c0001
- k8s-svc-001_c0002
- k8s-svc-001_c0003
- k8s-svc-001_c0004
- k8s-svc-001_c0005
- k8s-svc-001_c0006
- k8s-svc-001_c0007
- k8s-svc-001_c0008
- k8s-svc-001_c0009
- k8s-svc-001_c0010
- k8s-svc-001_c0011
- k8s-svc-001_c0012
- k8s-svc-001_c0013
- k8s-svc-001_c0014
- k8s-svc-001_c0015
- k8s-svc-001_c0016
- k8s-svc-001_c0017
- k8s-svc-001_c0018
- k8s-svc-001_c0019
- k8s-svc-001_c0020
- k8s-svc-001_c0021
- k8s-svc-001_c0022
- k8s-svc-001_c0023
- k8s-svc-001_c0024
- k8s-svc-001_c0025
- k8s-svc-001_c0026
- k8s-svc-001_c0027
- k8s-svc-001_c0028
- k8s-svc-001_c0029
- k8s-svc-001_c0030
- k8s-svc-001_c0031
- k8s-svc-001_c0032
- k8s-svc-001_c0033
- k8s-svc-001_c0034
- k8s-svc-001_c0035
- k8s-svc-001_c0036
- k8s-svc-001_c0037
- k8s-svc-001_c0038
- k8s-svc-001_c0039
- k8s-svc-001_c0040
- k8s-svc-001_c0041
- k8s-svc-001_c0042
- k8s-svc-001_c0043
- k8s-svc-001_c0044
- k8s-svc-001_c0045
- k8s-svc-001_c0046
- k8s-svc-001_c0047
- k8s-svc-001_c0048
- k8s-svc-001_c0049
- k8s-svc-001_c0050
- k8s-svc-001_c0051
last_compiled: '2026-11-23T14:09:05.292694+00:00'
---

## Overview
Kubernetes Services operational reference and configuration parameters.

## Invariants & Rules

Service

Expose an application running in your cluster behind a single outward-facing endpoint, even when the workload is split across multiple backends.

In Kubernetes, a Service is a method for exposing a network application that is running as one or more
Pods in your cluster.

A key aim of Services in Kubernetes is that you don't need to modify your existing
application to use an unfamiliar service discovery mechanism.
You can run code in Pods, whether this is a code designed for a cloud-native world, or
an older app you've containerized. You use a Service to make that set of Pods available
on the network so that clients can interact with it.

If you use a Deployment to run your app,
that Deployment can create and destroy Pods dynamically. From one moment to the next,
you don't know how many of those Pods are working and healthy; you might not even know
what those healthy Pods are named.
Kubernetes Pods are created and destroyed
to match the desired state of your cluster. Pods are ephemeral resources (you should not
expect that an individual Pod is reliable and durable).

Each Pod gets its own IP address (Kubernetes expects network plugins to ensure this).
For a given Deployment in your cluster, the set of Pods running in one moment in
time could be different from the set of Pods running that application a moment later.

This leads to a problem: if some set of Pods (call them "backends") provides
functionality to other Pods (call them "frontends") inside your cluster,
how do the frontends find out and keep track of which IP address to connect
to, so that the frontend can use the backend part of the workload?

Enter Services.

Services in Kubernetes

The Service API, part of Kubernetes, is an abstraction to help you expose groups of
Pods over a network. Each Service object defines a logical set of endpoints (usually
these endpoints are Pods) along with a policy about how to make those pods accessible.

For example, consider a stateless image-processing backend which is running with
3 replicas. Those replicas are fungible—frontends do not care which backend
they use. While the actual Pods that compose the backend set may change, the
frontend clients should not need to be aware of that, nor should they need to keep
track of the set of backends themselves.

The Service abstraction enables this decoupling.

Canary deployments are a common use case for Services. To learn what's involved, follow the Deploy a Release Using a Canary Deployment tutorial.

Canary deployments are a common use case for Services. To learn what's involved, follow the Deploy a Release Using a Canary Deployment tutorial.

The set of Pods targeted by a Service is usually determined
by a selector that you
define.
To learn about other ways to define Service endpoints,
see Services without selectors.

If your workload speaks HTTP, you might choose to use an
Ingress to control how web traffic
reaches that workload.
Ingress is not a Service type, but it acts as the entry point for your
cluster. An Ingress lets you consolidate your routing rules into a single resource, so
that you can expose multiple components of your workload, running separately in your
cluster, behind a single listener.

The Gateway API for Kubernetes
provides extra capabilities beyond Ingress and Service. You can add Gateway to your cluster -
it is a family of extension APIs, implemented using
CustomResourceDefinitions -
and then use these to configure access to network services that are running in your cluster.

Cloud-native service discovery

If you're able to use Kubernetes APIs for service discovery in your application,
you can query the API server
for matching EndpointSlices. Kubernetes updates the EndpointSlices for a Service
whenever the set of Pods in a Service changes.

For non-native applications, Kubernetes offers ways to place a network port or load
balancer in between your application and the backend Pods.

Either way, your workload can use these service discovery
mechanisms to find the target it wants to connect to.

Defining a Service

Either way, your workload can use these service discovery
mechanisms to find the target it wants to connect to.

Defining a Service

A Service is an object
(the same way that a Pod or a ConfigMap is an object). You can create,
view or modify Service definitions using the Kubernetes API. Usually
you use a tool such as kubectl to make those API calls for you.

For example, suppose you have a set of Pods that each listen on TCP port 9376
and are labelled as app.kubernetes.io/name=MyApp. You can define a Service to
publish that TCP listener:

service/simple-service.yaml

```
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app.kubernetes.io/name: MyApp
  ports:
    - protocol: TCP
      port: 80
      targetPort: 9376

```

Applying this manifest creates a new Service named "my-service" with the default
ClusterIP service type. The Service
targets TCP port 9376 on any Pod with the app.kubernetes.io/name: MyApp label.
