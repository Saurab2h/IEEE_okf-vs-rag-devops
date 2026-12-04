---
okf_version: '0.1'
concept_id: k8s-hpa-001
title: Horizontal Pod Autoscaling
domain: kubernetes
aliases:
- k8s-hpa-001
- horizontal pod autoscaling
related_concepts: []
source_chunks:
- k8s-hpa-001_c0000
- k8s-hpa-001_c0001
- k8s-hpa-001_c0002
- k8s-hpa-001_c0003
- k8s-hpa-001_c0004
- k8s-hpa-001_c0005
- k8s-hpa-001_c0006
- k8s-hpa-001_c0007
- k8s-hpa-001_c0008
- k8s-hpa-001_c0009
- k8s-hpa-001_c0010
- k8s-hpa-001_c0011
- k8s-hpa-001_c0012
- k8s-hpa-001_c0013
- k8s-hpa-001_c0014
- k8s-hpa-001_c0015
- k8s-hpa-001_c0016
- k8s-hpa-001_c0017
- k8s-hpa-001_c0018
- k8s-hpa-001_c0019
- k8s-hpa-001_c0020
- k8s-hpa-001_c0021
- k8s-hpa-001_c0022
- k8s-hpa-001_c0023
- k8s-hpa-001_c0024
- k8s-hpa-001_c0025
- k8s-hpa-001_c0026
- k8s-hpa-001_c0027
- k8s-hpa-001_c0028
- k8s-hpa-001_c0029
- k8s-hpa-001_c0030
- k8s-hpa-001_c0031
- k8s-hpa-001_c0032
- k8s-hpa-001_c0033
- k8s-hpa-001_c0034
- k8s-hpa-001_c0035
- k8s-hpa-001_c0036
- k8s-hpa-001_c0037
- k8s-hpa-001_c0038
- k8s-hpa-001_c0039
- k8s-hpa-001_c0040
last_compiled: '2026-11-23T14:09:05.278785+00:00'
---

## Overview
Horizontal Pod Autoscaling operational reference and configuration parameters.

## Invariants & Rules

Horizontal Pod Autoscaling

In Kubernetes, a HorizontalPodAutoscaler automatically updates a workload resource (such as
a Deployment or
StatefulSet), with the
aim of automatically scaling capacity to match demand.

Horizontal scaling means that the response to increased load is to deploy more
Pods.
This is different from vertical scaling, which for Kubernetes would mean
assigning more resources (for example: memory or CPU) to the Pods that are already
running for the workload.

If the load decreases, and the number of Pods is above the configured minimum,
the HorizontalPodAutoscaler instructs the workload resource (the Deployment, StatefulSet,
or other similar resource) to scale back down.

Horizontal pod autoscaling does not apply to objects that can't be scaled (for example:
a DaemonSet.)

Horizontal pod autoscaling does not apply to objects that can't be scaled (for example:
a DaemonSet.)

The HorizontalPodAutoscaler is implemented as a Kubernetes API resource and a
controller.
The resource determines the behavior of the controller.
The horizontal pod autoscaling controller, running within the Kubernetes
control plane, periodically adjusts the
desired scale of its target (for example, a Deployment) to match observed metrics such as average
CPU utilization, average memory utilization, or any other custom metric you specify.

There is walkthrough example of using
horizontal pod autoscaling.

How does a HorizontalPodAutoscaler work?

There is walkthrough example of using
horizontal pod autoscaling.

How does a HorizontalPodAutoscaler work?

```

graph BT

hpa[HorizontalPodAutoscaler] --> scale[Scale]

subgraph rc[Deployment]
    scale
end

scale -.-> pod1[Pod 1]
scale -.-> pod2[Pod 2]
scale -.-> pod3[Pod N]

classDef hpa fill:#D5A6BD,stroke:#1E1E1D,stroke-width:1px,color:#1E1E1D;
classDef rc fill:#F9CB9C,stroke:#1E1E1D,stroke-width:1px,color:#1E1E1D;
classDef scale fill:#B6D7A8,stroke:#1E1E1D,stroke-width:1px,color:#1E1E1D;
classDef pod fill:#9FC5E8,stroke:#1E1E1D,stroke-width:1px,color:#1E1E1D;
class hpa hpa;
class rc rc;
class scale scale;
class pod1,pod2,pod3 pod

```

Figure 1. HorizontalPodAutoscaler controls the scale of a Deployment and its ReplicaSet

Figure 1. HorizontalPodAutoscaler controls the scale of a Deployment and its ReplicaSet

Kubernetes implements horizontal pod autoscaling as a control loop that runs intermittently
(it is not a continuous process). The interval is set by the
--horizontal-pod-autoscaler-sync-period parameter to the
kube-controller-manager
(and the default interval is 15 seconds).

Once during each period, the controller manager queries the resource utilization against the
metrics specified in each HorizontalPodAutoscaler definition. The controller manager
finds the target resource defined by the scaleTargetRef,
then selects the pods based on the target resource's .spec.selector labels,
and obtains the metrics from either the resource metrics API (for per-pod resource metrics),
or the custom metrics API (for all other metrics).

For per-pod resource metrics (like CPU), the controller fetches the metrics
from the resource metrics API for each Pod targeted by the HorizontalPodAutoscaler.
Then, if a target utilization value is set, the controller calculates the utilization
value as a percentage of the equivalent
resource request
on the containers in each Pod. If a target raw value is set, the raw metric values are used directly.
The controller then takes the mean of the utilization or the raw value (depending on the type
of target specified) across all targeted Pods, and produces a ratio used to scale
the number of desired replicas.

Please note that if some of the Pod's containers do not have the relevant resource request set,
CPU utilization for the Pod will not be defined and the autoscaler will
not take any action for that metric. See the algorithm details section below
for more information about how the autoscaling algorithm works.

For per-pod custom metrics, the controller functions similarly to per-pod resource metrics,
except that it works with raw values, not utilization values.

For object metrics and external metrics, a single metric is fetched, which describes
the object in question. This metric is compared to the target
value, to produce a ratio as above. In the autoscaling/v2 API
version, this value can optionally be divided by the number of Pods before the
comparison is made.

The common use for HorizontalPodAutoscaler is to configure it to fetch metrics from
aggregated APIs
(metrics.k8s.io, custom.metrics.k8s.io, or external.metrics.k8s.io). The metrics.k8s.io API is
usually provided by an add-on named Metrics Server, which needs to be launched separately.
For more information about resource metrics, see
Metrics Server.

Support for metrics APIs explains the stability guarantees and support status for these
different APIs.
