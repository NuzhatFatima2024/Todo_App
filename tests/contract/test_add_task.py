import unittest
from src.services.todo_service import TodoService, InvalidTaskError


class TestAddTaskContract(unittest.TestCase):
    """Contract tests for the add task functionality."""
    
    def setUp(self):
        """Set up a fresh TodoService for each test."""
        self.service = TodoService()
    
    def test_add_task_with_title_and_description(self):
        """Test adding a task with both title and description."""
        task = self.service.add_task("Test title", "Test description")
        
        # Verify the task was created with correct attributes
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.status)  # Should default to incomplete
        self.assertIsNotNone(task.id)  # Should have an ID assigned
        self.assertEqual(task.id, 1)  # First task should have ID 1
    
    def test_add_task_with_title_only(self):
        """Test adding a task with only a title."""
        task = self.service.add_task("Test title")
        
        # Verify the task was created with correct attributes
        self.assertEqual(task.title, "Test title")
        self.assertIsNone(task.description)
        self.assertFalse(task.status)  # Should default to incomplete
        self.assertIsNotNone(task.id)  # Should have an ID assigned
        self.assertEqual(task.id, 1)  # First task should have ID 1
    
    def test_add_task_with_empty_title_fails(self):
        """Test that adding a task with an empty title raises an error."""
        with self.assertRaises(InvalidTaskError):
            self.service.add_task("")
    
    def test_add_task_with_none_title_fails(self):
        """Test that adding a task with a None title raises an error."""
        with self.assertRaises(InvalidTaskError):
            self.service.add_task(None)
    
    def test_add_task_with_long_title_fails(self):
        """Test that adding a task with a title longer than 1000 chars raises an error."""
        long_title = "x" * 1001
        with self.assertRaises(InvalidTaskError):
            self.service.add_task(long_title)
    
    def test_add_task_with_long_description_fails(self):
        """Test that adding a task with a description longer than 1000 chars raises an error."""
        long_description = "x" * 1001
        with self.assertRaises(InvalidTaskError):
            self.service.add_task("Valid title", long_description)
    
    def test_add_multiple_tasks_increments_id(self):
        """Test that adding multiple tasks increments the ID correctly."""
        task1 = self.service.add_task("First task")
        task2 = self.service.add_task("Second task")
        
        # IDs should be sequential
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        
        # Both tasks should be in the service
        tasks = self.service.list_tasks()
        self.assertEqual(len(tasks), 2)


if __name__ == '__main__':
    unittest.main()