#!/usr/bin/env python3
"""
Main entry point for the CLI Todo Application.
"""
import sys
from src.services.todo_service import TodoService
from src.persistence.file_handler import FileHandler
from src.cli.argument_parser import parse_arguments
from src.cli.handlers import (
    handle_add_command,
    handle_list_command,
    handle_update_command,
    handle_delete_command,
    handle_complete_command,
    handle_incomplete_command,
    handle_default
)


def main():
    """
    Main function for the CLI Todo Application.
    """
    # Initialize the file handler and service
    file_handler = FileHandler()
    todo_service = TodoService(file_handler)
    
    # Parse command line arguments
    args = parse_arguments()
    
    # Handle the command based on user input
    if args.command == 'add':
        handle_add_command(todo_service, args)
    elif args.command == 'list':
        handle_list_command(todo_service, args)
    elif args.command == 'update':
        handle_update_command(todo_service, args)
    elif args.command == 'delete':
        handle_delete_command(todo_service, args)
    elif args.command == 'complete':
        handle_complete_command(todo_service, args)
    elif args.command == 'incomplete':
        handle_incomplete_command(todo_service, args)
    else:
        # No command provided, show help
        handle_default(todo_service, args)


if __name__ == "__main__":
    main()