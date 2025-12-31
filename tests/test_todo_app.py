"""
Tests for the Todo application.

This module contains unit tests for the todo application components.
"""
import pytest
import sys
import os
from datetime import datetime
import tempfile
import shutil

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from todo_models import TodoItem
from todo_manager import TodoManager


@pytest.fixture
def temp_storage():
    """Create a temporary storage file for testing."""
    temp_dir = tempfile.mkdtemp()
    temp_file = os.path.join(temp_dir, "test_todos.json")
    yield temp_file
    # Cleanup after test
    shutil.rmtree(temp_dir)


class TestTodoItem:
    """Tests for the TodoItem model."""
    
    def test_create_todo_item(self):
        """Test creating a new TodoItem."""
        todo = TodoItem(id=1, title="Test title", description="Test description")
        
        assert todo.id == 1
        assert todo.title == "Test title"
        assert todo.description == "Test description"
        assert todo.completed is False
        assert isinstance(todo.created_at, datetime)
    
    def test_create_todo_item_defaults(self):
        """Test creating a TodoItem with default values."""
        todo = TodoItem(id=1, title="Test title")
        
        assert todo.id == 1
        assert todo.title == "Test title"
        assert todo.description == ""
        assert todo.completed is False
    
    def test_todo_item_to_dict(self):
        """Test converting a TodoItem to dictionary."""
        todo = TodoItem(id=1, title="Test title", description="Test description", completed=True)
        todo_dict = todo.to_dict()
        
        assert todo_dict["id"] == 1
        assert todo_dict["title"] == "Test title"
        assert todo_dict["description"] == "Test description"
        assert todo_dict["completed"] is True
        assert "created_at" in todo_dict
    
    def test_todo_item_str_representation(self):
        """Test string representation of a TodoItem."""
        todo = TodoItem(id=1, title="Test title", description="Test description", completed=True)
        todo_str = str(todo)

        assert "X" in todo_str  # Completed status
        assert "1:" in todo_str  # ID
        assert "Test title" in todo_str

        todo_incomplete = TodoItem(id=2, title="Incomplete task", description="", completed=False)
        todo_str_incomplete = str(todo_incomplete)

        assert "O" in todo_str_incomplete  # Incomplete status
        assert "2:" in todo_str_incomplete  # ID
        assert "Incomplete task" in todo_str_incomplete


class TestTodoManager:
    """Tests for the TodoManager."""

    def test_add_todo(self, temp_storage):
        """Test adding a new todo."""
        manager = TodoManager(storage_path=temp_storage)
        todo = manager.add_todo("Test title", "Test description")

        assert todo.id == 1
        assert todo.title == "Test title"
        assert todo.description == "Test description"
        assert todo.completed is False
        assert len(manager.todos) == 1
    
    def test_add_todo_required_title(self, temp_storage):
        """Test that adding a todo requires a title."""
        manager = TodoManager(storage_path=temp_storage)

        with pytest.raises(ValueError):
            manager.add_todo("")

        with pytest.raises(ValueError):
            manager.add_todo("   ")  # Only whitespace

    def test_view_todos(self, temp_storage):
        """Test viewing all todos."""
        manager = TodoManager(storage_path=temp_storage)
        manager.add_todo("First", "Description 1")
        manager.add_todo("Second", "Description 2")

        todos = manager.view_todos()

        assert len(todos) == 2
        assert todos[0].title == "First"
        assert todos[1].title == "Second"

    def test_update_todo(self, temp_storage):
        """Test updating a todo."""
        manager = TodoManager(storage_path=temp_storage)
        original_todo = manager.add_todo("Original title", "Original description")

        updated_todo = manager.update_todo(
            todo_id=original_todo.id,
            title="Updated title",
            description="Updated description"
        )

        assert updated_todo.id == original_todo.id
        assert updated_todo.title == "Updated title"
        assert updated_todo.description == "Updated description"
        assert updated_todo.completed == original_todo.completed  # Should remain unchanged

    def test_update_todo_partial(self, temp_storage):
        """Test updating only some fields of a todo."""
        manager = TodoManager(storage_path=temp_storage)
        original_todo = manager.add_todo("Original title", "Original description")

        # Update only the title
        updated_todo = manager.update_todo(todo_id=original_todo.id, title="New title")

        assert updated_todo.title == "New title"
        assert updated_todo.description == "Original description"  # Should remain unchanged

        # Update only the description
        updated_todo2 = manager.update_todo(todo_id=original_todo.id, description="New description")

        assert updated_todo2.title == "New title"  # Should remain unchanged
        assert updated_todo2.description == "New description"

    def test_update_todo_invalid_id(self, temp_storage):
        """Test updating a non-existent todo."""
        manager = TodoManager(storage_path=temp_storage)

        with pytest.raises(ValueError):
            manager.update_todo(todo_id=999, title="New title")

    def test_update_todo_invalid_title(self, temp_storage):
        """Test updating a todo with an invalid title."""
        manager = TodoManager(storage_path=temp_storage)
        original_todo = manager.add_todo("Original title", "Original description")

        with pytest.raises(ValueError):
            manager.update_todo(todo_id=original_todo.id, title="")

        with pytest.raises(ValueError):
            manager.update_todo(todo_id=original_todo.id, title="   ")  # Only whitespace

    def test_delete_todo(self, temp_storage):
        """Test deleting a todo."""
        manager = TodoManager(storage_path=temp_storage)
        todo = manager.add_todo("Test title", "Test description")

        result = manager.delete_todo(todo.id)

        assert result is True
        assert len(manager.todos) == 0

    def test_delete_todo_invalid_id(self, temp_storage):
        """Test deleting a non-existent todo."""
        manager = TodoManager(storage_path=temp_storage)

        with pytest.raises(ValueError):
            manager.delete_todo(999)

    def test_toggle_todo_status(self, temp_storage):
        """Test toggling a todo's completion status."""
        manager = TodoManager(storage_path=temp_storage)
        todo = manager.add_todo("Test title", "Test description")

        # Initially should be incomplete
        assert todo.completed is False

        # Toggle to complete
        toggled_todo = manager.toggle_todo_status(todo.id)
        assert toggled_todo.completed is True

        # Toggle back to incomplete
        toggled_todo2 = manager.toggle_todo_status(todo.id)
        assert toggled_todo2.completed is False

    def test_toggle_todo_invalid_id(self, temp_storage):
        """Test toggling a non-existent todo."""
        manager = TodoManager(storage_path=temp_storage)

        with pytest.raises(ValueError):
            manager.toggle_todo_status(999)

    def test_auto_increment_id(self, temp_storage):
        """Test that IDs are auto-incremented."""
        manager = TodoManager(storage_path=temp_storage)
        todo1 = manager.add_todo("First")
        todo2 = manager.add_todo("Second")
        todo3 = manager.add_todo("Third")

        assert todo1.id == 1
        assert todo2.id == 2
        assert todo3.id == 3