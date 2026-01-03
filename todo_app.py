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
    Represents a todo item with an ID, description, completion status, priority, and tags.

    Fields:
    - id: Integer - Unique identifier for the task, auto-incremented
    - description: String - Text description of what needs to be done
    - completed: Boolean - Status indicating whether the task is complete (true) or incomplete (false)
    - priority: String - Priority level of the task with values: "High", "Medium", "Low" (default: "Medium")
    - tags: List of Strings - Zero or more tags associated with the task (default: empty list [])
    """

    def __init__(self, task_id: int, description: str, completed: bool = False, priority: str = "Medium", tags: list = None):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            description (str): Text description of what needs to be done
            completed (bool): Status indicating whether the task is complete (default: False)
            priority (str): Priority level of the task - "High", "Medium", or "Low" (default: "Medium")
            tags (list): List of tags associated with the task (default: [])
        """
        self.id = task_id
        self.description = description
        self.completed = completed
        self.priority = priority
        self.tags = tags if tags is not None else []

    def __str__(self) -> str:
        """
        Return a string representation of the task.

        Returns:
            str: Formatted string showing task ID, description, completion status, priority, and tags
        """
        status = "Complete" if self.completed else "Incomplete"
        tags_str = ", ".join(self.tags) if self.tags else "None"
        return f"ID: {self.id} | Description: {self.description} | Status: {status} | Priority: {self.priority} | Tags: {tags_str}"


def validate_priority(priority: str) -> bool:
    """
    Validate that the priority is one of the allowed values: "High", "Medium", "Low".

    Args:
        priority (str): The priority value to validate

    Returns:
        bool: True if the priority is valid, False otherwise
    """
    return priority in ["High", "Medium", "Low"]


def validate_tags(tags: list) -> bool:
    """
    Validate that tags is a list of non-empty strings, with no more than 10 tags.

    Args:
        tags (list): The list of tags to validate

    Returns:
        bool: True if the tags are valid, False otherwise
    """
    if not isinstance(tags, list):
        return False

    if len(tags) > 10:  # Maximum 10 tags per task
        return False

    for tag in tags:
        if not isinstance(tag, str) or not tag.strip():
            return False

    return True


