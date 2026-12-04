---
okf_version: '0.1'
concept_id: k8s-incident-003
title: Kubernetes Debug Running Pods
domain: kubernetes
aliases:
- k8s-incident-003
- kubernetes debug running pods
related_concepts: []
source_chunks:
- k8s-incident-003_c0000
- k8s-incident-003_c0001
- k8s-incident-003_c0002
- k8s-incident-003_c0003
- k8s-incident-003_c0004
- k8s-incident-003_c0005
- k8s-incident-003_c0006
- k8s-incident-003_c0007
- k8s-incident-003_c0008
- k8s-incident-003_c0009
- k8s-incident-003_c0010
- k8s-incident-003_c0011
- k8s-incident-003_c0012
- k8s-incident-003_c0013
- k8s-incident-003_c0014
- k8s-incident-003_c0015
- k8s-incident-003_c0016
- k8s-incident-003_c0017
- k8s-incident-003_c0018
- k8s-incident-003_c0019
- k8s-incident-003_c0020
- k8s-incident-003_c0021
- k8s-incident-003_c0022
- k8s-incident-003_c0023
- k8s-incident-003_c0024
- k8s-incident-003_c0025
- k8s-incident-003_c0026
- k8s-incident-003_c0027
- k8s-incident-003_c0028
- k8s-incident-003_c0029
- k8s-incident-003_c0030
- k8s-incident-003_c0031
- k8s-incident-003_c0032
last_compiled: '2026-11-23T14:09:05.280712+00:00'
---

## Overview
Kubernetes Debug Running Pods operational reference and configuration parameters.

## Invariants & Rules

Debug Running Pods

This page explains how to debug Pods running (or crashing) on a Node.

Before you begin

Your Pod should already be
scheduled and running. If your Pod is not yet running, start with Debugging
Pods.

For some of the advanced debugging steps you need to know on which Node the
Pod is running and have shell access to run commands on that Node. You don't
need that access to run the standard debug steps that use kubectl.

Using kubectl describe pod to fetch details about pods

For this example we'll use a Deployment to create two pods, similar to the earlier example.

application/nginx-with-request.yaml

For this example we'll use a Deployment to create two pods, similar to the earlier example.

application/nginx-with-request.yaml

```
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx-deployment
spec:
  selector:
    matchLabels:
      app: nginx
  replicas: 2
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx
        resources:
          limits:
            memory: "128Mi"
            cpu: "500m"
        ports:
        - containerPort: 80

```

Create deployment by running following command:

```
kubectl apply -f https://k8s.io/examples/application/nginx-with-request.yaml

```

```
deployment.apps/nginx-deployment created

```

Check pod status by following command:

```
kubectl get pods

```

```
deployment.apps/nginx-deployment created

```

Check pod status by following command:

```
kubectl get pods

```

```
NAME                                READY   STATUS    RESTARTS   AGE
nginx-deployment-67d4bdd6f5-cx2nz   1/1     Running   0          13s
nginx-deployment-67d4bdd6f5-w6kd7   1/1     Running   0          13s

```

We can retrieve a lot more information about each of these pods using kubectl describe pod. For example:

```
kubectl describe pod nginx-deployment-67d4bdd6f5-w6kd7

```

```
kubectl describe pod nginx-deployment-67d4bdd6f5-w6kd7

```

```
Name:         nginx-deployment-67d4bdd6f5-w6kd7
Namespace:    default
Priority:     0
Node:         kube-worker-1/192.168.0.113
Start Time:   Thu, 17 Feb 2022 16:51:01 -0500
Labels:       app=nginx
              pod-template-hash=67d4bdd6f5
Annotations:  <none>
Status:       Running
IP:           10.88.0.3
IPs:
  IP:           10.88.0.3
  IP:           2001:db8::1
Controlled By:  ReplicaSet/nginx-deployment-67d4bdd6f5
Containers:
  nginx:
    Container ID:   containerd://5403af59a2b46ee5a23fb0ae4b1e077f7ca5c5fb7af16e1ab21c00e0e616462a
    Image:          nginx
    Image ID:       docker.io/library/nginx@sha256:2834dc507516af02784808c5f48b7cbe38b8ed5d0f4837f16e78d00deb7e7767
    Port:           80/TCP
    Host Port:      0/TCP
    State:          Running
      Started:      Thu, 17 Feb 2022 16:51:05 -0500
    Ready:          True
    Restart Count:  0
    Limits:
      cpu:     500m
      memory:  128Mi
    Requests:
      cpu:        500m
      memory:     128Mi
    Environment:  <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-bgsgp (ro)
Conditions:
  Type              Status
  Initialized       True 
  Ready             True 
  ContainersReady   True 
  PodScheduled      True 
Volumes:
  kube-api-access-bgsgp:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    ConfigMapOptional:       <nil>
    DownwardAPI:             true
QoS Class:                   Guaranteed
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type    Reason     Age   From               Message
  ----    ------     ----  ----               -------
  Normal  Scheduled  34s   default-scheduler  Successfully assigned default/nginx-deployment-67d4bdd6f5-w6kd7 to kube-worker-1
  Normal  Pulling    31s   kubelet            Pulling image "nginx"
  Normal  Pulled     30s   kubelet            Successfully pulled image "nginx" in 1.146417389s
  Normal  Created    30s   kubelet            Created container nginx
  Normal  Started    30s   kubelet            Started container nginx

```

Here you can see configuration information about the container(s) and Pod (labels, resource requirements, etc.), as well as status information about the container(s) and Pod (state, readiness, restart count, events, etc.).

The container state is one of Waiting, Running, or Terminated. Depending on the state, additional information will be provided - here you can see that for a container in Running state, the system tells you when the container started.

Ready tells you whether the container passed its last readiness probe. (In this case, the container does not have a readiness probe configured; the container is assumed to be ready if no readiness probe is configured.)

Restart Count tells you how many times the container has been restarted; this information can be useful for detecting crash loops in containers that are configured with a restart policy of Always.

Currently the only Condition associated with a Pod is the binary Ready condition, which indicates that the pod is able to service requests and should be added to the load balancing pools of all matching services.

Lastly, you see a log of recent events related to your Pod. "From" indicates the component that is logging the event. "Reason" and "Message" tell you what happened.

Example: debugging Pending Pods
