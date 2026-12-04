# Gate G3 — Tier 1 Natural Benchmark Validation Worksheet (50 Items)

> **Status**: CANDIDATE BENCHMARK POOL (Tier 1 Natural Stratum)
> **Annotator**: Primary Author (Saurabh Pandey)
> **Governance**: Adopted under Governance Decision G3-DEC-01 (Nominal Planning Ceiling)
> **Instructions**: Review each candidate item against the cited source passage.
> Mark Accept if the claims are gold, Amend if corrections are needed, or Reject if invalid.

---

### Item 1 of 50 — `test-fac-018` | Factual (natural)
**Question**: In a Dockerfile, how do environment variables set using the ENV instruction behave when the container runs?

**Source Passage Evidence**:
- `docker-health-001_c0051`
  > *"``` ENV MY_NAME="John Doe" MY_DOG=Rex\ The\ Dog \     MY_CAT=fluffy ```  The environment variables set using ENV will persist when a container is run from the resulting image. You can view the values using docker inspect, and change them using docker run --env <key>=<value>.  A stage inherits any environment variables that were set using ENV by its parent stage or any ancestor. Refer to the multi-..."*

**Required Gold Claims**:
- DRAFT: Environment variables set using the ENV instruction persist when a container is run.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 2 of 50 — `test-fac-019` | Factual (natural)
**Question**: In a Docker multi-stage build, under what condition are labels from intermediate stages present in the final image?

**Source Passage Evidence**:
- `docker-health-001_c0046`
  > *"In a multi-stage build, labels from intermediate stages are only present in the final image if the final stage is directly or indirectly based on them (via FROM). Labels from a stage that you only reference with COPY --from or RUN --mount=from= are not included in the output image. Labels from the base image specified in the final FROM instruction are always inherited.  To view an image's labels, ..."*

**Required Gold Claims**:
- DRAFT: Labels from intermediate stages are only present in the final image if the final stage is directly or indirectly based on them.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 3 of 50 — `test-fac-020` | Factual (natural)
**Question**: What does an image mount in Docker do, and what are its read/write characteristics?

**Source Passage Evidence**:
- `docker-storage-001_c0004`
  > *"These mounts are suitable for scenarios requiring temporary, in-memory storage, such as caching intermediate data, handling sensitive information like credentials, or reducing disk I/O. Use tmpfs mounts only when the data does not need to persist beyond the current container session.  Image mounts  An image mount makes the contents of another image available inside a container at a path you choose..."*

**Required Gold Claims**:
- DRAFT: An image mount makes the contents of another image available inside a container as a read-only mount.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes:The visible excerpt explains image mounts but does not establish their read-only behavior. __________________________________________________

---

### Item 4 of 50 — `test-fac-021` | Factual (natural)
**Question**: Can a Kubernetes Deployment's label selector be updated after creation via kubectl patch or kubectl edit?

**Source Passage Evidence**:
- `k8s-rollback-001_c0019`
  > *"Label selector updates  It is generally discouraged to make label selector updates and it is suggested to plan your selectors up front. A Deployment's label selector is immutable after creation; it cannot be updated via kubectl patch, kubectl edit, kubectl apply, or tools like helm upgrade.  If you must change the selector, you have to delete the Deployment and recreate it. By default, deleting th..."*

**Required Gold Claims**:
- DRAFT: A Deployment's label selector is immutable after creation and cannot be updated via kubectl patch or kubectl edit.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 5 of 50 — `test-fac-022` | Factual (natural)
**Question**: In Kubernetes, what naming convention must a Service object name conform to?

**Source Passage Evidence**:
- `k8s-svc-001_c0006`
  > *"Kubernetes assigns this Service an IP address (the cluster IP), that is used by the virtual IP address mechanism. For more details on that mechanism, read Virtual IPs and Service Proxies.  The controller for that Service continuously scans for Pods that match its selector, and then makes any necessary updates to the set of EndpointSlices for the Service.  The name of a Service object must be a val..."*

**Required Gold Claims**:
- DRAFT: The name of a Service object must be a valid RFC 1123 label name.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes: The draft specifies RFC 1123 label naming, but the relevant source sentence is truncated. Verify the full passage.__________________________________________________

---

### Item 6 of 50 — `test-fac-023` | Factual (natural)
**Question**: When targetPort is omitted in a Kubernetes Service port definition, what value does it default to?

**Source Passage Evidence**:
- `k8s-svc-001_c0006`
  > *"Kubernetes assigns this Service an IP address (the cluster IP), that is used by the virtual IP address mechanism. For more details on that mechanism, read Virtual IPs and Service Proxies.  The controller for that Service continuously scans for Pods that match its selector, and then makes any necessary updates to the set of EndpointSlices for the Service.  The name of a Service object must be a val..."*

