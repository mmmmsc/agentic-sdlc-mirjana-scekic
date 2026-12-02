"""CLI tests for COMMAND-STORY-001."""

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
