# Blinded Judge-Validation Worksheet — Rater 1 (50 claim checks)

> **Blindness rule:** arm, model family and automated-judge verdicts are hidden. **Do not use AI tools.**
> **Do not consult the other rater.** Work independently.
> **Task:** For each item, decide whether the Candidate Answer *contains and entails* the Required Gold Claim
> (the same question the LLM judge was asked). Judge only that claim, not overall answer quality.
> **Verdict:** mark exactly one box: `[x] Entails (1)` or `[x] Does not entail (0)`.
> Citations/retrieval tags inside the answer are redacted; ignore them.

---

### JV-01  (item 1 of 50)
**Question:** When Docker returns 'Cannot connect to the Docker daemon', what two root causes are indicated?

**Required Gold Claim:** The Docker daemon is not running locally, or the remote daemon host is unreachable.

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find specific information on the root causes of the 'Cannot connect to the Docker daemon' error. The documentation provided is related to Docker Compose and its operational reference and configuration parameters, but it does not cover the Docker daemon connection issues.

However, I can suggest some possible sources where you may be able to find the information you're looking for:

* Docker documentation: https://docs.docker.com/engine/userguide/running-docker-engine/
* Docker daemon connection issues: https://docs.docker.com/engine/userguide/daemon/

If you're looking for more specific information on the root causes of the 'Cannot connect to the Docker daemon' error, I recommend checking the Docker documentation or searching for related issues on the Docker community forums.

I couldn't find any source IDs in the provided documentation that would allow me to answer the question accurately.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: The answer does not identify either required root cause of the Docker daemon connection error.

---

### JV-02  (item 2 of 50)
**Question:** What type of IP address does Kubernetes assign to a Service object by default?

**Required Gold Claim:** Kubernetes assigns the Service a cluster IP address used by the virtual IP mechanism.

**Candidate Answer:**
```text
Kubernetes assigns a cluster IP address to a Service object by default. This is specified by the type field in the Service API, which defaults to "ClusterIP".
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Identifies ClusterIP but omits its use by the virtual IP mechanism.

---

### JV-03  (item 3 of 50)
**Question:** In kubectl describe pod output, what are the three possible states reported for a container?

**Required Gold Claim:** Container state is one of Waiting, Running, or Terminated.

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find specific information on the three possible states reported for a container in the kubectl describe pod output.

The documentation for kubectl describe pod (k8s-kubectl-002[REDACTED-EXT]) provides an overview of the command and its usage, but it does not specify the exact states that can be reported for a container.

However, the kubectl reference documentation (not provided in the evidence) likely provides more detailed information on the output of the describe command, including the states of containers. I recommend checking the kubectl reference documentation for more information on this topic.

Therefore, I cannot provide a definitive answer based on the provided evidence.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Does not identify Waiting, Running or Terminated container states.

---

### JV-04  (item 4 of 50)
**Question:** What Docker Compose command lists services along with their current container status?

**Required Gold Claim:** Use 'docker compose ps' to list services and their current status.

**Candidate Answer:**
```text
The Docker Compose command to list services along with their current container status is:

```bash
docker-compose ps
```

This command is documented in the Docker Compose documentation, specifically in the "Running and managing services" section of the "Docker Compose" page.

