# Quickstart Guide: Todo CLI App

## Setup

1. Ensure you have Python 3.13+ installed
2. Install UV package manager if not already installed:
   ```bash
   pip install uv
   ```
3. Navigate to the project directory
4. Install dependencies using UV:
   ```bash
   uv sync
   ```

## Running the Application

To run the Todo CLI application:

```bash
uv run python src/cli/main.py
```

## Available Commands

### Add a Task
```bash
uv run python src/cli/main.py add "Task title" "Optional description"
```

### View All Tasks
```bash
uv run python src/cli/main.py list
```

### Update a Task
```bash
uv run python src/cli/main.py update <task_id> "New title" "Optional new description"
```

### Delete a Task
```bash
uv run python src/cli/main.py delete <task_id>
```

### Mark Task as Complete
```bash
uv run python src/cli/main.py complete <task_id>
```

### Mark Task as Incomplete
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

## Error Handling

- If you try to operate on a non-existent task ID, the application will show an error message
- If you try to add a task without a title, the application will show an error message
- All error messages are displayed to the console with clear explanations