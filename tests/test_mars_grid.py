"""Mars Grid tests for ROVER-STORY-003 (obstacle queries)."""

from mars_rover.domain import Position
from mars_rover.mars_grid import MarsGrid


def test_rover_be_003_2_s1_given_obstacle_at_0_2_when_queried_then_blocked():
    """ROVER-BE-003.2-S1: Obstacle query returns blocked for an obstacle position."""
    # GIVEN a Mars Grid with dimensions 10 x 10 and an obstacle at (0, 2)
    grid = MarsGrid(width=10, height=10, obstacles={Position(0, 2)})

    # WHEN the obstacle-check query is called with position (0, 2)
    blocked = grid.is_blocked(Position(0, 2))

    # THEN the Mars Grid reports the cell is blocked
    assert blocked is True