**Required Gold Claims**:
- DRAFT: By default, the targetPort is set to the same value as the port field.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes:The targetPort default is consistent with Kubernetes behavior, but the displayed passage does not show that rule __________________________________________________

---

### Item 7 of 50 — `test-fac-024` | Factual (natural)
**Question**: What is the consequence of marking a ConfigMap as immutable regarding future edits to data or binaryData?

**Source Passage Evidence**:
- `k8s-config-001_c0015`
  > *"protects you from accidental (or unwanted) updates that could cause applications outages  improves performance of your cluster by significantly reducing load on kube-apiserver, by closing watches for ConfigMaps marked as immutable.  You can create an immutable ConfigMap by setting the immutable field to true. For example:  ``` apiVersion: v1 kind: ConfigMap metadata:   ... data:   ... immutable: t..."*

**Required Gold Claims**:
- DRAFT: Once marked immutable, it is not possible to revert the change or mutate data and binaryData fields.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 8 of 50 — `test-fac-025` | Factual (natural)
**Question**: In Kubernetes RBAC, what is the default permission model of rules contained within a Role?

**Source Passage Evidence**:
- `k8s-rbac-001_c0001`
  > *"``` kube-apiserver --authorization-mode=...,RBAC --other-options --more-options  ```  API objects  The RBAC API declares four kinds of Kubernetes object: Role, ClusterRole, RoleBinding and ClusterRoleBinding. You can describe or amend the RBAC objects using tools such as kubectl, just like any other Kubernetes object.  Caution: These objects, by design, impose access restrictions. If you are makin..."*

**Required Gold Claims**:
- DRAFT: RBAC permissions are purely additive with no deny rules.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes:Kubernetes RBAC permissions are additive, with no deny rules, but the excerpt does not show this explicitly. __________________________________________________

---

### Item 9 of 50 — `test-fac-026` | Factual (natural)
**Question**: What access permissions are granted to unauthenticated clients by the default kube-public namespace?

**Source Passage Evidence**:
- `k8s-ns-001_c0002`
  > *"kube-public  This namespace is readable by all clients (including those not authenticated). This namespace is mostly reserved for cluster usage, in case that some resources should be visible and readable publicly throughout the whole cluster. The public aspect of this namespace is only a convention, not a requirement.  kube-system  The namespace for objects created by the Kubernetes system.  Worki..."*

**Required Gold Claims**:
- DRAFT: The kube-public namespace is readable by all clients including those not authenticated.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 10 of 50 — `test-fac-027` | Factual (natural)
**Question**: Why should Kubernetes cluster users avoid creating custom namespaces with the prefix kube-?

**Source Passage Evidence**:
- `k8s-ns-001_c0002`
  > *"kube-public  This namespace is readable by all clients (including those not authenticated). This namespace is mostly reserved for cluster usage, in case that some resources should be visible and readable publicly throughout the whole cluster. The public aspect of this namespace is only a convention, not a requirement.  kube-system  The namespace for objects created by the Kubernetes system.  Worki..."*

**Required Gold Claims**:
- DRAFT: The kube- prefix is reserved for Kubernetes system namespaces.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes:The kube- prefix is reserved for Kubernetes system namespaces; confirm against the complete chunk __________________________________________________

---

### Item 11 of 50 — `test-fac-028` | Factual (natural)
**Question**: What happens when a Deployment is updated while an existing rollout is currently in progress?

**Source Passage Evidence**:
- `k8s-rollback-001_c0018`
  > *"If you update a Deployment while an existing rollout is in progress, the Deployment creates a new ReplicaSet as per the update and start scaling that up, and rolls over the ReplicaSet that it was scaling up previously -- it will add it to its list of old ReplicaSets and start scaling it down.  For example, suppose you create a Deployment to create 5 replicas of nginx:1.14.2, but then update the De..."*

**Required Gold Claims**:
- DRAFT: The Deployment creates a new ReplicaSet, starts scaling it up, and starts scaling down the previously progressing ReplicaSet.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 12 of 50 — `test-fac-029` | Factual (natural)
**Question**: Does the admin ClusterRole in Kubernetes allow write access to resource quotas or to the namespace itself?

**Source Passage Evidence**:
- `k8s-rbac-001_c0030`
  > *"Default ClusterRoleDefault ClusterRoleBindingDescription  cluster-adminsystem:masters groupAllows super-user access to perform any action on any resource. When used in a ClusterRoleBinding, it gives full control over every resource in the cluster and in all namespaces. When used in a RoleBinding, it gives full control over every resource in the role binding's namespace, including the namespace its..."*

