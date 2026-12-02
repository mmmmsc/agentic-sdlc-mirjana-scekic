"""Domain concepts shared by the Mars Rover components (architecture 5.6)."""

from dataclasses import dataclass
from enum import Enum


class Direction(Enum):
    """Cardinal orientation of the rover."""

    N = "N"
    E = "E"
    S = "S"
    W = "W"


class Command(Enum):
    """Single rover instruction."""

    F = "F"
    B = "B"
    L = "L"
    R = "R"


@dataclass(frozen=True)
class Position:
    """An (x, y) coordinate on the grid."""

    x: int
    y: int


@dataclass(frozen=True)
class ExecutionResult:
    """Final rover state and the blocking obstacle, if any."""

    position: Position
    direction: Direction
    obstacle: Position | None = None
