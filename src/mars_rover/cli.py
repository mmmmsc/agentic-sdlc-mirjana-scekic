"""CLI interface layer (architecture 5.4.1).

Implements: COMMAND-FE-001.1-S1, COMMAND-FE-001.2-S1, COMMAND-FE-001.2-S2,
COMMAND-INFRA-001.2-S1, COMMAND-INFRA-001.3-S1, COMMAND-INFRA-001.3-S2,
COMMAND-INFRA-001.3-S3.
"""

import argparse
import sys

from mars_rover.command_processor import CommandProcessor
from mars_rover.domain import Direction, Position


def main() -> int:
    """Main CLI entry point.

    Serves: COMMAND-FE-001.1-S1, COMMAND-FE-001.2-S1, COMMAND-FE-001.2-S2,
    COMMAND-INFRA-001.3-S1, COMMAND-INFRA-001.3-S2, COMMAND-INFRA-001.3-S3.
    """
    parser = argparse.ArgumentParser(description="Mars Rover CLI")
    parser.add_argument(
        "--position",
        type=int,
        nargs=2,
        required=True,
        metavar=("X", "Y"),
        help="Starting position (x y)",
    )
    parser.add_argument(
        "--direction",
        type=str,
        required=True,
        choices=["N", "E", "S", "W"],
        help="Starting direction",
    )
    parser.add_argument(
        "--grid",
        type=int,
        nargs=2,
        required=True,
        metavar=("WIDTH", "HEIGHT"),
        help="Grid dimensions (width height)",
    )
    parser.add_argument(
        "--commands",
        type=str,
        required=True,
        help="Command sequence (e.g., FFRFF)",
    )
    parser.add_argument(
        "--obstacles",
        type=int,
        nargs="*",
        default=[],
        metavar="POS",
        help="Obstacle positions (x1 y1 x2 y2 ...)",
    )

    args = parser.parse_args()

    # Parse input
    position = Position(args.position[0], args.position[1])
    direction = Direction(args.direction)
    grid_width, grid_height = args.grid
    command_string = args.commands

    # Parse obstacles
    obstacles = set()
    if args.obstacles:
        for i in range(0, len(args.obstacles), 2):
            if i + 1 < len(args.obstacles):
                obstacles.add(Position(args.obstacles[i], args.obstacles[i + 1]))

    # Execute
    try:
        processor = CommandProcessor()
        result = processor.execute(
            position, direction, grid_width, grid_height, obstacles, command_string
        )

        # Output result
        print(f"Position: ({result.position.x}, {result.position.y})")
        print(f"Direction: {result.direction.value}")
        if result.obstacle:
            print(f"Obstacle: ({result.obstacle.x}, {result.obstacle.y})")
        else:
            print("Obstacle: None")
        return 0
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
