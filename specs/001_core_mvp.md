# Specification 001: Core MVP Todo Functionality

## Overview
This specification defines the core functionality for the initial version of the Todo application. The application will be an in-memory console application that supports basic todo operations.

## Scope
The application must support the following core operations:
1. Add a new todo item
2. View all todo items
3. Update an existing todo item
4. Delete a todo item
5. Mark a todo item as complete/incomplete

## Functional Requirements

### 1. Add Todo Item
- **Function**: `add_todo(title: str, description: str = "") -> dict`
- **Input**: Title (required), Description (optional)
- **Output**: Dictionary containing the created todo item with fields: id, title, description, completed status, created timestamp
- **Validation**: Title must not be empty or only whitespace
- **Error Handling**: Raise ValueError if title is invalid

### 2. View All Todo Items
- **Function**: `view_todos() -> list[dict]`
- **Output**: List of all todo items as dictionaries
- **Format**: Each todo item includes id, title, description, completed status
- **Sorting**: Display in order of creation (oldest first)

### 3. Update Todo Item
- **Function**: `update_todo(todo_id: int, title: str = None, description: str = None) -> dict`
- **Input**: Todo ID and optional fields to update
- **Output**: Updated todo item as dictionary
- **Validation**: Todo with given ID must exist
- **Error Handling**: Raise ValueError if todo ID doesn't exist

### 4. Delete Todo Item
- **Function**: `delete_todo(todo_id: int) -> bool`
- **Input**: Todo ID to delete
- **Output**: Boolean indicating success
- **Validation**: Todo with given ID must exist
- **Error Handling**: Raise ValueError if todo ID doesn't exist

### 5. Mark Todo as Complete/Incomplete
- **Function**: `toggle_todo_status(todo_id: int) -> dict`
- **Input**: Todo ID to toggle
- **Output**: Updated todo item as dictionary
- **Behavior**: Switches completed status from True to False or False to True
- **Validation**: Todo with given ID must exist
- **Error Handling**: Raise ValueError if todo ID doesn't exist

## Non-Functional Requirements

### Performance
- All operations should complete in under 100ms for up to 1000 todo items
- Memory usage should be proportional to the number of stored todo items

### Usability
- Command-line interface should be intuitive and provide clear feedback
- Error messages should be informative and actionable

### Reliability
- Application should handle invalid inputs gracefully
- All functions should have proper type hints and docstrings

## Data Model
```python
TodoItem = {
    "id": int,
    "title": str,
    "description": str,
    "completed": bool,
    "created_at": datetime
}
```

## CLI Interface Requirements
The application should provide a simple command-line interface with the following commands:
- `add "Title" "Description"` - Add a new todo
- `list` - List all todos
- `update <id> "Title" "Description"` - Update a todo
- `delete <id>` - Delete a todo
- `toggle <id>` - Toggle completion status
- `help` - Show available commands
- `quit` or `exit` - Exit the application

## Error Handling
- Invalid commands should display an error message and show help
- Invalid IDs should display an appropriate error message
- Empty or invalid titles should display an appropriate error message

## Testing Requirements
- Unit tests for each core function
- Integration tests for CLI commands
- Error condition tests
- Test coverage should be at least 80%