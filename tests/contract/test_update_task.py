import unittest
from src.services.todo_service import TodoService, TaskNotFoundError, InvalidTaskError


class TestUpdateTaskContract(unittest.TestCase):
    """Contract tests for the update task functionality."""

    def setUp(self):
        """Set up a fresh TodoService for each test."""
        self.service = TodoService()

    def test_update_task_title_and_description(self):
        """Test updating both title and description of a task."""
        task = self.service.add_task("Original title", "Original description")

        updated_task = self.service.update_task(task.id, "New title", "New description")

        # Verify the task was updated
        self.assertEqual(updated_task.title, "New title")
        self.assertEqual(updated_task.description, "New description")
        self.assertEqual(updated_task.id, task.id)  # ID should remain the same

    def test_update_task_title_only(self):
        """Test updating only the title of a task."""
        task = self.service.add_task("Original title", "Original description")

        updated_task = self.service.update_task(task.id, "New title")

        # Verify only the title was updated
        self.assertEqual(updated_task.title, "New title")
        self.assertEqual(updated_task.description, "Original description")  # Should remain unchanged
        self.assertEqual(updated_task.id, task.id)  # ID should remain the same

    def test_update_task_description_only(self):
        """Test updating only the description of a task."""
        task = self.service.add_task("Original title", "Original description")

        updated_task = self.service.update_task(task.id, description="New description")

        # Verify only the description was updated
        self.assertEqual(updated_task.title, "Original title")  # Should remain unchanged
        self.assertEqual(updated_task.description, "New description")
        self.assertEqual(updated_task.id, task.id)  # ID should remain the same

    def test_update_nonexistent_task_fails(self):
        """Test that updating a non-existent task raises an error."""
        with self.assertRaises(TaskNotFoundError):
            self.service.update_task(999, "New title")

    def test_update_task_with_invalid_title_fails(self):
        """Test that updating a task with an invalid title raises an error."""
        task = self.service.add_task("Original title")

        with self.assertRaises(InvalidTaskError):
            self.service.update_task(task.id, "")  # Empty title

        with self.assertRaises(InvalidTaskError):
            self.service.update_task(task.id, "x" * 1001)  # Title too long

    def test_update_task_with_invalid_description_fails(self):
        """Test that updating a task with an invalid description raises an error."""
        task = self.service.add_task("Original title")

        with self.assertRaises(InvalidTaskError):
            self.service.update_task(task.id, description="x" * 1001)  # Description too long


if __name__ == '__main__':
    unittest.main()