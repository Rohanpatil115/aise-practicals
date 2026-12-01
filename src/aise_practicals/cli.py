"""Command-line interface for aise-practicals."""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from aise_practicals import __version__
from aise_practicals.registry import (
    get_practical,
    get_practical_source,
    get_variants_for_group,
    list_practicals,
    read_note_text,
    search_practicals,
)


def _configure_utf8_streams() -> None:
    """Ensure stdout/stderr can emit UTF-8 on Windows consoles without crashing."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8")
            except Exception:
                pass


def _cmd_list() -> int:
    practicals = list_practicals()
    print("AISE Laboratory Practicals")
    print("=" * 78)
    print(f"{'ID':<6} {'Title':<42} {'Description'}")
    print("-" * 78)
    for p in practicals:
        print(f"{p.id:<6} {p.title:<42} {p.short_description}")
    print("-" * 78)
    print("Tip: Run `aise show <id>` to print source code (e.g. `aise show 2a` or `aise show bfs`).")
    print("     Run `aise info <id>` for objective, complexity, and sample I/O.")
    return 0


def _cmd_show(identifier: str) -> int:
    practical = get_practical(identifier)
    if practical is not None:
        source = get_practical_source(practical)
        sys.stdout.write(source)
        if not source.endswith("\n"):
            sys.stdout.write("\n")
        return 0

    variants = get_variants_for_group(identifier)
    if variants:
        print(f"Practical {identifier} has multiple variants:")
        for v in variants:
            print(f"  {v.id:<5} - {v.title}: {v.short_description}")
        print(f"\nUse `aise show {variants[0].id}` to view a specific variant.")
        return 0

    available = ", ".join(p.id for p in list_practicals())
    print(
        f"Error: Unknown practical ID or alias '{identifier}'.\n"
        f"Available IDs: {available}\n"
        "Run `aise list` to see all practicals and descriptions, or `aise search <keyword>`.",
        file=sys.stderr,
    )
    return 1


def _cmd_search(query: str) -> int:
    matches = search_practicals(query)
    if not matches:
        print(f"No practicals matched '{query}'. Run `aise list` to view all practicals.")
        return 0
    print(f"Search results for '{query}' ({len(matches)} found):")
    print("-" * 78)
    for p in matches:
        aliases = ", ".join(p.aliases)
        print(f"  [{p.id}] {p.title}")
        print(f"       {p.short_description}")
        print(f"       Aliases: {aliases}")
    return 0


def _cmd_info(identifier: str) -> int:
    practical = get_practical(identifier)
    if practical is None:
        variants = get_variants_for_group(identifier)
        if variants:
            print(f"Practical {identifier} has multiple variants:")
            for v in variants:
                print(f"  {v.id:<5} - {v.title}")
            print(f"\nUse `aise info {variants[0].id}` for details on a specific variant.")
            return 0
        available = ", ".join(p.id for p in list_practicals())
        print(
            f"Error: Unknown practical ID or alias '{identifier}'.\n"
            f"Available IDs: {available}",
            file=sys.stderr,
        )
        return 1

    print(f"Practical {practical.id}: {practical.title}")
    print("=" * 72)
    print(f"File            : {practical.filename}")
    print(f"Objective       : {practical.objective}")
    print(f"Algorithm       : {practical.algorithm}")
    print(f"Time Complexity : {practical.time_complexity}")
    print(f"Space Complexity: {practical.space_complexity}")
    print(f"Dependencies    : {practical.dependencies}")
    print(f"Sample I/O      : {practical.sample_io}")
    print(f"Aliases         : {', '.join(practical.aliases)}")
    print("=" * 72)
    print(f"View source code: aise show {practical.id}")
    return 0


def _cmd_notes() -> int:
    sys.stdout.write(read_note_text("algorithms.md"))
    return 0


def _cmd_viva() -> int:
    sys.stdout.write(read_note_text("viva.md"))
    return 0


def build_parser() -> argparse.ArgumentParser:
    """Construct the top-level argparse parser for the `aise` CLI."""
    parser = argparse.ArgumentParser(
        prog="aise",
        description=(
            "CLI tool for viewing standalone AI in Software Engineering (AISE) "
            "laboratory practicals, algorithm notes, and viva preparation."
        ),
    )
    parser.add_argument(
        "--version",
        "-V",
        action="version",
        version=f"aise-practicals {__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", metavar="COMMAND")

    subparsers.add_parser("list", help="List all practical IDs, titles, and descriptions.")

    show_parser = subparsers.add_parser(
        "show",
        help="Print the complete Python source code for a practical.",
    )
    show_parser.add_argument(
        "identifier",
        help="Practical ID (e.g. 1, 2a, 10) or alias (e.g. bfs, ucs, sudoku).",
    )

    search_parser = subparsers.add_parser(
        "search",
        help="Search practicals by title, keyword, or algorithm.",
    )
    search_parser.add_argument("query", nargs="+", help="Search keyword(s).")

    info_parser = subparsers.add_parser(
        "info",
        help="Display objective, algorithm, complexity, dependencies, and sample I/O.",
    )
    info_parser.add_argument(
        "identifier",
        help="Practical ID (e.g. 3, 4b) or alias (e.g. astar, queens).",
    )

    subparsers.add_parser("notes", help="Display bundled algorithm reference notes.")
    subparsers.add_parser("viva", help="Display important viva questions and answers.")

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    """Entry point for the `aise` CLI."""
    _configure_utf8_streams()
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0
    if args.command == "list":
        return _cmd_list()
    if args.command == "show":
        return _cmd_show(args.identifier)
    if args.command == "search":
        return _cmd_search(" ".join(args.query))
    if args.command == "info":
        return _cmd_info(args.identifier)
    if args.command == "notes":
        return _cmd_notes()
    if args.command == "viva":
        return _cmd_viva()

    parser.print_help()
    return 1
