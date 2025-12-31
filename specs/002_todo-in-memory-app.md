# Specification 002: Todo In-Memory Python Console App

## Feature Overview
Build Phase I of a Todo application as an in-memory Python console application. The target audience includes hackathon judges evaluating clean code and Spec-Driven Development (SDD) process. The focus is on core CRUD operations, in-memory data persistence, and CLI usability.

## User Scenarios & Testing
- As a user, I want to add new todo items to my list so that I can track tasks I need to complete.
- As a user, I want to view all my todo items so that I can see what tasks I have pending.
- As a user, I want to update existing todo items so that I can modify task details as needed.
- As a user, I want to mark todo items as complete so that I can track my progress.
- As a user, I want to delete todo items so that I can remove tasks that are no longer relevant.
- As a hackathon judge, I want to run the application immediately using `uv run src/main.py` to evaluate the implementation.

## Functional Requirements
1. **Add Todo Item**
   - System shall allow users to add new todo items with a title and optional description
   - Each new todo item shall be assigned a unique auto-incremented ID
   - System shall store the creation timestamp for each todo item
   - System shall validate that the title is not empty or only whitespace

2. **View Todo Items**
   - System shall display all todo items in the order of creation (oldest first)
   - Display shall include ID, title, description, and completion status
   - System shall handle cases where no todo items exist

3. **Update Todo Item**
   - System shall allow users to update the title and description of existing todo items
   - System shall validate that the todo item with the specified ID exists
   - System shall preserve the original creation timestamp

4. **Mark Todo Complete/Incomplete**
   - System shall allow users to toggle the completion status of todo items
   - System shall validate that the todo item with the specified ID exists
   - System shall update the completion status from complete to incomplete or vice versa

5. **Delete Todo Item**
   - System shall allow users to delete specific todo items by ID
   - System shall validate that the todo item with the specified ID exists
   - System shall remove the item from the in-memory storage

6. **CLI Interface**
   - System shall provide a command-line interface for all operations
   - System shall accept commands: add, list, update, toggle, delete, help, quit
   - System shall provide clear feedback for all operations
   - System shall handle invalid commands gracefully with user-friendly error messages that provide clear guidance on how to correct the error

## Non-Functional Requirements
1. **Performance**
   - All operations shall complete in under 100ms for up to 1000 todo items
   - Memory usage shall be proportional to the number of stored todo items

2. **Code Quality**
   - Code shall follow PEP 8 standards
   - All functions and classes shall be fully type-hinted
   - Code shall be modular with separation between business logic and main entry point

3. **Usability**
   - Command-line interface shall be intuitive and provide clear feedback
   - Error messages shall be user-friendly with clear guidance on how to correct the error

4. **Reliability**
   - Application shall handle invalid inputs gracefully
   - All functions shall have proper error handling

## Success Criteria
- Complete implementation of 5 core features: Add, View, Update, Mark Complete, Delete
- Zero external database dependencies (must use in-memory Python structures)
- Code follows PEP 8 standards and is fully type-hinted
- User can run the app immediately using `uv run src/main.py`
- All task IDs are unique and auto-incremented
- Application demonstrates clean code principles and SDD process
- 80% test coverage for all core functionality

## Key Entities
- **Todo Item**: Contains ID (int), title (str), description (str), completion status (bool), and creation timestamp (datetime)

## Clarifications

### Session 2025-12-29

- Q: What format should error messages follow? → A: User-friendly messages with clear guidance on how to correct the error

## Assumptions
- The application will run in a console/terminal environment
- Users are familiar with basic command-line interfaces
- The application will be used by a single user at a time
- Data persistence is not required for Phase I (in-memory only)
- Python 3.13+ and UV are available in the execution environment