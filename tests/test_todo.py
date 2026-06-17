import json

from todo import (
    add_task,
    clear_completed_tasks,
    complete_task,
    delete_task,
    load_tasks,
    main,
)


def test_add_task(tmp_path):
    todo_file = tmp_path / "todos.json"

    task = add_task("Buy milk", todo_file)

    assert task == {"id": 1, "title": "Buy milk", "done": False}
    assert load_tasks(todo_file) == [task]


def test_add_task_saves_json_file(tmp_path):
    todo_file = tmp_path / "todos.json"

    add_task("Buy milk", todo_file)

    assert todo_file.exists()
    assert json.loads(todo_file.read_text(encoding="utf-8")) == [
        {"id": 1, "title": "Buy milk", "done": False},
    ]


def test_complete_task(tmp_path):
    todo_file = tmp_path / "todos.json"
    task = add_task("Buy milk", todo_file)

    completed_task = complete_task(task["id"], todo_file)

    assert completed_task["done"] is True
    assert load_tasks(todo_file)[0]["done"] is True


def test_delete_task(tmp_path):
    todo_file = tmp_path / "todos.json"
    task = add_task("Buy milk", todo_file)

    deleted_task = delete_task(task["id"], todo_file)

    assert deleted_task == task
    assert load_tasks(todo_file) == []


def test_clear_completed_tasks(tmp_path):
    todo_file = tmp_path / "todos.json"
    add_task("Buy milk", todo_file)
    task = add_task("Write tests", todo_file)
    complete_task(task["id"], todo_file)

    removed_count = clear_completed_tasks(todo_file)

    assert removed_count == 1
    assert load_tasks(todo_file) == [
        {"id": 1, "title": "Buy milk", "done": False},
    ]


def test_cli_add_and_list(tmp_path, capsys):
    todo_file = tmp_path / "todos.json"

    assert main(["--file", str(todo_file), "add", "Buy", "milk"]) == 0
    assert main(["--file", str(todo_file), "list"]) == 0

    output = capsys.readouterr().out
    assert "Added #1: Buy milk" in output
    assert "[ ] 1  Buy milk" in output


def test_cli_delete(tmp_path, capsys):
    todo_file = tmp_path / "todos.json"
    main(["--file", str(todo_file), "add", "Buy", "milk"])

    assert main(["--file", str(todo_file), "delete", "1"]) == 0
    assert load_tasks(todo_file) == []

    output = capsys.readouterr().out
    assert "Deleted #1: Buy milk" in output
