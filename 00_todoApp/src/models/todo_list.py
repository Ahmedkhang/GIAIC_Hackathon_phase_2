from typing import List, Optional
from .todo_item import TodoItem


class TodoList:
    """
    Represents a collection of Todo Items with functionality to manage them.
    """
    
    def __init__(self, todos: Optional[List[TodoItem]] = None, next_id: int = 1):
        """
        Initialize a TodoList.
        
        Args:
            todos: List of TodoItem objects. Defaults to empty list.
            next_id: The next available ID for new todo items. Defaults to 1.
        """
        self.todos = todos if todos is not None else []
        self.next_id = next_id
        
        # Ensure next_id is properly set based on existing todos
        if self.todos:
            max_id = max(todo.id for todo in self.todos) if self.todos else 0
            self.next_id = max(max_id + 1, next_id)
    
    def add_todo(self, description: str) -> TodoItem:
        """
        Add a new todo item to the list.
        
        Args:
            description: The description of the new todo item
            
        Returns:
            The newly created TodoItem
        """
        new_todo = TodoItem(
            id=self.next_id,
            description=description,
            completed=False,
            created_at=self._get_current_timestamp()
        )
        self.todos.append(new_todo)
        self.next_id += 1
        return new_todo
    
    def get_todo(self, todo_id: int) -> Optional[TodoItem]:
        """
        Get a specific todo item by its ID.
        
        Args:
            todo_id: The ID of the todo item to retrieve
            
        Returns:
            The TodoItem if found, None otherwise
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None
    
    def list_todos(self) -> List[TodoItem]:
        """
        Get all todo items in the list.
        
        Returns:
            List of all TodoItem objects
        """
        return self.todos.copy()
    
    def update_todo(self, todo_id: int, new_description: str) -> bool:
        """
        Update the description of an existing todo item.
        
        Args:
            todo_id: The ID of the todo to update
            new_description: The new description for the todo
            
        Returns:
            True if the todo was updated, False if not found
        """
        for todo in self.todos:
            if todo.id == todo_id:
                todo.description = new_description
                return True
        return False
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item from the list.
        
        Args:
            todo_id: The ID of the todo to delete
            
        Returns:
            True if the todo was deleted, False if not found
        """
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                del self.todos[i]
                return True
        return False
    
    def mark_completed(self, todo_id: int) -> bool:
        """
        Mark a todo item as completed.
        
        Args:
            todo_id: The ID of the todo to mark as completed
            
        Returns:
            True if the todo was marked as completed, False if not found
        """
        todo = self.get_todo(todo_id)
        if todo:
            todo.completed = True
            return True
        return False
    
    def mark_incomplete(self, todo_id: int) -> bool:
        """
        Mark a todo item as incomplete.
        
        Args:
            todo_id: The ID of the todo to mark as incomplete
            
        Returns:
            True if the todo was marked as incomplete, False if not found
        """
        todo = self.get_todo(todo_id)
        if todo:
            todo.completed = False
            return True
        return False
    
    def get_next_id(self) -> int:
        """
        Get the next available ID for new todo items.
        
        Returns:
            The next available ID
        """
        return self.next_id
    
    def to_dict(self):
        """
        Convert the TodoList to a dictionary representation.
        
        Returns:
            Dictionary representation of the TodoList
        """
        return {
            "todos": [todo.to_dict() for todo in self.todos],
            "next_id": self.next_id
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'TodoList':
        """
        Create a TodoList from a dictionary representation.
        
        Args:
            data: Dictionary representation of a TodoList
            
        Returns:
            A new TodoList instance
        """
        todos = [TodoItem.from_dict(todo_data) for todo_data in data.get("todos", [])]
        next_id = data.get("next_id", 1)
        return cls(todos=todos, next_id=next_id)
    
    def _get_current_timestamp(self) -> str:
        """
        Get the current timestamp in ISO 8601 format.
        
        Returns:
            Current timestamp as an ISO 8601 string
        """
        from datetime import datetime
        return datetime.now().isoformat() + "Z"