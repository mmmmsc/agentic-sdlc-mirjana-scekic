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


def test_rover_be_003_1_s2_given_blocked_target_when_moving_then_no_commit():
    """ROVER-BE-003.1-S2: Obstacle check precedes state commit."""

    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation North, and a grid whose obstacle check is recorded
    class RecordingGrid:
        def __init__(self):
            self.checked_positions = []

        def wrap(self, position):
            return position

        def is_blocked(self, position):
            self.checked_positions.append(position)
            return position == Position(0, 1)

    fake_grid = RecordingGrid()
    rover = RoverController(Position(0, 0), Direction.N, fake_grid)

    # WHEN the Rover Controller attempts the move
    result = rover.execute([Command.F])

    # THEN the obstacle check was performed with the target (0, 1)
    # before the rover's position was updated
    assert fake_grid.checked_positions == [Position(0, 1)]

    # AND the rover's position remains (0, 0)
    assert result.position == Position(0, 0)
    assert result.direction == Direction.N

    # AND the returned obstacle position is (0, 1)
    assert result.obstacle == Position(0, 1)


def test_rover_be_003_1_s3_given_halt_on_first_when_commands_remain_then_stop():
    """ROVER-BE-003.1-S3: No remaining commands are attempted after a halt."""

    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation North, and a grid whose obstacle check is counted
    class RecordingGrid:
        def __init__(self):
            self.check_count = 0

        def wrap(self, position):
            return position

        def is_blocked(self, position):
            self.check_count += 1
            return position == Position(0, 1)

    fake_grid = RecordingGrid()
    rover = RoverController(Position(0, 0), Direction.N, fake_grid)

    # WHEN the command sequence F, F, F is executed
    result = rover.execute([Command.F, Command.F, Command.F])

    # THEN execution stops after the first blocked command:
    # the obstacle check ran exactly once, for the first F
    assert fake_grid.check_count == 1

    # AND the returned position is (0, 0) with obstacle (0, 1)
    assert result.position == Position(0, 0)
    assert result.direction == Direction.N
    assert result.obstacle == Position(0, 1)


def test_rover_be_003_1_s4_given_direct_construction_when_ff_f_then_result_obstacle():
    """ROVER-BE-003.1-S4: Rover Controller tested in isolation."""
    # GIVEN a Mars Grid constructed directly with an obstacle at (0, 2),
    # and the Rover Controller constructed directly at (0, 0) facing North
    grid = MarsGrid(width=10, height=10, obstacles={Position(0, 2)})
    rover = RoverController(Position(0, 0), Direction.N, grid)

    # WHEN the command sequence F, F, F is passed directly
    # to the Rover Controller, with no CLI or Command Processor involved
    result = rover.execute([Command.F, Command.F, Command.F])

    # THEN the returned result carries position (0, 1), orientation North,
    # and obstacle position (0, 2), with no subprocess or I/O setup
    assert result.position == Position(0, 1)
    assert result.direction == Direction.N
    assert result.obstacle == Position(0, 2)


def test_rover_be_001_1_s1_given_rover_facing_north_when_f_then_y_increments():
    """ROVER-BE-001.1-S1: F increments y-coordinate facing North."""
    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation North, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 0), Direction.N, grid)

    # WHEN the command F is passed to the Rover Controller
    result = rover.execute([Command.F])

    # THEN the returned position is (0, 1), orientation is North,
    # and the result indicates no obstacle
    assert result.position == Position(0, 1)
    assert result.direction == Direction.N
    assert result.obstacle is None


def test_rover_be_001_1_s2_given_rover_facing_north_when_b_then_y_decrements():
    """ROVER-BE-001.1-S2: B decrements y-coordinate facing North."""
    # GIVEN the Rover Controller is constructed with position (0, 2),
    # orientation North, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 2), Direction.N, grid)

    # WHEN the command B is passed to the Rover Controller
    result = rover.execute([Command.B])

    # THEN the returned position is (0, 1), orientation is North,
    # and the result indicates no obstacle
    assert result.position == Position(0, 1)
    assert result.direction == Direction.N
    assert result.obstacle is None


