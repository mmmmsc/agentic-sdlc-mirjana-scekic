# 10. Quality Requirements

## 10.1 Overview

This chapter elaborates the four quality goals established in Chapter 1
into concrete quality scenarios and verifiable criteria. The goals are
listed in descending order of priority.

| Priority | Quality Goal    |
|----------|-----------------|
| 1        | Correctness     |
| 2        | Testability     |
| 3        | Maintainability |
| 4        | Simplicity      |

---

## 10.2 Quality Tree

The quality tree organises each goal into the subcategories that are
relevant to the Mars Rover kata.

```
Mars Rover Quality
│
├── Correctness
│   ├── Command execution (F, B, L, R produce correct state transitions)
│   ├── Input validation (malformed or out-of-range input rejected before execution)
│   ├── Boundary wrapping (toroidal grid, both axes, both directions)
│   ├── Obstacle detection (halt before blocked cell, preserve last valid state)
│   └── Obstacle reporting (final position, orientation, and obstacle position returned)
│
├── Testability
│   ├── Component isolation (each component testable without the others)
│   ├── No I/O dependency in domain tests (no subprocess, no stdin/stdout)
│   └── Readable test inputs (plain Python values, no test infrastructure required)
│
├── Maintainability
│   ├── Single responsibility (one concern per component)
│   ├── Explicit interfaces (narrow, documented component boundaries)
│   └── Localised change impact (adding a command affects only Command Processor and Rover Controller)
│
└── Simplicity
    ├── Minimal component count (three core components plus CLI layer)
    ├── No unnecessary dependencies (Python standard library only)
    └── No unnecessary abstraction (design matches kata scope)
```

---

## 10.3 Quality Scenarios

### Correctness

---

**QS-01 — Forward movement**

| Field             | Description                                                        |
|-------------------|--------------------------------------------------------------------|
| Quality attribute | Correctness                                                        |
| Stimulus          | The operator issues command `F` to a rover at (0,0) facing N.     |
| Environment       | 10×10 grid, no obstacles, normal execution.                        |
| Response          | The Rover Controller advances the rover one step north.           |
| Response measure  | The rover's position is (0,1) and its orientation remains N.      |

---

**QS-02 — Rotation**

| Field             | Description                                                        |
|-------------------|--------------------------------------------------------------------|
| Quality attribute | Correctness                                                        |
| Stimulus          | The operator issues command `R` to a rover at (0,0) facing N.     |
| Environment       | Any valid grid, normal execution.                                  |
| Response          | The Rover Controller rotates the rover 90 degrees clockwise.      |
| Response measure  | The rover's orientation is E; its position is unchanged at (0,0). |

---

**QS-03 — Boundary wrapping (south edge)**

| Field             | Description                                                              |
|-------------------|--------------------------------------------------------------------------|
| Quality attribute | Correctness                                                              |
| Stimulus          | The operator issues command `F` to a rover at (0,0) facing S.           |
| Environment       | 5×5 grid, no obstacles, normal execution.                                |
| Response          | The Mars Grid wraps the raw target (0,−1) to (0,4); the move commits.   |
| Response measure  | The rover's position is (0,4) and its orientation remains S.            |

---

**QS-04 — Obstacle detection**

| Field             | Description                                                                      |
|-------------------|----------------------------------------------------------------------------------|
| Quality attribute | Correctness                                                                      |
| Stimulus          | The operator issues command string `FFF` to a rover at (0,0) facing N.          |
| Environment       | 10×10 grid, obstacle at (0,2), normal execution.                                 |
| Response          | The Rover Controller executes the first F successfully, then halts on the second F when the Mars Grid reports (0,2) is blocked. The third F is never attempted. |
| Response measure  | The result carries position (0,1), orientation N, and obstacle position (0,2).  |

---

**QS-05 — Full command sequence**

| Field             | Description                                                                 |
|-------------------|-----------------------------------------------------------------------------|
| Quality attribute | Correctness                                                                 |
| Stimulus          | The operator issues command string `FFRFF` to a rover at (0,0) facing N.   |
| Environment       | 10×10 grid, no obstacles, normal execution.                                 |
| Response          | The Rover Controller executes all five commands without halting.            |
| Response measure  | The result carries position (2,2), orientation E, and no obstacle.         |

---

### Testability

---

**QS-06 — Mars Grid tested in isolation**

| Field             | Description                                                                       |
|-------------------|-----------------------------------------------------------------------------------|
| Quality attribute | Testability                                                                       |
| Stimulus          | A developer writes a unit test for boundary wrapping on a 5×5 grid.              |
| Environment       | Test suite, no CLI, no Rover Controller, no Command Processor involved.           |
| Response          | The Mars Grid is constructed directly with width, height, and obstacle positions. |
| Response measure  | The test passes without subprocess interaction or I/O setup; no test doubles needed.      |

---

**QS-07 — Rover Controller tested in isolation**

