import unittest
from src.models.task import Task


class TestTask(unittest.TestCase):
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
    
    def test_invalid_description(self):
        """Test creating a task with an invalid description."""
        with self.assertRaises(ValueError):
            Task(1, "Valid title", "x" * 1001)  # Description too long


if __name__ == '__main__':
    unittest.main()