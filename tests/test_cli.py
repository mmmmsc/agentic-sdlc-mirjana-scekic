"""CLI tests for COMMAND-STORY-001."""

import sys

import pytest

from mars_rover.cli import main


def test_command_fe_001_1_s1_given_valid_input_when_cli_runs_then_forwards_input(
    monkeypatch, capsys
):
    """COMMAND-FE-001.1-S1: Forward operator input."""
    # GIVEN valid CLI input parameters
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFRFF",
    ]

    # WHEN the CLI application is run
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the CLI forwards the input and prints exactly the final state:
    # position (2, 2), orientation E, no obstacle
    captured = capsys.readouterr()
    assert captured.out == "Position: (2, 2)\nDirection: E\nObstacle: None\n"

    # AND nothing is written to stderr
    assert captured.err == ""

    # AND the exit code is 0
    assert exit_code == 0


def test_command_fe_001_2_s1_given_success_result_when_cli_displays_then_to_stdout(
    monkeypatch, capsys
):
    """COMMAND-FE-001.2-S1: Display successful execution result."""
    # GIVEN valid input that produces successful execution
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFRFF",
    ]

    # WHEN the CLI executes the command sequence
    monkeypatch.setattr(sys, "argv", argv)
    main()

    # THEN the final position (2, 2) is written to stdout
    captured = capsys.readouterr()
    assert "(2, 2)" in captured.out, "stdout should contain final position (2, 2)"

    # AND the final orientation E is written to stdout
    assert "E" in captured.out, "stdout should contain final orientation E"

    # AND no error is written to stderr
    assert "error" not in captured.err.lower(), "No error should be in stderr"


def test_command_fe_001_2_s2_given_validation_error_when_cli_runs_then_to_stderr(
    monkeypatch, capsys
):
    """COMMAND-FE-001.2-S2: Display validation error."""
    # GIVEN an invalid command sequence FXF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FXF",
    ]

    # WHEN the CLI runs with invalid input
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the exit code is 1
    assert exit_code == 1

    # AND nothing is written to stdout
    captured = capsys.readouterr()
    assert captured.out == ""

    # AND a descriptive error message naming the invalid command X is written to stderr
    assert captured.err == "Error: Invalid command: 'X'\n"


def test_command_infra_001_2_s1_given_first_exec_when_isolated_then_second_fresh(
    monkeypatch, capsys
):
    """COMMAND-INFRA-001.2-S1: Independent application runs."""
    # GIVEN a first execution at (0, 0) facing N with command FFRFF
    argv_first = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFRFF",
    ]

    # WHEN the first execution runs
    monkeypatch.setattr(sys, "argv", argv_first)
    main()
    captured_first = capsys.readouterr()

    # THEN the first execution ends at (2, 2) facing E
    assert "(2, 2)" in captured_first.out

    # GIVEN a second execution at (0, 0) facing N with command F
    argv_second = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the second execution runs
    monkeypatch.setattr(sys, "argv", argv_second)
    main()
    captured_second = capsys.readouterr()

    # THEN the second execution starts fresh from (0, 0) and ends at (0, 1)
    assert (
        "(0, 1)" in captured_second.out
    ), "Second execution should start fresh from (0, 0) and move to (0, 1)"


def test_command_infra_001_3_s1_given_valid_input_when_complete_then_to_stdout(
    monkeypatch, capsys
):
    """COMMAND-INFRA-001.3-S1: Normal output channel."""
    # GIVEN valid input that completes without errors
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFRFF",
    ]

    # WHEN the application reports the result
    monkeypatch.setattr(sys, "argv", argv)
    main()

    # THEN the normal execution result is written to stdout
    captured = capsys.readouterr()
    assert len(captured.out) > 0, "stdout should contain execution result"

    # AND no validation error is written to stderr
    assert len(captured.err) == 0, "stderr should be empty for successful execution"


def test_command_infra_001_3_s2_given_validation_error_when_error_then_to_stderr(
    monkeypatch, capsys
):
    """COMMAND-INFRA-001.3-S2: Validation error channel."""
    # GIVEN the command processor returns a validation error for FXF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FXF",
    ]

    # WHEN the application rejects the invalid input
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN a descriptive validation error is written to stderr
    captured = capsys.readouterr()

    # AND stdout is empty
    assert captured.out == "", "stdout should be empty on validation error"

    # AND stderr contains a descriptive error naming the invalid command X
    assert "X" in captured.err, "stderr should name the invalid command X"
    assert (
        "error" in captured.err.lower() or "invalid" in captured.err.lower()
    ), "stderr should contain descriptive error"

    # AND main() returns exit code 1
    assert exit_code == 1, "main() should return exit code 1 on validation error"


def test_command_infra_001_3_s3_given_unhandled_exception_then_propagates(
    monkeypatch, capsys
):
    """COMMAND-INFRA-001.3-S3: Unexpected runtime error."""
    # GIVEN valid input
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # AND CommandProcessor.execute raises RuntimeError (simulating a defect)
    def mock_execute(*args, **kwargs):
        raise RuntimeError("defect")

    monkeypatch.setattr("mars_rover.cli.CommandProcessor.execute", mock_execute)

    # WHEN an unhandled exception is raised during execution
    monkeypatch.setattr(sys, "argv", argv)

    # THEN the exception propagates as a standard Python exception
    with pytest.raises(RuntimeError, match="defect"):
        main()


def test_command_story_001_s1_given_valid_sequence_when_executed_then_success(
    monkeypatch, capsys
):
    """COMMAND-STORY-001-S1: Successful command sequence execution."""
    # GIVEN valid parameters
    # - Grid dimensions: 10 x 10
    # - No obstacles
    # - Rover starts at (0, 0) facing North
    # - Command sequence: FFRFF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFRFF",
    ]

    # WHEN the operator submits the command sequence FFRFF
    monkeypatch.setattr(sys, "argv", argv)
    main()

    # THEN all five commands are executed
    captured = capsys.readouterr()

    # AND the final rover position is (2, 2)
    assert "(2, 2)" in captured.out

    # AND the final orientation is East
    assert "E" in captured.out

    # AND the result indicates that no obstacle was encountered
    assert "None" in captured.out or "none" in captured.out.lower()


def test_command_story_001_s1_e2e_given_valid_sequence_when_run_via_subprocess_then_success(  # noqa: E501
    monkeypatch,
):
    """COMMAND-STORY-001-S1 E2E: Successful command sequence execution via subprocess."""  # noqa: E501
    import os
    import subprocess

    # GIVEN valid input via command line
    cmd = [
        sys.executable,
        "-m",
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFRFF",
    ]

    # WHEN the operator runs the CLI module
    env = os.environ.copy()
    env["PYTHONPATH"] = "src"
    result = subprocess.run(
        cmd,
        cwd=os.getcwd(),
        env=env,
        capture_output=True,
        text=True,
    )

    # THEN the command succeeds with exit code 0
    assert (
        result.returncode == 0
    ), f"Exit code should be 0, got {result.returncode}. stderr: {result.stderr}"

    # AND the final rover position (2, 2) is in stdout
    assert (
        "(2, 2)" in result.stdout
    ), f"stdout should contain (2, 2). Got: {result.stdout}"

    # AND the final orientation E is in stdout
    assert "E" in result.stdout, f"stdout should contain E. Got: {result.stdout}"


