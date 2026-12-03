"""Command Processor tests for COMMAND-STORY-001."""

import pytest

from mars_rover.command_processor import CommandProcessor
from mars_rover.domain import Command, Direction, ExecutionResult, Position


def test_command_be_001_1_s1_given_valid_params_when_parsing_then_commands_parsed():
    """COMMAND-BE-001.1-S1: Parse a valid command sequence."""
    # GIVEN a valid command string
    command_string = "FFRFF"

    # WHEN the Command Processor parses the input
    processor = CommandProcessor()
    parsed_commands = processor.parse_commands(command_string)

    # THEN validation succeeds and commands are parsed
    assert parsed_commands == [
        Command.F,
        Command.F,
        Command.R,
        Command.F,
        Command.F,
    ], "Command sequence should be parsed in original order"


def test_command_be_001_1_s2_given_invalid_command_when_validating_then_error():
    """COMMAND-BE-001.1-S2: Reject an invalid command sequence."""
    # GIVEN an invalid command string with an unknown character
    command_string = "FXF"

    # WHEN the Command Processor validates the input
    processor = CommandProcessor()

    # THEN a validation error is raised
    with pytest.raises(ValueError):
        processor.parse_commands(command_string)


def test_command_be_001_2_s1_given_validated_state_when_executing_then_delegated():
    """COMMAND-BE-001.2-S1: Initialize components and execute commands."""
    # GIVEN validated starting parameters
    start_position = Position(0, 0)
    start_direction = Direction.N
    grid_width = 10
    grid_height = 10
    obstacles = set()
    command_string = "FFRFF"

    # WHEN the Command Processor orchestrates execution
    processor = CommandProcessor()
    result = processor.execute(
        start_position,
        start_direction,
        grid_width,
        grid_height,
        obstacles,
        command_string,
    )

    # THEN the result contains position (2, 2), orientation E, and no obstacle
    assert isinstance(result, ExecutionResult)
    assert result.position == Position(2, 2)
    assert result.direction == Direction.E
    assert result.obstacle is None


def test_command_be_002_1_s1_given_valid_position_and_orientation_when_validating_then_accepted():  # noqa: E501
    """COMMAND-BE-002.1-S1: Valid position and orientation pass validation."""
    # GIVEN grid dimensions 10 x 10, no obstacles, starting position
    # (0, 0) and starting orientation N
    start_position = Position(0, 0)
    start_direction = Direction.N
    grid_width = 10
    grid_height = 10
    obstacles = set()

    # WHEN the Command Processor validates the starting state
    processor = CommandProcessor()
    result = processor.execute(
        start_position,
        start_direction,
        grid_width,
        grid_height,
        obstacles,
        "F",
    )

    # THEN validation succeeds and the position (0, 0) and
    # orientation N are accepted as the initial rover state
    assert result.position == Position(0, 1)
    assert result.direction == Direction.N
    assert result.obstacle is None