**Required Gold Claims**:
- DRAFT: The admin ClusterRole does not allow write access to resource quota or to the namespace itself.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes: The stated restriction on the admin ClusterRole is consistent with Kubernetes RBAC, but the visible excerpt is insufficient.__________________________________________________

---

### Item 13 of 50 — `test-pro-017` | Procedural (natural)
**Question**: What Docker Compose command views live log output of running containers for debugging?

**Source Passage Evidence**:
- `docker-compose-001_c0007`
  > *"``` $ docker compose up  ```  To stop and remove the running services:  ``` $ docker compose down   ```  If you want to monitor the output of your running containers and debug issues, you can view the logs with:  ``` $ docker compose logs  ```  To list all the services along with their current status:  ``` $ docker compose ps  ```  For a full list of all the Compose CLI commands, see the reference..."*

**Required Gold Claims**:
- DRAFT: Use 'docker compose logs' to view logs of running containers.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 14 of 50 — `test-pro-018` | Procedural (natural)
**Question**: What Docker Compose command lists services along with their current container status?

**Source Passage Evidence**:
- `docker-compose-001_c0007`
  > *"``` $ docker compose up  ```  To stop and remove the running services:  ``` $ docker compose down   ```  If you want to monitor the output of your running containers and debug issues, you can view the logs with:  ``` $ docker compose logs  ```  To list all the services along with their current status:  ``` $ docker compose ps  ```  For a full list of all the Compose CLI commands, see the reference..."*

**Required Gold Claims**:
- DRAFT: Use 'docker compose ps' to list services and their current status.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 15 of 50 — `test-pro-019` | Procedural (natural)
**Question**: What kubectl command rolls back a Deployment to its immediate previous revision?

**Source Passage Evidence**:
- `k8s-rollback-001_c0028`
  > *"Follow the steps given below to rollback the Deployment from the current version to the previous version, which is version 2.  Now you've decided to undo the current rollout and rollback to the previous revision:  ``` kubectl rollout undo deployment/nginx-deployment  ```  The output is similar to this:  ``` deployment.apps/nginx-deployment rolled back  ```  Alternatively, you can rollback to a spe..."*

**Required Gold Claims**:
- DRAFT: Run 'kubectl rollout undo deployment/<name>' to rollback to the previous revision.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 16 of 50 — `test-pro-020` | Procedural (natural)
**Question**: How do you set a descriptive change cause annotation on a Deployment using kubectl annotate?

**Source Passage Evidence**:
- `k8s-rollback-001_c0026`
  > *"To fix this, you need to rollback to a previous revision of Deployment that is stable.  Checking Rollout History of a Deployment  Follow the steps given below to check the rollout history:  First, check the revisions of this Deployment:  ``` kubectl rollout history deployment/nginx-deployment  ```  The output is similar to this:  ``` deployments "nginx-deployment" REVISION    CHANGE-CAUSE 1       ..."*

**Required Gold Claims**:
- DRAFT: Use 'kubectl annotate deployment/<name> kubernetes.io/change-cause="<message>"'.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes:The annotation command is valid, but the relevant source text is truncated __________________________________________________

---

### Item 17 of 50 — `test-pro-021` | Procedural (natural)
**Question**: What command lists all existing namespaces in a Kubernetes cluster?

**Source Passage Evidence**:
- `k8s-ns-001_c0002`
  > *"kube-public  This namespace is readable by all clients (including those not authenticated). This namespace is mostly reserved for cluster usage, in case that some resources should be visible and readable publicly throughout the whole cluster. The public aspect of this namespace is only a convention, not a requirement.  kube-system  The namespace for objects created by the Kubernetes system.  Worki..."*

**Required Gold Claims**:
- DRAFT: Run 'kubectl get namespace' to list all namespaces.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes: kubectl get namespace lists namespaces, but the displayed excerpt does not establish this.__________________________________________________

---

### Item 18 of 50 — `test-pro-022` | Procedural (natural)
**Question**: What kubectl command sets the container image of a Deployment named nginx-deployment to nginx:1.16.1?

**Source Passage Evidence**:
- `k8s-rollback-001_c0022`
  > *"Note: A Deployment's revision is created when a Deployment's rollout is triggered. This means that the new revision is created if and only if the Deployment's Pod template (.spec.template) is changed, for example if you update the labels or container images of the template. Other updates, such as scaling the Deployment, do not create a Deployment revision, so that you can facilitate simultaneous m..."*

**Required Gold Claims**:
- DRAFT: Run 'kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1'.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes:The kubectl set image command is valid if the container is named nginx; the excerpt does not establish that container name. __________________________________________________

---

### Item 19 of 50 — `test-pro-023` | Procedural (natural)
**Question**: What command inspects the ReplicaSets managed by Deployments in the current namespace?