def test_command_story_001_s2_given_invalid_commands_when_submitted_then_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-001-S2: Invalid command sequence."""
    # GIVEN valid starting parameters
    # - Grid dimensions: 10 x 10
    # - No obstacles
    # - Rover starts at (0, 0) facing North
    # - Command string: FXF (contains invalid command X)
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FXF",
    ]

    # WHEN the operator submits the command sequence FXF
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the entire command sequence is rejected
    # AND no command is executed
    # AND a descriptive validation error is reported
    captured = capsys.readouterr()

    # AND stdout is empty
    assert captured.out == "", "stdout should be empty on validation error"

    # AND stderr contains a descriptive error naming the invalid command X
    assert "X" in captured.err, "stderr should name the invalid command X"
    assert (
        "error" in captured.err.lower() or "invalid" in captured.err.lower()
    ), "stderr should contain descriptive error"

    # AND main() returns exit code 1
    assert exit_code == 1, "main() should return exit code 1 on validation error"


def test_rover_infra_003_1_s1_given_obstacle_run_when_second_run_fresh_then_no_obstacle(
    monkeypatch, capsys
):
    """ROVER-INFRA-003.1-S1: Obstacle positions are not shared between runs."""
    # GIVEN a first execution with a 10 x 10 grid, an obstacle at (0, 2),
    # the rover at (0, 0) facing North, and command string FFF
    argv_first = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFF",
        "--obstacles",
        "0",
        "2",
    ]

    # WHEN the first execution runs
    monkeypatch.setattr(sys, "argv", argv_first)
    exit_code_first = main()

    # THEN the first execution halts at (0, 1) with obstacle (0, 2)
    captured_first = capsys.readouterr()
    assert exit_code_first == 0
    assert captured_first.out == ("Position: (0, 1)\nDirection: N\nObstacle: (0, 2)\n")

    # AND WHEN a second execution starts on a 10 x 10 grid with the rover
    # at (0, 0) facing North, command string F, and no declared obstacles
    argv_second = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]
    monkeypatch.setattr(sys, "argv", argv_second)
    exit_code_second = main()

    # THEN the second execution has no knowledge of the obstacle:
    # the rover moves to (0, 1) with no obstacle reported
    captured_second = capsys.readouterr()
    assert exit_code_second == 0
    assert captured_second.out == ("Position: (0, 1)\nDirection: N\nObstacle: None\n")


def test_rover_fe_003_1_s1_given_obstacle_result_when_cli_displays_then_to_stdout(
    monkeypatch, capsys
):
    """ROVER-FE-003.1-S1: Display obstacle result on stdout."""
    # GIVEN an execution that halts: a 10 x 10 grid with an obstacle at (0, 2),
    # the rover at (0, 0) facing North, and command string FFF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFF",
        "--obstacles",
        "0",
        "2",
    ]

    # WHEN the CLI receives the obstacle result
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the last valid position, orientation, and obstacle position
    # are written to stdout, and the outcome is not an error
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == ("Position: (0, 1)\nDirection: N\nObstacle: (0, 2)\n")
    assert captured.err == ""


def test_rover_fe_003_1_s2_given_obstacle_when_formatted_then_same_channel(
    monkeypatch, capsys
):
    """ROVER-FE-003.1-S2: Obstacle result and successful result use the same channel."""
    # GIVEN a successful execution: 10 x 10 grid, rover at (0, 0) facing
    # North, command string F, no obstacles
    argv_success = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # AND an execution that halts on an obstacle at (0, 1)
    argv_obstacle = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
        "--obstacles",
        "0",
        "1",
    ]

    # WHEN the CLI is run for the successful execution and then for the
    # execution that halts on the obstacle
    monkeypatch.setattr(sys, "argv", argv_success)
    exit_code_success = main()
    success_out = capsys.readouterr()
    monkeypatch.setattr(sys, "argv", argv_obstacle)
    exit_code_obstacle = main()
    obstacle_out = capsys.readouterr()

    # THEN the obstacle result is written to stdout in the same
    # three-line format as the successful result, and neither outcome
    # is reported as a validation or runtime error
    assert exit_code_success == 0
    assert exit_code_obstacle == 0
    assert success_out.out.splitlines()[0].startswith("Position:")
    assert obstacle_out.out.splitlines()[0].startswith("Position:")
    assert obstacle_out.out == ("Position: (0, 0)\nDirection: N\nObstacle: (0, 1)\n")
    assert success_out.err == ""
    assert obstacle_out.err == ""


def test_rover_story_003_s1_given_obstacle_ahead_when_fff_submitted_then_halts(
    monkeypatch, capsys
):
    """ROVER-STORY-003-S1: Rover halts before an obstacle mid-sequence."""
    # GIVEN a 10 x 10 grid with an obstacle at (0, 2),
    # the rover at (0, 0) facing North, and command string FFF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFF",
        "--obstacles",
        "0",
        "2",
    ]

    # WHEN the operator submits the command sequence FFF
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the rover reports its last valid position (0, 1),
    # orientation North, and the obstacle position (0, 2)
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == ("Position: (0, 1)\nDirection: N\nObstacle: (0, 2)\n")
    assert captured.err == ""


def test_rover_story_003_s2_given_obstacle_at_first_step_when_fff_then_no_move(
    monkeypatch, capsys
):
    """ROVER-STORY-003-S2: Rover halts on the first command."""
    # GIVEN a 10 x 10 grid with an obstacle at (0, 1),
    # the rover at (0, 0) facing North, and command string FFF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFF",
        "--obstacles",
        "0",
        "1",
    ]

    # WHEN the operator submits the command sequence FFF
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN no command is executed successfully: the result carries
    # position (0, 0), orientation North, and obstacle position (0, 1)
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == ("Position: (0, 0)\nDirection: N\nObstacle: (0, 1)\n")
    assert captured.err == ""


def test_command_infra_002_1_s1_given_prior_run_when_second_run_starts_then_only_supplied_state(  # noqa: E501
    monkeypatch, capsys
):
    """COMMAND-INFRA-002.1-S1: Initial state is not retained after the process exits."""
    # GIVEN a first execution with position (2, 3), orientation E, grid
    # 10 x 10, obstacle at (3, 4), and command string F
    first_argv = [
        "mars_rover",
        "--position",
        "2",
        "3",
        "--direction",
        "E",
        "--grid",
        "10",
        "10",
        "--obstacles",
        "3",
        "4",
        "--commands",
        "F",
    ]
    monkeypatch.setattr(sys, "argv", first_argv)
    first_code = main()
    first_out = capsys.readouterr().out
    assert first_code == 0
    assert first_out == "Position: (3, 3)\nDirection: E\nObstacle: None\n"

    # WHEN a second execution starts with position (0, 0), orientation N,
    # grid 5 x 5, no obstacles, and command string F
    second_argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "5",
        "5",
        "--commands",
        "F",
    ]
    monkeypatch.setattr(sys, "argv", second_argv)
    second_code = main()
    captured = capsys.readouterr()

    # THEN the second execution uses only the state supplied to it:
    # final position (0, 1), orientation N, no obstacle carried over
    assert second_code == 0
    assert captured.out == "Position: (0, 1)\nDirection: N\nObstacle: None\n"
    assert captured.err == ""


def test_rover_story_003_s3_given_blocked_f_when_executed_then_value_not_exception(
    monkeypatch, capsys
):
    """ROVER-STORY-003-S3: Obstacle result is a regular return value."""
    # GIVEN a 10 x 10 grid with an obstacle at (0, 1),
    # the rover at (0, 0) facing North, and command string F
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
        "--obstacles",
        "0",
        "1",
    ]

    # WHEN the Rover Controller attempts to move forward
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the outcome is a result value, not an exception: the process
    # exits normally, the result is on stdout, and no traceback or error
    # appears on stderr
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == ("Position: (0, 0)\nDirection: N\nObstacle: (0, 1)\n")
    assert captured.err == ""
    assert "Traceback" not in captured.err


def test_command_fe_002_1_s1_given_initial_state_when_cli_runs_then_forwards_to_processor(  # noqa: E501
    monkeypatch, capsys
):
    """COMMAND-FE-002.1-S1: CLI forwards initial state to processor unchanged."""
    # GIVEN position (2, 3), orientation E, grid 10 x 10, no obstacles, command F
    argv = [
        "mars_rover",
        "--position",
        "2",
        "3",
        "--direction",
        "E",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits the input through the CLI
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the CLI forwards all values to the Command Processor (result proves
    # the correct starting state reached the processor) and performs no domain logic
    captured = capsys.readouterr()
    assert exit_code == 0
    assert "Position: (3, 3)" in captured.out
    assert "Direction: E" in captured.out
    assert "Obstacle: None" in captured.out
    assert captured.err == ""


def test_command_fe_002_1_s2_given_invalid_start_when_cli_runs_then_error_on_stderr(
    monkeypatch, capsys
):
    """COMMAND-FE-002.1-S2: CLI writes validation error to stderr for invalid initial state."""  # noqa: E501
    # GIVEN the Command Processor returns a validation error because
    # starting position (5, 0) is outside a 5 x 5 grid
    argv = [
        "mars_rover",
        "--position",
        "5",
        "0",
        "--direction",
        "N",
        "--grid",
        "5",
        "5",
        "--commands",
        "F",
    ]

    # WHEN the CLI receives the validation error
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the CLI writes a descriptive error message to stderr and
    # no successful result is written to stdout
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "Error:" in captured.err
    assert "5" in captured.err
    assert captured.out == ""


def test_command_story_002_s1_given_valid_initial_state_when_submitted_then_executes(
    monkeypatch, capsys
):
    """COMMAND-STORY-002-S1: Valid initial state initialises rover and grid."""
    # GIVEN starting position (2, 3), orientation E, grid 10 x 10,
    # no obstacles, command F
    argv = [
        "mars_rover",
        "--position",
        "2",
        "3",
        "--direction",
        "E",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the Mars Grid is initialised with 10 x 10, the Rover Controller
    # is initialised with (2, 3) East, and execution proceeds
    captured = capsys.readouterr()
    assert exit_code == 0
    assert "Position: (3, 3)" in captured.out
    assert "Direction: E" in captured.out
    assert "Obstacle: None" in captured.out
    assert captured.err == ""


def test_command_story_002_s2_given_position_outside_grid_when_submitted_then_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-002-S2: Starting position outside grid dimensions is rejected."""
    # GIVEN grid 5 x 5, no obstacles, starting position (5, 0) outside grid,
    # orientation N, command F
    argv = [
        "mars_rover",
        "--position",
        "5",
        "0",
        "--direction",
        "N",
        "--grid",
        "5",
        "5",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN a descriptive validation error is reported and no result is on stdout
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "Error:" in captured.err
    assert captured.out == ""


def test_command_story_002_s3_given_start_on_obstacle_when_submitted_then_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-002-S3: Starting position on an obstacle is rejected."""
    # GIVEN grid 10 x 10, obstacle at (2, 3), starting position (2, 3),
    # orientation N, command F
    argv = [
        "mars_rover",
        "--position",
        "2",
        "3",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--obstacles",
        "2",
        "3",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN a descriptive validation error is reported and no result is on stdout
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "Error:" in captured.err
    assert captured.out == ""


def test_command_story_002_s4_given_invalid_orientation_when_submitted_then_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-002-S4: Invalid orientation is rejected."""
    # GIVEN grid 10 x 10, no obstacles, starting position (0, 0),
    # orientation X (unrecognised), command F
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "X",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN a descriptive validation error is reported and no result is on stdout
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "Error:" in captured.err
    assert captured.out == ""


def test_rover_infra_001_1_s1_given_first_exec_when_second_starts_then_no_state_carried(
    monkeypatch, capsys
):
    """ROVER-INFRA-001.1-S1: Rover position is not retained after the process exits."""
    # GIVEN a first execution at (0, 0) facing North, grid 10 x 10,
    # no obstacles, and command string FFRFF
    argv_first = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFRFF",
    ]

    # WHEN the first execution runs
    monkeypatch.setattr(sys, "argv", argv_first)
    exit_code_first = main()
    captured_first = capsys.readouterr()

    # THEN the first execution ends at (2, 2) facing East
    assert exit_code_first == 0
    assert "Position: (2, 2)" in captured_first.out
    assert "Direction: E" in captured_first.out

    # WHEN a second execution starts at (0, 0) facing North,
    # grid 10 x 10, no obstacles, and command string F
    argv_second = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]
    monkeypatch.setattr(sys, "argv", argv_second)
    exit_code_second = main()
    captured_second = capsys.readouterr()

    # THEN the second execution starts from (0, 0) facing North
    # and ends at (0, 1) — no position or orientation from the first
    # execution is present, and no persistent storage is read or written
    assert exit_code_second == 0
    assert captured_second.out == "Position: (0, 1)\nDirection: N\nObstacle: None\n"
    assert captured_second.err == ""


