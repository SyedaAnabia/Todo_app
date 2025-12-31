# Implementation Plan: Todo App Storage Layer

## Technical Context

This plan outlines the implementation of a persistent storage layer for the Todo application. Currently, the application uses in-memory storage only, which means data is lost when the application exits. This implementation will add file-based persistence using JSON format to maintain data between application runs.

### Current Architecture
- `src/todo_models.py`: Contains the TodoItem model
- `src/todo_manager.py`: Contains business logic for managing todos
- `src/main.py`: Contains the CLI interface
- Data is currently stored in-memory only

### Target Architecture
- `src/storage.py`: New module for file I/O operations
- `src/todo_manager.py`: Updated to use storage layer
- `src/main.py`: Updated to initialize storage on startup

## Constitution Check

- Follows Spec-Driven Development principles
- Uses Python 3.13+ with proper type hints
- Maintains clean code principles (SOLID)
- Preserves modular architecture (separation of concerns)
- Follows PEP 8 standards

## Gates

- [x] Architecture aligns with constitution
- [x] Tech stack consistent with project requirements
- [x] Implementation maintains existing functionality
- [x] Error handling preserves user-friendly messages

## Phase 0: Research

### Decision: Storage Format
- **Decision**: JSON for human-readability vs Pickle for speed
- **Rationale**: JSON was chosen for human-readability, cross-platform compatibility, and ease of debugging
- **Alternatives considered**: Pickle (faster but binary), SQLite (more robust but overkill for Phase I)

### Decision: Path Management
- **Decision**: Use `pathlib` for cross-platform compatibility (Windows/Linux)
- **Rationale**: `pathlib` provides a clean, cross-platform API for path operations
- **Alternatives considered**: `os.path` (older API), direct string manipulation

### Decision: Sync Strategy
- **Decision**: Save after every write operation to prevent data loss
- **Rationale**: Ensures data persistence even if application crashes
- **Alternatives considered**: Batch saves (more efficient but riskier)

## Phase 1: Design & Contracts

### Data Model
The data model remains unchanged from the original specification:
- **Todo Item**: Contains ID (int), title (str), description (str), completion status (bool), and creation timestamp (datetime)

### Storage API Contract
```python
class Storage:
    def __init__(self, file_path: Path):
        pass
    
    def save_todos(self, todos: List[TodoItem]) -> None:
        """Save todos to storage"""
        pass
    
    def load_todos(self) -> List[TodoItem]:
        """Load todos from storage"""
        pass
```

### Quickstart Guide
1. Run `uv run src/main.py` to start the application
2. Todos will now persist between application runs
3. Data is stored in the `data/` directory as `todos.json`

## Phase 2: Implementation Plan

### Step 1: Create Storage Module (`src/storage.py`)
- Implement JSON-based storage using pathlib
- Handle directory creation if missing
- Handle empty/corrupted JSON files gracefully

### Step 2: Update Todo Manager
- Modify TodoManager to use Storage instead of in-memory list
- Maintain all existing functionality and interfaces

### Step 3: Update Main Application
- Initialize storage on application startup
- Load existing todos at startup
- Ensure proper error handling

## Quality Validation Checklist

### Data Integrity
- [ ] Persistence check: Add task -> Restart app -> Verify task is still there
- [ ] Directory check: Verify 'data/' folder is created automatically if missing
- [ ] Format check: Ensure empty JSON file doesn't crash the app
- [ ] Error handling: Invalid JSON doesn't crash the application
- [ ] Data validation: Only valid TodoItem objects are stored/retrieved

### Performance
- [ ] Load time is acceptable for up to 1000 todos
- [ ] Save operations complete quickly
- [ ] Memory usage remains proportional to todo count

### Usability
- [ ] User-friendly error messages maintained
- [ ] All existing CLI commands continue to work
- [ ] No breaking changes to user interface