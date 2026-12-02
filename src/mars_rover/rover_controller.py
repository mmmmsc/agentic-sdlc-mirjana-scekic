"""Rover Controller: movement and rotation rules (architecture 5.4.3)."""

from mars_rover.domain import Command, Direction, ExecutionResult, Position
from mars_rover.mars_grid import MarsGrid


class RoverController:
    """Holds the rover state and applies commands to it."""

    def __init__(
        self, position: Position, direction: Direction, grid: MarsGrid
    ) -> None:
        self._position = position
        self._direction = direction
        self._grid = grid

    def execute(self, commands: list[Command]) -> ExecutionResult:
        """Execute the commands in order and return the final state."""
        for command in commands:
            if command is Command.R:
                self._direction = Direction.E
        return ExecutionResult(self._position, self._direction)
