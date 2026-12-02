"""Command Processor: parse, validate, and orchestrate command execution.

Implements: COMMAND-BE-001.1, COMMAND-BE-001.2, COMMAND-BE-002.3.
"""

from mars_rover.domain import Command, Direction, ExecutionResult, Position
from mars_rover.mars_grid import MarsGrid
from mars_rover.rover_controller import RoverController


class CommandProcessor:
    """Parses and validates input, then orchestrates command execution.

    Serves: COMMAND-BE-001.1, COMMAND-BE-001.2, COMMAND-BE-002.3,
    COMMAND-FE-001.1.
    """

    def parse_commands(self, command_string: str) -> list[Command]:
        """Parse a command string into a list of Command enums.

        Serves: COMMAND-BE-001.1.
        """
        commands = []
        for char in command_string:
            try:
                commands.append(Command(char))
            except ValueError:
                raise ValueError(f"Invalid command: '{char}'") from None
        return commands

    def execute(
        self,
        position: Position,
        direction: Direction,
        grid_width: int,
        grid_height: int,
        obstacles: set[Position],
        command_string: str,
    ) -> ExecutionResult:
        """Initialize components and execute the command sequence.

        Serves: COMMAND-BE-001.2, COMMAND-BE-002.3,
        COMMAND-FE-001.1.
        """
        # Parse commands
        commands = self.parse_commands(command_string)

        # Initialize Mars Grid
        grid = MarsGrid(grid_width, grid_height, obstacles)

        # Initialize Rover Controller
        rover = RoverController(position, direction, grid)

        # Execute commands
        return rover.execute(commands)
