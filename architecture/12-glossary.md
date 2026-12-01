# 12. Glossary

This glossary defines the domain and architecture terms used throughout
the Mars Rover documentation. Terms are listed alphabetically. All
definitions are consistent with the approved chapters and ADRs.

| Term | Definition |
|------|------------|
| **Arc42** | A template for software architecture documentation structured into twelve chapters, used to document the Mars Rover system. |
| **Backward (B)** | A movement command that advances the rover one step in the direction opposite to its current orientation. |
| **Boundary wrapping** | The behaviour by which a rover moving beyond any grid edge reappears on the opposite edge. Implemented using modular arithmetic on the target coordinate. See also: toroidal grid. |
| **C4 model** | A hierarchical notation for software architecture diagrams comprising four levels: System Context, Container, Component, and Code. The Mars Rover documentation uses the first three levels. |
| **CLI (Command-Line Interface)** | The interface layer through which the Rover Operator provides input to the system and receives output. Contains no domain logic. |
| **Command** | A single instruction issued to the rover. One of four values: F (forward), B (backward), L (rotate left), R (rotate right). |
| **Command Processor** | The core domain component responsible for parsing and validating raw operator input, initialising the Mars Grid and Rover Controller, orchestrating command execution, and returning the execution result to the CLI. |
| **Command string** | The sequence of command characters provided by the operator as input, for example `FFRFF`. Parsed and validated by the Command Processor before execution. |
| **Direction** | The cardinal orientation of the rover at any point in time. One of four values: N (north), E (east), S (south), W (west). |
| **Execution result** | The value returned by the Rover Controller after processing a command sequence. Carries the final Position, final Direction, and an optional obstacle position if execution was halted. |
| **Forward (F)** | A movement command that advances the rover one step in its current orientation. |
| **Grid** | The two-dimensional toroidal surface representing the Mars terrain. Defined by a width and height and a set of obstacle positions. Owned by the Mars Grid component. |
| **Grid dimensions** | The width and height of the grid, expressed as positive integers. Determine the bounds for boundary wrapping. |
| **Input error** | An outcome produced when the operator supplies malformed or out-of-range input. Detected by the Command Processor during validation before any domain object is constructed. Distinct from an obstacle outcome. |
| **In-memory state** | All rover and grid state is held in memory for the duration of a single run and discarded when the process exits. No persistent storage is used. |
| **Mars Grid** | The core domain component that holds grid dimensions and obstacle positions, resolves wrapped coordinates given a target position, and answers whether a given coordinate is blocked. Has no knowledge of the rover. |
| **Modular arithmetic** | The mathematical operation used to implement boundary wrapping. A raw target coordinate outside the grid bounds is reduced to a valid in-bounds coordinate using the `%` operator applied to the grid width or height. |
| **Modular monolith** | The architectural style of the Mars Rover application: a single deployable process whose internal structure is divided into distinct, loosely coupled components with explicit interfaces. |
| **Obstacle** | A cell on the grid that the rover cannot enter. Represented as a Position. Stored by the Mars Grid. |
| **Obstacle outcome** | An expected execution result returned by the Rover Controller when a move is blocked by an obstacle. Carries the last valid rover state and the position of the blocking obstacle. Not an error; returned as a regular result value. |
| **Obstacle position** | The coordinate of the cell that blocked a rover move. Included in the execution result when an obstacle outcome occurs. |
| **Orientation** | See: Direction. |
| **Position** | An `(x, y)` coordinate pair identifying a cell on the grid. Used to represent the rover's location and obstacle locations. |
| **Rotate left (L)** | A rotation command that changes the rover's orientation 90 degrees counter-clockwise without changing its position. |
| **Rotate right (R)** | A rotation command that changes the rover's orientation 90 degrees clockwise without changing its position. |
| **Rover** | The agent navigating the Mars grid. Holds a Position and a Direction. Its state is owned and updated by the Rover Controller. |
| **Rover Controller** | The core domain component that owns the rover's current position and orientation, applies movement rules for each command, calculates the raw target position, queries the Mars Grid for wrapping and obstacle checks, and halts execution when a move is blocked. |
| **Rover Operator** | The human actor who invokes the application, supplies the initial rover state, grid parameters, and command string, and receives the execution result. |
| **Toroidal grid** | A grid with no hard edges: movement past any boundary wraps to the opposite side, as on the surface of a torus. See also: boundary wrapping. |
| **Validation** | The process by which the Command Processor checks all operator-supplied inputs against defined rules before constructing any domain object or executing any command. |