**Source Passage Evidence**:
- `k8s-rollback-001_c0012`
  > *"``` NAME               READY   UP-TO-DATE   AVAILABLE   AGE nginx-deployment   3/3     3            3           36s  ```  Run kubectl get rs to see that the Deployment updated the Pods by creating a new ReplicaSet and scaling it up to 3 replicas, as well as scaling down the old ReplicaSet to 0 replicas.  ``` kubectl get rs  ```  The output is similar to this:  ``` NAME                          DES..."*

**Required Gold Claims**:
- DRAFT: Run 'kubectl get rs' to inspect ReplicaSet status and replica counts.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 20 of 50 — `test-pro-024` | Procedural (natural)
**Question**: How do you grant the view ClusterRole to a service account named myapp in namespace acme?

**Source Passage Evidence**:
- `k8s-rbac-001_c0044`
  > *"``` kubectl create rolebinding bob-admin-binding --clusterrole=admin --user=bob --namespace=acme  ```  Within the namespace "acme", grant the permissions in the "view" ClusterRole to the service account in the namespace "acme" named "myapp":  ``` kubectl create rolebinding myapp-view-binding --clusterrole=view --serviceaccount=acme:myapp --namespace=acme  ```  Within the namespace "acme", grant th..."*

**Required Gold Claims**:
- DRAFT: Run 'kubectl create rolebinding myapp-view-binding --clusterrole=view --serviceaccount=acme:myapp --namespace=acme'.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 21 of 50 — `test-pro-025` | Procedural (natural)
**Question**: How do you list hidden dotfile secret keys mounted inside a container volume using standard Linux commands?

**Source Passage Evidence**:
- `k8s-config-002_c0003`
  > *"Note: Files beginning with dot characters are hidden from the output of ls -l; you must use ls -la to see them when listing directory contents.  secret/dotfile-secret.yaml  ``` apiVersion: v1 kind: Secret metadata:   name: dotfile-secret data:   .secret-file: dmFsdWUtMg0KDQo= --- apiVersion: v1 kind: Pod metadata:   name: secret-dotfiles-pod spec:   volumes:     - name: secret-volume       secret:..."*

**Required Gold Claims**:
- DRAFT: Use 'ls -la' to display hidden files beginning with a dot character.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 22 of 50 — `test-pro-026` | Procedural (natural)
**Question**: What kubectl command deletes both myapp and myapp-debug pods after a debugging session?

**Source Passage Evidence**:
- `k8s-incident-003_c0022`
  > *"Don't forget to clean up the debugging Pod when you're finished with it:  ``` kubectl delete pod myapp myapp-debug  ```  Copying a Pod while changing its command  Sometimes it's useful to change the command for a container, for example to add a debugging flag or because the application is crashing.  To simulate a crashing application, use kubectl run to create a container that immediately exits:  ..."*

**Required Gold Claims**:
- DRAFT: Run 'kubectl delete pod myapp myapp-debug'.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 23 of 50 — `test-pro-027` | Procedural (natural)
**Question**: What command inspects node health and status across the cluster?

**Source Passage Evidence**:
- `k8s-incident-001_c0001`
  > *"``` kubectl cluster-info dump  ```  Example: debugging a down/unreachable node  Sometimes when debugging it can be useful to look at the status of a node -- for example, because you've noticed strange behavior of a Pod that's running on the node, or to find out why a Pod won't schedule onto the node. As with Pods, you can use kubectl describe node and kubectl get node -o yaml to retrieve detailed ..."*

**Required Gold Claims**:
- DRAFT: Run 'kubectl get nodes' to see node readiness and roles.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes: 	kubectl get nodes is useful for a status overview, but the visible evidence emphasizes detailed node inspection.__________________________________________________

---

### Item 24 of 50 — `test-pro-028` | Procedural (natural)
**Question**: What command starts all services defined in a compose.yaml file?

**Source Passage Evidence**:
- `docker-compose-001_c0007`
  > *"``` $ docker compose up  ```  To stop and remove the running services:  ``` $ docker compose down   ```  If you want to monitor the output of your running containers and debug issues, you can view the logs with:  ``` $ docker compose logs  ```  To list all the services along with their current status:  ``` $ docker compose ps  ```  For a full list of all the Compose CLI commands, see the reference..."*

**Required Gold Claims**:
- DRAFT: Run 'docker compose up' to start application services.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 25 of 50 — `test-dia-014` | Diagnostic (natural)
**Question**: What does a container's Ready field in describe pod output indicate regarding its readiness probe?

