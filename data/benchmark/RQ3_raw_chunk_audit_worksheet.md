# RQ3 Control — Raw Source Chunk Audit Worksheet (40 Chunks)

> **Purpose:** Compare truncation & website boilerplate prevalence in raw source chunks (`chunks/*.json`) vs. the 40-item OKF audit.
> **Verdict:** `[x] Clean / Supported (0)` or `[x] Truncation / Boilerplate (1)`

---

## RAW-01 (`k8s-pod-002_c0006`)
```text
SucceededAll containers in the Pod have terminated in success, and will not be restarted.

FailedAll containers in the Pod have terminated, and at least one container has terminated in failure. That is, the container either exited with non-zero status or was terminated by the system, and is not set for automatic restarting.

UnknownFor some reason the state of the Pod could not be obtained. This phase typically occurs due to an error in communicating with the node where the Pod should be running.

Note:

When a pod is failing to start repeatedly, CrashLoopBackOff may appear in the Status field of some kubectl commands.
Similarly, when a pod is being deleted, Terminating may appear in the Status field of some kubectl commands.

Make sure not to confuse Status, a kubectl display field for user intuition, with the pod's phase.
Pod phase is an explicit part of the Kubernetes data model and of the
Pod API.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-02 (`docker-health-001_c0069`)
```text
If you specify multiple source files, either directly or using a wildcard, then
the destination must be a directory (must end with a slash /).

COPY accepts a flag --from=<name> that lets you specify the source location
to be a build stage, context, or image. The following example copies files from
a stage named build:

```
FROM golang AS build
WORKDIR /app
RUN --mount=type=bind,target=. go build -o /myapp ./cmd

COPY --from=build /myapp /usr/bin/
```

For more information about copying from named sources, see the
--from flag.

Copying from the build context

When copying source files from the build context, paths are interpreted as
relative to the root of the context.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-03 (`docker-deploy-003_c0001`)
```text
Normally, updating a service will only cause the service's tasks to be replaced with new ones if a change to the
service requires recreating the tasks for it to take effect. For example, only changing the
--update-parallelism setting will not recreate the tasks, because the individual tasks are not affected by this
setting. However, the --force flag will cause the tasks to be recreated anyway. This can be used to perform a
rolling restart without any changes to the service parameters.

Note

This is a cluster management command, and must be executed on a swarm
manager node. To learn about managers and workers, refer to the
Swarm mode section in the
documentation.

Options

OptionDefaultDescription

--argsService command args

--cap-addAPI 1.41+
Add Linux capabilities

--cap-dropAPI 1.41+
Drop Linux capabilities

--config-addAPI 1.30+
Add or update a config file on a service

--config-rmAPI 1.30+
Remove a configuration file

--constraint-addAdd or update a placement constraint
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-04 (`k8s-rbac-001_c0035`)
```text
Roles for built-in controllers

The Kubernetes controller manager runs
controllers that are built in to the Kubernetes
control plane.
When invoked with --use-service-account-credentials, kube-controller-manager starts each controller
using a separate service account.
Corresponding roles exist for each built-in controller, prefixed with system:controller:.
If the controller manager is not started with --use-service-account-credentials, it runs all control loops
using its own credential, which must be granted all the relevant roles.
These roles include:

system:controller:attachdetach-controller

system:controller:certificate-controller

system:controller:clusterrole-aggregation-controller

system:controller:cronjob-controller

system:controller:daemon-set-controller

system:controller:deployment-controller

system:controller:disruption-controller

system:controller:endpoint-controller

system:controller:expand-controller

system:controller:generic-garbage-collector
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-05 (`k8s-config-002_c0026`)
```text
Using a Secret

Secrets can be mounted as data volumes or exposed as
environment variables
to be used by a container in a Pod. Secrets can also be used by other parts of the
system, without being directly exposed to the Pod. For example, Secrets can hold
credentials that other parts of the system should use to interact with external
systems on your behalf.

Secret volume sources are validated to ensure that the specified object
reference actually points to an object of type Secret. Therefore, a Secret
needs to be created before any Pods that depend on it.

If the Secret cannot be fetched (perhaps because it does not exist, or
due to a temporary lack of connection to the API server) the kubelet
periodically retries running that Pod. The kubelet also reports an Event
for that Pod, including details of the problem fetching the Secret.

Optional Secrets
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-06 (`k8s-config-001_c0012`)
```text
The following command will create the ConfigMap object:

```
kubectl apply -f myconfigmap.yaml

```

The following Pod consumes the content of the ConfigMap as environment variables:

configmap/env-configmap.yaml

```
apiVersion: v1
kind: Pod
metadata:
  name: env-configmap
spec:
  containers:
    - name: app
      command: ["/bin/sh", "-c", "printenv"]
      image: busybox:latest
      envFrom:
        - configMapRef:
            name: myconfigmap

```

The envFrom field instructs Kubernetes to create environment variables from the sources nested within it.
The inner configMapRef refers to a ConfigMap by its name and selects all its key-value pairs.
Add the Pod to your cluster, then retrieve its logs to see the output from the printenv command.
This should confirm that the two key-value pairs from the ConfigMap have been set as environment variables:

```
kubectl apply -f env-configmap.yaml

```

```
kubectl logs pod/env-configmap

```

The output is similar to this:
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-07 (`docker-network-001_c0012`)
```text
DNS services

Containers use the same DNS servers as the host by default, but you can
override this with --dns.

By default, containers inherit the DNS settings as defined in the
/etc/resolv.conf configuration file.
Containers that attach to the default bridge network receive a copy of this file.
Containers that attach to a
custom network
use Docker's embedded DNS server.
The embedded DNS server forwards external DNS lookups to the DNS servers configured on the host.
The embedded DNS server address is 127.0.0.11.
There is no IPv6 equivalent; the IPv4 address works even in IPv6-only containers.
If an application requires an explicit DNS server address, use 127.0.0.11.

Note
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-08 (`docker-health-001_c0097`)
```text
```
FROM ubuntu
RUN mkdir /myvol
RUN echo "hello world" > /myvol/greeting
VOLUME /myvol
```

This Dockerfile results in an image that causes docker run to
create a new mount point at /myvol and copy the greeting file
into the newly created volume.

Notes about specifying volumes

Keep the following things in mind about volumes in the Dockerfile.

Volumes on Windows-based containers: When using Windows-based containers,
the destination of a volume inside the container must be one of:

a non-existing or empty directory

a drive other than C:

Changing the volume from within the Dockerfile: If any build steps change the
data within the volume after it has been declared, those changes will be discarded
when using the legacy builder. When using Buildkit, the changes will instead be kept.

