# ROVER Domain — User Stories

Domain: **Rover Controller** — rover state, movement rules, rotation, obstacle halt.

| Story ID | Title | Priority | Status |
|----------|-------|----------|--------|
| [ROVER-STORY-003](#rover-story-003---halt-on-obstacle) | Halt on obstacle | Core | Approved |
| ROVER-STORY-001 | Move rover forward and backward | Supporting | Approved |
| ROVER-STORY-002 | Rotate rover left and right | Supporting | Approved |

---

## ROVER-STORY-003 - Halt on obstacle

**Priority:** Core

**Status:** Approved

**Architecture References:**
- [Chapter 5.4.3 - Rover Controller](../../architecture/05-building-block-view.md#543-rover-controller)
- [Chapter 5.4.4 - Mars Grid](../../architecture/05-building-block-view.md#544-mars-grid)
- [Chapter 6.4 - Obstacle Detection and Execution Termination](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination)
- [Chapter 8.3.2 - Obstacle Outcomes](../../architecture/08-cross-cutting-concepts.md#832-obstacle-outcomes)
- [Chapter 10.3 (QS-04)](../../architecture/10-quality-requirements.md#103-quality-scenarios)
- [ADR-003 - Boundary Wrapping and Obstacle Handling](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

### Original User Story

AS A Rover Operator
I WANT the rover to stop before a blocked cell and report its last valid
position and the obstacle location
SO THAT I know exactly where the rover halted and what blocked its path.

### SCENARIO 1: Rover halts before an obstacle mid-sequence

**Scenario ID:** ROVER-STORY-003-S1

**Architecture Reference:** [Chapter 6.4](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination), [Chapter 10.3 (QS-04)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* The grid is 10 x 10.
* An obstacle is at position (0, 2).
* The rover starts at position (0, 0), facing North.
* The command string is FFF.

**WHEN**
* The operator submits the command sequence FFF.

**THEN**
* The first command F is executed: the rover moves to (0, 1).
* The second command F is blocked: the target cell (0, 2) is occupied.
* The third command F is never attempted.
* The result carries position (0, 1), orientation North,
  and obstacle position (0, 2).

### SCENARIO 2: Rover halts on the first command

**Scenario ID:** ROVER-STORY-003-S2

**Architecture Reference:** [Chapter 6.4](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination), [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller)

**GIVEN**
* The grid is 10 x 10.
* An obstacle is at position (0, 1).
* The rover starts at position (0, 0), facing North.
* The command string is FFF.

**WHEN**
* The operator submits the command sequence FFF.

**THEN**
* The first command F is blocked: the target cell (0, 1) is occupied.
* No command is executed successfully.
* The result carries position (0, 0), orientation North,
  and obstacle position (0, 1).

### SCENARIO 3: Obstacle result is a regular return value, not an exception

**Scenario ID:** ROVER-STORY-003-S3

**Architecture Reference:** [Chapter 8.3.2](../../architecture/08-cross-cutting-concepts.md#832-obstacle-outcomes), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* The grid is 10 x 10.
* An obstacle is at position (0, 1).
* The rover starts at position (0, 0), facing North.
* The command string is F.

**WHEN**
* The Rover Controller attempts to move forward.

**THEN**
* The Rover Controller returns a result value containing
  the last valid position, the last valid orientation,
  and the obstacle position.
* No exception is raised for the obstacle outcome.

---

## Frontend Sub-stories

### ROVER-FE-003.1 - Display obstacle result

**Parent Story:** ROVER-STORY-003

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.3.2](../../architecture/08-cross-cutting-concepts.md#832-obstacle-outcomes), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

AS A Rover Operator
I WANT to see the rover's last valid position, its orientation, and the
obstacle position when execution is halted
SO THAT I know where the rover stopped and what blocked it.

#### SCENARIO 1: Display obstacle result on stdout

**Scenario ID:** ROVER-FE-003.1-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns a result indicating
  an obstacle was encountered.
* The last valid position is (0, 1).
* The last valid orientation is North.
* The obstacle position is (0, 2).

**WHEN**
* The CLI receives the obstacle result.

**THEN**
* The CLI writes the last valid position to stdout.
* The CLI writes the last valid orientation to stdout.
* The CLI writes the obstacle position to stdout.
* The obstacle outcome is not reported as a validation error
  or a runtime error.

#### SCENARIO 2: Obstacle result and successful result use the same output channel

**Scenario ID:** ROVER-FE-003.1-S2

**Architecture Reference:** [Chapter 8.3.2](../../architecture/08-cross-cutting-concepts.md#832-obstacle-outcomes), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns an obstacle result.

**WHEN**
* The CLI formats and displays the result.

**THEN**
* The obstacle result is written to stdout.
* The obstacle outcome is not reported as a validation error
  or a runtime error.

---

## Backend Sub-stories

### ROVER-BE-003.1 - Rover Controller halts on a blocked cell

**Parent Story:** ROVER-STORY-003

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 6.4](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

AS A Developer
I WANT the Rover Controller to halt immediately when the Mars Grid reports
a blocked cell and return the last valid state with the obstacle position
SO THAT obstacle outcomes can be verified in unit tests without I/O.

#### SCENARIO 1: Halt mid-sequence and preserve last valid state

**Scenario ID:** ROVER-BE-003.1-S1

**Architecture Reference:** [Chapter 6.4](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination), [Chapter 10.3 (QS-04)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation North.
* A 10 x 10 Mars Grid with an obstacle at (0, 2) is provided.
* The command sequence is F, F, F.

**WHEN**
* The Rover Controller executes the command sequence.

**THEN**
* The first F moves the rover to (0, 1).
* The second F is blocked: the Mars Grid reports (0, 2) is occupied.
* The third F is never attempted.
* The returned position is (0, 1).
* The returned orientation is North.
* The returned obstacle position is (0, 2).

#### SCENARIO 2: Obstacle check precedes state commit

**Scenario ID:** ROVER-BE-003.1-S2

**Architecture Reference:** [Chapter 6.4](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation North.
* A 10 x 10 Mars Grid with an obstacle at (0, 1) is provided.
* The command sequence is F.

**WHEN**
* The Rover Controller attempts the move.

**THEN**
* The Mars Grid obstacle check is performed before the
  rover's position is updated.
* The rover's position remains (0, 0).
* The returned obstacle position is (0, 1).

#### SCENARIO 3: No remaining commands are attempted after a halt

**Scenario ID:** ROVER-BE-003.1-S3

**Architecture Reference:** [Chapter 6.4](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination), [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation North.
* A 10 x 10 Mars Grid with an obstacle at (0, 1) is provided.
* The command sequence is F, F, F.

**WHEN**
* The Rover Controller executes the command sequence.

**THEN**
* Execution stops after the first blocked command.
* The second and third F commands are never attempted.
* The returned position is (0, 0).
* The returned obstacle position is (0, 1).

#### SCENARIO 4: Rover Controller tested in isolation from CLI and Command Processor

**Scenario ID:** ROVER-BE-003.1-S4

**Architecture Reference:** [Chapter 10.3 (QS-07)](../../architecture/10-quality-requirements.md#103-quality-scenarios), [Chapter 8.6](../../architecture/08-cross-cutting-concepts.md#86-testability)

**GIVEN**
* A 10 x 10 Mars Grid instance is constructed directly with an
  obstacle at (0, 2).
* The Rover Controller is constructed directly with
  position (0, 0) and orientation North.
* No CLI or Command Processor is involved.

**WHEN**
* The command sequence F, F, F is passed directly to
  the Rover Controller.

**THEN**
* The returned result carries position (0, 1),
  orientation North, and obstacle position (0, 2).
* No subprocess interaction or I/O setup is required.

### ROVER-BE-003.2 - Mars Grid reports a blocked cell

**Parent Story:** ROVER-STORY-003

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

AS A Developer
I WANT the Mars Grid to correctly report whether a given position is
blocked by an obstacle
SO THAT the Rover Controller can halt before entering that cell.

#### SCENARIO 1: Obstacle query returns blocked for an obstacle position

**Scenario ID:** ROVER-BE-003.2-S1

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* A Mars Grid is constructed with dimensions 10 x 10
  and an obstacle at position (0, 2).

**WHEN**
* The obstacle-check query is called with position (0, 2).

**THEN**
* The Mars Grid reports the cell is blocked.

#### SCENARIO 2: Obstacle query returns clear for a free position

**Scenario ID:** ROVER-BE-003.2-S2

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* A Mars Grid is constructed with dimensions 10 x 10
  and an obstacle at position (0, 2).

**WHEN**
* The obstacle-check query is called with position (0, 1).

**THEN**
* The Mars Grid reports the cell is clear.

#### SCENARIO 3: Mars Grid state is unchanged after an obstacle query

**Scenario ID:** ROVER-BE-003.2-S3

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller)

**GIVEN**
* A Mars Grid is constructed with dimensions 10 x 10
  and an obstacle at position (0, 2).

**WHEN**
* The obstacle-check query is called with position (0, 2).

**THEN**
* The Mars Grid still reports (0, 2) as blocked on a
  subsequent query.
* No obstacle position is added or removed as a result
  of the query.

#### SCENARIO 4: Wrapping is applied before the obstacle check

**Scenario ID:** ROVER-BE-003.2-S4

**Architecture Reference:** [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary)

**GIVEN**
* A Mars Grid is constructed with dimensions 5 x 5
  and an obstacle at position (0, 4).
* The Rover Controller is at position (0, 0), facing South.
* The command is F.

**WHEN**
* The Rover Controller executes command F, calculates
  the raw target (0, -1), calls the wrap query, and then
  calls the obstacle-check query with the wrapped coordinate.

**THEN**
* The wrap query returns (0, 4).
* The obstacle-check query reports (0, 4) as blocked.
* The rover halts at (0, 0) and reports obstacle at (0, 4).

---

## Infrastructure Sub-stories

### ROVER-INFRA-003.1 - Obstacle state held in memory for the duration of a run

**Parent Story:** ROVER-STORY-003

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

AS A Developer
I WANT obstacle positions to be held in memory only for the duration of
the current execution
SO THAT obstacle configurations from one run cannot affect another run.

#### SCENARIO 1: Obstacle positions are not shared between runs

**Scenario ID:** ROVER-INFRA-003.1-S1

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

**GIVEN**
* A first execution uses a 10 x 10 grid with an obstacle at (0, 2).
* The rover starts at position (0, 0), facing North.
* The command string is FFF.
* The first execution halts at (0, 1) due to the obstacle at (0, 2).

**WHEN**
* A second execution starts with a 10 x 10 grid,
  rover at position (0, 0) facing North,
  command string F, and no declared obstacles.

**THEN**
* The second execution has no knowledge of the obstacle
  from the first execution.
* The Mars Grid for the second execution contains
  no obstacle positions.
* No persistent storage is read or written.

## Infrastructure Applicability

| Area | Applicability | Coverage |
|---|---|---|
| Deployment | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.1](command.md#command-infra-0011---local-application-deployment) |
| Data store | Applicable — in-memory only | ROVER-INFRA-003.1 |
| Event handling | Not applicable | [Chapter 7.7](../../architecture/07-deployment-view.md#77-infrastructure-dependencies) |
| Monitoring and observability | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.3](command.md#command-infra-0013---diagnostic-output) |

Deployment and diagnostic output infrastructure is established by
COMMAND-STORY-001 and applies equally to obstacle execution paths.
The obstacle result is a normal execution outcome written to stdout
(§8.3.2, §8.4); no additional output infrastructure is required.

## Implementation Order

1. ROVER-INFRA-003.1
2. ROVER-BE-003.2
3. ROVER-BE-003.1
4. ROVER-FE-003.1
5. ROVER-STORY-003 end-to-end verification

---

## ROVER-STORY-001 - Move rover forward and backward

**Priority:** Supporting

**Status:** Approved

**Architecture References:**
- [Chapter 1.2 - Requirements Overview (FR-2)](../../architecture/01-introduction-and-goals.md#12-requirements-overview)
- [Chapter 4.5 - Domain Model](../../architecture/04-solution-strategy.md#45-domain-model)
- [Chapter 5.4.3 - Rover Controller](../../architecture/05-building-block-view.md#543-rover-controller)
- [Chapter 6.2 - Successful Command Sequence Execution](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution)
- [Chapter 10.3 (QS-01)](../../architecture/10-quality-requirements.md#103-quality-scenarios)
- [ADR-003 - Boundary Wrapping and Obstacle Handling](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

### Original User Story

AS A Rover Operator
I WANT to move the rover one step forward or backward along its current
orientation
SO THAT I can navigate the rover to any reachable position on the grid.

### SCENARIO 1: Move forward facing North

**Scenario ID:** ROVER-STORY-001-S1

**Architecture Reference:** [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution), [Chapter 10.3 (QS-01)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* The grid is 10 x 10 with no obstacles.
* The rover starts at position (0, 0), facing North.
* The command string is F.

**WHEN**
* The operator submits the command F.

**THEN**
* The rover's final position is (0, 1).
* The rover's final orientation is North.
* The result indicates no obstacle was encountered.

### SCENARIO 2: Move backward facing North

**Scenario ID:** ROVER-STORY-001-S2

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The grid is 10 x 10 with no obstacles.
* The rover starts at position (0, 2), facing North.
* The command string is B.

**WHEN**
* The operator submits the command B.

**THEN**
* The rover's final position is (0, 1).
* The rover's final orientation is North.
* The result indicates no obstacle was encountered.

### SCENARIO 3: Move forward facing East

**Scenario ID:** ROVER-STORY-001-S3

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The grid is 10 x 10 with no obstacles.
* The rover starts at position (0, 0), facing East.
* The command string is F.

**WHEN**
* The operator submits the command F.

**THEN**
* The rover's final position is (1, 0).
* The rover's final orientation is East.
* The result indicates no obstacle was encountered.

### SCENARIO 4: Move forward facing South

**Scenario ID:** ROVER-STORY-001-S4

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The grid is 10 x 10 with no obstacles.
* The rover starts at position (0, 5), facing South.
* The command string is F.

**WHEN**
* The operator submits the command F.

**THEN**
* The rover's final position is (0, 4).
* The rover's final orientation is South.
* The result indicates no obstacle was encountered.

### SCENARIO 5: Move forward facing West

**Scenario ID:** ROVER-STORY-001-S5

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The grid is 10 x 10 with no obstacles.
* The rover starts at position (5, 0), facing West.
* The command string is F.

**WHEN**
* The operator submits the command F.

**THEN**
* The rover's final position is (4, 0).
* The rover's final orientation is West.
* The result indicates no obstacle was encountered.

---

## Frontend Sub-stories

### ROVER-FE-001.1 - Display final position after forward and backward commands

**Parent Story:** ROVER-STORY-001

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

AS A Rover Operator
I WANT to see the rover's final position and orientation after submitting
F or B commands
SO THAT I can confirm the rover moved in the expected direction.

#### SCENARIO 1: Display position after a successful move

**Scenario ID:** ROVER-FE-001.1-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns position (0, 1),
  orientation North, and no obstacle.

**WHEN**
* The CLI receives the execution result.

**THEN**
* The CLI writes the final position (0, 1) to stdout.
* The CLI writes the final orientation North to stdout.
* The CLI indicates that no obstacle was encountered.

---

## Backend Sub-stories

### ROVER-BE-001.1 - Rover Controller applies F and B movement rules per orientation

**Parent Story:** ROVER-STORY-001

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

AS A Developer
I WANT the Rover Controller to calculate the correct target position for
F and B commands across all four orientations
SO THAT movement rules can be verified in unit tests without I/O.

#### SCENARIO 1: F increments y-coordinate facing North

**Scenario ID:** ROVER-BE-001.1-S1

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 10.3 (QS-01)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation North.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command F is passed to the Rover Controller.

**THEN**
* The returned position is (0, 1).
* The returned orientation is North.
* The result indicates no obstacle.

#### SCENARIO 2: B decrements y-coordinate facing North

**Scenario ID:** ROVER-BE-001.1-S2

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (0, 2),
  orientation North.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command B is passed to the Rover Controller.

**THEN**
* The returned position is (0, 1).
* The returned orientation is North.
* The result indicates no obstacle.

#### SCENARIO 3: F increments x-coordinate facing East

**Scenario ID:** ROVER-BE-001.1-S3

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation East.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command F is passed to the Rover Controller.

**THEN**
* The returned position is (1, 0).
* The returned orientation is East.
* The result indicates no obstacle.

#### SCENARIO 4: F decrements y-coordinate facing South

**Scenario ID:** ROVER-BE-001.1-S4

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (0, 5),
  orientation South.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command F is passed to the Rover Controller.

**THEN**
* The returned position is (0, 4).
* The returned orientation is South.
* The result indicates no obstacle.

#### SCENARIO 5: F decrements x-coordinate facing West

**Scenario ID:** ROVER-BE-001.1-S5

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (5, 0),
  orientation West.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command F is passed to the Rover Controller.

**THEN**
* The returned position is (4, 0).
* The returned orientation is West.
* The result indicates no obstacle.

#### SCENARIO 6: Orientation is unchanged by F and B commands

**Scenario ID:** ROVER-BE-001.1-S6

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (3, 3),
  orientation East.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command sequence F, B is passed to the Rover Controller.

**THEN**
* The returned position is (3, 3).
* The returned orientation is East.
* The result indicates no obstacle.

#### SCENARIO 7: B decrements x-coordinate facing East

**Scenario ID:** ROVER-BE-001.1-S7

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (3, 3),
  orientation East.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command B is passed to the Rover Controller.

**THEN**
* The returned position is (2, 3).
* The returned orientation is East.
* The result indicates no obstacle.

#### SCENARIO 8: B increments y-coordinate facing South

**Scenario ID:** ROVER-BE-001.1-S8

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (3, 3),
  orientation South.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command B is passed to the Rover Controller.

**THEN**
* The returned position is (3, 4).
* The returned orientation is South.
* The result indicates no obstacle.

#### SCENARIO 9: B increments x-coordinate facing West

**Scenario ID:** ROVER-BE-001.1-S9

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (3, 3),
  orientation West.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command B is passed to the Rover Controller.

**THEN**
* The returned position is (4, 3).
* The returned orientation is West.
* The result indicates no obstacle.

#### SCENARIO 10: Rover Controller tested in isolation from CLI and Command Processor

**Scenario ID:** ROVER-BE-001.1-S10

**Architecture Reference:** [Chapter 8.6](../../architecture/08-cross-cutting-concepts.md#86-testability), [Chapter 10.3 (QS-07)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* A 10 x 10 Mars Grid instance is constructed directly
  with no obstacles.
* The Rover Controller is constructed directly with
  position (0, 0) and orientation North.
* No CLI or Command Processor is involved.

**WHEN**
* The command F is passed directly to the Rover Controller.

**THEN**
* The returned position is (0, 1).
* The returned orientation is North.
* No subprocess interaction or I/O setup is required.

---

## Infrastructure Sub-stories

### ROVER-INFRA-001.1 - Rover position state is held in memory for the duration of a run

**Parent Story:** ROVER-STORY-001

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

AS A Developer
I WANT the rover's position and orientation to exist only in memory for
the duration of the current run
SO THAT movement results from one run do not carry over to another run.

#### SCENARIO 1: Rover position is not retained after the process exits

**Scenario ID:** ROVER-INFRA-001.1-S1

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

**GIVEN**
* A first execution starts with position (0, 0), orientation North,
  grid 10 x 10, no obstacles, and command string FFRFF.
* The first execution ends with position (2, 2), orientation East.

**WHEN**
* A second execution starts with position (0, 0), orientation North,
  grid 10 x 10, no obstacles, and command string F.

**THEN**
* The second execution starts from position (0, 0), orientation North.
* Its final position is (0, 1).
* No position or orientation from the first execution is present.
* No persistent storage is read or written.

## Infrastructure Applicability

| Area | Applicability | Coverage |
|---|---|---|
| Deployment | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.1](command.md#command-infra-0011---local-application-deployment) |
| Data store | Applicable — in-memory only | ROVER-INFRA-001.1 |
| Event handling | Not applicable | [Chapter 7.7](../../architecture/07-deployment-view.md#77-infrastructure-dependencies) |
| Monitoring and observability | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.3](command.md#command-infra-0013---diagnostic-output) |

Deployment and diagnostic output infrastructure is established by
COMMAND-STORY-001 and applies equally to forward and backward movement.
ROVER-INFRA-001.1 covers only the in-memory isolation of rover position
state between runs.

## Implementation Order

1. ROVER-INFRA-001.1
2. ROVER-BE-001.1
3. ROVER-FE-001.1
4. ROVER-STORY-001 end-to-end verification

---

## ROVER-STORY-002 - Rotate rover left and right

**Priority:** Supporting

**Status:** Approved

**Architecture References:**
- [Chapter 1.2 - Requirements Overview (FR-3)](../../architecture/01-introduction-and-goals.md#12-requirements-overview)
- [Chapter 4.5 - Domain Model](../../architecture/04-solution-strategy.md#45-domain-model)
- [Chapter 5.4.3 - Rover Controller](../../architecture/05-building-block-view.md#543-rover-controller)
- [Chapter 6.2 - Successful Command Sequence Execution](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution)
- [Chapter 10.3 (QS-02)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

### Original User Story

AS A Rover Operator
I WANT to rotate the rover 90 degrees left or right
SO THAT I can change the rover's orientation before issuing movement
commands.

### SCENARIO 1: Rotate right from North

**Scenario ID:** ROVER-STORY-002-S1

**Architecture Reference:** [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution), [Chapter 10.3 (QS-02)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* The grid is 10 x 10 with no obstacles.
* The rover starts at position (0, 0), facing North.
* The command string is R.

**WHEN**
* The operator submits the command R.

**THEN**
* The rover's final orientation is East.
* The rover's final position is (0, 0).
* The result indicates no obstacle was encountered.

### SCENARIO 2: Rotate left from North

**Scenario ID:** ROVER-STORY-002-S2

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The grid is 10 x 10 with no obstacles.
* The rover starts at position (0, 0), facing North.
* The command string is L.

**WHEN**
* The operator submits the command L.

**THEN**
* The rover's final orientation is West.
* The rover's final position is (0, 0).
* The result indicates no obstacle was encountered.

### SCENARIO 3: Four right rotations return to original orientation

**Scenario ID:** ROVER-STORY-002-S3

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The grid is 10 x 10 with no obstacles.
* The rover starts at position (0, 0), facing North.
* The command string is RRRR.

**WHEN**
* The operator submits the command sequence RRRR.

**THEN**
* The rover's final orientation is North.
* The rover's final position is (0, 0).
* The result indicates no obstacle was encountered.

---

## Frontend Sub-stories

### ROVER-FE-002.1 - Display final orientation after rotation commands

**Parent Story:** ROVER-STORY-002

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

AS A Rover Operator
I WANT to see the rover's final orientation after submitting L or R commands
SO THAT I can confirm the rover is facing the expected direction.

#### SCENARIO 1: Display orientation after a successful rotation

**Scenario ID:** ROVER-FE-002.1-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns position (0, 0),
  orientation East, and no obstacle.

**WHEN**
* The CLI receives the execution result.

**THEN**
* The CLI writes the final position (0, 0) to stdout.
* The CLI writes the final orientation East to stdout.
* The CLI indicates that no obstacle was encountered.

---

## Backend Sub-stories

### ROVER-BE-002.1 - Rover Controller applies R and L rotation rules per orientation

**Parent Story:** ROVER-STORY-002

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model), [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution)

AS A Developer
I WANT the Rover Controller to apply the correct 90-degree orientation
change for L and R commands across all four starting orientations
SO THAT rotation rules can be verified in unit tests without I/O.

#### SCENARIO 1: R rotates North to East

**Scenario ID:** ROVER-BE-002.1-S1

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 10.3 (QS-02)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation North.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command R is passed to the Rover Controller.

**THEN**
* The returned orientation is East.
* The returned position is (0, 0).
* The result indicates no obstacle.

#### SCENARIO 2: R rotates East to South

**Scenario ID:** ROVER-BE-002.1-S2

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation East.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command R is passed to the Rover Controller.

**THEN**
* The returned orientation is South.
* The returned position is (0, 0).
* The result indicates no obstacle.

#### SCENARIO 3: R rotates South to West

**Scenario ID:** ROVER-BE-002.1-S3

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation South.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command R is passed to the Rover Controller.

**THEN**
* The returned orientation is West.
* The returned position is (0, 0).
* The result indicates no obstacle.

#### SCENARIO 4: R rotates West to North

**Scenario ID:** ROVER-BE-002.1-S4

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation West.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command R is passed to the Rover Controller.

**THEN**
* The returned orientation is North.
* The returned position is (0, 0).
* The result indicates no obstacle.

#### SCENARIO 5: L rotates North to West

**Scenario ID:** ROVER-BE-002.1-S5

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation North.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command L is passed to the Rover Controller.

**THEN**
* The returned orientation is West.
* The returned position is (0, 0).
* The result indicates no obstacle.

#### SCENARIO 6: L rotates West to South

**Scenario ID:** ROVER-BE-002.1-S6

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation West.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command L is passed to the Rover Controller.

**THEN**
* The returned orientation is South.
* The returned position is (0, 0).
* The result indicates no obstacle.

#### SCENARIO 7: L rotates South to East

**Scenario ID:** ROVER-BE-002.1-S7

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation South.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command L is passed to the Rover Controller.

**THEN**
* The returned orientation is East.
* The returned position is (0, 0).
* The result indicates no obstacle.

#### SCENARIO 8: L rotates East to North

**Scenario ID:** ROVER-BE-002.1-S8

**Architecture Reference:** [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller), [Chapter 4.5](../../architecture/04-solution-strategy.md#45-domain-model)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation East.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command L is passed to the Rover Controller.

**THEN**
* The returned orientation is North.
* The returned position is (0, 0).
* The result indicates no obstacle.

#### SCENARIO 9: Rotation commands do not invoke the Mars Grid

**Scenario ID:** ROVER-BE-002.1-S9

**Architecture Reference:** [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution), [Chapter 5.4.3](../../architecture/05-building-block-view.md#543-rover-controller)

**GIVEN**
* The Rover Controller is constructed with position (0, 0),
  orientation North.
* A 10 x 10 Mars Grid with no obstacles is provided.

**WHEN**
* The command sequence L, R is passed to the Rover Controller.

**THEN**
* The Mars Grid's wrap and obstacle-check queries are not called.
* The returned position is (0, 0).
* The returned orientation is North.

---

## Infrastructure Sub-stories

### ROVER-INFRA-002.1 - Rover orientation state is held in memory for the duration of a run

**Parent Story:** ROVER-STORY-002

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

AS A Developer
I WANT the rover's orientation to exist only in memory for the duration
of the current run
SO THAT orientation changes from one run do not carry over to another run.

#### SCENARIO 1: Rover orientation is not retained after the process exits

**Scenario ID:** ROVER-INFRA-002.1-S1

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

**GIVEN**
* A first execution starts with position (0, 0), orientation North,
  grid 10 x 10, no obstacles, and command string L.
* The first execution ends with orientation West.
* The first process exits.

**WHEN**
* A second execution starts with position (0, 0), orientation North,
  grid 10 x 10, no obstacles, and command string R.

**THEN**
* The second execution starts from orientation North.
* Its final orientation is East.
* No orientation from the first execution is present.
* No persistent storage is read or written.

## Infrastructure Applicability

| Area | Applicability | Coverage |
|---|---|---|
| Deployment | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.1](command.md#command-infra-0011---local-application-deployment) |
| Data store | Applicable — in-memory only | ROVER-INFRA-002.1 |
| Event handling | Not applicable | [Chapter 7.7](../../architecture/07-deployment-view.md#77-infrastructure-dependencies) |
| Monitoring and observability | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.3](command.md#command-infra-0013---diagnostic-output) |

Deployment and diagnostic output infrastructure is established by
COMMAND-STORY-001 and applies equally to rotation commands.
ROVER-INFRA-002.1 covers only the in-memory isolation of rover
orientation state between runs.

## Implementation Order

1. ROVER-INFRA-002.1
2. ROVER-BE-002.1
3. ROVER-FE-002.1
4. ROVER-STORY-002 end-to-end verification
