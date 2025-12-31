import unittest
from src.services.todo_service import TodoService, TaskNotFoundError


class TestDeleteTaskContract(unittest.TestCase):
    """Contract tests for the delete task functionality."""
    
    def setUp(self):
        """Set up a fresh TodoService for each test."""
        self.service = TodoService()
    
    def test_delete_existing_task(self):
        """Test deleting an existing task."""
        task = self.service.add_task("Test task", "Test description")
        
        # Verify task exists before deletion
        existing_task = self.service.get_task_by_id(task.id)
        self.assertEqual(existing_task.id, task.id)
        
        # Delete the task
        result = self.service.delete_task(task.id)
        
        # Verify deletion was successful
        self.assertTrue(result)
        
        # Verify task no longer exists
        with self.assertRaises(TaskNotFoundError):
            self.service.get_task_by_id(task.id)
    
    def test_delete_nonexistent_task_fails(self):
        """Test that deleting a non-existent task raises an error."""
        with self.assertRaises(TaskNotFoundError):
            self.service.delete_task(999)
    
    def test_delete_task_reduces_task_count(self):
        """Test that deleting a task reduces the total task count."""
        # Add multiple tasks
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        task3 = self.service.add_task("Task 3")
        
        # Verify initial count
        initial_tasks = self.service.list_tasks()
        self.assertEqual(len(initial_tasks), 3)
        
        # Delete one task
        self.service.delete_task(task2.id)
        
        # Verify count is reduced
        remaining_tasks = self.service.list_tasks()
        self.assertEqual(len(remaining_tasks), 2)
        
        # Verify correct task was deleted
        task_ids = [t.id for t in remaining_tasks]
        self.assertIn(task1.id, task_ids)
        self.assertNotIn(task2.id, task_ids)
        self.assertIn(task3.id, task_ids)
    
    def test_delete_all_tasks(self):
        """Test deleting all tasks."""
        # Add tasks
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        
        # Delete all tasks
        self.service.delete_task(task1.id)
        self.service.delete_task(task2.id)
        
        # Verify no tasks remain
        remaining_tasks = self.service.list_tasks()
        self.assertEqual(len(remaining_tasks), 0)


if __name__ == '__main__':
    unittest.main()