| Field             | Description                                                                                    |
|-------------------|------------------------------------------------------------------------------------------------|
| Quality attribute | Testability                                                                                    |
| Stimulus          | A developer writes a unit test for obstacle halting behaviour.                                 |
| Environment       | Test suite, no CLI, no Command Processor involved.                                             |
| Response          | The Rover Controller is constructed with a starting state and a Mars Grid instance. Commands are passed directly. |
| Response measure  | The returned result carries the expected last valid state and obstacle position; no subprocess or I/O setup required. |

---

**QS-08 — Command Processor tested in isolation**

| Field             | Description                                                                               |
|-------------------|-------------------------------------------------------------------------------------------|
| Quality attribute | Testability                                                                               |
| Stimulus          | A developer writes a unit test for rejection of an invalid command string.                |
| Environment       | Test suite, no CLI involved.                                                              |
| Response          | The Command Processor is called directly with the invalid input.                          |
| Response measure  | The Command Processor returns a validation error; Rover Controller and Mars Grid are never constructed. |

---

### Maintainability

---

**QS-09 — Adding a new command type**

| Field             | Description                                                                               |
|-------------------|-------------------------------------------------------------------------------------------|
| Quality attribute | Maintainability                                                                           |
| Stimulus          | A developer adds a new movement command to the system.                                    |
| Environment       | Normal development, existing test suite.                                                  |
| Response          | The developer modifies the Command Processor (to recognise the new character) and the Rover Controller (to execute the new movement). |
| Response measure  | The Mars Grid and CLI require no changes; existing tests for unrelated commands continue to pass. |

---

**QS-10 — Locating grid wrapping logic**

| Field             | Description                                                                      |
|-------------------|----------------------------------------------------------------------------------|
| Quality attribute | Maintainability                                                                  |
| Stimulus          | A developer needs to change the boundary wrapping behaviour.                     |
| Environment       | Normal development.                                                              |
| Response          | The developer locates the wrapping logic exclusively in the Mars Grid component. |
| Response measure  | No other component contains wrapping logic; the change is confined to one module. |

---

### Simplicity

---

**QS-11 — No third-party runtime dependency**

| Field             | Description                                                                      |
|-------------------|----------------------------------------------------------------------------------|
| Quality attribute | Simplicity                                                                       |
| Stimulus          | A developer checks out the repository and runs the application.                  |
| Environment       | Machine with Python 3.12 installed, no additional runtime packages installed.    |
| Response          | The application runs without installing any third-party packages.                |
| Response measure  | No `pip install` step is required; the application starts and produces correct output. |

---

**QS-12 — Minimal component count**

| Field             | Description                                                                               |
|-------------------|-------------------------------------------------------------------------------------------|
| Quality attribute | Simplicity                                                                               |
| Stimulus          | A developer reviews the architecture to understand the system structure.                  |
| Environment       | Architecture documentation and source code.                                               |
| Response          | The developer identifies three core domain components and one CLI interface layer.        |
| Response measure  | No component exists whose responsibility overlaps with another or cannot be justified by a kata requirement. |

---

## 10.4 Quality Criteria Summary

The following criteria must be satisfied by a correct implementation.

### Correctness

- Each of the four commands (F, B, L, R) produces the correct state
  transition for every valid starting position and orientation.
- Unrecognised commands and out-of-range input values are rejected by the
  Command Processor before execution begins; no partial execution occurs.
- The starting position is validated as not occupied by an obstacle before
  execution begins.
- Moving beyond any grid edge wraps to the opposite edge using modular
  arithmetic, in both axes and both directions.
- When a move is blocked by an obstacle, the rover halts before the
  blocked cell, preserves its last valid position and orientation, and
  the result includes the obstacle's position.
- When no obstacle is encountered, the result includes the final position,
  final orientation, and an indication that no obstacle was encountered.

### Testability

- The Mars Grid, Rover Controller, and Command Processor can each be
  exercised by unit tests that construct the component directly with plain
  Python values.
- No unit test for a domain component requires starting a subprocess,
  reading from stdin, or writing to stdout.
- Domain components must be independently testable. Tests may use the
  Python standard library or compatible development-time test runners.
  The application itself must not require third-party runtime dependencies.

### Maintainability

- Each component has one named responsibility and one dedicated module.
- No component contains logic that belongs to another component's
  responsibility as defined in Chapters 5 and 9.
- Component interfaces are documented with type annotations and docstrings.

### Simplicity

- The application uses only the Python 3.12 standard library as runtime
  dependencies; no third-party packages are required to run the application.
- No component is introduced that cannot be justified by a requirement in
  Chapter 1 or a constraint in Chapter 2.
- The implementation is organised around the three core domain components
  and the CLI interface layer defined in Chapter 5. Supporting modules
  (for example, shared domain types) are permitted where they reduce
  duplication or improve clarity, but must not introduce responsibilities
  that belong to an existing component.
