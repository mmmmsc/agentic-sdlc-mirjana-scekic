# 9. Architecture Decisions

## ADR-001: Technology Stack and Application Architecture

**Status:** Accepted

**Context:**

The Mars Rover kata requires a software system that processes movement
commands, maintains the rover's position and orientation, handles grid
boundaries, detects obstacles, and reports execution results.

The system should be simple, modular, maintainable, and easy to test.

**Decision:**

- Use Python 3.12 as the programming language.
- Use a command-line interface (CLI) as the initial user interface.
- Use a modular monolithic architecture.
- Organize the application into three main components:
  - Command Processor
  - Rover Controller
  - Mars Grid
- Store the rover and grid state in memory.
- Use the Python standard library without additional runtime frameworks.
- Use Markdown and PlantUML for architecture documentation.

**Rationale:**

- Python provides readable syntax and supports rapid development.
- A CLI is sufficient for the initial Mars Rover functionality.
- A modular architecture separates responsibilities and improves testability.
- In-memory storage is sufficient for the current kata requirements.
- Avoiding unnecessary frameworks reduces implementation complexity.
- Markdown and PlantUML support version-controlled documentation.

**Consequences:**

- The application will be lightweight and easy to maintain.
- Components can be tested independently.
- Rover state will not persist after the application terminates.
- The initial application will not provide a graphical user interface.
- Additional interfaces or persistent storage may be introduced later
  if required.

---

## ADR-002: Component Decomposition and Dependencies

**Status:** Accepted

**Context:**

The system must be decomposed into components with clear responsibilities
and explicit interfaces, so that each component can be developed, tested,
and reasoned about in isolation. The key design questions are how many
components to introduce, what each one is responsible for, and in which
direction dependencies are permitted to flow.

Two decomposition strategies were considered:

- A two-component split: one component for I/O and parsing, one for domain
  logic. Simple but conflates grid knowledge with rover movement in a
  single domain component.
- A four-building-block structure: a CLI interface layer, a Command
  Processor, a Rover Controller, and a Mars Grid. Each unit has a single,
  named responsibility.

**Decision:**

The system is decomposed into three core domain components and one CLI
interface layer:

- **Mars Grid** — owns grid dimensions, obstacle positions, boundary
  wrapping, and obstacle queries. Has no knowledge of the rover.
- **Rover Controller** — owns rover position and orientation. Applies
  movement rules and calculates target positions. Queries the Mars Grid
  for wrapping and obstacle checks. Halts and preserves last valid state
  when a move is blocked.
- **Command Processor** — parses and validates raw input, initialises the
  Mars Grid and Rover Controller, and orchestrates execution.
- **CLI** — reads operator input and writes output. Contains no domain
  logic and does not reference the Rover Controller or Mars Grid directly.

Dependencies are strictly unidirectional: CLI → Command Processor →
Rover Controller → Mars Grid, with an additional direct dependency from
Command Processor → Mars Grid for initialisation. No component references
its caller.

**Rationale:**

- Separating Mars Grid from Rover Controller isolates two distinct
  concerns: terrain knowledge versus rover state and movement rules.
  Neither component needs to know about the internals of the other.
- Keeping the CLI as a pure interface layer means domain logic is never
  tangled with input formatting or output formatting, and the domain can
  be tested without subprocess interaction.
- Unidirectional dependencies prevent circular coupling and make the
  call graph predictable: a change in the Mars Grid cannot affect the
  CLI, and a change in the CLI cannot affect the domain.
- The two-component alternative was rejected because it would have placed
  both movement rules and grid logic in one unit, reducing cohesion and
  making independent testing harder.

**Consequences:**

- Each component can be unit-tested in isolation with no mocking of I/O.
- Adding a new command type requires changes only to the Command Processor
  and Rover Controller, not to the Mars Grid or CLI.
- The Mars Grid is a pure, stateless query object during execution and can
  be reused or replaced without affecting the Rover Controller's logic.
- The decomposition introduces four distinct units where two would
  technically suffice; this is an accepted trade-off for cohesion and
  testability.

---

## ADR-003: Boundary Wrapping and Obstacle Handling

**Status:** Accepted

**Context:**

The Mars grid is toroidal: a rover moving beyond any edge must reappear on
the opposite side. The system must also detect obstacles and halt before
entering a blocked cell, preserving the rover's last valid state and
reporting the obstacle position.

The key design question is how to distribute the responsibilities for
calculating the next position, resolving wrapping, and detecting obstacles
across the Rover Controller and Mars Grid.

Three allocation options were considered:

1. The Rover Controller calculates the target position and handles
   wrapping; the Mars Grid only answers obstacle queries.
2. The Mars Grid handles both wrapping and obstacle detection, receiving
   the rover's current position and orientation as inputs and returning
   the resolved next position.
