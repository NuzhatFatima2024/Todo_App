import unittest
from src.services.todo_service import TodoService, TaskNotFoundError


class TestMarkIncompleteContract(unittest.TestCase):
    """Contract tests for the mark incomplete functionality."""
    
    def setUp(self):
        """Set up a fresh TodoService for each test."""
        self.service = TodoService()
    
    def test_mark_task_incomplete_from_complete(self):
        """Test marking a task as incomplete when it's currently complete."""
        task = self.service.add_task("Test task")
        
        # Mark as complete first
        completed_task = self.service.mark_complete(task.id)
        self.assertTrue(completed_task.status)
        
        # Mark as incomplete
        incomplete_task = self.service.mark_incomplete(task.id)
        self.assertFalse(incomplete_task.status)
    
    def test_mark_task_incomplete_from_incomplete(self):
        """Test marking a task as incomplete when it's already incomplete."""
        task = self.service.add_task("Test task")
        
        # Task is already incomplete by default
        self.assertFalse(task.status)
        
        # Mark as incomplete again
        still_incomplete_task = self.service.mark_incomplete(task.id)
        self.assertFalse(still_incomplete_task.status)
    
    def test_mark_nonexistent_task_incomplete_fails(self):
        """Test that marking a non-existent task as incomplete raises an error."""
        with self.assertRaises(TaskNotFoundError):
            self.service.mark_incomplete(999)
    
    def test_mark_incomplete_persists_change(self):
        """Test that marking a task as incomplete persists the change."""
        task = self.service.add_task("Test task")
        
        # Mark as complete first
        self.service.mark_complete(task.id)
        retrieved_task = self.service.get_task_by_id(task.id)
        self.assertTrue(retrieved_task.status)
        
        # Mark as incomplete
        self.service.mark_incomplete(task.id)
        
        # Retrieve the task again and verify it's incomplete
        retrieved_task = self.service.get_task_by_id(task.id)
        self.assertFalse(retrieved_task.status)


if __name__ == '__main__':
    unittest.main()