JSON formatting: The list is parsed as a JSON array.
You must enclose words with double quotes (") rather than single quotes (').
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-09 (`k8s-rbac-001_c0030`)
```text
Default ClusterRoleDefault ClusterRoleBindingDescription

cluster-adminsystem:masters groupAllows super-user access to perform any action on any resource.
When used in a ClusterRoleBinding, it gives full control over every resource in the cluster and in all namespaces.
When used in a RoleBinding, it gives full control over every resource in the role binding's namespace, including the namespace itself.

adminNoneAllows admin access, intended to be granted within a namespace using a RoleBinding.
If used in a RoleBinding, allows read/write access to most resources in a namespace,
including the ability to create roles and role bindings within the namespace.
This role does not allow write access to resource quota or to the namespace itself.
This role also does not allow write access to EndpointSlices in clusters created
using Kubernetes v1.22+. More information is available in the
"Write Access for EndpointSlices" section.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-10 (`docker-health-001_c0059`)
```text
In the following example, ? is a single-character wildcard, matching e.g.
index.js and index.ts.

```
ADD index.?s /dest/
```

When adding files or directories that contain special characters (such as [
and ]), you need to escape those paths following the Golang rules to prevent
them from being treated as a matching pattern. For example, to add a file
named arr[0].txt, use the following;

```
ADD arr[[]0].txt /dest/
```

Adding local tar archives

When using a local tar archive as the source for ADD, and the archive is in a
recognized compression format (gzip, bzip2, xz or zstd, or
uncompressed), the archive is decompressed and extracted into the specified
destination. Local tar archives are extracted by default, see the [ADD --unpack flag].

When a directory is extracted, it has the same behavior as tar -x.
The result is the union of:

Whatever existed at the destination path, and
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-11 (`k8s-pod-002_c0044`)
```text
You can also use a
VerticalPodAutoscaler
to automatically manage Pod resource recommendations and updates.

Container probes

Kubernetes lets you define probes to continuously monitor the health
of containers in a Pod. A probe is a diagnostic performed periodically
by the kubelet on a container.
To perform a diagnostic, the kubelet either executes code within
the container or makes a network request.

Based on the probe results, Kubernetes can restart unhealthy containers
or stop sending traffic to containers that are not ready.

The kubelet can optionally perform and react to three kinds of probes on running
containers, each serving a different purpose. For probe mechanisms (exec,
grpc, httpGet, tcpSocket), configuration fields, and detailed usage
guidance, see Liveness, Readiness, and Startup Probes.

Startup probe
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-12 (`k8s-rbac-001_c0034`)
```text
system:node-bootstrapperNoneAllows access to the resources required to perform
kubelet TLS bootstrapping.

system:node-problem-detectorNoneRole for the node-problem-detector component.

system:persistent-volume-provisionerNoneAllows access to the resources required by most dynamic volume provisioners.

system:monitoringsystem:monitoring groupAllows read access to control-plane monitoring endpoints (i.e. kube-apiserver liveness and readiness endpoints (/healthz, /livez, /readyz), the individual health-check endpoints (/healthz/*, /livez/*, /readyz/*), /metrics), and causes the kube-apiserver to respect the traceparent header provided with requests for tracing. Note that individual health check endpoints and the metric endpoint may expose sensitive information.

Roles for built-in controllers
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-13 (`k8s-storage-001_c0044`)
```text
No non-terminal Pod references this PVC. The lastTransitionTime records when
the PVC became unused.

Unused with status "False" (reason PodUsingPVC)

At least one non-terminal Pod currently references this PVC. The
lastTransitionTime records when the PVC started being used.

A Pod is considered non-terminal if its phase is not Succeeded or Failed.
This means that a Pending Pod (even one that has not yet been scheduled) counts
as using the PVC.

The lastTransitionTime of the Unused condition can be used by cluster
administrators, monitoring tools, and external controllers to identify PVCs that
have been unused for a long time. For example, to find all PVCs that have been
unused for more than 30 days, you could query for PVCs where the Unused
condition has status: "True" and lastTransitionTime is older than 30 days.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-14 (`k8s-incident-005_c0024`)
```text
Edge case: A Pod fails to reach itself via the Service IP

This might sound unlikely, but it does happen and it is supposed to work.

This can happen when the network is not properly configured for "hairpin"
traffic, usually when kube-proxy is running in iptables mode and Pods
are connected with bridge network. The Kubelet exposes a hairpin-mode
flag that allows endpoints of a Service to loadbalance
back to themselves if they try to access their own Service VIP. The
hairpin-mode flag must either be set to hairpin-veth or
promiscuous-bridge.

The common steps to trouble shoot this are as follows:

Confirm hairpin-mode is set to hairpin-veth or promiscuous-bridge.
You should see something like the below. hairpin-mode is set to
promiscuous-bridge in the following example.

```
ps auxw | grep kubelet

```
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-15 (`docker-health-001_c0044`)
```text
If CMD is used to provide default arguments for the ENTRYPOINT instruction,
both the CMD and ENTRYPOINT instructions should be specified in the
exec form.

Note

Don't confuse RUN with CMD. RUN actually runs a command and commits
the result; CMD doesn't execute anything at build time, but specifies
the intended command for the image.

LABEL

```
LABEL <key>=<value> [<key>=<value>...]
```

The LABEL instruction adds metadata to an image. A LABEL is a
key-value pair. To include spaces within a LABEL value, use quotes and
backslashes as you would in command-line parsing. A few usage examples:

```
LABEL "com.example.vendor"="ACME Incorporated"
LABEL com.example.label-with-value="foo"
LABEL version="1.0"
LABEL description="This text illustrates \
that label-values can span multiple lines."
```
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-16 (`k8s-kubectl-002_c0021`)
```text
Examples: Common operations

Use the following set of examples to help you familiarize yourself with running the commonly used kubectl operations:

kubectl apply - Apply or Update a resource from a file or stdin.

```
# Create a service using the definition in example-service.yaml.
kubectl apply -f example-service.yaml

# Create a replication controller using the definition in example-controller.yaml.
kubectl apply -f example-controller.yaml

# Create the objects that are defined in any .yaml, .yml, or .json file within the <directory> directory.
kubectl apply -f <directory>

```

kubectl get - List one or more resources.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-17 (`k8s-deploy-005_c0010`)
```text
DNS: Create a headless service
with the same pod selector, and then discover DaemonSets using the endpoints
resource or retrieve multiple A records from DNS.

Service: Create a service with the same Pod selector, and use the service to reach a
daemon on a random node. Use Service Internal Traffic Policy
to limit to pods on the same node.

Updating a DaemonSet

If node labels are changed, the DaemonSet will promptly add Pods to newly matching nodes and delete
Pods from newly not-matching nodes.

You can modify the Pods that a DaemonSet creates. However, Pods do not allow all
fields to be updated. Also, the DaemonSet controller will use the original template the next
time a node (even with the same name) is created.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-18 (`docker-deploy-003_c0008`)
```text
--update-monitorAPI 1.25+
Duration after each task update to monitor for failure (ns|us|ms|s|m|h)

--update-orderAPI 1.29+
Update order (start-first, stop-first)

--update-parallelismMaximum number of tasks updated simultaneously (0 to update all at once)

-u, --userUsername or UID (format: <name|uid>[:<group|gid>])

--with-registry-authSend registry authentication details to swarm agents

-w, --workdirWorking directory inside the container

Examples

Update a service

```
$ docker service update --limit-cpu 2 redis

```

Perform a rolling restart with no parameter changes

```
$ docker service update --force --update-parallelism 1 --update-delay 30s redis

```
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-19 (`docker-deploy-003_c0006`)
```text
--replicasNumber of tasks

--replicas-max-per-nodeAPI 1.40+
Maximum number of tasks per node (default 0 = unlimited)

--reserve-cpuReserve CPUs

--reserve-memoryReserve Memory

--restart-conditionRestart when condition is met (none, on-failure, any)

--restart-delayDelay between restart attempts (ns|us|ms|s|m|h)

--restart-max-attemptsMaximum number of restarts before giving up

--restart-windowWindow used to evaluate the restart policy (ns|us|ms|s|m|h)

--rollbackAPI 1.25+
Rollback to previous specification

--rollback-delayAPI 1.28+
Delay between task rollbacks (ns|us|ms|s|m|h)

--rollback-failure-actionAPI 1.28+
Action on rollback failure (pause, continue)

--rollback-max-failure-ratioAPI 1.28+
Failure rate to tolerate during a rollback

--rollback-monitorAPI 1.28+
Duration after each task rollback to monitor for failure (ns|us|ms|s|m|h)

--rollback-orderAPI 1.29+
Rollback order (start-first, stop-first)
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-20 (`docker-health-001_c0050`)
```text
ENV

```
ENV <key>=<value> [<key>=<value>...]
```

The ENV instruction sets the environment variable <key> to the value
<value>. This value will be in the environment for all subsequent instructions
in the build stage and can be replaced inline in
many as well. The value will be interpreted for other environment variables, so
quote characters will be removed if they are not escaped. Like command line parsing,
quotes and backslashes can be used to include spaces within values.

Example:

```
ENV MY_NAME="John Doe"
ENV MY_DOG=Rex\ The\ Dog
ENV MY_CAT=fluffy
```

The ENV instruction allows for multiple <key>=<value> ... variables to be set
at one time, and the example below will yield the same net results in the final
image:

```
ENV MY_NAME="John Doe" MY_DOG=Rex\ The\ Dog \
    MY_CAT=fluffy
```
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-21 (`docker-network-001_c0007`)
```text
Use the --publish or -p flag to make a port available outside the host,
and to containers in other bridge networks.

For more information about port mapping, including how to disable it and use
direct routing to containers, see
port publishing.

IP address and hostname

When creating a network, IPv4 address allocation is enabled by default, it
can be disabled using --ipv4=false. IPv6 address allocation can be enabled
using --ipv6.

```
$ docker network create --ipv6 --ipv4=false v6net

```

By default, the container gets an IP address for every Docker network it attaches to.
A container receives an IP address out of the IP subnet of the network.
The Docker daemon performs dynamic subnetting and IP address allocation for containers.
Each network also has a default subnet mask and gateway.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-22 (`k8s-config-001_c0000`)
```text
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
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-23 (`k8s-incident-003_c0026`)
```text
If you need a privileged pod, create it manually or use the --profile=sysadmin flag.

Don't forget to clean up the debugging Pod when you're finished with it:

```
kubectl delete pod node-debugger-mynode-pdx84

```

Capturing and analyzing Node/Pod traffic

When debugging networking issues, capturing and analyzing network traffic from Nodes/Pods can provide valuable insights
into connectivity problems, DNS resolution failures, or unexpected network behavior.

You can use kubectl debug with the --profile=sysadmin flag to run network capture tools on a node.
First, create a debugging session on the node where your Pod is running:

```
kubectl debug --profile=sysadmin node/${NODE_NAME} -it --image=ubuntu:latest

```

Once inside the debug container, install tcpdump and capture traffic on the node's network interfaces:

```
apt-get update && apt-get install -y tcpdump
tcpdump -i any -n

```

Note:

Don't forget to clean up the debugging Pod when you're finished with it:
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-24 (`k8s-ns-001_c0002`)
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
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-25 (`docker-deploy-003_c0003`)
```text
--env-addAdd or update an environment variable

--env-rmRemove an environment variable

--forceAPI 1.25+
Force update even if no changes require it

--generic-resource-addAPI 1.32+
Add a Generic resource

--generic-resource-rmAPI 1.32+
Remove a Generic resource

--group-addAPI 1.25+
Add an additional supplementary user group to the container

--group-rmAPI 1.25+
Remove a previously added supplementary user group from the container

--health-cmdAPI 1.25+
Command to run to check health

--health-intervalAPI 1.25+
Time between running the check (ms|s|m|h)

--health-retriesAPI 1.25+
Consecutive failures needed to report unhealthy

--health-start-intervalAPI 1.44+
Time between running the check during the start period (ms|s|m|h)

--health-start-periodAPI 1.29+
Start period for the container to initialize before counting retries towards unstable (ms|s|m|h)

--health-timeoutAPI 1.25+
Maximum time to allow one check to run (ms|s|m|h)
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-26 (`k8s-kubectl-001_c0011`)
```text
Copying files and directories to and from containers

```
kubectl cp /tmp/foo_dir my-pod:/tmp/bar_dir            # Copy /tmp/foo_dir local directory to /tmp/bar_dir in a remote pod in the current namespace
kubectl cp /tmp/foo my-pod:/tmp/bar -c my-container    # Copy /tmp/foo local file to /tmp/bar in a remote pod in a specific container
kubectl cp /tmp/foo my-namespace/my-pod:/tmp/bar       # Copy /tmp/foo local file to /tmp/bar in a remote pod in namespace my-namespace
kubectl cp my-namespace/my-pod:/tmp/foo /tmp/bar       # Copy /tmp/foo from a remote pod to /tmp/bar locally

```

Note:
kubectl cp requires that the 'tar' binary is present in your container image. If 'tar' is not present, kubectl cp will fail.
For advanced use cases, such as symlinks, wildcard expansion or file mode preservation consider using kubectl exec.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-27 (`docker-incident-003_c0007`)
```text
Log into the Ubuntu or Debian host as a user with sudo privileges.

Edit the /etc/default/grub file. Add or edit the GRUB_CMDLINE_LINUX line
to add the following two key-value pairs:

```
GRUB_CMDLINE_LINUX="cgroup_enable=memory swapaccount=1"
```

Save and close the file.

Update the GRUB boot loader.

```
$ sudo update-grub

```

An error occurs if your GRUB configuration file has incorrect syntax. In this
case, repeat steps 2 and 3.

The changes take effect when you reboot the system.

Networking

IP forwarding problems

If you manually configure your network using systemd-network with systemd
version 219 or later, Docker containers may not be able to access your network.
Beginning with systemd version 220, the forwarding setting for a given network
(net.ipv4.conf.<interface>.forwarding) defaults to off. This setting prevents
IP forwarding. It also conflicts with Docker's behavior of enabling the
net.ipv4.conf.all.forwarding setting within containers.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-28 (`k8s-rbac-001_c0009`)
```text
There are two reasons for this restriction:

Making roleRef immutable allows granting someone update permission on an existing binding
object, so that they can manage the list of subjects, without being able to change
the role that is granted to those subjects.

A binding to a different role is a fundamentally different binding.
Requiring a binding to be deleted/recreated in order to change the roleRef
ensures the full list of subjects in the binding is intended to be granted
the new role (as opposed to enabling or accidentally modifying only the roleRef
without verifying all of the existing subjects should be given the new role's
permissions).

The kubectl auth reconcile command-line utility creates or updates a manifest file containing RBAC objects,
and handles deleting and recreating binding objects if required to change the role they refer to.
See command usage and examples for more information.

Referring to resources
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-29 (`k8s-pod-002_c0017`)
```text
Example scenarios

Here are concrete examples demonstrating the different restart behaviors:

Example 1: Web server with restartPolicy: Always (typical for Deployments)

```
apiVersion: v1
kind: Pod
metadata:
  name: web-server
spec:
  restartPolicy: Always  # Container restarts regardless of exit code
  containers:
  - name: nginx
    image: nginx:1.14.2
    # If this container crashes or exits for any reason, it will be restarted

```

Example 2: Batch job with restartPolicy: OnFailure

```
apiVersion: batch/v1
kind: Job
metadata:
  name: data-processor
spec:
  template:
    spec:
      restartPolicy: OnFailure  # Only restart on non-zero exit codes
      containers:
      - name: processor
        image: busybox:1.28
        command: ['sh', '-c', 'echo "Processing data..."; exit 0']
        # Exit code 0: Job completes successfully, no restart
        # Exit code 1+: Container restarts to retry the task

```

Example 3: One-time task with restartPolicy: Never
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-30 (`k8s-pod-003_c0017`)
```text
Use TLS with gRPC probes

Feature state:
Alpha since Kubernetes v1.37; disabled by default

More information about this feature
To use this feature, you (or a cluster administrator) will need to enable the GRPCContainerProbeTLS feature gate for all relevant components in your cluster.

See Enable Or Disable Feature Gates for more information.

By default the kubelet connects to gRPC health endpoints over plaintext. If
your application serves gRPC only over TLS, you can add the mode field to the
grpc field in the probe specification and specify a value of TLS. This
requires the GRPCContainerProbeTLS
feature gate to
be enabled on both the kube-apiserver and the kubelet.

pods/probe/grpc-tls-liveness.yaml
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-31 (`k8s-deploy-005_c0007`)
```text
Taints and tolerations

The DaemonSet controller automatically adds a set of tolerations to DaemonSet Pods:

Tolerations for DaemonSet pods
Toleration keyEffectDetails

node.kubernetes.io/not-readyNoExecuteDaemonSet Pods can be scheduled onto nodes that are not healthy or ready to accept Pods. Any DaemonSet Pods running on such nodes will not be evicted.

node.kubernetes.io/unreachableNoExecuteDaemonSet Pods can be scheduled onto nodes that are unreachable from the node controller. Any DaemonSet Pods running on such nodes will not be evicted.

node.kubernetes.io/disk-pressureNoScheduleDaemonSet Pods can be scheduled onto nodes with disk pressure issues.

node.kubernetes.io/memory-pressureNoScheduleDaemonSet Pods can be scheduled onto nodes with memory pressure issues.

node.kubernetes.io/pid-pressureNoScheduleDaemonSet Pods can be scheduled onto nodes with process pressure issues.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-32 (`docker-network-001_c0009`)
```text
```
$ docker network create --ipv6 --subnet 192.0.2.0/24 --subnet 2001:db8::/64 mynet

```

Automatic subnet allocation

When no --subnet option is provided, Docker automatically selects a subnet from predefined "default address pools".
These pools can be configured in /etc/docker/daemon.json. Docker's built-in default is equivalent to:

```
{
  "default-address-pools": [
    { "base": "172.17.0.0/16", "size": 16 },
    { "base": "172.18.0.0/16", "size": 16 },
    { "base": "172.19.0.0/16", "size": 16 },
    { "base": "172.20.0.0/14", "size": 16 },
    { "base": "172.24.0.0/14", "size": 16 },
    { "base": "172.28.0.0/14", "size": 16 },
    { "base": "192.168.0.0/16", "size": 20 }
  ]
}
```

base: The subnet that can be allocated from.

size: The prefix length used for each allocated subnet.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-33 (`k8s-hpa-001_c0021`)
```text
Feature state:
Stable since Kubernetes v1.23

(the autoscaling/v2beta2 API version previously provided this ability as a beta feature)

Provided that you use the autoscaling/v2 API version, you can configure a HorizontalPodAutoscaler
to scale based on a custom metric (that is not built in to Kubernetes or any Kubernetes component).
The HorizontalPodAutoscaler controller then queries for these custom metrics from the Kubernetes
API.

See Support for metrics APIs for the requirements.

Scaling on multiple metrics

Feature state:
Stable since Kubernetes v1.23

(the autoscaling/v2beta2 API version previously provided this ability as a beta feature)
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-34 (`k8s-kubectl-002_c0020`)
```text
This feature is enabled by default. To disable it, add the
--server-print=false flag to the kubectl get command.

Examples

To print information about the status of a pod, use a command like the following:

```
kubectl get pods <pod-name> --server-print=false

```

The output is similar to:

```
NAME       AGE
pod-name   1m

```

Sorting list objects

To output objects to a sorted list in your terminal window, you can add the --sort-by flag
to a supported kubectl command. Sort your objects by specifying any numeric or string field
with the --sort-by flag. To specify a field, use a jsonpath expression.

Syntax

```
kubectl [command] [TYPE] [NAME] --sort-by=<jsonpath_exp>

```

Example

To print a list of pods sorted by name, you run:

```
kubectl get pods --sort-by=.metadata.name

```

Examples: Common operations

Use the following set of examples to help you familiarize yourself with running the commonly used kubectl operations:
```
- Human Verdict: `[ ] Clean / Supported (0)`  `[x] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-35 (`k8s-config-002_c0029`)
```text
Updates to Secrets can be either propagated by an API watch mechanism (the default), based on
a cache with a defined time-to-live, or polled from the cluster API server on each kubelet
synchronisation loop.

As a result, the total delay from the moment when the Secret is updated to the moment
when new keys are projected to the Pod can be as long as the kubelet sync period + cache
propagation delay, where the cache propagation delay depends on the chosen cache type
(following the same order listed in the previous paragraph, these are:
watch propagation delay, the configured cache TTL, or zero for direct polling).

Using Secrets as environment variables

To use a Secret in an environment variable
in a Pod:

For each container in your Pod specification, add an environment variable
for each Secret key that you want to use to the
env[].valueFrom.secretKeyRef field.

Modify your image and/or command line so that the program looks for values
in the specified environment variables.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-36 (`k8s-rollback-001_c0047`)
```text
If you run kubectl get deployment nginx-deployment -o yaml, the Deployment status is similar to this:

```
status:
  availableReplicas: 2
  conditions:
  - lastTransitionTime: 2016-10-04T12:25:39Z
    lastUpdateTime: 2016-10-04T12:25:39Z
    message: Replica set "nginx-deployment-4262182780" is progressing.
    reason: ReplicaSetUpdated
    status: "True"
    type: Progressing
  - lastTransitionTime: 2016-10-04T12:25:42Z
    lastUpdateTime: 2016-10-04T12:25:42Z
    message: Deployment has minimum availability.
    reason: MinimumReplicasAvailable
    status: "True"
    type: Available
  - lastTransitionTime: 2016-10-04T12:25:39Z
    lastUpdateTime: 2016-10-04T12:25:39Z
    message: 'Error creating: pods "nginx-deployment-4262182780-" is forbidden: exceeded quota:
      object-counts, requested: pods=1, used: pods=3, limited: pods=2'
    reason: FailedCreate
    status: "True"
    type: ReplicaFailure
  observedGeneration: 3
  replicas: 2
  unavailableReplicas: 2

```
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-37 (`k8s-storage-001_c0021`)
```text
Resizing an in-use PersistentVolumeClaim

Feature state:
Stable since Kubernetes v1.24

In this case, you don't need to delete and recreate a Pod or deployment that is using an existing PVC.
Any in-use PVC automatically becomes available to its Pod as soon as its file system has been expanded.
This feature has no effect on PVCs that are not in use by a Pod or deployment. You must create a Pod that
uses the PVC before the expansion can complete.

Similar to other volume types - FlexVolume volumes can also be expanded when in-use by a Pod.

Note:
FlexVolume resize is possible only when the underlying driver supports resize.

Recovering from Failure when Expanding Volumes

If a user specifies a new size that is too big to be satisfied by underlying
storage system, expansion of PVC will be continuously retried until user or
cluster administrator takes some action. This can be undesirable and hence
Kubernetes provides following methods of recovering from such failures.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-38 (`docker-compose-001_c0006`)
```text
If you want to reuse other Compose files, or factor out parts of your application model into separate Compose files, you can also use
include. This is useful if your Compose application is dependent on another application which is managed by a different team, or needs to be shared with others.

CLI

The Docker CLI lets you interact with your Docker Compose applications through the docker compose command and its subcommands. If you're using Docker Desktop, the Docker Compose CLI is included by default.

Using the CLI, you can manage the lifecycle of your multi-container applications defined in the compose.yaml file. The CLI commands enable you to start, stop, and configure your applications effortlessly.

Key commands

To start all the services defined in your compose.yaml file:

```
$ docker compose up

```

To stop and remove the running services:

```
$ docker compose down 

```
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-39 (`k8s-rbac-001_c0053`)
```text
Upgrading from ABAC

Clusters that originally ran older Kubernetes versions often used
permissive ABAC policies, including granting full API access to all
service accounts.

Default RBAC policies grant scoped permissions to control-plane components, nodes,
and controllers, but grant no permissions to service accounts outside the kube-system namespace
(beyond the permissions given by API discovery roles).

While far more secure, this can be disruptive to existing workloads expecting to automatically receive API permissions.
Here are two approaches for managing this transition:

Parallel authorizers

Run both the RBAC and ABAC authorizers, and specify a policy file that contains
the legacy ABAC policy:

```
--authorization-mode=...,RBAC,ABAC --authorization-policy-file=mypolicy.json

```
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`

## RAW-40 (`k8s-rollback-001_c0044`)
```text
The following kubectl command sets the spec with progressDeadlineSeconds to make the controller report
lack of progress of a rollout for a Deployment after 10 minutes:

```
kubectl patch deployment/nginx-deployment -p '{"spec":{"progressDeadlineSeconds":600}}'

```

The output is similar to this:

```
deployment.apps/nginx-deployment patched

```

Once the deadline has been exceeded, the Deployment controller adds a DeploymentCondition with the following
attributes to the Deployment's .status.conditions:

type: Progressing

status: "False"

reason: ProgressDeadlineExceeded

This condition can also fail early and is then set to status value of "False" due to reasons as ReplicaSetCreateError.
Also, the deadline is not taken into account anymore once the Deployment rollout completes.

See the Kubernetes API conventions for more information on status conditions.
```
- Human Verdict: `[x] Clean / Supported (0)`  `[ ] Truncation / Boilerplate (1)`
- Notes: `________________________________`
