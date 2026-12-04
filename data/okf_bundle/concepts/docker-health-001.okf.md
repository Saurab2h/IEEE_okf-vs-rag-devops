---
okf_version: '0.1'
concept_id: docker-health-001
title: Docker HEALTHCHECK Instruction
domain: docker
aliases:
- docker-health-001
- docker healthcheck instruction
related_concepts: []
source_chunks:
- docker-health-001_c0000
- docker-health-001_c0001
- docker-health-001_c0002
- docker-health-001_c0003
- docker-health-001_c0004
- docker-health-001_c0005
- docker-health-001_c0006
- docker-health-001_c0007
- docker-health-001_c0008
- docker-health-001_c0009
- docker-health-001_c0010
- docker-health-001_c0011
- docker-health-001_c0012
- docker-health-001_c0013
- docker-health-001_c0014
- docker-health-001_c0015
- docker-health-001_c0016
- docker-health-001_c0017
- docker-health-001_c0018
- docker-health-001_c0019
- docker-health-001_c0020
- docker-health-001_c0021
- docker-health-001_c0022
- docker-health-001_c0023
- docker-health-001_c0024
- docker-health-001_c0025
- docker-health-001_c0026
- docker-health-001_c0027
- docker-health-001_c0028
- docker-health-001_c0029
- docker-health-001_c0030
- docker-health-001_c0031
- docker-health-001_c0032
- docker-health-001_c0033
- docker-health-001_c0034
- docker-health-001_c0035
- docker-health-001_c0036
- docker-health-001_c0037
- docker-health-001_c0038
- docker-health-001_c0039
- docker-health-001_c0040
- docker-health-001_c0041
- docker-health-001_c0042
- docker-health-001_c0043
- docker-health-001_c0044
- docker-health-001_c0045
- docker-health-001_c0046
- docker-health-001_c0047
- docker-health-001_c0048
- docker-health-001_c0049
- docker-health-001_c0050
- docker-health-001_c0051
- docker-health-001_c0052
- docker-health-001_c0053
- docker-health-001_c0054
- docker-health-001_c0055
- docker-health-001_c0056
- docker-health-001_c0057
- docker-health-001_c0058
- docker-health-001_c0059
- docker-health-001_c0060
- docker-health-001_c0061
- docker-health-001_c0062
- docker-health-001_c0063
- docker-health-001_c0064
- docker-health-001_c0065
- docker-health-001_c0066
- docker-health-001_c0067
- docker-health-001_c0068
- docker-health-001_c0069
- docker-health-001_c0070
- docker-health-001_c0071
- docker-health-001_c0072
- docker-health-001_c0073
- docker-health-001_c0074
- docker-health-001_c0075
- docker-health-001_c0076
- docker-health-001_c0077
- docker-health-001_c0078
- docker-health-001_c0079
- docker-health-001_c0080
- docker-health-001_c0081
- docker-health-001_c0082
- docker-health-001_c0083
- docker-health-001_c0084
- docker-health-001_c0085
- docker-health-001_c0086
- docker-health-001_c0087
- docker-health-001_c0088
- docker-health-001_c0089
- docker-health-001_c0090
- docker-health-001_c0091
- docker-health-001_c0092
- docker-health-001_c0093
- docker-health-001_c0094
- docker-health-001_c0095
- docker-health-001_c0096
- docker-health-001_c0097
- docker-health-001_c0098
- docker-health-001_c0099
- docker-health-001_c0100
- docker-health-001_c0101
- docker-health-001_c0102
- docker-health-001_c0103
- docker-health-001_c0104
- docker-health-001_c0105
- docker-health-001_c0106
- docker-health-001_c0107
- docker-health-001_c0108
- docker-health-001_c0109
- docker-health-001_c0110
- docker-health-001_c0111
- docker-health-001_c0112
- docker-health-001_c0113
- docker-health-001_c0114
- docker-health-001_c0115
- docker-health-001_c0116
- docker-health-001_c0117
- docker-health-001_c0118
- docker-health-001_c0119
- docker-health-001_c0120
- docker-health-001_c0121
- docker-health-001_c0122
- docker-health-001_c0123
- docker-health-001_c0124
- docker-health-001_c0125
- docker-health-001_c0126
- docker-health-001_c0127
- docker-health-001_c0128
- docker-health-001_c0129
- docker-health-001_c0130
- docker-health-001_c0131
last_compiled: '2026-11-23T14:09:05.268187+00:00'
---

