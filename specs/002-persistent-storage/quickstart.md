# Quickstart Guide: Persistent Storage for Todo CLI App

## Prerequisites
- Python 3.13+
- UV package manager

## Setup
1. Clone the repository
2. Install dependencies with `uv sync`
3. Activate the virtual environment with `source .venv/bin/activate` (or appropriate command for your platform)

## Usage
### Adding a Task
```bash
python -m src.cli.main add "Task title" "Optional description"
```

### Listing Tasks
```bash
python -m src.cli.main list
```

### Updating a Task
```bash
python -m src.cli.main update 1 "New title" "New description"
```

### Marking a Task Complete
```bash
python -m src.cli.main complete 1
```

### Marking a Task Incomplete
```bash
python -m src.cli.main incomplete 1
```

### Deleting a Task
```bash
python -m src.cli.main delete 1
```

## Storage Location
- Tasks are stored in `~/.todo_app.json` in your home directory
- A backup is created at `~/.todo_app.json.bak` before each write operation

## Troubleshooting
- If the app fails to start, check if the storage file is corrupted
- If you encounter file access errors, ensure no other instances are running
- To reset all tasks, delete the storage file (the backup will be preserved)