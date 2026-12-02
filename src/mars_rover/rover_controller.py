"""Rover Controller: movement and rotation rules (architecture 5.4.3).

Implements: ROVER-BE-002.1-S1, COMMAND-BE-001.2-S1.
"""

from mars_rover.domain import Command, Direction, ExecutionResult, Position
from mars_rover.mars_grid import MarsGrid


class RoverController:
    """Holds the rover state and applies commands to it.

    Serves: ROVER-BE-002.1-S1, COMMAND-BE-001.2-S1.
    """

    def __init__(
        self, position: Position, direction: Direction, grid: MarsGrid
    ) -> None:
        """Initialize rover with position, direction, and grid.

        Serves: ROVER-BE-002.1-S1, COMMAND-BE-001.2-S1.
        """
        self._position = position
        self._direction = direction
        self._grid = grid

    def execute(self, commands: list[Command]) -> ExecutionResult:
        """Execute the commands in order and return the final state.

        Serves: ROVER-BE-002.1-S1, COMMAND-BE-001.2-S1.
        """
        for command in commands:
            if command is Command.R:
                self._direction = self._rotate_right(self._direction)
            elif command is Command.L:
                self._direction = self._rotate_left(self._direction)
            elif command is Command.F:
                halted = self._attempt_move(forward=True)
                if halted is not None:
                    return halted
            elif command is Command.B:
                halted = self._attempt_move(forward=False)
                if halted is not None:
                    return halted

        return ExecutionResult(self._position, self._direction)

    def _attempt_move(self, forward: bool) -> ExecutionResult | None:
        """Compute the target cell, wrap it, and halt on a blocked cell.

        Returns an ExecutionResult carrying the obstacle when the target
        cell is blocked, or None when the move succeeds.

        Serves: ROVER-INFRA-003.1-S1.
        """
        step = 1 if forward else -1
        if self._direction is Direction.N:
            raw_target = Position(self._position.x, self._position.y + step)
        elif self._direction is Direction.E:
            raw_target = Position(self._position.x + step, self._position.y)
        elif self._direction is Direction.S:
            raw_target = Position(self._position.x, self._position.y - step)
        else:  # West
            raw_target = Position(self._position.x - step, self._position.y)

        wrapped = self._wrap(raw_target)
        if self._grid.is_blocked(wrapped):
            return ExecutionResult(self._position, self._direction, obstacle=wrapped)
        self._position = wrapped
        return None

    @staticmethod
    def _rotate_right(direction: Direction) -> Direction:
        """Rotate 90 degrees clockwise.

        Serves: ROVER-BE-002.1-S1, COMMAND-BE-001.2-S1.
        """
        rotation_map = {
            Direction.N: Direction.E,
            Direction.E: Direction.S,
            Direction.S: Direction.W,
            Direction.W: Direction.N,
        }
        return rotation_map[direction]

    @staticmethod
    def _rotate_left(direction: Direction) -> Direction:
        """Rotate 90 degrees counter-clockwise.

        Serves: ROVER-BE-002.1 (L rotation, scenarios follow in Module 6).
        """
        rotation_map = {
            Direction.N: Direction.W,
            Direction.W: Direction.S,
            Direction.S: Direction.E,
            Direction.E: Direction.N,
        }
        return rotation_map[direction]

    def _wrap(self, position: Position) -> Position:
        """Apply boundary wrapping to a position.

        Serves: GRID-BE-001.1 (wrapping, scenarios follow in Module 6).
        """
        wrapped_x = position.x % self._grid.width
        wrapped_y = position.y % self._grid.height
        return Position(wrapped_x, wrapped_y)
