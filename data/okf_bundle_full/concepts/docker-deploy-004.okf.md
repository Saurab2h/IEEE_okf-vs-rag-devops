---
okf_version: '0.1'
concept_id: docker-deploy-004
title: Docker Service Rollback
domain: docker
aliases:
- docker-deploy-004
- docker service rollback
related_concepts: []
source_chunks:
- docker-deploy-004_c0000
- docker-deploy-004_c0001
- docker-deploy-004_c0002
- docker-deploy-004_c0003
last_compiled: '2026-12-06T13:06:14.799624+00:00'
---

## Overview
Docker Service Rollback operational reference and configuration parameters.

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

DescriptionRevert changes to a service's configuration

Usagedocker service rollback [OPTIONS] SERVICE

Swarm
This command works with the Swarm orchestrator.

Description

Roll back a specified service to its previous version from the swarm.

Note

Swarm
This command works with the Swarm orchestrator.

Description

Roll back a specified service to its previous version from the swarm.

Note

This is a cluster management command, and must be executed on a swarm
manager node. To learn about managers and workers, refer to the
Swarm mode section in the
documentation.

Options

OptionDefaultDescription

-d, --detachAPI 1.29+
Exit immediately instead of waiting for the service to converge

-q, --quietSuppress progress output

Examples

Roll back to the previous version of a service

Use the docker service rollback command to roll back to the previous version
of a service. After executing this command, the service is reverted to the
configuration that was in place before the most recent docker service update
command.

The following example creates a service with a single replica, updates the
service to use three replicas, and then rolls back the service to the
previous version, having one replica.

Create a service with a single replica:

```
$ docker service create --name my-service -p 8080:80 nginx:alpine

```

Confirm that the service is running with a single replica:

```
$ docker service ls

ID                  NAME                MODE                REPLICAS            IMAGE               PORTS
xbw728mf6q0d        my-service          replicated          1/1                 nginx:alpine        *:8080->80/tcp

```

Update the service to use three replicas:

```
$ docker service update --replicas=3 my-service

$ docker service ls

ID                  NAME                MODE                REPLICAS            IMAGE               PORTS
xbw728mf6q0d        my-service          replicated          3/3                 nginx:alpine        *:8080->80/tcp

```

Now roll back the service to its previous version, and confirm it is
running a single replica again:

Now roll back the service to its previous version, and confirm it is
running a single replica again:

```
$ docker service rollback my-service

$ docker service ls

ID                  NAME                MODE                REPLICAS            IMAGE               PORTS
xbw728mf6q0d        my-service          replicated          1/1                 nginx:alpine        *:8080->80/tcp

```

Ask a question about Docker

Ask Docker
