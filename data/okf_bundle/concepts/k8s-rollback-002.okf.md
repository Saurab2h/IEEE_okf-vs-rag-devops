---
okf_version: '0.1'
concept_id: k8s-rollback-002
title: kubectl rollout Command Reference
domain: kubernetes
aliases:
- k8s-rollback-002
- kubectl rollout command reference
related_concepts: []
source_chunks:
- k8s-rollback-002_c0000
- k8s-rollback-002_c0001
- k8s-rollback-002_c0002
- k8s-rollback-002_c0003
- k8s-rollback-002_c0004
- k8s-rollback-002_c0005
last_compiled: '2026-11-23T14:09:05.289724+00:00'
---

## Overview
kubectl rollout Command Reference operational reference and configuration parameters.

## Invariants & Rules

kubectl rollout

Manage the rollout of a resource

Synopsis

Manage the rollout of one or many resources.

Valid resource types include:

deployments

daemonsets

statefulsets

```
kubectl rollout SUBCOMMAND

```

Examples

```
  # Rollback to the previous deployment
  kubectl rollout undo deployment/abc
  
  # Check the rollout status of a daemonset
  kubectl rollout status daemonset/foo
  
  # Restart a deployment
  kubectl rollout restart deployment/abc
  
  # Restart deployments with the 'app=nginx' label
  kubectl rollout restart deployment --selector=app=nginx

```

Options

-h, --help

help for rollout

Parent Options Inherited

--as string

Username to impersonate for the operation. User could be a regular user or a service account in a namespace.

--as-group strings

Group to impersonate for the operation, this flag can be repeated to specify multiple groups.

--as-uid string

UID to impersonate for the operation.

--as-user-extra strings

--as-uid string

UID to impersonate for the operation.

--as-user-extra strings

User extras to impersonate for the operation, this flag can be repeated to specify multiple values for the same key.

--cache-dir string     Default: "$HOME/.kube/cache"

Default cache directory

--certificate-authority string

Path to a cert file for the certificate authority

--client-certificate string

Path to a client certificate file for TLS

--client-key string

Path to a client key file for TLS

--cluster string

The name of the kubeconfig cluster to use

--context string

The name of the kubeconfig context to use

--disable-compression

If true, opt-out of response compression for all requests to the server

--insecure-skip-tls-verify

If true, the server's certificate will not be checked for validity. This will make your HTTPS connections insecure

--kubeconfig string

Path to the kubeconfig file to use for CLI requests.

--kuberc string

--kubeconfig string

Path to the kubeconfig file to use for CLI requests.

--kuberc string

Path to the kuberc file to use for preferences. This can be disabled by exporting KUBECTL_KUBERC=false feature gate or turning off the feature KUBERC=off.

--match-server-version

Require server version to match client version

-n, --namespace string

If present, the namespace scope for this CLI request

--password string

Password for basic authentication to the API server

--profile string     Default: "none"

Name of profile to capture. One of (none|cpu|heap|goroutine|threadcreate|block|mutex|trace)

--profile-output string     Default: "profile.pprof"

Name of the file to write the profile to

--proxy-url string

Proxy URL to use for requests to the API server

--request-timeout string     Default: "0"

--proxy-url string

Proxy URL to use for requests to the API server

--request-timeout string     Default: "0"

The length of time to wait before giving up on a single server request. Non-zero values should contain a corresponding time unit (e.g. 1s, 2m, 3h). A value of zero means don't timeout requests.

-s, --server string

The address and port of the Kubernetes API server

--storage-driver-buffer-duration duration     Default: 1m0s

Writes in the storage driver will be buffered for this duration, and committed to the non memory backends as a single transaction

--storage-driver-db string     Default: "cadvisor"

database name

--storage-driver-host string     Default: "localhost:8086"

database host:port

--storage-driver-password string     Default: "root"

database password

--storage-driver-secure

use secure connection with database

--storage-driver-table string     Default: "stats"

table name

--storage-driver-user string     Default: "root"

database username

--storage-driver-table string     Default: "stats"

table name

--storage-driver-user string     Default: "root"

database username

--tls-server-name string

Server name to use for server certificate validation. If it is not provided, the hostname used to contact the server is used

--token string

Bearer token for authentication to the API server

--user string

The name of the kubeconfig user to use

--username string

Username for basic authentication to the API server

--version version[=true]

--version, --version=raw prints version information and quits; --version=vX.Y.Z... sets the reported version

--warnings-as-errors

Treat warnings received from the server as errors and exit with a non-zero exit code

See Also

kubectl - kubectl controls the Kubernetes cluster manager

kubectl rollout history - View rollout history

kubectl rollout pause - Mark the provided resource as paused

kubectl rollout restart - Restart a resource

kubectl rollout resume - Resume a paused resource

kubectl rollout restart - Restart a resource

kubectl rollout resume - Resume a paused resource

kubectl rollout status - Show the status of the rollout

kubectl rollout undo - Undo a previous rollout

Feedback

Was this page helpful?
Yes
No
Thanks for the feedback. If you have a specific, answerable question about how to use Kubernetes, ask it on
Stack Overflow.
Open an issue in the GitHub Repository if you want to
report a problem
or
suggest an improvement.

Last modified August 26, 2026 at 11:17 PM PST: Update the kubectl reference for v1.37 (43d4354c0d)

This page is automatically generated.

If you plan to report an issue with this page, mention that the page is auto-generated in your issue description. The fix may need to happen elsewhere in the Kubernetes project.
