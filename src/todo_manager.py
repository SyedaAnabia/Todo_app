"""
Manager for the Todo application.

This module handles all business logic for managing todo items,
including adding, updating, deleting, and viewing todos.
"""
from datetime import datetime
from typing import Dict, List, Optional
from todo_models import TodoItem
from storage import Storage


class TodoManager:
    """
    Manages a collection of TodoItems with persistent storage.

    This class provides methods to add, update, delete, view, and toggle
    the completion status of todo items, with persistence handled by Storage.
    """

    def __init__(self, storage_path: str = "data/todos.json"):
        """
        Initialize the TodoManager with persistent storage.

        Args:
            storage_path: Path to the storage file for persistence
        """
        self.storage = Storage(storage_path)
        self.todos: List[TodoItem] = self.storage.load_todos()
        if self.todos:
            # Set next_id to one more than the highest existing ID
            self._next_id = max(todo.id for todo in self.todos) + 1
        else:
            self._next_id = 1
    
    def add_todo(self, title: str, description: str = "") -> TodoItem:
        """
        Add a new todo item.

        Args:
            title: Title of the todo item (required)
            description: Description of the todo item (optional)

        Returns:
            The created TodoItem

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not title or title.isspace():
            raise ValueError("Title cannot be empty or contain only whitespace")

        todo = TodoItem(
            id=self._next_id,
            title=title,
            description=description
        )
        self.todos.append(todo)
        self._next_id += 1
        # Save to storage after adding
        self.storage.save_todos(self.todos)
        return todo
    
    def view_todos(self) -> List[TodoItem]:
        """
        View all todo items.
        
        Returns:
            List of all TodoItems, sorted by creation order (oldest first)
        """
        return self.todos.copy()
    
    def update_todo(self, todo_id: int, title: Optional[str] = None, description: Optional[str] = None) -> TodoItem:
        """
        Update an existing todo item.

        Args:
            todo_id: ID of the todo item to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            The updated TodoItem

        Raises:
            ValueError: If todo with given ID doesn't exist
        """
        todo = self._find_todo_by_id(todo_id)

        if title is not None:
            if not title or title.isspace():
                raise ValueError("Title cannot be empty or contain only whitespace")
            todo.title = title

        if description is not None:
            todo.description = description

        # Save to storage after updating
        self.storage.save_todos(self.todos)
        return todo
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item.

        Args:
            todo_id: ID of the todo item to delete

        Returns:
            True if the todo was deleted, False if it didn't exist

        Raises:
            ValueError: If todo with given ID doesn't exist
        """
        todo = self._find_todo_by_id(todo_id)
        self.todos.remove(todo)
        # Save to storage after deletion
        self.storage.save_todos(self.todos)
        return True
    
    def toggle_todo_status(self, todo_id: int) -> TodoItem:
        """
        Toggle the completion status of a todo item.

        Args:
            todo_id: ID of the todo item to toggle

        Returns:
            The updated TodoItem with toggled completion status

        Raises:
            ValueError: If todo with given ID doesn't exist
        """
        todo = self._find_todo_by_id(todo_id)
        todo.completed = not todo.completed
        # Save to storage after toggling
        self.storage.save_todos(self.todos)
        return todo
    
    def _find_todo_by_id(self, todo_id: int) -> TodoItem:
        """
        Find a todo item by its ID.
        
        Args:
            todo_id: ID of the todo item to find
            
        Returns:
            The TodoItem with the given ID
            
        Raises:
            ValueError: If no todo with the given ID exists
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        raise ValueError(f"Todo with ID {todo_id} does not exist")