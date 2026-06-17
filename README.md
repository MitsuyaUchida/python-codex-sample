# TODO CLI

A small command-line TODO application written in Python.

## Features

- Add tasks
- List tasks
- Delete tasks
- Save tasks to a JSON file
- Run tests with pytest

## Usage

Add a task:

```bash
python todo.py add "Buy milk"
```

List tasks:

```bash
python todo.py list
```

Delete a task:

```bash
python todo.py delete 1
```

By default, tasks are saved to `.todos.json` in the current directory.
Use `--file` to choose another JSON file:

```bash
python todo.py --file my-todos.json add "Write tests"
python todo.py --file my-todos.json list
python todo.py --file my-todos.json delete 1
```

## Development

Run tests:

```bash
pytest
```
