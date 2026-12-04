---
okf_version: '0.1'
concept_id: k8s-svc-002
title: Kubernetes Ingress
domain: kubernetes
aliases:
- k8s-svc-002
- kubernetes ingress
related_concepts: []
source_chunks:
- k8s-svc-002_c0000
- k8s-svc-002_c0001
- k8s-svc-002_c0002
- k8s-svc-002_c0003
- k8s-svc-002_c0004
- k8s-svc-002_c0005
- k8s-svc-002_c0006
- k8s-svc-002_c0007
- k8s-svc-002_c0008
- k8s-svc-002_c0009
- k8s-svc-002_c0010
- k8s-svc-002_c0011
- k8s-svc-002_c0012
- k8s-svc-002_c0013
- k8s-svc-002_c0014
- k8s-svc-002_c0015
- k8s-svc-002_c0016
- k8s-svc-002_c0017
- k8s-svc-002_c0018
- k8s-svc-002_c0019
- k8s-svc-002_c0020
- k8s-svc-002_c0021
- k8s-svc-002_c0022
- k8s-svc-002_c0023
- k8s-svc-002_c0024
- k8s-svc-002_c0025
- k8s-svc-002_c0026
- k8s-svc-002_c0027
- k8s-svc-002_c0028
- k8s-svc-002_c0029
- k8s-svc-002_c0030
- k8s-svc-002_c0031
- k8s-svc-002_c0032
last_compiled: '2026-11-23T14:09:05.293646+00:00'
---

## Overview
Kubernetes Ingress operational reference and configuration parameters.

## Invariants & Rules

Ingress

Make your HTTP (or HTTPS) network service available using a protocol-aware configuration mechanism, that understands web concepts like URIs, hostnames, paths, and more. The Ingress concept lets you map traffic to different backends based on rules you define via the Kubernetes API.

Feature state:
Stable since Kubernetes v1.19

An API object that manages external access to the services in a cluster, typically HTTP.

Ingress may provide load balancing, SSL termination and name-based virtual hosting.

Note:

The Kubernetes project recommends using Gateway instead of
Ingress.
The Ingress API has been frozen.

This means that:

The Ingress API is generally available, and is subject to the stability guarantees for generally available APIs.
The Kubernetes project has no plans to remove Ingress from Kubernetes.

The Ingress API is no longer being developed, and will have no further changes
or updates made to it.

Terminology

For clarity, this guide defines the following terms:

Terminology

For clarity, this guide defines the following terms:

Node: A worker machine in Kubernetes, part of a cluster.

Cluster: A set of Nodes that run containerized applications managed by Kubernetes.
For this example, and in most common Kubernetes deployments, nodes in the cluster
are not part of the public internet.

Edge router: A router that enforces the firewall policy for your cluster. This
could be a gateway managed by a cloud provider or a physical piece of hardware.

Cluster network: A set of links, logical or physical, that facilitate communication
within a cluster according to the Kubernetes networking model.

Service: A Kubernetes Service that identifies
a set of Pods using label selectors.
Unless mentioned otherwise, Services are assumed to have virtual IPs only routable within the cluster network.

What is Ingress?

What is Ingress?

Ingress
exposes HTTP and HTTPS routes from outside the cluster to
services within the cluster.
Traffic routing is controlled by rules defined on the Ingress resource.

Here is a simple example where an Ingress sends all its traffic to one Service:

Figure. Ingress

An Ingress may be configured to give Services externally-reachable URLs,
load balance traffic, terminate SSL / TLS, and offer name-based virtual hosting.
An Ingress controller
is responsible for fulfilling the Ingress, usually with a load balancer, though
it may also configure your edge router or additional frontends to help handle the traffic.

An Ingress does not expose arbitrary ports or protocols. Exposing services other than HTTP and HTTPS to the internet typically
uses a service of type Service.Type=NodePort or
Service.Type=LoadBalancer.

Prerequisites

You must have an Ingress controller
to satisfy an Ingress. Only creating an Ingress resource has no effect.

Prerequisites

You must have an Ingress controller
to satisfy an Ingress. Only creating an Ingress resource has no effect.

You can choose from a number of Ingress controllers.

Ideally, all Ingress controllers should fit the reference specification. In reality, the various Ingress
controllers operate slightly differently.

Note:
Make sure you review your Ingress controller's documentation to understand the caveats of choosing it.

The Ingress resource

A minimal Ingress resource example:

service/networking/minimal-ingress.yaml

```
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: minimal-ingress
spec:
  ingressClassName: nginx-example
  rules:
  - http:
      paths:
      - path: /testpath
        pathType: Prefix
        backend:
          service:
            name: test
            port:
              number: 80

```

An Ingress needs apiVersion, kind, metadata and spec fields.
The name of an Ingress object must be a valid
DNS subdomain name.
For general information about working with config files, see
deploying applications,
configuring containers,
managing resources.
Ingress controllers frequently use annotations to configure behavior.
Review the documentation for your choice of ingress controller to learn which annotations are expected and / or supported.

The Ingress spec
has all the information needed to configure a load balancer or proxy server. Most importantly, it
contains a list of rules matched against all incoming requests. Ingress resource only supports rules
for directing HTTP(S) traffic.

If the ingressClassName is omitted, a default Ingress class
should be defined.

If the ingressClassName is omitted, a default Ingress class
should be defined.

Some ingress controllers work even without the definition of a
default IngressClass. Even if you use an ingress controller that is able
to operate without any IngressClass, the Kubernetes project still recommends
that you define a default IngressClass.

Ingress rules

Each HTTP rule contains the following information:

An optional host. In this example, no host is specified, so the rule applies to all inbound
HTTP traffic through the IP address specified. If a host is provided (for example,
foo.bar.com), the rules apply to that host.

A list of paths (for example, /testpath), each of which has an associated
backend defined with a service.name and a service.port.name or
service.port.number. Both the host and path must match the content of an
incoming request before the load balancer directs traffic to the referenced
Service.
