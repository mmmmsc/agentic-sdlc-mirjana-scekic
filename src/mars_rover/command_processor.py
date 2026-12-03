"""Command Processor: parse, validate, and orchestrate command execution.

Implements: COMMAND-BE-001.1-S1, COMMAND-BE-001.1-S2, COMMAND-BE-001.2-S1.
"""

from mars_rover.domain import Command, Direction, ExecutionResult, Position
from mars_rover.mars_grid import MarsGrid
from mars_rover.rover_controller import RoverController


class CommandProcessor:
    """Parses and validates input, then orchestrates command execution.

    Serves: COMMAND-BE-001.1-S1, COMMAND-BE-001.1-S2, COMMAND-BE-001.2-S1.
    """

    def parse_commands(self, command_string: str) -> list[Command]:
        """Parse a command string into a list of Command enums.

        Serves: COMMAND-BE-001.1-S1, COMMAND-BE-001.1-S2.
        """
        commands = []
        for char in command_string:
            try:
                commands.append(Command(char))
            except ValueError:
                raise ValueError(f"Invalid command: '{char}'") from None
        return commands

    def validate_starting_state(
        self,
        position: Position,
        direction,
        grid_width: int,
        grid_height: int,
        obstacles: set,
    ) -> None:
        """Validate obstacles, start position and orientation.

        Serves: COMMAND-BE-002.1-S2 to S5, COMMAND-BE-002.2-S3.
        """
        # Validate grid width is not a float
        if isinstance(grid_width, float):
            raise ValueError(
                f"Invalid grid width: {grid_width} (must be a positive integer)"
            )

        # Validate starting coordinates are not floats
        if isinstance(position.x, float):
            raise ValueError(
                f"Invalid starting position: ({position.x}, {position.y})"
                " (coordinates must be integers)"
            )

        # Validate obstacle positions are inside the grid
        for obs in obstacles:
            if obs.x < 0 or obs.y < 0 or obs.x >= grid_width or obs.y >= grid_height:
                raise ValueError(
                    f"Invalid obstacle position: ({obs.x}, {obs.y})"
                    " (must be inside the grid)"
                )
        # Validate orientation (accepts Direction and text like "N")
        try:
            Direction(direction)
        except ValueError:
            raise ValueError(f"Invalid direction: '{direction}'") from None
        if position in obstacles:
            raise ValueError(
                f"Invalid starting position: ({position.x}, {position.y})"
                " (starting cell is occupied by an obstacle)"
            )
        if position.x < 0 or position.y < 0:
            raise ValueError(
                f"Invalid starting position: ({position.x}, {position.y})"
                " (coordinates must be non-negative)"
            )
        if position.x >= grid_width:
            raise ValueError(
                f"Invalid starting position: ({position.x}, {position.y})"
                " (position must be inside the grid)"
            )
        if position.y >= grid_height:
            raise ValueError(
                f"Invalid starting position: ({position.x}, {position.y})"
                " (position must be inside the grid)"
            )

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

        Serves: COMMAND-BE-001.2-S1, COMMAND-BE-002.1-S2, COMMAND-BE-002.2-S3.
        """
        # Validate the starting state before constructing any domain object
        self.validate_starting_state(
            position, direction, grid_width, grid_height, obstacles
        )
        # Convert direction string to enum after validation
        direction = Direction(direction)

        # Parse commands
        commands = self.parse_commands(command_string)

        # Initialize Mars Grid
        grid = MarsGrid(grid_width, grid_height, obstacles)

        # Initialize Rover Controller
        rover = RoverController(position, direction, grid)

        # Execute commands
        return rover.execute(commands)