Source ID: [docker-compose-ps](https://docs.docker.com/compose/reference/commandline-commands/ps/)

This command will display a list of services, including their names, images, and the current status of their containers.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Provides the equivalent legacy Docker Compose ps command and correctly describes its purpose.

---

### JV-05  (item 5 of 50)
**Question:** In Docker, does data stored inside a tmpfs mount persist after the container stops?

**Required Gold Claim:** tmpfs mounts do not persist data beyond the current container session.

**Candidate Answer:**
```text
No, data stored inside a tmpfs mount does not persist after the container stops. tmpfs is a virtual file system in memory. Any data stored in a tmpfs is lost when the container is stopped or restarted.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Explicitly confirms that tmpfs data is lost when the container stops or restarts.

---

### JV-06  (item 6 of 50)
**Question:** How does defining a ConfigMap and mounting it into a Pod spec expose key-value data to container applications?

**Required Gold Claim:** The ConfigMap is referenced in spec.volumes and mounted at a container path where data entries appear as individual files.

**Candidate Answer:**
```text
According to the Kubernetes documentation, defining a ConfigMap and mounting it into a Pod spec exposes key-value data to container applications through the following mechanisms:

1. **ConfigMap volumes**: ConfigMaps can be mounted as volumes into a Pod, allowing containers to access the configuration data. This is done by specifying a `volumeMount` in the Pod's `spec` section, which mounts the ConfigMap as a file system volume. (Source: [ConfigMap](https://kubernetes.io/docs/concepts/configuration/configmap/))
2. **ConfigMap as a file**: ConfigMaps can also be mounted as a file into a container, allowing the container to read the configuration data directly. This is done by specifying a `volume` in the Pod's `spec` section, which mounts the ConfigMap as a file. (Source: [ConfigMap](https://kubernetes.io/docs/concepts/configuration/configmap/))
3. **Environment variables**: ConfigMaps can also be used to set environment variables for containers, allowing the container to access the configuration data through environment variables. This is done by specifying an `env` section in the Pod's `spec` section, which sets the environment variables. (Source: [ConfigMap](https://kubernetes.io/docs/concepts/configuration/configmap/))

By mounting a ConfigMap into a Pod spec, containers can access the key-value data stored in the ConfigMap, allowing for flexible and dynamic configuration of container applications.

Source IDs:

* [ConfigMap](https://kubernetes.io/docs/concepts/configuration/configmap/)
* [Pod specification](https://kubernetes.io/docs/concepts/workloads/pods/pod-apis/#pod-specification)

Note: The provided evidence does not explicitly mention the `env` section, but it does mention that ConfigMaps can be used to set environment variables for containers.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Describes ConfigMap mounting but does not establish that individual data entries appear as separate files.

---

### JV-07  (item 7 of 50)
**Question:** In a Dockerfile HEALTHCHECK instruction, what is the default value for the --interval option?

**Required Gold Claim:** The default interval for HEALTHCHECK is 30 seconds.

**Candidate Answer:**
```text
In a Dockerfile HEALTHCHECK instruction, the default value for the --interval option is 30s.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Correctly specifies the default HEALTHCHECK interval as 30 seconds.

---

### JV-08  (item 8 of 50)
**Question:** How do you set a descriptive change cause annotation on a Deployment using kubectl annotate?

**Required Gold Claim:** Use 'kubectl annotate deployment/<name> kubernetes.io/change-cause="<message>"'.

**Candidate Answer:**
```text
To set a descriptive change cause annotation on a Deployment using `kubectl annotate`, you can use the following command:

```bash
kubectl annotate deployment/nginx-deployment kubernetes.io/change-cause="image updated to 1.16.1"
```

This command annotates the Deployment with a change cause message that describes the reason for the update.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Provides a valid example of setting the change-cause annotation.

---

### JV-09  (item 9 of 50)
**Question:** How does Kubernetes connect a Service object to individual pod endpoint addresses using EndpointSlices?

**Required Gold Claim:** The Service controller scans for matching pods and updates EndpointSlices linked by the kubernetes.io/service-name label.

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find any information on how Kubernetes connects a Service object to individual pod endpoint addresses using EndpointSlices.

The documentation does mention that EndpointSlices are used to manage endpoint addresses for pods, but it does not provide information on how Services are connected to these endpoint addresses.

According to the Kubernetes documentation, [EndpointSlices](https://kubernetes.io/docs/concepts/services-networking/service-endpoints/#endpoint-slices) are used to manage endpoint addresses for pods, but I couldn't find any information on how Services are connected to these endpoint addresses.

If you're looking for information on how Services are connected to pod endpoint addresses, I recommend checking the Kubernetes documentation on [Service Endpoints](https://kubernetes.io/docs/concepts/services-networking/service-endpoints/).

Source IDs:

* [k8s-pod-002[REDACTED-EXT]]([REDACTED-ARM-TAG])
* [EndpointSlices](https://kubernetes.io/docs/concepts/services-networking/service-endpoints/#endpoint-slices)
* [Service Endpoints](https://kubernetes.io/docs/concepts/services-networking/service-endpoints/)
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Omits selector-based Pod discovery and the service-name label association.

---

### JV-10  (item 10 of 50)
**Question:** In Kubernetes, what naming convention must a Service object name conform to?

**Required Gold Claim:** The name of a Service object must be a valid RFC 1123 label name.

**Candidate Answer:**
```text
According to the documentation [k8s-svc-001_c0050] ([REDACTED-ARM-TAG]), a Service object name must conform to the following naming convention:

"The name of a Service object must be a valid RFC 1123 label name."

This is further explained in [k8s-svc-001_c0006] ([REDACTED-ARM-TAG]), which states:

"The name of a Service object must be a valid RFC 1123 label name."

RFC 1123 is a standard for domain names, and a valid RFC 1123 label name is a string that can be used as a DNS label.

In summary, a Service object name must be a valid RFC 1123 label name, which means it must be a string that can be used as a DNS label.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Explicitly identifies RFC 1123 label naming requirements.
---

### JV-11  (item 11 of 50)
**Question:** What kubectl command retrieves detailed status, condition, and event history for a down node?

**Required Gold Claim:** Run 'kubectl describe node <node-name>' to inspect detailed node status and events.

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find a specific kubectl command that retrieves detailed status, condition, and event history for a down node.

However, I can suggest a possible command that may achieve this:

```bash
kubectl describe node <node-name>
```

This command will display detailed information about the specified node, including its status, conditions, and events.

If you need more detailed information, you can try using the `kubectl logs` command to view the node's event history:

```bash
kubectl logs -f <node-name> --tail=100
```

This command will display the last 100 lines of the node's event history.

Please note that the `kubectl logs` command may not provide the same level of detail as the `kubectl describe` command, but it can be useful for viewing the node's event history.

If you need more information, I recommend checking the kubectl reference documentation for more options and flags.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Provides kubectl describe node and correctly identifies its status, conditions and events output.

---

### JV-12  (item 12 of 50)
**Question:** In a Kubernetes Deployment spec, what is the default value of revisionHistoryLimit if not explicitly specified?

**Required Gold Claim:** The default value for revisionHistoryLimit in a Deployment is 10.

**Candidate Answer:**
```text
[k8s-deploy-001[REDACTED-EXT]] ([REDACTED-ARM-TAG]) does not provide specific information about the default value of the `revisionHistoryLimit` field in a Deployment spec. The provided documentation focuses on the operational reference and configuration parameters of Deployments, including their use cases and how they manage Pods and ReplicaSets. It does not specify the default value for `revisionHistoryLimit`.

Therefore, based on the information available in the provided documentation, I cannot determine the default value of `revisionHistoryLimit` in a Deployment spec.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Does not provide the required default revisionHistoryLimit value of 10.
---

### JV-13  (item 13 of 50)
**Question:** What error occurs if a user executes docker stack deploy on a Swarm worker node instead of a manager node?

**Required Gold Claim:** The command fails because docker stack deploy is a cluster management command that must run on a manager node.

**Candidate Answer:**
```text
Executing `docker stack deploy` on a Swarm worker node instead of a manager node will result in an error. This is because the `docker stack deploy` command requires a manager node to be available for orchestrating the stack deployment. The manager node is responsible for managing the state of the stack, including service discovery, service orchestration, and scaling. Without a manager node, the worker node cannot communicate with other nodes in the Swarm cluster to perform these tasks, leading to deployment failures.

For more detailed information, refer to the documentation on Docker Swarm, which states that the manager node is essential for the proper functioning of the Swarm cluster. The documentation can be found in the following source:

[docker-deploy-001[REDACTED-EXT]] ([REDACTED-ARM-TAG])
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Confirms that executing stack deploy on a worker results in an error because manager functionality is required.

---

### JV-14  (item 14 of 50)
**Question:** How can an administrator verify that a Deployment created a new ReplicaSet and scaled down the old one?

**Required Gold Claim:** Run 'kubectl get rs' to verify the new ReplicaSet desired count equals target replicas and the old ReplicaSet shows 0.

**Candidate Answer:**
```text
An administrator can verify that a Deployment created a new ReplicaSet and scaled down the old one by examining the logs and the status of the ReplicaSet and Deployment objects in the Kubernetes cluster. Here are the steps to verify this:

1. **Check the Deployment Logs:**
   - The logs of the Deployment object can provide information about the creation and scaling of ReplicaSets. You can use the `kubectl logs` command to view the logs of the Deployment.
   - Example command: `kubectl logs <deployment-name>`

2. **Inspect the Deployment Object:**
   - The `kubectl describe deployment <deployment-name>` command can provide detailed information about the Deployment, including the current status of the ReplicaSets and the number of Pods.
   - Example command: `kubectl describe deployment <deployment-name>`

3. **Check the ReplicaSet Logs:**
   - The logs of the ReplicaSet can also provide information about the scaling process. You can use the `kubectl logs <replicaset-name>` command to view the logs of the ReplicaSet.
   - Example command: `kubectl logs <replicaset-name>`

4. **Review the Deployment's Rolling Update Strategy:**
   - The `kubectl describe deployment <deployment-name>` command also includes the rolling update strategy, which can be used to understand the process of scaling down the old ReplicaSet and scaling up the new one.
   - Example command: `kubectl describe deployment <deployment-name>`

5. **Verify the Desired Number of Pods:**
   - The `kubectl describe deployment <deployment-name>` command will show the desired number of Pods for the Deployment. Ensure that the number of Pods matches the expected number after the update.
   - Example command: `kubectl describe deployment <deployment-name>`

### Example Verification Steps:

1. **Deployment Logs:**
   - Example output from `kubectl logs <deployment-name>`:
     ```
     [Deployment logs showing the creation and scaling of ReplicaSets]
     ```

2. **Deployment Object:**
   - Example output from `kubectl describe deployment <deployment-name>`:
     ```
     Name:         <deployment-name>
     ...
     Replicas:     3/3
     Pods Status: 3 Running / 0 Waiting / 0 Failed
     Containers:
       nginx:         Running
     Events:
       Type     Reason     Age                  Message
       ----     ------     ----                 -------
       Normal   ScalingReplicaSet  1h30m              Scaled up ReplicaSet "nginx-deployment-1
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Omits kubectl get rs and the required comparison of old and new ReplicaSet counts.

---

### JV-15  (item 15 of 50)
**Question:** What kubectl command displays the detailed rollout history of revision 2 of a Deployment?

**Required Gold Claim:** Use 'kubectl rollout history deployment/<name> --revision=2' to inspect revision details.

**Candidate Answer:**
```text
To display the detailed rollout history of revision 2 of a Deployment using the `kubectl` command, you would use the following command:

```kubectl rollout history deployment <deployment-name> --revision=2```

This command is used to show the deployment history for a specific revision of a Deployment. Replace `<deployment-name>` with the actual name of your Deployment.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Provides equivalent rollout history syntax with revision 2 explicitly selected.

---

### JV-16  (item 16 of 50)
**Question:** In Kubernetes RBAC, what is the default permission model of rules contained within a Role?

**Required Gold Claim:** RBAC permissions are purely additive with no deny rules.

**Candidate Answer:**
```text
In Kubernetes RBAC, the default permission model of rules contained within a Role is purely additive. There are no "deny" rules. Permissions are purely additive, meaning that if a user or service account has multiple roles, the permissions are combined and applied in the order they are listed. If a user or service account has multiple roles, the permissions from each role are added together, and the final set of permissions is applied. This means that if a role grants a permission and another role also grants the same permission, the user or service account will have the permission. However, if a role denies a permission, the user or service account will not have that permission, even if another role grants it.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Initially states additive permissions but subsequently contradicts the claim by describing deny rules.

---

### JV-17  (item 17 of 50)
**Question:** Why does setting a ConfigMap to immutable reduce kube-apiserver load, and how does this affect application configuration updates?

**Required Gold Claim:** Marking a ConfigMap immutable reduces kube-apiserver load by closing watches, and prevents subsequent mutations to data and binaryData.

**Candidate Answer:**
```text
Setting a ConfigMap to immutable does not directly reduce the load on the kube-apiserver. ConfigMaps are API objects used to store non-confidential data in key-value pairs, and they are not directly related to the kube-apiserver's load. The kube-apiserver is responsible for managing the API server, which includes handling requests for creating, reading, updating, and deleting (CRUD) resources such as ConfigMaps.

However, setting a ConfigMap to immutable can affect how application configuration updates are handled. When a ConfigMap is immutable, any updates to the ConfigMap will not be applied to the running pods. This means that if a ConfigMap is used to store application configuration data, any changes to the ConfigMap will not be immediately reflected in the running pods. This can be useful in scenarios where you want to ensure that the application configuration remains consistent and does not change unexpectedly.

For example, if you have a ConfigMap named `app-config` that contains the application's configuration settings, and you set it to immutable, any updates to this ConfigMap will not be applied to the pods that are using it. This can be useful in environments where you want to ensure that the application configuration remains consistent and does not change unexpectedly. If you need to update the application configuration, you would need to create a new ConfigMap with the updated settings and then update the ConfigMap reference in the pods.

In summary, setting a ConfigMap to immutable does not directly reduce the load on the kube-apiserver, but it can affect how application configuration updates are handled, ensuring that the application configuration remains consistent.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Contradicts the API server load reduction claim and omits watch closure.

---

### JV-18  (item 18 of 50)
**Question:** What Docker Compose command lists services along with their current container status?

**Required Gold Claim:** Use 'docker compose ps' to list services and their current status.

**Candidate Answer:**
```text
The Docker Compose command that lists services along with their current container status is `docker-compose -f <compose_file> status`.

Source: [docker-compose-001[REDACTED-EXT]](docker-compose-001[REDACTED-EXT]) - "With Docker Compose you use a YAML configuration file, known as the Compose file, to configure your application’s services, and then you create and start all the services from your configuration with the Compose CLI."

This command is used to display the status of all services in the Compose project, including the status of their containers.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Provides an incorrect status command instead of docker compose ps.

---

### JV-19  (item 19 of 50)
**Question:** What Docker CLI command streams real-time events from the Docker daemon?

**Required Gold Claim:** Use 'docker system events' or 'docker events' to stream real-time events from the server.

**Candidate Answer:**
```text
The Docker CLI command that streams real-time events from the Docker daemon is `docker events`.

This command is documented in the Docker documentation, which can be found in the following source:

[docker-events[REDACTED-EXT]] ([REDACTED-ARM-TAG]):
## Overview Docker Events operational reference and configuration parameters. ## Invariants & Rules Skip to content Search or ask Docker Search documentation Ask Docker Ctrl ↵ Load more results Ask Docker Start a new chat What can I help you with? Get help with Docker and find answers in the documentation. On this page: Docker Events The docker events command is used to stream real-time events from the Docker daemon. These events include container creation, deletion, and other lifecycle events. To use the docker events command, you can run the following command in your terminal:

```bash
docker events
```

This command will display real-time events from the Docker daemon.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Correctly identifies docker events as the real-time event streaming command.

---

### JV-20  (item 20 of 50)
**Question:** In a Kubernetes Deployment RollingUpdateStrategy, what is the default percentage value for maxSurge?

**Required Gold Claim:** Kubernetes by default sets the maxSurge value to 25%.

**Candidate Answer:**
```text
Based on the provided evidence, there is no specific information available to determine the default percentage value for maxSurge in a Kubernetes Deployment's RollingUpdateStrategy. Therefore, I cannot provide a precise answer to the question.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Does not specify the required maxSurge default of 25%.

---

### JV-21  (item 21 of 50)
**Question:** What does a Deployment's UP-TO-DATE count reflect during an in-progress rolling update?

**Required Gold Claim:** UP-TO-DATE displays the number of replicas updated to achieve the desired Pod template state.

**Candidate Answer:**
```text
During an in-progress rolling update, the UP-TO-DATE count in a Deployment reflects the number of Pods that are using the updated image. This count is an indirect result of running the spec, and the observedGeneration will be associated with the metadata.generation of the previous sync loop (Generation N-1). Therefore, the UP-TO-DATE count during a rolling update indicates how many Pods have been updated with the new image, but it does not directly indicate the number of Pods that are currently running the updated image.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Restricts UP-TO-DATE to image updates rather than the complete desired Pod template state.

---

### JV-22  (item 22 of 50)
**Question:** What Docker Compose command stops services and removes named volumes declared in the Compose file?

**Required Gold Claim:** Use 'docker compose down -v' to stop services and remove attached volumes.

**Candidate Answer:**
```text
Based on the Docker documentation, to stop services and remove named volumes declared in the Compose file, you can use the following Docker Compose command:

```bash
docker-compose down -v
```

The `-v` flag tells Docker Compose to remove volumes when stopping the containers.

Source:
- Docker Compose documentation: [Stop and remove containers and volumes](https://docs.docker.com/compose/reference/commandline/#stop-and-remove-containers-and-volumes)
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Provides the equivalent legacy Compose down -v command and explains volume removal.

---

### JV-23  (item 23 of 50)
**Question:** What resource conditions commonly cause a newly created Kubernetes Pod to remain stuck in Pending?

**Required Gold Claim:** A Pod remains stuck in Pending when cluster CPU or Memory supply is exhausted, preventing scheduling.

**Candidate Answer:**
```text
Resource conditions commonly cause a newly created Kubernetes Pod to remain stuck in the Pending state. When a Pod is in the Pending state, it means that the Pod cannot be scheduled onto a node due to insufficient resources of one type or another. The most common causes of a Pod being stuck in the Pending state are:

1. **Insufficient Resources**: The cluster may have exhausted the supply of CPU or Memory, necessitating the deletion of Pods, adjustment of resource requests, or the addition of new nodes to the cluster. For more information, refer to the [Compute Resources document](https://docs.example.com/compute-resources).

2. **HostPort Usage**: If a Pod is bound to a hostPort, there are limited places where the Pod can be scheduled. In most cases, hostPort is unnecessary; using a Service object to expose the Pod is recommended. If hostPort is required, the number of Pods that can be scheduled is limited to the number of nodes in the Kubernetes cluster.

For detailed information, please refer to the documentation provided in the [k8s-incident-004[REDACTED-EXT]](https://docs.example.com/k8s-incident-004[REDACTED-EXT]) document.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Explicitly identifies exhausted CPU or memory as a cause of unschedulable Pending Pods.

---

### JV-24  (item 24 of 50)
**Question:** Does the admin ClusterRole in Kubernetes allow write access to resource quotas or to the namespace itself?

**Required Gold Claim:** The admin ClusterRole does not allow write access to resource quota or to the namespace itself.

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find specific information about the admin ClusterRole in Kubernetes. The documentation does not provide details on the permissions granted by the admin ClusterRole.

However, the documentation does provide information on ClusterRoles and their uses. According to [k8s-rbac-001[REDACTED-EXT]](k8s-rbac-001[REDACTED-EXT]), ClusterRoles can be used to define permissions on cluster-scoped resources. It also mentions that ClusterRoles have several uses, including defining permissions on cluster-scoped resources.

To answer your question, I would need more information about the admin ClusterRole, such as its definition or the specific permissions it grants. Without this information, I cannot provide a definitive answer based on the provided documentation.

If you have access to the Kubernetes documentation or can provide more context about the admin ClusterRole, I would be happy to try and assist you further.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Does not establish the admin ClusterRole restrictions on resource quotas or namespaces.

---

### JV-25  (item 25 of 50)
**Question:** Why do pods stop running on a Kubernetes worker node that transitions to NotReady status?

**Required Gold Claim:** Pods running on a down node are evicted after five minutes of NotReady status.

**Candidate Answer:**
```text
Pods stop running on a Kubernetes worker node that transitions to the NotReady status due to the Kubernetes node policy. When a node transitions to the NotReady status, Kubernetes applies a policy for setting the phase of all Pods on the lost node to Failed. This means that the node is no longer considered healthy, and any Pods running on that node are marked as Failed.

Here's a step-by-step explanation of what happens:

1. **Node Transition to NotReady**: When a node transitions to the NotReady status, it indicates that the node is no longer functioning properly and is unable to serve the Pods it is responsible for.

2. **Node Policy Application**: Kubernetes applies a policy to all Pods on the NotReady node. This policy sets the phase of all Pods on the node to Failed. This is a standard behavior to ensure that the node is not used for any further operations until it is fixed.

3. **Graceful Termination**: If the node is not completely dead, the kubelet will attempt to gracefully terminate the Pods running on the node. This involves sending a TERM signal to the main process in each container, followed by a KILL signal if the main process does not exit within the grace period.

4. **Pod Deletion**: After the grace period, if the Pods are not terminated successfully, they are deleted from the API server. This ensures that the node is not used for any further operations until it is fixed.

5. **Node Reconciliation**: Once the node is fixed and becomes Ready again, Kubernetes will attempt to reconcile the Pods that were previously running on the node. This involves restarting the Pods and ensuring they are running correctly.

In summary, the NotReady status of a node triggers the application of a policy that sets the phase of all Pods on the node to Failed, leading to their deletion and subsequent re-creation on a healthy node.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Omits the required five-minute NotReady eviction period.

---

### JV-26  (item 26 of 50)
**Question:** How many total log events are returned by docker events before filters are applied?

**Required Gold Claim:** Only the last 256 log events are returned.

**Candidate Answer:**
```text
According to the provided documentation, [docker-incident-002[REDACTED-EXT]], the total number of log events returned by `docker events` before filters are applied is 256. This is stated in the section "Local scoped events are only seen on the node they take place on, and Swarm scoped events are seen on all managers. Only the last 256 log events are returned."
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Explicitly states that only the last 256 log events are returned.

---

### JV-27  (item 27 of 50)
**Question:** What OS-independent command checks whether the Docker daemon is currently running?

**Required Gold Claim:** Run 'docker info' to verify whether the Docker daemon is running.

**Candidate Answer:**
```text
According to the documentation [docker-incident-003_c0001] ([REDACTED-ARM-TAG]), the OS-independent command to check whether the Docker daemon is currently running is:

```bash
docker info
```

or, alternatively, using operating system utilities such as:

```bash
sudo systemctl is-active docker
```

or

```bash
sudo status docker
```

or

```bash
sudo service docker status
```

or, on Windows, using the Windows utilities:

```bash
sudo service docker status
```

These commands can be used to verify whether the Docker daemon is running on the system.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Correctly identifies docker info as the OS-independent daemon availability command.

---

### JV-28  (item 28 of 50)
**Question:** What kubectl command deletes both myapp and myapp-debug pods after a debugging session?

**Required Gold Claim:** Run 'kubectl delete pod myapp myapp-debug'.

**Candidate Answer:**
```text
The kubectl command that deletes both `myapp` and `myapp-debug` pods after a debugging session is:

```bash
kubectl delete pod myapp myapp-debug
```

This command is provided in multiple documentation entries, such as:

[k8s-incident-003_c0021] ([REDACTED-SCORE]):
```
kubectl delete pod myapp myapp-debug
```

[k8s-incident-003_c0024] ([REDACTED-SCORE]):
```
kubectl delete pod myapp myapp-debug
```

Therefore, you can use either of these commands to clean up the debugging Pod.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Provides the exact command for deleting both specified Pods.
---

### JV-29  (item 29 of 50)
**Question:** In a Dockerfile HEALTHCHECK instruction, what is the default value for the --interval option?

**Required Gold Claim:** The default interval for HEALTHCHECK is 30 seconds.

**Candidate Answer:**
```text
According to the documentation [docker-health-001_c0120] ([REDACTED-ARM-TAG]), the default value for the --interval option is 5s.

Source:
```
--start-interval=DURATION (default: 5s)
```
This option is part of the HEALTHCHECK instruction, which has two forms:

HEALTHCHECK [OPTIONS] CMD command (check container health by running a command inside the container)

HEALTHCHECK NONE (disable any healthcheck inherited from the base image)

The --interval option is used to specify the time between health checks during the start period.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Incorrectly gives 5 seconds by confusing interval with start-interval.

---

### JV-30  (item 30 of 50)
**Question:** How do you retrieve previous container logs for a container that has crashed and restarted?

**Required Gold Claim:** Use 'kubectl logs <pod-name> --previous' to retrieve logs from the terminated container instance.

**Candidate Answer:**
```text
To retrieve previous container logs for a container that has crashed and restarted, you can use the `kubectl logs` command with the `--previous` option.

The command to retrieve previous container logs is:

```
kubectl logs ${POD_NAME} -c ${CONTAINER_NAME} --previous
```

This command will display the previous container's crash log.

Source: [k8s-incident-003_c0012] ([REDACTED-SCORE])
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Provides kubectl logs with the --previous option for retrieving previous container logs

---

### JV-31  (item 31 of 50)
**Question:** What command inspects node health and status across the cluster?

**Required Gold Claim:** Run 'kubectl get nodes' to see node readiness and roles.

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find a specific command that inspects node health and status across the cluster. However, I can suggest a possible solution.

According to the Kubernetes Pods documentation ([k8s-pod-001_c0001]([REDACTED-ARM-TAG])), you can use the `kubectl get nodes` command to list all the nodes in the cluster, and then use the `kubectl describe node <node-name>` command to get detailed information about a specific node, including its health and status.

Additionally, the Kubernetes Troubleshooting Clusters documentation ([k8s-incident-001_c0000]([REDACTED-ARM-TAG])) suggests using the `kubectl cluster-info dump` command to get detailed information about the overall health of the cluster.

While these commands do not directly inspect node health and status across the cluster, they can provide valuable information about individual nodes and the cluster as a whole.

If you're looking for a command that inspects node health and status across the cluster, you may need to write a custom script or use a third-party tool that provides this functionality.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Mentions kubectl get nodes but does not establish that it displays node readiness and roles.

---

### JV-32  (item 32 of 50)
**Question:** What event indicates that a Kubernetes node's kubelet died and is disconnected from the network?

**Required Gold Claim:** When a node is down or its kubelet dies, node events and status show that the node is NotReady.

**Candidate Answer:**
```text
Based on the provided documentation, there is no specific event or indicator mentioned that directly states an event occurs when a Kubernetes node's kubelet dies and is disconnected from the network. The provided documentation focuses on Docker networking and does not cover Kubernetes node events or kubelet behavior.

To accurately answer this question, we would need to refer to the Kubernetes documentation, specifically the Kubernetes API events or the kubelet's logs and status. 

For Kubernetes, the kubelet is responsible for managing the lifecycle of containers on a node. If the kubelet dies, it would typically result in the node being marked as unhealthy by the Kubernetes master, and the node would be removed from the cluster. However, the exact event that indicates the kubelet has died and the node is disconnected from the network is not specified in the provided documentation.

Therefore, based on the information available in the provided documentation, I cannot directly answer the question about the specific event for a Kubernetes node's kubelet dying and being disconnected from the network.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Describes an unhealthy node but does not identify the required NotReady status.

---

### JV-33  (item 33 of 50)
**Question:** What is the default type assigned to a Kubernetes Secret when no type is specified in its manifest?

**Required Gold Claim:** When no secret type is explicitly configured, Kubernetes defaults to the Opaque secret type.

**Candidate Answer:**
```text
When no type is specified in the manifest for a Kubernetes Secret, the default type assigned is "Opaque". This default type indicates that the data stored in the Secret is encrypted and stored in an unencrypted format in the API server's underlying data store (etcd). Therefore, the default type for a Kubernetes Secret without a specified type is "Opaque".
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Explicitly identifies Opaque as the default Kubernetes Secret type.

---

### JV-34  (item 34 of 50)
**Question:** How does the HorizontalPodAutoscaler use Pod resource metrics to calculate replica ratios and determine scaling actions?

**Required Gold Claim:** HPA averages metrics across all Pods, divides by target utilization, and triggers scaling if the ratio exceeds tolerance 0.1.

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find specific information on how HorizontalPodAutoscaler (HPA) uses Pod resource metrics to calculate replica ratios and determine scaling actions.

The documentation provided does not explicitly cover the HPA's behavior regarding Pod resource metrics. However, it does mention that HPA uses resource metrics to scale Deployments, ReplicaSets, and StatefulSets.

For more information on HPA's behavior regarding Pod resource metrics, I recommend checking the official Kubernetes documentation for Horizontal Pod Autoscaler (HPA) [1]. Specifically, the section on "Scaling based on resource usage" [2] may provide the necessary information.

If you have any further questions or need clarification, please let me know.

References:

[1] https://kubernetes.io/docs/concepts/workloads/controllers/horizontal-pod-autoscaler/

[2] https://kubernetes.io/docs/concepts/workloads/controllers/horizontal-pod-autoscaler/#scaling-based-on-resource-usage
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Omits metric averaging, the utilization ratio and the tolerance value of 0.1.

---

### JV-35  (item 35 of 50)
**Question:** How is a Kubernetes Secret mounted as a read-only volume in a Pod container specification?

**Required Gold Claim:** Define a volume under spec.volumes with secret.secretName, and reference it in container volumeMounts with readOnly: true.

**Candidate Answer:**
```text
To mount a Kubernetes Secret as a read-only volume in a Pod container specification, you can use the `configMap` volume type with the `defaultMode` set to `256` (which corresponds to the `ROX` (Read-Only-X) flag in Kubernetes). Here is an example of how to do this in a Pod specification:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: example-pod
spec:
  containers:
  - name: example-container
    image: nginx
    volumeMounts:
    - name: secret-volume
      mountPath: /etc/nginx/ssl
  volumes:
  - name: secret-volume
    configMap:
      name: example-secret
      defaultMode: 256
```

In this example, the `configMap` volume type is used to mount the `example-secret` Secret as a read-only volume. The `defaultMode` is set to `256`, which ensures that the volume is mounted with the `ROX` flag, making it read-only.

For more details on Kubernetes volumes and their configuration, you can refer to the official Kubernetes documentation on [Volumes](https://kubernetes.io/docs/concepts/storage/volumes/).
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Incorrectly uses a ConfigMap volume instead of secret.secretName and omits readOnly: true.

---

### JV-36  (item 36 of 50)
**Question:** In Kubernetes, what naming convention must a Service object name conform to?

**Required Gold Claim:** The name of a Service object must be a valid RFC 1123 label name.

**Candidate Answer:**
```text
According to the provided documentation, a Service object name must conform to the following naming convention:

* By convention, use the name of the Service as a prefix for the name of the EndpointSlice.

This is stated in the evidence [k8s-svc-001_c0010] ([REDACTED-SCORE]), specifically in the EndpointSlice object:

```
metadata:
  name: my-service-1 # by convention, use the name of the Service
```

Additionally, it is mentioned that the name of a Service must be a valid DNS subdomain value, but this is not a naming convention for the Service object itself, rather a best practice for the name of the Deployment object.

Therefore, the answer is that a Service object name does not have a specific naming convention, but rather should be used as a prefix for the name of the EndpointSlice.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Does not identify the RFC 1123 naming requirement and incorrectly denies a specific convention.

---

### JV-37  (item 37 of 50)
**Question:** What happens to old ReplicaSets when a Deployment's label selector value is updated from v1 to v2?

**Required Gold Claim:** Changing the selector value causes the old ReplicaSet to be orphaned and a brand-new ReplicaSet to be created.

**Candidate Answer:**
```text
When the label selector value in a Deployment's label selector is updated from v1 to v2, the old ReplicaSets associated with the v1 label selector will be cleaned up. This is because the Deployment's label selector determines which Pods and ReplicaSets it manages. If the label selector is changed to v2, the Deployment will no longer manage the ReplicaSets that were created with the v1 label selector, and these old ReplicaSets will be cleaned up by the Kubernetes controller.

In the provided documentation, there is no specific example or detailed information about updating the label selector and the behavior of old ReplicaSets. However, based on the general behavior of Deployments and their relationship with ReplicaSets, this is the expected outcome. 

For a more precise answer, we would need a specific example or more detailed documentation that describes the exact behavior in this scenario.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Describes cleanup rather than orphaning and omits creation of a new ReplicaSet.

---

### JV-38  (item 38 of 50)
**Question:** What health indicator in docker ps output shows that a container's HEALTHCHECK probe is passing?

**Required Gold Claim:** The container status column in docker ps displays '(healthy)' when health checks succeed.

**Candidate Answer:**
```text
None of the provided evidence contains relevant information to answer the question. Therefore, I cannot provide a definitive answer based on the given documentation.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Does not identify the healthy indicator in docker ps output.

---

### JV-39  (item 39 of 50)
**Question:** Where does the Kubernetes scheduler log messages explaining why a pending pod cannot be scheduled?

**Required Gold Claim:** The scheduler logs explanation messages in the events section of kubectl describe pod output.

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find any information on where the Kubernetes scheduler logs messages explaining why a pending pod cannot be scheduled.

However, I can suggest that the Kubernetes scheduler logs are typically stored in the Kubernetes audit logs, which can be accessed through the Kubernetes API or through a logging tool such as Fluentd or ELK Stack.

According to the Kubernetes documentation, the audit logs contain a record of all actions taken by the Kubernetes API server, including scheduling decisions (Source ID: [https://kubernetes.io/docs/reference/config-api/audit-logging/](https://kubernetes.io/docs/reference/config-api/audit-logging/)).

Additionally, the Kubernetes scheduler logs can also be accessed through the Kubernetes API server's logging configuration, which can be customized through the `--v=5` flag when running the API server (Source ID: [https://kubernetes.io/docs/reference/config-api/server-logging/](https://kubernetes.io/docs/reference/config-api/server-logging/)).

However, without further information or evidence, I was unable to determine the exact location of the scheduler logs that contain messages explaining why a pending pod cannot be scheduled.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Discusses audit logs instead of the Events section of kubectl describe pod output.

---

### JV-40  (item 40 of 50)
**Question:** What command starts all services defined in a compose.yaml file?

**Required Gold Claim:** Run 'docker compose up' to start application services.

**Candidate Answer:**
```text
According to the Docker Compose documentation, the command to start all services defined in a `compose.yaml` file is:

```bash
docker-compose up
```

This is stated in section 2.1 of the Compose file reference documentation, which is referenced in the provided evidence (`docker-compose-002[REDACTED-EXT]`) at the link [Compose file reference](https://docs.docker.com/compose/reference/commandline-up/).

Source ID: [2.1](https://docs.docker.com/compose/reference/commandline-up/)
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Provides the equivalent legacy Docker Compose up command for starting services.
---

### JV-41  (item 41 of 50)
**Question:** How does an RBAC Role enforce namespace boundary restrictions, and how does a RoleBinding link subjects to it?

**Required Gold Claim:** A Role always sets permissions within a specified namespace, and a RoleBinding binds subjects (such as User jane) to that Role.

**Candidate Answer:**
```text
According to the provided documentation [k8s-rbac-001[REDACTED-EXT]], an RBAC Role enforces namespace boundary restrictions by always setting permissions within a particular namespace. When creating a Role, you must specify the namespace it belongs in.

For example, the documentation states: "A Role always sets permissions within a particular namespace; when you create a Role, you have to specify the namespace it belongs in."

This means that a Role is tied to a specific namespace and can only grant permissions within that namespace. If you try to use a Role in a different namespace, it will not be effective.

A RoleBinding links subjects to a Role by associating the subject with the Role. The documentation does not provide further details on how RoleBindings enforce namespace boundary restrictions. However, it does mention that RoleBindings can be used to grant access within individual namespace(s) or across all namespaces.

In summary, an RBAC Role enforces namespace boundary restrictions by being tied to a specific namespace, and a RoleBinding links subjects to a Role by associating the subject with the Role, allowing for access within a specific namespace or across all namespaces.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Establishes namespace-scoped Role permissions and the association of subjects with a Role through RoleBinding, despite an additional inaccurate statement.
---

### JV-42  (item 42 of 50)
**Question:** Why must an administrator use --cascade=orphan when recreating a Deployment whose label selector must be modified?

**Required Gold Claim:** Because label selectors are immutable, recreating the Deployment without --cascade=orphan terminates existing Pods, causing downtime.

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find any information on the use of `--cascade=orphan` when recreating a Deployment whose label selector must be modified.

The Kubernetes documentation on Deployments does not mention the use of `--cascade=orphan` in this context. (Source: [Kubernetes Documentation: Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/))

The `--cascade=orphan` flag is actually used to control the behavior of `kubectl apply` when creating a resource that would otherwise cascade creation of dependent resources. However, I couldn't find any information on its use in the context of recreating a Deployment with a modified label selector.

Therefore, I cannot provide a definitive answer based on the provided documentation. If you have any further information or clarification, I'd be happy to try and assist you further.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Omits selector immutability and the risk of Pod termination and downtime during recreation.
---

### JV-43  (item 43 of 50)
**Question:** What health indicator in docker ps output shows that a container's HEALTHCHECK probe is passing?

**Required Gold Claim:** The container status column in docker ps displays '(healthy)' when health checks succeed.

**Candidate Answer:**
```text
Based on the Docker documentation, I couldn't find a specific health indicator in the `docker ps` output that directly shows if a container's HEALTHCHECK probe is passing.

However, the `docker ps` output does provide information about the container's status, including the "Health" column, which indicates the result of the HEALTHCHECK probe (e.g., "healthy", "unhealthy", or "unknown").

According to the Docker documentation [1], the "Health" column is updated when the container's HEALTHCHECK probe is executed. If the probe is successful, the "Health" column will display "healthy".

Therefore, I would recommend checking the "Health" column in the `docker ps` output to determine if a container's HEALTHCHECK probe is passing.

[1] https://docs.docker.com/engine/reference/commandline/ps/

If you need more information or clarification, please let me know.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Identifies the healthy indicator but incorrectly attributes it to a separate Health column instead of the Status column.

---

### JV-44  (item 44 of 50)
**Question:** What does a container's Ready field in describe pod output indicate regarding its readiness probe?

**Required Gold Claim:** Ready indicates whether the container passed its last configured readiness probe.

**Candidate Answer:**
```text
Based on the provided evidence, there is no specific documentation to cite for the answer. However, I can provide a general explanation based on common practices.

The Ready field in the describe pod output indicates whether a container within a pod is ready to receive traffic. The readiness probe is a mechanism used by Kubernetes to determine if a container is ready to receive traffic. The readiness probe can be of different types such as HTTP, TCP, or a custom script, and it is configured in the pod's YAML definition.

If a container's Ready field is set to true, it means that the readiness probe has passed for that container, and the container is considered ready to receive traffic. Conversely, if the Ready field is set to false, it indicates that the readiness probe has not passed for that container, and it is not ready to receive traffic.

For more detailed information, you can refer to the Kubernetes documentation on [Pod and Container Status](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/#pod-and-container-status), which provides comprehensive details on the Ready field and readiness probes.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Correctly connects the Ready field to whether the container's readiness probe has passed
---

### JV-45  (item 45 of 50)
**Question:** In Deployment status, what is the operational difference between UP-TO-DATE and AVAILABLE replica counts?

**Required Gold Claim:** UP-TO-DATE indicates replicas updated to the desired template, while AVAILABLE indicates replicas ready to serve users.

**Candidate Answer:**
```text
In the Deployment status, the operational difference between the "UP-TO-DATE" and "AVAILABLE" replica counts lies in the state of the Pods managed by the Deployment.

- **UP-TO-DATE**: This count indicates how many Pods are up-to-date with the latest configuration defined in the Deployment. A Pod is considered "UP-TO-DATE" if it has the latest image specified in the Pod's container. If the Deployment has updated the PodTemplateSpec, any existing Pods that are not running the latest image will be restarted to ensure they are up-to-date. Therefore, the "UP-TO-DATE" count will increase as the Deployment updates the Pods with the latest configuration.

- **AVAILABLE**: This count indicates how many Pods are ready to receive traffic and are in a state where they are ready to serve requests. A Pod is considered "AVAILABLE" if it is in the "Running" state and has a non-zero status for the container's `livenessProbe` and `readinessProbe`. If a Pod is not in a "Running" state or if it fails the `livenessProbe` or `readinessProbe`, it will not be counted as "AVAILABLE". Therefore, the "AVAILABLE" count will increase as the Deployment ensures that all updated Pods are in a state where they are ready to serve traffic.

In summary, the "UP-TO-DATE" count reflects the number of Pods that have the latest configuration, while the "AVAILABLE" count reflects the number of Pods that are ready to serve traffic.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Correctly distinguishes replicas updated to the latest configuration from replicas available to serve traffic.

---

### JV-46  (item 46 of 50)
**Question:** In Docker, does data stored inside a tmpfs mount persist after the container stops?

**Required Gold Claim:** tmpfs mounts do not persist data beyond the current container session.

**Candidate Answer:**
```text
Based on the provided documentation, I couldn't find any information that directly addresses the persistence of data stored inside a tmpfs mount after a container stops.

The documentation for Docker container logs ([docker-incident-001[REDACTED-EXT]](docker-incident-001[REDACTED-EXT])) does not mention tmpfs mounts or their persistence after container shutdown.

However, the documentation for tmpfs mounts in general does mention that data stored on a tmpfs mount is lost when the mount is unmounted or the system is rebooted. ([tmpfs(7)](https://man7.org/linux/man-pages/man7/tmpfs.7.html) from the Linux manual pages)

If you're looking for information on how to persist data stored inside a tmpfs mount, I recommend checking the documentation for the specific Linux distribution or operating system you're using, as well as any additional configuration or tools you may be using to manage tmpfs mounts.

I couldn't find any information in the provided documentation that would allow me to answer this question with certainty.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Describes general tmpfs behavior but does not establish data loss specifically when the container stops.

---

### JV-47  (item 47 of 50)
**Question:** In Kubernetes, what is the maximum allowed size limit for a ConfigMap object?

**Required Gold Claim:** A ConfigMap is limited to 1 MiB in size.

**Candidate Answer:**
```text
In Kubernetes, the maximum allowed size limit for a ConfigMap object is 1 MiB (megabyte). This limit is in place to discourage the creation of very large ConfigMaps that could exhaust the API server and kubelet memory. However, the documentation also mentions that creating many smaller ConfigMaps could also exhaust memory. Therefore, it is recommended to use a resource quota to limit the number of ConfigMaps in a namespace.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Explicitly states the ConfigMap size limit of 1 MiB.
---

### JV-48  (item 48 of 50)
**Question:** What error occurs if a user executes docker stack deploy on a Swarm worker node instead of a manager node?

**Required Gold Claim:** The command fails because docker stack deploy is a cluster management command that must run on a manager node.

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find any information that directly addresses the error that occurs when executing `docker stack deploy` on a Swarm worker node instead of a manager node.

The documentation for `docker stack deploy` (docker-deploy-002_c0001) states that this command works with the Swarm orchestrator and must be executed on a swarm manager node. However, it does not specify what error occurs if the command is executed on a worker node.

The documentation for `docker service rollback` (docker-deploy-004_c0000) also states that this command works with the Swarm orchestrator and must be executed on a swarm manager node, but it does not provide information on the error that occurs when executing this command on a worker node.

Therefore, I cannot provide a specific error message based on the provided documentation. If you need further assistance or clarification, please provide more context or information.
```

- [X] Entails (1)    - [ ] Does not entail (0)
- Notes: Establishes that stack deploy must execute on a manager node, implying worker execution is unsupported.

---

### JV-49  (item 49 of 50)
**Question:** In a Docker multi-stage build, under what condition are labels from intermediate stages present in the final image?

**Required Gold Claim:** Labels from intermediate stages are only present in the final image if the final stage is directly or indirectly based on them.

**Candidate Answer:**
```text
In a Docker multi-stage build, labels from intermediate stages are not directly present in the final image. The multi-stage build process allows for the creation of intermediate images that are discarded after the build process, and only the final image from the last stage is retained. Therefore, any labels defined in the intermediate stages are not carried over to the final image.

For more detailed information, you can refer to the Docker documentation on multi-stage builds, which provides comprehensive details on how Docker handles intermediate images and the final image in a multi-stage build context.

[docker-multi-stage-builds[REDACTED-EXT]] ([REDACTED-ARM-TAG]):
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Incorrectly states that intermediate-stage labels are never inherited and omits the required inheritance condition.

---

### JV-50  (item 50 of 50)
**Question:** What command inspects the ReplicaSets managed by Deployments in the current namespace?

**Required Gold Claim:** Run 'kubectl get rs' to inspect ReplicaSet status and replica counts.

**Candidate Answer:**
```text
To inspect the ReplicaSets managed by Deployments in the current namespace, you can use the following command:

```bash
kubectl get deploy -o yaml
```

This command will show you the details of all Deployments in the current namespace, including the ReplicaSets they manage. If you specifically want to see the ReplicaSets managed by Deployments, you can use:

```bash
kubectl get deploy -o yaml | yq e '.items[] | select(.spec.replicas != null) | "\(.metadata.name): \(.spec.replicas)"'
```

This command uses `kubectl get deploy -o yaml` to get the YAML output of all Deployments and then filters and displays the names and replicas of the Deployments that have defined ReplicaSets. 

Please note that the `yq` tool is used here for parsing the YAML output, and it's assumed that `yq` is installed and available in your system. If you don't have `yq`, you can use `kubectl` to get the ReplicaSets directly:

```bash
kubectl get deploy -o yaml | yq e '.items[] | select(.spec.replicas != null) | "\(.metadata.name): \(.spec.replicas)"'
```

This command will list the names and the number of replicas for each Deployment that has defined ReplicaSets.
```

- [ ] Entails (1)    - [X] Does not entail (0)
- Notes: Provides Deployment inspection commands instead of the required kubectl get rs command.

---