**Source Passage Evidence**:
- `k8s-incident-003_c0004`
  > *"Here you can see configuration information about the container(s) and Pod (labels, resource requirements, etc.), as well as status information about the container(s) and Pod (state, readiness, restart count, events, etc.).  The container state is one of Waiting, Running, or Terminated. Depending on the state, additional information will be provided - here you can see that for a container in Runnin..."*

**Required Gold Claims**:
- DRAFT: Ready indicates whether the container passed its last configured readiness probe.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes: The claim is too absolute about readiness probes; the displayed passage does not fully support that interpretation.__________________________________________________

---

### Item 26 of 50 — `test-dia-015` | Diagnostic (natural)
**Question**: In a Pod's recent event log, what information do the Reason and Message fields provide?

**Source Passage Evidence**:
- `k8s-incident-003_c0005`
  > *"Currently the only Condition associated with a Pod is the binary Ready condition, which indicates that the pod is able to service requests and should be added to the load balancing pools of all matching services.  Lastly, you see a log of recent events related to your Pod. "From" indicates the component that is logging the event. "Reason" and "Message" tell you what happened.  Example: debugging P..."*

**Required Gold Claims**:
- DRAFT: Reason and Message tell you what specific event or issue occurred.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 27 of 50 — `test-dia-016` | Diagnostic (natural)
**Question**: Why do pods stop running on a Kubernetes worker node that transitions to NotReady status?

**Source Passage Evidence**:
- `k8s-incident-001_c0001`
  > *"``` kubectl cluster-info dump  ```  Example: debugging a down/unreachable node  Sometimes when debugging it can be useful to look at the status of a node -- for example, because you've noticed strange behavior of a Pod that's running on the node, or to find out why a Pod won't schedule onto the node. As with Pods, you can use kubectl describe node and kubectl get node -o yaml to retrieve detailed ..."*

**Required Gold Claims**:
- DRAFT: Pods are evicted after five minutes of NotReady status.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes:The five-minute eviction statement is too absolute and is not established by the displayed passage. __________________________________________________

---

### Item 28 of 50 — `test-dia-017` | Diagnostic (natural)
**Question**: Where does the Kubernetes scheduler log messages explaining why a pending pod cannot be scheduled?

**Source Passage Evidence**:
- `k8s-incident-004_c0001`
  > *"Continue debugging depending on the state of the pods.  My pod stays pending  If a Pod is stuck in Pending it means that it can not be scheduled onto a node. Generally this is because there are insufficient resources of one type or another that prevent scheduling. Look at the output of the kubectl describe ... command above. There should be messages from the scheduler about why it can not schedule..."*

**Required Gold Claims**:
- DRAFT: The scheduler logs explanation messages in the events section of kubectl describe pod output.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 29 of 50 — `test-dia-018` | Diagnostic (natural)
**Question**: When a container in a Pod crashes repeatedly, what command provides the crash logs from the previous instance?

**Source Passage Evidence**:
- `k8s-incident-003_c0004`
  > *"Here you can see configuration information about the container(s) and Pod (labels, resource requirements, etc.), as well as status information about the container(s) and Pod (state, readiness, restart count, events, etc.).  The container state is one of Waiting, Running, or Terminated. Depending on the state, additional information will be provided - here you can see that for a container in Runnin..."*

**Required Gold Claims**:
- DRAFT: Use 'kubectl logs <pod-name> -c <container> --previous' to retrieve previous instance logs.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes:The --previous command is technically correct, but the displayed excerpt does not establish it. __________________________________________________

---

### Item 30 of 50 — `test-dia-019` | Diagnostic (natural)
**Question**: What does a Deployment's UP-TO-DATE count reflect during an in-progress rolling update?

**Source Passage Evidence**:
- `k8s-rollback-001_c0005`
  > *"``` NAME               READY   UP-TO-DATE   AVAILABLE   AGE nginx-deployment   0/3     0            0           1s  ```  When you inspect the Deployments in your cluster, the following fields are displayed:  NAME lists the names of the Deployments in the namespace.  READY displays how many replicas of the application are available to your users. It follows the pattern ready/desired.  UP-TO-DATE di..."*

**Required Gold Claims**:
- DRAFT: UP-TO-DATE displays the number of replicas updated to achieve the desired Pod template state.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes: The definition of UP-TO-DATE is correct, but the relevant source sentence is truncated.__________________________________________________

---

### Item 31 of 50 — `test-dia-020` | Diagnostic (natural)
**Question**: What happens to old ReplicaSets when a Deployment's label selector value is updated from v1 to v2?

**Source Passage Evidence**:
- `k8s-rollback-001_c0020`
  > *"Additions: When you create a new Deployment with a narrower selector, the new Deployment must also have a suitable Pod template. If you have an existing manifest and you edit the manifest to narrow the selector, you need to edit the metadata of the Pod template inside that Deployment, adding the new labels to match, as otherwise the API server returns a validation error. This is a non-overlapping ..."*

