"""Command-line interface: python -m task_tracker <command>."""

import argparse
import sys
from pathlib import Path

from .models import PRIORITIES
from .storage import DEFAULT_FILE, TaskStore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="task_tracker", description="A tiny to-do list.")
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE, help="where tasks are stored")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add a new task")
    add.add_argument("title", help="task description")
    add.add_argument("-p", "--priority", choices=PRIORITIES, default="medium")

    ls = sub.add_parser("list", help="list tasks")
    ls.add_argument("--pending", action="store_true", help="hide completed tasks")

    done = sub.add_parser("done", help="mark a task as done")
    done.add_argument("id", type=int)

    delete = sub.add_parser("delete", help="delete a task")
    delete.add_argument("id", type=int)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    store = TaskStore(args.file)

    try:
        if args.command == "add":
            task = store.add(args.title, args.priority)
            print(f"Added: {task}")
        elif args.command == "list":
            tasks = store.list(show_done=not args.pending)
            if not tasks:
                print("No tasks yet. Add one with: python -m task_tracker add \"My task\"")
            for task in tasks:
                print(task)
        elif args.command == "done":
            print(f"Completed: {store.complete(args.id)}")
        elif args.command == "delete":
            print(f"Deleted: {store.delete(args.id)}")
    except (KeyError, ValueError) as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1
    return 0
