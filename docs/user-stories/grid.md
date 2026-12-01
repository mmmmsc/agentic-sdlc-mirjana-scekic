# GRID Domain — User Stories

Domain: **Mars Grid** — grid dimensions, boundary wrapping, obstacle detection.

| Story ID | Title | Priority | Status |
|----------|-------|----------|--------|
| [GRID-STORY-001](#grid-story-001---wrap-grid-boundaries) | Wrap grid boundaries | Supporting | Approved |
| GRID-STORY-002 | Configure terrain and detect blocked cells | Supporting | Approved |

---

## GRID-STORY-001 - Wrap grid boundaries

**Priority:** Supporting

**Status:** Approved

**Architecture References:**
- [Chapter 1.2 - Requirements Overview (FR-4)](../../architecture/01-introduction-and-goals.md#12-requirements-overview)
- [Chapter 5.4.4 - Mars Grid](../../architecture/05-building-block-view.md#544-mars-grid)
- [Chapter 5.4.3 - Rover Controller](../../architecture/05-building-block-view.md#543-rover-controller)
- [Chapter 6.3 - Movement Across a Grid Boundary with Wrapping](../../architecture/06-runtime-view.md#63-scenario-2-movement-across-a-grid-boundary-with-wrapping)
- [Chapter 10.3 (QS-03)](../../architecture/10-quality-requirements.md#103-quality-scenarios)
- [ADR-003 - Boundary Wrapping and Obstacle Handling](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

### Original User Story

AS A Rover Operator
I WANT the rover to reappear on the opposite edge when it moves beyond
any grid boundary
SO THAT I can navigate the rover across the full toroidal grid without
it being stopped by the edges.

### SCENARIO 1: Move forward beyond south boundary wraps to north edge

**Scenario ID:** GRID-STORY-001-S1

**Architecture Reference:** [Chapter 6.3](../../architecture/06-runtime-view.md#63-scenario-2-movement-across-a-grid-boundary-with-wrapping), [Chapter 10.3 (QS-03)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* The grid is 5 x 5 with no obstacles.
* The rover starts at position (0, 0), facing South.
* The command string is F.

**WHEN**
* The operator submits the command F.

**THEN**
* The rover's final position is (0, 4).
* The rover's final orientation is South.
* The result indicates no obstacle was encountered.

### SCENARIO 2: Move forward beyond north boundary wraps to south edge

**Scenario ID:** GRID-STORY-001-S2

**Architecture Reference:** [Chapter 6.3](../../architecture/06-runtime-view.md#63-scenario-2-movement-across-a-grid-boundary-with-wrapping), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* The grid is 5 x 5 with no obstacles.
* The rover starts at position (0, 4), facing North.
* The command string is F.

**WHEN**
* The operator submits the command F.

**THEN**
* The rover's final position is (0, 0).
* The rover's final orientation is North.
* The result indicates no obstacle was encountered.

### SCENARIO 3: Move forward beyond east boundary wraps to west edge

**Scenario ID:** GRID-STORY-001-S3

**Architecture Reference:** [Chapter 6.3](../../architecture/06-runtime-view.md#63-scenario-2-movement-across-a-grid-boundary-with-wrapping), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* The grid is 5 x 5 with no obstacles.
* The rover starts at position (4, 0), facing East.
* The command string is F.

**WHEN**
* The operator submits the command F.

**THEN**
* The rover's final position is (0, 0).
* The rover's final orientation is East.
* The result indicates no obstacle was encountered.

### SCENARIO 4: Move forward beyond west boundary wraps to east edge

**Scenario ID:** GRID-STORY-001-S4

**Architecture Reference:** [Chapter 6.3](../../architecture/06-runtime-view.md#63-scenario-2-movement-across-a-grid-boundary-with-wrapping), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* The grid is 5 x 5 with no obstacles.
* The rover starts at position (0, 0), facing West.
* The command string is F.

**WHEN**
* The operator submits the command F.

**THEN**
* The rover's final position is (4, 0).
* The rover's final orientation is West.
* The result indicates no obstacle was encountered.

### SCENARIO 5: Move backward beyond north boundary wraps to south edge

**Scenario ID:** GRID-STORY-001-S5

**Architecture Reference:** [Chapter 6.3](../../architecture/06-runtime-view.md#63-scenario-2-movement-across-a-grid-boundary-with-wrapping), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* The grid is 5 x 5 with no obstacles.
* The rover starts at position (0, 4), facing South.
* The command string is B.

**WHEN**
* The operator submits the command B.

**THEN**
* The rover's final position is (0, 0).
* The rover's final orientation is South.
* The result indicates no obstacle was encountered.

### SCENARIO 6: Move backward beyond east boundary wraps to west edge

**Scenario ID:** GRID-STORY-001-S6

**Architecture Reference:** [Chapter 6.3](../../architecture/06-runtime-view.md#63-scenario-2-movement-across-a-grid-boundary-with-wrapping), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* The grid is 5 x 5 with no obstacles.
* The rover starts at position (4, 0), facing West.
* The command string is B.

**WHEN**
* The operator submits the command B.

**THEN**
* The rover's final position is (0, 0).
* The rover's final orientation is West.
* The result indicates no obstacle was encountered.

---

## Frontend Sub-stories

### GRID-FE-001.1 - Display position after boundary wrapping

**Parent Story:** GRID-STORY-001

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

AS A Rover Operator
I WANT to see the rover's final position after it crosses a boundary
SO THAT I can confirm the wrap-around was applied correctly.

#### SCENARIO 1: Display wrapped position on stdout

**Scenario ID:** GRID-FE-001.1-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns position (0, 4),
  orientation South, and no obstacle.

**WHEN**
* The CLI receives the execution result.

**THEN**
* The CLI writes the final position (0, 4) to stdout.
* The CLI writes the final orientation South to stdout.
* The CLI indicates that no obstacle was encountered.

---

## Backend Sub-stories

### GRID-BE-001.1 - Mars Grid wrap query resolves out-of-bounds coordinates

**Parent Story:** GRID-STORY-001

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

AS A Developer
I WANT the Mars Grid wrap query to resolve any raw target coordinate to
its in-bounds equivalent using modular arithmetic
SO THAT the Rover Controller always receives a valid grid position.

#### SCENARIO 1: y below zero wraps to maximum y

**Scenario ID:** GRID-BE-001.1-S1

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [Chapter 6.3](../../architecture/06-runtime-view.md#63-scenario-2-movement-across-a-grid-boundary-with-wrapping), [Chapter 10.3 (QS-03)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* A Mars Grid is constructed with dimensions 5 x 5 and no obstacles.

**WHEN**
* The wrap query is called with the raw target position (0, -1).

**THEN**
* The returned position is (0, 4).

#### SCENARIO 2: y equal to height wraps to zero

**Scenario ID:** GRID-BE-001.1-S2

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* A Mars Grid is constructed with dimensions 5 x 5 and no obstacles.

**WHEN**
* The wrap query is called with the raw target position (0, 5).

**THEN**
* The returned position is (0, 0).

#### SCENARIO 3: x below zero wraps to maximum x

**Scenario ID:** GRID-BE-001.1-S3

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* A Mars Grid is constructed with dimensions 5 x 5 and no obstacles.

**WHEN**
* The wrap query is called with the raw target position (-1, 0).

**THEN**
* The returned position is (4, 0).

#### SCENARIO 4: x equal to width wraps to zero

**Scenario ID:** GRID-BE-001.1-S4

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* A Mars Grid is constructed with dimensions 5 x 5 and no obstacles.

**WHEN**
* The wrap query is called with the raw target position (5, 0).

**THEN**
* The returned position is (0, 0).

#### SCENARIO 5: In-bounds coordinate is returned unchanged

**Scenario ID:** GRID-BE-001.1-S5

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* A Mars Grid is constructed with dimensions 5 x 5 and no obstacles.

**WHEN**
* The wrap query is called with the raw target position (2, 3).

**THEN**
* The returned position is (2, 3).

#### SCENARIO 6: Mars Grid tested in isolation from Rover Controller and CLI

**Scenario ID:** GRID-BE-001.1-S6

**Architecture Reference:** [Chapter 8.6](../../architecture/08-cross-cutting-concepts.md#86-testability), [Chapter 10.3 (QS-06)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* A Mars Grid instance is constructed directly with
  dimensions 5 x 5 and no obstacles.
* No Rover Controller, Command Processor, or CLI is involved.

**WHEN**
* The wrap query is called directly with position (0, -1).

**THEN**
* The returned position is (0, 4).
* No subprocess interaction or I/O setup is required.

---

## Infrastructure Sub-stories

### GRID-INFRA-001.1 - Mars Grid dimensions held in memory for the duration of a run

**Parent Story:** GRID-STORY-001

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

AS A Developer
I WANT the Mars Grid dimensions to exist only in memory for the duration
of the current run
SO THAT grid configuration from one run does not carry over to another run.

#### SCENARIO 1: Grid dimensions are not retained after the process exits

**Scenario ID:** GRID-INFRA-001.1-S1

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

**GIVEN**
* A first execution uses a 5 x 5 grid, rover at (0, 0) facing South,
  no obstacles, and command string F.
* The first execution ends with the rover at (0, 4).
* The first process exits.

**WHEN**
* A second execution uses a 10 x 10 grid, rover at (0, 0) facing South,
  no obstacles, and command string F.

**THEN**
* The second execution applies wrapping for a 10 x 10 grid.
* The raw target (0, -1) wraps to (0, 9), not (0, 4).
* No grid dimensions from the first execution are present.
* No persistent storage is read or written.

## Infrastructure Applicability

| Area | Applicability | Coverage |
|---|---|---|
| Deployment | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.1](command.md#command-infra-0011---local-application-deployment) |
| Data store | Applicable — in-memory only | GRID-INFRA-001.1 |
| Event handling | Not applicable | [Chapter 7.7](../../architecture/07-deployment-view.md#77-infrastructure-dependencies) |
| Monitoring and observability | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.3](command.md#command-infra-0013---diagnostic-output) |

Deployment and diagnostic output infrastructure is established by
COMMAND-STORY-001 and applies equally to boundary-wrapping execution
paths. GRID-INFRA-001.1 covers only the in-memory isolation of grid
dimension state between runs.

## Implementation Order

1. GRID-INFRA-001.1
2. GRID-BE-001.1
3. GRID-FE-001.1
4. GRID-STORY-001 end-to-end verification

---

## GRID-STORY-002 - Configure terrain and detect blocked cells

**Priority:** Supporting

**Status:** Approved

**Architecture References:**
- [Chapter 1.2 - Requirements Overview (FR-5)](../../architecture/01-introduction-and-goals.md#12-requirements-overview)
- [Chapter 5.4.4 - Mars Grid](../../architecture/05-building-block-view.md#544-mars-grid)
- [Chapter 5.4.3 - Rover Controller](../../architecture/05-building-block-view.md#543-rover-controller)
- [Chapter 6.4 - Obstacle Detection and Execution Termination](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination)
- [ADR-003 - Boundary Wrapping and Obstacle Handling](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

### Original User Story

AS A Rover Operator
I WANT to place obstacles on the grid and have the rover halt before
any blocked cell
SO THAT the rover navigates correctly around terrain features.

### SCENARIO 1: Rover halts before an obstacle in a straight path

**Scenario ID:** GRID-STORY-002-S1

**Architecture Reference:** [Chapter 6.4](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* The grid is 10 x 10 with an obstacle at (0, 2).
* The rover starts at position (0, 0), facing North.
* The command string is FFF.

**WHEN**
* The operator submits the command sequence FFF.

**THEN**
* The rover moves to (0, 1) on the first command.
* The rover halts before (0, 2) on the second command.
* The result carries position (0, 1), orientation North,
  and obstacle position (0, 2).

### SCENARIO 2: Rover moves freely when no obstacle is present

**Scenario ID:** GRID-STORY-002-S2

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* The grid is 10 x 10 with no obstacles.
* The rover starts at position (0, 0), facing North.
* The command string is FFF.

**WHEN**
* The operator submits the command sequence FFF.

**THEN**
* All three commands execute.
* The rover's final position is (0, 3).
* The rover's final orientation is North.
* The result indicates no obstacle was encountered.

### SCENARIO 3: Rover halts before an obstacle reached by wrapping

**Scenario ID:** GRID-STORY-002-S3

**Architecture Reference:** [Chapter 6.3](../../architecture/06-runtime-view.md#63-scenario-2-movement-across-a-grid-boundary-with-wrapping), [Chapter 6.4](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* The grid is 5 x 5 with an obstacle at (0, 4).
* The rover starts at position (0, 0), facing South.
* The command string is F.

**WHEN**
* The operator submits the command F.

**THEN**
* The raw target (0, -1) wraps to (0, 4).
* The Mars Grid reports (0, 4) as blocked.
* The rover halts at (0, 0), facing South, and reports obstacle at (0, 4).

---

## Frontend Sub-stories

### GRID-FE-002.1 - Display obstacle result when a blocked cell is detected

**Parent Story:** GRID-STORY-002

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

AS A Rover Operator
I WANT to see the rover's last valid position and the obstacle position
when the rover halts at a blocked cell
SO THAT I know what terrain feature stopped the rover.

#### SCENARIO 1: Display halt result with obstacle position

**Scenario ID:** GRID-FE-002.1-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns position (0, 1),
  orientation North, and obstacle position (0, 2).

**WHEN**
* The CLI receives the obstacle result.

**THEN**
* The CLI writes the last valid position (0, 1) to stdout.
* The CLI writes the orientation North to stdout.
* The CLI writes the obstacle position (0, 2) to stdout.
* The obstacle outcome is not reported as a validation error
  or a runtime error.

---

## Backend Sub-stories

### GRID-BE-002.1 - Mars Grid obstacle-check query reports blocked and unblocked cells

**Parent Story:** GRID-STORY-002

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

AS A Developer
I WANT the Mars Grid obstacle-check query to return the correct blocked
or unblocked status for any queried position, without modifying grid state
SO THAT the Rover Controller can rely on the query result without
defensive checks.

#### SCENARIO 1: Obstacle query returns blocked for a declared obstacle position

**Scenario ID:** GRID-BE-002.1-S1

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* A Mars Grid is constructed with dimensions 10 x 10
  and an obstacle at position (0, 2).

**WHEN**
* The obstacle-check query is called with position (0, 2).

**THEN**
* The Mars Grid reports the cell is blocked.

#### SCENARIO 2: Obstacle query returns unblocked for a position with no obstacle

**Scenario ID:** GRID-BE-002.1-S2

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* A Mars Grid is constructed with dimensions 10 x 10
  and an obstacle at position (0, 2).

**WHEN**
* The obstacle-check query is called with position (0, 1).

**THEN**
* The Mars Grid reports the cell is unblocked.

#### SCENARIO 3: Obstacle query does not modify the obstacle set

**Scenario ID:** GRID-BE-002.1-S3

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

**GIVEN**
* A Mars Grid is constructed with dimensions 10 x 10
  and obstacles at (0, 2) and (3, 4).

**WHEN**
* The obstacle-check query is called with position (0, 2),
  then called again with position (0, 2).

**THEN**
* Both queries return blocked.
* The obstacle set still contains exactly (0, 2) and (3, 4).

#### SCENARIO 4: Mars Grid tested in isolation from Rover Controller and CLI

**Scenario ID:** GRID-BE-002.1-S4

**Architecture Reference:** [Chapter 8.6](../../architecture/08-cross-cutting-concepts.md#86-testability), [Chapter 10.3 (QS-06)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* A Mars Grid instance is constructed directly with
  dimensions 10 x 10 and an obstacle at (0, 2).
* No Rover Controller, Command Processor, or CLI is involved.

**WHEN**
* The obstacle-check query is called directly with position (0, 2).

**THEN**
* The Mars Grid reports the cell is blocked.
* No subprocess interaction or I/O setup is required.

### GRID-BE-002.2 - Obstacle detection operates on the wrapped coordinate

**Parent Story:** GRID-STORY-002

**Architecture Reference:** [Chapter 5.4.4](../../architecture/05-building-block-view.md#544-mars-grid), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

AS A Developer
I WANT the Mars Grid obstacle-check query to always receive an already-wrapped
coordinate from the Rover Controller
SO THAT the obstacle check operates on a valid in-bounds position.

#### SCENARIO 1: Wrapped coordinate is passed to the obstacle check

**Scenario ID:** GRID-BE-002.2-S1

**Architecture Reference:** [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* A Mars Grid is constructed with dimensions 5 x 5
  and an obstacle at (0, 4).
* The Rover Controller is at position (0, 0), facing South.

**WHEN**
* The Rover Controller executes command F.

**THEN**
* The Rover Controller calls the wrap query with raw target (0, -1)
  and receives the wrapped coordinate (0, 4).
* The obstacle-check query is called with (0, 4), not with (0, -1).
* The Mars Grid reports (0, 4) as blocked.
* The rover halts at (0, 0).

#### SCENARIO 2: Obstacle check on a wrapped free cell returns unblocked

**Scenario ID:** GRID-BE-002.2-S2

**Architecture Reference:** [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary), [ADR-003](../../architecture/09-architecture-decisions.md#adr-003-boundary-wrapping-and-obstacle-handling)

**GIVEN**
* A Mars Grid is constructed with dimensions 5 x 5
  and no obstacles.
* The Rover Controller is at position (0, 0), facing South.

**WHEN**
* The Rover Controller executes command F.

**THEN**
* The Rover Controller calls the wrap query with raw target (0, -1)
  and receives the wrapped coordinate (0, 4).
* The obstacle-check query is called with (0, 4).
* The Mars Grid reports (0, 4) as unblocked.
* The rover moves to (0, 4).

---

## Infrastructure Sub-stories

### GRID-INFRA-002.1 - Mars Grid obstacle set is held in memory for the duration of a run

**Parent Story:** GRID-STORY-002

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

AS A Developer
I WANT obstacle positions to exist only in memory for the current run
SO THAT obstacle configurations do not carry over between runs.

#### SCENARIO 1: Obstacle set is not retained after the process exits

**Scenario ID:** GRID-INFRA-002.1-S1

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

**GIVEN**
* A first execution uses a 10 x 10 grid with an obstacle at (0, 2),
  rover at (0, 0) facing North, and command string FFF.
* The first execution halts at (0, 1) due to the obstacle.
* The first process exits.

**WHEN**
* A second execution uses a 10 x 10 grid with no obstacles,
  rover at (0, 0) facing North, and command string FFF.

**THEN**
* The second execution has no obstacle at (0, 2).
* All three commands execute.
* The rover's final position is (0, 3).
* No persistent storage is read or written.

## Infrastructure Applicability

| Area | Applicability | Coverage |
|---|---|---|
| Deployment | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.1](command.md#command-infra-0011---local-application-deployment) |
| Data store | Applicable — in-memory only | GRID-INFRA-002.1 |
| Event handling | Not applicable | [Chapter 7.7](../../architecture/07-deployment-view.md#77-infrastructure-dependencies) |
| Monitoring and observability | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.3](command.md#command-infra-0013---diagnostic-output) |

Deployment and diagnostic output infrastructure is established by
COMMAND-STORY-001 and applies equally to obstacle detection paths.
Obstacle position validation (in-bounds, not on starting cell) is
the responsibility of the Command Processor and is covered by
COMMAND-STORY-002. The Mars Grid receives only pre-validated
obstacle positions.

## Implementation Order

1. GRID-INFRA-002.1
2. GRID-BE-002.1
3. GRID-BE-002.2
4. GRID-FE-002.1
5. GRID-STORY-002 end-to-end verification
