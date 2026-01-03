import json
import os
from pathlib import Path
from typing import Dict, Any, Optional
from src.models.todo_list import TodoList


class FileHandler:
    """
    Handles file-based persistence for the TodoList application.
    """
    
    def __init__(self, file_path: Optional[str] = None):
        """
        Initialize the FileHandler.
        
        Args:
            file_path: Path to the JSON file for storing todos. 
                      Defaults to ~/.todo_app/todos.json
        """
        if file_path is None:
            home_dir = Path.home()
            self.file_path = home_dir / ".todo_app" / "todos.json"
            # Create directory if it doesn't exist
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
        else:
            self.file_path = Path(file_path)
    
    def save_todos(self, todo_list: TodoList) -> bool:
        """
        Save the TodoList to a JSON file.
        
        Args:
            todo_list: The TodoList to save
            
        Returns:
            True if save was successful, False otherwise
        """
        try:
            with open(self.file_path, 'w', encoding='utf-8') as file:
                json.dump(todo_list.to_dict(), file, indent=2)
            return True
        except Exception as e:
            print(f"Error saving todos: {e}")
            return False
    
    def load_todos(self) -> TodoList:
        """
        Load the TodoList from a JSON file.
        
        Returns:
            The loaded TodoList, or an empty TodoList if file doesn't exist or is invalid
        """
        if not self.file_path.exists():
            return TodoList()
        
        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                return TodoList.from_dict(data)
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            print(f"Error loading todos: {e}")
            # Return an empty TodoList if there's an error
            return TodoList()
        except Exception as e:
            print(f"Unexpected error loading todos: {e}")
            return TodoList()
    
    def file_exists(self) -> bool:
        """
        Check if the todo file exists.
        
        Returns:
            True if the file exists, False otherwise
        """
        return self.file_path.exists()