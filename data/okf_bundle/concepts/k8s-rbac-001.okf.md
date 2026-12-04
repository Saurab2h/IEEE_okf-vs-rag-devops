---
okf_version: '0.1'
concept_id: k8s-rbac-001
title: Kubernetes RBAC Authorization
domain: kubernetes
aliases:
- k8s-rbac-001
- kubernetes rbac authorization
related_concepts: []
source_chunks:
- k8s-rbac-001_c0000
- k8s-rbac-001_c0001
- k8s-rbac-001_c0002
- k8s-rbac-001_c0003
- k8s-rbac-001_c0004
- k8s-rbac-001_c0005
- k8s-rbac-001_c0006
- k8s-rbac-001_c0007
- k8s-rbac-001_c0008
- k8s-rbac-001_c0009
- k8s-rbac-001_c0010
- k8s-rbac-001_c0011
- k8s-rbac-001_c0012
- k8s-rbac-001_c0013
- k8s-rbac-001_c0014
- k8s-rbac-001_c0015
- k8s-rbac-001_c0016
- k8s-rbac-001_c0017
- k8s-rbac-001_c0018
- k8s-rbac-001_c0019
- k8s-rbac-001_c0020
- k8s-rbac-001_c0021
- k8s-rbac-001_c0022
- k8s-rbac-001_c0023
- k8s-rbac-001_c0024
- k8s-rbac-001_c0025
- k8s-rbac-001_c0026
- k8s-rbac-001_c0027
- k8s-rbac-001_c0028
- k8s-rbac-001_c0029
- k8s-rbac-001_c0030
- k8s-rbac-001_c0031
- k8s-rbac-001_c0032
- k8s-rbac-001_c0033
- k8s-rbac-001_c0034
- k8s-rbac-001_c0035
- k8s-rbac-001_c0036
- k8s-rbac-001_c0037
- k8s-rbac-001_c0038
- k8s-rbac-001_c0039
- k8s-rbac-001_c0040
- k8s-rbac-001_c0041
- k8s-rbac-001_c0042
- k8s-rbac-001_c0043
- k8s-rbac-001_c0044
- k8s-rbac-001_c0045
- k8s-rbac-001_c0046
- k8s-rbac-001_c0047
- k8s-rbac-001_c0048
- k8s-rbac-001_c0049
- k8s-rbac-001_c0050
- k8s-rbac-001_c0051
- k8s-rbac-001_c0052
- k8s-rbac-001_c0053
- k8s-rbac-001_c0054
- k8s-rbac-001_c0055
- k8s-rbac-001_c0056
last_compiled: '2026-11-23T14:09:05.287351+00:00'
---

## Overview
Kubernetes RBAC Authorization operational reference and configuration parameters.

## Invariants & Rules

Using RBAC Authorization

Role-based access control (RBAC) is a method of regulating access to computer or
network resources based on the roles of individual users within your organization.

RBAC authorization uses the rbac.authorization.k8s.io
API group to drive authorization
decisions, allowing you to dynamically configure policies through the Kubernetes API.

To enable RBAC, start the API server
with the --authorization-config flag set to a file that includes the RBAC authorizer; for example:

```
apiVersion: apiserver.config.k8s.io/v1
kind: AuthorizationConfiguration
authorizers:
  ...
  - type: RBAC
  ...

```

Or, start the API server with
the --authorization-mode flag set to a comma-separated list that includes RBAC;
for example:

```
kube-apiserver --authorization-mode=...,RBAC --other-options --more-options

```

API objects

```
kube-apiserver --authorization-mode=...,RBAC --other-options --more-options

```

API objects

The RBAC API declares four kinds of Kubernetes object: Role, ClusterRole,
RoleBinding and ClusterRoleBinding. You can describe or amend the RBAC
objects
using tools such as kubectl, just like any other Kubernetes object.

Caution:
These objects, by design, impose access restrictions. If you are making changes
to a cluster as you learn, see
privilege escalation prevention and bootstrapping
to understand how those restrictions can prevent you making some changes.

Role and ClusterRole

An RBAC Role or ClusterRole contains rules that represent a set of permissions.
Permissions are purely additive (there are no "deny" rules).

A Role always sets permissions within a particular namespace;
when you create a Role, you have to specify the namespace it belongs in.

A Role always sets permissions within a particular namespace;
when you create a Role, you have to specify the namespace it belongs in.

ClusterRole, by contrast, is a non-namespaced resource. The resources have different names (Role
and ClusterRole) because a Kubernetes object always has to be either namespaced or not namespaced;
it can't be both.

ClusterRoles have several uses. You can use a ClusterRole to:

define permissions on namespaced resources and be granted access within individual namespace(s)

define permissions on namespaced resources and be granted access across all namespaces

define permissions on cluster-scoped resources

If you want to define a role within a namespace, use a Role; if you want to define
a role cluster-wide, use a ClusterRole.

Role example

Here's an example Role in the "default" namespace that can be used to grant read access to
pods:

access/simple-role.yaml

Role example

Here's an example Role in the "default" namespace that can be used to grant read access to
pods:

access/simple-role.yaml

```
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  namespace: default
  name: pod-reader
rules:
- apiGroups: [""] # "" indicates the core API group
  resources: ["pods"]
  verbs: ["get", "watch", "list"]

```

ClusterRole example

A ClusterRole can be used to grant the same permissions as a Role.
Because ClusterRoles are cluster-scoped, you can also use them to grant access to:

cluster-scoped resources (like nodes)

non-resource endpoints (like /healthz)

namespaced resources (like Pods), across all namespaces

For example: you can use a ClusterRole to allow a particular user to run
kubectl get pods --all-namespaces

Here is an example of a ClusterRole that can be used to grant read access to
secrets in any particular namespace,
or across all namespaces (depending on how it is bound):

access/simple-clusterrole.yaml

access/simple-clusterrole.yaml

```
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  # "namespace" omitted since ClusterRoles are not namespaced
  name: secret-reader
rules:
- apiGroups: [""]
  #
  # at the HTTP level, the name of the resource for accessing Secret
  # objects is "secrets"
  resources: ["secrets"]
  verbs: ["get", "watch", "list"]

```

The name of a Role or a ClusterRole object must be a valid
path segment name.

RoleBinding and ClusterRoleBinding

A role binding grants the permissions defined in a role to a user or set of users.
It holds a list of subjects (users, groups, or service accounts), and a reference to the
role being granted.
A RoleBinding grants permissions within a specific namespace whereas a ClusterRoleBinding
grants that access cluster-wide.

A RoleBinding may reference any Role in the same namespace. Alternatively, a RoleBinding
can reference a ClusterRole and bind that ClusterRole to the namespace of the RoleBinding.
If you want to bind a ClusterRole to all the namespaces in your cluster, you use a
ClusterRoleBinding.

The name of a RoleBinding or ClusterRoleBinding object must be a valid
path segment name.

RoleBinding examples

Here is an example of a RoleBinding that grants the "pod-reader" Role to the user "jane"
within the "default" namespace.
This allows "jane" to read pods in the "default" namespace.

access/simple-rolebinding-with-role.yaml