def test_command_be_002_1_s2_given_negative_coordinate_when_validating_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-002.1-S2: Negative starting coordinate is rejected."""
    # GIVEN grid dimensions 10 x 10, no obstacles, starting position
    # (-1, 0) and starting orientation N
    import mars_rover.command_processor as cp

    constructions = []

    class FakeComponent:
        def __init__(self, *args, **kwargs):
            constructions.append(args)

        def execute(self, commands):
            raise AssertionError("commands must not execute on invalid state")

    monkeypatch.setattr(cp, "MarsGrid", FakeComponent)
    monkeypatch.setattr(cp, "RoverController", FakeComponent)

    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the starting state
    # THEN a validation error is reported for the out-of-range
    # coordinate and the Rover Controller is not constructed
    with pytest.raises(ValueError) as exc_info:
        processor.execute(
            Position(-1, 0),
            Direction.N,
            10,
            10,
            set(),
            "F",
        )

    assert "-1" in str(exc_info.value)
    assert constructions == [], "Rover Controller must not be constructed"


def test_command_be_002_1_s3_given_position_outside_grid_when_validating_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-002.1-S3: Starting position outside grid width is rejected."""
    # GIVEN grid dimensions 5 x 5, no obstacles, starting position (5, 0)
    # and starting orientation N
    import mars_rover.command_processor as cp

    constructions = []

    class FakeComponent:
        def __init__(self, *args, **kwargs):
            constructions.append(args)

        def execute(self, commands):
            raise AssertionError("commands must not execute on invalid state")

    monkeypatch.setattr(cp, "MarsGrid", FakeComponent)
    monkeypatch.setattr(cp, "RoverController", FakeComponent)

    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the starting state
    # THEN a validation error is reported for the out-of-bounds
    # position and the Rover Controller is not constructed
    with pytest.raises(ValueError) as exc_info:
        processor.execute(
            Position(5, 0),
            Direction.N,
            5,
            5,
            set(),
            "F",
        )

    assert "5" in str(exc_info.value)
    assert constructions == [], "Rover Controller must not be constructed"


def test_command_be_002_1_s4_given_unrecognised_orientation_when_validating_then_rejected(  # noqa: E501
    monkeypatch,
):
    """COMMAND-BE-002.1-S4: Starting orientation not in {N, E, S, W} is rejected."""
    # GIVEN grid dimensions 10 x 10, no obstacles, starting position (0, 0)
    # and starting orientation X
    import mars_rover.command_processor as cp

    constructions = []

    class FakeComponent:
        def __init__(self, *args, **kwargs):
            constructions.append(args)

        def execute(self, commands):
            raise AssertionError("commands must not execute on invalid state")

    monkeypatch.setattr(cp, "MarsGrid", FakeComponent)
    monkeypatch.setattr(cp, "RoverController", FakeComponent)

    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the starting state
    # THEN a validation error is reported for the unrecognised
    # orientation and the Rover Controller is not constructed
    with pytest.raises(ValueError) as exc_info:
        processor.execute(
            Position(0, 0),
            "X",
            10,
            10,
            set(),
            "F",
        )

    assert "X" in str(exc_info.value)
    assert constructions == [], "Rover Controller must not be constructed"


def test_command_be_002_1_s5_given_start_on_obstacle_when_validating_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-002.1-S5: Starting position on an obstacle is rejected."""
    # GIVEN grid dimensions 10 x 10, an obstacle at position (2, 3),
    # starting position (2, 3) and starting orientation N
    import mars_rover.command_processor as cp

    constructions = []

    class FakeComponent:
        def __init__(self, *args, **kwargs):
            constructions.append(args)

        def execute(self, commands):
            raise AssertionError("commands must not execute on invalid state")

    monkeypatch.setattr(cp, "MarsGrid", FakeComponent)
    monkeypatch.setattr(cp, "RoverController", FakeComponent)

    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the starting state
    # THEN a validation error is reported because the starting cell
    # is occupied and the Rover Controller is not constructed
    with pytest.raises(ValueError) as exc_info:
        processor.execute(
            Position(2, 3),
            Direction.N,
            10,
            10,
            {Position(2, 3)},
            "F",
        )

    assert "(2, 3)" in str(exc_info.value)
    assert constructions == [], "Rover Controller must not be constructed"


def test_command_be_002_2_s1_given_valid_grid_and_obstacles_when_validating_then_accepted():  # noqa: E501
    """COMMAND-BE-002.2-S1: Valid grid dimensions and obstacle positions pass."""
    # GIVEN grid dimensions 10 x 10, obstacle at (3, 4),
    # starting position (0, 0), orientation N
    start_position = Position(0, 0)
    start_direction = Direction.N
    grid_width = 10
    grid_height = 10
    obstacles = {Position(3, 4)}
    command_string = "F"

    # WHEN the Command Processor validates the grid parameters
    processor = CommandProcessor()
    result = processor.execute(
        start_position,
        start_direction,
        grid_width,
        grid_height,
        obstacles,
        command_string,
    )

    # THEN validation succeeds; grid dimensions and obstacle position are accepted
    assert result.position == Position(0, 1)
    assert result.direction == Direction.N
    assert result.obstacle is None


def test_command_be_002_2_s2_given_zero_grid_dimension_when_validating_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-002.2-S2: Zero grid dimension is rejected."""
    # GIVEN grid dimensions 0 x 10, starting position (0, 0), orientation N, command F
    import mars_rover.command_processor as cp

    constructions = []

    class FakeGrid:
        def __init__(self, *args, **kwargs):
            constructions.append(args)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)

    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the grid parameters
    # THEN a validation error is reported for the non-positive grid dimension
    # and the Mars Grid is not constructed
    with pytest.raises(ValueError) as exc_info:
        processor.execute(
            Position(0, 0),
            Direction.N,
            0,
            10,
            set(),
            "F",
        )

    assert "0" in str(exc_info.value)
    assert constructions == [], "Mars Grid must not be constructed"


