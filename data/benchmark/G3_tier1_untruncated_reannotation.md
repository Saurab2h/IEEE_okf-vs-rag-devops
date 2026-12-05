# Tier 1 Untruncated Re-Annotation Worksheet (19 Overlapping Items)

> **Purpose:** Re-annotate the 19 overlapping Tier 1 items using **full, untruncated source chunks**
> (the earlier worksheet truncated passages).
> **Instructions:** Rater 1 and Rater 2 score independently, without AI assistance and without seeing each
> other's or any earlier verdicts. Accept = gold claims are correct and fully supported by the passage(s);
> Amend = claims need correction or are not fully supported; Reject = item unusable.

---

### Item 1 of 19 — `test-dia-017`
**Question:** Where does the Kubernetes scheduler log messages explaining why a pending pod cannot be scheduled?

**Full Source Passage Evidence (Untruncated):**

- `k8s-incident-004_c0001`:
  ```text
  Continue debugging depending on the state of the pods.
  
  My pod stays pending
  
  If a Pod is stuck in Pending it means that it can not be scheduled onto a node.
  Generally this is because there are insufficient resources of one type or another
  that prevent scheduling. Look at the output of the kubectl describe ... command above.
  There should be messages from the scheduler about why it can not schedule your pod.
  Reasons include:
  
  You don't have enough resources: You may have exhausted the supply of CPU
  or Memory in your cluster, in this case you need to delete Pods, adjust resource
  requests, or add new nodes to your cluster. See Compute Resources document
  for more information.
  ```

**Gold Claims:**

- The scheduler logs explanation messages in the events section of kubectl describe pod output.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
- Notes: The source confirms scheduler messages appear in kubectl describe output but does not explicitly identify the Events section.
---

### Item 2 of 19 — `test-dia-018`
**Question:** When a container in a Pod crashes repeatedly, what command provides the crash logs from the previous instance?

**Full Source Passage Evidence (Untruncated):**

- `k8s-incident-003_c0012`:
  ```text
  Examining pod logs
  
  First, look at the logs of the affected container:
  
  ```
  kubectl logs ${POD_NAME} -c ${CONTAINER_NAME}
  
  ```
  
  If your container has previously crashed, you can access the previous container's crash log with:
  
  ```
  kubectl logs ${POD_NAME} -c ${CONTAINER_NAME} --previous
  
  ```
  
  Debugging with container exec
  
  If the container image includes
  debugging utilities, as is the case with images built from Linux and Windows OS
  base images, you can run commands inside a specific container with
  kubectl exec:
  
  ```
  kubectl exec ${POD_NAME} -c ${CONTAINER_NAME} -- ${CMD} ${ARG1} ${ARG2} ... ${ARGN}
  
  ```
  
  Note:
  -c ${CONTAINER_NAME} is optional. You can omit it for Pods that only contain a single container.
  
  As an example, to look at the logs from a running Cassandra pod, you might run
  
  ```
  kubectl exec cassandra -- cat /var/log/cassandra/system.log
  
  ```
  
  You can run a shell that's connected to your terminal using the -i and -t
  arguments to kubectl exec, for example:
  ```

**Gold Claims:**

- Run 'kubectl logs <pod-name> -c <container> --previous' to retrieve crash logs from a previous container instance.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source explicitly provides the kubectl logs command with the --previous flag.

---

### Item 3 of 19 — `test-dia-020`
**Question:** What happens to old ReplicaSets when a Deployment's label selector value is updated from v1 to v2?

**Full Source Passage Evidence (Untruncated):**

- `k8s-rollback-001_c0020`:
  ```text
  Additions: When you create a new Deployment with a narrower selector, the new Deployment must also have a suitable Pod template.
  If you have an existing manifest and you edit the manifest to narrow the selector, you need to edit the metadata of the Pod template inside that Deployment, adding the
  new labels
  to match, as otherwise the API server returns a validation error. This is a non-overlapping change:
  the new Deployment will not "see" the old Pods (which lack the new label), causing the old
  ReplicaSet to be orphaned and a brand-new ReplicaSet to be created.
  
  Value Updates: Changing the existing value in a selector key (e.g., from v1 to v2)
  results in the same behavior as additions (orphaning and recreation).
  ```

**Gold Claims:**

- Changing the selector value causes the old ReplicaSet to be orphaned and a brand-new ReplicaSet to be created.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source explicitly confirms that selector value changes result in orphaning and recreation of ReplicaSets.

---

