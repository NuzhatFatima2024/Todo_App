# Todo CLI App with Persistent Storage Development Guidelines

Auto-generated from all feature plans. Last updated: Saturday, December 27, 2025

## Active Technologies

- Python 3.13+
- JSON for data storage
- File locking mechanisms
- Python standard library only (no external dependencies)

## Project Structure

```text
src/
├── models/
│   └── task.py          # Task data model with ID, title, description, status, creation_time
├── services/
│   └── todo_service.py  # Business logic for task management with persistence
├── cli/
│   └── main.py          # CLI interface compatible with existing structure
└── lib/
    └── storage.py       # File-based storage with locking and backup mechanisms

tests/
├── unit/
│   ├── models/
│   ├── services/
│   └── cli/
├── integration/
│   └── storage/
└── contract/
    └── api/
```

## Commands

- `python -m src.cli.main add "title" ["description"]` - Add a new task
- `python -m src.cli.main list` - List all tasks
- `python -m src.cli.main update <id> "new_title" ["new_description"]` - Update a task
- `python -m src.cli.main complete <id>` - Mark task as complete
- `python -m src.cli.main incomplete <id>` - Mark task as incomplete
- `python -m src.cli.main delete <id>` - Delete a task

## Code Style

- Follow PEP 8 Python style guidelines
- Use type hints for all function parameters and return values
- Write docstrings for all public functions and classes
- Use meaningful variable and function names
- Keep functions focused on a single responsibility
- Implement proper error handling with try/except blocks

## Recent Changes

- Persistent storage implementation: Replaced in-memory storage with JSON file storage
- File locking: Added mechanisms to prevent data corruption during concurrent access
- Backup system: Implemented backup creation before write operations for data safety

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->