"""Command-line interface."""

from __future__ import annotations

import argparse
import sys

from kongali_llmsec import __version__
from kongali_llmsec.evidence import validate_file


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="kongali-llmsec",
        description="KONGALI1720 LLM Security Research Utilities",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser(
        "validate",
        help="Validate an assessment evidence manifest.",
    )

    validate_parser.add_argument("file", help="Assessment JSON file.")

    args = parser.parse_args()

    if args.command == "validate":
        errors = validate_file(args.file)

        if errors:
            for error in errors:
                print(f"[ERROR] {error}")
            sys.exit(1)

        print("[OK] Assessment manifest is structurally valid.")


if __name__ == "__main__":
    main()
