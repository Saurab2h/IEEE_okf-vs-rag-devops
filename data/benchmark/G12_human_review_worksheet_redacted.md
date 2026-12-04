# Gate G12 — Minimally Redacted Blinded Human Review Worksheet (DEV-013)

- **Seed**: `42` (exact same 27 sampled review IDs as original export)
- **Failure Taxonomy Sample**: `15` items (`REV-FAIL-01` .. `REV-FAIL-15`)
- **Judge Disagreement Sample**: `12` items (`REV-JUD-01` .. `REV-JUD-12`)
- **Redaction**: `13` candidate answers had echoed retriever arm tags masked (`[REDACTED-ARM-TAG]`, `[REDACTED-SCORE]`, `[REDACTED-NAV]`, `[REDACTED-EXT]`). Raw G10 predictions are unmodified.

## Annotation Decision Rules
- **Human Correctness Verdict (single-select)**: `Correct` (all key facts accurate, no material error) | `Partially Correct` (partial facts or minor omission) | `Incorrect` (wrong, false claim, or misses core answer).
- **Claim-Support Verdict (single-select)**: `Entails` (supports all gold facts in evidence) | `Partial` (supports subset) | `Does Not Entail` (fails to support) | `N/A (Unanswerable)`.
- **Abstention Verdict (single-select)**: `Appropriate Abstention` (abstains on unanswerable) | `Over-Refusal` (abstains on answerable) | `Attempted Answer` (answers answerable) | `Hallucinated on Unanswerable` (answers unanswerable).
- **Error Taxonomy (multi-label allowed — check all that apply)**: Multiple labels may co-occur. Because retrieved context chunks are hidden under strict blinding, mark `Retrieval/Context Failure` when the answer lacks corpus facts without hallucinating; post-unblinding deterministic log checks (`retrieved_source_ids` vs `evidence_tokens`) separate `Retrieval Miss` from `Context Truncation`.

---

## REV-FAIL-01 (failure_taxonomy)

**Question:** How does an RBAC Role enforce namespace boundary restrictions, and how does a RoleBinding link subjects to it?

**Candidate Answer:**
```text
According to the provided documentation, specifically [k8s-rbac-001_c0001] and [k8s-rbac-001_c0023], an RBAC Role enforces namespace boundary restrictions by always setting permissions within a particular namespace. When creating a Role, you must specify the namespace it belongs in.

For example, in the documentation, it is mentioned that "A Role always sets permissions within a particular namespace; when you create a Role, you have to specify the namespace it belongs in."

On the other hand, a RoleBinding links subjects to a Role, but it does not enforce namespace boundary restrictions. Instead, it grants permissions within a specific namespace (as mentioned in [k8s-rbac-001_c0023]): "A RoleBinding grants permissions within a specific namespace whereas a ClusterRoleBinding grants that access cluster-wide."

However, it is also mentioned in [k8s-rbac-001_c0039] that "You can only create/update a role binding if you already have all the permissions contained in the referenced role (at the same scope as the role binding) or if you have been authorized to perform the bind verb on the referenced role."

In summary, an RBAC Role enforces namespace boundary restrictions by setting permissions within a specific namespace, while a RoleBinding links subjects to a Role but does not enforce namespace boundary restrictions.
```

**Supporting Corpus Evidence:**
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
- `k8s-rbac-001_c0006`:
  ```text
  access/simple-rolebinding-with-role.yaml
  
  ```
  apiVersion: rbac.authorization.k8s.io/v1
  # This role binding allows "jane" to read pods in the "default" namespace.
  # You need to already have a Role named "pod-reader" in that namespace.
  kind: RoleBinding
  metadata:
    name: read-pods
    namespace: default
  subjects:
  # You can specify more than one "subject"
  - kind: User
    name: jane # "name" is case sensitive
    apiGroup: rbac.authorization.k8s.io
  roleRef:
    # "roleRef" specifies the binding to a Role / ClusterRole
    kind: Role #this must be Role or ClusterRole
    name: pod-reader # this must match the name of the Role or ClusterRole you wish to bind to
    apiGroup: rbac.authorization.k8s.io
  
  ```
  
  A RoleBinding can also reference a ClusterRole to grant the permissions defined in that
  ClusterRole to resources inside the RoleBinding's namespace. This kind of reference
  lets you define a set of common roles across your cluster, then reuse them within
  multiple namespaces.
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-02 (failure_taxonomy)

**Question:** What kubectl command binds the cluster-admin ClusterRole to user root across the entire cluster?

**Candidate Answer:**
```text
Based on the provided documentation, there is no specific kubectl command that binds the cluster-admin ClusterRole to user root across the entire cluster. The documentation focuses on the `kubectl rollout` command and its related operations, as well as various options and parameters for the `kubectl` tool. It does not contain information about binding a specific ClusterRole to a user across the entire cluster.

Therefore, I cannot answer based on the provided documentation.
```

**Supporting Corpus Evidence:**
- `k8s-rbac-001_c0044`:
  ```text
  ```
  kubectl create rolebinding bob-admin-binding --clusterrole=admin --user=bob --namespace=acme
  
  ```
  
  Within the namespace "acme", grant the permissions in the "view" ClusterRole to the service account in the namespace "acme" named "myapp":
  
  ```
  kubectl create rolebinding myapp-view-binding --clusterrole=view --serviceaccount=acme:myapp --namespace=acme
  
  ```
  
  Within the namespace "acme", grant the permissions in the "view" ClusterRole to a service account in the namespace "myappnamespace" named "myapp":
  
  ```
  kubectl create rolebinding myappnamespace-myapp-view-binding --clusterrole=view --serviceaccount=myappnamespace:myapp --namespace=acme
  
  ```
  
  kubectl create clusterrolebinding
  
  Grants a ClusterRole across the entire cluster (all namespaces). Examples:
  
  Across the entire cluster, grant the permissions in the "cluster-admin" ClusterRole to a user named "root":
  
  ```
  kubectl create clusterrolebinding root-cluster-admin-binding --clusterrole=cluster-admin --user=root
  
  ```
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-03 (failure_taxonomy)

