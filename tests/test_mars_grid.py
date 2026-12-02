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


def test_rover_be_003_2_s2_given_free_cell_when_queried_then_clear():
    """ROVER-BE-003.2-S2: Obstacle query returns clear for a free position."""
    # GIVEN a Mars Grid with dimensions 10 x 10 and an obstacle at (0, 2)
    grid = MarsGrid(width=10, height=10, obstacles={Position(0, 2)})

    # WHEN the obstacle-check query is called with position (0, 1)
    blocked = grid.is_blocked(Position(0, 1))

    # THEN the Mars Grid reports the cell is clear
    assert blocked is False


def test_rover_be_003_2_s3_given_obstacle_query_when_repeated_then_state_unchanged():
    """ROVER-BE-003.2-S3: Mars Grid state is unchanged after an obstacle query."""
    # GIVEN a Mars Grid with dimensions 10 x 10 and an obstacle at (0, 2)
    grid = MarsGrid(width=10, height=10, obstacles={Position(0, 2)})

    # WHEN the obstacle-check query is called with position (0, 2)
    first = grid.is_blocked(Position(0, 2))

    # THEN the Mars Grid still reports (0, 2) as blocked on a subsequent query
    second = grid.is_blocked(Position(0, 2))
    assert first is True
    assert second is True

    # AND no obstacle position is added or removed as a result of the query
    assert grid.obstacles == frozenset({Position(0, 2)})
