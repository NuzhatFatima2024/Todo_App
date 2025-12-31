# Todo CLI App

A command-line interface todo application that allows users to manage tasks with persistent storage. The application supports adding, viewing, updating, deleting, and marking tasks as complete/incomplete. Tasks are saved to a JSON file in your home directory and persist between application runs.

## Features

- Add tasks with titles and optional descriptions
- View all tasks with their ID, title, description, and status
- Update task titles and descriptions
- Delete tasks by ID
- Mark tasks as complete or incomplete
- Tasks persist between application runs using JSON file storage
- File locking prevents data corruption during concurrent access
- Automatic backup mechanism to prevent data loss

## Prerequisites

- Python 3.13+
- UV package manager

## Installation

1. Clone the repository
2. Install UV if you haven't already:
   ```bash
   pip install uv
   ```
3. Install the project dependencies:
   ```bash
   uv sync
   ```

## Usage

Run the application using UV:

```bash
uv run python src/cli/main.py [command] [arguments]
```

### Available Commands

#### Add a Task
```bash
uv run python src/cli/main.py add "Task title" "Optional description"
```

#### View All Tasks
```bash
uv run python src/cli/main.py list
```

#### Update a Task
```bash
uv run python src/cli/main.py update <task_id> "New title" "Optional new description"
```

#### Delete a Task
```bash
uv run python src/cli/main.py delete <task_id>
```

#### Mark Task as Complete
```bash
uv run python src/cli/main.py complete <task_id>
```

#### Mark Task as Incomplete
```bash
uv run python src/cli/main.py incomplete <task_id>
```

## Example Usage

1. Add a new task:
   ```bash
   uv run python src/cli/main.py add "Buy groceries" "Milk, eggs, bread"
   ```

2. View all tasks:
   ```bash
   uv run python src/cli/main.py list
   ```

3. Mark a task as complete (assuming it has ID 1):
   ```bash
   uv run python src/cli/main.py complete 1
   ```

4. Update a task (assuming it has ID 1):
   ```bash
   uv run python src/cli/main.py update 1 "Buy groceries and cook dinner" "Milk, eggs, bread, chicken"
   ```

## Architecture

The application follows a clean architecture with separation of concerns:

- `src/models/`: Data models (Task)
- `src/services/`: Business logic (TodoService)
- `src/cli/`: Command-line interface
- `src/lib/`: Utility functions
- `tests/`: Comprehensive test suite

## Storage Location

- Tasks are stored in `~/.todo_app.json` in your home directory
- A backup is created at `~/.todo_app.json.bak` before each write operation
- If the storage file becomes corrupted, the application will attempt to recover from the backup

## Error Handling

- If you try to operate on a non-existent task ID, the application will show an error message
- If you try to add a task without a title, the application will show an error message
- If the storage file is inaccessible, the application will continue with in-memory operations and warn you that persistence is unavailable
- All error messages are displayed to the console with clear explanations