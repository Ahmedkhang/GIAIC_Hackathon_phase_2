"""
Logging utilities for the CLI Todo Application.
"""
import logging
from pathlib import Path
from datetime import datetime


def setup_logger(name: str = "todo_app", log_file: str = None, level: int = logging.INFO) -> logging.Logger:
    """
    Set up a logger for the application.
    
    Args:
        name: Name of the logger
        log_file: Path to the log file (optional)
        level: Logging level (default: INFO)
        
    Returns:
        Logger: Configured logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Prevent adding multiple handlers if logger already exists
    if logger.handlers:
        return logger
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Create console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # Create file handler if path is provided
    if log_file:
        file_path = Path(log_file)
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(file_path)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger


# Create a module-level logger
logger = setup_logger()