# 8. Cross-cutting Concepts

## 8.1 Overview

This chapter describes the concepts that apply across all building blocks
of the Mars Rover system. Each concept is kept appropriate for a local,
single-process Python 3.12 CLI application that uses only the standard
library. No external frameworks, authentication mechanisms, or
infrastructure are introduced.

---

## 8.2 Input Validation

Input validation is the responsibility of the Command Processor. It is
performed on the full input before any domain object is constructed or any
command is executed. This prevents invalid data from reaching the Rover
Controller or the Mars Grid.

The Command Processor validates:

- **Starting position** — x and y must be non-negative integers within the
  declared grid dimensions, and the starting cell must not be occupied by
  an obstacle.
- **Starting orientation** — must be one of the four recognised values:
  N, E, S, W.
- **Command string** — every character must be one of the four recognised
  commands: F, B, L, R. An unrecognised character causes immediate
  rejection of the entire input.
- **Grid dimensions** — width and height must be positive integers.
- **Obstacle positions** — each obstacle coordinate must be a valid
  in-bounds position on the declared grid.

Validation errors are input errors. They indicate that the operator
supplied malformed or out-of-range data. They are distinct from obstacle
events, which are domain outcomes that occur during valid execution (see
section 8.3).

When validation fails, the Command Processor reports the error to the CLI,
which displays a descriptive message to the operator. The Rover Controller
and Mars Grid are never constructed or invoked.

---

## 8.3 Error Handling

The system distinguishes three categories of outcome that require distinct
handling:

### 8.3.1 Input Errors

Input errors arise before execution begins. They are detected by the
Command Processor during validation (section 8.2). The system responds by
reporting the nature of the error to the operator and stopping. No partial
execution occurs and no domain object is constructed or invoked.

### 8.3.2 Obstacle Outcomes

An obstacle outcome arises during valid execution when the Mars Grid
reports that the target cell is blocked. This is an expected execution
result, not an error: the input was valid and the system behaved correctly
by halting before the blocked cell.

The Rover Controller returns this outcome as a regular result: the last
valid position and orientation, together with the position of the blocking
obstacle. The Command Processor receives this result and forwards it to
the CLI, which presents it to the operator. No exception-based signaling
is used for obstacle outcomes.

### 8.3.3 Unexpected Runtime Errors

Unexpected errors (for example, a programming defect or an unhandled
edge case) are not suppressed. They propagate as standard Python
exceptions. For a local CLI kata application, the default Python traceback
is an acceptable diagnostic output. No custom exception hierarchy or
top-level error handler is required.

---

## 8.4 Logging and Diagnostic Output

The Mars Rover system has no logging infrastructure. It is a single-run
local application with two output channels: stdout for normal results and
stderr for errors and diagnostics.

Normal output — the final rover position, orientation, and obstacle status
— is written to stdout by the CLI.

Error output — validation error messages — is written to stderr by the
CLI, following standard UNIX convention for separating program output from
error messages.

No log files, logging frameworks, or structured logging are required. If
diagnostic output is needed during development, Python's built-in `print`
to stderr or the standard library `logging` module at DEBUG level is
sufficient and consistent with TC-3.

---

## 8.5 Security Considerations

The Mars Rover system is a local CLI application with no network interface,
no authentication surface, no persistent storage, and no multi-user access.
Its attack surface is limited to the command-line arguments and stdin
provided by the operator on a local machine.

The applicable consideration is input validation: all operator-supplied
values are validated by the Command Processor before use (section 8.2).
This prevents malformed input from causing undefined behaviour in the
domain components.

No authentication, authorisation, encryption, secrets management, or
network security controls are required or appropriate for this system.

---

## 8.6 Testability

Testability is the second-highest quality goal of the system (Chapter 1,
QG-2). The architecture supports it through three structural decisions.

**Separation of the CLI from the domain.** The CLI contains no domain
logic and can be tested independently of the Command Processor, Rover
Controller, and Mars Grid. The domain components can be exercised directly
in unit tests without subprocess interaction.

**Pure domain objects.** The Rover Controller modifies its own internal
rover state (position and orientation) in response to commands, but has
no external I/O side effects and no global state. The Mars Grid is a
read-only domain object: it is initialised once and remains unchanged
throughout execution. Both components accept plain Python values and can
be constructed directly in test code with any combination of inputs,
including boundary and obstacle scenarios.

**Single responsibility per component.** Each component has one clearly
defined responsibility and a narrow interface. Tests for the Command
Processor cover parsing, validation, component initialisation, and
execution orchestration. Tests for the Rover Controller cover movement
rules and halt behaviour only. Tests for the Mars Grid cover wrapping and
obstacle queries only.

All tests can be written using the Python standard library `unittest`
module or any compatible test runner, consistent with TC-3.

---

## 8.7 Coding Conventions

All source code follows PEP 8 style conventions (CV-1). The key points
relevant to this system are:

- **Naming** — classes use `UpperCamelCase`; functions, methods, and
  variables use `snake_case`; constants use `UPPER_SNAKE_CASE`.
- **Module structure** — each component (CLI, Command Processor, Rover
  Controller, Mars Grid) is implemented in a dedicated module, reflecting
  the single-responsibility principle (CV-2).
- **Type annotations** — standard library type hints are used to document
  function signatures and make component interfaces explicit.
- **Docstrings** — public functions and classes carry a one-line docstring
  describing their purpose.
- **No magic values** — directions, commands, and other fixed domain values
  are defined as named constants or enumerations, not as inline strings or
  integers.

---

## 8.8 State Management and Separation of Responsibilities

All state is in-memory and scoped to a single run (TC-4). No state
persists between invocations.

The distribution of state across components is defined in Chapter 5 and
summarised here:

| Component          | State it owns                                      |
|--------------------|----------------------------------------------------|
| Mars Grid          | Grid dimensions and obstacle positions.            |
| Rover Controller   | Current rover position and orientation.            |
| Command Processor  | None. It is stateless; it orchestrates the run.    |
| CLI                | None. It is a pure input/output layer.             |

Each component is the sole owner of its state. No other component reads or
modifies it directly. The Rover Controller queries the Mars Grid through
its defined interface and never inspects the grid's internal data
structures. The Mars Grid has no reference to the rover's state. This
ownership model is the runtime enforcement of the low-coupling principle
stated in the architectural approach (Chapter 4).