def test_rover_fe_001_1_s1_given_move_result_when_cli_displays_then_to_stdout(
    monkeypatch, capsys
):
    """ROVER-FE-001.1-S1: Display position after a successful move."""
    # GIVEN the Command Processor returns position (0, 1),
    # orientation North, and no obstacle
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the CLI receives the execution result
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the CLI writes the final position (0, 1) to stdout,
    # the final orientation North to stdout, and indicates no obstacle
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "Position: (0, 1)\nDirection: N\nObstacle: None\n"
    assert captured.err == ""


def test_rover_story_001_s1_given_rover_north_when_f_then_moves_to_0_1(
    monkeypatch, capsys
):
    """ROVER-STORY-001-S1: Move forward facing North."""
    # GIVEN a 10 x 10 grid with no obstacles, the rover at (0, 0) facing North
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits the command F
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the rover's final position is (0, 1), orientation North,
    # and the result indicates no obstacle was encountered
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "Position: (0, 1)\nDirection: N\nObstacle: None\n"
    assert captured.err == ""


def test_rover_story_001_s2_given_rover_north_at_0_2_when_b_then_moves_to_0_1(
    monkeypatch, capsys
):
    """ROVER-STORY-001-S2: Move backward facing North."""
    # GIVEN a 10 x 10 grid with no obstacles, the rover at (0, 2) facing North
    argv = [
        "mars_rover",
        "--position",
        "0",
        "2",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "B",
    ]

    # WHEN the operator submits the command B
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the rover's final position is (0, 1), orientation North,
    # and the result indicates no obstacle was encountered
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "Position: (0, 1)\nDirection: N\nObstacle: None\n"
    assert captured.err == ""


