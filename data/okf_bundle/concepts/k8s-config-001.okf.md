---
okf_version: '0.1'
concept_id: k8s-config-001
title: Kubernetes ConfigMaps
domain: kubernetes
aliases:
- k8s-config-001
- kubernetes configmaps
related_concepts: []
source_chunks:
- k8s-config-001_c0000
- k8s-config-001_c0001
- k8s-config-001_c0002
- k8s-config-001_c0003
- k8s-config-001_c0004
- k8s-config-001_c0005
- k8s-config-001_c0006
- k8s-config-001_c0007
- k8s-config-001_c0008
- k8s-config-001_c0009
- k8s-config-001_c0010
- k8s-config-001_c0011
- k8s-config-001_c0012
- k8s-config-001_c0013
- k8s-config-001_c0014
- k8s-config-001_c0015
- k8s-config-001_c0016
last_compiled: '2026-11-23T14:09:05.273141+00:00'
---

## Overview
Kubernetes ConfigMaps operational reference and configuration parameters.

## Invariants & Rules

ConfigMaps

A ConfigMap is an API object used to store non-confidential data in key-value pairs.
Pods can consume ConfigMaps as
environment variables, command-line arguments, or as configuration files in a
volume.

A ConfigMap allows you to decouple environment-specific configuration from your container images, so that your applications are easily portable.

Caution:
ConfigMap does not provide secrecy or encryption.
If the data you want to store are confidential, use a
Secret rather than a ConfigMap,
or use additional (third party) tools to keep your data private.

Motivation

Use a ConfigMap for setting configuration data separately from application code.

Motivation

Use a ConfigMap for setting configuration data separately from application code.

For example, imagine that you are developing an application that you can run on your
own computer (for development) and in the cloud (to handle real traffic).
You write the code to look in an environment variable named DATABASE_HOST.
Locally, you set that variable to localhost. In the cloud, you set it to
refer to a Kubernetes Service
that exposes the database component to your cluster.
This lets you fetch a container image running in the cloud and
debug the exact same code locally if needed.

Note:
A ConfigMap is not designed to hold large chunks of data. The data stored in a
ConfigMap cannot exceed 1 MiB. If you need to store settings that are
larger than this limit, you may want to consider mounting a volume or use a
separate database or file service.

ConfigMap object

ConfigMap object

A ConfigMap is an API object
that lets you store configuration for other objects to use. Unlike most
Kubernetes objects that have a spec, a ConfigMap has data and binaryData
fields. These fields accept key-value pairs as their values. Both the data
field and the binaryData are optional. The data field is designed to
contain UTF-8 strings while the binaryData field is designed to
contain binary data as base64-encoded strings.

The name of a ConfigMap must be a valid
DNS subdomain name.

Each key under the data or the binaryData field must consist of
alphanumeric characters, -, _ or .. The keys stored in data must not
overlap with the keys in the binaryData field.

Starting from v1.19, you can add an immutable field to a ConfigMap
definition to create an immutable ConfigMap.

ConfigMaps and Pods

Starting from v1.19, you can add an immutable field to a ConfigMap
definition to create an immutable ConfigMap.

ConfigMaps and Pods

You can write a Pod spec that refers to a ConfigMap and configures the container(s)
in that Pod based on the data in the ConfigMap. The Pod and the ConfigMap must be in
the same namespace.

Note:
The spec of a static Pod cannot refer to a ConfigMap
or any other API objects.

Here's an example ConfigMap that has some keys with single values,
and other keys where the value looks like a fragment of a configuration
format.

```
apiVersion: v1
kind: ConfigMap
metadata:
  name: game-demo
data:
  # property-like keys; each key maps to a simple value
  player_initial_lives: "3"
  ui_properties_file_name: "user-interface.properties"

  # file-like keys
  game.properties: |
    enemy.types=aliens,monsters
    player.maximum-lives=5
  user-interface.properties: |
    color.good=purple
    color.bad=yellow
    allow.textmode=true

```

There are four different ways that you can use a ConfigMap to configure
a container inside a Pod:

Inside a container command and args

Environment variables for a container

Add a file in read-only volume, for the application to read

Write code to run inside the Pod that uses the Kubernetes API to read a ConfigMap

These different methods lend themselves to different ways of modeling
the data being consumed.
For the first three methods, the
kubelet uses the data from
the ConfigMap when it launches container(s) for a Pod.

The fourth method means you have to write code to read the ConfigMap and its data.
However, because you're using the Kubernetes API directly, your application can
subscribe to get updates whenever the ConfigMap changes, and react
when that happens. By accessing the Kubernetes API directly, this
technique also lets you access a ConfigMap in a different namespace.

Here's an example Pod that uses values from game-demo to configure a Pod:

Here's an example Pod that uses values from game-demo to configure a Pod:

configmap/configure-pod.yaml