def test_command_be_002_2_s3_given_obstacle_outside_grid_when_validating_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-002.2-S3: Obstacle position outside grid bounds is rejected."""
    # GIVEN grid dimensions 5 x 5, obstacle declared at (5, 0) which is outside
    # the grid, starting position (0, 0), orientation N, command F
    import mars_rover.command_processor as cp

    constructions = []

    class FakeGrid:
        def __init__(self, *args, **kwargs):
            constructions.append(args)

        def wrap(self, pos):
            return pos

        def is_blocked(self, pos):
            return False

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)

    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the grid parameters
    # THEN a validation error is reported for the out-of-bounds obstacle
    # and the Mars Grid is not constructed
    with pytest.raises(ValueError) as exc_info:
        processor.execute(
            Position(0, 0),
            Direction.N,
            5,
            5,
            {Position(5, 0)},
            "F",
        )

    assert "5" in str(exc_info.value)
    assert constructions == [], "Mars Grid must not be constructed"


def test_command_be_002_3_s1_given_validated_params_when_executing_then_grid_constructed(  # noqa: E501
    monkeypatch,
):
    """COMMAND-BE-002.3-S1: Mars Grid initialised with validated dimensions and obstacles."""  # noqa: E501
    # GIVEN validated grid dimensions 10 x 10, obstacles at (3, 4) and (7, 2),
    # starting position (0, 0), orientation N
    import mars_rover.command_processor as cp

    grid_calls = []

    class FakeGrid:
        def __init__(self, width, height, obstacles):
            grid_calls.append((width, height, frozenset(obstacles)))

        def wrap(self, pos):
            return pos

        def is_blocked(self, pos):
            return False

    class FakeRover:
        def __init__(self, pos, direction, grid):
            pass

        def execute(self, commands):
            from mars_rover.domain import ExecutionResult

            return ExecutionResult(
                position=Position(0, 1), direction=Direction.N, obstacle=None
            )

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    monkeypatch.setattr(cp, "RoverController", FakeRover)

    processor = cp.CommandProcessor()
    obstacles = {Position(3, 4), Position(7, 2)}

    # WHEN the Command Processor initialises the Mars Grid
    processor.execute(Position(0, 0), Direction.N, 10, 10, obstacles, "F")

    # THEN the Mars Grid is constructed with width 10, height 10, and the two obstacles
    assert len(grid_calls) == 1
    width, height, obs_set = grid_calls[0]
    assert width == 10
    assert height == 10
    assert obs_set == frozenset({Position(3, 4), Position(7, 2)})


def test_command_be_002_3_s2_given_validated_state_when_executing_then_rover_constructed(  # noqa: E501
    monkeypatch,
):
    """COMMAND-BE-002.3-S2: Rover Controller initialised with validated starting state."""  # noqa: E501
    # GIVEN validated starting position (2, 3), orientation E,
    # Mars Grid already initialised with 10 x 10
    import mars_rover.command_processor as cp

    rover_calls = []
    sentinel_grid = object()

    class FakeGrid:
        def __init__(self, width, height, obstacles):
            pass

        # return sentinel so we can check it was passed to RoverController
        def __new__(cls, *a, **kw):
            return sentinel_grid

    class FakeRover:
        def __init__(self, pos, direction, grid):
            rover_calls.append((pos, direction, grid))

        def execute(self, commands):
            from mars_rover.domain import ExecutionResult

            return ExecutionResult(
                position=Position(2, 4), direction=Direction.E, obstacle=None
            )

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    monkeypatch.setattr(cp, "RoverController", FakeRover)

    processor = cp.CommandProcessor()

    # WHEN the Command Processor initialises the Rover Controller
    processor.execute(Position(2, 3), Direction.E, 10, 10, set(), "F")

    # THEN the Rover Controller is constructed with position (2, 3),
    # orientation East, and the configured Mars Grid
    assert len(rover_calls) == 1
    pos, direction, grid = rover_calls[0]
    assert pos == Position(2, 3)
    assert direction == Direction.E
    assert grid is sentinel_grid


def test_command_be_003_1_s1_given_fblr_string_when_validated_then_accepted():
    """COMMAND-BE-003.1-S1: Each of F, B, L, R is a valid command character."""
    # GIVEN all starting parameters are valid and command string is FBLR

    processor = CommandProcessor()

    # WHEN the Command Processor validates the command string
    result = processor.execute(Position(0, 0), Direction.N, 10, 10, set(), "FBLR")

    # THEN validation succeeds and the parsed sequence contains F, B, L, R
    # (rover returns to (0,0) facing N after FBLR: F→(0,1), B→(0,0), L→W, R→N)
    assert result.position == Position(0, 0)
    assert result.direction == Direction.N
    assert result.obstacle is None


def test_command_be_003_1_s2_given_fxf_string_when_validated_then_rejects_x(
    monkeypatch,
):
    """COMMAND-BE-003.1-S2: Unrecognised character rejects the entire string."""
    import mars_rover.command_processor as cp

    # GIVEN all starting parameters are valid and command string is FXF
    grid_calls = []
    rover_calls = []

    class FakeGrid:
        def __init__(self, *a, **kw):
            grid_calls.append(a)

    class FakeRover:
        def __init__(self, *a, **kw):
            rover_calls.append(a)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    monkeypatch.setattr(cp, "RoverController", FakeRover)

    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the command string FXF
    with pytest.raises(ValueError) as exc_info:
        processor.execute(Position(0, 0), Direction.N, 10, 10, set(), "FXF")

    # THEN a validation error identifies X, the Grid and Rover are not constructed
    assert "X" in str(exc_info.value)
    assert len(grid_calls) == 0
    assert len(rover_calls) == 0


def test_command_be_003_1_s3_given_ffzff_string_when_validated_then_rejects_z(
    monkeypatch,
):
    """COMMAND-BE-003.1-S3: Unrecognised char mid-string prevents all commands."""
    import mars_rover.command_processor as cp

    # GIVEN all starting parameters are valid and command string is FFZFF
    grid_calls = []
    rover_calls = []

    class FakeGrid:
        def __init__(self, *a, **kw):
            grid_calls.append(a)

    class FakeRover:
        def __init__(self, *a, **kw):
            rover_calls.append(a)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    monkeypatch.setattr(cp, "RoverController", FakeRover)

    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the command string FFZFF
    with pytest.raises(ValueError) as exc_info:
        processor.execute(Position(0, 0), Direction.N, 10, 10, set(), "FFZFF")

    # THEN a validation error is returned, Grid and Rover are not constructed
    assert "Z" in str(exc_info.value)
    assert len(grid_calls) == 0
    assert len(rover_calls) == 0


def test_command_be_003_1_s4_given_fxf_string_when_called_directly_then_error_no_io(
    monkeypatch,
):
    """COMMAND-BE-003.1-S4: Command Processor tested in isolation from CLI."""
    import mars_rover.command_processor as cp

    # GIVEN the Command Processor is called directly with FXF (no CLI)
    grid_calls = []
    rover_calls = []

    class FakeGrid:
        def __init__(self, *a, **kw):
            grid_calls.append(a)

    class FakeRover:
        def __init__(self, *a, **kw):
            rover_calls.append(a)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    monkeypatch.setattr(cp, "RoverController", FakeRover)

    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the input
    with pytest.raises(ValueError):
        processor.execute(Position(0, 0), Direction.N, 10, 10, set(), "FXF")

    # THEN the Command Processor returns a validation error,
    # the Rover Controller and Mars Grid are never constructed
    assert len(grid_calls) == 0
    assert len(rover_calls) == 0


def test_command_be_004_1_s1_given_valid_all_params_when_validated_then_accepted():
    """COMMAND-BE-004.1-S1: Grid, obstacles, and starting position all valid."""
    # GIVEN valid: grid 15x20, position (5,10), orientation E,
    # obstacles at (7,8) and (12,15) — both within bounds, not on start
    processor = CommandProcessor()
    obstacles = {Position(7, 8), Position(12, 15)}

    # WHEN the Command Processor validates all initial parameters
    result = processor.execute(Position(5, 10), "E", 15, 20, obstacles, "F")

    # THEN validation succeeds and the result carries the expected state
    assert result.position == Position(6, 10)
    assert result.direction == Direction.E
    assert result.obstacle is None


def test_command_be_004_1_s2_given_1x1_grid_when_validated_then_accepted():
    """COMMAND-BE-004.1-S2: Minimum valid grid 1x1 is accepted."""
    # GIVEN grid 1x1, position (0,0), orientation N, no obstacles
    processor = CommandProcessor()

    # WHEN the Command Processor validates the grid parameters
    result = processor.execute(Position(0, 0), "N", 1, 1, set(), "F")

    # THEN validation succeeds and 1x1 grid is accepted (F wraps back to (0,0))
    assert result.position == Position(0, 0)
    assert result.direction == Direction.N
    assert result.obstacle is None


def test_command_be_004_1_s3_given_float_grid_dim_when_validated_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-004.1-S3: Non-integer grid dimension 5.5 is rejected."""
    import mars_rover.command_processor as cp

    # GIVEN grid 5.5x10 (non-integer width), position (0,0), orientation N
    grid_calls = []
    rover_calls = []

    class FakeGrid:
        def __init__(self, *a, **kw):
            grid_calls.append(a)

    class FakeRover:
        def __init__(self, *a, **kw):
            rover_calls.append(a)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    monkeypatch.setattr(cp, "RoverController", FakeRover)
    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the grid dimensions
    with pytest.raises(ValueError) as exc_info:
        processor.execute(Position(0, 0), "N", 5.5, 10, set(), "F")

    # THEN a validation error is reported, Grid and Rover are not constructed
    assert "5.5" in str(exc_info.value)
    assert len(grid_calls) == 0
    assert len(rover_calls) == 0


