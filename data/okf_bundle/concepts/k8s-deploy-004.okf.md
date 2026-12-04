---
okf_version: '0.1'
concept_id: k8s-deploy-004
title: Kubernetes StatefulSets
domain: kubernetes
aliases:
- k8s-deploy-004
- kubernetes statefulsets
related_concepts: []
source_chunks:
- k8s-deploy-004_c0000
- k8s-deploy-004_c0001
- k8s-deploy-004_c0002
- k8s-deploy-004_c0003
- k8s-deploy-004_c0004
- k8s-deploy-004_c0005
- k8s-deploy-004_c0006
- k8s-deploy-004_c0007
- k8s-deploy-004_c0008
- k8s-deploy-004_c0009
- k8s-deploy-004_c0010
- k8s-deploy-004_c0011
- k8s-deploy-004_c0012
- k8s-deploy-004_c0013
- k8s-deploy-004_c0014
- k8s-deploy-004_c0015
- k8s-deploy-004_c0016
- k8s-deploy-004_c0017
- k8s-deploy-004_c0018
- k8s-deploy-004_c0019
- k8s-deploy-004_c0020
- k8s-deploy-004_c0021
- k8s-deploy-004_c0022
- k8s-deploy-004_c0023
- k8s-deploy-004_c0024
- k8s-deploy-004_c0025
- k8s-deploy-004_c0026
- k8s-deploy-004_c0027
- k8s-deploy-004_c0028
- k8s-deploy-004_c0029
- k8s-deploy-004_c0030
- k8s-deploy-004_c0031
- k8s-deploy-004_c0032
last_compiled: '2026-11-23T14:09:05.277386+00:00'
---

## Overview
Kubernetes StatefulSets operational reference and configuration parameters.

## Invariants & Rules

StatefulSets

A StatefulSet runs a group of Pods, and maintains a sticky identity for each of those Pods. This is useful for managing applications that need persistent storage or a stable, unique network identity.

StatefulSet is the workload API object used to manage stateful applications.

Manages the deployment and scaling of a set of Pods, and provides guarantees about the ordering and uniqueness of these Pods.

Like a Deployment, a StatefulSet manages Pods that are based on an identical container spec. Unlike a Deployment, a StatefulSet maintains a sticky identity for each of its Pods. These pods are created from the same spec, but are not interchangeable: each has a persistent identifier that it maintains across any rescheduling.

If you want to use storage volumes to provide persistence for your workload, you can use a StatefulSet as part of the solution. Although individual Pods in a StatefulSet are susceptible to failure, the persistent Pod identifiers make it easier to match existing volumes to the new Pods that replace any that have failed.

Using StatefulSets

StatefulSets are valuable for applications that require one or more of the
following:

Stable, unique network identifiers.

Stable, persistent storage.

Ordered, graceful deployment and scaling.

Ordered, automated rolling updates.

In the above, stable is synonymous with persistence across Pod (re)scheduling.
If an application doesn't require any stable identifiers or ordered deployment,
deletion, or scaling, you should deploy your application using a workload object
that provides a set of stateless replicas.
Deployment or
ReplicaSet may be better suited to your stateless needs.

Limitations

Limitations

The storage for a given Pod must either be provisioned by a
PersistentVolume Provisioner
based on the requested storage class, or pre-provisioned by an admin.

Deleting and/or scaling a StatefulSet down will not delete the volumes associated with the
StatefulSet. This is done to ensure data safety, which is generally more valuable than an
automatic purge of all related StatefulSet resources.

StatefulSets currently require a Headless Service
to be responsible for the network identity of the Pods. You are responsible for creating this
Service.

StatefulSets do not provide any guarantees on the termination of pods when a StatefulSet is
deleted. To achieve ordered and graceful termination of the pods in the StatefulSet, it is
possible to scale the StatefulSet down to 0 prior to deletion.

When using Rolling Updates with the default
Pod Management Policy (OrderedReady),
it's possible to get into a broken state that requires
manual intervention to repair.

Components

Components

The example below demonstrates the components of a StatefulSet.

controllers/statefulset.yaml

Components

The example below demonstrates the components of a StatefulSet.

controllers/statefulset.yaml

```
apiVersion: v1
kind: Service
metadata:
  name: nginx
  labels:
    app: nginx
spec:
  ports:
  - port: 80
    name: web
  clusterIP: None
  selector:
    app: nginx
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: web
spec:
  selector:
    matchLabels:
      app: nginx # has to match .spec.template.metadata.labels
  serviceName: "nginx"
  replicas: 3 # by default is 1
  minReadySeconds: 10 # by default is 0
  template:
    metadata:
      labels:
        app: nginx # has to match .spec.selector.matchLabels
    spec:
      terminationGracePeriodSeconds: 10
      containers:
      - name: nginx
        image: registry.k8s.io/nginx-slim:0.24
        ports:
        - containerPort: 80
          name: web
        volumeMounts:
        - name: www
          mountPath: /usr/share/nginx/html
  volumeClaimTemplates:
  - metadata:
      name: www
    spec:
      accessModes: [ "ReadWriteOnce" ]
      storageClassName: "my-storage-class"
      resources:
        requests:
          storage: 1Gi

```

Note:
This example uses the ReadWriteOnce access mode, for simplicity. For
production use, the Kubernetes project recommends using the ReadWriteOncePod
access mode instead.

In the above example:

A Headless Service, named nginx, is used to control the network domain.

The StatefulSet, named web, has a Spec that indicates that 3 replicas of the nginx container will be launched in unique Pods.

The volumeClaimTemplates will provide stable storage using
PersistentVolumes provisioned by a
PersistentVolume Provisioner.

The name of a StatefulSet object must be a valid
DNS label.

Pod Selector

You must set the .spec.selector field of a StatefulSet to match the labels of its
.spec.template.metadata.labels. Failing to specify a matching Pod Selector will result in a
validation error during StatefulSet creation.

Volume Claim Templates

You can set the .spec.volumeClaimTemplates field to create a
PersistentVolumeClaim.
This will provide stable storage to the StatefulSet if either:
