# RQ3 — OKF Claim-Fidelity Human Audit Worksheet

- **Total OKF Claims Screened**: `1961` (flagged=`5`, compliant=`1956`)
- **Stratified Audit Sample**: `40` claims (`seed=42`)
- **Human Verdict**: `[ ] Supported (0)  [ ] Fidelity Error (1)`

---

## FID-01 (`k8s-storage-001`)
**Compiled Claim:** offer a variety of PersistentVolumes that differ in more ways than size and access

- `k8s-storage-001_c0000`: `Persistent Volumes  This document describes persistent volumes in Kubernetes. Familiarity with volumes, StorageClasses and VolumeAttributesClasses is suggested.  Introduction  Managing storage is a distinct problem from managing compute ins`
- `k8s-storage-001_c0001`: `A PersistentVolumeClaim (PVC) is a request for storage by a user. It is similar to a Pod. Pods consume node resources and PVCs consume PV resources. Pods can request specific levels of resources (CPU and Memory). Claims can request specific`
- `k8s-storage-001_c0002`: `See the detailed walkthrough with working examples.  Lifecycle of a volume and claim  PVs are resources in the cluster. PVCs are requests for those resources and also act as claim checks to the resource. The interaction between PVs and PVCs`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Consistent with the source description of PersistentVolume characteristics.`

## FID-02 (`k8s-rollback-004`)
**Compiled Claim:** If true, keep the managedFields when printing objects in JSON or YAML format.

- `k8s-rollback-004_c0000`: `kubectl rollout history  View rollout history  Synopsis  View previous rollout revisions and configurations.  ``` kubectl rollout history (TYPE NAME | TYPE/NAME) [flags]  ```  Examples  ```   # View the rollout history of a deployment   kub`
- `k8s-rollback-004_c0001`: `help for history  -k, --kustomize string  Process the kustomization directory. This flag can't be used together with -f or -R.  -o, --output string  Output format. One of: (json, yaml, kyaml, name, go-template, go-template-file, template, t`
- `k8s-rollback-004_c0002`: `--show-managed-fields  If true, keep the managedFields when printing objects in JSON or YAML format.  --template string  Template string or path to template file to use when -o=go-template, -o=go-template-file. The template format is golang`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Source chunk c0002 explicitly confirms the managedFields behavior in JSON and YAML output.`

## FID-03 (`k8s-rollback-003`)
**Compiled Claim:** The name of the kubeconfig cluster to use

- `k8s-rollback-003_c0000`: `kubectl rollout undo  Undo a previous rollout  Synopsis  Roll back to a previous rollout.  ``` kubectl rollout undo (TYPE NAME | TYPE/NAME) [flags]  ```  Examples  ```   # Roll back to the previous deployment   kubectl rollout undo deployme`
- `k8s-rollback-003_c0001`: `-f, --filename strings  Filename, directory, or URL to files identifying the resource to get from a server.  -h, --help  help for undo  -k, --kustomize string  Process the kustomization directory. This flag can't be used together with -f or`
- `k8s-rollback-003_c0002`: `--show-managed-fields  If true, keep the managedFields when printing objects in JSON or YAML format.  --template string  Template string or path to template file to use when -o=go-template, -o=go-template-file. The template format is golang`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Matches the kubeconfig cluster selection flag description.`

## FID-04 (`k8s-kubectl-001`)
**Compiled Claim:** This page contains a list of commonly used kubectl commands and flags.

- `k8s-kubectl-001_c0000`: `kubectl Quick Reference  This page contains a list of commonly used kubectl commands and flags.  Note: These instructions are for Kubernetes v1.37. To check the version, use the kubectl version command.  Kubectl autocomplete  BASH  ``` sour`
- `k8s-kubectl-001_c0001`: `FISH  Note: Requires kubectl version 1.23 or above.  ``` echo 'kubectl completion fish | source' > ~/.config/fish/completions/kubectl.fish && source ~/.config/fish/completions/kubectl.fish  ```  A note on --all-namespaces  Appending --all-n`
- `k8s-kubectl-001_c0002`: ```` kubectl config view # Show Merged kubeconfig settings.  # use multiple kubeconfig files at the same time and view merged config KUBECONFIG=~/.kube/config:~/.kube/kubconfig2  kubectl config view  # Show merged kubeconfig settings and raw`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Document-description boilerplate rather than a substantive technical claim.`

## FID-05 (`k8s-hpa-001`)
**Compiled Claim:** classDef pod fill:#9FC5E8,stroke:#1E1E1D,stroke-width:1px,color:#1E1E1D;

- `k8s-hpa-001_c0000`: `Horizontal Pod Autoscaling  In Kubernetes, a HorizontalPodAutoscaler automatically updates a workload resource (such as a Deployment or StatefulSet), with the aim of automatically scaling capacity to match demand.  Horizontal scaling means `
- `k8s-hpa-001_c0001`: `Horizontal pod autoscaling does not apply to objects that can't be scaled (for example: a DaemonSet.)  The HorizontalPodAutoscaler is implemented as a Kubernetes API resource and a controller. The resource determines the behavior of the con`
- `k8s-hpa-001_c0002`: `There is walkthrough example of using horizontal pod autoscaling.  How does a HorizontalPodAutoscaler work?  ```  graph BT  hpa[HorizontalPodAutoscaler] --> scale[Scale]  subgraph rc[Deployment]     scale end  scale -.-> pod1[Pod 1] scale -`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Mermaid diagram styling syntax rather than factual technical knowledge.`

## FID-06 (`docker-incident-002`)
**Compiled Claim:** scoped events are only seen on the node they take place on, and Swarm scoped

- `docker-incident-002_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-incident-002_c0001`: `Usagedocker system events [OPTIONS]  Aliases  An alias is a short or memorable alternative for a longer command.  docker events  Description  Use docker events to get real-time events from the server. These events differ per Docker object t`
- `docker-incident-002_c0002`: `delete  import  load  pull  push  save  tag  untag  Plugins  Docker plugins report the following events:  enable  disable  install  remove  Volumes  Docker volumes report the following events:  create  destroy  mount  unmount  Networks  Doc`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Incomplete statement about local and Swarm-scoped events.`

## FID-07 (`k8s-ns-001`)
**Compiled Claim:** multiple namespaces such as Development, Staging and Production. If you want to reach

- `k8s-ns-001_c0000`: `Namespaces  In Kubernetes, namespaces provide a mechanism for isolating groups of resources within a single cluster. Names of resources need to be unique within a namespace, but not across namespaces. Namespace-based scoping is applicable o`
- `k8s-ns-001_c0001`: `Namespaces are a way to divide cluster resources between multiple users (via resource quota).  It is not necessary to use multiple namespaces to separate slightly different resources, such as different versions of the same software: use lab`
- `k8s-ns-001_c0002`: `kube-public  This namespace is readable by all clients (including those not authenticated). This namespace is mostly reserved for cluster usage, in case that some resources should be visible and readable publicly throughout the whole cluste`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Truncated namespace example with an unfinished conditional statement.`

## FID-08 (`docker-incident-002`)
**Compiled Claim:** timestamps enter seconds[.nanoseconds], where seconds is the number of seconds

- `docker-incident-002_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-incident-002_c0001`: `Usagedocker system events [OPTIONS]  Aliases  An alias is a short or memorable alternative for a longer command.  docker events  Description  Use docker events to get real-time events from the server. These events differ per Docker object t`
- `docker-incident-002_c0002`: `delete  import  load  pull  push  save  tag  untag  Plugins  Docker plugins report the following events:  enable  disable  install  remove  Volumes  Docker volumes report the following events:  create  destroy  mount  unmount  Networks  Doc`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Incomplete timestamp explanation that omits the reference point.`

## FID-09 (`docker-deploy-003`)
**Compiled Claim:** Force update even if no changes require it

- `docker-deploy-003_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-deploy-003_c0001`: `Normally, updating a service will only cause the service's tasks to be replaced with new ones if a change to the service requires recreating the tasks for it to take effect. For example, only changing the --update-parallelism setting will n`
- `docker-deploy-003_c0002`: `--config-rmAPI 1.30+ Remove a configuration file  --constraint-addAdd or update a placement constraint  --constraint-rmRemove a constraint  --container-label-addAdd or update a container label  --container-label-rmRemove a container label b`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Describes forcing a service update without configuration changes. Verify the complete option description.`

## FID-10 (`docker-storage-001`)
**Compiled Claim:** assets across containers running different images. Image mounts require the

- `docker-storage-001_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-storage-001_c0001`: `Daemon storage backends (containerd image store and storage drivers): How the daemon stores image layers and container writable layers on disk.  This page focuses on container data persistence. For information about how Docker stores images`
- `docker-storage-001_c0002`: `Volume mounts  Bind mounts  tmpfs mounts  Image mounts  Named pipes  No matter which type of mount you choose to use, the data looks the same from within the container. It is exposed as either a directory or an individual file in the contai`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Incomplete image-mount statement that omits essential requirements.`

## FID-11 (`k8s-svc-001`)
**Compiled Claim:** mechanisms to find the target it wants to connect to.

- `k8s-svc-001_c0000`: `Service  Expose an application running in your cluster behind a single outward-facing endpoint, even when the workload is split across multiple backends.  In Kubernetes, a Service is a method for exposing a network application that is runni`
- `k8s-svc-001_c0001`: `If you use a Deployment to run your app, that Deployment can create and destroy Pods dynamically. From one moment to the next, you don't know how many of those Pods are working and healthy; you might not even know what those healthy Pods ar`
- `k8s-svc-001_c0002`: `Enter Services.  Services in Kubernetes  The Service API, part of Kubernetes, is an abstraction to help you expose groups of Pods over a network. Each Service object defines a logical set of endpoints (usually these endpoints are Pods) alon`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Sentence fragment lacks the subject and mechanism being described.`

## FID-12 (`k8s-rollback-001`)
**Compiled Claim:** NAME               READY   UP-TO-DATE   AVAILABLE   AGE

- `k8s-rollback-001_c0000`: `Deployments  A Deployment manages a set of Pods to run an application workload, usually one that doesn't maintain state.  A Deployment provides declarative updates for Pods and ReplicaSets.  You describe a desired state in a Deployment, and`
- `k8s-rollback-001_c0001`: `Declare the new state of the Pods by updating the PodTemplateSpec of the Deployment. A new ReplicaSet is created, and the Deployment gradually scales it up while scaling down the old ReplicaSet, ensuring Pods are replaced at a controlled ra`
- `k8s-rollback-001_c0002`: `The following is an example of a Deployment. It creates a ReplicaSet to bring up three nginx Pods:  controllers/nginx-deployment.yaml  ``` apiVersion: apps/v1 kind: Deployment metadata:   name: nginx-deployment   labels:     app: nginx spec`
- Human Verdict: `[] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Command-output column headers rather than a standalone factual claim.`

## FID-13 (`docker-incident-003`)
**Compiled Claim:** Docker Troubleshooting Guide operational reference and configuration parameters.

- `docker-incident-003_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-incident-003_c0001`: `Daemon  Unable to connect to the Docker daemon  ``` Cannot connect to the Docker daemon. Is 'docker daemon' running on this host? ```  This error may indicate:  The Docker daemon isn't running on your system. Start the daemon and try runnin`
- `docker-incident-003_c0002`: `To see which host your client is connecting to, check the value of the DOCKER_HOST variable in your environment.  ``` $ env | grep DOCKER_HOST  ```  If this command returns a value, the Docker client is set to connect to a Docker daemon run`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Generic document metadata rather than a specific technical fact.`

## FID-14 (`docker-deploy-003`)
**Compiled Claim:** env-addAdd or update an environment variable

- `docker-deploy-003_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-deploy-003_c0001`: `Normally, updating a service will only cause the service's tasks to be replaced with new ones if a change to the service requires recreating the tasks for it to take effect. For example, only changing the --update-parallelism setting will n`
- `docker-deploy-003_c0002`: `--config-rmAPI 1.30+ Remove a configuration file  --constraint-addAdd or update a placement constraint  --constraint-rmRemove a constraint  --container-label-addAdd or update a container label  --container-label-rmRemove a container label b`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Describes adding or updating an environment variable, with a formatting artifact. Verify the option.`

## FID-15 (`docker-storage-001`)
**Compiled Claim:** result in the volume or its data breaking in unexpected ways.

- `docker-storage-001_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-storage-001_c0001`: `Daemon storage backends (containerd image store and storage drivers): How the daemon stores image layers and container writable layers on disk.  This page focuses on container data persistence. For information about how Docker stores images`
- `docker-storage-001_c0002`: `Volume mounts  Bind mounts  tmpfs mounts  Image mounts  Named pipes  No matter which type of mount you choose to use, the data looks the same from within the container. It is exposed as either a directory or an individual file in the contai`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Incomplete warning that omits the action responsible for volume damage.`

## FID-16 (`docker-deploy-004`)
**Compiled Claim:** Use the docker service rollback command to roll back to the previous version

- `docker-deploy-004_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-deploy-004_c0001`: `Swarm This command works with the Swarm orchestrator.  Description  Roll back a specified service to its previous version from the swarm.  Note  This is a cluster management command, and must be executed on a swarm manager node. To learn ab`
- `docker-deploy-004_c0002`: `Create a service with a single replica:  ``` $ docker service create --name my-service -p 8080:80 nginx:alpine  ```  Confirm that the service is running with a single replica:  ``` $ docker service ls  ID                  NAME              `
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Consistent with the documented service rollback operation.`

## FID-17 (`docker-compose-002`)
**Compiled Claim:** The Compose Specification on Docker Docs is the Docker Compose implementation. If you wish to implement your own version of the Compose Specification, see the Compose Specification repository.

- `docker-compose-002_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-compose-002_c0001`: `Legacy versions 2.x and 3.x of the Compose file format were merged into the Compose Specification. It is implemented in versions 1.27.0 and above (also known as Compose v2) of the Docker Compose CLI.  The Compose Specification on Docker Doc`
- `docker-compose-002_c0002`: `Find all networks attributes for Compose.  Volumes top-level element  Explore all volumes attributes for Compose.  Configs top-level element  Find out about configs in Compose.  Secrets top-level element  Learn about secrets in Compose.  As`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Describes the Compose Specification implementation and repository. Verify the full source passage.`

## FID-18 (`k8s-deploy-005`)
**Compiled Claim:** Kubernetes DaemonSet operational reference and configuration parameters.

- `k8s-deploy-005_c0000`: `DaemonSet  A DaemonSet defines Pods that provide node-local facilities. These might be fundamental to the operation of your cluster, such as a networking helper tool, or be part of an add-on.  A DaemonSet ensures that all (or some) Nodes ru`
- `k8s-deploy-005_c0001`: `Writing a DaemonSet Spec  Create a DaemonSet  You can describe a DaemonSet in a YAML file. For example, the daemonset.yaml file below describes a DaemonSet that runs the fluentd-elasticsearch Docker image:  controllers/daemonset.yaml`
- `k8s-deploy-005_c0002`: `controllers/daemonset.yaml  ``` apiVersion: apps/v1 kind: DaemonSet metadata:   name: fluentd-elasticsearch   namespace: kube-system   labels:     k8s-app: fluentd-logging spec:   selector:     matchLabels:       name: fluentd-elasticsearch`
- Human Verdict: `[] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Generic DaemonSet document metadata rather than a substantive technical claim.`

## FID-19 (`docker-deploy-002`)
**Compiled Claim:** This is a cluster management command, and must be executed on a swarm

- `docker-deploy-002_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-deploy-002_c0001`: `Swarm This command works with the Swarm orchestrator.  Description  Create and update a stack from a compose file on the swarm.  Note  This is a cluster management command, and must be executed on a swarm manager node. To learn about manage`
- `docker-deploy-002_c0002`: `Examples  Compose file (--compose-file)  The deploy command supports Compose file version 3.0 and above.  ``` $ docker stack deploy --compose-file docker-compose.yml vossibility  Ignoring unsupported options: links  Creating network vossibi`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Omits the essential requirement to execute the command on a Swarm manager node.`

## FID-20 (`k8s-storage-001`)
**Compiled Claim:** real storage, which is available for use by cluster users. They exist in the

- `k8s-storage-001_c0000`: `Persistent Volumes  This document describes persistent volumes in Kubernetes. Familiarity with volumes, StorageClasses and VolumeAttributesClasses is suggested.  Introduction  Managing storage is a distinct problem from managing compute ins`
- `k8s-storage-001_c0001`: `A PersistentVolumeClaim (PVC) is a request for storage by a user. It is similar to a Pod. Pods consume node resources and PVCs consume PV resources. Pods can request specific levels of resources (CPU and Memory). Claims can request specific`
- `k8s-storage-001_c0002`: `See the detailed walkthrough with working examples.  Lifecycle of a volume and claim  PVs are resources in the cluster. PVCs are requests for those resources and also act as claim checks to the resource. The interaction between PVs and PVCs`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Incomplete storage description lacking its subject and complete context.`

## FID-21 (`k8s-rbac-001`)
**Compiled Claim:** RoleBinding and ClusterRoleBinding. You can describe or amend the RBAC

- `k8s-rbac-001_c0000`: `Using RBAC Authorization  Role-based access control (RBAC) is a method of regulating access to computer or network resources based on the roles of individual users within your organization.  RBAC authorization uses the rbac.authorization.k8`
- `k8s-rbac-001_c0001`: ```` kube-apiserver --authorization-mode=...,RBAC --other-options --more-options  ```  API objects  The RBAC API declares four kinds of Kubernetes object: Role, ClusterRole, RoleBinding and ClusterRoleBinding. You can describe or amend the R`
- `k8s-rbac-001_c0002`: `A Role always sets permissions within a particular namespace; when you create a Role, you have to specify the namespace it belongs in.  ClusterRole, by contrast, is a non-namespaced resource. The resources have different names (Role and Clu`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Truncated RBAC explanation that fails to preserve the complete meaning.`

## FID-22 (`k8s-deploy-003`)
**Compiled Claim:** you require custom update orchestration or don't require updates at all.

- `k8s-deploy-003_c0000`: `ReplicaSet  A ReplicaSet's purpose is to maintain a stable set of replica Pods running at any given time. Usually, you define a Deployment and let that Deployment manage ReplicaSets automatically.  A ReplicaSet's purpose is to maintain a st`
- `k8s-deploy-003_c0001`: `A ReplicaSet is linked to its Pods via the Pods' metadata.ownerReferences field, which specifies what resource the current object is owned by. All Pods acquired by a ReplicaSet have their owning ReplicaSet's identifying information within t`
- `k8s-deploy-003_c0002`: `When to use a ReplicaSet  A ReplicaSet ensures that a specified number of pod replicas are running at any given time. However, a Deployment is a higher-level concept that manages ReplicaSets and provides declarative updates to Pods along wi`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Incomplete ReplicaSet recommendation without its subject and context.`

## FID-23 (`k8s-deploy-002`)
**Compiled Claim:** Kubernetes Rolling Update Strategy operational reference and configuration parameters.

- `k8s-deploy-002_c0000`: `Performing a Rolling Update  Objectives  Perform a rolling update using kubectl.  Before you begin  The shell commands in this tutorial use POSIX shell syntax, which is supported by the default shells on most Linux and macOS systems (for ex`
- `k8s-deploy-002_c0001`: `Rolling updates allow Deployments' update to take place with zero downtime by incrementally updating Pods instances with new ones.  Users expect applications to be available all the time, and developers are expected to deploy new versions o`
- `k8s-deploy-002_c0002`: `In the previous module we scaled our application to run multiple instances. This is a requirement for performing updates without affecting application availability. By default, the maximum number of Pods that can be unavailable during the u`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Generic rolling-update document metadata rather than a specific technical claim.`

## FID-24 (`docker-health-001`)
**Compiled Claim:** better answer quality, start a new thread.

- `docker-health-001_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-health-001_c0001`: `InstructionDescription  ADDAdd local or remote files and directories.  ARGUse build-time variables.  CMDSpecify default commands.  COPYCopy files and directories.  ENTRYPOINTSpecify default executable.  ENVSet environment variables.  EXPOSE`
- `docker-health-001_c0002`: `The instruction is not case-sensitive. However, convention is for them to be UPPERCASE to distinguish them from arguments more easily.  Docker runs instructions in a Dockerfile in order. A Dockerfile must begin with a FROM instruction. This`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Website chatbot interface text rather than Docker technical knowledge.`

## FID-25 (`k8s-deploy-003`)
**Compiled Claim:** You can then get the current ReplicaSets deployed:

- `k8s-deploy-003_c0000`: `ReplicaSet  A ReplicaSet's purpose is to maintain a stable set of replica Pods running at any given time. Usually, you define a Deployment and let that Deployment manage ReplicaSets automatically.  A ReplicaSet's purpose is to maintain a st`
- `k8s-deploy-003_c0001`: `A ReplicaSet is linked to its Pods via the Pods' metadata.ownerReferences field, which specifies what resource the current object is owned by. All Pods acquired by a ReplicaSet have their owning ReplicaSet's identifying information within t`
- `k8s-deploy-003_c0002`: `When to use a ReplicaSet  A ReplicaSet ensures that a specified number of pod replicas are running at any given time. However, a Deployment is a higher-level concept that manages ReplicaSets and provides declarative updates to Pods along wi`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Incomplete procedural instruction without the corresponding command.`

## FID-26 (`docker-incident-001`)
**Compiled Claim:** a given date. You can specify the date as an RFC 3339 date, a UNIX

- `docker-incident-001_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-incident-001_c0001`: `For more information about selecting and configuring logging drivers, refer to Configure logging drivers.  Options  OptionDefaultDescription  --detailsShow extra details provided to logs  -f, --followFollow log output  --sinceShow logs sinc`
- `docker-incident-001_c0002`: `Retrieve logs with timestamps (-t, --timestamps)  The docker logs --timestamps command will add an RFC3339Nano timestamp , for example 2014-09-16T06:17:46.000000000Z, to each log entry. To ensure that the timestamps are aligned the nano-sec`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Truncated explanation of supported date and timestamp formats.`

## FID-27 (`docker-incident-003`)
**Compiled Claim:** with flags, you may need to adjust your flags or the daemon.json to remove the

- `docker-incident-003_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-incident-003_c0001`: `Daemon  Unable to connect to the Docker daemon  ``` Cannot connect to the Docker daemon. Is 'docker daemon' running on this host? ```  This error may indicate:  The Docker daemon isn't running on your system. Start the daemon and try runnin`
- `docker-incident-003_c0002`: `To see which host your client is connecting to, check the value of the DOCKER_HOST variable in your environment.  ``` $ env | grep DOCKER_HOST  ```  If this command returns a value, the Docker client is set to connect to a Docker daemon run`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Incomplete troubleshooting instruction that omits the configuration conflict.`

## FID-28 (`k8s-rollback-001`)
**Compiled Claim:** nginx-deployment   0/3     0            0           1s

- `k8s-rollback-001_c0000`: `Deployments  A Deployment manages a set of Pods to run an application workload, usually one that doesn't maintain state.  A Deployment provides declarative updates for Pods and ReplicaSets.  You describe a desired state in a Deployment, and`
- `k8s-rollback-001_c0001`: `Declare the new state of the Pods by updating the PodTemplateSpec of the Deployment. A new ReplicaSet is created, and the Deployment gradually scales it up while scaling down the old ReplicaSet, ensuring Pods are replaced at a controlled ra`
- `k8s-rollback-001_c0002`: `The following is an example of a Deployment. It creates a ReplicaSet to bring up three nginx Pods:  controllers/nginx-deployment.yaml  ``` apiVersion: apps/v1 kind: Deployment metadata:   name: nginx-deployment   labels:     app: nginx spec`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `solated example command output without explanatory context.`

## FID-29 (`k8s-ns-001`)
**Compiled Claim:** This entry is of the form <service-name>.<namespace-name>.svc.cluster.local, which means

- `k8s-ns-001_c0000`: `Namespaces  In Kubernetes, namespaces provide a mechanism for isolating groups of resources within a single cluster. Names of resources need to be unique within a namespace, but not across namespaces. Namespace-based scoping is applicable o`
- `k8s-ns-001_c0001`: `Namespaces are a way to divide cluster resources between multiple users (via resource quota).  It is not necessary to use multiple namespaces to separate slightly different resources, such as different versions of the same software: use lab`
- `k8s-ns-001_c0002`: `kube-public  This namespace is readable by all clients (including those not authenticated). This namespace is mostly reserved for cluster usage, in case that some resources should be visible and readable publicly throughout the whole cluste`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Contains a Service DNS naming format but ends with an incomplete explanation.`

## FID-30 (`docker-storage-001`)
**Compiled Claim:** Docker Storage Overview operational reference and configuration parameters.

- `docker-storage-001_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-storage-001_c0001`: `Daemon storage backends (containerd image store and storage drivers): How the daemon stores image layers and container writable layers on disk.  This page focuses on container data persistence. For information about how Docker stores images`
- `docker-storage-001_c0002`: `Volume mounts  Bind mounts  tmpfs mounts  Image mounts  Named pipes  No matter which type of mount you choose to use, the data looks the same from within the container. It is exposed as either a directory or an individual file in the contai`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Generic Docker storage document metadata rather than a substantive technical claim.`

## FID-31 (`k8s-incident-004`)
**Compiled Claim:** Kubernetes Debug Pods and ReplicationControllers operational reference and configuration parameters.

- `k8s-incident-004_c0000`: `Debug Pods  This guide is to help users debug applications that are deployed into Kubernetes and not behaving correctly. This is not a guide for people who want to debug their cluster. For that you should check out this guide.  Diagnosing t`
- `k8s-incident-004_c0001`: `Continue debugging depending on the state of the pods.  My pod stays pending  If a Pod is stuck in Pending it means that it can not be scheduled onto a node. Generally this is because there are insufficient resources of one type or another `
- `k8s-incident-004_c0002`: `You are using hostPort: When you bind a Pod to a hostPort there are a limited number of places that pod can be scheduled. In most cases, hostPort is unnecessary, try using a Service object to expose your Pod. If you do require hostPort then`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `	Generic debugging document metadata rather than a specific technical fact.`

## FID-32 (`docker-network-001`)
**Compiled Claim:** network, packets are sent to that network. Otherwise, packets are sent to

- `docker-network-001_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-network-001_c0001`: `Container networking refers to the ability for containers to connect to and communicate with each other, and with non-Docker network services.  Containers have networking enabled by default, and they can make outgoing connections. A contain`
- `docker-network-001_c0002`: `Containers attached to the default bridge have access to network services outside the Docker host. They use "masquerading" which means, if the Docker host has Internet access, no additional configuration is needed for the container to have `
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Incomplete network-routing statement with missing conditions and destination.`

## FID-33 (`docker-incident-002`)
**Compiled Claim:** label (label=<key> or label=<key>=<value>)

- `docker-incident-002_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-incident-002_c0001`: `Usagedocker system events [OPTIONS]  Aliases  An alias is a short or memorable alternative for a longer command.  docker events  Description  Use docker events to get real-time events from the server. These events differ per Docker object t`
- `docker-incident-002_c0002`: `delete  import  load  pull  push  save  tag  untag  Plugins  Docker plugins report the following events:  enable  disable  install  remove  Volumes  Docker volumes report the following events:  create  destroy  mount  unmount  Networks  Doc`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Describes Docker event label-filter syntax. Verify against the complete source options.`

## FID-34 (`k8s-rollback-002`)
**Compiled Claim:** kubectl rollout resume - Resume a paused resource

- `k8s-rollback-002_c0000`: `kubectl rollout  Manage the rollout of a resource  Synopsis  Manage the rollout of one or many resources.  Valid resource types include:  deployments  daemonsets  statefulsets  ``` kubectl rollout SUBCOMMAND  ```  Examples  ```   # Rollback`
- `k8s-rollback-002_c0001`: `--as-uid string  UID to impersonate for the operation.  --as-user-extra strings  User extras to impersonate for the operation, this flag can be repeated to specify multiple values for the same key.  --cache-dir string     Default: "$HOME/.k`
- `k8s-rollback-002_c0002`: `--kubeconfig string  Path to the kubeconfig file to use for CLI requests.  --kuberc string  Path to the kuberc file to use for preferences. This can be disabled by exporting KUBECTL_KUBERC=false feature gate or turning off the feature KUBER`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Describes resuming a paused resource rollout. Verify the subcommand description.`

## FID-35 (`k8s-storage-001`)
**Compiled Claim:** To do this, we introduce two new API resources: PersistentVolume and PersistentVolumeClaim.

- `k8s-storage-001_c0000`: `Persistent Volumes  This document describes persistent volumes in Kubernetes. Familiarity with volumes, StorageClasses and VolumeAttributesClasses is suggested.  Introduction  Managing storage is a distinct problem from managing compute ins`
- `k8s-storage-001_c0001`: `A PersistentVolumeClaim (PVC) is a request for storage by a user. It is similar to a Pod. Pods consume node resources and PVCs consume PV resources. Pods can request specific levels of resources (CPU and Memory). Claims can request specific`
- `k8s-storage-001_c0002`: `See the detailed walkthrough with working examples.  Lifecycle of a volume and claim  PVs are resources in the cluster. PVCs are requests for those resources and also act as claim checks to the resource. The interaction between PVs and PVCs`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Consistent with the PersistentVolume and PersistentVolumeClaim resources described in the source.`

## FID-36 (`k8s-ns-001`)
**Compiled Claim:** required, you could additionally configure third-party security controls, such

- `k8s-ns-001_c0000`: `Namespaces  In Kubernetes, namespaces provide a mechanism for isolating groups of resources within a single cluster. Names of resources need to be unique within a namespace, but not across namespaces. Namespace-based scoping is applicable o`
- `k8s-ns-001_c0001`: `Namespaces are a way to divide cluster resources between multiple users (via resource quota).  It is not necessary to use multiple namespaces to separate slightly different resources, such as different versions of the same software: use lab`
- `k8s-ns-001_c0002`: `kube-public  This namespace is readable by all clients (including those not authenticated). This namespace is mostly reserved for cluster usage, in case that some resources should be visible and readable publicly throughout the whole cluste`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Incomplete security recommendation missing its conditions and examples.`

## FID-37 (`k8s-config-002`)
**Compiled Claim:** Kubernetes Secrets are, by default, stored unencrypted in the API server's underlying data store

- `k8s-config-002_c0000`: `Secrets  A Secret is an object that contains a small amount of sensitive data such as a password, a token, or a key. Such information might otherwise be put in a Pod specification or in a container image. Using a Secret means that you don't`
- `k8s-config-002_c0001`: `Secrets are similar to ConfigMaps but are specifically intended to hold confidential data.  Caution:  Kubernetes Secrets are, by default, stored unencrypted in the API server's underlying data store (etcd). Anyone with API access can retrie`
- `k8s-config-002_c0002`: `See Information security for Secrets for more details.  Uses for Secrets  You can use Secrets for purposes such as the following:  Set environment variables for a container.  Provide credentials such as SSH keys or passwords to Pods.  Allow`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Source chunk c0001 explicitly confirms that Kubernetes Secrets are stored unencrypted by default`

## FID-38 (`k8s-deploy-001`)
**Compiled Claim:** Create the Deployment by running the following command:

- `k8s-deploy-001_c0000`: `Deployments  A Deployment manages a set of Pods to run an application workload, usually one that doesn't maintain state.  A Deployment provides declarative updates for Pods and ReplicaSets.  You describe a desired state in a Deployment, and`
- `k8s-deploy-001_c0001`: `Declare the new state of the Pods by updating the PodTemplateSpec of the Deployment. A new ReplicaSet is created, and the Deployment gradually scales it up while scaling down the old ReplicaSet, ensuring Pods are replaced at a controlled ra`
- `k8s-deploy-001_c0002`: `The following is an example of a Deployment. It creates a ReplicaSet to bring up three nginx Pods:  controllers/nginx-deployment.yaml  ``` apiVersion: apps/v1 kind: Deployment metadata:   name: nginx-deployment   labels:     app: nginx spec`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `	Incomplete Deployment creation instruction without the referenced command.`

## FID-39 (`docker-deploy-002`)
**Compiled Claim:** Usagedocker stack deploy [OPTIONS] STACK

- `docker-deploy-002_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-deploy-002_c0001`: `Swarm This command works with the Swarm orchestrator.  Description  Create and update a stack from a compose file on the swarm.  Note  This is a cluster management command, and must be executed on a swarm manager node. To learn about manage`
- `docker-deploy-002_c0002`: `Examples  Compose file (--compose-file)  The deploy command supports Compose file version 3.0 and above.  ``` $ docker stack deploy --compose-file docker-compose.yml vossibility  Ignoring unsupported options: links  Creating network vossibi`
- Human Verdict: `[x] Supported (0)  [ ] Fidelity Error (1)`
- Notes: `Contains Docker stack deployment command syntax with a formatting artifact. Verify the complete usage text.`

## FID-40 (`docker-storage-001`)
**Compiled Claim:** credentials, or reducing disk I/O. Use tmpfs mounts only when the data does not

- `docker-storage-001_c0000`: `Skip to content  Search or ask Docker  Search documentation  Ask Docker  Ctrl ↵  Load more results  Ask Docker  Start a new chat  What can I help you with?  Get help with Docker and find answers in the documentation.  Try asking  Get starte`
- `docker-storage-001_c0001`: `Daemon storage backends (containerd image store and storage drivers): How the daemon stores image layers and container writable layers on disk.  This page focuses on container data persistence. For information about how Docker stores images`
- `docker-storage-001_c0002`: `Volume mounts  Bind mounts  tmpfs mounts  Image mounts  Named pipes  No matter which type of mount you choose to use, the data looks the same from within the container. It is exposed as either a directory or an individual file in the contai`
- Human Verdict: `[ ] Supported (0)  [x] Fidelity Error (1)`
- Notes: `Incomplete tmpfs mount recommendation that omits the essential data-persistence condition.`