def test_rover_story_001_s3_given_rover_east_when_f_then_moves_to_1_0(
    monkeypatch, capsys
):
    """ROVER-STORY-001-S3: Move forward facing East."""
    # GIVEN a 10 x 10 grid with no obstacles, the rover at (0, 0) facing East
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "E",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits the command F
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the rover's final position is (1, 0), orientation East,
    # and the result indicates no obstacle was encountered
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "Position: (1, 0)\nDirection: E\nObstacle: None\n"
    assert captured.err == ""


def test_rover_story_001_s4_given_rover_south_at_0_5_when_f_then_moves_to_0_4(
    monkeypatch, capsys
):
    """ROVER-STORY-001-S4: Move forward facing South."""
    # GIVEN a 10 x 10 grid with no obstacles, the rover at (0, 5) facing South
    argv = [
        "mars_rover",
        "--position",
        "0",
        "5",
        "--direction",
        "S",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits the command F
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the rover's final position is (0, 4), orientation South,
    # and the result indicates no obstacle was encountered
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "Position: (0, 4)\nDirection: S\nObstacle: None\n"
    assert captured.err == ""


def test_rover_story_001_s5_given_rover_west_at_5_0_when_f_then_moves_to_4_0(
    monkeypatch, capsys
):
    """ROVER-STORY-001-S5: Move forward facing West."""
    # GIVEN a 10 x 10 grid with no obstacles, the rover at (5, 0) facing West
    argv = [
        "mars_rover",
        "--position",
        "5",
        "0",
        "--direction",
        "W",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits the command F
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the rover's final position is (4, 0), orientation West,
    # and the result indicates no obstacle was encountered
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "Position: (4, 0)\nDirection: W\nObstacle: None\n"
    assert captured.err == ""


def test_rover_infra_002_1_s1_given_first_exec_when_second_starts_then_no_orientation(
    monkeypatch, capsys
):
    """ROVER-INFRA-002.1-S1: Orientation not retained after process exits."""
    # GIVEN a first execution at (0, 0) facing North, grid 10 x 10,
    # no obstacles, and command string L — it ends with orientation West
    argv_first = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "L",
    ]

    # WHEN the first execution runs
    monkeypatch.setattr(sys, "argv", argv_first)
    exit_code_first = main()
    captured_first = capsys.readouterr()

    # THEN the first execution ends with orientation West
    assert exit_code_first == 0
    assert "Direction: W" in captured_first.out

    # WHEN a second execution starts at (0, 0) facing North,
    # grid 10 x 10, no obstacles, and command string R
    argv_second = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "R",
    ]
    monkeypatch.setattr(sys, "argv", argv_second)
    exit_code_second = main()
    captured_second = capsys.readouterr()

    # THEN the second execution starts from orientation North and ends East —
    # no orientation from the first execution is present, and no persistent
    # storage is read or written
    assert exit_code_second == 0
    assert captured_second.out == "Position: (0, 0)\nDirection: E\nObstacle: None\n"
    assert captured_second.err == ""


def test_rover_fe_002_1_s1_given_rotation_result_when_cli_displays_then_to_stdout(
    monkeypatch, capsys
):
    """ROVER-FE-002.1-S1: Display orientation after a successful rotation."""
    # GIVEN the Command Processor returns position (0, 0),
    # orientation East, and no obstacle (rover at (0, 0) facing North, command R)
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "R",
    ]

    # WHEN the CLI receives the execution result
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the CLI writes the final position (0, 0) to stdout,
    # the final orientation East to stdout, and indicates no obstacle
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "Position: (0, 0)\nDirection: E\nObstacle: None\n"
    assert captured.err == ""


def test_rover_story_002_s1_given_rover_north_when_r_then_faces_east(
    monkeypatch, capsys
):
    """ROVER-STORY-002-S1: Rotate right from North."""
    # GIVEN a 10 x 10 grid with no obstacles,
    # the rover starts at position (0, 0) facing North
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "R",
    ]

    # WHEN the operator submits the command R
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the rover's final orientation is East, position is (0, 0),
    # and the result indicates no obstacle was encountered
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "Position: (0, 0)\nDirection: E\nObstacle: None\n"
    assert captured.err == ""


def test_rover_story_002_s2_given_rover_north_when_l_then_faces_west(
    monkeypatch, capsys
):
    """ROVER-STORY-002-S2: Rotate left from North."""
    # GIVEN a 10 x 10 grid with no obstacles,
    # the rover starts at position (0, 0) facing North
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "L",
    ]

    # WHEN the operator submits the command L
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the rover's final orientation is West, position is (0, 0),
    # and the result indicates no obstacle was encountered
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "Position: (0, 0)\nDirection: W\nObstacle: None\n"
    assert captured.err == ""


def test_rover_story_002_s3_given_rover_north_when_rrrr_then_faces_north(
    monkeypatch, capsys
):
    """ROVER-STORY-002-S3: Four right rotations return to original orientation."""
    # GIVEN a 10 x 10 grid with no obstacles,
    # the rover starts at position (0, 0) facing North
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "RRRR",
    ]

    # WHEN the operator submits the command sequence RRRR
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()

    # THEN the rover's final orientation is North, position is (0, 0),
    # and the result indicates no obstacle was encountered
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "Position: (0, 0)\nDirection: N\nObstacle: None\n"
    assert captured.err == ""


