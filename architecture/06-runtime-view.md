# 6. Runtime View

## 6.1 Overview

This chapter describes how the building blocks interact at runtime for the
key scenarios of the Mars Rover system. Each scenario is illustrated by a
PlantUML sequence diagram showing the message flow between the Rover
Operator, CLI, Command Processor, Rover Controller, and Mars Grid.

The runtime structure is consistent with the component responsibilities
defined in Chapter 5:

- The CLI passes raw operator input to the Command Processor and returns
  the formatted result.
- The Command Processor validates the input, initialises the Mars Grid and
  Rover Controller, and drives execution.
- The Rover Controller calculates the target position for each move and
  delegates boundary wrapping and obstacle checking to the Mars Grid.
- The Mars Grid only resolves wrapped coordinates and answers obstacle
  queries; it does not calculate movement.

---

## 6.2 Scenario 1: Successful Command Sequence Execution

The operator provides a valid starting position, orientation, command
string, and grid parameters. All commands are valid and no obstacle is
encountered. The rover executes the full sequence and returns its final
position and orientation.

**Example:** starting at (0,0) facing N, command string `FFRFF` on a
10×10 grid with no obstacles. The rover ends at (2,2) facing E.

![Sequence Diagram — Successful Execution](diagrams/seq-01-successful-execution.svg)

**Key runtime characteristics:**

- The Command Processor validates the full command string before passing
  anything to the Rover Controller. If any command is invalid, execution
  does not begin (see Scenario 4).
- The Rover Controller iterates the validated command sequence. For each
  move command (F or B) it calculates the target position, calls the Mars
  Grid for wrapping, then calls the Mars Grid for the obstacle check before
  committing the move. Rotation commands (L, R) update orientation only
  and do not involve the Mars Grid.
- The Mars Grid is queried twice per move command: once to resolve the
  wrapped coordinate and once to check for an obstacle.
- On success the Rover Controller returns the final position, orientation,
  and an indication that no obstacle was encountered.

---

## 6.3 Scenario 2: Movement Across a Grid Boundary with Wrapping

When a move command would take the rover outside the grid boundaries, the
Mars Grid resolves the wrapped coordinate using modular arithmetic before
the obstacle check is performed. The rover continues normally on the
wrapped position.

**Example:** starting at (0,0) facing S, command `F` on a 5×5 grid with
no obstacles. Moving south from y=0 wraps to y=4. The rover ends at (0,4)
facing S.

![Sequence Diagram — Boundary Wrapping](diagrams/seq-02-boundary-wrapping.svg)

**Key runtime characteristics:**

- The Rover Controller calculates the raw target position based on the
  current position and orientation (e.g. (0,0) moving S produces raw
  (0,-1)).
- The Mars Grid applies modular arithmetic to produce the wrapped
  coordinate ((0,-1) on a 5×5 grid wraps to (0,4)).
- The wrapped position is returned to the Rover Controller before the
  obstacle check, so the obstacle check always operates on a valid
  in-bounds coordinate.
- Wrapping applies in both axes and in both directions.

---

## 6.4 Scenario 3: Obstacle Detection and Execution Termination

When the Mars Grid reports that the target cell is blocked, the Rover
Controller halts the command sequence immediately. It preserves the last
valid position and orientation and reports both the final state and the
position of the blocking obstacle.

**Example:** starting at (0,0) facing N, command string `FFF` on a 10×10
grid with an obstacle at (0,2). The rover moves to (0,1) on the first
command, then attempts to move to (0,2) and is blocked. Execution halts;
the third command `F` is never attempted.

![Sequence Diagram — Obstacle Detection](diagrams/seq-03-obstacle-detection.svg)

**Key runtime characteristics:**

- The obstacle check always precedes the commit: the rover's state is only
  updated after the Mars Grid confirms the target cell is free.
- When a move is blocked, the Rover Controller does not attempt any
  remaining commands in the sequence.
- The result carries the last valid position and orientation together with
  the position of the obstacle that caused the halt.
- The Command Processor forwards the obstacle result to the CLI, which
  formats and displays it to the operator.

---

## 6.5 Scenario 4: Invalid Command Input

When the operator provides a command string that contains an unrecognised
character, the Command Processor rejects it during validation before any
execution begins. The Rover Controller and Mars Grid are never invoked.

**Example:** command string `FXF` — the character `X` is not a recognised
command. The Command Processor reports a validation error and the CLI
displays an error message to the operator.

![Sequence Diagram — Invalid Input](diagrams/seq-04-invalid-input.svg)

**Key runtime characteristics:**

- Validation is performed on the entire command string before the Mars
  Grid and Rover Controller are initialised.
- An invalid command is an input error; it is distinct from an obstacle,
  which is a domain event during execution.
- The error is surfaced to the operator through the CLI. No partial
  execution occurs.

---

## 6.6 Runtime Responsibilities Summary

| Component          | Runtime Role                                                                                   |
|--------------------|-----------------------------------------------------------------------------------------------|
| CLI                | Receives operator input; formats and displays output. No domain logic.                        |
| Command Processor  | Validates input; initialises Mars Grid and Rover Controller; drives command execution.         |
| Rover Controller   | Calculates target positions; applies movement and rotation rules; manages halt on obstacle.    |
| Mars Grid          | Resolves wrapped coordinates; answers obstacle queries. Never initiates interaction.           |
