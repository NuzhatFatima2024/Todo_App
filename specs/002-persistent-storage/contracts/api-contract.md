# API Contract: Todo CLI App with Persistent Storage

## Overview
This document describes the API contract for the persistent storage enhanced Todo CLI application. The application provides command-line interface for managing tasks with persistent storage.

## Commands

### Add Task
**Command**: `python -m src.cli.main add "title" ["description"]`

**Description**: Adds a new task to the persistent storage

**Parameters**:
- title (string, required): Task title (1-1000 characters)
- description (string, optional): Task description (0-1000 characters)

**Response**: 
- Success: Task added with unique ID
- Error: Appropriate error message

**Post-condition**: Task is saved to persistent storage with sequential ID

### List Tasks
**Command**: `python -m src.cli.main list`

**Description**: Lists all tasks from persistent storage

**Parameters**: None

**Response**:
- Success: Formatted list of all tasks with ID, title, description, status, and creation time
- Error: Appropriate error message if storage is inaccessible

**Post-condition**: All tasks from persistent storage are displayed

### Update Task
**Command**: `python -m src.cli.main update <id> "new_title" ["new_description"]`

**Description**: Updates an existing task in persistent storage

**Parameters**:
- id (integer, required): Task ID to update
- new_title (string, required): New task title (1-1000 characters)
- new_description (string, optional): New task description (0-1000 characters)

**Response**:
- Success: Task updated in persistent storage
- Error: Appropriate error message if task doesn't exist or storage is inaccessible

**Post-condition**: Task is updated in persistent storage

### Mark Task Complete
**Command**: `python -m src.cli.main complete <id>`

**Description**: Marks a task as complete in persistent storage

**Parameters**:
- id (integer, required): Task ID to mark complete

**Response**:
- Success: Task status updated to complete in persistent storage
- Error: Appropriate error message if task doesn't exist or storage is inaccessible

**Post-condition**: Task status is set to complete in persistent storage

### Mark Task Incomplete
**Command**: `python -m src.cli.main incomplete <id>`

**Description**: Marks a task as incomplete in persistent storage

**Parameters**:
- id (integer, required): Task ID to mark incomplete

**Response**:
- Success: Task status updated to incomplete in persistent storage
- Error: Appropriate error message if task doesn't exist or storage is inaccessible

**Post-condition**: Task status is set to incomplete in persistent storage

### Delete Task
**Command**: `python -m src.cli.main delete <id>`

**Description**: Deletes a task from persistent storage

**Parameters**:
- id (integer, required): Task ID to delete

**Response**:
- Success: Task removed from persistent storage
- Error: Appropriate error message if task doesn't exist or storage is inaccessible

**Post-condition**: Task is removed from persistent storage

## Storage Contract

### File Format
The persistent storage uses JSON format with the following structure:

```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Task title",
      "description": "Task description",
      "status": false,
      "creation_time": "2025-12-27T10:00:00Z"
    }
  ],
  "next_id": 2
}
```

### File Location
- Primary: `~/.todo_app.json` (in user's home directory)
- Backup: `~/.todo_app.json.bak` (created before each write operation)

### Error Handling
- If storage file is inaccessible, the application should log the error and continue with in-memory operations
- The user should be warned that persistence is unavailable
- File locking should be used to prevent data corruption during concurrent access