---
okf_version: '0.1'
concept_id: docker-deploy-003
title: Docker Service Update (Rolling Update)
domain: docker
aliases:
- docker-deploy-003
- docker service update (rolling update)
related_concepts: []
source_chunks:
- docker-deploy-003_c0000
- docker-deploy-003_c0001
- docker-deploy-003_c0002
- docker-deploy-003_c0003
- docker-deploy-003_c0004
- docker-deploy-003_c0005
- docker-deploy-003_c0006
- docker-deploy-003_c0007
- docker-deploy-003_c0008
- docker-deploy-003_c0009
- docker-deploy-003_c0010
- docker-deploy-003_c0011
- docker-deploy-003_c0012
- docker-deploy-003_c0013
- docker-deploy-003_c0014
- docker-deploy-003_c0015
- docker-deploy-003_c0016
last_compiled: '2026-11-23T14:09:05.266768+00:00'
---

## Overview
Docker Service Update (Rolling Update) operational reference and configuration parameters.

## Invariants & Rules

Skip to content

Search or ask Docker

Search documentation

Ask Docker

Ctrl ↵

Load more results

Ask Docker

Start a new chat

What can I help you with?

Get help with Docker and find answers in the documentation.

Try asking

Get started with Docker

Docker Hardened Images

MCP Toolkit

Create an org

Was this helpful?

Helpful

Not quite

Copy

remaining in this thread.

You've reached the maximum of
questions per thread. For
better answer quality, start a new thread.

Start a new thread

Share feedback

Answers are generated based on the documentation.

On this page:
docker

DescriptionUpdate a service

Usagedocker service update [OPTIONS] SERVICE

Swarm
This command works with the Swarm orchestrator.

Description

Updates a service as described by the specified parameters. The parameters are
the same as
docker service create. Refer to the description
there for further information.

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

--config-rmAPI 1.30+
Remove a configuration file

--constraint-addAdd or update a placement constraint

--constraint-rmRemove a constraint

--container-label-addAdd or update a container label

--container-label-rmRemove a container label by its key

--credential-specAPI 1.29+
Credential spec for managed service account (Windows only)

-d, --detachAPI 1.29+
Exit immediately instead of waiting for the service to converge

--dns-addAPI 1.25+
Add or update a custom DNS server

--dns-option-addAPI 1.25+
Add or update a DNS option

--dns-option-rmAPI 1.25+
Remove a DNS option

--dns-rmAPI 1.25+
Remove a custom DNS server

--dns-search-addAPI 1.25+
Add or update a custom DNS search domain

--dns-search-rmAPI 1.25+
Remove a DNS search domain

--endpoint-modeEndpoint mode (vip or dnsrr)

--entrypointOverwrite the default ENTRYPOINT of the image

--env-addAdd or update an environment variable

--env-rmRemove an environment variable

--forceAPI 1.25+
Force update even if no changes require it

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

--health-timeoutAPI 1.25+
Maximum time to allow one check to run (ms|s|m|h)

--host-addAPI 1.25+
Add a custom host-to-IP mapping (host:ip)

--host-rmAPI 1.25+
Remove a custom host-to-IP mapping (host:ip)

--hostnameAPI 1.25+
Container hostname

--imageService image tag

--initAPI 1.37+
Use an init inside each service container to forward signals and reap processes

--isolationAPI 1.35+
Service container isolation mode

--label-addAdd or update a service label

--label-rmRemove a label by its key

--limit-cpuLimit CPUs

--limit-memoryLimit Memory

--limit-pidsAPI 1.41+
Limit maximum number of processes (default 0 = unlimited)

--log-driverLogging driver for service

--log-optLogging driver options

--max-concurrentAPI 1.41+
Number of job tasks to run concurrently (default equal to --replicas)

--memory-swapAPI 1.52+
Swap Bytes (-1 for unlimited)

--memory-swappiness-1API 1.52+
Tune memory swappiness (0-100), -1 to reset to default

--mount-addAdd or update a mount on a service

--memory-swappiness-1API 1.52+
Tune memory swappiness (0-100), -1 to reset to default

--mount-addAdd or update a mount on a service

--mount-rmRemove a mount by its target path

--network-addAPI 1.29+
Add a network

--network-rmAPI 1.29+
Remove a network

--no-healthcheckAPI 1.25+
Disable any container-specified HEALTHCHECK

--no-resolve-imageAPI 1.30+
Do not query the registry to resolve image digest and supported platforms

--oom-score-adjAPI 1.46+
Tune host's OOM preferences (-1000 to 1000)

--placement-pref-addAPI 1.28+
Add a placement preference

--placement-pref-rmAPI 1.28+
Remove a placement preference

--publish-addAdd or update a published port

--publish-rmRemove a published port by its target port

-q, --quietSuppress progress output

--read-onlyAPI 1.28+
Mount the container's root filesystem as read only

--replicasNumber of tasks

--replicas-max-per-nodeAPI 1.40+
Maximum number of tasks per node (default 0 = unlimited)

--reserve-cpuReserve CPUs
