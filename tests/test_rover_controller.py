"""Rover Controller tests: ROVER-BE-001.1, ROVER-BE-002.1, ROVER-BE-003.1."""

from mars_rover.domain import Command, Direction, Position
from mars_rover.mars_grid import MarsGrid
from mars_rover.rover_controller import RoverController


def test_rover_be_002_1_s1_given_rover_facing_north_when_r_then_faces_east():
    """ROVER-BE-002.1-S1: R rotates North to East."""
    # GIVEN a rover at (0, 0) facing North on a 10 x 10 grid without obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 0), Direction.N, grid)

    # WHEN the command R is executed
    result = rover.execute([Command.R])

    # THEN the rover faces East, stays at (0, 0) and reports no obstacle
    assert result.direction == Direction.E
    assert result.position == Position(0, 0)
    assert result.obstacle is None


def test_rover_be_003_1_s1_given_obstacle_mid_sequence_when_executing_then_halt():
    """ROVER-BE-003.1-S1: Halt mid-sequence and preserve last valid state."""
    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation North, and a 10 x 10 Mars Grid with an obstacle at (0, 2)
    grid = MarsGrid(width=10, height=10, obstacles={Position(0, 2)})
    rover = RoverController(Position(0, 0), Direction.N, grid)

    # WHEN the command sequence F, F, F is executed
    result = rover.execute([Command.F, Command.F, Command.F])

    # THEN the first F moved the rover to (0, 1) and the second F is blocked:
    # the returned position is (0, 1), orientation North,
    # and the obstacle position is (0, 2); the third F is never attempted
    assert result.position == Position(0, 1)
    assert result.direction == Direction.N
    assert result.obstacle == Position(0, 2)
