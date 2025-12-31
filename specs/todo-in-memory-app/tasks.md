# Tasks: Todo App Storage Layer

## Feature Overview

This document outlines the implementation tasks for adding a persistent storage layer to the Todo application. Currently, the application uses in-memory storage only, which means data is lost when the application exits. This implementation will add file-based persistence using JSON format to maintain data between application runs.

## Dependencies

- User Story 2 (View Todo Items) depends on User Story 1 (Add Todo Item)
- User Story 3 (Update Todo Item) depends on User Story 1 (Add Todo Item)
- User Story 4 (Mark Todo Complete/Incomplete) depends on User Story 1 (Add Todo Item)
- User Story 5 (Delete Todo Item) depends on User Story 1 (Add Todo Item)

## Parallel Execution Examples

- User Story 3 (Update) and User Story 4 (Mark Complete) can be developed in parallel after User Story 1 (Add) is complete
- User Story 2 (View) and User Story 5 (Delete) can be developed in parallel after User Story 1 (Add) is complete

## Implementation Strategy

- MVP: Implement User Story 1 (Add Todo Item) with basic storage functionality
- Incremental delivery: Add one user story at a time, ensuring each is independently testable
- Each user story should be a complete, independently testable increment

## Phase 1: Setup

- [x] T001 Create project structure per implementation plan
- [x] T002 [P] Install required dependencies (pathlib for cross-platform compatibility)
- [x] T003 [P] Verify existing codebase structure and functionality

## Phase 2: Foundational

- [x] T004 Create storage module structure in src/storage.py
- [x] T005 Implement Storage class with basic save/load functionality
- [x] T006 [P] Add error handling for missing/corrupted JSON files
- [x] T007 [P] Implement directory creation if missing

## Phase 3: [US1] Add Todo Item

- [x] T008 [US1] Update TodoManager to use Storage instead of in-memory list
- [x] T009 [US1] Modify add_todo method to save to storage after adding
- [x] T010 [US1] Test adding a todo item and verifying it's saved to storage
- [x] T011 [US1] Test adding multiple todo items with unique auto-incremented IDs

## Phase 4: [US2] View Todo Items

- [x] T012 [US2] Update TodoManager to load todos from storage on initialization
- [x] T013 [US2] Verify view_todos method returns items from storage
- [x] T014 [US2] Test viewing todos after application restart
- [x] T015 [US2] Test viewing empty list when no todos exist

## Phase 5: [US3] Update Todo Item

- [x] T016 [US3] Modify update_todo method to save to storage after updating
- [x] T017 [US3] Test updating a todo item and verifying changes are saved
- [x] T018 [US3] Test updating non-existent todo item shows appropriate error
- [x] T019 [US3] Test updating only title or only description

## Phase 6: [US4] Mark Todo Complete/Incomplete

- [x] T020 [US4] Modify toggle_todo_status method to save to storage after toggling
- [x] T021 [US4] Test toggling completion status and verifying changes are saved
- [x] T022 [US4] Test toggling non-existent todo item shows appropriate error
- [x] T023 [US4] Test toggling completion status multiple times

## Phase 7: [US5] Delete Todo Item

- [x] T024 [US5] Modify delete_todo method to save to storage after deletion
- [x] T025 [US5] Test deleting a todo item and verifying it's removed from storage
- [x] T026 [US5] Test deleting non-existent todo item shows appropriate error
- [x] T027 [US5] Test deleting all todo items

## Phase 8: [US6] CLI Interface

- [x] T028 [US6] Update main.py to initialize storage on startup
- [x] T029 [US6] Test all CLI commands work with persistent storage
- [x] T030 [US6] Verify user-friendly error messages are maintained
- [x] T031 [US6] Test application behavior with corrupted storage file

## Phase 9: Polish & Cross-Cutting Concerns

- [x] T032 [P] Add comprehensive error handling for file I/O operations
- [x] T033 [P] Optimize performance for loading/saving large numbers of todos
- [x] T034 [P] Add logging for storage operations
- [x] T035 [P] Update documentation to reflect persistent storage
- [x] T036 [P] Run full test suite to ensure all functionality works with persistent storage
- [x] T037 [P] Verify all success criteria from specification are met