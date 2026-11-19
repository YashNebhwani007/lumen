"""
Lumen Command-Line Interface (CLI).
Provides terminal commands for local document parsing, summarization, and RAG Q&A.
"""

import argparse
import sys


def build_parser() -> argparse.ArgumentParser:
    """Construct top-level argument parser for lumen command."""
    parser = argparse.ArgumentParser(
        prog="lumen",
        description="Lumen - Document Intelligence CLI",
    )
    subparsers = parser.add_subparsers(dest="subcommand", help="Available subcommands")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Main CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.subcommand:
        parser.print_help()
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
