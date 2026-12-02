"""Entry point for running the application via python -m mars_rover."""

import sys

from mars_rover.cli import main

if __name__ == "__main__":
    sys.exit(main())
