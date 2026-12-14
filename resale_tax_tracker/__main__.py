from resale_tax_tracker.cli import main

import sys


def main_entry() -> int:
    return main(sys.argv[1:])


if __name__ == "__main__":
    raise SystemExit(main_entry())
