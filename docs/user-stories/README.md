# Mars Rover — User Story Inventory

## Domain Inventory

| Domain | Bounded Context | Component |
|--------|----------------|-----------|
| COMMAND | Input parsing, validation, execution orchestration | Command Processor |
| ROVER | Rover state, movement rules, rotation | Rover Controller |
| GRID | Terrain, boundary wrapping, obstacle detection | Mars Grid |

The CLI interface layer carries no domain logic and is not a separate story
domain. CLI behaviour is covered by FE sub-stories within the domain that
owns the corresponding interaction.

---

## Prioritized Story Inventory

### Core Stories — 2 of 10 (20%)

These two stories represent the central runnable behaviour of the system.
Every other story either enables them (configuration, validation) or
extends them (wrapping, obstacle detection, reporting). Delivering them
first returns the majority of observable system value.

| # | Story ID | Title | Domain File | Status |
|---|----------|-------|-------------|--------|
| 1 | [COMMAND-STORY-001](command.md#command-story-001---execute-command-sequence) | Execute command sequence | command.md | Approved |
| 2 | [ROVER-STORY-003](rover.md#rover-story-003---halt-on-obstacle) | Halt on obstacle | rover.md | Approved |

**Why these are Core:**

- **COMMAND-STORY-001** — the top-level behaviour the operator interacts
  with: submit a command sequence, receive a final rover state. It
  exercises the full pipeline (Command Processor → Rover Controller →
  Mars Grid) and is the primary delivery of user value.
- **ROVER-STORY-003** — obstacle detection and halt is a defining kata
  rule of equal standing to command execution. The Rover Controller must
  detect a blocked cell, stop before entering it, preserve the last valid
  state, and return the obstacle position (FR-5, FR-6, §6.4). A Mars
  Rover implementation without this behaviour is incomplete by the kata
  specification, regardless of how well it handles unobstructed movement.

### Supporting Stories — 8 of 10 (80%)

| # | Story ID | Title | Domain File | Status |
|---|----------|-------|-------------|--------|
| 3 | [COMMAND-STORY-002](command.md#command-story-002---configure-initial-rover-state) | Configure initial rover state | command.md | Approved |
| 4 | [ROVER-STORY-001](rover.md#rover-story-001---move-rover-forward-and-backward) | Move rover forward and backward | rover.md | Approved |
| 5 | [ROVER-STORY-002](rover.md#rover-story-002---rotate-rover-left-and-right) | Rotate rover left and right | rover.md | Approved |
| 6 | [GRID-STORY-001](grid.md#grid-story-001---wrap-grid-boundaries) | Wrap grid boundaries | grid.md | Approved |
| 7 | [GRID-STORY-002](grid.md#grid-story-002---configure-terrain-and-detect-blocked-cells) | Configure terrain and detect blocked cells | grid.md | Approved |
| 8 | [COMMAND-STORY-003](command.md#command-story-003---validate-command-sequence) | Validate command sequence | command.md | Approved |
| 9 | [COMMAND-STORY-004](command.md#command-story-004---validate-grid-and-starting-parameters) | Validate grid and starting parameters | command.md | Approved |
| 10 | [COMMAND-STORY-005](command.md#command-story-005---report-execution-results) | Report execution results | command.md | Approved |

---

## Progress Metrics

| Metric | Count |
|--------|-------|
| Total original stories | 10 |
| Core stories | 2 (20%) |
| Supporting stories | 8 (80%) |
| Approved stories / total | 10 / 10 |
| Approved Core / total Core | 2 / 2 (100%) |
| Approved Supporting / total Supporting | 8 / 8 (100%) |

**Weighted Pareto Progress:** 100%

> Formula: `80 × approved_core / total_core + 20 × approved_supporting / total_supporting`
> `80 × 2/2 + 20 × 8/8 = 80 + 20 = 100%`
>
> This metric describes requirements documentation progress, not implemented functionality or passed tests.

---

## Domain Files

| File | Domain | Stories |
|------|--------|---------|
| [command.md](command.md) | COMMAND — Command Processor | COMMAND-STORY-001 through COMMAND-STORY-005 |
| [rover.md](rover.md) | ROVER — Rover Controller | ROVER-STORY-001, ROVER-STORY-002, ROVER-STORY-003 |
| [grid.md](grid.md) | GRID — Mars Grid | GRID-STORY-001, GRID-STORY-002 |

---

## Infrastructure Applicability (all domains)

| Area | Applicability | Rationale |
|------|--------------|-----------|
| Deployment and execution | Applicable | Local Python 3.12 CLI, no build step (§7.3, §7.5) |
| Data store / state management | Applicable — in-memory only | All state held in memory per run; no persistence between runs (TC-4, §7.6, §8.8) |
| Event handling / messaging | Not applicable | Synchronous single-process application; no message broker, queue, or async infrastructure (§7.7) |
| Monitoring and observability | Applicable — stdout and stderr | Normal results to stdout; validation errors to stderr (§8.4) |
