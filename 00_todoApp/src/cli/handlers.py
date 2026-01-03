from typing import Any
from src.services.todo_service import TodoService
from src.utils.error_handler import handle_error


def handle_add_command(todo_service: TodoService, args) -> None:
    """
    Handle the 'add' command.
    
    Args:
        todo_service: The TodoService instance
        args: Parsed command line arguments
    """
    try:
        description = ' '.join(args.description).strip()
        completed = args.completed
        new_todo = todo_service.add_todo(description, completed)
        print(f"Added todo #{new_todo.id}: {new_todo.description}")
    except Exception as e:
        handle_error(e)


def handle_list_command(todo_service: TodoService, args) -> None:
    """
    Handle the 'list' command.
    
    Args:
        todo_service: The TodoService instance
        args: Parsed command line arguments
    """
    try:
        # Determine which todos to show based on arguments
        if args.completed:
            todos = todo_service.list_todos(show_completed=True)
        elif args.incomplete:
            todos = todo_service.list_todos(show_completed=False)
        else:
            # Show all todos (default behavior)
            todos = todo_service.list_todos()
        
        if not todos:
            if args.completed:
                print("No completed todos found.")
            elif args.incomplete:
                print("No incomplete todos found.")
            else:
                print("No todos found.")
            return
        
        # Print header
        print(f"{'ID':<4} {'Status':<8} {'Description'}")
        print(f"{'--':<4} {'------':<8} {'-----------'}")
        
        # Print each todo
        for todo in todos:
            status = "[x]" if todo.completed else "[ ]"
            print(f"{todo.id:<4} {status:<8} {todo.description}")
    except Exception as e:
        handle_error(e)


def handle_update_command(todo_service: TodoService, args) -> None:
    """
    Handle the 'update' command.
    
    Args:
        todo_service: The TodoService instance
        args: Parsed command line arguments
    """
    try:
        new_description = ' '.join(args.description).strip()
        updated_todo = todo_service.update_todo(args.id, new_description)
        print(f"Updated todo #{updated_todo.id}: {updated_todo.description}")
    except Exception as e:
        handle_error(e)


def handle_delete_command(todo_service: TodoService, args) -> None:
    """
    Handle the 'delete' command.
    
    Args:
        todo_service: The TodoService instance
        args: Parsed command line arguments
    """
    try:
        deleted_todo = todo_service.delete_todo(args.id)
        print(f"Deleted todo #{deleted_todo.id}: {deleted_todo.description}")
    except Exception as e:
        handle_error(e)


def handle_complete_command(todo_service: TodoService, args) -> None:
    """
    Handle the 'complete' command.
    
    Args:
        todo_service: The TodoService instance
        args: Parsed command line arguments
    """
    try:
        completed_todo = todo_service.mark_completed(args.id)
        print(f"Marked todo #{completed_todo.id} as completed: {completed_todo.description}")
    except Exception as e:
        handle_error(e)


def handle_incomplete_command(todo_service: TodoService, args) -> None:
    """
    Handle the 'incomplete' command.
    
    Args:
        todo_service: The TodoService instance
        args: Parsed command line arguments
    """
    try:
        incomplete_todo = todo_service.mark_incomplete(args.id)
        print(f"Marked todo #{incomplete_todo.id} as incomplete: {incomplete_todo.description}")
    except Exception as e:
        handle_error(e)


def handle_default(todo_service: TodoService, args) -> None:
    """
    Handle default case when no command is specified.
    
    Args:
        todo_service: The TodoService instance
        args: Parsed command line arguments
    """
    # Show help if no command is provided
    import sys
    sys.argv.append('--help')
    from src.cli.argument_parser import parse_arguments
    parse_arguments()