def test_rover_be_001_1_s3_given_rover_facing_east_when_f_then_x_increments():
    """ROVER-BE-001.1-S3: F increments x-coordinate facing East."""
    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation East, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 0), Direction.E, grid)

    # WHEN the command F is passed to the Rover Controller
    result = rover.execute([Command.F])

    # THEN the returned position is (1, 0), orientation is East,
    # and the result indicates no obstacle
    assert result.position == Position(1, 0)
    assert result.direction == Direction.E
    assert result.obstacle is None


def test_rover_be_001_1_s4_given_rover_facing_south_when_f_then_y_decrements():
    """ROVER-BE-001.1-S4: F decrements y-coordinate facing South."""
    # GIVEN the Rover Controller is constructed with position (0, 5),
    # orientation South, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 5), Direction.S, grid)

    # WHEN the command F is passed to the Rover Controller
    result = rover.execute([Command.F])

    # THEN the returned position is (0, 4), orientation is South,
    # and the result indicates no obstacle
    assert result.position == Position(0, 4)
    assert result.direction == Direction.S
    assert result.obstacle is None


def test_rover_be_001_1_s5_given_rover_facing_west_when_f_then_x_decrements():
    """ROVER-BE-001.1-S5: F decrements x-coordinate facing West."""
    # GIVEN the Rover Controller is constructed with position (5, 0),
    # orientation West, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(5, 0), Direction.W, grid)

    # WHEN the command F is passed to the Rover Controller
    result = rover.execute([Command.F])

    # THEN the returned position is (4, 0), orientation is West,
    # and the result indicates no obstacle
    assert result.position == Position(4, 0)
    assert result.direction == Direction.W
    assert result.obstacle is None


def test_rover_be_001_1_s6_given_rover_east_when_fb_then_orientation_unchanged():
    """ROVER-BE-001.1-S6: Orientation is unchanged by F and B commands."""
    # GIVEN the Rover Controller is constructed with position (3, 3),
    # orientation East, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(3, 3), Direction.E, grid)

    # WHEN the command sequence F, B is passed to the Rover Controller
    result = rover.execute([Command.F, Command.B])

    # THEN the returned position is (3, 3), orientation is East,
    # and the result indicates no obstacle
    assert result.position == Position(3, 3)
    assert result.direction == Direction.E
    assert result.obstacle is None


def test_rover_be_001_1_s7_given_rover_facing_east_when_b_then_x_decrements():
    """ROVER-BE-001.1-S7: B decrements x-coordinate facing East."""
    # GIVEN the Rover Controller is constructed with position (3, 3),
    # orientation East, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(3, 3), Direction.E, grid)

    # WHEN the command B is passed to the Rover Controller
    result = rover.execute([Command.B])

    # THEN the returned position is (2, 3), orientation is East,
    # and the result indicates no obstacle
    assert result.position == Position(2, 3)
    assert result.direction == Direction.E
    assert result.obstacle is None


def test_rover_be_001_1_s8_given_rover_facing_south_when_b_then_y_increments():
    """ROVER-BE-001.1-S8: B increments y-coordinate facing South."""
    # GIVEN the Rover Controller is constructed with position (3, 3),
    # orientation South, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(3, 3), Direction.S, grid)

    # WHEN the command B is passed to the Rover Controller
    result = rover.execute([Command.B])

    # THEN the returned position is (3, 4), orientation is South,
    # and the result indicates no obstacle
    assert result.position == Position(3, 4)
    assert result.direction == Direction.S
    assert result.obstacle is None


def test_rover_be_001_1_s9_given_rover_facing_west_when_b_then_x_increments():
    """ROVER-BE-001.1-S9: B increments x-coordinate facing West."""
    # GIVEN the Rover Controller is constructed with position (3, 3),
    # orientation West, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(3, 3), Direction.W, grid)

    # WHEN the command B is passed to the Rover Controller
    result = rover.execute([Command.B])

    # THEN the returned position is (4, 3), orientation is West,
    # and the result indicates no obstacle
    assert result.position == Position(4, 3)
    assert result.direction == Direction.W
    assert result.obstacle is None


