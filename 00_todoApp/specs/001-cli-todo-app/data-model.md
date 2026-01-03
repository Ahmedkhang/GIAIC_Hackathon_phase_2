# Data Model: CLI Todo Application

**Feature**: CLI Todo Application
**Created**: 2026-01-01

## Overview

This document defines the data model for the CLI Todo Application, including entities, their attributes, relationships, and validation rules.

## Entities

### 1. Todo Item

The Todo Item is the core entity representing a single task in the system.

#### Attributes

| Attribute | Type | Required | Description |
|-----------|------|----------|-------------|
| id | Integer | Yes | Unique identifier for the todo item |
| description | String | Yes | The text description of the task |
| completed | Boolean | Yes | Whether the task has been completed |
| created_at | String (ISO 8601) | Yes | Timestamp when the todo was created |

#### Validation Rules

- `id`: Must be a positive integer, unique across all todos
- `description`: Must be a non-empty string, maximum 1000 characters
- `completed`: Must be a boolean value (true/false)
- `created_at`: Must be a valid ISO 8601 timestamp string

#### Example

```json
{
  "id": 1,
  "description": "Buy groceries",
  "completed": false,
  "created_at": "2026-01-01T10:00:00Z"
}
```

### 2. Todo List

The Todo List is a collection entity that contains multiple Todo Items.

#### Attributes

| Attribute | Type | Required | Description |
|-----------|------|----------|-------------|
| todos | Array of Todo Items | Yes | The collection of todo items |
| next_id | Integer | Yes | The next available ID for new todo items |

#### Validation Rules

- `todos`: Must be an array of valid Todo Item objects
- `next_id`: Must be a positive integer, greater than any existing todo ID

#### Example

```json
{
  "todos": [
    {
      "id": 1,
      "description": "Buy groceries",
      "completed": false,
      "created_at": "2026-01-01T10:00:00Z"
    },
    {
      "id": 2,
      "description": "Walk the dog",
      "completed": true,
      "created_at": "2026-01-01T10:05:00Z"
    }
  ],
  "next_id": 3
}
```

## State Transitions

### Todo Item States

A Todo Item has a single binary state attribute (`completed`) that can transition:

- `false` (incomplete) → `true` (completed) when marked as complete
- `true` (completed) → `false` (incomplete) when marked as incomplete

## Relationships

### Todo List to Todo Items

- One Todo List contains many Todo Items (1-to-many relationship)
- Todo Items exist within the context of a Todo List
- Each Todo Item belongs to exactly one Todo List

## Data Storage Format

The entire Todo List is stored as a JSON object in a single file (`todos.json`).

### File Structure

```
~/.todo_app/
└── todos.json
```

### JSON Schema

```json
{
  "type": "object",
  "properties": {
    "todos": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {"type": "integer", "minimum": 1},
          "description": {"type": "string", "minLength": 1, "maxLength": 1000},
          "completed": {"type": "boolean"},
          "created_at": {"type": "string", "format": "date-time"}
        },
        "required": ["id", "description", "completed", "created_at"]
      }
    },
    "next_id": {"type": "integer", "minimum": 1}
  },
  "required": ["todos", "next_id"]
}
```