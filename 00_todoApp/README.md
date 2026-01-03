# CLI Todo Application

A command-line interface application for managing todo items with file-based persistence.

## Features

- Add new todo items
- List all todo items
- Update existing todo items
- Delete todo items
- Mark items as completed/incomplete
- Data persistence using JSON files

## Installation

1. Ensure you have Python 3.6+ installed
2. Clone this repository
3. Install dependencies (if any) using `pip install -r requirements.txt`

## Usage

### Add a new todo
```bash
python main.py add "Buy groceries"
```

### Add a completed todo
```bash
python main.py add "Buy groceries" --completed
```

### List all todos
```bash
python main.py list
```

### List only completed todos
```bash
python main.py list --completed
```

### List only incomplete todos
```bash
python main.py list --incomplete
```

### Update a todo
```bash
python main.py update 1 "Buy groceries - done"
```

### Delete a todo
```bash
python main.py delete 1
```

### Mark a todo as completed
```bash
python main.py complete 1
```

### Mark a todo as incomplete
```bash
python main.py incomplete 1
```

## Data Storage

Todos are stored in `~/.todo_app/todos.json` by default. This ensures data persists between application updates and is accessible across sessions.

## Architecture

The application follows a clean architecture pattern with the following layers:

- **Models**: Define the data structures (TodoItem, TodoList)
- **Services**: Handle business logic (TodoService)
- **Persistence**: Handle data storage (FileHandler)
- **CLI**: Handle command-line interface (argument parsing and command handlers)
- **Utils**: Common utilities (error handling)
- **Validators**: Input validation
- **Formatters**: Output formatting

## Error Handling

The application provides clear error messages for:
- Invalid todo IDs
- Empty descriptions
- File read/write errors
- Other unexpected errors

## Development

To run the application directly:
```bash
python main.py [command] [arguments]
```

The application is structured to allow for easy testing and extension of functionality.