def test_rover_be_001_1_s10_given_direct_construction_when_f_north_then_moves():
    """ROVER-BE-001.1-S10: Rover Controller tested in isolation."""
    # GIVEN a 10 x 10 Mars Grid instance is constructed directly with no obstacles
    # and the Rover Controller is constructed directly with position (0, 0)
    # and orientation North, with no CLI or Command Processor involved
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 0), Direction.N, grid)

    # WHEN the command F is passed directly to the Rover Controller
    result = rover.execute([Command.F])

    # THEN the returned position is (0, 1), orientation is North,
    # and no subprocess interaction or I/O setup is required
    assert result.position == Position(0, 1)
    assert result.direction == Direction.N
    assert result.obstacle is None


def test_rover_be_002_1_s2_given_rover_facing_east_when_r_then_faces_south():
    """ROVER-BE-002.1-S2: R rotates East to South."""
    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation East, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 0), Direction.E, grid)

    # WHEN the command R is passed to the Rover Controller
    result = rover.execute([Command.R])

    # THEN the returned orientation is South, position is (0, 0),
    # and the result indicates no obstacle
    assert result.direction == Direction.S
    assert result.position == Position(0, 0)
    assert result.obstacle is None


def test_rover_be_002_1_s3_given_rover_facing_south_when_r_then_faces_west():
    """ROVER-BE-002.1-S3: R rotates South to West."""
    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation South, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 0), Direction.S, grid)

    # WHEN the command R is passed to the Rover Controller
    result = rover.execute([Command.R])

    # THEN the returned orientation is West, position is (0, 0),
    # and the result indicates no obstacle
    assert result.direction == Direction.W
    assert result.position == Position(0, 0)
    assert result.obstacle is None


def test_rover_be_002_1_s4_given_rover_facing_west_when_r_then_faces_north():
    """ROVER-BE-002.1-S4: R rotates West to North."""
    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation West, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 0), Direction.W, grid)

    # WHEN the command R is passed to the Rover Controller
    result = rover.execute([Command.R])

    # THEN the returned orientation is North, position is (0, 0),
    # and the result indicates no obstacle
    assert result.direction == Direction.N
    assert result.position == Position(0, 0)
    assert result.obstacle is None


def test_rover_be_002_1_s5_given_rover_facing_north_when_l_then_faces_west():
    """ROVER-BE-002.1-S5: L rotates North to West."""
    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation North, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 0), Direction.N, grid)

    # WHEN the command L is passed to the Rover Controller
    result = rover.execute([Command.L])

    # THEN the returned orientation is West, position is (0, 0),
    # and the result indicates no obstacle
    assert result.direction == Direction.W
    assert result.position == Position(0, 0)
    assert result.obstacle is None


def test_rover_be_002_1_s6_given_rover_facing_west_when_l_then_faces_south():
    """ROVER-BE-002.1-S6: L rotates West to South."""
    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation West, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 0), Direction.W, grid)

    # WHEN the command L is passed to the Rover Controller
    result = rover.execute([Command.L])

    # THEN the returned orientation is South, position is (0, 0),
    # and the result indicates no obstacle
    assert result.direction == Direction.S
    assert result.position == Position(0, 0)
    assert result.obstacle is None


def test_rover_be_002_1_s7_given_rover_facing_south_when_l_then_faces_east():
    """ROVER-BE-002.1-S7: L rotates South to East."""
    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation South, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 0), Direction.S, grid)

    # WHEN the command L is passed to the Rover Controller
    result = rover.execute([Command.L])

    # THEN the returned orientation is East, position is (0, 0),
    # and the result indicates no obstacle
    assert result.direction == Direction.E
    assert result.position == Position(0, 0)
    assert result.obstacle is None


def test_rover_be_002_1_s8_given_rover_facing_east_when_l_then_faces_north():
    """ROVER-BE-002.1-S8: L rotates East to North."""
    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation East, and a 10 x 10 Mars Grid with no obstacles
    grid = MarsGrid(width=10, height=10, obstacles=set())
    rover = RoverController(Position(0, 0), Direction.E, grid)

    # WHEN the command L is passed to the Rover Controller
    result = rover.execute([Command.L])

    # THEN the returned orientation is North, position is (0, 0),
    # and the result indicates no obstacle
    assert result.direction == Direction.N
    assert result.position == Position(0, 0)
    assert result.obstacle is None