**Question:** In a Dockerfile, how do environment variables set using the ENV instruction behave when the container runs?

**Candidate Answer:**
```text
Based on the provided documentation, I can answer the question as follows:

When a container runs, environment variables set using the ENV instruction are available to all subsequent instructions in the build stage. However, the documentation does not explicitly state how these environment variables behave when the container is run.

To answer this question, I would need more information about the behavior of environment variables when the container is run. The provided documentation only discusses the behavior of environment variables within the build stage, not when the container is running.

Therefore, I cannot provide a definitive answer to this question based on the provided documentation.
```

**Supporting Corpus Evidence:**
- `docker-health-001_c0051`:
  ```text
  ```
  ENV MY_NAME="John Doe" MY_DOG=Rex\ The\ Dog \
      MY_CAT=fluffy
  ```
  
  The environment variables set using ENV will persist when a container is run
  from the resulting image. You can view the values using docker inspect, and
  change them using docker run --env <key>=<value>.
  
  A stage inherits any environment variables that were set using ENV by its
  parent stage or any ancestor. Refer to the multi-stage builds section
  in the manual for more information.
  
  Environment variable persistence can cause unexpected side effects. For example,
  setting ENV DEBIAN_FRONTEND=noninteractive changes the behavior of apt-get,
  and may confuse users of your image.
  
  If an environment variable is only needed during build, and not in the final
  image, consider setting a value for a single command instead:
  
  ```
  RUN DEBIAN_FRONTEND=noninteractive apt-get update && apt-get install -y ...
  ```
  
  Or using ARG, which is not persisted in the final image:
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-04 (failure_taxonomy)

**Question:** In Docker, does data stored inside a tmpfs mount persist after the spectral-daemonset stops?

**Candidate Answer:**
```text
No, data stored inside a tmpfs mount does not persist after the spectral-daemonset stops. The data is stored in the host machine's memory and is lost when the container is stopped or restarted, or when the host is rebooted.
```

**Supporting Corpus Evidence:**
- *(No gold corpus passage — unanswerable perturbation item)*

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-05 (failure_taxonomy)

**Question:** What cascade of events occurs across node and controller-manager components when a Kubernetes node loses network connectivity?

**Candidate Answer:**
```text
Based on the provided documentation, there is no specific information that directly addresses the cascade of events that occur when a Kubernetes node loses network connectivity. The documentation covers various aspects of Kubernetes, including StatefulSets, debugging nodes and Pods, and node affinity, but does not detail the sequence of events that happen when a node loses network connectivity.

Therefore, I cannot provide a detailed answer based solely on the provided evidence.
```

**Supporting Corpus Evidence:**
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
- `k8s-incident-001_c0002`:
  ```text
  ```
  kubectl get nodes
  
  ```
  
  ```
  NAME                     STATUS       ROLES     AGE     VERSION
  kube-worker-1            NotReady     <none>    1h      v1.23.3
  kubernetes-node-bols     Ready        <none>    1h      v1.23.3
  kubernetes-node-st6x     Ready        <none>    1h      v1.23.3
  kubernetes-node-unaj     Ready        <none>    1h      v1.23.3
  
  ```
  
  ```
  kubectl describe node kube-worker-1
  
  ```
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-06 (failure_taxonomy)

**Question:** In Docker, does data stored inside a tmpfs mount persist after the container stops?

**Candidate Answer:**
```text
Based on the provided documentation, I couldn't find any information that directly addresses the persistence of data stored inside a tmpfs mount after a container stops.

The documentation for Docker container logs ([docker-incident-001[REDACTED-EXT]](docker-incident-001[REDACTED-EXT])) does not mention tmpfs mounts or their persistence after container shutdown.

However, the documentation for tmpfs mounts in general does mention that data stored on a tmpfs mount is lost when the mount is unmounted or the system is rebooted. ([tmpfs(7)](https://man7.org/linux/man-pages/man7/tmpfs.7.html) from the Linux manual pages)

If you're looking for information on how to persist data stored inside a tmpfs mount, I recommend checking the documentation for the specific Linux distribution or operating system you're using, as well as any additional configuration or tools you may be using to manage tmpfs mounts.

I couldn't find any information in the provided documentation that would allow me to answer this question with certainty.
```

**Supporting Corpus Evidence:**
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

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-07 (failure_taxonomy)

**Question:** How do you retrieve previous container logs for a container that has crashed and restarted?

**Candidate Answer:**
```text
To retrieve previous container logs for a container that has crashed and restarted, you can use the `docker logs` command with the `--tail` and `--since` options. The `--tail` option allows you to specify how many lines of logs to show from the end of the logs, and the `--since` option lets you specify the time range from which you want to retrieve the logs.

Here is an example of how you can use these options:

```bash
docker logs --tail all --since 24h CONTAINER_NAME
```

In this command:
- `--tail all` indicates that you want to see all the logs from the container.
- `--since 24h` specifies that you want to see logs from the last 24 hours.
- `CONTAINER_NAME` is the name or ID of the container you are interested in.

This command will fetch and display the logs from the container starting from the beginning of the specified time range (24 hours ago) until the end of the container's logs. If the container has restarted, this will include logs from the restarts as well.

If you want to see logs from a specific point in time, you can use the `--until` option instead of `--since`:

```bash
docker logs --tail all --until 24h ago CONTAINER_NAME
```

This command will fetch logs from 24 hours ago until the end of the container's logs.

By using these options, you can gather logs from the last 24 hours, which should include logs from the container's restarts.
```

