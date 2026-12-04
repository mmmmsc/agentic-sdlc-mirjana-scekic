# 4. Solution Strategy

## 4.1 Overview

The Mars Rover system is built as a **modular monolith** running from a
command-line interface. All execution is in-process and stateless between
runs. The strategy is shaped by four quality goals — correctness,
testability, maintainability, and simplicity — and by the constraint that
only the Python 3.12 standard library may be used.

## 4.2 Architectural Approach

| Goal              | Strategy                                                                                        |
|-------------------|-------------------------------------------------------------------------------------------------|
| Correctness       | Centralise movement rules in the Rover Controller and boundary wrapping and obstacle queries in the Mars Grid, keeping both free of I/O side effects so behavior is fully determined by inputs. |
| Testability       | Separate the domain model from the CLI so each component can be exercised by unit tests without subprocess interaction. |
| Maintainability   | Assign one responsibility per component and define explicit interfaces between them, so a change in one component does not ripple into others. |
| Simplicity        | Use only Python built-ins and the standard library; keep the component count minimal.           |

## 4.3 Decomposition into Components

The system is divided into three core components and a CLI interface layer,
as established in ADR-001.

```
CLI  →  Command Processor  →  Rover Controller  →  Mars Grid
```

**Mars Grid**
Owns the terrain: grid dimensions and obstacle positions. Exposes a query
interface that answers whether a given cell is blocked and resolves
wrap-around coordinates. It has no knowledge of the rover.

**Rover Controller**
Owns rover state: current position and orientation, and applies movement
rules to transition that state in response to each command. Before
committing a move, it queries the Mars Grid to check for obstacles and
resolve boundary wrapping. When a move is blocked, it halts the sequence
and preserves the last valid state.

**Command Processor**
Parses a raw command string into a validated sequence of discrete commands
and delegates execution to the Rover Controller. It is the entry point for
the domain logic and the only part of the domain the CLI interface calls.

**CLI (interface layer)**
Reads operator input, invokes the Command Processor, and formats the
result for display. It contains no domain logic and is not counted as a
core domain component.

## 4.4 Key Technology Decisions

| Decision                        | Choice                          | Rationale                                                        |
|---------------------------------|---------------------------------|------------------------------------------------------------------|
| Implementation language         | Python 3.12                     | Readable, concise, and matches the kata's intended scope.        |
| Application structure           | Modular monolith                | Sufficient for a single-process kata; avoids network complexity. |
| State management                | In-memory, per-run              | No persistence requirement; keeps the design simple.            |
| Dependency policy               | Python standard library only    | Reduces setup overhead and third-party risk.                     |
| User interface                  | CLI (`argparse` or `sys.stdin`) | Satisfies FR-7 without introducing a web or GUI layer.           |
| Obstacle handling               | Halt before blocked cell; report position and obstacle status | Satisfies FR-5 and FR-6; the specific signaling mechanism is deferred to the building block design. |

## 4.5 Domain Model

The core domain concepts and their relationships are:

- **Position** — an `(x, y)` coordinate pair on the grid.
- **Direction** — one of the four cardinal orientations: N, E, S, W.
- **Command** — one of four discrete instructions: F (forward), B (backward), L (rotate left), R (rotate right).
- **Rover** — holds a Position and a Direction; transitions state in response to Commands.
- **Grid** — holds dimensions `(width, height)` and a set of obstacle Positions; enforces wrapping and blocks movement.
- **ObstacleResult** — carries the rover's last valid state and the position of the blocking obstacle; the specific mechanism for surfacing this to the caller is a building block decision.

The domain model contains no I/O, no formatting, and no parsing logic. This
boundary ensures that correctness can be verified entirely through unit
tests that construct objects directly.

## 4.6 Mapping to Quality Goals

| Quality Goal    | Architectural Decision                                                                                         |
|-----------------|----------------------------------------------------------------------------------------------------------------|
| Correctness     | Movement rules are centralised in the Rover Controller; boundary wrapping and obstacle queries belong to the Mars Grid. Neither can be bypassed by the CLI layer. |
| Testability     | The domain model and each component accept plain Python values and have no hidden dependencies on global state. |
| Maintainability | Adding a new command type requires changing only the Command Processor and Rover Controller, not the CLI.      |
| Simplicity      | Three core components plus a CLI interface layer, no frameworks, no persistence layer, no concurrency.         |
