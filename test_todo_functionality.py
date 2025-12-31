#!/usr/bin/env python3
"""
Test script to verify the todo CLI functionality
"""
from src.services.todo_service import TodoService


def test_todo_functionality():
    # Initialize the service
    service = TodoService()
    
    print("Testing Todo CLI functionality...")
    
    # Test 1: Add a task
    print("\n1. Adding a task...")
    task1 = service.add_task("Test task 1", "This is the first test task")
    print(f"Added task with ID {task1.id}: {task1.title}")
    
    # Test 2: Add another task
    print("\n2. Adding another task...")
    task2 = service.add_task("Test task 2")
    print(f"Added task with ID {task2.id}: {task2.title}")
    
    # Test 3: List tasks
    print("\n3. Listing all tasks...")
    tasks = service.list_tasks()
    for task in tasks:
        print(f"  {task}")
    
    # Test 4: Update a task
    print("\n4. Updating a task...")
    updated_task = service.update_task(task1.id, "Updated test task 1", "This task has been updated")
    print(f"Updated task {updated_task.id}: {updated_task.title}")
    
    # Test 5: Mark task as complete
    print("\n5. Marking a task as complete...")
    completed_task = service.mark_complete(task1.id)
    print(f"Marked task {completed_task.id} as {'complete' if completed_task.status else 'incomplete'}")
    
    # Test 6: List tasks again to see changes
    print("\n6. Listing all tasks after updates...")
    tasks = service.list_tasks()
    for task in tasks:
        print(f"  {task}")
    
    # Test 7: Mark task as incomplete
    print("\n7. Marking a task as incomplete...")
    incomplete_task = service.mark_incomplete(task1.id)
    print(f"Marked task {incomplete_task.id} as {'complete' if incomplete_task.status else 'incomplete'}")
    
    # Test 8: Delete a task
    print("\n8. Deleting a task...")
    result = service.delete_task(task2.id)
    print(f"Deleted task {task2.id}: {result}")
    
    # Test 9: List tasks to confirm deletion
    print("\n9. Listing all tasks after deletion...")
    tasks = service.list_tasks()
    if tasks:
        for task in tasks:
            print(f"  {task}")
    else:
        print("  No tasks found.")
    
    print("\nAll tests completed successfully!")


if __name__ == "__main__":
    test_todo_functionality()