def test_grid_infra_001_1_s1_given_first_exec_5x5_when_second_exec_10x10_then_different_wrap(  # noqa: E501
    monkeypatch, capsys
):
    """GRID-INFRA-001.1-S1: Grid dimensions are not retained after the process exits."""
    # GIVEN a first execution uses a 5 x 5 grid, rover at (0, 0) facing South,
    # no obstacles, and command string F — the rover moves to (0, 4) (wraps from y=-1)
    argv_first = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "S",
        "--grid",
        "5",
        "5",
        "--commands",
        "F",
    ]

    # WHEN the first execution runs
    monkeypatch.setattr(sys, "argv", argv_first)
    exit_code_first = main()
    captured_first = capsys.readouterr()

    # THEN the first execution ends at (0, 4) — raw target (0, -1) wraps to (0, 4)
    assert exit_code_first == 0
    assert captured_first.out == "Position: (0, 4)\nDirection: S\nObstacle: None\n"

    # WHEN a second execution uses a 10 x 10 grid, rover at (0, 0) facing South,
    # no obstacles, and command string F
    argv_second = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "S",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]
    monkeypatch.setattr(sys, "argv", argv_second)
    exit_code_second = main()
    captured_second = capsys.readouterr()

    # THEN the second execution applies wrapping for a 10 x 10 grid:
    # the raw target (0, -1) wraps to (0, 9), not (0, 4);
    # no grid dimensions from the first execution are present;
    # no persistent storage is read or written
    assert exit_code_second == 0
    assert captured_second.out == "Position: (0, 9)\nDirection: S\nObstacle: None\n"
    assert captured_second.err == ""


def test_grid_fe_001_1_s1_given_wrapped_result_when_cli_displays_then_to_stdout(
    monkeypatch, capsys
):
    """GRID-FE-001.1-S1: Display wrapped position on stdout."""
    # GIVEN the Command Processor returns position (0, 4), orientation South,
    # and no obstacle — produced when the rover at (0, 0) facing South on a
    # 5 x 5 grid executes F and wraps from raw target (0, -1) to (0, 4)
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "S",
        "--grid",
        "5",
        "5",
        "--commands",
        "F",
    ]
    monkeypatch.setattr(sys, "argv", argv)

    # WHEN the CLI receives the execution result
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the CLI writes the final position (0, 4) to stdout,
    # the final orientation South to stdout, and no obstacle
    assert exit_code == 0
    assert captured.out == "Position: (0, 4)\nDirection: S\nObstacle: None\n"
    assert captured.err == ""


def test_grid_story_001_s1_given_rover_south_at_0_0_when_f_then_wraps_to_0_4(
    monkeypatch, capsys
):
    """GRID-STORY-001-S1: Move forward beyond south boundary wraps to north edge."""
    # GIVEN the grid is 5 x 5 with no obstacles,
    # the rover starts at position (0, 0) facing South
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "S",
        "--grid",
        "5",
        "5",
        "--commands",
        "F",
    ]
    monkeypatch.setattr(sys, "argv", argv)

    # WHEN the operator submits command F
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the rover's final position is (0, 4), orientation South, no obstacle
    assert exit_code == 0
    assert captured.out == "Position: (0, 4)\nDirection: S\nObstacle: None\n"
    assert captured.err == ""


def test_grid_story_001_s2_given_rover_north_at_0_4_when_f_then_wraps_to_0_0(
    monkeypatch, capsys
):
    """GRID-STORY-001-S2: Move forward beyond north boundary wraps to south edge."""
    # GIVEN the grid is 5 x 5 with no obstacles,
    # the rover starts at position (0, 4) facing North
    argv = [
        "mars_rover",
        "--position",
        "0",
        "4",
        "--direction",
        "N",
        "--grid",
        "5",
        "5",
        "--commands",
        "F",
    ]
    monkeypatch.setattr(sys, "argv", argv)

    # WHEN the operator submits command F
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the rover's final position is (0, 0), orientation North, no obstacle
    assert exit_code == 0
    assert captured.out == "Position: (0, 0)\nDirection: N\nObstacle: None\n"
    assert captured.err == ""


def test_grid_story_001_s3_given_rover_east_at_4_0_when_f_then_wraps_to_0_0(
    monkeypatch, capsys
):
    """GRID-STORY-001-S3: Move forward beyond east boundary wraps to west edge."""
    # GIVEN the grid is 5 x 5 with no obstacles,
    # the rover starts at position (4, 0) facing East
    argv = [
        "mars_rover",
        "--position",
        "4",
        "0",
        "--direction",
        "E",
        "--grid",
        "5",
        "5",
        "--commands",
        "F",
    ]
    monkeypatch.setattr(sys, "argv", argv)

    # WHEN the operator submits command F
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the rover's final position is (0, 0), orientation East, no obstacle
    assert exit_code == 0
    assert captured.out == "Position: (0, 0)\nDirection: E\nObstacle: None\n"
    assert captured.err == ""


def test_grid_story_001_s4_given_rover_west_at_0_0_when_f_then_wraps_to_4_0(
    monkeypatch, capsys
):
    """GRID-STORY-001-S4: Move forward beyond west boundary wraps to east edge."""
    # GIVEN the grid is 5 x 5 with no obstacles,
    # the rover starts at position (0, 0) facing West
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "W",
        "--grid",
        "5",
        "5",
        "--commands",
        "F",
    ]
    monkeypatch.setattr(sys, "argv", argv)

    # WHEN the operator submits command F
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the rover's final position is (4, 0), orientation West, no obstacle
    assert exit_code == 0
    assert captured.out == "Position: (4, 0)\nDirection: W\nObstacle: None\n"
    assert captured.err == ""


def test_grid_story_001_s5_given_rover_south_at_0_4_when_b_then_wraps_to_0_0(
    monkeypatch, capsys
):
    """GRID-STORY-001-S5: Move backward beyond north boundary wraps to south edge."""
    # GIVEN the grid is 5 x 5 with no obstacles,
    # the rover starts at position (0, 4) facing South
    argv = [
        "mars_rover",
        "--position",
        "0",
        "4",
        "--direction",
        "S",
        "--grid",
        "5",
        "5",
        "--commands",
        "B",
    ]
    monkeypatch.setattr(sys, "argv", argv)

    # WHEN the operator submits command B
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the rover's final position is (0, 0), orientation South, no obstacle
    assert exit_code == 0
    assert captured.out == "Position: (0, 0)\nDirection: S\nObstacle: None\n"
    assert captured.err == ""


def test_grid_story_001_s6_given_rover_west_at_4_0_when_b_then_wraps_to_0_0(
    monkeypatch, capsys
):
    """GRID-STORY-001-S6: Move backward beyond east boundary wraps to west edge."""
    # GIVEN the grid is 5 x 5 with no obstacles,
    # the rover starts at position (4, 0) facing West
    argv = [
        "mars_rover",
        "--position",
        "4",
        "0",
        "--direction",
        "W",
        "--grid",
        "5",
        "5",
        "--commands",
        "B",
    ]
    monkeypatch.setattr(sys, "argv", argv)

    # WHEN the operator submits command B
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the rover's final position is (0, 0), orientation West, no obstacle
    assert exit_code == 0
    assert captured.out == "Position: (0, 0)\nDirection: W\nObstacle: None\n"
    assert captured.err == ""