**Supporting Corpus Evidence:**
- `k8s-incident-003_c0004`:
  ```text
  Here you can see configuration information about the container(s) and Pod (labels, resource requirements, etc.), as well as status information about the container(s) and Pod (state, readiness, restart count, events, etc.).
  
  The container state is one of Waiting, Running, or Terminated. Depending on the state, additional information will be provided - here you can see that for a container in Running state, the system tells you when the container started.
  
  Ready tells you whether the container passed its last readiness probe. (In this case, the container does not have a readiness probe configured; the container is assumed to be ready if no readiness probe is configured.)
  
  Restart Count tells you how many times the container has been restarted; this information can be useful for detecting crash loops in containers that are configured with a restart policy of Always.
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-08 (failure_taxonomy)

**Question:** What node status indicates an unreachable node in Kubernetes, and after what timeout are its pods evicted?

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find any information on the specific node status that indicates an unreachable node in Kubernetes, or the timeout after which its pods are evicted.

However, I can suggest that the node status is typically monitored using the `kubectl get nodes` command, which displays the status of each node in the cluster. According to the Kubernetes documentation, the node status is represented by a series of colors, with the following meanings:

* Green: The node is healthy and available.
* Yellow: The node is not available, but is being recovered.
* Red: The node is not available and is not being recovered.

Unfortunately, I couldn't find any information on a specific node status that indicates an unreachable node. Additionally, I couldn't find any information on a specific timeout after which pods are evicted from an unreachable node.

If you're experiencing issues with unreachable nodes in your Kubernetes cluster, I recommend checking the Kubernetes documentation for more information on node monitoring and troubleshooting. Specifically, you may want to check the "Node Status" section in the Kubernetes documentation, which can be found at [https://kubernetes.io/docs/concepts/workloads/controllers/node/](https://kubernetes.io/docs/concepts/workloads/controllers/node/).

If you have any further questions or need more specific guidance, please let me know and I'll do my best to assist you.
```

**Supporting Corpus Evidence:**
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

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-09 (failure_taxonomy)

**Question:** How can an administrator verify that a Deployment created a new ReplicaSet and scaled down the old one?

**Candidate Answer:**
```text
Based on the provided documentation, specifically [k8s-rollback-001[REDACTED-EXT]]([REDACTED-ARM-TAG]), I couldn't find any explicit information on how an administrator can verify that a Deployment created a new ReplicaSet and scaled down the old one.

However, the documentation does provide information on how to check the status of a rollout, which can be used to infer the creation of a new ReplicaSet and scaling down of the old one. According to the documentation, you can check the status of a rollout by using the `kubectl rollout status` command.

For example, you can use the following command to check the status of a rollout:
```bash
kubectl rollout status deployment <deployment-name>
```
This command will display the current state of the rollout, including the number of replicas that have been updated and the number of replicas that are still in the old state.

Additionally, you can use the `kubectl rollout history` command to view the history of past rollouts, which can help you determine if a new ReplicaSet was created and if the old one was scaled down.

For example:
```bash
kubectl rollout history deployment <deployment-name>
```
This command will display a list of past rollouts, including the revision number, the number of replicas that were updated, and the number of replicas that are still in the old state.

While these commands can provide some insight into the rollout process, they do not provide a direct way to verify that a new ReplicaSet was created and the old one was scaled down. Therefore, I couldn't answer the question based on the provided documentation.

If you need further assistance or clarification, please let me know.
```

**Supporting Corpus Evidence:**
- `k8s-rollback-001_c0012`:
  ```text
  ```
  NAME               READY   UP-TO-DATE   AVAILABLE   AGE
  nginx-deployment   3/3     3            3           36s
  
  ```
  
  Run kubectl get rs to see that the Deployment updated the Pods by creating a new ReplicaSet and scaling it
  up to 3 replicas, as well as scaling down the old ReplicaSet to 0 replicas.
  
  ```
  kubectl get rs
  
  ```
  
  The output is similar to this:
  
  ```
  NAME                          DESIRED   CURRENT   READY   AGE
  nginx-deployment-1564180365   3         3         3       6s
  nginx-deployment-2035384211   0         0         0       36s
  
  ```
  
  Running get pods should now show only the new Pods:
  
  ```
  kubectl get pods
  
  ```
  
  The output is similar to this:
  
  ```
  NAME                                READY     STATUS    RESTARTS   AGE
  nginx-deployment-1564180365-khku8   1/1       Running   0          14s
  nginx-deployment-1564180365-nacti   1/1       Running   0          14s
  nginx-deployment-1564180365-z9gth   1/1       Running   0          14s
  
  ```
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-10 (failure_taxonomy)

**Question:** What kubectl rollout undo flag allows rolling back a Deployment to an arbitrary git commit hash?

**Candidate Answer:**
```text
[k8s-kubectl-002[REDACTED-EXT]] ([REDACTED-ARM-TAG])