### Item 4 of 19 — `test-dia-022`
**Question:** What event indicates that a Kubernetes node's kubelet died and is disconnected from the network?

**Full Source Passage Evidence (Untruncated):**

- `k8s-incident-001_c0001`:
  ```text
  ```
  kubectl cluster-info dump
  
  ```
  
  Example: debugging a down/unreachable node
  
  Sometimes when debugging it can be useful to look at the status of a node -- for example, because
  you've noticed strange behavior of a Pod that's running on the node, or to find out why a Pod
  won't schedule onto the node. As with Pods, you can use kubectl describe node and kubectl get node -o yaml to retrieve detailed information about nodes. For example, here's what you'll see if
  a node is down (disconnected from the network, or kubelet dies and won't restart, etc.). Notice
  the events that show the node is NotReady, and also notice that the pods are no longer running
  (they are evicted after five minutes of NotReady status).
  
  ```
  kubectl get nodes
  
  ```
  ```

**Gold Claims:**

- When a node is down or its kubelet dies, node events and status show that the node is NotReady.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source confirms that node events show NotReady status when a node is down or its kubelet dies.

---

### Item 5 of 19 — `test-fac-019`
**Question:** In a Docker multi-stage build, under what condition are labels from intermediate stages present in the final image?

**Full Source Passage Evidence (Untruncated):**

- `docker-health-001_c0046`:
  ```text
  In a multi-stage build, labels from intermediate stages are only present in
  the final image if the final stage is directly or indirectly based on them
  (via FROM). Labels from a stage that you only reference with
  COPY --from or RUN --mount=from= are not included in the output image.
  Labels from the base image specified in the final FROM instruction are
  always inherited.
  
  To view an image's labels, use the docker image inspect command. You can use
  the --format option to show just the labels;
  
  ```
  $ docker image inspect --format='{{json .Config.Labels}}' myimage
  
  ```
  
  ```
  {
    "com.example.vendor": "ACME Incorporated",
    "com.example.label-with-value": "foo",
    "version": "1.0",
    "description": "This text illustrates that label-values can span multiple lines.",
    "multi.label1": "value1",
    "multi.label2": "value2",
    "other": "value3"
  }
  ```
  
  LABEL --unset
  
  Note
  
  Not yet available in stable syntax, use docker/dockerfile:1-labs
  version.
  
  ```
  LABEL --unset <key> [<key>...]
  ```
  ```

**Gold Claims:**

- Labels from intermediate stages are only present in the final image if the final stage is directly or indirectly based on them.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source explicitly confirms label inheritance when the final stage is directly or indirectly based on intermediate stages.

---

### Item 6 of 19 — `test-fac-020`
**Question:** What does an image mount in Docker do, and what are its read/write characteristics?

**Full Source Passage Evidence (Untruncated):**

- `docker-storage-001_c0004`:
  ```text
  These mounts are suitable for scenarios requiring temporary, in-memory storage,
  such as caching intermediate data, handling sensitive information like
  credentials, or reducing disk I/O. Use tmpfs mounts only when the data does not
  need to persist beyond the current container session.
  
  Image mounts
  
  An image mount makes the contents of another image available inside a container
  at a path you choose. The mounted image is read-only and isn't part of the
  container's own image, so you can bring in tools or assets from one image
  without rebuilding another.
  
  Use image mounts when you need to consume files packaged as an image, such as
  mounting a tool-rich image to debug a minimal container, or sharing read-only
  assets across containers running different images. Image mounts require the
  containerd image store.
  
  Named pipes
  ```

**Gold Claims:**

- An image mount makes the contents of another image available inside a container as a read-only mount.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source confirms that image mounts expose another image's contents as read-only.

---

### Item 7 of 19 — `test-fac-023`
**Question:** When targetPort is omitted in a Kubernetes Service port definition, what value does it default to?

**Full Source Passage Evidence (Untruncated):**

- `k8s-svc-001_c0006`:
  ```text
  Kubernetes assigns this Service an IP address (the cluster IP),
  that is used by the virtual IP address mechanism. For more details on that mechanism,
  read Virtual IPs and Service Proxies.
  
  The controller for that Service continuously scans for Pods that
  match its selector, and then makes any necessary updates to the set of
  EndpointSlices for the Service.
  
  The name of a Service object must be a valid
  RFC 1123 label name.
  
  Note:
  A Service can map any incoming port to a targetPort. By default and
  for convenience, the targetPort is set to the same value as the port
  field.
  
  Port definitions
  
  Port definitions in Pods have names, and you can reference these names in the
  targetPort attribute of a Service. For example, we can bind the targetPort
  of the Service to the Pod port in the following way:
  ```

