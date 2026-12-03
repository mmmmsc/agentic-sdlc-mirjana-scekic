"""Mars Grid tests for ROVER-STORY-003 (obstacle queries)."""

from mars_rover.domain import Command, Direction, Position
from mars_rover.mars_grid import MarsGrid
from mars_rover.rover_controller import RoverController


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


def test_rover_be_003_2_s4_given_south_move_off_edge_when_wrapped_then_blocked():
    """ROVER-BE-003.2-S4: Wrapping is applied before the obstacle check."""
    # GIVEN a Mars Grid with dimensions 5 x 5 and an obstacle at (0, 4),
    # and the rover at (0, 0) facing South
    grid = MarsGrid(width=5, height=5, obstacles={Position(0, 4)})
    rover = RoverController(Position(0, 0), Direction.S, grid)

    # WHEN the rover executes command F, which computes the raw target (0, -1)
    # and calls the wrap query, then the obstacle-check query
    wrapped = grid.wrap(Position(0, -1))
    result = rover.execute([Command.F])

    # THEN the wrap query returns (0, 4)
    assert wrapped == Position(0, 4)

    # AND the obstacle-check query reports (0, 4) as blocked
    assert grid.is_blocked(wrapped) is True

    # AND the rover halts at (0, 0) and reports obstacle at (0, 4)
    assert result.position == Position(0, 0)
    assert result.direction == Direction.S
    assert result.obstacle == Position(0, 4)


def test_grid_be_001_1_s1_given_5x5_grid_when_wrap_y_minus_1_then_returns_0_4():
    """GRID-BE-001.1-S1: y below zero wraps to maximum y."""
    # GIVEN a Mars Grid constructed with dimensions 5 x 5 and no obstacles
    grid = MarsGrid(width=5, height=5, obstacles=set())

    # WHEN the wrap query is called with the raw target position (0, -1)
    result = grid.wrap(Position(0, -1))

    # THEN the returned position is (0, 4)
    assert result == Position(0, 4)


def test_grid_be_001_1_s2_given_5x5_grid_when_wrap_y_equals_height_then_returns_0_0():
    """GRID-BE-001.1-S2: y equal to height wraps to zero."""
    # GIVEN a Mars Grid constructed with dimensions 5 x 5 and no obstacles
    grid = MarsGrid(width=5, height=5, obstacles=set())

    # WHEN the wrap query is called with the raw target position (0, 5)
    result = grid.wrap(Position(0, 5))

    # THEN the returned position is (0, 0)
    assert result == Position(0, 0)


def test_grid_be_001_1_s3_given_5x5_grid_when_wrap_x_minus_1_then_returns_4_0():
    """GRID-BE-001.1-S3: x below zero wraps to maximum x."""
    # GIVEN a Mars Grid constructed with dimensions 5 x 5 and no obstacles
    grid = MarsGrid(width=5, height=5, obstacles=set())

    # WHEN the wrap query is called with the raw target position (-1, 0)
    result = grid.wrap(Position(-1, 0))

    # THEN the returned position is (4, 0)
    assert result == Position(4, 0)


def test_grid_be_001_1_s4_given_5x5_grid_when_wrap_x_equals_width_then_returns_0_0():
    """GRID-BE-001.1-S4: x equal to width wraps to zero."""
    # GIVEN a Mars Grid constructed with dimensions 5 x 5 and no obstacles
    grid = MarsGrid(width=5, height=5, obstacles=set())

    # WHEN the wrap query is called with the raw target position (5, 0)
    result = grid.wrap(Position(5, 0))

    # THEN the returned position is (0, 0)
    assert result == Position(0, 0)


def test_grid_be_001_1_s5_given_5x5_grid_when_wrap_in_bounds_then_unchanged():
    """GRID-BE-001.1-S5: In-bounds coordinate is returned unchanged."""
    # GIVEN a Mars Grid constructed with dimensions 5 x 5 and no obstacles
    grid = MarsGrid(width=5, height=5, obstacles=set())

    # WHEN the wrap query is called with the raw target position (2, 3)
    result = grid.wrap(Position(2, 3))

    # THEN the returned position is (2, 3)
    assert result == Position(2, 3)


def test_grid_be_001_1_s6_given_direct_construction_when_wrap_called_then_no_io():
    """GRID-BE-001.1-S6: Mars Grid tested in isolation from Rover Controller and CLI."""
    # GIVEN a Mars Grid instance is constructed directly with dimensions 5 x 5
    # and no obstacles; no Rover Controller, Command Processor, or CLI is involved
    grid = MarsGrid(width=5, height=5, obstacles=set())

    # WHEN the wrap query is called directly with position (0, -1)
    result = grid.wrap(Position(0, -1))

    # THEN the returned position is (0, 4);
    # no subprocess interaction or I/O setup is required
    assert result == Position(0, 4)


def test_grid_be_002_1_s1_given_obstacle_at_0_2_when_queried_then_blocked():
    """GRID-BE-002.1-S1: Obstacle query returns blocked for a declared obstacle."""
    # GIVEN a Mars Grid constructed with dimensions 10 x 10
    # and an obstacle at position (0, 2)
    grid = MarsGrid(width=10, height=10, obstacles={Position(0, 2)})

    # WHEN the obstacle-check query is called with position (0, 2)
    result = grid.is_blocked(Position(0, 2))

    # THEN the Mars Grid reports the cell is blocked
    assert result is True


def test_grid_be_002_1_s2_given_obstacle_at_0_2_when_queried_0_1_then_unblocked():
    """GRID-BE-002.1-S2: Obstacle query returns unblocked for a free position."""
    # GIVEN a Mars Grid constructed with dimensions 10 x 10
    # and an obstacle at position (0, 2)
    grid = MarsGrid(width=10, height=10, obstacles={Position(0, 2)})

    # WHEN the obstacle-check query is called with position (0, 1)
    result = grid.is_blocked(Position(0, 1))

    # THEN the Mars Grid reports the cell is unblocked
    assert result is False


def test_grid_be_002_1_s3_given_two_obstacles_when_queried_twice_then_set_unchanged():
    """GRID-BE-002.1-S3: Obstacle query does not modify the obstacle set."""
    # GIVEN a Mars Grid constructed with dimensions 10 x 10
    # and obstacles at (0, 2) and (3, 4)
    grid = MarsGrid(width=10, height=10, obstacles={Position(0, 2), Position(3, 4)})

    # WHEN the obstacle-check query is called with position (0, 2),
    # then called again with position (0, 2)
    first = grid.is_blocked(Position(0, 2))
    second = grid.is_blocked(Position(0, 2))

    # THEN both queries return blocked
    assert first is True
    assert second is True

    # AND the obstacle set still contains exactly (0, 2) and (3, 4)
    assert grid.obstacles == frozenset({Position(0, 2), Position(3, 4)})


def test_grid_be_002_1_s4_given_direct_construction_when_queried_then_no_io():
    """GRID-BE-002.1-S4: Mars Grid tested in isolation from Rover Controller and CLI."""
    # GIVEN a Mars Grid instance is constructed directly with dimensions 10 x 10
    # and an obstacle at (0, 2); no Rover Controller, Command Processor,
    # or CLI is involved
    grid = MarsGrid(width=10, height=10, obstacles={Position(0, 2)})

    # WHEN the obstacle-check query is called directly with position (0, 2)
    result = grid.is_blocked(Position(0, 2))

    # THEN the Mars Grid reports the cell is blocked;
    # no subprocess interaction or I/O setup is required
    assert result is True
