import os
import sys
import tempfile
from pathlib import Path

# Add the src directory to the path so we can import our modules
sys.path.insert(0, str(Path(__file__).parent / "src"))

from services.todo_service import TodoService
from persistence.file_handler import FileHandler


def test_todo_application():
    """Test the basic functionality of the CLI Todo Application."""
    
    # Create a temporary file for testing
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as temp_file:
        temp_file_path = temp_file.name
    
    try:
        # Initialize the file handler and service with the temporary file
        file_handler = FileHandler(temp_file_path)
        todo_service = TodoService(file_handler)
        
        print("Testing CLI Todo Application...")
        
        # Test adding a todo
        print("\n1. Testing add functionality...")
        new_todo = todo_service.add_todo("Test todo item")
        print(f"   Added todo: #{new_todo.id} - {new_todo.description}")
        assert new_todo.description == "Test todo item"
        assert new_todo.completed == False
        
        # Test listing todos
        print("\n2. Testing list functionality...")
        todos = todo_service.list_todos()
        print(f"   Number of todos: {len(todos)}")
        assert len(todos) == 1
        assert todos[0].description == "Test todo item"
        
        # Test updating a todo
        print("\n3. Testing update functionality...")
        updated_todo = todo_service.update_todo(new_todo.id, "Updated test todo item")
        print(f"   Updated todo: #{updated_todo.id} - {updated_todo.description}")
        assert updated_todo.description == "Updated test todo item"
        
        # Test marking as completed
        print("\n4. Testing complete functionality...")
        completed_todo = todo_service.mark_completed(new_todo.id)
        print(f"   Completed todo: #{completed_todo.id} - {completed_todo.description} (completed: {completed_todo.completed})")
        assert completed_todo.completed == True
        
        # Test marking as incomplete
        print("\n5. Testing incomplete functionality...")
        incomplete_todo = todo_service.mark_incomplete(new_todo.id)
        print(f"   Incomplete todo: #{incomplete_todo.id} - {incomplete_todo.description} (completed: {incomplete_todo.completed})")
        assert incomplete_todo.completed == False
        
        # Test deleting a todo
        print("\n6. Testing delete functionality...")
        deleted_todo = todo_service.delete_todo(new_todo.id)
        print(f"   Deleted todo: #{deleted_todo.id} - {deleted_todo.description}")
        assert deleted_todo.description == "Updated test todo item"
        
        # Verify the todo is actually deleted
        todos_after_delete = todo_service.list_todos()
        print(f"   Number of todos after deletion: {len(todos_after_delete)}")
        assert len(todos_after_delete) == 0
        
        print("\nAll tests passed! The CLI Todo Application is working correctly.")
        
    finally:
        # Clean up the temporary file
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)


if __name__ == "__main__":
    test_todo_application()