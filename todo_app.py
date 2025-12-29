#!/usr/bin/env python3
"""
Todo Application - Phase I Implementation

A single-file Python console application that provides in-memory task management functionality
with add, view, update, delete, and complete/incomplete operations. The application uses a
menu-driven interface with clear separation between data handling and CLI presentation logic.
"""

import sys
from typing import List, Optional


class Task:
    """
    Represents a todo item with an ID, description, and completion status.

    Fields:
    - id: Integer - Unique identifier for the task, auto-incremented
    - description: String - Text description of what needs to be done
    - completed: Boolean - Status indicating whether the task is complete (true) or incomplete (false)
    """

    def __init__(self, task_id: int, description: str, completed: bool = False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            description (str): Text description of what needs to be done
            completed (bool): Status indicating whether the task is complete (default: False)
        """
        self.id = task_id
        self.description = description
        self.completed = completed

    def __str__(self) -> str:
        """
        Return a string representation of the task.

        Returns:
            str: Formatted string showing task ID, description, and completion status
        """
        status = "Complete" if self.completed else "Incomplete"
        return f"ID: {self.id} | Description: {self.description} | Status: {status}"


class TaskManager:
    """
    Manages all task operations in memory.

    The TaskManager handles all operations related to tasks including adding, viewing,
    updating, deleting, and marking tasks as complete/incomplete.
    """

    def __init__(self):
        """
        Initialize the TaskManager with an empty task list and next ID counter.
        """
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, description: str) -> Optional[Task]:
        """
        Add a new task to the task list.

        Args:
            description (str): Description of the task to add

        Returns:
            Optional[Task]: The created task if successful, None if description is empty
        """
        if not description or description.strip() == "":
            return None

        task = Task(self.next_id, description.strip())
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the task list.

        Returns:
            List[Task]: List of all tasks
        """
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update the description of an existing task.

        Args:
            task_id (int): ID of the task to update
            new_description (str): New description for the task

        Returns:
            bool: True if the task was updated successfully, False otherwise
        """
        if not new_description or new_description.strip() == "":
            return False

        task = self.get_task_by_id(task_id)
        if task:
            task.description = new_description.strip()
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if the task was deleted successfully, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id (int): ID of the task to mark as complete

        Returns:
            bool: True if the task was marked as complete successfully, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
            return True
        return False

    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id (int): ID of the task to mark as incomplete

        Returns:
            bool: True if the task was marked as incomplete successfully, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = False
            return True
        return False


def display_menu():
    """
    Display the main menu options to the user.
    """
    print("\n" + "="*40)
    print("Welcome to the Todo App!")
    print("="*40)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete/Incomplete")
    print("6. Exit")
    print("="*40)


def get_user_choice() -> int:
    """
    Get and validate the user's menu choice.

    Returns:
        int: The user's choice (1-6), or -1 if invalid input
    """
    try:
        choice = int(input("Enter your choice: "))
        if 1 <= choice <= 6:
            return choice
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
            return -1
    except ValueError:
        print("Invalid input. Please enter a number.")
        return -1


def handle_add_task(task_manager: TaskManager):
    """
    Handle the Add Task functionality.

    Args:
        task_manager (TaskManager): The TaskManager instance to use
    """
    description = input("Enter task description: ").strip()

    if not description:
        print("Error: Task description cannot be empty.")
        return

    task = task_manager.add_task(description)
    if task:
        print(f"Task added successfully with ID: {task.id}")
    else:
        print("Error: Failed to add task.")


def handle_view_tasks(task_manager: TaskManager):
    """
    Handle the View Tasks functionality.

    Args:
        task_manager (TaskManager): The TaskManager instance to use
    """
    tasks = task_manager.get_all_tasks()

    if not tasks:
        print("\nNo tasks in your list.")
        return

    print("\nYour Tasks:")
    for task in tasks:
        print(task)


def handle_update_task(task_manager: TaskManager):
    """
    Handle the Update Task functionality.

    Args:
        task_manager (TaskManager): The TaskManager instance to use
    """
    if not task_manager.get_all_tasks():
        print("No tasks available to update.")
        return

    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Invalid input. Please enter a valid task ID (number).")
        return

    task = task_manager.get_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return

    new_description = input(f"Enter new description for task {task_id}: ").strip()

    if not new_description:
        print("Error: Task description cannot be empty.")
        return

    if task_manager.update_task(task_id, new_description):
        print(f"Task {task_id} updated successfully.")
    else:
        print(f"Error: Failed to update task {task_id}.")


def handle_delete_task(task_manager: TaskManager):
    """
    Handle the Delete Task functionality.

    Args:
        task_manager (TaskManager): The TaskManager instance to use
    """
    if not task_manager.get_all_tasks():
        print("No tasks available to delete.")
        return

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Invalid input. Please enter a valid task ID (number).")
        return

    task = task_manager.get_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return

    if task_manager.delete_task(task_id):
        print(f"Task {task_id} deleted successfully.")
    else:
        print(f"Error: Failed to delete task {task_id}.")


def handle_mark_task(task_manager: TaskManager):
    """
    Handle the Mark Task Complete/Incomplete functionality.

    Args:
        task_manager (TaskManager): The TaskManager instance to use
    """
    if not task_manager.get_all_tasks():
        print("No tasks available to mark.")
        return

    try:
        task_id = int(input("Enter task ID to mark: "))
    except ValueError:
        print("Invalid input. Please enter a valid task ID (number).")
        return

    task = task_manager.get_task_by_id(task_id)
    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return

    print(f"Current status for task {task_id}: {'Complete' if task.completed else 'Incomplete'}")
    print("1. Mark Complete")
    print("2. Mark Incomplete")

    try:
        choice = int(input("Enter your choice (1 or 2): "))
        if choice == 1:
            if task_manager.mark_task_complete(task_id):
                print(f"Task {task_id} marked as complete.")
            else:
                print(f"Error: Failed to mark task {task_id} as complete.")
        elif choice == 2:
            if task_manager.mark_task_incomplete(task_id):
                print(f"Task {task_id} marked as incomplete.")
            else:
                print(f"Error: Failed to mark task {task_id} as incomplete.")
        else:
            print("Invalid choice. Please enter 1 or 2.")
    except ValueError:
        print("Invalid input. Please enter a number (1 or 2).")


def main():
    """
    Main function to run the Todo Application.
    """
    print("Starting Todo Application...")

    task_manager = TaskManager()

    while True:
        display_menu()
        choice = get_user_choice()

        if choice == -1:
            # Invalid input, continue to next iteration
            continue

        if choice == 1:
            handle_add_task(task_manager)
        elif choice == 2:
            handle_view_tasks(task_manager)
        elif choice == 3:
            handle_update_task(task_manager)
        elif choice == 4:
            handle_delete_task(task_manager)
        elif choice == 5:
            handle_mark_task(task_manager)
        elif choice == 6:
            print("Thank you for using the Todo App. Goodbye!")
            sys.exit(0)


if __name__ == "__main__":
    main()