def test_rover_be_002_1_s9_given_rover_north_when_lr_then_grid_not_called():
    """ROVER-BE-002.1-S9: Rotation commands do not invoke the Mars Grid."""

    # GIVEN the Rover Controller is constructed with position (0, 0),
    # orientation North, and a recording grid that tracks calls
    class RecordingGrid:
        def __init__(self):
            self.wrap_calls = 0
            self.blocked_calls = 0

        def wrap(self, position):
            self.wrap_calls += 1
            return position

        def is_blocked(self, position):
            self.blocked_calls += 1
            return False

    fake_grid = RecordingGrid()
    rover = RoverController(Position(0, 0), Direction.N, fake_grid)

    # WHEN the command sequence L, R is passed to the Rover Controller
    result = rover.execute([Command.L, Command.R])

    # THEN the Mars Grid's wrap and obstacle-check queries are not called
    assert fake_grid.wrap_calls == 0
    assert fake_grid.blocked_calls == 0

    # AND the returned position is (0, 0) and orientation is North
    assert result.position == Position(0, 0)
    assert result.direction == Direction.N


def test_grid_be_002_2_s1_given_obstacle_at_wrapped_cell_when_f_south_then_blocked():
    """GRID-BE-002.2-S1: Wrapped coordinate is passed to the obstacle check."""

    # GIVEN a Mars Grid with dimensions 5 x 5 and an obstacle at (0, 4),
    # and the Rover Controller at (0, 0) facing South
    class RecordingGrid:
        def __init__(self):
            self.wrap_calls = []
            self.blocked_calls = []

        def wrap(self, position):
            self.wrap_calls.append(position)
            return Position(position.x % 5, position.y % 5)

        def is_blocked(self, position):
            self.blocked_calls.append(position)
            return position == Position(0, 4)

    fake_grid = RecordingGrid()
    rover = RoverController(Position(0, 0), Direction.S, fake_grid)

    # WHEN the Rover Controller executes command F
    result = rover.execute([Command.F])

    # THEN the wrap query is called with raw target (0, -1)
    assert fake_grid.wrap_calls == [Position(0, -1)]

    # AND the obstacle-check query is called with the wrapped coordinate (0, 4),
    # not with the raw (0, -1)
    assert fake_grid.blocked_calls == [Position(0, 4)]

    # AND the Mars Grid reports (0, 4) as blocked
    # AND the rover halts at (0, 0)
    assert result.position == Position(0, 0)
    assert result.direction == Direction.S
    assert result.obstacle == Position(0, 4)


def test_grid_be_002_2_s2_given_no_obstacle_at_wrapped_cell_when_f_south_then_moves():
    """GRID-BE-002.2-S2: Obstacle check on a wrapped free cell returns unblocked."""

    # GIVEN a Mars Grid with dimensions 5 x 5 and no obstacles,
    # and the Rover Controller at (0, 0) facing South
    class RecordingGrid:
        def __init__(self):
            self.wrap_calls = []
            self.blocked_calls = []

        def wrap(self, position):
            self.wrap_calls.append(position)
            return Position(position.x % 5, position.y % 5)

        def is_blocked(self, position):
            self.blocked_calls.append(position)
            return False

    fake_grid = RecordingGrid()
    rover = RoverController(Position(0, 0), Direction.S, fake_grid)

    # WHEN the Rover Controller executes command F
    result = rover.execute([Command.F])

    # THEN the wrap query is called with raw target (0, -1)
    assert fake_grid.wrap_calls == [Position(0, -1)]

    # AND the obstacle-check query is called with the wrapped coordinate (0, 4)
    assert fake_grid.blocked_calls == [Position(0, 4)]

    # AND the Mars Grid reports (0, 4) as unblocked
    # AND the rover moves to (0, 4)
    assert result.position == Position(0, 4)
    assert result.direction == Direction.S
    assert result.obstacle is None
