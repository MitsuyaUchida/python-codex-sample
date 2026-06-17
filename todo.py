import argparse
import json
from pathlib import Path


DEFAULT_TODO_FILE = ".todos.json"


def load_tasks(todo_file=DEFAULT_TODO_FILE):
    path = Path(todo_file)
    if not path.exists():
        return []

    try:
        tasks = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid todo file: {path}") from exc

    if not isinstance(tasks, list):
        raise ValueError(f"Invalid todo file: {path}")

    return tasks


def save_tasks(tasks, todo_file=DEFAULT_TODO_FILE):
    path = Path(todo_file)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def next_task_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def add_task(title, todo_file=DEFAULT_TODO_FILE):
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty")

    tasks = load_tasks(todo_file)
    task = {"id": next_task_id(tasks), "title": title, "done": False}
    tasks.append(task)
    save_tasks(tasks, todo_file)
    return task


def get_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise ValueError(f"Task #{task_id} was not found")


def complete_task(task_id, todo_file=DEFAULT_TODO_FILE):
    tasks = load_tasks(todo_file)
    task = get_task(tasks, task_id)
    task["done"] = True
    save_tasks(tasks, todo_file)
    return task


def delete_task(task_id, todo_file=DEFAULT_TODO_FILE):
    tasks = load_tasks(todo_file)
    task = get_task(tasks, task_id)
    tasks = [item for item in tasks if item["id"] != task_id]
    save_tasks(tasks, todo_file)
    return task


def clear_completed_tasks(todo_file=DEFAULT_TODO_FILE):
    tasks = load_tasks(todo_file)
    remaining_tasks = [task for task in tasks if not task["done"]]
    removed_count = len(tasks) - len(remaining_tasks)
    save_tasks(remaining_tasks, todo_file)
    return removed_count


def format_task(task):
    status = "x" if task["done"] else " "
    return f"[{status}] {task['id']}  {task['title']}"


def create_parser():
    parser = argparse.ArgumentParser(description="Manage a simple TODO list.")
    parser.add_argument(
        "--file",
        default=DEFAULT_TODO_FILE,
        help=f"Path to the TODO data file. Default: {DEFAULT_TODO_FILE}",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a TODO item.")
    add_parser.add_argument("title", nargs="+", help="TODO title.")

    subparsers.add_parser("list", help="List TODO items.")

    done_parser = subparsers.add_parser("done", help="Mark a TODO item as done.")
    done_parser.add_argument("id", type=int, help="TODO id.")

    delete_parser = subparsers.add_parser("delete", help="Delete a TODO item.")
    delete_parser.add_argument("id", type=int, help="TODO id.")

    subparsers.add_parser("clear-done", help="Delete all completed TODO items.")

    return parser


def main(argv=None):
    parser = create_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "add":
            title = " ".join(args.title)
            task = add_task(title, args.file)
            print(f"Added #{task['id']}: {task['title']}")
            return 0

        if args.command == "list":
            tasks = load_tasks(args.file)
            if not tasks:
                print("No todos.")
                return 0

            for task in tasks:
                print(format_task(task))
            return 0

        if args.command == "done":
            task = complete_task(args.id, args.file)
            print(f"Completed #{task['id']}: {task['title']}")
            return 0

        if args.command == "delete":
            task = delete_task(args.id, args.file)
            print(f"Deleted #{task['id']}: {task['title']}")
            return 0

        if args.command == "clear-done":
            removed_count = clear_completed_tasks(args.file)
            print(f"Deleted {removed_count} completed todo(s).")
            return 0
    except ValueError as exc:
        parser.exit(1, f"Error: {exc}\n")

    parser.error(f"Unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
