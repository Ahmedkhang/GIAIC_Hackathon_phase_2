from typing import List, Optional
from src.models.todo_list import TodoList
from src.models.todo_item import TodoItem
from src.persistence.file_handler import FileHandler
from src.utils.error_handler import (
    TodoNotFoundError, 
    InvalidTodoDescriptionError, 
    validate_todo_description
)


class TodoService:
    """
    Service layer for handling todo operations.
    """
    
    def __init__(self, file_handler: FileHandler):
        """
        Initialize the TodoService.
        
        Args:
            file_handler: FileHandler instance for persistence
        """
        self.file_handler = file_handler
        self.todo_list = file_handler.load_todos()
    
    def add_todo(self, description: str, completed: bool = False) -> TodoItem:
        """
        Add a new todo item.
        
        Args:
            description: Description of the new todo
            completed: Whether the todo is completed (default: False)
            
        Returns:
            The newly created TodoItem
        """
        validate_todo_description(description)
        
        new_todo = self.todo_list.add_todo(description)
        if completed:
            new_todo.completed = True
            
        self.file_handler.save_todos(self.todo_list)
        return new_todo
    
    def list_todos(self, show_completed: Optional[bool] = None) -> List[TodoItem]:
        """
        List all todo items, optionally filtered by completion status.
        
        Args:
            show_completed: If True, show only completed todos
                           If False, show only incomplete todos
                           If None, show all todos (default)
                           
        Returns:
            List of TodoItem objects matching the criteria
        """
        todos = self.todo_list.list_todos()
        
        if show_completed is not None:
            todos = [todo for todo in todos if todo.completed == show_completed]
        
        return todos
    
    def get_todo(self, todo_id: int) -> Optional[TodoItem]:
        """
        Get a specific todo item by ID.
        
        Args:
            todo_id: ID of the todo to retrieve
            
        Returns:
            TodoItem if found, None otherwise
        """
        return self.todo_list.get_todo(todo_id)
    
    def update_todo(self, todo_id: int, new_description: str) -> TodoItem:
        """
        Update a todo item's description.
        
        Args:
            todo_id: ID of the todo to update
            new_description: New description for the todo
            
        Returns:
            The updated TodoItem
            
        Raises:
            TodoNotFoundError: If the todo with the given ID doesn't exist
            InvalidTodoDescriptionError: If the new description is invalid
        """
        validate_todo_description(new_description)
        
        todo = self.todo_list.get_todo(todo_id)
        if not todo:
            raise TodoNotFoundError(todo_id)
        
        success = self.todo_list.update_todo(todo_id, new_description)
        if not success:
            raise TodoNotFoundError(todo_id)
        
        self.file_handler.save_todos(self.todo_list)
        return self.todo_list.get_todo(todo_id)
    
    def delete_todo(self, todo_id: int) -> TodoItem:
        """
        Delete a todo item.
        
        Args:
            todo_id: ID of the todo to delete
            
        Returns:
            The deleted TodoItem
            
        Raises:
            TodoNotFoundError: If the todo with the given ID doesn't exist
        """
        todo = self.todo_list.get_todo(todo_id)
        if not todo:
            raise TodoNotFoundError(todo_id)
        
        success = self.todo_list.delete_todo(todo_id)
        if not success:
            raise TodoNotFoundError(todo_id)
        
        self.file_handler.save_todos(self.todo_list)
        return todo
    
    def mark_completed(self, todo_id: int) -> TodoItem:
        """
        Mark a todo item as completed.
        
        Args:
            todo_id: ID of the todo to mark as completed
            
        Returns:
            The updated TodoItem
            
        Raises:
            TodoNotFoundError: If the todo with the given ID doesn't exist
        """
        todo = self.todo_list.get_todo(todo_id)
        if not todo:
            raise TodoNotFoundError(todo_id)
        
        success = self.todo_list.mark_completed(todo_id)
        if not success:
            raise TodoNotFoundError(todo_id)
        
        self.file_handler.save_todos(self.todo_list)
        return self.todo_list.get_todo(todo_id)
    
    def mark_incomplete(self, todo_id: int) -> TodoItem:
        """
        Mark a todo item as incomplete.
        
        Args:
            todo_id: ID of the todo to mark as incomplete
            
        Returns:
            The updated TodoItem
            
        Raises:
            TodoNotFoundError: If the todo with the given ID doesn't exist
        """
        todo = self.todo_list.get_todo(todo_id)
        if not todo:
            raise TodoNotFoundError(todo_id)
        
        success = self.todo_list.mark_incomplete(todo_id)
        if not success:
            raise TodoNotFoundError(todo_id)
        
        self.file_handler.save_todos(self.todo_list)
        return self.todo_list.get_todo(todo_id)