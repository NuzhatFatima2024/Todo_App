import argparse
import sys
from src.services.todo_service import TodoService, TaskNotFoundError, InvalidTaskError
from src.lib.utils import format_task_output


def create_parser():
    """Create and configure the argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        description="A command-line interface todo application"
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add task command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Title of the task (required)')
    add_parser.add_argument('description', nargs='?', default=None,
                           help='Description of the task (optional)')

    # List tasks command
    list_parser = subparsers.add_parser('list', help='List all tasks')

    # Update task command
    update_parser = subparsers.add_parser('update', help='Update a task')
    update_parser.add_argument('id', type=int, help='ID of the task to update')
    update_parser.add_argument('title', help='New title for the task')
    update_parser.add_argument('description', nargs='?', default=None,
                              help='New description for the task (optional)')

    # Delete task command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('id', type=int, help='ID of the task to delete')

    # Mark task as complete
    complete_parser = subparsers.add_parser('complete', help='Mark a task as complete')
    complete_parser.add_argument('id', type=int, help='ID of the task to mark complete')

    # Mark task as incomplete
    incomplete_parser = subparsers.add_parser('incomplete', help='Mark a task as incomplete')
    incomplete_parser.add_argument('id', type=int, help='ID of the task to mark incomplete')

    return parser


def handle_add_command(todo_service, args):
    """Handle the 'add' command."""
    try:
        task = todo_service.add_task(args.title, args.description)
        print(f"Task added successfully with ID {task.id}")
    except InvalidTaskError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_list_command(todo_service, args):
    """Handle the 'list' command."""
    tasks = todo_service.list_tasks()
    print(format_task_output(tasks))


def handle_update_command(todo_service, args):
    """Handle the 'update' command."""
    try:
        task = todo_service.update_task(args.id, args.title, args.description)
        print(f"Task {task.id} updated successfully")
    except TaskNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except InvalidTaskError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_delete_command(todo_service, args):
    """Handle the 'delete' command."""
    try:
        todo_service.delete_task(args.id)
        print(f"Task {args.id} deleted successfully")
    except TaskNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_complete_command(todo_service, args):
    """Handle the 'complete' command."""
    try:
        task = todo_service.mark_complete(args.id)
        print(f"Task {task.id} marked as complete")
    except TaskNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_incomplete_command(todo_service, args):
    """Handle the 'incomplete' command."""
    try:
        task = todo_service.mark_incomplete(args.id)
        print(f"Task {task.id} marked as incomplete")
    except TaskNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def interactive_list_tasks(todo_service):
    """Interactive function to list all tasks."""
    print("\n" + "="*60)
    print("LIST ALL TASKS")
    print("="*60)
    tasks = todo_service.list_tasks()
    print(format_task_output(tasks))
    print("="*60)


def interactive_add_task(todo_service):
    """Interactive function to add a new task."""
    print("\n" + "="*60)
    print("ADD A NEW TASK")
    print("="*60)

    title = input("Enter task title: ").strip()
    if not title:
        print("Error: Title cannot be empty.")
        return

    description = input("Enter task description (optional, press Enter to skip): ").strip()
    if not description:
        description = None

    try:
        task = todo_service.add_task(title, description)
        print(f"Task added successfully with ID {task.id}")
    except InvalidTaskError as e:
        print(f"Error: {e}")


def interactive_mark_task_completed(todo_service):
    """Interactive function to mark a task as completed."""
    print("\n" + "="*60)
    print("MARK A TASK AS COMPLETED")
    print("="*60)

    tasks = todo_service.list_tasks()
    if not tasks:
        print("No tasks available.")
        return

    print(format_task_output(tasks))

    try:
        task_id = int(input("\nEnter the ID of the task to mark as completed: "))
        task = todo_service.mark_complete(task_id)
        print(f"Task {task.id} marked as complete")
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
    except TaskNotFoundError as e:
        print(f"Error: {e}")


def interactive_delete_task(todo_service):
    """Interactive function to delete a task."""
    print("\n" + "="*60)
    print("DELETE A TASK")
    print("="*60)

    tasks = todo_service.list_tasks()
    if not tasks:
        print("No tasks available.")
        return

    print(format_task_output(tasks))

    try:
        task_id = int(input("\nEnter the ID of the task to delete: "))
        todo_service.delete_task(task_id)
        print(f"Task {task_id} deleted successfully")
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
    except TaskNotFoundError as e:
        print(f"Error: {e}")


def interactive_mark_task_incomplete(todo_service):
    """Interactive function to mark a task as incomplete."""
    print("\n" + "="*60)
    print("MARK A TASK AS INCOMPLETE")
    print("="*60)

    tasks = todo_service.list_tasks()
    if not tasks:
        print("No tasks available.")
        return

    print(format_task_output(tasks))

    try:
        task_id = int(input("\nEnter the ID of the task to mark as incomplete: "))
        task = todo_service.mark_incomplete(task_id)
        print(f"Task {task.id} marked as incomplete")
    except ValueError:
        print("Error: Please enter a valid task ID (number).")
    except TaskNotFoundError as e:
        print(f"Error: {e}")


def interactive_menu(todo_service):
    """Main interactive menu loop."""
    while True:
        print("\n" + "="*60)
        print("TODO CLI APPLICATION - INTERACTIVE MODE")
        print("="*60)
        print("Select an option:")
        print("1. List all tasks")
        print("2. Add a new task")
        print("3. Mark a task as completed")
        print("4. Mark a task as incomplete")
        print("5. Delete a task")
        print("6. Exit")
        print("="*60)

        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            interactive_list_tasks(todo_service)
        elif choice == '2':
            interactive_add_task(todo_service)
        elif choice == '3':
            interactive_mark_task_completed(todo_service)
        elif choice == '4':
            interactive_mark_task_incomplete(todo_service)
        elif choice == '5':
            interactive_delete_task(todo_service)
        elif choice == '6':
            print("\nThank you for using the Todo CLI application. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 6.")


def main():
    """Main entry point for the CLI application."""
    parser = create_parser()
    args = parser.parse_args()

    # Initialize the todo service
    todo_service = TodoService()

    # Check if no arguments were provided (interactive mode)
    if len(sys.argv) == 1:
        interactive_menu(todo_service)
    # Handle commands
    elif args.command == 'add':
        handle_add_command(todo_service, args)
    elif args.command == 'list':
        handle_list_command(todo_service, args)
    elif args.command == 'update':
        handle_update_command(todo_service, args)
    elif args.command == 'delete':
        handle_delete_command(todo_service, args)
    elif args.command == 'complete':
        handle_complete_command(todo_service, args)
    elif args.command == 'incomplete':
        handle_incomplete_command(todo_service, args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()