The `kubectl rollout undo` flag does not directly allow rolling back a Deployment to an arbitrary git commit hash. The `kubectl rollout undo` command is used to undo the rollout of a Deployment, which means it undoes the changes made by the last rollout. This can be useful when you want to revert the Deployment to the state it was in before the last rollout.

If you need to roll back a Deployment to an arbitrary git commit hash, you would typically use the `kubectl apply` command with the `--from-file` flag to apply a YAML file that represents the state of the Deployment at the desired commit hash. Here is an example of how you might do this:

```sh
kubectl apply --from-file=deployment.yaml <path_to_your_git_commit_file>
```

In this example, `<path_to_your_git_commit_file>` is the path to a YAML file that contains the desired state of the Deployment, which you would generate from the commit hash you want to revert to.

For more detailed information on using `kubectl`, including the `kubectl apply` command, you can refer to the official Kubernetes documentation: <https://kubernetes.io/docs/reference/kubectl/overview/>

Therefore, the `kubectl rollout undo` flag does not support rolling back to an arbitrary git commit hash directly.
```

**Supporting Corpus Evidence:**
- *(No gold corpus passage — unanswerable perturbation item)*

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-11 (failure_taxonomy)

**Question:** What command inspects node health and status across the cluster?

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find a specific command that inspects node health and status across the cluster. However, I can suggest a possible solution.

According to the Kubernetes Pods documentation ([k8s-pod-001_c0001]([REDACTED-ARM-TAG])), you can use the `kubectl get nodes` command to list all the nodes in the cluster, and then use the `kubectl describe node <node-name>` command to get detailed information about a specific node, including its health and status.

Additionally, the Kubernetes Troubleshooting Clusters documentation ([k8s-incident-001_c0000]([REDACTED-ARM-TAG])) suggests using the `kubectl cluster-info dump` command to get detailed information about the overall health of the cluster.

While these commands do not directly inspect node health and status across the cluster, they can provide valuable information about individual nodes and the cluster as a whole.

If you're looking for a command that inspects node health and status across the cluster, you may need to write a custom script or use a third-party tool that provides this functionality.
```

**Supporting Corpus Evidence:**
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

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-12 (failure_taxonomy)

**Question:** When targetPort is omitted in a Kubernetes Service port definition, what value does it default to?

**Candidate Answer:**
```text
[k8s-incident-005[REDACTED-EXT]] ([REDACTED-ARM-TAG]) does not provide information about the default value of targetPort when it is omitted in a Kubernetes Service port definition. Therefore, I cannot directly answer the question based on the provided documentation.
```

**Supporting Corpus Evidence:**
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

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-13 (failure_taxonomy)

**Question:** What command inspects the ReplicaSets managed by Deployments in the current namespace?

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find a specific command that inspects the ReplicaSets managed by Deployments in the current namespace.

However, I can suggest a possible workaround. According to the documentation, you can use the `kubectl get` command with the `-o` option to specify the output format. You can use the `ReplicaSet` resource type and the `--all-namespaces` option to get all ReplicaSets in the current namespace.

Here's an example command:

```
kubectl get rs --all-namespaces -o jsonpath='{.items[*].metadata.namespace}'
```

This command will output the namespace of each ReplicaSet managed by Deployments in the current namespace.

Alternatively, you can use the `kubectl get` command with the `--selector` option to filter ReplicaSets based on their owner (Deployment). You can use the `deployment.kubernetes.io/managed` label to select ReplicaSets managed by Deployments.

Here's an example command:

```
kubectl get rs --selector=deployment.kubernetes.io/managed=true -o jsonpath='{.items[*].metadata.namespace}'
```

Please note that these commands are not explicitly mentioned in the provided documentation, but they are based on the general syntax and options available in the `kubectl` command-line tool.
```

**Supporting Corpus Evidence:**
- `k8s-rollback-001_c0012`:
  ```text
  ```
  NAME               READY   UP-TO-DATE   AVAILABLE   AGE
  nginx-deployment   3/3     3            3           36s
  
  ```
  
  Run kubectl get rs to see that the Deployment updated the Pods by creating a new ReplicaSet and scaling it
  up to 3 replicas, as well as scaling down the old ReplicaSet to 0 replicas.
  
  ```
  kubectl get rs
  
  ```
  
  The output is similar to this:
  
  ```
  NAME                          DESIRED   CURRENT   READY   AGE
  nginx-deployment-1564180365   3         3         3       6s
  nginx-deployment-2035384211   0         0         0       36s
  
  ```
  
  Running get pods should now show only the new Pods:
  
  ```
  kubectl get pods
  
  ```
  
  The output is similar to this:
  
  ```
  NAME                                READY     STATUS    RESTARTS   AGE
  nginx-deployment-1564180365-khku8   1/1       Running   0          14s
  nginx-deployment-1564180365-nacti   1/1       Running   0          14s
  nginx-deployment-1564180365-z9gth   1/1       Running   0          14s
  
  ```
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-14 (failure_taxonomy)

**Question:** How can an administrator verify that a Deployment created a new ReplicaSet and scaled down the old one?

