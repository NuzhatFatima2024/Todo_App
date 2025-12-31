import unittest
from src.services.todo_service import TodoService, TaskNotFoundError


class TestViewTasksContract(unittest.TestCase):
    """Contract tests for the view tasks functionality."""
    
    def setUp(self):
        """Set up a fresh TodoService for each test."""
        self.service = TodoService()
    
    def test_view_empty_task_list(self):
        """Test viewing an empty task list."""
        tasks = self.service.list_tasks()
        
        # Should return an empty list
        self.assertEqual(len(tasks), 0)
        self.assertEqual(tasks, [])
    
    def test_view_single_task(self):
        """Test viewing a task list with one task."""
        task = self.service.add_task("Test task")
        tasks = self.service.list_tasks()
        
        # Should return a list with one task
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, task.id)
        self.assertEqual(tasks[0].title, task.title)
    
    def test_view_multiple_tasks(self):
        """Test viewing a task list with multiple tasks."""
        task1 = self.service.add_task("First task")
        task2 = self.service.add_task("Second task")
        task3 = self.service.add_task("Third task")
        
        tasks = self.service.list_tasks()
        
        # Should return a list with all tasks
        self.assertEqual(len(tasks), 3)
        
        # Tasks should be in order of creation (oldest first)
        self.assertEqual(tasks[0].id, task1.id)
        self.assertEqual(tasks[1].id, task2.id)
        self.assertEqual(tasks[2].id, task3.id)
    
    def test_view_tasks_after_modifications(self):
        """Test viewing tasks after various modifications."""
        # Add tasks
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        
        # Update a task
        updated_task = self.service.update_task(task1.id, "Updated Task 1")
        
        # Mark a task as complete
        completed_task = self.service.mark_complete(task2.id)
        
        tasks = self.service.list_tasks()
        
        # Verify all changes are reflected
        self.assertEqual(len(tasks), 2)
        
        # Find the updated task
        updated = next((t for t in tasks if t.id == task1.id), None)
        self.assertIsNotNone(updated)
        self.assertEqual(updated.title, "Updated Task 1")
        
        # Find the completed task
        completed = next((t for t in tasks if t.id == task2.id), None)
        self.assertIsNotNone(completed)
        self.assertTrue(completed.status)


if __name__ == '__main__':
    unittest.main()