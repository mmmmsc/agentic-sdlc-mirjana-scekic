# 7. Deployment View

## 7.1 Overview

The Mars Rover system is a single Python 3.12 command-line application that
runs locally on the operator's machine. There is no server, no network
interface, no container runtime, and no database. The entire system is one
process that starts, executes a command sequence, prints a result, and
exits.

## 7.2 Deployment Diagram

The diagram below shows the deployment structure of the system.

![Deployment Diagram](diagrams/deployment.svg)

## 7.3 Execution Environment

The application runs on any machine that has Python 3.12 installed. No
operating system is prescribed; Linux, macOS, and Windows are all
supported, as the application uses only the Python standard library and
makes no platform-specific calls.

| Property               | Value                                      |
|------------------------|--------------------------------------------|
| Supported platforms    | Linux, macOS, Windows                      |
| Required runtime       | Python 3.12 (CPython)                      |
| External dependencies  | None                                       |
| Network access         | Not required                               |
| Persistent storage     | Not required                               |

## 7.4 Python Runtime Requirements

The application depends only on the Python 3.12 standard library. No
third-party packages are installed and no virtual environment configuration
beyond a standard Python 3.12 installation is required (TC-3).

A virtual environment is recommended as an isolation practice but is not
architecturally mandatory. No package manager invocation is needed at
runtime.

## 7.5 Application Deployment and Execution

Deployment consists of copying the application source files to the target
machine. There is no build step, no compilation, and no installation
procedure beyond ensuring Python 3.12 is available on the system path.

The operator invokes the application from a shell, supplying the initial
rover position, orientation, command string, and grid parameters. The
exact input format is an implementation detail deferred to Chapter 5. The
application prints the result to stdout and exits.

```
python mars_rover.py <arguments>
```

Each invocation is independent. There is no daemon, no background process,
and no persistent application state between runs.

## 7.6 In-Memory State Management

All state — rover position, orientation, grid dimensions, and obstacle
positions — is created at the start of each run and held in memory for the
duration of that run. When the process exits, all state is discarded (TC-4).

There is no session state, no caching layer, and no shared memory between
invocations. Each run is fully isolated.

## 7.7 Infrastructure Dependencies

The Mars Rover system has no infrastructure dependencies. It requires no
database, no message broker, no external API, no file system writes, and
no network connectivity. The only resource it uses is the CPU and memory
of the local machine for the duration of a single process run.

| Infrastructure Component | Required |
|--------------------------|----------|
| Database                 | No       |
| Network / API            | No       |
| File system (writes)     | No       |
| Container runtime        | No       |
| Message broker           | No       |
| External services        | No       |
