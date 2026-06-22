"""Command line interface for hello-world."""

from __future__ import annotations

import argparse

from .core import greet


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="hello-world",
        description="Print a friendly greeting.",
    )
    parser.add_argument(
        "name",
        nargs="?",
        default="World",
        help="Name to greet. Defaults to World.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the command line interface."""
    parser = build_parser()
    args = parser.parse_args(argv)

    print(greet(args.name))
    return 0