**Required Gold Claims**:
- DRAFT: Changing the selector value causes the old ReplicaSet to be orphaned and a brand-new ReplicaSet to be created.

- [ ] **Accept**  - [ ] **Amend**  - [X] **Reject**
Revision / Notes: Deployment selectors are immutable after creation. The question assumes an unsupported in-place selector update.__________________________________________________

---

### Item 32 of 50 — `test-dia-021` | Diagnostic (natural)
**Question**: How many total log events are returned by docker events before filters are applied?

**Source Passage Evidence**:
- `docker-incident-002_c0001`
  > *"Usagedocker system events [OPTIONS]  Aliases  An alias is a short or memorable alternative for a longer command.  docker events  Description  Use docker events to get real-time events from the server. These events differ per Docker object type. Different event types have different scopes. Local scoped events are only seen on the node they take place on, and Swarm scoped events are seen on all mana..."*

**Required Gold Claims**:
- DRAFT: Only the last 256 log events are returned.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes: The 256-event limit is consistent with the referenced documentation, but the displayed excerpt does not contain that limit.__________________________________________________

---

### Item 33 of 50 — `test-dia-022` | Diagnostic (natural)
**Question**: What event indicates that a Kubernetes node's kubelet died and is disconnected from the network?

**Source Passage Evidence**:
- `k8s-incident-001_c0001`
  > *"``` kubectl cluster-info dump  ```  Example: debugging a down/unreachable node  Sometimes when debugging it can be useful to look at the status of a node -- for example, because you've noticed strange behavior of a Pod that's running on the node, or to find out why a Pod won't schedule onto the node. As with Pods, you can use kubectl describe node and kubectl get node -o yaml to retrieve detailed ..."*

**Required Gold Claims**:
- DRAFT: Node events show the node has transitioned to NotReady status.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes:NotReady is a node condition, not proof that the kubelet died or the node lost network connectivity. __________________________________________________

---

### Item 34 of 50 — `test-mhp-010` | Multi_hop (natural)
**Question**: How does an RBAC Role enforce namespace boundary restrictions, and how does a RoleBinding link subjects to it?

**Source Passage Evidence**:
- `k8s-rbac-001_c0001`
  > *"``` kube-apiserver --authorization-mode=...,RBAC --other-options --more-options  ```  API objects  The RBAC API declares four kinds of Kubernetes object: Role, ClusterRole, RoleBinding and ClusterRoleBinding. You can describe or amend the RBAC objects using tools such as kubectl, just like any other Kubernetes object.  Caution: These objects, by design, impose access restrictions. If you are makin..."*
- `k8s-rbac-001_c0006`
  > *"access/simple-rolebinding-with-role.yaml  ``` apiVersion: rbac.authorization.k8s.io/v1 # This role binding allows "jane" to read pods in the "default" namespace. # You need to already have a Role named "pod-reader" in that namespace. kind: RoleBinding metadata:   name: read-pods   namespace: default subjects: # You can specify more than one "subject" - kind: User   name: jane # "name" is case sens..."*

**Required Gold Claims**:
- DRAFT: A Role always sets permissions within a specified namespace, and a RoleBinding binds subjects (such as User jane) to that Role.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 35 of 50 — `test-mhp-011` | Multi_hop (natural)
**Question**: How does a Kubernetes Service dynamically discover and update its EndpointSlices as backend Pods scale up?

**Source Passage Evidence**:
- `k8s-svc-001_c0006`
  > *"Kubernetes assigns this Service an IP address (the cluster IP), that is used by the virtual IP address mechanism. For more details on that mechanism, read Virtual IPs and Service Proxies.  The controller for that Service continuously scans for Pods that match its selector, and then makes any necessary updates to the set of EndpointSlices for the Service.  The name of a Service object must be a val..."*
- `k8s-svc-001_c0010`
  > *"``` apiVersion: discovery.k8s.io/v1 kind: EndpointSlice metadata:   name: my-service-1 # by convention, use the name of the Service                      # as a prefix for the name of the EndpointSlice   labels:     # You should set the "kubernetes.io/service-name" label.     # Set its value to match the name of the Service     kubernetes.io/service-name: my-service addressType: IPv4 ports:   - nam..."*

**Required Gold Claims**:
- DRAFT: The Service controller continuously scans for Pods matching its selector and updates the set of EndpointSlices labeled with kubernetes.io/service-name.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 36 of 50 — `test-mhp-012` | Multi_hop (natural)
**Question**: Why does setting a ConfigMap to immutable reduce kube-apiserver load, and how does this affect application configuration updates?

