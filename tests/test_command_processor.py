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
