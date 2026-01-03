from typing import Union
from src.utils.error_handler import InvalidTodoDescriptionError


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


def validate_todo_id(todo_id: Union[int, str]) -> int:
    """
    Validate a todo ID.
    
    Args:
        todo_id: The ID to validate
        
    Returns:
        The validated ID as an integer
        
    Raises:
        ValueError: If the ID is not a valid positive integer
    """
    if isinstance(todo_id, str):
        try:
            todo_id = int(todo_id)
        except ValueError:
            raise ValueError(f"Todo ID must be a valid integer, got: {todo_id}")
    
    if not isinstance(todo_id, int) or todo_id <= 0:
        raise ValueError(f"Todo ID must be a positive integer, got: {todo_id}")
    
    return todo_id