"""Command-line entry point for the local data engineering academy."""

from __future__ import annotations

import argparse

from academy.config import DEFAULT_PORT
from academy.http_server import start_server


def main(argv: list[str] | None = None) -> None:
    """Parse command-line options and start the classroom portal."""
    parser = argparse.ArgumentParser(
        description="Run the local SkillForge for Data Engineering portal"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=DEFAULT_PORT,
        help=f"Port to listen on (default: {DEFAULT_PORT})",
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Start without opening a browser tab",
    )
    arguments = parser.parse_args(argv)
    start_server(
        port=arguments.port,
        open_browser=not arguments.no_browser,
    )


if __name__ == "__main__":
    main()
