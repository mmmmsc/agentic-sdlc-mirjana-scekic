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
                self._direction = self._rotate_right(self._direction)
            elif command is Command.L:
                self._direction = self._rotate_left(self._direction)
            elif command is Command.F:
                self._position = self._move_forward(self._position, self._direction)
            elif command is Command.B:
                self._position = self._move_backward(self._position, self._direction)

        return ExecutionResult(self._position, self._direction)

    @staticmethod
    def _rotate_right(direction: Direction) -> Direction:
        """Rotate 90 degrees clockwise."""
        rotation_map = {
            Direction.N: Direction.E,
            Direction.E: Direction.S,
            Direction.S: Direction.W,
            Direction.W: Direction.N,
        }
        return rotation_map[direction]

    @staticmethod
    def _rotate_left(direction: Direction) -> Direction:
        """Rotate 90 degrees counter-clockwise."""
        rotation_map = {
            Direction.N: Direction.W,
            Direction.W: Direction.S,
            Direction.S: Direction.E,
            Direction.E: Direction.N,
        }
        return rotation_map[direction]

    def _move_forward(self, position: Position, direction: Direction) -> Position:
        """Calculate the next position when moving forward."""
        if direction is Direction.N:
            raw_target = Position(position.x, position.y + 1)
        elif direction is Direction.E:
            raw_target = Position(position.x + 1, position.y)
        elif direction is Direction.S:
            raw_target = Position(position.x, position.y - 1)
        else:  # West
            raw_target = Position(position.x - 1, position.y)

        # Wrap the target position
        wrapped = self._wrap(raw_target)
        return wrapped

    def _move_backward(self, position: Position, direction: Direction) -> Position:
        """Calculate the next position when moving backward."""
        if direction is Direction.N:
            raw_target = Position(position.x, position.y - 1)
        elif direction is Direction.E:
            raw_target = Position(position.x - 1, position.y)
        elif direction is Direction.S:
            raw_target = Position(position.x, position.y + 1)
        else:  # West
            raw_target = Position(position.x + 1, position.y)

        # Wrap the target position
        wrapped = self._wrap(raw_target)
        return wrapped

    def _wrap(self, position: Position) -> Position:
        """Apply boundary wrapping to a position."""
        wrapped_x = position.x % self._grid.width
        wrapped_y = position.y % self._grid.height
        return Position(wrapped_x, wrapped_y)