def test_command_be_004_1_s4_given_zero_grid_width_when_validated_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-004.1-S4: Grid width 0 or negative is rejected."""
    import mars_rover.command_processor as cp

    # GIVEN grid width 0 (or -1), height 5, position (0,0), orientation N
    grid_calls = []

    class FakeGrid:
        def __init__(self, *a, **kw):
            grid_calls.append(a)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the grid dimensions
    with pytest.raises(ValueError) as exc_info:
        processor.execute(Position(0, 0), "N", 0, 5, set(), "F")

    # THEN a validation error is reported and Mars Grid is not constructed
    assert "grid width" in str(exc_info.value).lower() or "0" in str(exc_info.value)
    assert len(grid_calls) == 0

    # Also check -1
    with pytest.raises(ValueError):
        processor.execute(Position(0, 0), "N", -1, 5, set(), "F")


def test_command_be_004_1_s5_given_origin_position_when_validated_then_accepted():
    """COMMAND-BE-004.1-S5: Non-negative integer starting coordinates are accepted."""
    # GIVEN grid 10x10, position (0,0), orientation N, no obstacles
    processor = CommandProcessor()

    # WHEN the Command Processor validates the starting position
    result = processor.execute(Position(0, 0), "N", 10, 10, set(), "F")

    # THEN validation succeeds and position (0,0) is accepted
    assert result.position == Position(0, 1)
    assert result.direction == Direction.N
    assert result.obstacle is None


def test_command_be_004_1_s6_given_float_start_x_when_validated_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-004.1-S6: Non-integer starting coordinate 2.5 is rejected."""
    import mars_rover.command_processor as cp

    # GIVEN grid 10x10, starting position (2.5, 3), orientation N
    grid_calls = []
    rover_calls = []

    class FakeGrid:
        def __init__(self, *a, **kw):
            grid_calls.append(a)

    class FakeRover:
        def __init__(self, *a, **kw):
            rover_calls.append(a)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    monkeypatch.setattr(cp, "RoverController", FakeRover)
    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the starting position
    with pytest.raises(ValueError) as exc_info:
        processor.execute(Position(2.5, 3), "N", 10, 10, set(), "F")

    # THEN a validation error is reported, Grid and Rover are not constructed
    assert "2.5" in str(exc_info.value)
    assert len(grid_calls) == 0
    assert len(rover_calls) == 0