**Source Passage Evidence**:
- `k8s-config-001_c0015`
  > *"protects you from accidental (or unwanted) updates that could cause applications outages  improves performance of your cluster by significantly reducing load on kube-apiserver, by closing watches for ConfigMaps marked as immutable.  You can create an immutable ConfigMap by setting the immutable field to true. For example:  ``` apiVersion: v1 kind: ConfigMap metadata:   ... data:   ... immutable: t..."*

**Required Gold Claims**:
- DRAFT: Marking a ConfigMap immutable reduces load by closing watches, but requires deleting and recreating the ConfigMap and recreating pods to update configuration.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes:The reduced watch load is supported, but recreating Pods is not universally required for every configuration update. __________________________________________________

---

### Item 37 of 50 — `test-mhp-013` | Multi_hop (natural)
**Question**: When a Deployment rollout is updated with a bad container image, how do rollingUpdate parameters prevent a complete cluster outage?

**Source Passage Evidence**:
- `k8s-rollback-001_c0024`
  > *"``` kubectl get pods  ```  The output is similar to this:  ``` NAME                                READY     STATUS             RESTARTS   AGE nginx-deployment-1564180365-70iae   1/1       Running            0          25s nginx-deployment-1564180365-jbqqo   1/1       Running            0          25s nginx-deployment-1564180365-hysrc   1/1       Running            0          25s nginx-deployment-..."*

**Required Gold Claims**:
- DRAFT: The Deployment controller stops the rollout automatically based on maxUnavailable (default 25%) and stops scaling the new ReplicaSet.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes: maxUnavailable limits unavailable replicas; it does not automatically stop a rollout simply because an image is bad.__________________________________________________

---

### Item 38 of 50 — `test-mhp-014` | Multi_hop (natural)
**Question**: How does Docker Compose coordinate multiple services and volumes defined in a single file when services restart?

**Source Passage Evidence**:
- `docker-compose-001_c0001`
  > *"The Compose file, or compose.yaml file, follows the rules provided by the Compose Specification in how to define multi-container applications. This is the Docker Compose implementation of the formal Compose Specification. The Compose application model  Computing components of an application are defined as services. A service is an abstract concept implemented on platforms by running the same conta..."*
- `docker-compose-001_c0007`
  > *"``` $ docker compose up  ```  To stop and remove the running services:  ``` $ docker compose down   ```  If you want to monitor the output of your running containers and debug issues, you can view the logs with:  ``` $ docker compose logs  ```  To list all the services along with their current status:  ``` $ docker compose ps  ```  For a full list of all the Compose CLI commands, see the reference..."*

**Required Gold Claims**:
- DRAFT: Compose starts declared services on a shared network and mounts defined volumes that persist across service stop and down cycles.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
Revision / Notes:	The draft overstates persistence across docker compose down without distinguishing named volumes from anonymous volumes.__________________________________________________

---

### Item 39 of 50 — `test-mhp-015` | Multi_hop (natural)
**Question**: How does the HorizontalPodAutoscaler compute currentMetricValue when targetAverageUtilization is specified across multiple Pods?

**Source Passage Evidence**:
- `k8s-hpa-001_c0007`
  > *"For example, if the current metric value is 200m, and the desired value is 100m, the number of replicas will be doubled, since \( { 200.0 \div 100.0 } = 2.0 \). If the current value is instead 50m, you'll halve the number of replicas, since \( { 50.0 \div 100.0 } = 0.5 \). The control plane skips any scaling action if the ratio is sufficiently close to 1.0 (within a configurable tolerance, 0.1 by ..."*

**Required Gold Claims**:
- DRAFT: currentMetricValue is computed by taking the average of the metric across all Pods in the scale target, skipping scaling if within tolerance.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
Revision / Notes: __________________________________________________

---

### Item 40 of 50 — `test-mhp-016` | Multi_hop (natural)
**Question**: Why must an administrator edit both the Deployment manifest and Pod template labels when narrowing a Deployment label selector?

**Source Passage Evidence**:
- `k8s-rollback-001_c0020`
  > *"Additions: When you create a new Deployment with a narrower selector, the new Deployment must also have a suitable Pod template. If you have an existing manifest and you edit the manifest to narrow the selector, you need to edit the metadata of the Pod template inside that Deployment, adding the new labels to match, as otherwise the API server returns a validation error. This is a non-overlapping ..."*

**Required Gold Claims**:
- DRAFT: Because the new Deployment will not see old Pods, editing both prevents API server validation errors while orphaning the old ReplicaSet.

- [ ] **Accept**  - [ ] **Amend**  - [X] **Reject**
Revision / Notes:The question assumes an existing Deployment's immutable selector can be narrowed. The cited passage discusses creating a new Deployment. __________________________________________________