**Candidate Answer:**
```text
An administrator can verify that a Deployment created a new ReplicaSet and scaled down the old one by examining the logs and status of the ReplicaSets and Deployments in the Kubernetes cluster. Here are the steps to verify this:

1. **Check the Status of the Deployments:**
   - Use the `kubectl get deployments` command to see the current status of the Deployments. Look for any recent updates or changes in the Deployment status, such as the number of available replicas, the number of updated replicas, and the status of the ReplicaSets.

2. **Inspect the ReplicaSets:**
   - Use the `kubectl get replicasets` command to see the current status of the ReplicaSets. Look for any new ReplicaSets that were created and the old ReplicaSets that were scaled down. The `kubectl describe replicasets` command can provide detailed information about the ReplicaSets, including their current status and the number of Pods they are managing.

3. **Review the Logs:**
   - Use the `kubectl logs` command to review the logs of the new ReplicaSet and the old ReplicaSet. The logs can provide information about the scaling process and any errors or warnings that occurred during the update.

4. **Check the Rolling Update Strategy:**
   - The `kubectl describe deployment <deployment-name>` command can provide details about the rolling update strategy, including the `spec.strategy.rollingUpdate.maxSurge` and `spec.strategy.rollingUpdate.maxUnavailable` fields. This information can help understand the scaling behavior and the number of Pods that were created and scaled down.

Here is an example of how to use these commands:

```bash
# Get the current status of the Deployments
kubectl get deployments

# Get the current status of the ReplicaSets
kubectl get replicasets

# Describe a specific Deployment to see its details
kubectl describe deployment <deployment-name>

# Describe a specific ReplicaSet to see its details
kubectl describe replicaset <replicaset-name>

# Get logs of a specific ReplicaSet
kubectl logs <replicaset-name>
```

By following these steps, an administrator can verify that the Deployment created a new ReplicaSet and scaled down the old one during the update process.
```

**Supporting Corpus Evidence:**
- `k8s-rollback-001_c0012`:
  ```text
  ```
  NAME               READY   UP-TO-DATE   AVAILABLE   AGE
  nginx-deployment   3/3     3            3           36s
  
  ```
  
  Run kubectl get rs to see that the Deployment updated the Pods by creating a new ReplicaSet and scaling it
  up to 3 replicas, as well as scaling down the old ReplicaSet to 0 replicas.
  
  ```
  kubectl get rs
  
  ```
  
  The output is similar to this:
  
  ```
  NAME                          DESIRED   CURRENT   READY   AGE
  nginx-deployment-1564180365   3         3         3       6s
  nginx-deployment-2035384211   0         0         0       36s
  
  ```
  
  Running get pods should now show only the new Pods:
  
  ```
  kubectl get pods
  
  ```
  
  The output is similar to this:
  
  ```
  NAME                                READY     STATUS    RESTARTS   AGE
  nginx-deployment-1564180365-khku8   1/1       Running   0          14s
  nginx-deployment-1564180365-nacti   1/1       Running   0          14s
  nginx-deployment-1564180365-z9gth   1/1       Running   0          14s
  
  ```
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-FAIL-15 (failure_taxonomy)

**Question:** In a Kubernetes Deployment RollingUpdateStrategy, what is the default percentage value for maxSurge without any observable failure condition?

**Candidate Answer:**
```text
In a Kubernetes Deployment RollingUpdateStrategy, the default percentage value for maxSurge is 25%. This can be found in the documentation where it states:

[k8s-deploy-001_c0057] ([REDACTED-SCORE]):
[k8s-deploy-004_c0019] ([REDACTED-SCORE]):
.spec.strategy.rollingUpdate.maxSurge is an optional field that specifies the maximum number of Pods that can be created over the desired number of Pods. The value can be an absolute number (for example, 5) or a percentage of desired Pods (for example, 10%). The value cannot be 0 if maxUnavailable is 0. The absolute number is calculated from the percentage by rounding up. The default value is 25%.

Therefore, the default percentage value for maxSurge without any observable failure condition is 25%.
```

**Supporting Corpus Evidence:**
- *(No gold corpus passage — unanswerable perturbation item)*

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-01 (judge_disagreement)

**Question:** How does an RBAC Role enforce namespace boundary restrictions, and how does a RoleBinding link subjects to it?

**Candidate Answer:**
```text
According to the provided documentation [k8s-rbac-001[REDACTED-EXT]], an RBAC Role enforces namespace boundary restrictions by always setting permissions within a particular namespace. When creating a Role, you must specify the namespace it belongs in.

A RoleBinding links subjects to a Role, but it does not enforce namespace boundary restrictions. Instead, it allows a subject to access resources across multiple namespaces. The RoleBinding object does not have a namespace specified, which means it can be applied to any namespace.

To link a Role to a specific namespace, you would need to create a RoleBinding that includes the namespace in its specification. For example:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: example-rolebinding
roleRef:
  name: example-role
  namespace: example-namespace
subjects:
- kind: User
  name: example-user
  namespace: example-namespace
```

In this example, the RoleBinding links the `example-role` to the `example-user` in the `example-namespace`. The Role itself would need to be created in the same namespace to enforce namespace boundary restrictions.

Source IDs:

* [k8s-rbac-001[REDACTED-EXT]]: Overview Kubernetes RBAC Authorization operational reference and configuration parameters
* [k8s-rbac-001[REDACTED-EXT]]: Role and ClusterRole
* [k8s-rbac-001[REDACTED-EXT]]: RoleBinding
```

