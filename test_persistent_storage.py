import unittest
import tempfile
import os
from datetime import datetime
from src.models.task import Task
from src.lib.storage import PersistentStorage
from src.services.todo_service import TodoService


class TestTodoApp(unittest.TestCase):
    """Test cases for the Todo CLI app with persistent storage."""
    
    def setUp(self):
        """Set up test environment with temporary storage file."""
        # Create a temporary file for testing
        self.temp_dir = tempfile.mkdtemp()
        self.temp_storage_file = os.path.join(self.temp_dir, "test_todo.json")
        self.storage = PersistentStorage(self.temp_storage_file)
        self.service = TodoService(self.storage)
    
    def tearDown(self):
        """Clean up test environment."""
        # Remove temporary files
        if os.path.exists(self.temp_storage_file):
            os.remove(self.temp_storage_file)
        if os.path.exists(self.temp_storage_file + ".bak"):
            os.remove(self.temp_storage_file + ".bak")
        os.rmdir(self.temp_dir)
    
    def test_add_task_persistence(self):
        """Test that added tasks are persisted to storage."""
        # Add a task
        task = self.service.add_task("Test task", "Test description")
        
        # Verify task was created with correct properties
        self.assertEqual(task.title, "Test task")
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.status)  # Should be incomplete by default
        
        # Verify task is persisted by getting all tasks
        tasks = self.service.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test task")
    
    def test_task_persistence_across_instances(self):
        """Test that tasks persist when creating a new service instance."""
        # Add a task with the first service instance
        task = self.service.add_task("Persistent task", "Should persist")
        original_id = task.id
        
        # Create a new service instance with the same storage
        new_service = TodoService(PersistentStorage(self.temp_storage_file))
        
        # Verify the task is still there
        tasks = new_service.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, original_id)
        self.assertEqual(tasks[0].title, "Persistent task")
    
    def test_update_task_status_persistence(self):
        """Test that task status updates are persisted."""
        # Add a task
        task = self.service.add_task("Status test task")
        task_id = task.id
        
        # Mark as complete
        updated_task = self.service.mark_complete(task_id)
        self.assertTrue(updated_task.status)
        
        # Create a new service instance and verify status is still complete
        new_service = TodoService(PersistentStorage(self.temp_storage_file))
        tasks = new_service.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertTrue(tasks[0].status)  # Should still be complete
    
    def test_sequential_ids(self):
        """Test that task IDs are sequential."""
        # Add multiple tasks
        task1 = self.service.add_task("First task")
        task2 = self.service.add_task("Second task")
        task3 = self.service.add_task("Third task")
        
        # Verify IDs are sequential
        self.assertEqual(task2.id, task1.id + 1)
        self.assertEqual(task3.id, task2.id + 1)
    
    def test_list_tasks(self):
        """Test listing all tasks."""
        # Add multiple tasks
        self.service.add_task("Task 1", "Description 1")
        self.service.add_task("Task 2", "Description 2")
        self.service.add_task("Task 3", "Description 3")
        
        # List all tasks
        tasks = self.service.list_tasks()
        self.assertEqual(len(tasks), 3)
        
        # Verify all tasks are present
        titles = [task.title for task in tasks]
        self.assertIn("Task 1", titles)
        self.assertIn("Task 2", titles)
        self.assertIn("Task 3", titles)


if __name__ == "__main__":
    unittest.main()