def test_command_be_004_1_s7_given_negative_start_coord_when_validated_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-004.1-S7: Negative starting coordinate is rejected."""
    import mars_rover.command_processor as cp

    # GIVEN grid 10x10, starting position (-1, 5), orientation N
    rover_calls = []

    class FakeRover:
        def __init__(self, *a, **kw):
            rover_calls.append(a)

    monkeypatch.setattr(cp, "RoverController", FakeRover)
    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the starting position
    with pytest.raises(ValueError):
        processor.execute(Position(-1, 5), "N", 10, 10, set(), "F")

    # THEN a validation error is reported, Rover Controller is not constructed
    assert len(rover_calls) == 0

    # Also check (5, -1)
    with pytest.raises(ValueError):
        processor.execute(Position(5, -1), "N", 10, 10, set(), "F")


def test_command_be_004_1_s8_given_start_pos_outside_grid_when_validated_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-004.1-S8: Starting position outside grid dimensions is rejected."""
    import mars_rover.command_processor as cp

    # GIVEN grid 5x5, starting position (5, 0) — outside the grid
    rover_calls = []

    class FakeRover:
        def __init__(self, *a, **kw):
            rover_calls.append(a)

    monkeypatch.setattr(cp, "RoverController", FakeRover)
    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the starting position
    with pytest.raises(ValueError):
        processor.execute(Position(5, 0), "N", 5, 5, set(), "F")

    # THEN a validation error is reported, Rover Controller is not constructed
    assert len(rover_calls) == 0

    # Also check (0, 5)
    with pytest.raises(ValueError):
        processor.execute(Position(0, 5), "N", 5, 5, set(), "F")


