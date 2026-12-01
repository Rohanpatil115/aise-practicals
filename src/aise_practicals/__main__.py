"""Allow running the CLI via `python -m aise_practicals`."""

import sys

from aise_practicals.cli import main

if __name__ == "__main__":
    sys.exit(main())
