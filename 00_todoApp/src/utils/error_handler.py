from typing import Any, Callable
import sys


class TodoError(Exception):
    """Base exception class for todo application errors."""
    pass


class TodoNotFoundError(TodoError):
    """Raised when a requested todo item is not found."""
    def __init__(self, todo_id: int):
        self.todo_id = todo_id
        super().__init__(f"Todo with ID {todo_id} does not exist")


class InvalidTodoDescriptionError(TodoError):
    """Raised when a todo description is invalid."""
    def __init__(self, message: str = "Invalid todo description"):
        super().__init__(message)


class FilePersistenceError(TodoError):
    """Raised when there's an error with file persistence."""
    def __init__(self, message: str = "Error with file persistence"):
        super().__init__(message)


def handle_error(error: Exception, exit_code: int = 1) -> None:
    """
    Handle an error by printing an appropriate message and exiting.
    
    Args:
        error: The error to handle
        exit_code: The exit code to use when exiting the application
    """
    if isinstance(error, TodoNotFoundError):
        print(f"Error: {error}", file=sys.stderr)
    elif isinstance(error, InvalidTodoDescriptionError):
        print(f"Error: {error}", file=sys.stderr)
    elif isinstance(error, FilePersistenceError):
        print(f"Error: {error}", file=sys.stderr)
    else:
        print(f"Error: {error}", file=sys.stderr)
    
    sys.exit(exit_code)


def validate_todo_description(description: str) -> None:
    """
    Validate a todo description.
    
    Args:
        description: The description to validate
        
    Raises:
        InvalidTodoDescriptionError: If the description is invalid
    """
    if not description or not description.strip():
        raise InvalidTodoDescriptionError("Description cannot be empty")
    
    if len(description) > 1000:
        raise InvalidTodoDescriptionError("Description cannot exceed 1000 characters")


def safe_execute(func: Callable[..., Any], *args, **kwargs) -> Any:
    """
    Safely execute a function, catching and handling any errors.
    
    Args:
        func: The function to execute
        *args: Positional arguments to pass to the function
        **kwargs: Keyword arguments to pass to the function
        
    Returns:
        The result of the function if successful
        
    Raises:
        The original exception if it's not handled by this function
    """
    try:
        return func(*args, **kwargs)
    except Exception as e:
        handle_error(e)
        # This line should never be reached due to sys.exit in handle_error
        raise