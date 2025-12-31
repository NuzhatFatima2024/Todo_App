import unittest
from src.services.todo_service import TodoService, TaskNotFoundError


class TestMarkCompleteContract(unittest.TestCase):
    """Contract tests for the mark complete/incomplete functionality."""
    
    def setUp(self):
        """Set up a fresh TodoService for each test."""
        self.service = TodoService()
    
    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        task = self.service.add_task("Test task", "Test description")
        
        # Verify task is initially incomplete
        self.assertFalse(task.status)
        
        # Mark task as complete
        completed_task = self.service.mark_complete(task.id)
        
        # Verify task is now complete
        self.assertTrue(completed_task.status)
    
    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        task = self.service.add_task("Test task", "Test description")
        
        # Mark task as complete first
        completed_task = self.service.mark_complete(task.id)
        self.assertTrue(completed_task.status)
        
        # Mark task as incomplete
        incomplete_task = self.service.mark_incomplete(task.id)
        
        # Verify task is now incomplete
        self.assertFalse(incomplete_task.status)
    
    def test_mark_nonexistent_task_complete_fails(self):
        """Test that marking a non-existent task as complete raises an error."""
        with self.assertRaises(TaskNotFoundError):
            self.service.mark_complete(999)
    
    def test_mark_nonexistent_task_incomplete_fails(self):
        """Test that marking a non-existent task as incomplete raises an error."""
        with self.assertRaises(TaskNotFoundError):
            self.service.mark_incomplete(999)
    
    def test_mark_complete_persists_change(self):
        """Test that marking a task as complete persists the change."""
        task = self.service.add_task("Test task")
        
        # Mark as complete
        self.service.mark_complete(task.id)
        
        # Retrieve the task again and verify it's complete
        retrieved_task = self.service.get_task_by_id(task.id)
        self.assertTrue(retrieved_task.status)
    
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