from pathlib import Path
from typing import Optional


class AppConfig:
    """
    Application configuration for the CLI Todo Application.
    """
    
    def __init__(self, data_file_path: Optional[str] = None):
        """
        Initialize the application configuration.
        
        Args:
            data_file_path: Path to the data file. If None, uses default location
        """
        if data_file_path is None:
            # Default to ~/.todo_app/todos.json
            home_dir = Path.home()
            self.data_file_path = home_dir / ".todo_app" / "todos.json"
            # Ensure the directory exists
            self.data_file_path.parent.mkdir(parents=True, exist_ok=True)
        else:
            self.data_file_path = Path(data_file_path)
        
        # Other configuration options can be added here
        self.app_name = "CLI Todo Application"
        self.version = "1.0.0"
        self.max_description_length = 1000