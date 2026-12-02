"""Mars Grid: terrain dimensions and obstacle positions (architecture 5.4.4).

Implements: GRID-BE-001.1, GRID-BE-002.1, GRID-BE-002.2.
"""

from mars_rover.domain import Position


class MarsGrid:
    """Terrain of the rover: grid dimensions and obstacle positions.

    Serves: GRID-BE-001.1, GRID-BE-002.1, GRID-BE-002.2,
    ROVER-BE-001.1, ROVER-BE-002.1, ROVER-BE-003.1,
    ROVER-BE-003.2.
    """

    def __init__(self, width: int, height: int, obstacles: set[Position]) -> None:
        """Initialize grid with dimensions and obstacle positions.

        Serves: GRID-BE-001.1, GRID-BE-002.1, COMMAND-BE-002.3.
        """
        self.width = width
        self.height = height
        self.obstacles = frozenset(obstacles)
