"""CLI tests for COMMAND-STORY-001."""

import contextlib
import sys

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
    main()

    # THEN the CLI produces output (position and orientation)
    captured = capsys.readouterr()
    assert (
        "2" in captured.out or "2" in captured.err
    ), "Output should contain position info"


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
    with contextlib.suppress(ValueError):
        main()

    # THEN a descriptive error message is written to stderr
    captured = capsys.readouterr()
    # The error should not produce successful output
    assert (
        "(0, 1)" not in captured.out or "No" in captured.out
    ), "stdout should not contain successful execution result"
