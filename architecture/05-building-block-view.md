# 5. Building Block View

## 5.1 Overview

The Mars Rover system is a single Python application. At the container
level it is one deployable unit. Internally it is structured as three core
domain components and a CLI interface layer. All dependencies are
unidirectional: no component references its caller. The CLI depends on the
Command Processor. The Command Processor depends on both the Rover
Controller and the Mars Grid (it initialises the grid and passes it to the
controller). The Rover Controller depends on the Mars Grid. The Mars Grid
has no outbound dependencies.

## 5.2 Container View

The diagram below shows the single container that makes up the system.

![C4 Container Diagram](diagrams/c4-container.svg)

The Mars Rover Application is a Python 3.12 command-line program. It has
no external service dependencies, no network interfaces, and no persistent
storage. All state is held in memory for the duration of a single run.

## 5.3 Component View

The diagram below shows the four building blocks inside the application.

![C4 Component Diagram](diagrams/c4-component-rover.svg)

## 5.4 Component Descriptions

### 5.4.1 CLI (Interface Layer)

**Responsibility**
Translate between the operator and the domain. Read the initial position,
orientation, command string, grid dimensions, and obstacle positions from
the operator (via stdin or CLI arguments), invoke the Command Processor,
and write the final position, orientation, and obstacle status to stdout.

**Interface**
- Entry point: the main script invoked from the shell.
- Input: initial position, orientation, command string, grid dimensions,
  and obstacle positions (format determined at implementation time).
- Output: a formatted result string printed to stdout.

**Dependencies**
- Command Processor (outbound call).

**Constraints**
- Must contain no domain logic.
- Must not reference the Rover Controller or Mars Grid directly.

---

### 5.4.2 Command Processor

**Responsibility**
Parse and validate the raw input into a sequence of discrete Command
values. Initialise the Mars Grid with the declared dimensions and obstacle
positions. Initialise the Rover Controller with the starting position and
orientation. Drive execution by passing the validated command sequence to
the Rover Controller. Return the execution result to the CLI.

**Interface**
- Accepts: raw position string, raw orientation string, raw command string,
  grid dimensions, and obstacle positions.
- Returns: final position, final orientation, and obstacle status.

**Dependencies**
- Rover Controller (delegates command execution).
- Mars Grid (passes a configured instance to the Rover Controller).

**Constraints**
- Rejects invalid commands before execution begins.
- Must not contain movement rules or grid logic.

---

### 5.4.3 Rover Controller

**Responsibility**
Maintain the rover's current position and orientation. Apply the movement
rules for each command: F moves one step forward along the current
orientation, B moves one step backward, L rotates 90 degrees left, R
rotates 90 degrees right. The Rover Controller calculates the target
position based on the current position, orientation, and command. It then
passes that target position to the Mars Grid to resolve boundary wrapping
and verify the cell is not blocked. When a move is blocked, it halts the
sequence and preserves the last valid state.

**Interface**
- Accepts: a starting Position, a starting Direction, a Mars Grid instance,
  and a sequence of Commands.
- Returns: final Position, final Direction, and an indication of whether
  execution was halted by an obstacle (including the obstacle's Position).

**Dependencies**
- Mars Grid (queries boundary wrapping and obstacle detection).

**Constraints**
- Must not parse input or format output.
- Movement rules must not be duplicated in any other component.
- Must leave Mars Grid state unchanged.

---

### 5.4.4 Mars Grid

**Responsibility**
Represent the terrain: grid dimensions and the set of obstacle positions.
Given a target position calculated by the Rover Controller, resolve the
wrapped coordinate using modular arithmetic and answer whether that
coordinate is occupied by an obstacle. The Mars Grid does not calculate
movement and has no knowledge of rover orientation.

**Interface**
- Accepts: grid width, grid height, and a collection of obstacle Positions
  (provided at construction).
- Exposes: a coordinate-wrapping query accepting a Position, and an
  obstacle-check query accepting a Position.

**Dependencies**
- None. Mars Grid is a pure domain object with no outbound calls.

**Constraints**
- Must have no knowledge of the rover's state.
- Must not trigger side effects.

## 5.5 Interface Summary

| From               | To                  | What is passed                                              |
|--------------------|---------------------|-------------------------------------------------------------|
| CLI                | Command Processor   | Raw position, orientation, command string, grid parameters  |
| Command Processor  | Mars Grid           | Grid dimensions and obstacle positions (initialisation)     |
| Command Processor  | Rover Controller    | Validated command sequence, starting state, Mars Grid       |
| Rover Controller   | Mars Grid           | Calculated target position (wrap query and obstacle check)  |
| Command Processor  | CLI                 | Final position, orientation, obstacle status                |

## 5.6 Domain Concepts

The following concepts are defined in the domain model (see section 4.5)
and used across components.

| Concept         | Description                                                           |
|-----------------|-----------------------------------------------------------------------|
| Position        | An `(x, y)` coordinate pair on the grid.                             |
| Direction       | One of four cardinal orientations: N, E, S, W.                       |
| Command         | One of four instructions: F (forward), B (backward), L (left), R (right). |
| Rover           | Holds a Position and a Direction; transitions state in response to Commands. |
| Grid            | Dimensions `(width, height)` and a set of obstacle Positions.         |
| ObstacleResult  | The last valid rover state and the Position of the blocking obstacle. |