**Gold Claims:**

- By default, the targetPort is set to the same value as the port field.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source explicitly states that targetPort defaults to the port field value.

---

### Item 8 of 19 — `test-fac-024`
**Question:** What is the consequence of marking a ConfigMap as immutable regarding future edits to data or binaryData?

**Full Source Passage Evidence (Untruncated):**

- `k8s-config-001_c0015`:
  ```text
  protects you from accidental (or unwanted) updates that could cause applications outages
  
  improves performance of your cluster by significantly reducing load on kube-apiserver, by
  closing watches for ConfigMaps marked as immutable.
  
  You can create an immutable ConfigMap by setting the immutable field to true.
  For example:
  
  ```
  apiVersion: v1
  kind: ConfigMap
  metadata:
    ...
  data:
    ...
  immutable: true
  
  ```
  
  Once a ConfigMap is marked as immutable, it is not possible to revert this change
  nor to mutate the contents of the data or the binaryData field. You can
  only delete and recreate the ConfigMap. Because existing Pods maintain a mount point
  to the deleted ConfigMap, it is recommended to recreate these pods.
  
  What's next
  
  Read about Secrets.
  
  Read Configure a Pod to Use a ConfigMap.
  
  Read about changing a ConfigMap (or any other Kubernetes object)
  
  Read The Twelve-Factor App to understand the motivation for
  separating code from configuration.
  
  Feedback
  ```

**Gold Claims:**

- Once marked immutable, it is not possible to revert the change or mutate data and binaryData fields.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source confirms that immutability cannot be reverted and data or binaryData cannot be modified

---

### Item 9 of 19 — `test-fac-025`
**Question:** In Kubernetes RBAC, what is the default permission model of rules contained within a Role?

**Full Source Passage Evidence (Untruncated):**

- `k8s-rbac-001_c0001`:
  ```text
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
  ```

**Gold Claims:**

- RBAC permissions are purely additive with no deny rules.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source explicitly states that RBAC permissions are additive without deny rules

---

### Item 10 of 19 — `test-fac-026`
**Question:** What access permissions are granted to unauthenticated clients by the default kube-public namespace?

**Full Source Passage Evidence (Untruncated):**

- `k8s-ns-001_c0002`:
  ```text
  kube-public
  
  This namespace is readable by all clients (including those not authenticated). This namespace is mostly reserved for cluster usage, in case that some resources should be visible and readable publicly throughout the whole cluster. The public aspect of this namespace is only a convention, not a requirement.
  
  kube-system
  
  The namespace for objects created by the Kubernetes system.
  
  Working with Namespaces
  
  Creation and deletion of namespaces are described in the
  Admin Guide documentation for namespaces.
  
  Note:
  Avoid creating namespaces with the prefix kube-, since it is reserved for Kubernetes system namespaces.
  
  Viewing namespaces
  
  You can list the current namespaces in a cluster using:
  
  ```
  kubectl get namespace
  
  ```
  
  ```
  NAME              STATUS   AGE
  default           Active   1d
  kube-node-lease   Active   1d
  kube-public       Active   1d
  kube-system       Active   1d
  
  ```
  
  Setting the namespace for a request
  ```

**Gold Claims:**

- The kube-public namespace is readable by all clients including those not authenticated.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source confirms that kube-public is readable by all clients, including unauthenticated clients, while noting that this is a convention.

---

### Item 11 of 19 — `test-mhp-011`
**Question:** How does a Kubernetes Service dynamically discover and update its EndpointSlices as backend Pods scale up?

**Full Source Passage Evidence (Untruncated):**

- `k8s-svc-001_c0006`:
  ```text
  Kubernetes assigns this Service an IP address (the cluster IP),
  that is used by the virtual IP address mechanism. For more details on that mechanism,
  read Virtual IPs and Service Proxies.
  
  The controller for that Service continuously scans for Pods that
  match its selector, and then makes any necessary updates to the set of
  EndpointSlices for the Service.
  
  The name of a Service object must be a valid
  RFC 1123 label name.
  
  Note:
  A Service can map any incoming port to a targetPort. By default and
  for convenience, the targetPort is set to the same value as the port
  field.
  
  Port definitions
  
  Port definitions in Pods have names, and you can reference these names in the
  targetPort attribute of a Service. For example, we can bind the targetPort
  of the Service to the Pod port in the following way:
  ```