def test_grid_infra_002_1_s1_given_obstacle_first_run_when_second_run_no_obstacles_then_no_carryover(  # noqa: E501
    monkeypatch, capsys
):
    """GRID-INFRA-002.1-S1: Obstacle set is not retained after the process exits."""
    # GIVEN a first execution uses a 10 x 10 grid with an obstacle at (0, 2),
    # rover at (0, 0) facing North, and command string FFF
    argv_first = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--obstacles",
        "0",
        "2",
        "--commands",
        "FFF",
    ]

    # WHEN the first execution runs
    monkeypatch.setattr(sys, "argv", argv_first)
    exit_code_first = main()
    captured_first = capsys.readouterr()

    # THEN the first execution halts at (0, 1) due to the obstacle at (0, 2)
    assert exit_code_first == 0
    assert captured_first.out == "Position: (0, 1)\nDirection: N\nObstacle: (0, 2)\n"

    # WHEN a second execution uses a 10 x 10 grid with no obstacles,
    # rover at (0, 0) facing North, and command string FFF
    argv_second = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFF",
    ]
    monkeypatch.setattr(sys, "argv", argv_second)
    exit_code_second = main()
    captured_second = capsys.readouterr()

    # THEN the second execution has no obstacle at (0, 2):
    # all three commands execute and the rover's final position is (0, 3);
    # no persistent storage is read or written
    assert exit_code_second == 0
    assert captured_second.out == "Position: (0, 3)\nDirection: N\nObstacle: None\n"
    assert captured_second.err == ""


def test_grid_fe_002_1_s1_given_obstacle_result_when_cli_displays_then_halt_to_stdout(
    monkeypatch, capsys
):
    """GRID-FE-002.1-S1: Display halt result with obstacle position."""
    # GIVEN the Command Processor returns position (0, 1), orientation North,
    # and obstacle position (0, 2) — produced by a 10 x 10 grid with an
    # obstacle at (0, 2), rover at (0, 0) facing North, command string FFF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--obstacles",
        "0",
        "2",
        "--commands",
        "FFF",
    ]

    # WHEN the CLI receives the obstacle result
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the CLI writes the last valid position (0, 1) to stdout,
    # the orientation North to stdout, and the obstacle position (0, 2) to stdout;
    # the obstacle outcome is not reported as a validation error or runtime error
    assert exit_code == 0
    assert captured.out == "Position: (0, 1)\nDirection: N\nObstacle: (0, 2)\n"
    assert captured.err == ""


def test_grid_story_002_s1_given_obstacle_at_0_2_when_fff_submitted_then_halts(
    monkeypatch, capsys
):
    """GRID-STORY-002-S1: Rover halts before an obstacle in a straight path."""
    # GIVEN the grid is 10 x 10 with an obstacle at (0, 2),
    # the rover starts at (0, 0) facing North, and command string FFF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--obstacles",
        "0",
        "2",
        "--commands",
        "FFF",
    ]

    # WHEN the operator submits the command sequence FFF
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the rover moves to (0, 1) on the first command,
    # halts before (0, 2) on the second command, and the result
    # carries position (0, 1), orientation North, and obstacle (0, 2)
    assert exit_code == 0
    assert captured.out == "Position: (0, 1)\nDirection: N\nObstacle: (0, 2)\n"
    assert captured.err == ""


def test_grid_story_002_s2_given_no_obstacle_when_fff_submitted_then_moves_freely(
    monkeypatch, capsys
):
    """GRID-STORY-002-S2: Rover moves freely when no obstacle is present."""
    # GIVEN the grid is 10 x 10 with no obstacles,
    # the rover starts at (0, 0) facing North, and command string FFF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFF",
    ]

    # WHEN the operator submits the command sequence FFF
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN all three commands execute and the rover's final position is (0, 3),
    # orientation North, and the result indicates no obstacle was encountered
    assert exit_code == 0
    assert captured.out == "Position: (0, 3)\nDirection: N\nObstacle: None\n"
    assert captured.err == ""


def test_grid_story_002_s3_given_obstacle_at_wrapped_cell_when_f_south_then_halts(
    monkeypatch, capsys
):
    """GRID-STORY-002-S3: Rover halts before an obstacle reached by wrapping."""
    # GIVEN the grid is 5 x 5 with an obstacle at (0, 4),
    # the rover starts at (0, 0) facing South, and command string F
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "S",
        "--grid",
        "5",
        "5",
        "--obstacles",
        "0",
        "4",
        "--commands",
        "F",
    ]

    # WHEN the operator submits command F
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the raw target (0, -1) wraps to (0, 4), which is blocked;
    # the rover halts at (0, 0) facing South and reports obstacle at (0, 4)
    assert exit_code == 0
    assert captured.out == "Position: (0, 0)\nDirection: S\nObstacle: (0, 4)\n"
    assert captured.err == ""


def test_command_fe_003_1_s1_given_fxf_command_when_cli_receives_error_then_stderr(
    monkeypatch, capsys
):
    """COMMAND-FE-003.1-S1: Descriptive error message written to stderr."""
    # GIVEN the CLI receives an invalid command string FXF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FXF",
    ]

    # WHEN the operator submits the input through the CLI
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the CLI writes a descriptive error message to stderr,
    # the error message identifies the invalid input, nothing on stdout
    assert exit_code == 1
    assert "X" in captured.err
    assert captured.out == ""


def test_command_story_003_s1_given_fblr_string_when_submitted_then_accepted(
    monkeypatch, capsys
):
    """COMMAND-STORY-003-S1: Valid command string accepted and parsed (E2E)."""
    # GIVEN grid 10x10, no obstacles, rover at (0,0) facing N, command string FBLR
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FBLR",
    ]

    # WHEN the operator submits the command string FBLR
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN validation succeeds, execution proceeds, final pos (0,0) facing N, no obs
    assert exit_code == 0
    assert captured.out == "Position: (0, 0)\nDirection: N\nObstacle: None\n"
    assert captured.err == ""


def test_command_story_003_s2_given_fxf_string_when_submitted_then_rejected(
    monkeypatch, capsys
):
    """COMMAND-STORY-003-S2: Command string with unrecognised character is rejected."""
    # GIVEN grid 10x10, no obstacles, rover at (0,0) facing N, command string FXF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FXF",
    ]

    # WHEN the operator submits the command string FXF
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN command string is rejected; error on stderr, nothing on stdout
    assert exit_code == 1
    assert "X" in captured.err
    assert captured.out == ""


def test_command_story_003_s3_given_ffzff_string_when_submitted_then_rejected(
    monkeypatch, capsys
):
    """COMMAND-STORY-003-S3: Validation rejects on the first unrecognised character."""
    # GIVEN grid 10x10, no obstacles, rover at (0,0) facing N, command string FFZFF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFZFF",
    ]

    # WHEN the operator submits the command string FFZFF
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN entire string is rejected; no F before Z executed; error on stderr
    assert exit_code == 1
    assert "Z" in captured.err
    assert captured.out == ""


def test_command_fe_004_1_s1_given_all_params_when_submitted_then_forwarded(
    monkeypatch, capsys
):
    """COMMAND-FE-004.1-S1: CLI forwards all parameters to Command Processor."""
    # GIVEN grid 10x10, obstacle at (3,4), position (0,0), orientation N, command F
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
        "--obstacles",
        "3",
        "4",
    ]

    # WHEN the operator submits the input through the CLI
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the CLI forwards all parameters and returns the execution result
    assert exit_code == 0
    assert "Position: (0, 1)" in captured.out
    assert "Direction: N" in captured.out
    assert "Obstacle: None" in captured.out
    assert captured.err == ""


def test_command_fe_004_1_s2_given_invalid_grid_dim_when_submitted_then_error_on_stderr(
    monkeypatch, capsys
):
    """COMMAND-FE-004.1-S2: CLI writes validation error to stderr for invalid params."""
    # GIVEN grid 0x10 (invalid dimension), position (0,0), orientation N
    # argparse uses type=int so 0 is a valid int; the Command Processor rejects it
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "0",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the CLI receives a validation error from the Command Processor
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the CLI writes error to stderr, nothing to stdout
    assert exit_code == 1
    assert "Error:" in captured.err
    assert captured.out == ""


def test_command_story_004_s1_given_all_valid_params_when_submitted_then_executes(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S1: All valid parameters initialise system and execute."""
    # GIVEN grid 10x10, position (3,4), orientation E,
    # obstacles at (1,1),(5,5),(9,0), command F
    argv = [
        "mars_rover",
        "--position",
        "3",
        "4",
        "--direction",
        "E",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
        "--obstacles",
        "1",
        "1",
        "5",
        "5",
        "9",
        "0",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN all validation passes, final position is (4,4), direction E, no obstacle
    assert exit_code == 0
    assert "Position: (4, 4)" in captured.out
    assert "Direction: E" in captured.out
    assert "Obstacle: None" in captured.out
    assert captured.err == ""


def test_command_story_004_s2_given_1x1_grid_when_submitted_then_accepted(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S2: 1x1 grid (minimum valid) is accepted."""
    # GIVEN grid 1x1, position (0,0), orientation N, no obstacles, command F
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "1",
        "1",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN validation succeeds and Mars Grid 1x1 is initialised (F wraps to (0,0))
    assert exit_code == 0
    assert "Position: (0, 0)" in captured.out
    assert captured.err == ""


def test_command_story_004_s3_given_zero_grid_dim_when_submitted_then_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S3: Grid dimension zero is rejected with error on stderr."""
    # GIVEN grid 0x10, position (0,0), orientation N
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "0",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN a validation error is reported, nothing on stdout
    assert exit_code == 1
    assert "Error:" in captured.err
    assert captured.out == ""


def test_command_story_004_s4_given_negative_grid_dim_when_submitted_then_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S4: Negative grid dimension is rejected with error."""
    # GIVEN grid -5x10, position (0,0), orientation N
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "-5",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN a validation error is reported, nothing on stdout
    assert exit_code == 1
    assert captured.out == ""


def test_command_story_004_s5_given_float_grid_dim_when_submitted_then_rejected(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S5: Non-integer grid dimension 5.5 is rejected by argparse."""
    # GIVEN grid 5.5x10 (non-integer width supplied via CLI)
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "5.5",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    with pytest.raises(SystemExit) as exc_info:
        main()
    captured = capsys.readouterr()

    # THEN argparse rejects the non-integer value with a non-zero exit code
    assert exc_info.value.code != 0
    assert "invalid int value" in captured.err or "5.5" in captured.err


def test_command_story_004_s6_given_float_start_coord_when_submitted_then_rejected(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S6: Non-integer starting coordinate 2.5 rejected by CLI."""
    # GIVEN grid 10x10, starting position (2.5, 3), orientation N
    argv = [
        "mars_rover",
        "--position",
        "2.5",
        "3",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    with pytest.raises(SystemExit) as exc_info:
        main()
    captured = capsys.readouterr()

    # THEN argparse rejects the non-integer value with a non-zero exit code
    assert exc_info.value.code != 0
    assert "invalid int value" in captured.err or "2.5" in captured.err


def test_command_story_004_s7_given_origin_in_5x5_grid_when_submitted_then_accepted(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S7: Non-negative position (0,0) within 5x5 grid is accepted."""
    # GIVEN grid 5x5, position (0,0), orientation N, no obstacles, command F
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "5",
        "5",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN validation succeeds and Rover Controller is initialised at (0,0)
    assert exit_code == 0
    assert "Position: (0, 1)" in captured.out
    assert captured.err == ""


def test_command_story_004_s8_given_negative_start_coord_when_submitted_then_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S8: Negative starting coordinate is rejected with error."""
    # GIVEN grid 10x10, starting position (-1, 5), orientation N
    argv = [
        "mars_rover",
        "--position",
        "-1",
        "5",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN a validation error is reported, nothing on stdout
    assert exit_code == 1
    assert "Error:" in captured.err
    assert captured.out == ""


def test_command_story_004_s9_given_start_outside_grid_when_submitted_then_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S9: Starting position exceeding grid dimensions is rejected."""
    # GIVEN grid 5x5, starting position (5, 3) — outside the grid
    argv = [
        "mars_rover",
        "--position",
        "5",
        "3",
        "--direction",
        "N",
        "--grid",
        "5",
        "5",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN a validation error is reported, nothing on stdout
    assert exit_code == 1
    assert "Error:" in captured.err
    assert captured.out == ""


def test_command_story_004_s10_given_orientation_s_when_submitted_then_accepted(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S10: Valid orientation S is accepted."""
    # GIVEN grid 10x10, position (0,5), orientation S, no obstacles, command F
    argv = [
        "mars_rover",
        "--position",
        "0",
        "5",
        "--direction",
        "S",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits with orientation S
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN validation succeeds and Rover Controller is initialised with South
    assert exit_code == 0
    assert "Direction: S" in captured.out
    assert captured.err == ""


def test_command_story_004_s11_given_invalid_orientation_when_submitted_then_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S11: Invalid orientation U is rejected with error."""
    # GIVEN grid 10x10, position (0,0), orientation U (not valid)
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "U",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN a validation error is reported, nothing on stdout
    assert exit_code == 1
    assert "Error:" in captured.err
    assert "U" in captured.err
    assert captured.out == ""


def test_command_story_004_s12_given_obstacle_outside_grid_when_submitted_then_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S12: Obstacle coordinate outside grid is rejected."""
    # GIVEN grid 10x10, obstacle at (10,5) — outside the grid
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
        "--obstacles",
        "10",
        "5",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN a validation error is reported, nothing on stdout
    assert exit_code == 1
    assert "Error:" in captured.err
    assert captured.out == ""


def test_command_story_004_s13_given_multi_obstacles_in_bounds_when_submitted_then_ok(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S13: Multiple in-bounds obstacles are accepted."""
    # GIVEN grid 10x10, obstacles at (2,3),(5,7),(9,9), position (0,0)
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
        "--obstacles",
        "2",
        "3",
        "5",
        "7",
        "9",
        "9",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN validation succeeds and Mars Grid is initialised with all three obstacles
    assert exit_code == 0
    assert "Position: (0, 1)" in captured.out
    assert captured.err == ""


def test_command_story_004_s14_given_start_on_obstacle_when_submitted_then_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-004-S14: Starting position on an obstacle is rejected."""
    # GIVEN grid 10x10, obstacle at (3,4), starting position (3,4)
    argv = [
        "mars_rover",
        "--position",
        "3",
        "4",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
        "--obstacles",
        "3",
        "4",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN a validation error is reported, nothing on stdout
    assert exit_code == 1
    assert "Error:" in captured.err
    assert captured.out == ""


def test_command_fe_005_1_s1_given_success_result_when_cli_runs_then_stdout_has_state(
    monkeypatch, capsys
):
    """COMMAND-FE-005.1-S1: CLI writes position, orientation, no obstacle to stdout."""
    # GIVEN CP returns position (2,2), orientation E, no obstacle
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFRFF",
    ]

    # WHEN the CLI receives the execution result
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the CLI writes position, orientation, obstacle status to stdout
    assert exit_code == 0
    assert "Position: (2, 2)" in captured.out
    assert "Direction: E" in captured.out
    assert "Obstacle: None" in captured.out
    assert captured.err == ""


def test_command_fe_005_1_s2_given_obstacle_result_when_cli_runs_then_obstacle_shown(
    monkeypatch, capsys
):
    """COMMAND-FE-005.1-S2: CLI writes position, orientation, obstacle to stdout."""
    # GIVEN CP returns position (0,1), orientation N, obstacle at (0,2)
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFF",
        "--obstacles",
        "0",
        "2",
    ]

    # WHEN the CLI receives the execution result
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the CLI writes position, orientation, and obstacle position to stdout
    assert exit_code == 0
    assert "Position: (0, 1)" in captured.out
    assert "Direction: N" in captured.out
    assert "Obstacle: (0, 2)" in captured.out
    assert captured.err == ""


def test_command_fe_005_2_s1_given_invalid_position_when_cli_runs_then_stderr_error(
    monkeypatch, capsys
):
    """COMMAND-FE-005.2-S1: CLI writes error to stderr; no result to stdout."""
    # GIVEN CP returns a validation error for starting position (-1, 0)
    argv = [
        "mars_rover",
        "--position",
        "-1",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the CLI receives the validation error
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN the CLI writes an error message to stderr; nothing to stdout
    assert exit_code == 1
    assert "Error:" in captured.err
    assert captured.out == ""


def test_command_fe_005_2_s2_given_runtime_error_when_propagates_then_no_catch(
    monkeypatch,
):
    """COMMAND-FE-005.2-S2: CLI allows unhandled exceptions to propagate."""
    import mars_rover.command_processor as cp

    # GIVEN an unhandled exception raised during domain execution
    def boom(*a, **kw):
        raise RuntimeError("unexpected defect")

    monkeypatch.setattr(cp.CommandProcessor, "execute", boom)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "mars_rover",
            "--position",
            "0",
            "0",
            "--direction",
            "N",
            "--grid",
            "10",
            "10",
            "--commands",
            "F",
        ],
    )

    # WHEN the exception propagates to the top level
    # THEN the CLI allows the exception to propagate (not caught as ValueError)
    with pytest.raises(RuntimeError, match="unexpected defect"):
        main()


def test_command_story_005_s1_given_no_obstacle_when_ffrff_then_stdout_final_state(
    monkeypatch, capsys
):
    """COMMAND-STORY-005-S1: Successful execution reports final state to stdout."""
    # GIVEN grid 10x10, no obstacles, rover at (0,0) facing N, command FFRFF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFRFF",
    ]

    # WHEN the operator submits the command sequence
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN final position (2,2), orientation E, no obstacle written to stdout
    assert exit_code == 0
    assert "Position: (2, 2)" in captured.out
    assert "Direction: E" in captured.out
    assert "Obstacle: None" in captured.out
    assert captured.err == ""


def test_command_story_005_s2_given_obstacle_when_fff_then_halt_reported_to_stdout(
    monkeypatch, capsys
):
    """COMMAND-STORY-005-S2: Execution halted by obstacle reports state and obstacle."""
    # GIVEN grid 10x10, obstacle at (0,2), rover at (0,0) facing N, command FFF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FFF",
        "--obstacles",
        "0",
        "2",
    ]

    # WHEN the operator submits the command sequence and execution proceeds
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN position (0,1), orientation N, obstacle (0,2) written to stdout
    assert exit_code == 0
    assert "Position: (0, 1)" in captured.out
    assert "Direction: N" in captured.out
    assert "Obstacle: (0, 2)" in captured.out
    assert captured.err == ""


def test_command_story_005_s3_given_invalid_position_when_submitted_then_stderr_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-005-S3: Validation error to stderr; no result to stdout."""
    # GIVEN grid 10x10, starting position (-1,0), orientation N, command F
    argv = [
        "mars_rover",
        "--position",
        "-1",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "F",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN a descriptive validation error is written to stderr; no result to stdout
    assert exit_code == 1
    assert "Error:" in captured.err
    assert captured.out == ""


def test_command_story_005_s4_given_invalid_command_when_fxf_then_stderr_error(
    monkeypatch, capsys
):
    """COMMAND-STORY-005-S4: Invalid command string reported to stderr; no result."""
    # GIVEN grid 10x10, no obstacles, rover at (0,0) facing N, command FXF
    argv = [
        "mars_rover",
        "--position",
        "0",
        "0",
        "--direction",
        "N",
        "--grid",
        "10",
        "10",
        "--commands",
        "FXF",
    ]

    # WHEN the operator submits these parameters
    monkeypatch.setattr(sys, "argv", argv)
    exit_code = main()
    captured = capsys.readouterr()

    # THEN a validation error identifying X is written to stderr; no result to stdout
    assert exit_code == 1
    assert "Error:" in captured.err
    assert "X" in captured.err
    assert captured.out == ""


def test_command_story_005_s5_given_runtime_error_when_propagates_then_traceback(
    monkeypatch,
):
    """COMMAND-STORY-005-S5: Unexpected runtime error propagates as Python exception."""
    import mars_rover.command_processor as cp

    # GIVEN valid input but an unhandled exception raised during execution
    def boom(*a, **kw):
        raise RuntimeError("programming defect")

    monkeypatch.setattr(cp.CommandProcessor, "execute", boom)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "mars_rover",
            "--position",
            "0",
            "0",
            "--direction",
            "N",
            "--grid",
            "10",
            "10",
            "--commands",
            "F",
        ],
    )

    # WHEN the exception propagates to the top level
    # THEN the exception propagates; Python writes the traceback to stderr
    with pytest.raises(RuntimeError, match="programming defect"):
        main()
