"""Domain concepts shared by the Mars Rover components (architecture 5.6).

Implements: ROVER-BE-001.1, ROVER-BE-002.1, ROVER-BE-003.1, ROVER-BE-003.2,
GRID-BE-001.1, GRID-BE-002.1, COMMAND-BE-001.1, COMMAND-BE-001.2.
"""

from dataclasses import dataclass
from enum import Enum


class Direction(Enum):
    """Cardinal orientation of the rover.

    Serves: ROVER-BE-001.1, ROVER-BE-002.1, ROVER-BE-003.1,
    COMMAND-BE-001.1, COMMAND-BE-002.1.
    """

    N = "N"
    E = "E"
    S = "S"
    W = "W"


class Command(Enum):
    """Single rover instruction.

    Serves: COMMAND-BE-001.1, COMMAND-BE-001.2.
    """

    F = "F"
    B = "B"
    L = "L"
    R = "R"


@dataclass(frozen=True)
class Position:
    """An (x, y) coordinate on the grid.

    Serves: ROVER-BE-001.1, ROVER-BE-002.1, ROVER-BE-003.1,
    ROVER-BE-003.2, GRID-BE-001.1, GRID-BE-002.1,
    COMMAND-BE-002.1, COMMAND-BE-002.2.
    """

    x: int
    y: int


@dataclass(frozen=True)
class ExecutionResult:
    """Final rover state and the blocking obstacle, if any.

    Serves: ROVER-BE-001.1, ROVER-BE-002.1, ROVER-BE-003.1,
    COMMAND-BE-001.2.
    """

    position: Position
    direction: Direction
    obstacle: Position | None = None
