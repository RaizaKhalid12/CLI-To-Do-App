# To-Do CLI

A simple command-line to-do list manager written in Python. Add, list,
complete, and delete tasks — your list is saved to `tasks.json` so it
persists between runs.

## Features

- Add tasks with a title and priority (low / medium / high)
- List tasks, grouped into **Pending** and **Done**
- Mark tasks as complete
- Delete tasks
- Data is saved automatically after every change (no "save" step needed)
- Handles a missing/corrupted `tasks.json`, invalid menu choices, and
  invalid task numbers without crashing

## Requirements

- Python 3.10+ (uses the `list[Task]` / `int | None` type hint syntax)
- No external dependencies — just the standard library

## Running it

```bash
python todo.py
```

You'll see a menu:

```
==== To-Do List ====
1. Add task
2. List tasks
3. Complete task
4. Delete task
5. Quit

Choose an option (1-5):
```

## Example session

```
Choose an option (1-5): 1
Task title: Buy milk
Priority (low/medium/high) [medium]: low
Added: Buy milk

Choose an option (1-5): 1
Task title: Finish report
Priority (low/medium/high) [medium]: high
Added: Finish report

Choose an option (1-5): 2

--- Pending ---
1. [ ] Buy milk (priority: low, added: 2026-07-10T10:17:53)
2. [ ] Finish report (priority: high, added: 2026-07-10T10:17:53)

--- Done ---
(none)

Choose an option (1-5): 3
Enter task number to complete: 1
Marked as done: Buy milk

Choose an option (1-5): 4
Enter task number to delete: 2
Deleted: Finish report

Choose an option (1-5): 5
Goodbye!
```

## Data storage

Tasks are stored in `tasks.json` in the same folder as `todo.py`, as a
list of objects like:

```json
[
  {
    "title": "Buy milk",
    "done": false,
    "priority": "low",
    "created_at": "2026-07-10T10:17:53"
  }
]
```

If `tasks.json` doesn't exist yet (e.g. the first time you run the app),
it's created automatically once you add your first task. If the file
ever becomes unreadable/corrupted, the app warns you and starts with an
empty list instead of crashing.

## Possible next steps (stretch goals)

- Due dates
- Filtering the list by status or priority
- Rebuilding the menu with `argparse` for one-shot commands, e.g.:
  ```bash
  python todo.py add "Buy milk"
  python todo.py list
  ```
