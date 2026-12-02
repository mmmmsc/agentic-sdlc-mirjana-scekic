# 11. Risks and Technical Debts

## 11.1 Overview

This chapter documents the known risks, technical debts, intentional
architectural limitations, and deferred implementation decisions of the
Mars Rover system at the current architecture-only stage.

- **Risks** are uncertainties that could affect the correctness, quality,
  or maintainability of the implementation.
- **Technical debts** are known shortcomings in the implemented system
  that require future correction. No implementation has been written yet,
  so no implementation-related technical debt exists at this stage.
- **Intentional architectural limitations** are constraints accepted by
  design for the scope of the kata.
- **Deferred implementation decisions** are design choices not yet made
  at the architecture level, which must be resolved before or during
  implementation.

---

## 11.2 Risks

### RISK-01: Incorrect boundary wrapping implementation

| Field       | Description |
|-------------|-------------|
| Category    | Correctness |
| Probability | Medium |
| Impact      | High |
| Description | Modular arithmetic for toroidal wrapping must handle negative coordinates correctly. For example, moving south from y=0 on a 5×5 grid must produce y=4. Python's `%` operator handles negative operands correctly, but an implementation using integer division or manual range checks may produce wrong results for backward movement or movement from the southern and western edges. |
| Mitigation  | Cover all four edges and both movement directions (F and B) with explicit unit tests for the Mars Grid wrapping query before integrating with the Rover Controller (QS-03, QS-06). |

---

### RISK-02: Execution result data structure misaligned between components

| Field       | Description |
|-------------|-------------|
| Category    | Correctness / Maintainability |
| Probability | Low–Medium |
| Impact      | Medium |
| Description | ADR-003 and ADR-004 establish that obstacle outcomes are returned by the Rover Controller as regular result values, not exceptions. The concrete return type and data structure — how position, orientation, and optional obstacle position are packaged — remain implementation decisions. If the Rover Controller and Command Processor are implemented with different assumptions about this structure, integration will fail or produce incorrect output. |
| Mitigation  | Define and document the return type of the Rover Controller's execute interface using Python type annotations before implementing either component. Write an integration test that exercises the Command Processor with a grid containing an obstacle. |

---

### RISK-03: Input validation gaps

| Field       | Description |
|-------------|-------------|
| Category    | Correctness |
| Probability | Low–Medium |
| Impact      | Medium |
| Description | The Command Processor is responsible for all input validation (ADR-004). Gaps — for example, failing to check that the starting position is not occupied by an obstacle, or accepting grid dimensions of zero — could allow invalid inputs to reach the Rover Controller or Mars Grid and cause undefined behaviour. |
| Mitigation  | Map each validation rule from Chapter 8 section 8.2 to a dedicated unit test for the Command Processor (QS-08). Treat the validation rules in section 8.2 as a checklist during implementation. |

---

### RISK-04: Responsibility boundary violations during implementation

| Field       | Description |
|-------------|-------------|
| Category    | Maintainability |
| Probability | Low–Medium |
| Impact      | Medium |
| Description | The architecture assigns movement rule calculation exclusively to the Rover Controller and terrain queries exclusively to the Mars Grid (ADR-002, ADR-003). During implementation there is a risk that wrapping logic or obstacle checks are added to the Rover Controller, or that movement deltas are calculated inside the Mars Grid, blurring the boundary and reducing independent testability. |
| Mitigation  | Use the component responsibility descriptions in Chapter 5 and the constraints in ADR-002 and ADR-003 as a review checklist. If a component requires knowledge it should not have, treat that as a design signal to re-examine the boundary rather than a reason to extend the component's scope. |

---

### RISK-05: CLI input format not yet defined

| Field       | Description |
|-------------|-------------|
| Category    | Correctness / Usability |
| Probability | Low |
| Impact      | Low–Medium |
| Description | The exact format for supplying position, orientation, grid dimensions, obstacle positions, and the command string via the CLI has been intentionally deferred (Chapter 5, section 5.4.1). If the format is defined inconsistently or ambiguously, the Command Processor's parsing logic and the operator's ability to invoke the system correctly will be affected. |
| Mitigation  | Define the CLI input format as the first implementation decision before writing any parsing code, and document it in the code or a README. Validate the format with an end-to-end test covering at least one successful run, one invalid input, and one obstacle scenario. |

---

### RISK-06: Availability of remote C4-PlantUML libraries for diagram generation

