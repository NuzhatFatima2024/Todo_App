# API Contract: Todo CLI App

## Overview
This document describes the command-line interface contract for the Todo CLI application. The application provides a set of commands to manage tasks via the command line.

## Commands

### Add Task
- **Command**: `python main.py add <title> [description]`
- **Description**: Creates a new task with the given title and optional description
- **Parameters**:
  - `title` (required): String, 1-1000 characters
  - `description` (optional): String, 0-1000 characters
- **Success Response**: Task created with auto-generated ID and "incomplete" status
- **Error Responses**:
  - If title is empty: "Error: Task title is required"
  - If title exceeds 1000 characters: "Error: Task title exceeds 1000 characters"

### List Tasks
- **Command**: `python main.py list`
- **Description**: Displays all tasks in order of creation (oldest first)
- **Parameters**: None
- **Success Response**: Formatted list of all tasks with ID, title, description, and status
- **Error Responses**: None

### Update Task
- **Command**: `python main.py update <id> <title> [description]`
- **Description**: Updates the title and/or description of an existing task
- **Parameters**:
  - `id` (required): Integer, existing task ID
  - `title` (required): String, 1-1000 characters
  - `description` (optional): String, 0-1000 characters
- **Success Response**: Task updated successfully
- **Error Responses**:
  - If task ID doesn't exist: "Error: Task with ID <id> does not exist"
  - If title is empty: "Error: Task title is required"
  - If title exceeds 1000 characters: "Error: Task title exceeds 1000 characters"

### Delete Task
- **Command**: `python main.py delete <id>`
- **Description**: Removes a task from the system
- **Parameters**:
  - `id` (required): Integer, existing task ID
- **Success Response**: Task deleted successfully
- **Error Responses**:
  - If task ID doesn't exist: "Error: Task with ID <id> does not exist"

### Mark Complete
- **Command**: `python main.py complete <id>`
- **Description**: Marks a task as complete
- **Parameters**:
  - `id` (required): Integer, existing task ID
- **Success Response**: Task marked as complete
- **Error Responses**:
  - If task ID doesn't exist: "Error: Task with ID <id> does not exist"

### Mark Incomplete
- **Command**: `python main.py incomplete <id>`
- **Description**: Marks a task as incomplete
- **Parameters**:
  - `id` (required): Integer, existing task ID
- **Success Response**: Task marked as incomplete
- **Error Responses**:
  - If task ID doesn't exist: "Error: Task with ID <id> does not exist"

## Data Format

### Task Representation
```
{
  "id": integer,
  "title": string,
  "description": string,
  "status": boolean,
  "created_at": datetime
}
```

### Example Task
```
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": false,
  "created_at": "2025-12-27T10:00:00"
}
```

## Error Format
All errors follow the format:
```
"Error: <descriptive message>"
```