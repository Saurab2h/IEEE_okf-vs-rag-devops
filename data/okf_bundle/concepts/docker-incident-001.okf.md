---
okf_version: '0.1'
concept_id: docker-incident-001
title: Docker Container Logs
domain: docker
aliases:
- docker-incident-001
- docker container logs
related_concepts: []
source_chunks:
- docker-incident-001_c0000
- docker-incident-001_c0001
- docker-incident-001_c0002
- docker-incident-001_c0003
- docker-incident-001_c0004
last_compiled: '2026-11-23T14:09:05.270378+00:00'
---

## Overview
Docker Container Logs operational reference and configuration parameters.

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

DescriptionFetch the logs of a container

Usagedocker container logs [OPTIONS] CONTAINER

Aliases

An alias is a short or memorable alternative for a longer command.

docker logs

Description

The docker logs command batch-retrieves logs present at the time of execution.

For more information about selecting and configuring logging drivers, refer to
Configure logging drivers.

Options

For more information about selecting and configuring logging drivers, refer to
Configure logging drivers.

Options

OptionDefaultDescription

--detailsShow extra details provided to logs

-f, --followFollow log output

--sinceShow logs since timestamp (e.g. 2013-01-02T13:23:37Z) or relative (e.g. 42m for 42 minutes)

-n, --tailallNumber of lines to show from the end of the logs

-t, --timestampsShow timestamps

--untilAPI 1.35+
Show logs before a timestamp (e.g. 2013-01-02T13:23:37Z) or relative (e.g. 42m for 42 minutes)

Examples

Stream log output (-f, --follow)

The docker logs --follow command will continue streaming the new output from
the container's STDOUT and STDERR.

Retrieve the last logs (-n, --tail)

Passing a negative number or a non-integer to --tail is invalid and the
value is set to all in that case.

Retrieve logs with timestamps (-t, --timestamps)

Retrieve logs with timestamps (-t, --timestamps)

The docker logs --timestamps command will add an RFC3339Nano timestamp
, for example 2014-09-16T06:17:46.000000000Z, to each
log entry. To ensure that the timestamps are aligned the
nano-second part of the timestamp will be padded with zero when necessary.

Retrieve logs with additional attributes (--details)

The docker logs --details command will add on extra attributes, such as
environment variables and labels, provided to --log-opt when creating the
container.

Retrieve logs generated since a specific point in time (--since)

Retrieve logs generated since a specific point in time (--since)

The --since option shows only the container logs generated after
a given date. You can specify the date as an RFC 3339 date, a UNIX
timestamp, or a Go duration string (e.g. 1m30s, 3h). Besides RFC3339 date
format you may also use RFC3339Nano, 2006-01-02T15:04:05,
2006-01-02T15:04:05.999999999, 2006-01-02T07:00, and 2006-01-02. The local
timezone on the client will be used if you do not provide either a Z or a
+-00:00 timezone offset at the end of the timestamp. When providing Unix
timestamps enter seconds[.nanoseconds], where seconds is the number of seconds
that have elapsed since January 1, 1970 (midnight UTC/GMT), not counting leap
seconds (aka Unix epoch or Unix time), and the optional .nanoseconds field is a
fraction of a second no more than nine digits long. You can combine the
--since option with either or both of the --follow or --tail options.

Retrieve logs until a specific point in time (--until)

Retrieve logs until a specific point in time (--until)

In order to retrieve logs before a specific point in time, run:

```
$ docker run --name test -d busybox sh -c "while true; do $(echo date); sleep 1; done"
$ date
Tue 14 Nov 2017 16:40:00 CET
$ docker logs -f --until=2s test
Tue 14 Nov 2017 16:40:00 CET
Tue 14 Nov 2017 16:40:01 CET
Tue 14 Nov 2017 16:40:02 CET

```

Ask a question about Docker

Ask Docker
