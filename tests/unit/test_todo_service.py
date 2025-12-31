import unittest
from src.models.task import Task
from src.services.todo_service import TodoService, TaskNotFoundError, InvalidTaskError


class TestTaskModel(unittest.TestCase):
    """Unit tests for the Task model."""
    
    def test_task_creation(self):
        """Test creating a task with valid parameters."""
        task = Task(1, "Test title", "Test description")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.status)  # Default status is incomplete
    
    def test_task_creation_defaults(self):
        """Test creating a task with minimal parameters."""
        task = Task(1, "Test title")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertIsNone(task.description)
        self.assertFalse(task.status)  # Default status is incomplete
    
    def test_task_status_toggle(self):
        """Test toggling task status."""
        task = Task(1, "Test title")
        self.assertFalse(task.status)
        task.status = True
        self.assertTrue(task.status)
    
    def test_invalid_title(self):
        """Test creating a task with an invalid title."""
        with self.assertRaises(ValueError):
            Task(1, "")  # Empty title
        
        with self.assertRaises(ValueError):
            Task(1, "x" * 1001)  # Title too long


class TestTodoService(unittest.TestCase):
    """Unit tests for the TodoService."""
    
    def setUp(self):
        """Set up a fresh TodoService for each test."""
        self.service = TodoService()
    
    def test_add_task(self):
        """Test adding a task."""
        task = self.service.add_task("Test title", "Test description")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.status)
        self.assertEqual(len(self.service.tasks), 1)
    
    def test_add_task_no_description(self):
        """Test adding a task without description."""
        task = self.service.add_task("Test title")
        self.assertEqual(task.title, "Test title")
        self.assertIsNone(task.description)
    
    def test_list_tasks(self):
        """Test listing tasks."""
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")
        
        tasks = self.service.list_tasks()
        self.assertEqual(len(tasks), 2)
        # Tasks should be ordered by creation time (oldest first)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[1].title, "Task 2")
    
    def test_get_task_by_id(self):
        """Test getting a task by ID."""
        task = self.service.add_task("Test title")
        retrieved_task = self.service.get_task_by_id(task.id)
        self.assertEqual(task.id, retrieved_task.id)
        self.assertEqual(task.title, retrieved_task.title)
    
    def test_get_task_by_id_not_found(self):
        """Test getting a non-existent task by ID."""
        with self.assertRaises(TaskNotFoundError):
            self.service.get_task_by_id(999)
    
    def test_update_task(self):
        """Test updating a task."""
        task = self.service.add_task("Old title", "Old description")
        
        updated_task = self.service.update_task(task.id, "New title", "New description")
        self.assertEqual(updated_task.title, "New title")
        self.assertEqual(updated_task.description, "New description")
    
    def test_update_task_partial(self):
        """Test updating only title or description."""
        task = self.service.add_task("Old title", "Old description")
        
        # Update only title
        updated_task = self.service.update_task(task.id, title="New title")
        self.assertEqual(updated_task.title, "New title")
        self.assertEqual(updated_task.description, "Old description")
        
        # Update only description
        updated_task = self.service.update_task(task.id, description="Newer description")
        self.assertEqual(updated_task.title, "New title")
        self.assertEqual(updated_task.description, "Newer description")
    
    def test_delete_task(self):
        """Test deleting a task."""
        task = self.service.add_task("Test title")
        initial_count = len(self.service.tasks)
        
        result = self.service.delete_task(task.id)
        self.assertTrue(result)
        self.assertEqual(len(self.service.tasks), initial_count - 1)
        
        # Verify task is gone
        with self.assertRaises(TaskNotFoundError):
            self.service.get_task_by_id(task.id)
    
    def test_mark_complete(self):
        """Test marking a task as complete."""
        task = self.service.add_task("Test title")
        self.assertFalse(task.status)
        
        completed_task = self.service.mark_complete(task.id)
        self.assertTrue(completed_task.status)
    
    def test_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = self.service.add_task("Test title")
        # First mark as complete
        completed_task = self.service.mark_complete(task.id)
        self.assertTrue(completed_task.status)
        
        # Then mark as incomplete
        incomplete_task = self.service.mark_incomplete(task.id)
        self.assertFalse(incomplete_task.status)


if __name__ == '__main__':
    unittest.main()