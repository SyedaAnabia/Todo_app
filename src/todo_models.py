"""
Models for the Todo application.

This module defines the data structures and models used in the todo application.
"""
from datetime import datetime
from typing import Dict, List, Optional


class TodoItem:
    """
    Represents a single todo item.
    
    Attributes:
        id: Unique identifier for the todo item
        title: Title of the todo item
        description: Optional description of the todo item
        completed: Boolean indicating if the todo is completed
        created_at: Timestamp when the todo was created
    """
    
    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a TodoItem.
        
        Args:
            id: Unique identifier for the todo item
            title: Title of the todo item
            description: Optional description of the todo item
            completed: Boolean indicating if the todo is completed
        """
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()
    
    def to_dict(self) -> Dict:
        """
        Convert the TodoItem to a dictionary representation.
        
        Returns:
            Dictionary representation of the TodoItem
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat()
        }
    
    def __str__(self) -> str:
        """
        String representation of the TodoItem.

        Returns:
            Formatted string representation
        """
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}: {self.title} - {self.description}"