def test_command_be_004_1_s9_given_orientation_s_when_validated_then_accepted():
    """COMMAND-BE-004.1-S9: Valid orientations N, E, S, W are accepted."""
    # GIVEN grid 10x10, position (0,0), orientation S, no obstacles
    processor = CommandProcessor()

    # WHEN the Command Processor validates the orientation S
    result = processor.execute(Position(0, 0), "S", 10, 10, set(), "F")

    # THEN validation succeeds and orientation South is accepted
    assert result.direction == Direction.S
    assert result.obstacle is None


def test_command_be_004_1_s10_given_invalid_orientation_when_validated_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-004.1-S10: Invalid orientation X is rejected."""
    import mars_rover.command_processor as cp

    # GIVEN grid 10x10, position (0,0), orientation X (not N/E/S/W)
    rover_calls = []

    class FakeRover:
        def __init__(self, *a, **kw):
            rover_calls.append(a)

    monkeypatch.setattr(cp, "RoverController", FakeRover)
    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the orientation
    with pytest.raises(ValueError) as exc_info:
        processor.execute(Position(0, 0), "X", 10, 10, set(), "F")

    # THEN a validation error is reported, Rover Controller is not constructed
    assert "X" in str(exc_info.value)
    assert len(rover_calls) == 0


def test_command_be_004_1_s11_given_obstacle_in_bounds_when_validated_then_accepted():
    """COMMAND-BE-004.1-S11: Obstacle within grid bounds is accepted."""
    # GIVEN grid 10x10, obstacle at (3,4), position (0,0), orientation N
    processor = CommandProcessor()
    obstacles = {Position(3, 4)}

    # WHEN the Command Processor validates the obstacle position
    result = processor.execute(Position(0, 0), "N", 10, 10, obstacles, "F")

    # THEN validation succeeds and obstacle is accepted
    assert result.position == Position(0, 1)
    assert result.obstacle is None


def test_command_be_004_1_s12_given_obstacle_neg_coord_when_validated_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-004.1-S12: Obstacle with negative coordinate is rejected."""
    import mars_rover.command_processor as cp

    # GIVEN grid 10x10, obstacle at (-1, 5), position (0,0), orientation N
    grid_calls = []

    class FakeGrid:
        def __init__(self, *a, **kw):
            grid_calls.append(a)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the obstacle position
    with pytest.raises(ValueError) as exc_info:
        processor.execute(Position(0, 0), "N", 10, 10, {Position(-1, 5)}, "F")

    # THEN a validation error is reported, Mars Grid is not constructed
    assert "-1" in str(exc_info.value)
    assert len(grid_calls) == 0