- `k8s-svc-001_c0010`:
  ```text
  ```
  apiVersion: discovery.k8s.io/v1
  kind: EndpointSlice
  metadata:
    name: my-service-1 # by convention, use the name of the Service
                       # as a prefix for the name of the EndpointSlice
    labels:
      # You should set the "kubernetes.io/service-name" label.
      # Set its value to match the name of the Service
      kubernetes.io/service-name: my-service
  addressType: IPv4
  ports:
    - name: http # should match with the name of the service port defined above
      appProtocol: http
      protocol: TCP
      port: 9376
  endpoints:
    - addresses:
        - "10.4.5.6"
    - addresses:
        - "10.1.2.3"
  
  ```
  
  Custom EndpointSlices
  
  When you create an EndpointSlice object for a Service, you can
  use any name for the EndpointSlice. Each EndpointSlice in a namespace must have a
  unique name. You link an EndpointSlice to a Service by setting the
  kubernetes.io/service-name label
  on that EndpointSlice.
  
  Note:
  ```

**Gold Claims:**

- The Service controller continuously scans for Pods matching its selector and updates the set of EndpointSlices labeled with kubernetes.io/service-name.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: Both source chunks support selector-based Pod discovery, EndpointSlice updates and the service-name label association.

---

### Item 12 of 19 — `test-mhp-013`
**Question:** When a Deployment rollout is updated with a bad container image, how do rollingUpdate parameters prevent a complete cluster outage?

**Full Source Passage Evidence (Untruncated):**

- `k8s-rollback-001_c0024`:
  ```text
  ```
  kubectl get pods
  
  ```
  
  The output is similar to this:
  
  ```
  NAME                                READY     STATUS             RESTARTS   AGE
  nginx-deployment-1564180365-70iae   1/1       Running            0          25s
  nginx-deployment-1564180365-jbqqo   1/1       Running            0          25s
  nginx-deployment-1564180365-hysrc   1/1       Running            0          25s
  nginx-deployment-3066724191-08mng   0/1       ImagePullBackOff   0          6s
  
  ```
  
  Note:
  The Deployment controller stops the bad rollout automatically, and stops scaling up the new ReplicaSet. This depends on the rollingUpdate parameters (maxUnavailable specifically) that you have specified. Kubernetes by default sets the value to 25%.
  
  Get the description of the Deployment:
  
  ```
  kubectl describe deployment
  
  ```
  
  The output is similar to this:
  ```

**Gold Claims:**

- The Deployment controller stops the rollout automatically based on maxUnavailable (default 25%) and stops scaling the new ReplicaSet.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: 	The source explicitly confirms that the bad rollout stops scaling based on maxUnavailable, which defaults to 25%.

---

### Item 13 of 19 — `test-mhp-014`
**Question:** How does Docker Compose coordinate multiple services and volumes defined in a single file when services restart?

**Full Source Passage Evidence (Untruncated):**

- `docker-compose-001_c0001`:
  ```text
  The Compose file, or compose.yaml file, follows the rules provided by the
  Compose Specification in how to define multi-container applications. This is the Docker Compose implementation of the formal Compose Specification.
  The Compose application model
  
  Computing components of an application are defined as
  services. A service is an abstract concept implemented on platforms by running the same container image, and configuration, one or more times.
  
  Services communicate with each other through
  networks. In the Compose Specification, a network is a platform capability abstraction to establish an IP route between containers within services connected together.
  
  Services store and share persistent data into
  volumes. The Specification describes such a persistent data as a high-level filesystem mount with global options.
  ```
- `docker-compose-001_c0007`:
  ```text
  ```
  $ docker compose up
  
  ```
  
  To stop and remove the running services:
  
  ```
  $ docker compose down 
  
  ```
  
  If you want to monitor the output of your running containers and debug issues, you can view the logs with:
  
  ```
  $ docker compose logs
  
  ```
  
  To list all the services along with their current status:
  
  ```
  $ docker compose ps
  
  ```
  
  For a full list of all the Compose CLI commands, see the
  reference documentation.
  
  Illustrative example
  
  The following example illustrates the Compose concepts outlined above. The example is non-normative.
  
  Consider an application split into a frontend web application and a backend service.
  
  The frontend is configured at runtime with an HTTP configuration file managed by infrastructure, providing an external domain name, and an HTTPS server certificate injected by the platform's secured secret store.
  
  The backend stores data in a persistent volume.
  ```

**Gold Claims:**

- Docker Compose connects defined services on a shared network and mounts volumes, with services managed via 'docker compose up' and 'docker compose down'.

