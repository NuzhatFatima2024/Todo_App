# Data Model: Persistent Storage for Todo CLI App

## Task Entity

### Fields
- **id** (integer): Unique identifier for the task, auto-incremented sequentially
- **title** (string): Task title, 1-1000 characters
- **description** (string): Optional task description, 0-1000 characters
- **status** (boolean): Task completion status (true for complete, false for incomplete)
- **creation_time** (string): ISO 8601 formatted timestamp of when the task was created

### Validation Rules
- ID must be a positive integer
- Title must be 1-1000 characters
- Description must be 0-1000 characters
- Status must be a boolean value
- Creation time must be in ISO 8601 format

### State Transitions
- Status can transition from false (incomplete) to true (complete)
- Status can transition from true (complete) back to false (incomplete)
- All other fields remain immutable after creation except through update operations

## Persistent Storage

### File Format
- JSON format with an array of Task objects
- File stored in user's home directory as a hidden file (e.g., ~/.todo_app.json)

### Structure
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Sample task",
      "description": "Sample description",
      "status": false,
      "creation_time": "2025-12-27T10:00:00Z"
    }
  ],
  "next_id": 2
}
```

### Backup File
- Backup stored with .bak extension (e.g., ~/.todo_app.json.bak)
- Created before each write operation
- Contains the previous version of the data