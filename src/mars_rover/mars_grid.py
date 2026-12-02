"""Mars Grid: terrain dimensions and obstacle positions (architecture 5.4.4)."""

from mars_rover.domain import Position


class MarsGrid:
    """Terrain of the rover: grid dimensions and obstacle positions."""

    def __init__(self, width: int, height: int, obstacles: set[Position]) -> None:
        self.width = width
        self.height = height
        self.obstacles = frozenset(obstacles)