## Overview
Docker HEALTHCHECK Instruction operational reference and configuration parameters.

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

Docker can build images automatically by reading the instructions from a
Dockerfile. A Dockerfile is a text document that contains all the commands a
user could call on the command line to assemble an image. This page describes
the commands you can use in a Dockerfile.

Overview

The Dockerfile supports the following instructions:

InstructionDescription

ADDAdd local or remote files and directories.

ARGUse build-time variables.

InstructionDescription

ADDAdd local or remote files and directories.

ARGUse build-time variables.

CMDSpecify default commands.

COPYCopy files and directories.

ENTRYPOINTSpecify default executable.

ENVSet environment variables.

EXPOSEDescribe which ports your application is listening on.

FROMCreate a new build stage from a base image.

HEALTHCHECKCheck a container's health on startup.

LABELAdd metadata to an image.

MAINTAINERSpecify the author of an image.

ONBUILDSpecify instructions for when the image is used in a build.

RUNExecute build commands.

SHELLSet the default shell of an image.

STOPSIGNALSpecify the system call signal for exiting a container.

USERSet user and group ID.

VOLUMECreate volume mounts.

WORKDIRChange working directory.

Format

Here is the format of the Dockerfile:

```
# Comment
INSTRUCTION arguments
```

The instruction is not case-sensitive. However, convention is for them to
be UPPERCASE to distinguish them from arguments more easily.

The instruction is not case-sensitive. However, convention is for them to
be UPPERCASE to distinguish them from arguments more easily.

Docker runs instructions in a Dockerfile in order. A Dockerfile must
begin with a FROM instruction. This may be after parser
directives, comments, and globally scoped
ARGs. The FROM instruction specifies the base
image from which you are
building. FROM may only be preceded by one or more ARG instructions, which
declare arguments that are used in FROM lines in the Dockerfile.

BuildKit treats lines that begin with # as a comment, unless the line is
a valid parser directive. A # marker anywhere
else in a line is treated as an argument. This allows statements like:

```
# Comment
RUN echo 'we are running some # of cool things'
```

Comment lines are removed before the Dockerfile instructions are executed.
The comment in the following example is removed before the shell executes
the echo command.

```
RUN echo hello \
# comment
world
```

```
RUN echo hello \
# comment
world
```

The following examples is equivalent.

```
RUN echo hello \
world
```

Comments don't support line continuation characters.

Note

Note on whitespace

For backward compatibility, leading whitespace before comments (#) and
instructions (such as RUN) are ignored, but discouraged. Leading whitespace
is not preserved in these cases, and the following examples are therefore
equivalent:

```
        # this is a comment-line
    RUN echo hello
RUN echo world
```

```
# this is a comment-line
RUN echo hello
RUN echo world
```

Whitespace in instruction arguments, however, isn't ignored.
The following example prints hello world
with leading whitespace as specified:

```
RUN echo "\
     hello\
     world"
```

Parser directives

```
RUN echo "\
     hello\
     world"
```

Parser directives

Parser directives are optional, and affect the way in which subsequent lines
in a Dockerfile are handled. Parser directives don't add layers to the build,
and don't show up as build steps. Parser directives are written as a
special type of comment in the form # directive=value. A single directive
may only be used once.

The following parser directives are supported:

syntax

escape

check (since Dockerfile v1.8.0)

Once a comment, empty line or builder instruction has been processed, BuildKit
no longer looks for parser directives. Instead it treats anything formatted
as a parser directive as a comment and doesn't attempt to validate if it might
be a parser directive. Therefore, all parser directives must be at the
top of a Dockerfile.

Parser directive keys, such as syntax or check, aren't case-sensitive, but
they're lowercase by convention. Values for a directive are case-sensitive and
must be written in the appropriate case for the directive. For example,
#check=skip=jsonargsrecommended is invalid because the check name must use
Pascal case, not lowercase. It's also conventional to include a blank line
following any parser directives. Line continuation characters aren't supported
in parser directives.

Due to these rules, the following examples are all invalid:

Invalid due to line continuation:

```
# direc \
tive=value
```

Invalid due to appearing twice:

```
# directive=value1
# directive=value2

FROM ImageName
```

Treated as a comment because it appears after a builder instruction:

```
FROM ImageName
# directive=value
```

Treated as a comment because it appears after a comment that isn't a parser
directive:

```
# About my dockerfile
# directive=value
FROM ImageName
```
