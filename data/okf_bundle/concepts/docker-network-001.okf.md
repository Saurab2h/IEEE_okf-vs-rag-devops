---
okf_version: '0.1'
concept_id: docker-network-001
title: Docker Networking Overview
domain: docker
aliases:
- docker-network-001
- docker networking overview
related_concepts: []
source_chunks:
- docker-network-001_c0000
- docker-network-001_c0001
- docker-network-001_c0002
- docker-network-001_c0003
- docker-network-001_c0004
- docker-network-001_c0005
- docker-network-001_c0006
- docker-network-001_c0007
- docker-network-001_c0008
- docker-network-001_c0009
- docker-network-001_c0010
- docker-network-001_c0011
- docker-network-001_c0012
- docker-network-001_c0013
- docker-network-001_c0014
- docker-network-001_c0015
last_compiled: '2026-11-23T14:09:05.272103+00:00'
---

## Overview
Docker Networking Overview operational reference and configuration parameters.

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
Docker Engine

Container networking refers to the ability for containers to connect to and
communicate with each other, and with non-Docker network services.

Container networking refers to the ability for containers to connect to and
communicate with each other, and with non-Docker network services.

Containers have networking enabled by default, and they can make outgoing
connections. A container has no information about what kind of network it's
attached to, or whether its network peers are also Docker containers. A
container only sees a network interface with an IP address, a gateway, a
routing table, DNS services, and other networking details.

This page describes networking from the point of view of the container,
and the concepts around container networking.

When Docker Engine on Linux starts for the first time, it has a single
built-in network called the "default bridge" network. When you run a
container without the --network option, it is connected to the default
bridge.

Containers attached to the default bridge have access to network services
outside the Docker host. They use "masquerading" which means, if the
Docker host has Internet access, no additional configuration is needed
for the container to have Internet access.

For example, to run a container on the default bridge network, and have
it ping an Internet host:

```
$ docker run --rm -ti busybox ping -c1 docker.com
PING docker.com (23.185.0.4): 56 data bytes
64 bytes from 23.185.0.4: seq=0 ttl=62 time=6.564 ms

--- docker.com ping statistics ---
1 packets transmitted, 1 packets received, 0% packet loss
round-trip min/avg/max = 6.564/6.564/6.564 ms

```

User-defined networks

With the default configuration, containers attached to the default
bridge network have unrestricted network access to each other using
container IP addresses. They cannot refer to each other by name.

It can be useful to separate groups of containers that should have full
access to each other, but restricted access to containers in other groups.

You can create custom, user-defined networks, and connect groups of containers
to the same network. Once connected to a user-defined network, containers
can communicate with each other using container IP addresses or container names.

The following example creates a network using the bridge network driver and
runs a container in that network:

```
$ docker network create -d bridge my-net
$ docker run --network=my-net -it busybox

```

Drivers

Docker Engine has a number of network drivers, as well as the default "bridge".
On Linux, the following built-in network drivers are available:

DriverDescription

bridgeThe default network driver.

hostRemove network isolation between the container and the Docker host.

noneCompletely isolate a container from the host and other containers.

hostRemove network isolation between the container and the Docker host.

noneCompletely isolate a container from the host and other containers.

overlaySwarm Overlay networks connect multiple Docker daemons together.

ipvlanConnect containers to external VLANs.

macvlanContainers appear as devices on the host's network.

More information can be found in the network driver specific pages, including
their configuration options and details about their functionality.

Native Windows containers have a different set of drivers, see
Windows container network drivers.

Connecting to multiple networks

Connecting a container to a network can be compared to connecting an Ethernet
cable to a physical host. Just as a host can be connected to multiple Ethernet
networks, a container can be connected to multiple Docker networks.

For example, a frontend container may be connected to a bridge network
with external access, and a
--internal network
to communicate with containers running backend services that do not need
external network access.

A container may also be connected to different types of network. For example,
an ipvlan network to provide internet access, and a bridge network for
access to local services.

Containers can also share networking stacks, see Container networks.

When sending packets, if the destination is an address in a directly connected
network, packets are sent to that network. Otherwise, packets are sent to
a default gateway for routing to their destination. In the example above,
the ipvlan network's gateway must be the default gateway.
