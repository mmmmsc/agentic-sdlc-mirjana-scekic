# 3. System Scope and Context

## 3.1 System Scope

The Mars Rover system accepts a sequence of movement commands from a rover
operator and executes them against an in-memory grid. It is responsible for
maintaining rover state, enforcing grid boundary rules, detecting obstacles,
and reporting results. Everything outside the CLI interaction boundary —
such as persistent storage, networking, or external services — is out of
scope.

## 3.2 Context Diagram

The diagram below shows the Mars Rover system and its single external actor,
the Rover Operator.

![C4 System Context](diagrams/c4-context.svg)

```plantuml
@startuml c4-context

!include https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master/C4_Context.puml

title System Context Diagram - Mars Rover

Person(operator, "Rover Operator", "Controls the rover by issuing commands.")

System(rover, "Mars Rover System", "Processes commands, navigates the Mars grid, detects obstacles, and reports execution results.")

Rel(operator, rover, "Sends movement commands")
Rel(rover, operator, "Returns position, direction, and execution results")

@enduml
```

## 3.3 External Interfaces

| Actor          | Direction | Description                                                        |
|----------------|-----------|--------------------------------------------------------------------|
| Rover Operator | Inbound   | Provides an initial position, orientation, and command sequence via the CLI. |
| Rover Operator | Outbound  | Receives the rover's final position, orientation, and obstacle status via the CLI. |

## 3.4 Out of Scope

The following are explicitly outside the system boundary:

- Persistent storage of rover state or mission history.
- Network communication or remote control interfaces.
- Graphical or web-based user interfaces.
- Multiple simultaneous rovers.
- Real-time telemetry or sensor input.
