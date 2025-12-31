# Architecture Sketch: Storage Layer

## Overview
The storage layer will be implemented as a separate module (`src/storage.py`) that handles all file I/O operations, separating concerns between business logic and data persistence.

## Component Diagram

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   main.py       │    │  todo_manager.py │    │   storage.py    │
│                 │    │                  │    │                 │
│ - Handles CLI   │    │ - Business logic │    │ - File I/O      │
│ - User input    │───▶│ - Todo CRUD      │───▶│ - Save/Load     │
│ - Command       │    │ - Validation     │    │ - JSON format   │
│   routing       │    │ - ID management  │    │ - Error handling│
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Data Flow

1. **Application Startup**:
   - `main.py` initializes `Storage` with path to data file
   - `Storage` loads existing todos from file
   - `main.py` passes loaded todos to `TodoManager`

2. **Write Operations**:
   - `TodoManager` processes business logic
   - `TodoManager` calls `Storage.save_todos()` after changes
   - `Storage` writes updated todos to file

3. **Read Operations**:
   - `TodoManager` calls `Storage.load_todos()` to get current state
   - `Storage` reads todos from file
   - `TodoManager` provides data to `main.py` for display

## Key Design Decisions

1. **Separation of Concerns**:
   - Storage module handles only file I/O operations
   - Manager module handles business logic
   - Main module handles user interface

2. **JSON Format**:
   - Human-readable for debugging
   - Cross-platform compatibility
   - Standard serialization format

3. **Path Management**:
   - Uses `pathlib` for cross-platform compatibility
   - Automatically creates data directory if missing
   - Configurable file path

4. **Error Handling**:
   - Graceful handling of missing files
   - Recovery from corrupted JSON
   - User-friendly error messages