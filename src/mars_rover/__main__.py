"""Entry point for running the application via python -m mars_rover.

Implements: COMMAND-FE-001.1-S1, COMMAND-STORY-001-S1.
"""

import sys

from mars_rover.cli import main

if __name__ == "__main__":
    sys.exit(main())