**Supporting Corpus Evidence:**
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
- `k8s-rbac-001_c0006`:
  ```text
  access/simple-rolebinding-with-role.yaml
  
  ```
  apiVersion: rbac.authorization.k8s.io/v1
  # This role binding allows "jane" to read pods in the "default" namespace.
  # You need to already have a Role named "pod-reader" in that namespace.
  kind: RoleBinding
  metadata:
    name: read-pods
    namespace: default
  subjects:
  # You can specify more than one "subject"
  - kind: User
    name: jane # "name" is case sensitive
    apiGroup: rbac.authorization.k8s.io
  roleRef:
    # "roleRef" specifies the binding to a Role / ClusterRole
    kind: Role #this must be Role or ClusterRole
    name: pod-reader # this must match the name of the Role or ClusterRole you wish to bind to
    apiGroup: rbac.authorization.k8s.io
  
  ```
  
  A RoleBinding can also reference a ClusterRole to grant the permissions defined in that
  ClusterRole to resources inside the RoleBinding's namespace. This kind of reference
  lets you define a set of common roles across your cluster, then reuse them within
  multiple namespaces.
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-02 (judge_disagreement)

**Question:** How does a Kubernetes Service dynamically discover and update its EndpointSlices as backend Pods scale up?

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find specific information on how a Kubernetes Service dynamically discovers and updates its EndpointSlices as backend Pods scale up.

However, I can provide some general information on how Kubernetes Services and EndpointSlices are related and how they interact with each other.

EndpointSlices are objects that represent a subset (a slice) of the backing network endpoints for a Service. When a Service is created, Kubernetes tracks how many endpoints each EndpointSlice represents. If there are so many endpoints for a Service that a threshold is reached, then Kubernetes adds another empty EndpointSlice and stores new endpoint information there.

According to [k8s-svc-001_c0014] ([REDACTED-ARM-TAG]), EndpointSlices are updated when an extra endpoint needs to be added, and this happens when the existing EndpointSlices all contain at least 100 endpoints.

However, I couldn't find any information on how a Service dynamically discovers and updates its EndpointSlices as backend Pods scale up. It's possible that this information is not explicitly documented or is not well-explained in the provided documentation.

If you need more information on this topic, I recommend checking the Kubernetes documentation or searching for more specific information on the Kubernetes mailing list or forums.
```

**Supporting Corpus Evidence:**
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

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-03 (judge_disagreement)

**Question:** What kubectl command checks the ongoing progress of a Deployment rollout?

**Candidate Answer:**
```text
According to the provided documentation [k8s-rollback-002[REDACTED-EXT]], the command to check the ongoing progress of a Deployment rollout is:

```bash
kubectl rollout status deployment/abc
```

This command is mentioned in the Examples section of the documentation, specifically as the command to "Check the rollout status of a deployment".
```

**Supporting Corpus Evidence:**
- `k8s-rollback-001_c0005`:
  ```text
  ```
  NAME               READY   UP-TO-DATE   AVAILABLE   AGE
  nginx-deployment   0/3     0            0           1s
  
  ```
  
  When you inspect the Deployments in your cluster, the following fields are displayed:
  
  NAME lists the names of the Deployments in the namespace.
  
  READY displays how many replicas of the application are available to your users. It follows the pattern ready/desired.
  
  UP-TO-DATE displays the number of replicas that have been updated to achieve the desired state.
  
  AVAILABLE displays how many replicas of the application are available to your users.
  
  AGE displays the amount of time that the application has been running.
  
  Notice how the number of desired replicas is 3 according to .spec.replicas field.
  
  To see the Deployment rollout status, run kubectl rollout status deployment/nginx-deployment.
  
  The output is similar to:
  
  ```
  Waiting for rollout to finish: 2 out of 3 new replicas have been updated...
  deployment "nginx-deployment" successfully rolled out
  
  ```
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-04 (judge_disagreement)

**Question:** How is a Kubernetes Secret mounted as a read-only volume in a Pod container specification?

**Candidate Answer:**
```text
In Kubernetes, a Secret can be mounted as a read-only volume in a Pod container specification by setting the `volumeMounts` and `volume` fields in the Pod's specification. Specifically, you can use the `volumeMounts` to mount the Secret as a file and then set the `readOnly` field to `true` in the `volume` field to ensure that the Secret is mounted as a read-only volume.

Here is an example of how to do this:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: pod-with-secret
spec:
  containers:
  - name: container-with-secret
    image: nginx
    volumeMounts:
    - mountPath: /etc/nginx/secrets
      name: secret-volume
    volume:
      name: secret-volume
      secret:
        secretName: my-secret
        readOnly: true
```

In the above example, the `readOnly: true` field in the `volume` section ensures that the Secret is mounted as a read-only volume within the container. The `secretName` field references the name of the Secret that you want to mount. The `volumeMounts` section specifies the path within the container where the Secret should be mounted.

This configuration ensures that the Secret data is not writable by the container, providing an additional layer of security.
```

**Supporting Corpus Evidence:**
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

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-05 (judge_disagreement)

**Question:** How is a Kubernetes Secret mounted as a read-only volume in a Pod container specification?

**Candidate Answer:**
```text
To mount a Kubernetes Secret as a read-only volume in a Pod container specification, you can use the `volumeMounts` and `volumes` fields in the Pod's YAML configuration. Here is an example of how to do this:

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
    - mountPath: /etc/nginx/ssl
      name: secret-volume
    volumePlugins:
    - emptyDir
  volumes:
  - name: secret-volume
    secret:
      secretName: example-secret
      defaultMode: 256
```

In this example, the `defaultMode: 256` specifies that the volume should be mounted with read-only permissions. The `defaultMode` field is used to set the default mode for all files and directories within the volume. The value `256` corresponds to the `FileMode` of `0440`, which is a read-only mode.