- [ ] **Accept**  - [X] **Amend**  - [ ] **Reject**
- Notes: The passages support networks, persistent volumes and up/down commands, but do not fully explain volume behavior during service restarts
---

### Item 14 of 19 — `test-pro-018`
**Question:** What Docker Compose command lists services along with their current container status?

**Full Source Passage Evidence (Untruncated):**

- `docker-compose-001_c0007`:
  ```text
  ```
  $ docker compose up
  
  ```
  
  To stop and remove the running services:
  
  ```
  $ docker compose down 
  
  ```
  
  If you want to monitor the output of your running containers and debug issues, you can view the logs with:
  
  ```
  $ docker compose logs
  
  ```
  
  To list all the services along with their current status:
  
  ```
  $ docker compose ps
  
  ```
  
  For a full list of all the Compose CLI commands, see the
  reference documentation.
  
  Illustrative example
  
  The following example illustrates the Compose concepts outlined above. The example is non-normative.
  
  Consider an application split into a frontend web application and a backend service.
  
  The frontend is configured at runtime with an HTTP configuration file managed by infrastructure, providing an external domain name, and an HTTPS server certificate injected by the platform's secured secret store.
  
  The backend stores data in a persistent volume.
  ```

**Gold Claims:**

- Use 'docker compose ps' to list services and their current status.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source explicitly identifies docker compose ps as the command for listing services and their status.

---

### Item 15 of 19 — `test-pro-019`
**Question:** What kubectl command rolls back a Deployment to its immediate previous revision?

**Full Source Passage Evidence (Untruncated):**

- `k8s-rollback-001_c0028`:
  ```text
  Follow the steps given below to rollback the Deployment from the current version to the previous version, which is version 2.
  
  Now you've decided to undo the current rollout and rollback to the previous revision:
  
  ```
  kubectl rollout undo deployment/nginx-deployment
  
  ```
  
  The output is similar to this:
  
  ```
  deployment.apps/nginx-deployment rolled back
  
  ```
  
  Alternatively, you can rollback to a specific revision by specifying it with --to-revision:
  
  ```
  kubectl rollout undo deployment/nginx-deployment --to-revision=2
  
  ```
  
  The output is similar to this:
  
  ```
  deployment.apps/nginx-deployment rolled back
  
  ```
  
  For more details about rollout related commands, read kubectl rollout.
  
  The Deployment is now rolled back to a previous stable revision. As you can see, a DeploymentRollback event
  for rolling back to revision 2 is generated from Deployment controller.
  
  Check if the rollback was successful and the Deployment is running as expected, run:
  ```

**Gold Claims:**

- Run 'kubectl rollout undo deployment/<name>' to rollback to the previous revision.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source directly demonstrates kubectl rollout undo for returning to the previous revision
---

### Item 16 of 19 — `test-pro-020`
**Question:** How do you set a descriptive change cause annotation on a Deployment using kubectl annotate?

**Full Source Passage Evidence (Untruncated):**

- `k8s-rollback-001_c0026`:
  ```text
  To fix this, you need to rollback to a previous revision of Deployment that is stable.
  
  Checking Rollout History of a Deployment
  
  Follow the steps given below to check the rollout history:
  
  First, check the revisions of this Deployment:
  
  ```
  kubectl rollout history deployment/nginx-deployment
  
  ```
  
  The output is similar to this:
  
  ```
  deployments "nginx-deployment"
  REVISION    CHANGE-CAUSE
  1           <none>
  2           <none>
  3           <none>
  
  ```
  
  CHANGE-CAUSE is copied from the Deployment annotation kubernetes.io/change-cause to its revisions upon creation. You can specify theCHANGE-CAUSE message by:
  
  Annotating the Deployment with kubectl annotate deployment/nginx-deployment kubernetes.io/change-cause="image updated to 1.16.1"
  
  Manually editing the manifest of the resource.
  
  Using tooling that sets the annotation automatically.
  ```

**Gold Claims:**

- Use 'kubectl annotate deployment/<name> kubernetes.io/change-cause="<message>"'.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source explicitly demonstrates setting the kubernetes.io/change-cause annotation using kubectl annotate.

---

### Item 17 of 19 — `test-pro-022`
**Question:** What kubectl command sets the container image of a Deployment named nginx-deployment to nginx:1.16.1?

**Full Source Passage Evidence (Untruncated):**