def test_command_be_004_1_s13_given_obstacle_outside_grid_when_validated_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-004.1-S13: Obstacle position outside grid dimensions is rejected."""
    import mars_rover.command_processor as cp

    # GIVEN grid 10x10, obstacle at (10, 5) — outside the grid
    grid_calls = []

    class FakeGrid:
        def __init__(self, *a, **kw):
            grid_calls.append(a)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the obstacle position
    with pytest.raises(ValueError):
        processor.execute(Position(0, 0), "N", 10, 10, {Position(10, 5)}, "F")

    # THEN a validation error is reported, Mars Grid is not constructed
    assert len(grid_calls) == 0

    # Also check (5, 10)
    with pytest.raises(ValueError):
        processor.execute(Position(0, 0), "N", 10, 10, {Position(5, 10)}, "F")


def test_command_be_004_1_s14_given_start_on_obstacle_when_validated_then_rejected(
    monkeypatch,
):
    """COMMAND-BE-004.1-S14: Starting position coinciding with obstacle is rejected."""
    import mars_rover.command_processor as cp

    # GIVEN grid 10x10, obstacle at (5,5), starting position (5,5)
    grid_calls = []
    rover_calls = []

    class FakeGrid:
        def __init__(self, *a, **kw):
            grid_calls.append(a)

    class FakeRover:
        def __init__(self, *a, **kw):
            rover_calls.append(a)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    monkeypatch.setattr(cp, "RoverController", FakeRover)
    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates all initial parameters
    with pytest.raises(ValueError) as exc_info:
        processor.execute(Position(5, 5), "N", 10, 10, {Position(5, 5)}, "F")

    # THEN a validation error is reported, Grid and Rover are not constructed
    assert "5" in str(exc_info.value)
    assert len(grid_calls) == 0
    assert len(rover_calls) == 0


def test_command_be_004_1_s15_given_all_invalid_params_when_validated_then_first_error(
    monkeypatch,
):
    """COMMAND-BE-004.1-S15: First detected invalid param raises, no domain objects."""
    import mars_rover.command_processor as cp

    # GIVEN grid 0x0 (invalid), position (-1,5) (invalid), obstacle (10,10) (outside)
    grid_calls = []
    rover_calls = []

    class FakeGrid:
        def __init__(self, *a, **kw):
            grid_calls.append(a)

    class FakeRover:
        def __init__(self, *a, **kw):
            rover_calls.append(a)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    monkeypatch.setattr(cp, "RoverController", FakeRover)
    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates all initial parameters
    with pytest.raises(ValueError):
        processor.execute(Position(-1, 5), "N", 0, 0, {Position(10, 10)}, "F")

    # THEN a validation error is reported for the first bad parameter,
    # no domain object is constructed
    assert len(grid_calls) == 0
    assert len(rover_calls) == 0


def test_command_be_005_1_s1_given_valid_input_when_ffrff_then_returns_pos_2_2_east():
    """COMMAND-BE-005.1-S1: CP returns final position and orientation on success."""
    # GIVEN command sequence FFRFF, rover at (0,0) facing N, grid 10x10, no obstacles
    processor = CommandProcessor()

    # WHEN the Command Processor orchestrates execution
    result = processor.execute(Position(0, 0), "N", 10, 10, set(), "FFRFF")

    # THEN the returned result contains position (2,2), orientation E, no obstacle
    assert result.position == Position(2, 2)
    assert result.direction == Direction.E
    assert result.obstacle is None


def test_command_be_005_1_s2_given_obstacle_when_fff_then_returns_halt_with_obstacle():
    """COMMAND-BE-005.1-S2: CP returns position, orientation, and obstacle."""
    # GIVEN command sequence FFF, rover at (0,0) facing N, grid 10x10, obstacle at (0,2)
    processor = CommandProcessor()

    # WHEN the Command Processor orchestrates execution
    result = processor.execute(Position(0, 0), "N", 10, 10, {Position(0, 2)}, "FFF")

    # THEN the returned result contains position (0,1), orientation N, obstacle (0,2)
    assert result.position == Position(0, 1)
    assert result.direction == Direction.N
    assert result.obstacle == Position(0, 2)


def test_command_be_005_1_s3_given_invalid_position_when_executed_then_raises_no_result(
    monkeypatch,
):
    """COMMAND-BE-005.1-S3: CP raises validation error; no domain result generated."""
    import mars_rover.command_processor as cp

    # GIVEN starting position (-1, 0), orientation N, grid 10x10
    grid_calls = []
    rover_calls = []

    class FakeGrid:
        def __init__(self, *a, **kw):
            grid_calls.append(a)

    class FakeRover:
        def __init__(self, *a, **kw):
            rover_calls.append(a)

    monkeypatch.setattr(cp, "MarsGrid", FakeGrid)
    monkeypatch.setattr(cp, "RoverController", FakeRover)
    processor = cp.CommandProcessor()

    # WHEN the Command Processor validates the input
    with pytest.raises(ValueError):
        processor.execute(Position(-1, 0), "N", 10, 10, set(), "F")

    # THEN a validation error is raised; no domain object is constructed
    assert len(grid_calls) == 0
    assert len(rover_calls) == 0


def test_command_be_005_1_s4_given_direct_call_when_f_then_returns_result_no_io():
    """COMMAND-BE-005.1-S4: CP isolated from CLI; domain logic independent of I/O."""
    # GIVEN CP called directly, grid 10x10, rover at (0,0) facing N, command F
    processor = CommandProcessor()

    # WHEN the Command Processor orchestrates execution
    result = processor.execute(Position(0, 0), "N", 10, 10, set(), "F")

    # THEN the returned result contains position (0,1), orientation N, no obstacle
    assert result.position == Position(0, 1)
    assert result.direction == Direction.N
    assert result.obstacle is None