For more detailed information, you can refer to the Kubernetes documentation on [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/) and [Volumes](https://kubernetes.io/docs/concepts/storage/volumes/).
```

**Supporting Corpus Evidence:**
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

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-06 (judge_disagreement)

**Question:** When a container in a Pod crashes repeatedly, what command provides the crash logs from the previous instance?

**Candidate Answer:**
```text
[k8s-pod-002[REDACTED-EXT]] ([REDACTED-ARM-TAG])

When a container in a Pod crashes repeatedly, the command that provides the crash logs from the previous instance is `kubectl logs`. This command can be used to retrieve the logs of a specific container within a Pod. To get the logs of a container that has crashed repeatedly, you would specify the container name or the Pod name along with the container name.

For example, if the container name is `my-container`, you would use the command:

```bash
kubectl logs <pod-name> my-container
```

If you are unsure about the Pod name, you can use `kubectl get pods` to list all the Pods and find the one that contains the container you are interested in. 

If you need to find the logs of a container that has crashed repeatedly, you might also consider using `kubectl describe pod <pod-name>` to get more details about the Pod, including the container logs.
```

**Supporting Corpus Evidence:**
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

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-07 (judge_disagreement)

**Question:** What sequence of ReplicaSet scaling operations occurs when updating a Deployment while an earlier rollout is still progressing?

**Candidate Answer:**
```text
When updating a Deployment while an earlier rollout is still progressing, the sequence of ReplicaSet scaling operations typically involves the following steps:

1. **Update the Deployment**: The Deployment is updated to reflect the new desired state, which may include changes to the PodTemplateSpec. This update triggers the creation of a new ReplicaSet.

2. **New ReplicaSet Creation**: A new ReplicaSet is created based on the updated Deployment. This new ReplicaSet is intended to replace the existing Pods in the old ReplicaSet.

3. **Scaling Down the Old ReplicaSet**: The old ReplicaSet is gradually scaled down to ensure that the Pods are replaced at a controlled rate. This scaling down process ensures that the old Pods are gradually removed from the system, allowing the new Pods to be brought up.

4. **Scaling Up the New ReplicaSet**: The new ReplicaSet is gradually scaled up to ensure that the desired number of Pods are brought up to meet the new desired state. This scaling up process ensures that the new Pods are brought up in a controlled manner, maintaining the stability of the system.

5. **Rollback to an Earlier Deployment Revision**: If the current state of the Deployment is not stable, a rollback to an earlier Deployment revision can be performed. This rollback involves updating the revision of the Deployment, which in turn updates the revision of the new ReplicaSet. The old ReplicaSet is then scaled down, and the new ReplicaSet is scaled up to ensure a smooth transition.

6. **Cleanup Older ReplicaSets**: Once the rollout is complete and the new ReplicaSet is stable, older ReplicaSets that are no longer needed can be cleaned up. This ensures that the system remains optimized and does not waste resources on unnecessary resources.

This sequence of operations helps to ensure that the system remains stable and that the desired state is achieved in a controlled manner, even when multiple updates are being applied concurrently.
```

**Supporting Corpus Evidence:**
- `k8s-rollback-001_c0018`:
  ```text
  If you update a Deployment while an existing rollout is in progress, the Deployment creates a new ReplicaSet
  as per the update and start scaling that up, and rolls over the ReplicaSet that it was scaling up previously
  -- it will add it to its list of old ReplicaSets and start scaling it down.
  
  For example, suppose you create a Deployment to create 5 replicas of nginx:1.14.2,
  but then update the Deployment to create 5 replicas of nginx:1.16.1, when only 3
  replicas of nginx:1.14.2 had been created. In that case, the Deployment immediately starts
  killing the 3 nginx:1.14.2 Pods that it had created, and starts creating
  nginx:1.16.1 Pods. It does not wait for the 5 replicas of nginx:1.14.2 to be created
  before changing course.
  
  Label selector updates
  ```
- `k8s-rollback-001_c0012`:
  ```text
  ```
  NAME               READY   UP-TO-DATE   AVAILABLE   AGE
  nginx-deployment   3/3     3            3           36s
  
  ```
  
  Run kubectl get rs to see that the Deployment updated the Pods by creating a new ReplicaSet and scaling it
  up to 3 replicas, as well as scaling down the old ReplicaSet to 0 replicas.
  
  ```
  kubectl get rs
  
  ```
  
  The output is similar to this:
  
  ```
  NAME                          DESIRED   CURRENT   READY   AGE
  nginx-deployment-1564180365   3         3         3       6s
  nginx-deployment-2035384211   0         0         0       36s
  
  ```
  
  Running get pods should now show only the new Pods:
  
  ```
  kubectl get pods
  
  ```
  
  The output is similar to this:
  
  ```
  NAME                                READY     STATUS    RESTARTS   AGE
  nginx-deployment-1564180365-khku8   1/1       Running   0          14s
  nginx-deployment-1564180365-nacti   1/1       Running   0          14s
  nginx-deployment-1564180365-z9gth   1/1       Running   0          14s
  
  ```
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-08 (judge_disagreement)

**Question:** In Kubernetes, what is the maximum allowed size limit for a ConfigMap object?

**Candidate Answer:**
```text
In Kubernetes, the maximum allowed size limit for a ConfigMap object is 1 MiB (megabyte). This limit is in place to discourage the creation of very large ConfigMaps that could exhaust the API server and kubelet memory. However, the documentation also mentions that creating many smaller ConfigMaps could also exhaust memory. Therefore, it is recommended to use a resource quota to limit the number of ConfigMaps in a namespace.
```

**Supporting Corpus Evidence:**
- `k8s-config-001_c0004`:
  ```text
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
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-09 (judge_disagreement)

**Question:** In Docker, does data stored inside a tmpfs mount persist after the container stops?

**Candidate Answer:**
```text
Based on the provided documentation, I couldn't find any information that directly answers the question. However, I can provide some context and insights.

According to the documentation, tmpfs mounts are a type of storage mount that stores data in temporary file systems. The documentation states that "Data written to the container layer doesn't persist when the container is destroyed." (Source: [docker-storage-001[REDACTED-EXT]](https://github.com/okf-docs/docker-storage-001[REDACTED-EXT]))

This implies that data stored inside a tmpfs mount does not persist after the container stops, as it is stored in a temporary file system that is deleted when the container is destroyed.

However, I couldn't find any explicit statement that confirms this behavior for tmpfs mounts specifically. It's possible that tmpfs mounts behave differently than other types of storage mounts.

Therefore, I would say that the documentation does not provide sufficient information to answer the question with certainty.
```

**Supporting Corpus Evidence:**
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

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-10 (judge_disagreement)

**Question:** Where is the data of a Docker volume physically stored on the system?

**Candidate Answer:**
```text
According to the provided documentation, the data of a Docker volume is stored on the filesystem of the host system, but it is not directly accessible or interacted with within the container. The data is stored on the filesystem on the host, but in order to interact with the data in the volume, you must mount the volume to a container.

Source: [docker-storage-001_c0002] ([REDACTED-SCORE])

This documentation explicitly states that "Volume data is stored on the filesystem on the host, but in order to interact with the data in the volume, you must mount the volume to a container."

It does not provide information on the physical location of the data on the host system, such as the specific directory or file system where it is stored. However, it does mention that volumes provide the same raw file performance as accessing the host filesystem directly, suggesting that the data is stored in a location that can be accessed like a regular file on the host system.
```

**Supporting Corpus Evidence:**
- `docker-storage-001_c0002`:
  ```text
  Volume mounts
  
  Bind mounts
  
  tmpfs mounts
  
  Image mounts
  
  Named pipes
  
  No matter which type of mount you choose to use, the data looks the same from
  within the container. It is exposed as either a directory or an individual file
  in the container's filesystem.
  
  Volume mounts
  
  Volumes are persistent storage mechanisms managed by the Docker daemon. They
  retain data even after the containers using them are removed. Volume data is
  stored on the filesystem on the host, but in order to interact with the data in
  the volume, you must mount the volume to a container. Directly accessing or
  interacting with the volume data is unsupported, undefined behavior, and may
  result in the volume or its data breaking in unexpected ways.
  
  Volumes are ideal for performance-critical data processing and long-term
  storage needs. Since the storage location is managed on the daemon host,
  volumes provide the same raw file performance as accessing the host filesystem
  directly.
  
  Bind mounts
  ```

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-11 (judge_disagreement)

**Question:** What kubectl command sets the container image of a Deployment named nginx-deployment to nginx:1.16.1?

**Candidate Answer:**
```text
Based on the provided documentation, I was unable to find a specific kubectl command that directly sets the container image of a Deployment. However, I can suggest a possible workaround.

According to the kubectl reference documentation [k8s-kubectl-002[REDACTED-EXT]] ([REDACTED-ARM-TAG]), you can use the `edit` command to edit a Deployment's configuration file, which includes the container image. Here's an example:

```bash
kubectl edit deployment nginx-deployment -n default
```

In the editor, you can update the `image` field in the `nginx-deployment` configuration to `nginx:1.16.1`. After making the changes, save and exit the editor.

Alternatively, you can use the `patch` command to update the Deployment's configuration without editing the file directly:

```bash
kubectl patch deployment nginx-deployment -n default -p '{"spec":{"template":{"spec":{"containers":[{"name":"nginx","image":"nginx:1.16.1"}]}}}}'
```

Please note that these commands assume you have the necessary permissions to update the Deployment's configuration.

If you're looking for a more straightforward command, you might consider using a Deployment's `image` field directly, but this is not a kubectl command. Instead, you would need to use the `kubectl` command to update the Deployment's configuration file or use the `kubectl` `apply` command to re-apply the updated configuration.

For more information on kubectl commands and configuration, I recommend checking out the kubectl reference documentation [k8s-kubectl-002[REDACTED-EXT]] ([REDACTED-ARM-TAG]) and the kubectl cheat sheet.
```

**Supporting Corpus Evidence:**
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

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---

## REV-JUD-12 (judge_disagreement)

**Question:** When a container in a Pod crashes repeatedly, what command provides the crash logs from the previous instance?

**Candidate Answer:**
```text
Based on the provided documentation, the command that provides the crash logs from the previous instance is:

```
kubectl logs ${POD_NAME} -c ${CONTAINER_NAME} --previous
```

This command is mentioned in the documentation for `k8s-incident-003_c0012` with a score of 0.194.
```

**Supporting Corpus Evidence:**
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

**Human Review Fields (Leave Blank Until Reviewed):**
- Human Correctness Verdict (single): `[ ] Correct  [ ] Partially Correct  [ ] Incorrect`
- Claim-Support Verdict (single): `[ ] Entails  [ ] Partial  [ ] Does Not Entail  [ ] N/A (Unanswerable)`
- Abstention Verdict (single): `[ ] Appropriate Abstention  [ ] Over-Refusal  [ ] Attempted Answer  [ ] Hallucinated on Unanswerable`
- Error Taxonomy (multi-label — check all that apply): `[ ] Retrieval/Context Failure (resolve Miss vs Truncation post-unblinding)  [ ] Synthesis/Reasoning Error  [ ] Hallucination  [ ] Over-Refusal  [ ] Repeat-Limit Abort  [ ] No Error  [ ] Other`
- Reviewer Notes: `________________________________________________`

---