3. The Rover Controller calculates the raw target position; the Mars Grid
   resolves wrapping and answers obstacle queries, receiving only a
   coordinate.

**Decision:**

Option 3 is adopted:

- The Rover Controller calculates the raw target position based on the
  current position, orientation, and command.
- The Mars Grid resolves the wrapped coordinate from the raw target
  position using modular arithmetic and answers whether the wrapped
  coordinate is blocked.
- The Mars Grid exposes two queries: a wrapping query and an obstacle
  query, both accepting a Position. It has no knowledge of rover
  orientation or movement direction.
- The Rover Controller commits the move only after the Mars Grid confirms
  the target cell is free. If the cell is blocked, the Rover Controller
  halts the sequence and preserves the last valid state.

**Rationale:**

- Option 1 was rejected because embedding wrapping logic in the Rover
  Controller mixes movement rules with terrain knowledge, reducing the
  Mars Grid's usefulness as an independent domain object.
- Option 2 was rejected because it requires the Mars Grid to know rover
  orientation, coupling it to rover state and violating its single
  responsibility of representing terrain.
- Option 3 preserves a clean boundary: the Rover Controller knows how to
  move, the Mars Grid knows the terrain. The raw target position passed
  to the Mars Grid is a coordinate with no directional semantics, so the
  Mars Grid remains independent of the rover's movement model.
- Obstacle detection is an expected execution outcome, not an error.
  The Rover Controller returns it as a regular result carrying the last
  valid state and the obstacle position, without exception-based
  signaling.

**Consequences:**

- The Mars Grid is fully independent of rover state and can be tested
  with coordinate inputs alone.
- Wrapping is always applied before the obstacle check, so the obstacle
  check always operates on a valid in-bounds coordinate.
- The Rover Controller is the single point responsible for movement rules;
  no wrapping or obstacle logic is duplicated elsewhere.
- The two-query interface (wrap, then check) requires two calls to the
  Mars Grid per move command. This is an accepted trade-off for separation
  of concerns in a single-process in-memory application.

---

## ADR-004: Input Validation and Error Handling

**Status:** Accepted

**Context:**

The system receives all inputs from the operator at the CLI boundary. It
must distinguish between two fundamentally different non-success outcomes:
malformed or out-of-range input supplied by the operator before execution,
and an obstacle encountered during valid execution. Conflating these two
categories would make it harder to test each independently and harder for
the operator to understand the output.

The design questions are where validation is performed, what is validated,
and how the two outcome categories are signaled and reported.

**Decision:**

Validation is performed exclusively by the Command Processor before any
domain object is constructed or any command is executed. The validated
inputs are:

- Starting position (non-negative integers within grid dimensions, not
  occupied by an obstacle).
- Starting orientation (one of N, E, S, W).
- Command string (every character one of F, B, L, R).
- Grid dimensions (positive integers).
- Obstacle positions (valid in-bounds coordinates).

If any validation check fails, the Command Processor reports an input
error to the CLI, which writes a descriptive message to stderr. The Rover
Controller and Mars Grid are never constructed or invoked.

Obstacle outcomes during valid execution are returned by the Rover
Controller as a regular result value, carrying the last valid rover state
and the position of the blocking obstacle. No exception-based signaling
is used for obstacle outcomes. The Command Processor forwards this result
to the CLI, which writes it to stdout.

Unexpected runtime errors (programming defects, unhandled edge cases)
are not suppressed and propagate as standard Python exceptions.

**Rationale:**

- Centralising validation in the Command Processor ensures that the Rover
  Controller and Mars Grid never receive invalid inputs, eliminating
  defensive checks in the domain layer.
- Treating obstacle outcomes as regular return values, not exceptions,
  keeps the Rover Controller's control flow simple and makes the outcome
  easy to test: a test need only inspect the returned value.
- Separating validation errors (stderr) from execution results (stdout)
  follows standard UNIX convention and makes the CLI output
  machine-parseable without ambiguity.
- Validating that the starting position is not occupied by an obstacle
  prevents an ambiguous state where the rover is initialised on a blocked
  cell before any command is issued.
- Not suppressing unexpected runtime errors preserves the Python
  traceback, which is the most useful diagnostic for a local kata
  application.

**Consequences:**

- The domain components (Rover Controller, Mars Grid) can assume their
  inputs are valid; no defensive validation is needed inside them.
- Input error tests and obstacle outcome tests are independent of each
  other and of the domain execution path.
- Validation logic is concentrated in one component; extending the input
  schema requires changes only to the Command Processor.
- Obstacle outcomes and successful results share the same return path
  through the Command Processor to the CLI, so the CLI must distinguish
  the two cases when formatting output.
