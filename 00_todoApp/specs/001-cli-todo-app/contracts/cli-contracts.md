# CLI Contracts: CLI Todo Application

**Feature**: CLI Todo Application
**Created**: 2026-01-01

## Overview

This document defines the command-line interface (CLI) contracts for the CLI Todo Application. These contracts specify the commands, arguments, options, and expected behavior of the application.

## Command Structure

The application follows the pattern: `todo <command> [arguments] [options]`

### Global Options

| Option | Type | Description | Default |
|--------|------|-------------|---------|
| `--help`, `-h` | Flag | Show help information for the command | N/A |
| `--version`, `-v` | Flag | Show application version | N/A |

## Commands

### 1. Add Command (`add`)

Add a new todo item to the list.

#### Syntax
```
todo add "description text"
```

#### Arguments
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| description | String | Yes | The task description (enclosed in quotes if containing spaces) |

#### Options
| Option | Type | Description | Default |
|--------|------|-------------|---------|
| `--completed`, `-c` | Flag | Mark the todo as completed upon creation | false |

#### Expected Behavior
- Creates a new todo item with the provided description
- Assigns a unique ID to the new todo
- Sets completion status to false (unless `--completed` flag is used)
- Sets creation timestamp to current time
- Saves the updated todo list to the data file
- Outputs confirmation message with the new todo's ID

#### Success Response
```
Added todo #<id>: <description>
```

#### Error Responses
```
Error: Description cannot be empty
```

### 2. List Command (`list`)

Display all todo items in the list.

#### Syntax
```
todo list [options]
```

#### Arguments
None

#### Options
| Option | Type | Description | Default |
|--------|------|-------------|---------|
| `--all`, `-a` | Flag | Show all todos (completed and incomplete) | true |
| `--completed`, `-c` | Flag | Show only completed todos | false |
| `--incomplete`, `-i` | Flag | Show only incomplete todos | false |

#### Expected Behavior
- Reads the todo list from the data file
- Filters todos based on options (if specified)
- Displays todos in a formatted list with ID, completion status, and description
- If no todos match the filter, displays appropriate message

#### Success Response
```
ID  Status    Description
--  ------    -----------
1   [ ]       Buy groceries
2   [x]       Walk the dog
```

#### Error Responses
```
Error: No todos found matching the specified criteria
```

### 3. Update Command (`update`)

Update the description of an existing todo item.

#### Syntax
```
todo update <id> "new description text"
```

#### Arguments
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| id | Integer | Yes | The ID of the todo to update |
| description | String | Yes | The new task description (enclosed in quotes if containing spaces) |

#### Options
None

#### Expected Behavior
- Finds the todo with the specified ID
- Updates the description to the new value
- Saves the updated todo list to the data file
- Outputs confirmation message

#### Success Response
```
Updated todo #<id>: <new description>
```

#### Error Responses
```
Error: Todo with ID <id> does not exist
```
```
Error: Description cannot be empty
```

### 4. Delete Command (`delete`)

Delete an existing todo item from the list.

#### Syntax
```
todo delete <id>
```

#### Arguments
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| id | Integer | Yes | The ID of the todo to delete |

#### Options
None

#### Expected Behavior
- Finds the todo with the specified ID
- Removes it from the todo list
- Saves the updated todo list to the data file
- Outputs confirmation message

#### Success Response
```
Deleted todo #<id>: <description>
```

#### Error Responses
```
Error: Todo with ID <id> does not exist
```

### 5. Complete Command (`complete`)

Mark an existing todo item as completed.

#### Syntax
```
todo complete <id>
```

#### Arguments
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| id | Integer | Yes | The ID of the todo to mark as completed |

#### Options
None

#### Expected Behavior
- Finds the todo with the specified ID
- Updates its completion status to true
- Saves the updated todo list to the data file
- Outputs confirmation message

#### Success Response
```
Marked todo #<id> as completed: <description>
```

#### Error Responses
```
Error: Todo with ID <id> does not exist
```

### 6. Incomplete Command (`incomplete`)

Mark an existing todo item as incomplete.

#### Syntax
```
todo incomplete <id>
```

#### Arguments
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| id | Integer | Yes | The ID of the todo to mark as incomplete |

#### Options
None

#### Expected Behavior
- Finds the todo with the specified ID
- Updates its completion status to false
- Saves the updated todo list to the data file
- Outputs confirmation message

#### Success Response
```
Marked todo #<id> as incomplete: <description>
```

#### Error Responses
```
Error: Todo with ID <id> does not exist
```

## Error Handling

### Standard Error Format
All errors follow the format:
```
Error: <descriptive error message>
```

### Common Error Conditions
- Invalid command or argument
- Non-existent todo ID
- Empty or invalid description
- File read/write errors
- Malformed data file

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | General error |
| 2 | Usage error (invalid arguments) |
| 3 | Data error (file I/O, malformed data) |