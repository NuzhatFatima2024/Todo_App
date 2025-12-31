from typing import List, Optional
from datetime import datetime
import logging

from src.models.task import Task
from src.lib.storage import PersistentStorage


class TaskNotFoundError(Exception):
    """Raised when a task with a specified ID is not found."""
    pass


class InvalidTaskError(Exception):
    """Raised when a task has invalid data."""
    pass


class TodoService:
    """
    Business logic for task management with persistence integration.
    """
    
    def __init__(self, storage: Optional[PersistentStorage] = None):
        """
        Initialize the TodoService.
        
        Args:
            storage: PersistentStorage instance. If None, creates a default instance.
        """
        self.storage = storage or PersistentStorage()
    
    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task to the persistent storage.
        
        Args:
            title: Task title (1-1000 characters)
            description: Optional task description (0-1000 characters)
            
        Returns:
            The created Task object with assigned ID and creation time
        """
        # Validate inputs
        if not title or len(title) < 1 or len(title) > 1000:
            raise ValueError("Title must be between 1 and 1000 characters")
        
        if description and len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")
        
        # Get the next available ID
        task_id = self.storage.get_next_id()
        
        # Create the new task
        new_task = Task(
            id=task_id,
            title=title,
            description=description,
            status=False,  # New tasks are incomplete by default
            creation_time=datetime.now()
        )
        
        # Load existing tasks, add the new one, and save all
        tasks = self.storage.load_tasks()
        tasks.append(new_task)
        self.storage.save_tasks(tasks)
        
        return new_task
    
    def list_tasks(self) -> List[Task]:
        """
        Get all tasks from persistent storage.

        Returns:
            List of all Task objects
        """
        return self.storage.load_tasks()

    def mark_complete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as complete and persist the change.

        Args:
            task_id: ID of the task to mark complete

        Returns:
            Updated Task object if found, None otherwise
        """
        return self.update_task_status(task_id, True)

    def mark_incomplete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as incomplete and persist the change.

        Args:
            task_id: ID of the task to mark incomplete

        Returns:
            Updated Task object if found, None otherwise
        """
        return self.update_task_status(task_id, False)

    def update_task_status(self, task_id: int, status: bool) -> Optional[Task]:
        """
        Update the status of a task and persist the change.

        Args:
            task_id: ID of the task to update
            status: New status (True for complete, False for incomplete)

        Returns:
            Updated Task object if found, None otherwise
        """
        tasks = self.storage.load_tasks()

        # Find the task with the given ID
        target_task = None
        for task in tasks:
            if task.id == task_id:
                target_task = task
                break

        if target_task is None:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

        # Update the status
        target_task.status = status

        # Save all tasks back to storage
        self.storage.save_tasks(tasks)

        return target_task

    def update_task(self, task_id: int, title: str, description: Optional[str] = None) -> Optional[Task]:
        """
        Update the details of a task and persist the change.

        Args:
            task_id: ID of the task to update
            title: New title
            description: New description (optional)

        Returns:
            Updated Task object if found, None otherwise
        """
        tasks = self.storage.load_tasks()

        # Find the task with the given ID
        target_task = None
        for task in tasks:
            if task.id == task_id:
                target_task = task
                break

        if target_task is None:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

        # Validate and update the fields
        if not title or len(title) < 1 or len(title) > 1000:
            raise InvalidTaskError("Title must be between 1 and 1000 characters")
        target_task.title = title

        if description is not None:
            if len(description) > 1000:
                raise InvalidTaskError("Description must be 1000 characters or less")
            target_task.description = description

        # Save all tasks back to storage
        self.storage.save_tasks(tasks)

        return target_task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from persistent storage.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was found and deleted, False otherwise
        """
        tasks = self.storage.load_tasks()

        # Find and remove the task with the given ID
        original_length = len(tasks)
        tasks = [task for task in tasks if task.id != task_id]
        new_length = len(tasks)

        # If the length changed, a task was removed
        if original_length != new_length:
            self.storage.save_tasks(tasks)
            return True
        else:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")