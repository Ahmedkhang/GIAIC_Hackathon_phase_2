from typing import List
from src.models.todo_item import TodoItem


def format_todo_list(todos: List[TodoItem], show_index: bool = False) -> str:
    """
    Format a list of TodoItems for display.
    
    Args:
        todos: List of TodoItems to format
        show_index: Whether to show index numbers (default: False)
        
    Returns:
        Formatted string representation of the todo list
    """
    if not todos:
        return "No todos found."
    
    lines = []
    # Add header
    lines.append(f"{'ID':<4} {'Status':<8} {'Description'}")
    lines.append(f"{'--':<4} {'------':<8} {'-----------'}")
    
    # Add each todo
    for todo in todos:
        status = "[x]" if todo.completed else "[ ]"
        lines.append(f"{todo.id:<4} {status:<8} {todo.description}")
    
    return "\n".join(lines)


def format_single_todo(todo: TodoItem) -> str:
    """
    Format a single TodoItem for display.
    
    Args:
        todo: TodoItem to format
        
    Returns:
        Formatted string representation of the todo
    """
    status = "[x]" if todo.completed else "[ ]"
    return f"{todo.id} {status} {todo.description}"


def format_success_message(action: str, todo: TodoItem) -> str:
    """
    Format a success message for a todo operation.
    
    Args:
        action: The action that was performed
        todo: The todo that was affected
        
    Returns:
        Formatted success message
    """
    return f"{action} todo #{todo.id}: {todo.description}"