| Field       | Description |
|-------------|-------------|
| Category    | Documentation tooling |
| Probability | Low |
| Impact      | Low |
| Description | The C4 PlantUML diagrams (Chapters 3, 5, 7) include remote library files hosted on GitHub via `!include https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/...`. Chapter 6 uses standard PlantUML sequence diagrams and is not affected. If the remote URL is unavailable at diagram generation time, SVG rendering of the C4 diagrams will fail. This is a documentation tooling risk only; the application has no runtime dependency on these libraries or on network access. |
| Mitigation  | Use a local copy of the C4-PlantUML library files for diagram generation in offline or CI environments. The PlantUML stdlib can be bundled with the PlantUML JAR or vendored into the repository. |

---

## 11.3 Technical Debts

No implementation-related technical debt has been identified at the current
architecture-only stage. This section will be updated if debt is introduced
during implementation.

---

## 11.4 Intentional Architectural Limitations

The following limitations are accepted by design for the scope of the kata.
They are not technical debt; they reflect deliberate scoping decisions
documented in Chapter 3 (section 3.4) and Chapter 2.

### LIM-01: No persistent mission history

| Field            | Description |
|------------------|-------------|
| Description      | All rover and grid state is in-memory and discarded when the process exits (TC-4). There is no log of past runs, no replay capability, and no audit trail. |
| Accepted because | Persistence is explicitly out of scope for the kata (Chapter 3, section 3.4). |
| Resolution path  | If persistence becomes a requirement, a repository layer could be introduced between the Command Processor and a storage backend without changing the domain components. |

---

### LIM-02: Single rover only

| Field            | Description |
|------------------|-------------|
| Description      | The architecture supports exactly one rover per run. The Rover Controller holds the state of a single rover instance. There is no mechanism for multiple concurrent or sequential rovers on the same grid. |
| Accepted because | Multiple rovers are explicitly out of scope for the kata (Chapter 3, section 3.4). |
| Resolution path  | Supporting multiple rovers would require the Rover Controller to manage a collection of rover states, or multiple Rover Controller instances coordinated by the Command Processor. The Mars Grid interface would remain unchanged. |

---

### LIM-03: No graphical or web interface

| Field            | Description |
|------------------|-------------|
| Description      | The only user interface is a CLI. There is no visual representation of the grid, rover position, or obstacle layout. |
| Accepted because | A CLI is sufficient for the kata (TC-2). A graphical interface is explicitly out of scope (Chapter 3, section 3.4). |
| Resolution path  | A graphical or web interface could be added as a new interface layer alongside the CLI, calling the Command Processor through the same interface, without modifying the domain components. |

---

## 11.5 Deferred Implementation Decisions

The following decisions have not been made at the architecture level.
They must be resolved before or during implementation and do not constitute
technical debt.

### DEF-01: Exact CLI input format

| Field            | Description |
|------------------|-------------|
| Description      | The Command Processor receives raw CLI input and parses and validates it into typed domain values. The argument structure, encoding of obstacle positions, and separator conventions for that raw input have not been specified. The mapping from raw input to typed domain values is left to the implementation. |
| Deferred because | The format is an implementation detail that does not affect the domain architecture. Deferring it avoids premature constraint on the CLI design. |
| Resolution path  | Define the input format at the start of implementation and validate it with end-to-end tests (see RISK-05). |

---

### DEF-02: Concrete execution result data structure

| Field            | Description |
|------------------|-------------|
| Description      | The Rover Controller returns an execution result carrying final position, final orientation, and optional obstacle position. The concrete Python type or data structure used to represent this result — for example, a named tuple, dataclass, or plain tuple — has not been specified at the architecture level. |
| Deferred because | The choice of data structure is an implementation detail. The architecture defines what information the result must carry (Chapters 5 and 6) but not how it is represented in code. |
| Resolution path  | Define the result type using a Python type annotation before implementing the Rover Controller or Command Processor (see RISK-02). |

---

## 11.6 Summary

| ID      | Type                            | Priority | Status  |
|---------|---------------------------------|----------|---------|
| RISK-01 | Wrapping correctness            | High     | Open    |
| RISK-02 | Execution result data structure | Medium   | Open    |
| RISK-03 | Validation gaps                 | Medium   | Open    |
| RISK-04 | Responsibility boundary         | Medium   | Open    |
| RISK-05 | CLI input format undefined      | Low      | Open    |
| RISK-06 | Remote PlantUML library access  | Low      | Open    |
| LIM-01  | No persistence                  | —        | Accepted (intentional) |
| LIM-02  | Single rover                    | —        | Accepted (intentional) |
| LIM-03  | No GUI                          | —        | Accepted (intentional) |
| DEF-01  | CLI input format                | —        | Deferred               |
| DEF-02  | Execution result data structure | —        | Deferred               |
