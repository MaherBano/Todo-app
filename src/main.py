#!/usr/bin/env python3
"""
Todo CLI Application
A simple command-line interface for managing tasks.
"""

from dataclasses import dataclass
from typing import List, Optional
import sys


# MODELS SECTION
@dataclass
class Task:
    """Represents a task in the todo list."""
    id: int
    title: str
    description: str
    status: str  # e.g., "pending", "complete"


# SERVICES SECTION
class TodoService:
    """Manages the todo list operations."""
    
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """Add a new task to the todo list."""
        if not title:
            raise ValueError("Task title cannot be empty.")
        task = Task(id=self.next_id, title=title, description=description, status="pending")
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID."""
        return next((task for task in self.tasks if task.id == task_id), None)

    def list_tasks(self) -> List[Task]:
        """Return all tasks in the todo list."""
        return self.tasks

    def update_task(self, task_id: int, title: Optional[str] = None, 
                   description: Optional[str] = None, status: Optional[str] = None) -> Optional[Task]:
        """Update an existing task."""
        task = self.get_task_by_id(task_id)
        if task:
            if title is not None:
                if not title:
                    raise ValueError("Task title cannot be empty.")
                task.title = title
            if description is not None:
                task.description = description
            if status is not None:
                if status not in ["pending", "complete"]:
                    raise ValueError("Status must be 'pending' or 'complete'.")
                task.status = status
            return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID."""
        initial_len = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.id != task_id]
        return len(self.tasks) < initial_len


# COMMANDS SECTION
def add_task_command(todo_service: TodoService, title: str, description: Optional[str] = None):
    """Command to add a new task."""
    try:
        task = todo_service.add_task(title, description)
        print(f"Task added: {task.title} (ID: {task.id})")
    except ValueError as e:
        print(f"Error: {e}")

def list_tasks_command(todo_service: TodoService):
    """Command to list all tasks."""
    tasks = todo_service.list_tasks()
    if not tasks:
        print("No tasks found.")
    else:
        print("\nTasks:")
        for task in tasks:
            status_indicator = "[X]" if task.status == "complete" else "[ ]"
            print(f"{status_indicator} [ID: {task.id}] {task.title} - {task.description if task.description else 'No description'} (Status: {task.status})")

def update_task_command(todo_service: TodoService, task_id: str, title: Optional[str] = None, 
                       description: Optional[str] = None, status: Optional[str] = None):
    """Command to update an existing task."""
    try:
        task_id_int = int(task_id)
    except ValueError:
        print("Error: Task ID must be an integer.")
        return
        
    try:
        task = todo_service.get_task_by_id(task_id_int)
        if task:
            update_fields = {}
            if title is not None:
                update_fields["title"] = title
            if description is not None:
                update_fields["description"] = description
            if status is not None:
                update_fields["status"] = status

            if update_fields:
                updated_task = todo_service.update_task(task_id_int, **update_fields)
                if updated_task:
                    print(f"Task {task_id_int} updated.")
                else:
                    print(f"Failed to update task {task_id_int}.")
            else:
                print("No update details provided.")
        else:
            print(f"Task with ID {task_id_int} not found.")
    except ValueError as e:
        print(f"Error: {e}")

def delete_task_command(todo_service: TodoService, task_id: str):
    """Command to delete a task."""
    try:
        task_id_int = int(task_id)
    except ValueError:
        print("Error: Task ID must be an integer.")
        return
        
    if todo_service.delete_task(task_id_int):
        print(f"Task {task_id_int} deleted.")
    else:
        print(f"Task with ID {task_id_int} not found.")

def mark_task_status_command(todo_service: TodoService, task_id: str, new_status: str):
    """Command to mark a task's status."""
    try:
        task_id_int = int(task_id)
    except ValueError:
        print("Error: Task ID must be an integer.")
        return
        
    try:
        if new_status not in ["pending", "complete"]:
            print("Invalid status. Must be 'pending' or 'complete'.")
            return

        updated_task = todo_service.update_task(task_id_int, status=new_status)
        if updated_task:
            print(f"Task {task_id_int} marked as {updated_task.status}.")
        else:
            print(f"Task with ID {task_id_int} not found.")
    except ValueError as e:
        print(f"Error: {e}")

def quit_application_command():
    """Command to quit the application."""
    print("Thank you for using Todo CLI")
    print("Stay organized. Keep shipping")
    sys.exit()


# MAIN APPLICATION LOOP
def main():
    """Main application entry point."""
    todo_service = TodoService()

    print("=" * 45)
    print("TODO CLI | Simple • Fast • Productive")
    print("Manage your tasks like a pro")
    print("=" * 45)

    while True:
        print("\nMenu:")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Status")
        print("6. Quit")

        choice = input("Enter your choice in numbers: ")

        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter task description (optional): ")
            add_task_command(todo_service, title, description)
        elif choice == '2':
            list_tasks_command(todo_service)
        elif choice == '3':
            try:
                task_id = int(input("Enter task ID to update: "))
                new_title = input(f"Enter new title for task {task_id} (leave empty to keep current): ")
                new_description = input(f"Enter new description for task {task_id} (leave empty to keep current): ")

                # Pass None for empty strings to indicate no change
                title_to_pass = new_title if new_title else None
                description_to_pass = new_description if new_description else None

                update_task_command(todo_service, task_id, title_to_pass, description_to_pass)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
        elif choice == '4':
            try:
                task_id = int(input("Enter task ID to delete: "))
                delete_task_command(todo_service, task_id)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
        elif choice == '5':
            try:
                task_id = int(input("Enter task ID to mark status: "))
                new_status = input("Enter new status (pending/complete): ").lower()
                mark_task_status_command(todo_service, task_id, new_status)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
        elif choice == '6':
            quit_application_command()
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()