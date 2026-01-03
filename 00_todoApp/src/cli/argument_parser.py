import argparse


def create_argument_parser():
    """
    Create and configure the argument parser for the CLI Todo Application.
    
    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        prog='todo',
        description='CLI Todo Application',
        epilog='Manage your tasks from the command line'
    )
    
    # Add subparsers for different commands
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new todo item')
    add_parser.add_argument('description', nargs='*', help='Description of the todo item')
    add_parser.add_argument('--completed', '-c', action='store_true', 
                           help='Mark the todo as completed upon creation')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List all todo items')
    list_group = list_parser.add_mutually_exclusive_group()
    list_group.add_argument('--all', '-a', action='store_true', 
                           help='Show all todos (completed and incomplete)')
    list_group.add_argument('--completed', '-c', action='store_true', 
                           help='Show only completed todos')
    list_group.add_argument('--incomplete', '-i', action='store_true', 
                           help='Show only incomplete todos')
    
    # Update command
    update_parser = subparsers.add_parser('update', help='Update an existing todo item')
    update_parser.add_argument('id', type=int, help='ID of the todo to update')
    update_parser.add_argument('description', nargs='*', help='New description for the todo')
    
    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a todo item')
    delete_parser.add_argument('id', type=int, help='ID of the todo to delete')
    
    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Mark a todo as completed')
    complete_parser.add_argument('id', type=int, help='ID of the todo to mark as completed')
    
    # Incomplete command
    incomplete_parser = subparsers.add_parser('incomplete', help='Mark a todo as incomplete')
    incomplete_parser.add_argument('id', type=int, help='ID of the todo to mark as incomplete')
    
    return parser


def parse_arguments(args=None):
    """
    Parse command line arguments.
    
    Args:
        args: List of arguments to parse. If None, uses sys.argv
        
    Returns:
        Parsed arguments namespace
    """
    parser = create_argument_parser()
    return parser.parse_args(args)