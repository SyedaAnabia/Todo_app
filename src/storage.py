"""
Storage module for the Todo application.

This module handles all file-based persistence operations for the todo application,
separating file I/O concerns from business logic.
"""
from pathlib import Path
import json
import os
import logging
from typing import List, Dict, Any
from todo_models import TodoItem


class Storage:
    """
    Handles file-based persistence for TodoItems.

    This class manages saving and loading TodoItems to/from a JSON file,
    providing a clean separation between business logic and file I/O operations.
    """

    def __init__(self, file_path: str = "data/todos.json"):
        """
        Initialize the storage with a file path.

        Args:
            file_path: Path to the JSON file for storing todos
        """
        self.file_path = Path(file_path)
        self._ensure_directory_exists()
        # Set up logging
        self.logger = logging.getLogger(__name__)
    
    def _ensure_directory_exists(self) -> None:
        """
        Ensure the directory for the storage file exists.
        Creates it if it doesn't exist.
        """
        directory = self.file_path.parent
        if not directory.exists():
            directory.mkdir(parents=True, exist_ok=True)
    
    def save_todos(self, todos: List[TodoItem]) -> None:
        """
        Save a list of TodoItems to the storage file.

        Args:
            todos: List of TodoItems to save
        """
        # Convert TodoItems to dictionaries
        todos_data = [todo.to_dict() for todo in todos]

        # Write to file
        with open(self.file_path, 'w', encoding='utf-8') as file:
            json.dump(todos_data, file, indent=2)

        self.logger.info(f"Saved {len(todos)} todos to {self.file_path}")
    
    def load_todos(self) -> List[TodoItem]:
        """
        Load TodoItems from the storage file.

        Returns:
            List of TodoItems loaded from the file
        """
        # Check if file exists
        if not self.file_path.exists():
            self.logger.info(f"Storage file {self.file_path} does not exist, returning empty list")
            return []

        try:
            # Read from file
            with open(self.file_path, 'r', encoding='utf-8') as file:
                todos_data = json.load(file)

            # Convert dictionaries back to TodoItems
            todos = []
            for item_data in todos_data:
                # Create TodoItem from dictionary data
                todo = TodoItem(
                    id=item_data["id"],
                    title=item_data["title"],
                    description=item_data["description"],
                    completed=item_data["completed"]
                )
                # Set the creation time if it exists in the data
                if "created_at" in item_data:
                    from datetime import datetime
                    todo.created_at = datetime.fromisoformat(item_data["created_at"])

                todos.append(todo)

            self.logger.info(f"Loaded {len(todos)} todos from {self.file_path}")
            return todos
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            # If there's an error loading the file, return an empty list
            # This handles cases where the file is corrupted or has invalid format
            self.logger.error(f"Error loading todos from {self.file_path}: {e}")
            return []
    
    def clear_storage(self) -> None:
        """
        Clear all data from the storage file.
        """
        if self.file_path.exists():
            self.save_todos([])
            self.logger.info(f"Cleared all data from {self.file_path}")
        else:
            self.logger.info(f"Storage file {self.file_path} does not exist, nothing to clear")