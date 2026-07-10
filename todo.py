#!/usr/bin/env python3
"""
todo.py — A simple command-line to-do list manager.

Tasks are stored in tasks.json in the same directory as this script,
so your list persists between runs.

Run it with:
    python todo.py
"""

import json
import sys
from dataclasses import dataclass, asdict, field
from datetime import datetime
from pathlib import Path

# ---------------------------------------------------------------------------
# Checkpoint 1 — Data Model
# ---------------------------------------------------------------------------
# A dataclass is used (rather than a plain dict) because it gives us:
#   - named, typed fields with defaults
#   - a clean __repr__ for free
#   - easy conversion to/from dict via dataclasses.asdict()
#
# Fields:
#   title      - what the task is
#   done       - whether it's completed
#   priority   - stretch goal: "low" / "medium" / "high"
#   created_at - stretch goal: timestamp of when the task was added


@dataclass
class Task:
    title: str
    done: bool = False
    priority: str = "medium"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))

    def __repr__(self) -> str:
        status = "[x]" if self.done else "[ ]"
        return f"{status} {self.title} (priority: {self.priority}, added: {self.created_at})"


TASKS_FILE = Path(__file__).parent / "tasks.json"


# ---------------------------------------------------------------------------
# Checkpoint 2 — Load & Save to JSON
# ---------------------------------------------------------------------------

def load_tasks() -> list[Task]:
    """Read tasks.json and return a list of Task objects.

    If the file doesn't exist yet (e.g. first run), returns an empty list
    instead of crashing. If the file exists but is corrupted/unreadable,
    also fails gracefully with a warning rather than crashing.
    """
    if not TASKS_FILE.exists():
        return []

    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        print(f"Warning: could not read {TASKS_FILE.name} ({e}). Starting with an empty list.")
        return []

    tasks = []
    for item in raw_data:
        try:
            tasks.append(Task(**item))
        except TypeError:
            # Skip malformed entries rather than crashing the whole app
            print(f"Warning: skipping malformed task entry: {item}")
    return tasks


def save_tasks(tasks: list[Task]) -> None:
    """Write the current list of tasks back to tasks.json."""
    data = [asdict(t) for t in tasks]
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    except OSError as e:
        print(f"Error: could not save tasks ({e}).")


# ---------------------------------------------------------------------------
# Checkpoint 3 — CLI Menu Loop
# ---------------------------------------------------------------------------

MENU = """
==== To-Do List ====
1. Add task
2. List tasks
3. Complete task
4. Delete task
5. Quit
"""


def add_task(tasks: list[Task]) -> None:
    title = input("Task title: ").strip()
    if not title:
        print("Task title can't be empty. Nothing added.")
        return

    priority = input("Priority (low/medium/high) [medium]: ").strip().lower()
    if priority not in ("low", "medium", "high"):
        priority = "medium"

    tasks.append(Task(title=title, priority=priority))
    save_tasks(tasks)
    print(f"Added: {title}")


def list_tasks(tasks: list[Task]) -> None:
    if not tasks:
        print("No tasks yet. Add one!")
        return

    print("\n--- Pending ---")
    pending = [(i, t) for i, t in enumerate(tasks, start=1) if not t.done]
    if pending:
        for i, t in pending:
            print(f"{i}. {t}")
    else:
        print("(none)")

    print("\n--- Done ---")
    done = [(i, t) for i, t in enumerate(tasks, start=1) if t.done]
    if done:
        for i, t in done:
            print(f"{i}. {t}")
    else:
        print("(none)")
    print()


def _prompt_task_number(tasks: list[Task], action: str) -> int | None:
    """Ask for a task number and validate it. Returns a 0-based index or None."""
    raw = input(f"Enter task number to {action}: ").strip()

    # Checkpoint 4 — Error Handling: non-numeric input
    if not raw.isdigit():
        print("That's not a valid number. Please try again.")
        return None

    num = int(raw)

    # Checkpoint 4 — Error Handling: out-of-range task number
    if num < 1 or num > len(tasks):
        print(f"No task numbered {num}. Use 'List' to see valid task numbers.")
        return None

    return num - 1


def complete_task(tasks: list[Task]) -> None:
    if not tasks:
        print("No tasks to complete.")
        return

    idx = _prompt_task_number(tasks, "complete")
    if idx is None:
        return

    tasks[idx].done = True
    save_tasks(tasks)
    print(f"Marked as done: {tasks[idx].title}")


def delete_task(tasks: list[Task]) -> None:
    if not tasks:
        print("No tasks to delete.")
        return

    idx = _prompt_task_number(tasks, "delete")
    if idx is None:
        return

    removed = tasks.pop(idx)
    save_tasks(tasks)
    print(f"Deleted: {removed.title}")


def main() -> None:
    tasks = load_tasks()

    while True:
        print(MENU)
        choice = input("Choose an option (1-5): ").strip()

        # Checkpoint 4 — Error Handling: invalid menu choice
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGoodbye!")
        sys.exit(0)