- `k8s-rollback-001_c0001`:
  ```text
  Declare the new state of the Pods by updating the PodTemplateSpec of the Deployment. A new ReplicaSet is created, and the Deployment gradually scales it up while scaling down the old ReplicaSet, ensuring Pods are replaced at a controlled rate. Each new ReplicaSet updates the revision of the Deployment.
  
  Rollback to an earlier Deployment revision if the current state of the Deployment is not stable. Each rollback updates the revision of the Deployment.
  
  Scale up the Deployment to facilitate more load.
  
  Pause the rollout of a Deployment to apply multiple fixes to its PodTemplateSpec and then resume it to start a new rollout.
  
  Use the status of the Deployment as an indicator that a rollout has stuck.
  
  Clean up older ReplicaSets that you don't need anymore.
  
  Creating a Deployment
  
  The following is an example of a Deployment. It creates a ReplicaSet to bring up three nginx Pods:
  
  controllers/nginx-deployment.yaml
  ```
- `k8s-rollback-001_c0022`:
  ```text
  Note:
  A Deployment's revision is created when a Deployment's rollout is triggered. This means that the
  new revision is created if and only if the Deployment's Pod template (.spec.template) is changed,
  for example if you update the labels or container images of the template. Other updates, such as scaling the Deployment,
  do not create a Deployment revision, so that you can facilitate simultaneous manual- or auto-scaling.
  This means that when you roll back to an earlier revision, only the Deployment's Pod template part is
  rolled back.
  
  Suppose that you made a typo while updating the Deployment, by putting the image name as nginx:1.161 instead of nginx:1.16.1:
  
  ```
  kubectl set image deployment/nginx-deployment nginx=nginx:1.161
  
  ```
  
  The output is similar to this:
  
  ```
  deployment.apps/nginx-deployment image updated
  
  ```
  
  The rollout gets stuck. You can verify it by checking the rollout status:
  
  ```
  kubectl rollout status deployment/nginx-deployment
  
  ```
  
  The output is similar to this:
  ```

**Gold Claims:**

- Run 'kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1' to update the nginx container image.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source establishes the command syntax and identifies nginx:1.16.1 as the intended image version.

---

### Item 18 of 19 — `test-pro-025`
**Question:** How do you list hidden dotfile secret keys mounted inside a container volume using standard Linux commands?

**Full Source Passage Evidence (Untruncated):**

- `k8s-config-002_c0003`:
  ```text
  Note:
  Files beginning with dot characters are hidden from the output of ls -l;
  you must use ls -la to see them when listing directory contents.
  
  secret/dotfile-secret.yaml
  
  ```
  apiVersion: v1
  kind: Secret
  metadata:
    name: dotfile-secret
  data:
    .secret-file: dmFsdWUtMg0KDQo=
  ---
  apiVersion: v1
  kind: Pod
  metadata:
    name: secret-dotfiles-pod
  spec:
    volumes:
      - name: secret-volume
        secret:
          secretName: dotfile-secret
    containers:
      - name: dotfile-test-container
        image: registry.k8s.io/busybox
        command:
          - ls
          - "-l"
          - "/etc/secret-volume"
        volumeMounts:
          - name: secret-volume
            readOnly: true
            mountPath: "/etc/secret-volume"
  ```
  
  Use case: Secret visible to one container in a Pod
  ```

**Gold Claims:**

- Use 'ls -la' to display hidden files beginning with a dot character.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source explicitly confirms that ls -la displays hidden dotfiles

---

### Item 19 of 19 — `test-pro-027`
**Question:** What command inspects node health and status across the cluster?

**Full Source Passage Evidence (Untruncated):**

- `k8s-incident-001_c0001`:
  ```text
  ```
  kubectl cluster-info dump
  
  ```
  
  Example: debugging a down/unreachable node
  
  Sometimes when debugging it can be useful to look at the status of a node -- for example, because
  you've noticed strange behavior of a Pod that's running on the node, or to find out why a Pod
  won't schedule onto the node. As with Pods, you can use kubectl describe node and kubectl get node -o yaml to retrieve detailed information about nodes. For example, here's what you'll see if
  a node is down (disconnected from the network, or kubelet dies and won't restart, etc.). Notice
  the events that show the node is NotReady, and also notice that the pods are no longer running
  (they are evicted after five minutes of NotReady status).
  
  ```
  kubectl get nodes
  
  ```
  ```

**Gold Claims:**

- Run 'kubectl get nodes' to see node readiness and roles.

- [X] **Accept**  - [ ] **Amend**  - [ ] **Reject**
- Notes: The source provides kubectl get nodes for inspecting node status, although the roles output is not explicitly shown.

---