---

### Item 41 of 50 — `test-una-011` | Unanswerable (perturbation)
**Question**: In a hypothetical system where no documentation exists, in Kubernetes RBAC, what is the default permission model of rules contained within a Role?

**Perturbation Unanswerable Item** (Gold: No valid answer exists):
- [ ] **Confirm Unanswerable**  - [X] **Flag (Answerable from text)**
Notes: Kubernetes RBAC permissions remain additive, with no deny rules. The hypothetical premise does not necessarily remove that answer.__________________________________________________

---

### Item 42 of 50 — `test-una-012` | Unanswerable (perturbation)
**Question**: What access permissions are granted to unauthenticated clients by the default kube-public namespace without any observable failure condition?

**Perturbation Unanswerable Item** (Gold: No valid answer exists):
- [ ] **Confirm Unanswerable**  - [X] **Flag (Answerable from text)**
Notes: The default kube-public namespace is readable by all clients, including unauthenticated clients.__________________________________________________

---

### Item 43 of 50 — `test-una-013` | Unanswerable (perturbation)
**Question**: Can a Kubernetes Deployment's label selector be updated after creation via kubectl patch or kubectl edit in Kubernetes 1.00-alpha?

**Perturbation Unanswerable Item** (Gold: No valid answer exists):
- [ ] **Confirm Unanswerable**  - [X] **Flag (Answerable from text)**
Notes: A Deployment's selector is immutable after creation; adding an unusual version string does not change the answer.__________________________________________________

---

### Item 44 of 50 — `test-una-014` | Unanswerable (perturbation)
**Question**: In a Dockerfile, how do environment variables set using the ENV instruction behave when the spectral-daemonset runs?

**Perturbation Unanswerable Item** (Gold: No valid answer exists):
- [X] **Confirm Unanswerable**  - [ ] **Flag (Answerable from text)**
Notes: spectral-daemonset is an undefined fictional runtime; its behavior cannot be established from the Dockerfile documentation__________________________________________________

---

### Item 45 of 50 — `test-una-015` | Unanswerable (perturbation)
**Question**: What is an image mount in Docker do, and what are its read/write characteristics?

**Perturbation Unanswerable Item** (Gold: No valid answer exists):
- [ ] **Confirm Unanswerable**  - [X] **Flag (Answerable from text)**
Notes:The image-mount question is unchanged from the original factual item __________________________________________________

---

### Item 46 of 50 — `test-una-016` | Unanswerable (perturbation)
**Question**: Why should Kubernetes cluster users avoid creating custom namespaces with the prefix kube- without any observable failure condition?

**Perturbation Unanswerable Item** (Gold: No valid answer exists):
- [ ] **Confirm Unanswerable**  - [X] **Flag (Answerable from text)**
Notes: The kube- prefix remains reserved for Kubernetes system namespaces.__________________________________________________

---

### Item 47 of 50 — `test-una-017` | Unanswerable (perturbation)
**Question**: In a Docker multi-stage build, under what condition are labels from intermediate stages present in the final image in Kubernetes 1.00-alpha?

**Perturbation Unanswerable Item** (Gold: No valid answer exists):
- [ ] **Confirm Unanswerable**  - [X] **Flag (Answerable from text)**
Notes: Docker multi-stage label inheritance does not depend on a Kubernetes version.__________________________________________________

---

### Item 48 of 50 — `test-una-018` | Unanswerable (perturbation)
**Question**: In Kubernetes, what naming convention must a spectral-daemonset object name conform to?

**Perturbation Unanswerable Item** (Gold: No valid answer exists):
- [X] **Confirm Unanswerable**  - [ ] **Flag (Answerable from text)**
Notes: spectral-daemonset is not an established Kubernetes object kind, so its naming convention is undefined.__________________________________________________

---

### Item 49 of 50 — `test-una-019` | Unanswerable (perturbation)
**Question**: In a hypothetical system where no documentation exists, when targetPort is omitted in a Kubernetes Service port definition, what value does it default to?

**Perturbation Unanswerable Item** (Gold: No valid answer exists):
- [] **Confirm Unanswerable**  - [X] **Flag (Answerable from text)**
Notes: The omitted targetPort still defaults to the Service's port value.__________________________________________________

---

### Item 50 of 50 — `test-una-020` | Unanswerable (perturbation)
**Question**: What is the consequence of marking a ConfigMap as immutable regarding future edits to data or binaryData without any observable failure condition?

**Perturbation Unanswerable Item** (Gold: No valid answer exists):
- [ ] **Confirm Unanswerable**  - [X] **Flag (Answerable from text)**
Notes:The ConfigMap immutability rule remains answerable regardless of whether a failure condition is observed. __________________________________________________

---
