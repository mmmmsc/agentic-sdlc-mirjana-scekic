# COMMAND Domain - User Stories

## COMMAND-STORY-001 - Execute command sequence

**Priority:** Core

**Status:** Approved

**Architecture References:**
- [Chapter 1.2 - Requirements Overview](../../architecture/01-introduction-and-goals.md#12-requirements-overview)
- [Chapter 5.4.2 - Command Processor](../../architecture/05-building-block-view.md#542-command-processor)
- [Chapter 6.2 - Successful Command Sequence Execution](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution)

### Original User Story

AS A Rover Operator
I WANT to execute a sequence of rover commands
SO THAT I can navigate the Mars grid and obtain the final rover state.

### SCENARIO 1: Successful command sequence execution

**Scenario ID:** COMMAND-STORY-001-S1

**Architecture Reference:** [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution), [Chapter 10.3 (QS-05)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* The grid dimensions are 10 x 10.
* The grid contains no obstacles.
* The rover starts at position (0, 0).
* The rover is facing North.
* The command string is FFRFF.

**WHEN**
* The operator submits the command sequence FFRFF.

**THEN**
* All five commands are executed.
* The final rover position is (2, 2).
* The final orientation is East.
* The result indicates that no obstacle was encountered.

### SCENARIO 2: Invalid command sequence

**Scenario ID:** COMMAND-STORY-001-S2

**Architecture Reference:** [Chapter 6.5](../../architecture/06-runtime-view.md#65-scenario-4-invalid-command-input), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* The grid contains no obstacles.
* The rover starts at position (0, 0), facing North.
* The command string is FXF.

**WHEN**
* The operator submits the command sequence FXF.

**THEN**
* The entire command sequence is rejected.
* No command is executed.
* A descriptive validation error is reported.

---

## Frontend Sub-stories

### COMMAND-FE-001.1 - Receive operator input

**Parent Story:** COMMAND-STORY-001

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary)

AS A Rover Operator
I WANT to provide rover commands and starting parameters through the CLI
SO THAT I can control the rover.

#### SCENARIO 1: Forward operator input

**Scenario ID:** COMMAND-FE-001.1-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary)

**GIVEN**
* The CLI application is available.
* The operator provides position (0, 0), orientation N,
  command sequence FFRFF, grid dimensions 10 x 10,
  and an empty obstacle collection.

**WHEN**
* The operator submits the input through the CLI.

**THEN**
* The CLI forwards all supplied values to the Command Processor.
* The CLI performs no rover movement or grid calculations.

### COMMAND-FE-001.2 - Display execution results

**Parent Story:** COMMAND-STORY-001

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

AS A Rover Operator
I WANT to see the execution result
SO THAT I know the final state of the rover.

#### SCENARIO 1: Display successful execution result

**Scenario ID:** COMMAND-FE-001.2-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns position (2, 2).
* The returned orientation is E.
* No obstacle was encountered.

**WHEN**
* The CLI receives the execution result.

**THEN**
* The CLI writes the final position to stdout.
* The CLI writes the final orientation to stdout.
* The CLI indicates that no obstacle was encountered.

#### SCENARIO 2: Display validation error

**Scenario ID:** COMMAND-FE-001.2-S2

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns a validation error
  for the command string FXF.

**WHEN**
* The CLI receives the validation error.

**THEN**
* The CLI writes a descriptive error message to stderr.
* No successful execution result is written to stdout.

---

## Backend Sub-stories

### COMMAND-BE-001.1 - Parse and validate input

**Parent Story:** COMMAND-STORY-001

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

AS A Rover Operator
I WANT the command sequence to be validated before execution
SO THAT invalid commands cannot cause partial execution.

#### SCENARIO 1: Parse a valid command sequence

**Scenario ID:** COMMAND-BE-001.1-S1

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The starting position, orientation, grid dimensions,
  and obstacle positions are valid.
* The command string is FFRFF.

**WHEN**
* The Command Processor parses and validates the input.

**THEN**
* Validation succeeds.
* The parsed command sequence contains F, F, R, F, F
  in the original order.

#### SCENARIO 2: Reject an invalid command sequence

**Scenario ID:** COMMAND-BE-001.1-S2

**Architecture Reference:** [Chapter 6.5](../../architecture/06-runtime-view.md#65-scenario-4-invalid-command-input), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* All starting parameters are valid.
* The command string is FXF.

**WHEN**
* The Command Processor validates the input.

**THEN**
* A validation error identifies the invalid command X.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.
* No command is executed.

### COMMAND-BE-001.2 - Orchestrate command execution

**Parent Story:** COMMAND-STORY-001

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution)

AS A Rover Operator
I WANT the validated command sequence to be executed in order
SO THAT the rover reaches the expected final state.

#### SCENARIO 1: Initialize components and execute commands

**Scenario ID:** COMMAND-BE-001.2-S1

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary), [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution)

**GIVEN**
* The validated starting position is (0, 0).
* The validated starting orientation is N.
* The validated grid dimensions are 10 x 10.
* There are no obstacles.
* The validated command sequence is F, F, R, F, F.

**WHEN**
* The Command Processor orchestrates execution.

**THEN**
* The Mars Grid is initialized with the supplied grid parameters.
* The Rover Controller is initialized with the starting state
  and the configured Mars Grid.
* The validated commands are delegated in their original order.
* The returned result contains position (2, 2), orientation E,
  and no obstacle.

---

## Infrastructure Sub-stories

### COMMAND-INFRA-001.1 - Local Docker-based deployment and test execution

**Parent Story:** COMMAND-STORY-001

**Architecture Reference:** [Chapter 7.3](../../architecture/07-deployment-view.md#73-execution-environment), [Chapter 7.4](../../architecture/07-deployment-view.md#74-python-runtime-requirements), [Chapter 7.5](../../architecture/07-deployment-view.md#75-application-deployment-and-execution)

AS A Developer
I WANT to build and test the application locally in Docker
SO THAT the application runs in a consistent, isolated environment with all test dependencies provisioned correctly.

#### SCENARIO 1: Dockerfile builds successfully

**Scenario ID:** COMMAND-INFRA-001.1-S1

**Architecture Reference:** [Chapter 7.3](../../architecture/07-deployment-view.md#73-execution-environment), [Chapter 7.4](../../architecture/07-deployment-view.md#74-python-runtime-requirements)

**GIVEN**
* The repository contains a `Dockerfile` based on `python:3.12-slim`.
* The `Dockerfile` is in the repository root.
* `requirements.txt` contains only test dependencies (pytest).
* The `src/` directory contains application source files.
* The `tests/` directory contains test files.

**WHEN**
* `docker build -t kata-tests .` is executed in the repository root.

**THEN**
* The Docker image builds successfully.
* The image is tagged as `kata-tests`.
* No build errors occur.

#### SCENARIO 2: Test suite runs inside the Docker container

**Scenario ID:** COMMAND-INFRA-001.1-S2

**Architecture Reference:** [Chapter 7.3](../../architecture/07-deployment-view.md#73-execution-environment), [Chapter 7.5](../../architecture/07-deployment-view.md#75-application-deployment-and-execution)

**GIVEN**
* The `kata-tests` image has been built successfully.
* The `Dockerfile` CMD is set to run `pytest tests/ -v --tb=short`.
* All application source files are copied into the image.
* All test files are copied into the image.

**WHEN**
* `docker run --rm kata-tests` is executed.

**THEN**
* The test suite runs inside the container.
* pytest discovers and executes all tests in `tests/test_*.py`.
* Test output is printed to stdout.
* The container exits cleanly after tests complete.

#### SCENARIO 3: Test dependencies installed correctly with no third-party runtime packages

**Scenario ID:** COMMAND-INFRA-001.1-S3

**Architecture Reference:** [Chapter 7.4](../../architecture/07-deployment-view.md#74-python-runtime-requirements), [Chapter 10.3 (QS-11)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* The `Dockerfile` installs dependencies from `requirements.txt` using `pip install --no-cache-dir -r requirements.txt`.
* `requirements.txt` contains only test dependencies: `pytest==8.3.5`.
* The `Dockerfile` uses `COPY src/ src/` and `COPY tests/ tests/`.
* No application runtime code attempts to import third-party packages.

**WHEN**
* `docker build -t kata-tests .` completes.

**THEN**
* All test dependencies (pytest and its transitive dependencies) are installed.
* No build cache is retained for pip layers.
* The application source code (in `src/`) uses only Python 3.12 standard library imports.
* No third-party package is required at application runtime.

#### SCENARIO 4: Project structure supports pytest discovery

**Scenario ID:** COMMAND-INFRA-001.1-S4

**Architecture Reference:** [Chapter 7.5](../../architecture/07-deployment-view.md#75-application-deployment-and-execution)

**GIVEN**
* Application code is located in `src/mars_rover/`.
* Test files are located in `tests/` and follow the naming convention `test_*.py`.
* The `PYTHONPATH` is set to `/app/src` inside the Docker container.
* The `Dockerfile` CMD runs `pytest tests/ -v --tb=short`.

**WHEN**
* `docker run --rm kata-tests` executes pytest.

**THEN**
* pytest discovers all test files matching `test_*.py` in the `tests/` directory.
* pytest can import application modules from `src/mars_rover/` using the configured `PYTHONPATH`.
* All tests are located and executed without additional configuration.
* Test discovery output indicates all tests are found and run.

### COMMAND-INFRA-001.2 - In-memory state management

**Parent Story:** COMMAND-STORY-001

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

AS A Developer
I WANT rover and grid state to be isolated within each execution
SO THAT independent runs do not affect one another.

#### SCENARIO 1: Independent application runs

**Scenario ID:** COMMAND-INFRA-001.2-S1

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

**GIVEN**
* A first execution starts at position (0, 0), facing N.
* The grid is 10 x 10 with no obstacles.
* The first execution processes FFRFF and ends at (2, 2), facing E.

**WHEN**
* A new execution starts at position (0, 0), facing N,
  on the same grid configuration with command F.

**THEN**
* The new execution starts from its supplied initial state.
* Its final position is (0, 1).
* Its final orientation is N.
* No state from the first execution is reused.
* No persistent storage is required.

### COMMAND-INFRA-001.3 - Diagnostic output

**Parent Story:** COMMAND-STORY-001

**Architecture Reference:** [Chapter 8.3](../../architecture/08-cross-cutting-concepts.md#83-error-handling), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

AS A Developer
I WANT normal results and validation errors to use separate output channels
SO THAT execution outcomes and diagnostics can be distinguished.

#### SCENARIO 1: Normal output channel

**Scenario ID:** COMMAND-INFRA-001.3-S1

**Architecture Reference:** [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The application receives valid input.
* The command sequence completes without errors.

**WHEN**
* The application reports the result.

**THEN**
* The normal execution result is written to stdout.
* No validation error is written to stderr.

#### SCENARIO 2: Validation error channel

**Scenario ID:** COMMAND-INFRA-001.3-S2

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The starting parameters are valid.
* The command sequence is FXF.

**WHEN**
* The application rejects the invalid input.

**THEN**
* A descriptive validation error is written to stderr.
* No successful execution result is written to stdout.
* No command is executed.

#### SCENARIO 3: Unexpected runtime error

**Scenario ID:** COMMAND-INFRA-001.3-S3

**Architecture Reference:** [Chapter 8.3.3](../../architecture/08-cross-cutting-concepts.md#833-unexpected-runtime-errors)

**GIVEN**
* The application receives valid input.
* An unhandled exception is raised during execution
  due to a programming defect or an unhandled edge case.

**WHEN**
* The exception propagates to the top level.

**THEN**
* The exception propagates as a standard Python exception.
* Python writes the traceback to stderr.

## Infrastructure Applicability

| Area | Applicability | Coverage |
|---|---|---|
| Deployment | Applicable - Docker-based local build and test | COMMAND-INFRA-001.1 |
| Data store | Applicable - in-memory only | COMMAND-INFRA-001.2 |
| Event handling | Not applicable as separate infrastructure | [Chapter 7.7](../../architecture/07-deployment-view.md#77-infrastructure-dependencies) |
| Monitoring and observability | Applicable - stdout and stderr | COMMAND-INFRA-001.3 |

The architecture defines a synchronous, single-process CLI
application. Deployment uses Docker containers for local testing and CI/CD.
The application runs in a `python:3.12-slim` container built from the
repository `Dockerfile` and tested with pytest via
`docker build -t kata-tests .` and `docker run --rm kata-tests`.

No production database, message broker, external monitoring service,
or cloud infrastructure is required. Obstacle outcomes are synchronous
domain results, not asynchronous infrastructure events.

**Docker Build Files:**
- [`Dockerfile`](../../Dockerfile) — Container image based on python:3.12-slim
- [`requirements.txt`](../../requirements.txt) — Test dependencies (pytest only)
- [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) — CI/CD workflow

## Implementation Order

1. COMMAND-INFRA-001.1
2. COMMAND-INFRA-001.2
3. COMMAND-INFRA-001.3
4. COMMAND-BE-001.1
5. COMMAND-BE-001.2
6. COMMAND-FE-001.1
7. COMMAND-FE-001.2
8. COMMAND-STORY-001 end-to-end verification

## Manual Traceability Review

- [x] All 13 scenarios reference existing architecture sections.
- [x] All 7 sub-stories reference their parent story.
- [x] All scenarios use GIVEN-WHEN-THEN format.
- [x] All scenario IDs are unique.
- [x] Expected outcomes are testable.
- [x] Infrastructure requirements match the approved architecture.

The manual story bundle has been reviewed against the
Module 2 architecture.

This review verifies requirements documentation only.
Implementation and automated test execution are not part
of this exercise.

---

## COMMAND-STORY-002 - Configure initial rover state

**Priority:** Supporting

**Status:** Approved

**Architecture References:**
- [Chapter 4.5 - Domain Model](../../architecture/04-solution-strategy.md#45-domain-model)
- [Chapter 5.4.2 - Command Processor](../../architecture/05-building-block-view.md#542-command-processor)
- [Chapter 5.4.3 - Rover Controller](../../architecture/05-building-block-view.md#543-rover-controller)
- [Chapter 5.5 - Interface Summary](../../architecture/05-building-block-view.md#55-interface-summary)
- [Chapter 8.2 - Input Validation](../../architecture/08-cross-cutting-concepts.md#82-input-validation)
- [ADR-004 - Input Validation and Error Handling](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

### Original User Story

AS A Rover Operator
I WANT to supply an initial rover position, orientation, grid dimensions,
and obstacle positions
SO THAT the rover is placed correctly on the grid before any command is
executed.

### SCENARIO 1: Valid initial state initialises the rover and grid

**Scenario ID:** COMMAND-STORY-002-S1

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution)

**GIVEN**
* The starting position is (2, 3).
* The starting orientation is E.
* The grid dimensions are 10 x 10.
* There are no obstacles.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* The Mars Grid is initialised with dimensions 10 x 10
  and no obstacles.
* The Rover Controller is initialised with position (2, 3)
  and orientation East.
* Execution proceeds with the supplied command.

### SCENARIO 2: Starting position outside grid dimensions is rejected

**Scenario ID:** COMMAND-STORY-002-S2

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 5 x 5.
* There are no obstacles.
* The starting position is (5, 0), which is outside the grid.
* The starting orientation is N.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.
* No command is executed.

### SCENARIO 3: Starting position on an obstacle is rejected

**Scenario ID:** COMMAND-STORY-002-S3

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 10 x 10.
* An obstacle is at position (2, 3).
* The starting position is (2, 3).
* The starting orientation is N.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.
* No command is executed.

### SCENARIO 4: Invalid orientation is rejected

**Scenario ID:** COMMAND-STORY-002-S4

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 10 x 10.
* There are no obstacles.
* The starting position is (0, 0).
* The starting orientation is X, which is not a recognised value.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.
* No command is executed.

---

## Frontend Sub-stories

### COMMAND-FE-002.1 - Accept initial rover state from the operator

**Parent Story:** COMMAND-STORY-002

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary)

AS A Rover Operator
I WANT to supply the starting position, orientation, grid dimensions,
and obstacle positions through the CLI
SO THAT the rover begins at the correct location before any command runs.

#### SCENARIO 1: Forward initial state to the Command Processor

**Scenario ID:** COMMAND-FE-002.1-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary)

**GIVEN**
* The CLI application is available.
* The operator provides position (2, 3), orientation E,
  grid dimensions 10 x 10, no obstacles,
  and command string F.

**WHEN**
* The operator submits the input through the CLI.

**THEN**
* The CLI forwards the starting position, orientation,
  grid dimensions, and obstacle positions to the
  Command Processor without modification.
* The CLI performs no position or orientation validation.

#### SCENARIO 2: Display validation error for invalid initial state

**Scenario ID:** COMMAND-FE-002.1-S2

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns a validation error
  because the starting position (5, 0) is outside
  a 5 x 5 grid.

**WHEN**
* The CLI receives the validation error.

**THEN**
* The CLI writes a descriptive error message to stderr.
* No successful execution result is written to stdout.

---

## Backend Sub-stories

### COMMAND-BE-002.1 - Validate starting position and orientation

**Parent Story:** COMMAND-STORY-002

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

AS A Developer
I WANT the Command Processor to validate the starting position and
orientation before constructing any domain object
SO THAT the Rover Controller is never initialised with invalid state.

#### SCENARIO 1: Valid position and orientation pass validation

**Scenario ID:** COMMAND-BE-002.1-S1

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 10 x 10.
* There are no obstacles.
* The starting position is (0, 0).
* The starting orientation is N.

**WHEN**
* The Command Processor validates the starting state.

**THEN**
* Validation succeeds.
* The position (0, 0) and orientation N are accepted
  as the initial rover state.

#### SCENARIO 2: Negative starting coordinate is rejected

**Scenario ID:** COMMAND-BE-002.1-S2

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 10 x 10.
* There are no obstacles.
* The starting position is (-1, 0).
* The starting orientation is N.

**WHEN**
* The Command Processor validates the starting state.

**THEN**
* A validation error is reported for the out-of-range coordinate.
* The Rover Controller is not constructed.

#### SCENARIO 3: Starting position outside grid width is rejected

**Scenario ID:** COMMAND-BE-002.1-S3

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 5 x 5.
* There are no obstacles.
* The starting position is (5, 0).
* The starting orientation is N.

**WHEN**
* The Command Processor validates the starting state.

**THEN**
* A validation error is reported for the out-of-bounds position.
* The Rover Controller is not constructed.

#### SCENARIO 4: Starting orientation not in {N, E, S, W} is rejected

**Scenario ID:** COMMAND-BE-002.1-S4

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 10 x 10.
* There are no obstacles.
* The starting position is (0, 0).
* The starting orientation is X.

**WHEN**
* The Command Processor validates the starting state.

**THEN**
* A validation error is reported for the unrecognised orientation.
* The Rover Controller is not constructed.

#### SCENARIO 5: Starting position on an obstacle is rejected

**Scenario ID:** COMMAND-BE-002.1-S5

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 10 x 10.
* An obstacle is at position (2, 3).
* The starting position is (2, 3).
* The starting orientation is N.

**WHEN**
* The Command Processor validates the starting state.

**THEN**
* A validation error is reported because the starting
  cell is occupied by an obstacle.
* The Rover Controller is not constructed.

### COMMAND-BE-002.2 - Validate grid dimensions and obstacle positions

**Parent Story:** COMMAND-STORY-002

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

AS A Developer
I WANT the Command Processor to validate grid dimensions and obstacle
positions before constructing the Mars Grid
SO THAT the Mars Grid is never initialised with invalid terrain data.

#### SCENARIO 1: Valid grid dimensions and obstacle positions pass validation

**Scenario ID:** COMMAND-BE-002.2-S1

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 10 x 10.
* An obstacle is at position (3, 4), which is within the grid.
* The starting position is (0, 0), orientation N.

**WHEN**
* The Command Processor validates the grid parameters.

**THEN**
* Validation succeeds.
* The grid dimensions and obstacle position are accepted.

#### SCENARIO 2: Zero grid dimension is rejected

**Scenario ID:** COMMAND-BE-002.2-S2

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 0 x 10.
* The starting position is (0, 0), orientation N.
* The command string is F.

**WHEN**
* The Command Processor validates the grid parameters.

**THEN**
* A validation error is reported for the non-positive
  grid dimension.
* The Mars Grid is not constructed.

#### SCENARIO 3: Obstacle position outside grid bounds is rejected

**Scenario ID:** COMMAND-BE-002.2-S3

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 5 x 5.
* An obstacle is declared at position (5, 0),
  which is outside the grid.
* The starting position is (0, 0), orientation N.
* The command string is F.

**WHEN**
* The Command Processor validates the grid parameters.

**THEN**
* A validation error is reported for the out-of-bounds
  obstacle position.
* The Mars Grid is not constructed.

### COMMAND-BE-002.3 - Initialise Mars Grid and Rover Controller with validated state

**Parent Story:** COMMAND-STORY-002

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary), [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution)

AS A Developer
I WANT the Command Processor to initialise the Mars Grid and Rover
Controller only after all initial state parameters have been validated
SO THAT domain objects are never constructed with invalid inputs.

#### SCENARIO 1: Mars Grid initialised with validated dimensions and obstacles

**Scenario ID:** COMMAND-BE-002.3-S1

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary)

**GIVEN**
* The validated grid dimensions are 10 x 10.
* The validated obstacle positions are (3, 4) and (7, 2).
* The validated starting position is (0, 0), orientation N.

**WHEN**
* The Command Processor initialises the Mars Grid.

**THEN**
* The Mars Grid is constructed with width 10, height 10,
  and obstacles at (3, 4) and (7, 2).
* No other component constructs the Mars Grid.

#### SCENARIO 2: Rover Controller initialised with validated starting state

**Scenario ID:** COMMAND-BE-002.3-S2

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary)

**GIVEN**
* The validated starting position is (2, 3).
* The validated starting orientation is E.
* The Mars Grid has already been initialised.

**WHEN**
* The Command Processor initialises the Rover Controller.

**THEN**
* The Rover Controller is constructed with position (2, 3),
  orientation East, and the configured Mars Grid.
* No domain object is constructed before validation completes.

---

## Infrastructure Sub-stories

### COMMAND-INFRA-002.1 - Initial rover and grid state held in memory for the run

**Parent Story:** COMMAND-STORY-002

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

AS A Developer
I WANT the initial rover position, orientation, grid dimensions, and
obstacle positions to exist only in memory for the duration of the run
SO THAT each invocation starts from its own supplied initial state with
no carry-over from a previous run.

#### SCENARIO 1: Initial state is not retained after the process exits

**Scenario ID:** COMMAND-INFRA-002.1-S1

**Architecture Reference:** [Chapter 7.6](../../architecture/07-deployment-view.md#76-in-memory-state-management), [Chapter 8.8](../../architecture/08-cross-cutting-concepts.md#88-state-management-and-separation-of-responsibilities)

**GIVEN**
* A first execution starts with position (2, 3), orientation E,
  grid 10 x 10, obstacle at (3, 4), and command string F.
* The first execution completes and the process exits.

**WHEN**
* A second execution starts with position (0, 0), orientation N,
  grid 5 x 5, no obstacles, and command string F.

**THEN**
* The second execution uses only the state supplied to it.
* No position, orientation, grid dimension, or obstacle position
  from the first execution is present in the second execution.
* No persistent storage is read or written between runs.

## Infrastructure Applicability

| Area | Applicability | Coverage |
|---|---|---|
| Deployment | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.1](command.md#command-infra-0011---local-application-deployment) |
| Data store | Applicable — in-memory only | COMMAND-INFRA-002.1 |
| Event handling | Not applicable | [Chapter 7.7](../../architecture/07-deployment-view.md#77-infrastructure-dependencies) |
| Monitoring and observability | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.3](command.md#command-infra-0013---diagnostic-output) |

Deployment and diagnostic output infrastructure is established by
COMMAND-STORY-001 and applies equally to initial state configuration.
Validation errors for initial state parameters are reported through
the same stderr channel defined in COMMAND-INFRA-001.3.

## Implementation Order

1. COMMAND-INFRA-002.1
2. COMMAND-BE-002.1
3. COMMAND-BE-002.2
4. COMMAND-BE-002.3
5. COMMAND-FE-002.1
6. COMMAND-STORY-002 end-to-end verification

---

## COMMAND-STORY-004 - Validate grid and starting parameters

**Priority:** Supporting

**Status:** Approved

**Architecture References:**
- [Chapter 1.2 - Requirements Overview (FR-1)](../../architecture/01-introduction-and-goals.md#12-requirements-overview)
- [Chapter 5.4.2 - Command Processor](../../architecture/05-building-block-view.md#542-command-processor)
- [Chapter 8.2 - Input Validation](../../architecture/08-cross-cutting-concepts.md#82-input-validation)
- [ADR-004 - Input Validation and Error Handling](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

### Original User Story

AS A Rover Operator
I WANT the system to validate all initial parameters (position, orientation,
grid dimensions, and obstacles) before any domain object is constructed
SO THAT the rover and grid are never initialised with invalid or inconsistent data.

### SCENARIO 1: All parameters valid together initialises the system

**Scenario ID:** COMMAND-STORY-004-S1

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 10 x 10.
* Starting position is (3, 4).
* Starting orientation is E.
* Obstacles are at (1, 1), (5, 5), and (9, 0).
* All values are valid and consistent.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* All validation checks pass.
* The Mars Grid is initialised.
* The Rover Controller is initialised.
* Execution proceeds with the first command.
* The final rover position is (4, 4).
* The final orientation is East.
* No obstacle is encountered.

### SCENARIO 2: Positive grid dimension is accepted; zero or negative rejected

**Scenario ID:** COMMAND-STORY-004-S2

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 1 x 1 (minimum valid).
* The starting position is (0, 0).
* The starting orientation is N.
* There are no obstacles.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* Validation succeeds.
* The Mars Grid is initialised with dimensions 1 x 1.
* The Rover Controller is initialised.

### SCENARIO 3: Grid dimension of zero is rejected

**Scenario ID:** COMMAND-STORY-004-S3

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 0 x 10.
* The starting position is (0, 0).
* The starting orientation is N.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.

### SCENARIO 4: Negative grid dimension is rejected

**Scenario ID:** COMMAND-STORY-004-S4

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are -5 x 10.
* The starting position is (0, 0).
* The starting orientation is N.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Mars Grid is not constructed.

### SCENARIO 5: Non-integer grid dimension is rejected

**Scenario ID:** COMMAND-STORY-004-S5

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 5.5 x 10 (non-integer).
* The starting position is (0, 0).
* The starting orientation is N.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.
* No command is executed.

### SCENARIO 6: Non-integer starting coordinate is rejected

**Scenario ID:** COMMAND-STORY-004-S6

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* The starting position is (2.5, 3).
* The starting orientation is N.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.
* No command is executed.

### SCENARIO 7: Non-negative starting coordinates within bounds pass validation

**Scenario ID:** COMMAND-STORY-004-S7

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 5 x 5.
* The starting position is (0, 0).
* The starting orientation is N.
* There are no obstacles.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* Validation succeeds.
* The Rover Controller is initialised at (0, 0).

### SCENARIO 8: Negative starting coordinate is rejected

**Scenario ID:** COMMAND-STORY-004-S8

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* The starting position is (-1, 5).
* The starting orientation is N.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Rover Controller is not constructed.

### SCENARIO 9: Starting position exceeding grid dimensions is rejected

**Scenario ID:** COMMAND-STORY-004-S9

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 5 x 5.
* The starting position is (5, 3).
* The starting orientation is N.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Rover Controller is not constructed.

### SCENARIO 10: Valid orientations N, E, S, W accepted

**Scenario ID:** COMMAND-STORY-004-S10

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* The starting position is (0, 0).
* The starting orientation is S.
* There are no obstacles.
* The command string is F.

**WHEN**
* The operator submits these parameters with orientation S.

**THEN**
* Validation succeeds.
* The Rover Controller is initialised with orientation South.

### SCENARIO 11: Invalid orientation is rejected

**Scenario ID:** COMMAND-STORY-004-S11

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* The starting position is (0, 0).
* The starting orientation is U (not a valid direction).
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Rover Controller is not constructed.

### SCENARIO 12: Obstacle coordinates must be within grid boundaries

**Scenario ID:** COMMAND-STORY-004-S12

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* An obstacle is declared at position (10, 5), which is outside the grid.
* The starting position is (0, 0), orientation N.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Mars Grid is not constructed.

### SCENARIO 13: Multiple obstacles all within grid boundaries pass validation

**Scenario ID:** COMMAND-STORY-004-S13

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* Obstacles are at (2, 3), (5, 7), and (9, 9).
* The starting position is (0, 0), orientation N.
* There are no obstacles at (0, 0).
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* Validation succeeds.
* The Mars Grid is initialised with all three obstacles.

### SCENARIO 14: Starting position occupied by an obstacle is rejected

**Scenario ID:** COMMAND-STORY-004-S14

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* An obstacle is at position (3, 4).
* The starting position is (3, 4), orientation N.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is reported.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.

---

## Frontend Sub-stories

### COMMAND-FE-004.1 - Accept all initial parameters through the CLI

**Parent Story:** COMMAND-STORY-004

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary)

AS A Rover Operator
I WANT to supply all initial parameters (grid dimensions, obstacles,
starting position, and orientation) through the CLI
SO THAT I can configure the entire initial state before commands run.

#### SCENARIO 1: CLI accepts and forwards all initial parameters

**Scenario ID:** COMMAND-FE-004.1-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 5.5](../../architecture/05-building-block-view.md#55-interface-summary)

**GIVEN**
* The CLI application is available.
* The operator provides grid dimensions 10 x 10, obstacles at (3, 4),
  starting position (0, 0), orientation N, and command string F.

**WHEN**
* The operator submits the input through the CLI.

**THEN**
* The CLI forwards all grid, position, orientation, and obstacle
  parameters to the Command Processor without modification or validation.
* The CLI performs no validation of these parameters.

#### SCENARIO 2: Display validation error when parameters are invalid

**Scenario ID:** COMMAND-FE-004.1-S2

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns a validation error
  because the grid dimensions are 0 x 10.

**WHEN**
* The CLI receives the validation error.

**THEN**
* The CLI writes a descriptive error message to stderr.
* No successful execution result is written to stdout.

---

## Backend Sub-stories

### COMMAND-BE-004.1 - Comprehensive input validation for grid and starting state

**Parent Story:** COMMAND-STORY-004

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

AS A Developer
I WANT the Command Processor to perform comprehensive validation of all
grid parameters, starting position, orientation, and obstacle positions
in a single validation pass
SO THAT domain objects are never constructed with inconsistent or out-of-range data.

#### SCENARIO 1: Grid dimensions, obstacles, and starting position all valid

**Scenario ID:** COMMAND-BE-004.1-S1

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 15 x 20.
* Starting position is (5, 10), orientation E.
* Obstacles are at (7, 8) and (12, 15), both within grid bounds.
* The starting position is not occupied by an obstacle.

**WHEN**
* The Command Processor validates all initial parameters.

**THEN**
* Validation succeeds.
* All parameters are accepted as valid.

#### SCENARIO 2: All grid dimensions must be positive integers

**Scenario ID:** COMMAND-BE-004.1-S2

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 1 x 1 (minimum).
* The starting position is (0, 0), orientation N.
* There are no obstacles.

**WHEN**
* The Command Processor validates the grid parameters.

**THEN**
* Validation succeeds.
* The 1 x 1 grid is accepted.

#### SCENARIO 3: Non-integer grid dimension is rejected

**Scenario ID:** COMMAND-BE-004.1-S3

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 5.5 x 10 (non-integer).
* The starting position is (0, 0), orientation N.

**WHEN**
* The Command Processor validates the grid dimensions.

**THEN**
* A validation error is reported.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.

#### SCENARIO 4: Grid width zero or negative is rejected

**Scenario ID:** COMMAND-BE-004.1-S4

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 0 x 5 or -1 x 5.

**WHEN**
* The Command Processor validates the grid dimensions.

**THEN**
* A validation error is reported.
* The Mars Grid is not constructed.

#### SCENARIO 5: Starting coordinates must be non-negative integers

**Scenario ID:** COMMAND-BE-004.1-S5

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* The starting position is (0, 0).
* The starting orientation is N.

**WHEN**
* The Command Processor validates the starting position.

**THEN**
* Validation succeeds.
* Position (0, 0) is accepted.

#### SCENARIO 6: Non-integer starting coordinate is rejected

**Scenario ID:** COMMAND-BE-004.1-S6

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* The starting position is (2.5, 3).
* The starting orientation is N.

**WHEN**
* The Command Processor validates the starting position.

**THEN**
* A validation error is reported.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.

#### SCENARIO 7: Negative starting coordinate is rejected

**Scenario ID:** COMMAND-BE-004.1-S7

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* The starting position is (-1, 5) or (5, -1).

**WHEN**
* The Command Processor validates the starting position.

**THEN**
* A validation error is reported.
* The Rover Controller is not constructed.

#### SCENARIO 8: Starting position must be within grid dimensions

**Scenario ID:** COMMAND-BE-004.1-S8

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 5 x 5.
* The starting position is (5, 0) or (0, 5).

**WHEN**
* The Command Processor validates the starting position.

**THEN**
* A validation error is reported.
* The Rover Controller is not constructed.

#### SCENARIO 9: Orientation must be one of N, E, S, W

**Scenario ID:** COMMAND-BE-004.1-S9

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* The starting position is (0, 0).
* The starting orientation is N or E or S or W.

**WHEN**
* The Command Processor validates the orientation.

**THEN**
* Validation succeeds.
* The orientation is accepted.

#### SCENARIO 10: Invalid orientation is rejected

**Scenario ID:** COMMAND-BE-004.1-S10

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The starting orientation is X, 1, or any non-{N,E,S,W} value.

**WHEN**
* The Command Processor validates the orientation.

**THEN**
* A validation error is reported.
* The Rover Controller is not constructed.

#### SCENARIO 11: Obstacle coordinates must be non-negative and within grid bounds

**Scenario ID:** COMMAND-BE-004.1-S11

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* An obstacle is at (3, 4), which is within bounds.
* The starting position is (0, 0), orientation N.

**WHEN**
* The Command Processor validates the obstacle position.

**THEN**
* Validation succeeds.
* The obstacle is accepted.

#### SCENARIO 12: Obstacle with negative coordinate is rejected

**Scenario ID:** COMMAND-BE-004.1-S12

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* An obstacle is at (-1, 5).

**WHEN**
* The Command Processor validates the obstacle position.

**THEN**
* A validation error is reported.
* The Mars Grid is not constructed.

#### SCENARIO 13: Obstacle position outside grid dimensions is rejected

**Scenario ID:** COMMAND-BE-004.1-S13

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* An obstacle is at (10, 5) or (5, 10).

**WHEN**
* The Command Processor validates the obstacle position.

**THEN**
* A validation error is reported.
* The Mars Grid is not constructed.

#### SCENARIO 14: Starting position coinciding with an obstacle is rejected

**Scenario ID:** COMMAND-BE-004.1-S14

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10.
* An obstacle is at (5, 5).
* The starting position is (5, 5), orientation N.

**WHEN**
* The Command Processor validates all initial parameters.

**THEN**
* A descriptive validation error is reported.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.

#### SCENARIO 15: Validation rejects all invalid parameters; none construct domain objects

**Scenario ID:** COMMAND-BE-004.1-S15

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 0 x 0 (invalid).
* The starting position is (-1, 5) (invalid).
* An obstacle is at (10, 10) (outside grid bounds).

**WHEN**
* The Command Processor validates all initial parameters.

**THEN**
* A validation error is reported for the first detected invalid parameter.
* No domain object is constructed.
* No command is executed.

---

## Infrastructure Applicability

| Area | Applicability | Coverage |
|---|---|---|
| Deployment | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.1](command.md#command-infra-0011---local-application-deployment) |
| Data store | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.2](command.md#command-infra-0012---in-memory-state-management) |
| Event handling | Not applicable | [Chapter 7.7](../../architecture/07-deployment-view.md#77-infrastructure-dependencies) |
| Monitoring and observability | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.3](command.md#command-infra-0013---diagnostic-output) |

Grid and starting parameter validation is stateless and synchronous.
All infrastructure requirements are shared with COMMAND-STORY-001.
Validation errors are reported through the stderr channel established
in COMMAND-INFRA-001.3.

## Implementation Order

1. COMMAND-BE-004.1
2. COMMAND-FE-004.1
3. COMMAND-STORY-004 end-to-end verification

---

## COMMAND-STORY-005 - Report execution results

**Priority:** Supporting

**Status:** Approved

**Architecture References:**
- [Chapter 1.2 - Requirements Overview (FR-6)](../../architecture/01-introduction-and-goals.md#12-requirements-overview)
- [Chapter 5.4.1 - CLI Interface Layer](../../architecture/05-building-block-view.md#541-cli-interface-layer)
- [Chapter 5.4.2 - Command Processor](../../architecture/05-building-block-view.md#542-command-processor)
- [Chapter 6.4 - Obstacle Detection](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination)
- [Chapter 8.3 - Error Handling](../../architecture/08-cross-cutting-concepts.md#83-error-handling)
- [Chapter 8.4 - Logging and Diagnostic Output](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

### Original User Story

AS A Rover Operator
I WANT to receive clear output showing the rover's final state and any
obstacle encountered, or a descriptive validation error
SO THAT I can verify the execution outcome and understand what went wrong
if validation failed.

### SCENARIO 1: Successful execution without obstacle reports final state

**Scenario ID:** COMMAND-STORY-005-S1

**Architecture Reference:** [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The grid dimensions are 10 x 10 with no obstacles.
* The rover starts at position (0, 0), facing North.
* The command string is FFRFF.

**WHEN**
* The operator submits these parameters and the command sequence executes.

**THEN**
* The final rover position is (2, 2).
* The final orientation is East.
* No obstacle is encountered.
* The result is written to stdout.
* No validation error is written to stderr.

### SCENARIO 2: Execution halted by obstacle reports final state and obstacle position

**Scenario ID:** COMMAND-STORY-005-S2

**Architecture Reference:** [Chapter 6.4](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The grid dimensions are 10 x 10.
* An obstacle is at position (0, 2).
* The rover starts at position (0, 0), facing North.
* The command string is FFF.

**WHEN**
* The operator submits these parameters and execution proceeds.

**THEN**
* The rover halts before the obstacle.
* The final rover position is (0, 1).
* The final orientation is North.
* The obstacle position (0, 2) is reported.
* The result is written to stdout.
* No validation error is written to stderr.

### SCENARIO 3: Validation error reported to stderr; no result to stdout

**Scenario ID:** COMMAND-STORY-005-S3

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [Chapter 8.3.1](../../architecture/08-cross-cutting-concepts.md#831-input-errors), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The grid dimensions are 10 x 10.
* The starting position is (-1, 0).
* The starting orientation is N.
* The command string is F.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error is written to stderr.
* No successful execution result is written to stdout.

### SCENARIO 4: Invalid command string reported to stderr; no result to stdout

**Scenario ID:** COMMAND-STORY-005-S4

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The grid dimensions are 10 x 10, no obstacles.
* The rover starts at position (0, 0), facing North.
* The command string is FXF.

**WHEN**
* The operator submits these parameters.

**THEN**
* A descriptive validation error identifying the invalid command is written to stderr.
* No successful execution result is written to stdout.
* No command is executed.

### SCENARIO 5: Unexpected runtime error propagates as Python exception with traceback

**Scenario ID:** COMMAND-STORY-005-S5

**Architecture Reference:** [Chapter 8.3.3](../../architecture/08-cross-cutting-concepts.md#833-unexpected-runtime-errors)

**GIVEN**
* The application receives valid input.
* An unhandled exception is raised during execution due to a programming defect.

**WHEN**
* The exception propagates to the top level.

**THEN**
* Python writes the traceback to stderr.
* The process exits with a non-zero exit code.

---

## Frontend Sub-stories

### COMMAND-FE-005.1 - Display successful execution result

**Parent Story:** COMMAND-STORY-005

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

AS A Rover Operator
I WANT to see the final rover position, orientation, and obstacle status
in a clear format
SO THAT I can verify the execution completed successfully.

#### SCENARIO 1: Display successful execution without obstacle

**Scenario ID:** COMMAND-FE-005.1-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns the final position (2, 2), orientation E,
  and no obstacle.

**WHEN**
* The CLI receives the execution result.

**THEN**
* The CLI writes the final position, orientation, and obstacle status to stdout.
* The output is human-readable.
* No validation error is written to stderr.

#### SCENARIO 2: Display execution halted by obstacle

**Scenario ID:** COMMAND-FE-005.1-S2

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns the final position (0, 1), orientation N,
  and obstacle position (0, 2).

**WHEN**
* The CLI receives the execution result.

**THEN**
* The CLI writes the final position, orientation, and obstacle position to stdout.
* The output clearly indicates an obstacle was encountered.
* No validation error is written to stderr.

### COMMAND-FE-005.2 - Display validation and runtime errors

**Parent Story:** COMMAND-STORY-005

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.3](../../architecture/08-cross-cutting-concepts.md#83-error-handling), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

AS A Rover Operator
I WANT to receive clear error messages when input is invalid or an
unexpected error occurs
SO THAT I can understand what went wrong and correct my input or report a bug.

#### SCENARIO 1: Display input validation error

**Scenario ID:** COMMAND-FE-005.2-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.3.1](../../architecture/08-cross-cutting-concepts.md#831-input-errors), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns a validation error
  for the starting position (-1, 0).

**WHEN**
* The CLI receives the validation error.

**THEN**
* The CLI writes a descriptive error message to stderr.
* The message identifies the invalid input or parameter.
* No successful execution result is written to stdout.

#### SCENARIO 2: Propagate unexpected runtime errors to stderr

**Scenario ID:** COMMAND-FE-005.2-S2

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.3.3](../../architecture/08-cross-cutting-concepts.md#833-unexpected-runtime-errors)

**GIVEN**
* An unhandled Python exception is raised during domain execution.

**WHEN**
* The exception propagates to the top level.

**THEN**
* The CLI allows the exception to propagate.
* Python writes the traceback to stderr.

---

## Backend Sub-stories

### COMMAND-BE-005.1 - Return execution result or validation error from Command Processor

**Parent Story:** COMMAND-STORY-005

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution), [Chapter 6.4](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination)

AS A Developer
I WANT the Command Processor to return a structured result containing
the rover's final state and any obstacle, or a validation error
SO THAT the CLI can format and display the outcome appropriately.

#### SCENARIO 1: Command Processor returns final position and orientation on success

**Scenario ID:** COMMAND-BE-005.1-S1

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 6.2](../../architecture/06-runtime-view.md#62-scenario-1-successful-command-sequence-execution)

**GIVEN**
* The command sequence is FFRFF.
* The rover starts at (0, 0), facing N.
* The grid is 10 x 10, no obstacles.

**WHEN**
* The Command Processor orchestrates execution.

**THEN**
* The returned result contains position (2, 2), orientation E,
  and an indication that no obstacle was encountered.

#### SCENARIO 2: Command Processor returns final position, orientation, and obstacle position

**Scenario ID:** COMMAND-BE-005.1-S2

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 6.4](../../architecture/06-runtime-view.md#64-scenario-3-obstacle-detection-and-execution-termination)

**GIVEN**
* The command sequence is FFF.
* The rover starts at (0, 0), facing N.
* The grid is 10 x 10 with obstacle at (0, 2).

**WHEN**
* The Command Processor orchestrates execution.

**THEN**
* The returned result contains position (0, 1), orientation N,
  and obstacle position (0, 2).

#### SCENARIO 3: Command Processor returns validation error; no domain result generated

**Scenario ID:** COMMAND-BE-005.1-S3

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The starting position is (-1, 0).
* The starting orientation is N.

**WHEN**
* The Command Processor validates the input.

**THEN**
* A validation error is returned.
* No execution result is generated.
* The Rover Controller and Mars Grid are never invoked.

#### SCENARIO 4: Command Processor isolated from CLI; domain logic independent of I/O

**Scenario ID:** COMMAND-BE-005.1-S4

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 8.6](../../architecture/08-cross-cutting-concepts.md#86-testability)

**GIVEN**
* The Command Processor is called directly by test code.
* The grid dimensions are 10 x 10, no obstacles.
* The rover starts at (0, 0), facing N.
* The command string is F.
* No CLI or I/O setup is involved.

**WHEN**
* The Command Processor orchestrates execution.

**THEN**
* The returned result contains position (0, 1), orientation N,
  and an indication that no obstacle was encountered.
* No I/O happens during command orchestration.
* The result is a plain Python object containing all information
  necessary for the CLI to format and display.

---

## Infrastructure Applicability

| Area | Applicability | Coverage |
|---|---|---|
| Deployment | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.1](command.md#command-infra-0011---local-application-deployment) |
| Data store | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.2](command.md#command-infra-0012---in-memory-state-management) |
| Event handling | Not applicable | [Chapter 7.7](../../architecture/07-deployment-view.md#77-infrastructure-dependencies) |
| Monitoring and observability | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.3](command.md#command-infra-0013---diagnostic-output) |

Result reporting is stateless: the Command Processor returns a plain result
object independent of I/O. The CLI formats and displays it. All infrastructure
requirements are established by COMMAND-STORY-001 and apply equally to this story.

## Implementation Order

1. COMMAND-BE-005.1
2. COMMAND-FE-005.1
3. COMMAND-FE-005.2
4. COMMAND-STORY-005 end-to-end verification





---

## COMMAND-STORY-003 - Validate command sequence

**Priority:** Supporting

**Status:** Approved

**Architecture References:**
- [Chapter 1.2 - Requirements Overview (FR-7)](../../architecture/01-introduction-and-goals.md#12-requirements-overview)
- [Chapter 5.4.2 - Command Processor](../../architecture/05-building-block-view.md#542-command-processor)
- [Chapter 6.5 - Invalid Command Input](../../architecture/06-runtime-view.md#65-scenario-4-invalid-command-input)
- [Chapter 8.2 - Input Validation](../../architecture/08-cross-cutting-concepts.md#82-input-validation)
- [ADR-004 - Input Validation and Error Handling](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

### Original User Story

AS A Rover Operator
I WANT the system to reject any command string that contains an
unrecognised character before execution begins
SO THAT no command is executed when the input is invalid.

### SCENARIO 1: Valid command string accepted and parsed

**Scenario ID:** COMMAND-STORY-003-S1

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 10 x 10 with no obstacles.
* The rover starts at position (0, 0), facing North.
* The command string is FBLR.

**WHEN**
* The operator submits the command string FBLR.

**THEN**
* Validation succeeds.
* The parsed sequence contains F, B, L, R in the original order.
* Execution proceeds.
* The final rover position is (0, 0).
* The final orientation is North.
* No obstacle is encountered.

### SCENARIO 2: Command string containing an unrecognised character is rejected

**Scenario ID:** COMMAND-STORY-003-S2

**Architecture Reference:** [Chapter 6.5](../../architecture/06-runtime-view.md#65-scenario-4-invalid-command-input), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation)

**GIVEN**
* The grid dimensions are 10 x 10 with no obstacles.
* The rover starts at position (0, 0), facing North.
* The command string is FXF.

**WHEN**
* The operator submits the command string FXF.

**THEN**
* The entire command string is rejected.
* No command is executed.
* A descriptive validation error is reported.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.

### SCENARIO 3: Validation rejects the string on the first unrecognised character

**Scenario ID:** COMMAND-STORY-003-S3

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* The grid dimensions are 10 x 10 with no obstacles.
* The rover starts at position (0, 0), facing North.
* The command string is FFZFF, where Z is unrecognised.

**WHEN**
* The operator submits the command string FFZFF.

**THEN**
* The entire command string is rejected.
* No command is executed, including the valid F commands before Z.
* A descriptive validation error is reported.

---

## Frontend Sub-stories

### COMMAND-FE-003.1 - Display validation error for an invalid command string

**Parent Story:** COMMAND-STORY-003

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

AS A Rover Operator
I WANT to receive a descriptive error message when my command string is
rejected
SO THAT I can identify and correct the invalid input.

#### SCENARIO 1: Descriptive error message written to stderr

**Scenario ID:** COMMAND-FE-003.1-S1

**Architecture Reference:** [Chapter 5.4.1](../../architecture/05-building-block-view.md#541-cli-interface-layer), [Chapter 8.3.1](../../architecture/08-cross-cutting-concepts.md#831-input-errors), [Chapter 8.4](../../architecture/08-cross-cutting-concepts.md#84-logging-and-diagnostic-output)

**GIVEN**
* The Command Processor returns a validation error
  for the command string FXF.

**WHEN**
* The CLI receives the validation error.

**THEN**
* The CLI writes a descriptive error message to stderr.
* The error message identifies the invalid input.
* No successful execution result is written to stdout.

---

## Backend Sub-stories

### COMMAND-BE-003.1 - Command Processor validates each character in the command string

**Parent Story:** COMMAND-STORY-003

**Architecture Reference:** [Chapter 5.4.2](../../architecture/05-building-block-view.md#542-command-processor), [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

AS A Developer
I WANT the Command Processor to accept only F, B, L, R characters and
reject any other character before constructing domain objects
SO THAT command string validation can be verified in unit tests without
subprocess interaction.

#### SCENARIO 1: Each of F, B, L, R is a valid command character

**Scenario ID:** COMMAND-BE-003.1-S1

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [ADR-004](../../architecture/09-architecture-decisions.md#adr-004-input-validation-and-error-handling)

**GIVEN**
* All starting parameters are valid.
* The command string is FBLR.

**WHEN**
* The Command Processor validates the command string.

**THEN**
* Validation succeeds.
* The parsed sequence contains F, B, L, R in the original order.

#### SCENARIO 2: A single unrecognised character causes rejection of the entire string

**Scenario ID:** COMMAND-BE-003.1-S2

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [Chapter 6.5](../../architecture/06-runtime-view.md#65-scenario-4-invalid-command-input)

**GIVEN**
* All starting parameters are valid.
* The command string is FXF.

**WHEN**
* The Command Processor validates the command string.

**THEN**
* A validation error identifies the unrecognised character X.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.

#### SCENARIO 3: Unrecognised character mid-string prevents all commands from executing

**Scenario ID:** COMMAND-BE-003.1-S3

**Architecture Reference:** [Chapter 8.2](../../architecture/08-cross-cutting-concepts.md#82-input-validation), [Chapter 8.3.1](../../architecture/08-cross-cutting-concepts.md#831-input-errors)

**GIVEN**
* All starting parameters are valid.
* The command string is FFZFF.

**WHEN**
* The Command Processor validates the command string.

**THEN**
* A validation error is returned.
* The Mars Grid is not constructed.
* The Rover Controller is not constructed.
* The commands before Z are not executed.

#### SCENARIO 4: Command Processor tested in isolation from CLI

**Scenario ID:** COMMAND-BE-003.1-S4

**Architecture Reference:** [Chapter 8.6](../../architecture/08-cross-cutting-concepts.md#86-testability), [Chapter 10.3 (QS-08)](../../architecture/10-quality-requirements.md#103-quality-scenarios)

**GIVEN**
* The Command Processor is called directly with valid starting parameters
  and command string FXF.
* No CLI is involved.

**WHEN**
* The Command Processor validates the input.

**THEN**
* The Command Processor returns a validation error.
* The Rover Controller and Mars Grid are never constructed.
* No subprocess interaction or I/O setup is required.

---

## Infrastructure Applicability

| Area | Applicability | Coverage |
|---|---|---|
| Deployment | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.1](command.md#command-infra-0011---local-application-deployment) |
| Data store | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.2](command.md#command-infra-0012---in-memory-state-management) |
| Event handling | Not applicable | [Chapter 7.7](../../architecture/07-deployment-view.md#77-infrastructure-dependencies) |
| Monitoring and observability | Shared with COMMAND-STORY-001 | [COMMAND-INFRA-001.3](command.md#command-infra-0013---diagnostic-output) |

Command string validation is stateless: when validation fails, no domain
objects are constructed and no state is created or modified. All
infrastructure requirements established by COMMAND-STORY-001 apply
equally to this story.

## Implementation Order

1. COMMAND-BE-003.1
2. COMMAND-FE-003.1
3. COMMAND-STORY-003 end-to-end verification
