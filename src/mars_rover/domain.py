"""Domain concepts shared by the Mars Rover components (architecture 5.6).

Implements: COMMAND-BE-001.1-S1, COMMAND-BE-001.2-S1, ROVER-BE-002.1-S1.
"""

from dataclasses import dataclass
from enum import Enum


class Direction(Enum):
    """Cardinal orientation of the rover.

    Serves: COMMAND-BE-001.2-S1, ROVER-BE-002.1-S1.
    """

    N = "N"
    E = "E"
    S = "S"
    W = "W"


class Command(Enum):
    """Single rover instruction.

    Serves: COMMAND-BE-001.1-S1, COMMAND-BE-001.2-S1.
    """

    F = "F"
    B = "B"
    L = "L"
    R = "R"


@dataclass(frozen=True)
class Position:
    """An (x, y) coordinate on the grid.

    Serves: COMMAND-BE-001.2-S1, ROVER-BE-002.1-S1.
    """

    x: int
    y: int


@dataclass(frozen=True)
class ExecutionResult:
    """Final rover state and the blocking obstacle, if any.

    Serves: COMMAND-BE-001.2-S1, ROVER-BE-002.1-S1.
    """

    position: Position
    direction: Direction
    obstacle: Position | None = None