def sanitize_tags(tags: list) -> list:
    """
    Sanitize tags by removing duplicates and empty strings, and trimming whitespace.

    Args:
        tags (list): The list of tags to sanitize

    Returns:
        list: A cleaned list of tags
    """
    if not tags:
        return []

    # Remove duplicates while preserving order and clean up whitespace
    seen = set()
    cleaned_tags = []
    for tag in tags:
        if isinstance(tag, str):
            clean_tag = tag.strip()
            if clean_tag and clean_tag not in seen:
                cleaned_tags.append(clean_tag)
                seen.add(clean_tag)

    return cleaned_tags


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

    def add_task(self, description: str, priority: str = "Medium", tags: list = None) -> Optional[Task]:
        """
        Add a new task to the task list.

        Args:
            description (str): Description of the task to add
            priority (str): Priority level of the task - "High", "Medium", or "Low" (default: "Medium")
            tags (list): List of tags associated with the task (default: [])

        Returns:
            Optional[Task]: The created task if successful, None if description is empty or validation fails
        """
        if not description or description.strip() == "":
            return None

        # Validate priority
        if not validate_priority(priority):
            return None

        # Sanitize tags
        sanitized_tags = sanitize_tags(tags) if tags else []

        task = Task(self.next_id, description.strip(), priority=priority, tags=sanitized_tags)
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

    def update_task(self, task_id: int, new_description: str = None, new_priority: str = None, new_tags: list = None) -> bool:
        """
        Update the description, priority, and/or tags of an existing task.

        Args:
            task_id (int): ID of the task to update
            new_description (str): New description for the task (optional)
            new_priority (str): New priority level for the task (optional)
            new_tags (list): New list of tags for the task (optional)

        Returns:
            bool: True if the task was updated successfully, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        # Update description if provided
        if new_description is not None:
            if not new_description or new_description.strip() == "":
                return False
            task.description = new_description.strip()

        # Update priority if provided
        if new_priority is not None:
            if not validate_priority(new_priority):
                return False
            task.priority = new_priority

        # Update tags if provided
        if new_tags is not None:
            sanitized_tags = sanitize_tags(new_tags)
            task.tags = sanitized_tags

        return True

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


def search_tasks(tasks: List[Task], query: str) -> List[Task]:
    """
    Search tasks by keyword in description, priority, or tags.

    Args:
        tasks (List[Task]): List of tasks to search through
        query (str): Search query string

    Returns:
        List[Task]: List of tasks that match the search query
    """
    if not query:
        return tasks

    query_lower = query.lower()
    results = []

    for task in tasks:
        # Check description
        if query_lower in task.description.lower():
            results.append(task)
            continue

        # Check priority
        if query_lower in task.priority.lower():
            results.append(task)
            continue

        # Check tags
        for tag in task.tags:
            if query_lower in tag.lower():
                results.append(task)
                break

    return results


def filter_tasks_by_status(tasks: List[Task], completed: bool) -> List[Task]:
    """
    Filter tasks by completion status.

    Args:
        tasks (List[Task]): List of tasks to filter
        completed (bool): True to filter completed tasks, False for pending tasks

    Returns:
        List[Task]: List of tasks with the specified completion status
    """
    return [task for task in tasks if task.completed == completed]


def filter_tasks_by_priority(tasks: List[Task], priority: str) -> List[Task]:
    """
    Filter tasks by priority level.

    Args:
        tasks (List[Task]): List of tasks to filter
        priority (str): Priority level to filter by ("High", "Medium", "Low")

    Returns:
        List[Task]: List of tasks with the specified priority
    """
    if not validate_priority(priority):
        return []
    return [task for task in tasks if task.priority == priority]


def filter_tasks_by_tags(tasks: List[Task], tags: list) -> List[Task]:
    """
    Filter tasks by tags. Returns tasks that have ANY of the specified tags.

    Args:
        tasks (List[Task]): List of tasks to filter
        tags (list): List of tags to filter by

    Returns:
        List[Task]: List of tasks that have any of the specified tags
    """
    if not tags:
        return tasks

    # Sanitize the tags to ensure they are clean
    sanitized_tags = sanitize_tags(tags)
    if not sanitized_tags:
        return tasks

    results = []
    for task in tasks:
        # Check if the task has any of the requested tags
        for tag in sanitized_tags:
            if tag in task.tags:
                results.append(task)
                break

    return results


def sort_tasks_by_priority(tasks: List[Task]) -> List[Task]:
    """
    Sort tasks by priority level (High to Low).

    Args:
        tasks (List[Task]): List of tasks to sort

    Returns:
        List[Task]: List of tasks sorted by priority (High to Low)
    """
    priority_order = {"High": 0, "Medium": 1, "Low": 2}
    return sorted(tasks, key=lambda task: priority_order[task.priority])


def sort_tasks_alphabetically(tasks: List[Task], reverse: bool = False) -> List[Task]:
    """
    Sort tasks alphabetically by description.

    Args:
        tasks (List[Task]): List of tasks to sort
        reverse (bool): True to sort in reverse order (Z to A)

    Returns:
        List[Task]: List of tasks sorted alphabetically
    """
    return sorted(tasks, key=lambda task: task.description.lower(), reverse=reverse)


def sort_tasks_by_status(tasks: List[Task]) -> List[Task]:
    """
    Sort tasks by completion status (completed tasks first).

    Args:
        tasks (List[Task]): List of tasks to sort

    Returns:
        List[Task]: List of tasks sorted by completion status (completed first)
    """
    return sorted(tasks, key=lambda task: task.completed, reverse=True)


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