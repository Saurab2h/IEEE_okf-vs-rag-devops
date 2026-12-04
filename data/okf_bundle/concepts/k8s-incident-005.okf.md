---
okf_version: '0.1'
concept_id: k8s-incident-005
title: Kubernetes Debug Services
domain: kubernetes
aliases:
- k8s-incident-005
- kubernetes debug services
related_concepts: []
source_chunks:
- k8s-incident-005_c0000
- k8s-incident-005_c0001
- k8s-incident-005_c0002
- k8s-incident-005_c0003
- k8s-incident-005_c0004
- k8s-incident-005_c0005
- k8s-incident-005_c0006
- k8s-incident-005_c0007
- k8s-incident-005_c0008
- k8s-incident-005_c0009
- k8s-incident-005_c0010
- k8s-incident-005_c0011
- k8s-incident-005_c0012
- k8s-incident-005_c0013
- k8s-incident-005_c0014
- k8s-incident-005_c0015
- k8s-incident-005_c0016
- k8s-incident-005_c0017
- k8s-incident-005_c0018
- k8s-incident-005_c0019
- k8s-incident-005_c0020
- k8s-incident-005_c0021
- k8s-incident-005_c0022
- k8s-incident-005_c0023
- k8s-incident-005_c0024
- k8s-incident-005_c0025
- k8s-incident-005_c0026
- k8s-incident-005_c0027
- k8s-incident-005_c0028
last_compiled: '2026-11-23T14:09:05.282095+00:00'
---

## Overview
Kubernetes Debug Services operational reference and configuration parameters.

## Invariants & Rules

Debug Services

An issue that comes up rather frequently for new installations of Kubernetes is
that a Service is not working properly. You've run your Pods through a
Deployment (or other workload controller) and created a Service, but you
get no response when you try to access it. This document will hopefully help
you to figure out what's going wrong.

Running commands in a Pod

For many steps here you will want to see what a Pod running in the cluster
sees. The simplest way to do this is to run an interactive busybox Pod:

```
kubectl run -it --rm --restart=Never busybox --image=registry.k8s.io/busybox:1.27.2 sh

```

Note:
If you don't see a command prompt, try pressing enter.

If you already have a running Pod that you prefer to use, you can run a
command in it using:

```
kubectl exec <POD-NAME> -c <CONTAINER-NAME> -- <COMMAND>

```

Setup

```
kubectl exec <POD-NAME> -c <CONTAINER-NAME> -- <COMMAND>

```

Setup

For the purposes of this walk-through, let's run some Pods. Since you're
probably debugging your own Service you can substitute your own details, or you
can follow along and get a second data point.

```
kubectl create deployment hostnames --image=registry.k8s.io/serve_hostname

```

```
deployment.apps/hostnames created

```

kubectl commands will print the type and name of the resource created or mutated, which can then be used in subsequent commands.

Let's scale the deployment to 3 replicas.

```
kubectl scale deployment hostnames --replicas=3

```

```
deployment.apps/hostnames scaled

```

Note that this is the same as if you had started the Deployment with the following
YAML:

```
deployment.apps/hostnames scaled

```

Note that this is the same as if you had started the Deployment with the following
YAML:

```
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: hostnames
  name: hostnames
spec:
  selector:
    matchLabels:
      app: hostnames
  replicas: 3
  template:
    metadata:
      labels:
        app: hostnames
    spec:
      containers:
      - name: hostnames
        image: registry.k8s.io/serve_hostname

```

The label "app" is automatically set by kubectl create deployment to the name of the
Deployment.

You can confirm your Pods are running:

```
kubectl get pods -l app=hostnames

```

```
NAME                        READY     STATUS    RESTARTS   AGE
hostnames-632524106-bbpiw   1/1       Running   0          2m
hostnames-632524106-ly40y   1/1       Running   0          2m
hostnames-632524106-tlaok   1/1       Running   0          2m

```

You can also confirm that your Pods are serving. You can get the list of
Pod IP addresses and test them directly.

```
kubectl get pods -l app=hostnames \
    -o go-template='{{range .items}}{{.status.podIP}}{{"\n"}}{{end}}'

```

```
10.244.0.5
10.244.0.6
10.244.0.7

```

The example container used for this walk-through serves its own hostname
via HTTP on port 9376, but if you are debugging your own app, you'll want to
use whatever port number your Pods are listening on.

From within a pod:

```
for ep in 10.244.0.5:9376 10.244.0.6:9376 10.244.0.7:9376; do
    wget -qO- $ep
done

```

This should produce something like:

```
hostnames-632524106-bbpiw
hostnames-632524106-ly40y
hostnames-632524106-tlaok

```

This should produce something like:

```
hostnames-632524106-bbpiw
hostnames-632524106-ly40y
hostnames-632524106-tlaok

```

If you are not getting the responses you expect at this point, your Pods
might not be healthy or might not be listening on the port you think they are.
You might find kubectl logs to be useful for seeing what is happening, or
perhaps you need to kubectl exec directly into your Pods and debug from
there.

Assuming everything has gone to plan so far, you can start to investigate why
your Service doesn't work.

Does the Service exist?

The astute reader will have noticed that you did not actually create a Service
yet - that is intentional. This is a step that sometimes gets forgotten, and
is the first thing to check.

What would happen if you tried to access a non-existent Service? If
you have another Pod that consumes this Service by name you would get
something like:

```
wget -O- hostnames

```

```
wget -O- hostnames

```

```
Resolving hostnames (hostnames)... failed: Name or service not known.
wget: unable to resolve host address 'hostnames'

```

The first thing to check is whether that Service actually exists:

```
kubectl get svc hostnames

```

```
No resources found.
Error from server (NotFound): services "hostnames" not found

```

Let's create the Service. As before, this is for the walk-through - you can
use your own Service's details here.

```
kubectl expose deployment hostnames --port=80 --target-port=9376

```

```
service/hostnames exposed

```

And read it back:

```
kubectl get svc hostnames

```

```
NAME        TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
hostnames   ClusterIP   10.0.1.175   <none>        80/TCP    5s

```

Now you know that the Service exists.

As before, this is the same as if you had started the Service with YAML:
