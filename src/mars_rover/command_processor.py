"""Command Processor: parse, validate, and orchestrate command execution."""

from mars_rover.domain import Command


class CommandProcessor:
    """Parses and validates input, then orchestrates command execution."""

    def parse_commands(self, command_string: str) -> list[Command]:
        """Parse a command string into a list of Command enums."""
        commands = []
        for char in command_string:
            commands.append(Command(char))
        return commands
