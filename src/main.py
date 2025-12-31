"""
Main entry point for the Todo application.

This module provides a command-line interface for interacting with the todo application.
"""
import sys
import os
from typing import List

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from todo_manager import TodoManager

# Rich library imports for enhanced UI
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text


# Initialize rich console
console = Console()

def display_welcome() -> None:
    """
    Display a stylized welcome panel.
    """
    welcome_panel = Panel("Welcome to the Todo Application!", title="Welcome")
    console.print(welcome_panel)

def display_help() -> None:
    """
    Display help information with available commands.
    """
    help_text = """
Todo Application Commands:
  add "title" "description"    - Add a new todo
  list                        - List all todos
  update id "title" "description" - Update a todo (title/description are optional)
  delete id                   - Delete a todo
  toggle id                   - Toggle completion status
  help                        - Show this help message
  quit/exit                   - Exit the application

Examples:
  add "Buy groceries" "Milk, bread, eggs"
  list
  update 1 "Buy groceries" "Milk, bread, eggs, fruits"
  delete 1
  toggle 1
"""
    console.print(help_text)

def display_todo_list(todos) -> None:
    """
    Display todos in a rich table format.
    """
    if not todos:
        console.print("[bold]No todos found.[/bold]")
        return

    table = Table(title="Todo List")
    table.add_column("ID", style="cyan bold")
    table.add_column("Task", style="white")
    table.add_column("Description", style="white")
    table.add_column("Status", style="yellow")

    for todo in todos:
        status_style = "green bold" if todo.completed else "yellow"
        status_text = "Completed" if todo.completed else "Pending"
        table.add_row(
            str(todo.id),
            todo.title,
            todo.description,
            status_text,
            style=status_style
        )

    console.print(table)

def display_success_message(message: str) -> None:
    """
    Display a success message in green.
    """
    console.print(f"[green]{message}[/green]")

def display_error_message(message: str) -> None:
    """
    Display an error message in red.
    """
    console.print(f"[red]{message}[/red]")


# Global manager instance to maintain state between commands
# Initialize with storage path for persistent data
manager = TodoManager(storage_path="data/todos.json")


def parse_command(args: List[str]) -> None:
    """
    Parse and execute commands from the command line arguments.

    Args:
        args: List of command line arguments
    """
    if not args:
        display_help()
        return

    command = args[0].lower()

    if command == "help":
        display_help()
    elif command == "add":
        if len(args) < 2:
            display_error_message("Add command requires a title")
            return
        title = args[1]
        description = args[2] if len(args) > 2 else ""
        try:
            todo = manager.add_todo(title, description)
            display_success_message(f"Added todo: {todo}")
        except ValueError as e:
            display_error_message(f"{e}")
    elif command == "list":
        todos = manager.view_todos()
        display_todo_list(todos)
    elif command == "update":
        if len(args) < 2:
            display_error_message("Update command requires an ID")
            return
        try:
            todo_id = int(args[1])
            title = args[2] if len(args) > 2 else None
            description = args[3] if len(args) > 3 else None
            todo = manager.update_todo(todo_id, title, description)
            display_success_message(f"Updated todo: {todo}")
        except ValueError as e:
            display_error_message(f"{e}")
        except IndexError:
            display_error_message("Update command requires an ID and at least one field to update")
    elif command == "delete":
        if len(args) < 2:
            display_error_message("Delete command requires an ID")
            return
        try:
            todo_id = int(args[1])
            manager.delete_todo(todo_id)
            display_success_message(f"Deleted todo with ID {todo_id}")
        except ValueError as e:
            display_error_message(f"{e}")
    elif command == "toggle":
        if len(args) < 2:
            display_error_message("Toggle command requires an ID")
            return
        try:
            todo_id = int(args[1])
            todo = manager.toggle_todo_status(todo_id)
            display_success_message(f"Toggled todo: {todo}")
        except ValueError as e:
            display_error_message(f"{e}")
    elif command in ["quit", "exit"]:
        console.print("Exiting the application. Goodbye!")
        sys.exit(0)
    else:
        display_error_message(f"Unknown command: {command}")
        console.print("Type 'help' for available commands")


def main() -> None:
    """
    Main function to run the todo application.
    """
    display_welcome()
    console.print("Type 'help' for available commands or use command-line arguments.")

    # If arguments were provided via command line, process them
    if len(sys.argv) > 1:
        parse_command(sys.argv[1:])
        return

    # Otherwise, run in interactive mode
    while True:
        try:
            user_input = input("\ntodo> ").strip()
            if not user_input:
                continue

            # Parse the input into command and arguments
            parts = user_input.split('"')
            command_parts = []

            # Handle quoted arguments properly
            i = 0
            while i < len(parts):
                if i % 2 == 0:  # Outside quotes
                    sub_parts = parts[i].strip().split()
                    command_parts.extend(sub_parts)
                else:  # Inside quotes
                    if parts[i].strip():  # Non-empty quoted string
                        command_parts.append(parts[i].strip())
                i += 1

            if command_parts:
                cmd = command_parts[0].lower()

                if cmd == "quit" or cmd == "exit":
                    console.print("Exiting the application. Goodbye!")
                    break
                elif cmd == "help":
                    display_help()
                elif cmd == "add":
                    if len(command_parts) < 2:
                        display_error_message("Add command requires a title")
                        continue
                    title = command_parts[1]
                    description = command_parts[2] if len(command_parts) > 2 else ""
                    try:
                        todo = manager.add_todo(title, description)
                        display_success_message(f"Added todo: {todo}")
                    except ValueError as e:
                        display_error_message(f"{e}")
                elif cmd == "list":
                    todos = manager.view_todos()
                    display_todo_list(todos)
                elif cmd == "update":
                    if len(command_parts) < 2:
                        display_error_message("Update command requires an ID")
                        continue
                    try:
                        todo_id = int(command_parts[1])
                        title = command_parts[2] if len(command_parts) > 2 else None
                        description = command_parts[3] if len(command_parts) > 3 else None
                        todo = manager.update_todo(todo_id, title, description)
                        display_success_message(f"Updated todo: {todo}")
                    except ValueError as e:
                        display_error_message(f"{e}")
                    except IndexError:
                        display_error_message("Update command requires an ID and at least one field to update")
                elif cmd == "delete":
                    if len(command_parts) < 2:
                        display_error_message("Delete command requires an ID")
                        continue
                    try:
                        todo_id = int(command_parts[1])
                        manager.delete_todo(todo_id)
                        display_success_message(f"Deleted todo with ID {todo_id}")
                    except ValueError as e:
                        display_error_message(f"{e}")
                elif cmd == "toggle":
                    if len(command_parts) < 2:
                        display_error_message("Toggle command requires an ID")
                        continue
                    try:
                        todo_id = int(command_parts[1])
                        todo = manager.toggle_todo_status(todo_id)
                        display_success_message(f"Toggled todo: {todo}")
                    except ValueError as e:
                        display_error_message(f"{e}")
                else:
                    display_error_message(f"Unknown command: {cmd}")
                    console.print("Type 'help' for available commands")

        except KeyboardInterrupt:
            console.print("\n\nExiting the application. Goodbye!")
            break
        except EOFError:
            console.print("\n\nExiting the application. Goodbye!")
            break


if __name__ == "__main__":
    main()