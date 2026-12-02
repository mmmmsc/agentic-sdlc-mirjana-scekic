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
