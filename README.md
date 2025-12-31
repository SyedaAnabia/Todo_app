# Todo Application

A simple console todo application with persistent storage built with Python 3.13+.

## Features

- Add new todo items with titles and descriptions
- View all todo items in a rich, colorful table format
- Update existing todo items
- Delete todo items
- Mark todo items as complete/incomplete
- Command-line interface for easy interaction
- Persistent storage using JSON files
- Enhanced UI with colorful tables, panels, and styled messages

## Requirements

- Python 3.13+
- UV package manager

## Installation

1. Clone or download the repository
2. Install dependencies using UV:
   ```
   uv sync
   ```

## Usage

### Interactive Mode

Run the application in interactive mode:
```
uv run src/main.py
```

Then use the available commands:
- `add "title" "description"` - Add a new todo
- `list` - List all todos
- `update id "title" "description"` - Update a todo (title/description are optional)
- `delete id` - Delete a todo
- `toggle id` - Toggle completion status
- `help` - Show available commands
- `quit/exit` - Exit the application

### Command-Line Mode

Run individual commands directly:
```
uv run src/main.py add "Buy groceries" "Milk, bread, eggs"
uv run src/main.py list
uv run src/main.py toggle 1
uv run src/main.py delete 1
```

## Architecture

The application consists of four main modules:

1. `todo_models.py` - Defines the TodoItem data model
2. `storage.py` - Handles file-based persistence
3. `todo_manager.py` - Handles business logic for managing todos
4. `main.py` - Provides the command-line interface

## Testing

Run the tests using:
```
uv run pytest tests/
```

## Note

This application now includes persistent storage using JSON files. Data is stored in the `data/` directory as `todos.json` and will persist between application runs.