"""Mars Grid: terrain dimensions and obstacle positions (architecture 5.4.4).

Implements: COMMAND-BE-001.2-S1 (grid initialised by the Command Processor).
"""

from mars_rover.domain import Position


class MarsGrid:
    """Terrain of the rover: grid dimensions and obstacle positions.

    Serves: COMMAND-BE-001.2-S1, ROVER-BE-002.1-S1.
    """

    def __init__(self, width: int, height: int, obstacles: set[Position]) -> None:
        """Initialize grid with dimensions and obstacle positions.

        Serves: COMMAND-BE-001.2-S1.
        """
        self.width = width
        self.height = height
        self.obstacles = frozenset(obstacles)

    def is_blocked(self, position: Position) -> bool:
        """Answer whether the given cell is occupied by an obstacle.

        Serves: ROVER-INFRA-003.1-S1.
        """
        return position in self.obstacles
