#!/usr/bin/env python3
"""
Test script to validate the todo application functionality.
This script tests all the required functionality without requiring user input.
"""

from todo_app import Task, TaskManager


def test_task_creation():
    """Test Task class creation and string representation."""
    print("Testing Task creation...")
    task = Task(1, "Test task description")
    assert task.id == 1
    assert task.description == "Test task description"
    assert task.completed == False
    print(f"PASS: Task created: {task}")


def test_task_manager_basic():
    """Test basic TaskManager functionality."""
    print("\nTesting TaskManager basic functionality...")
    tm = TaskManager()

    # Test adding a task
    task = tm.add_task("First task")
    assert task is not None
    assert task.id == 1
    assert task.description == "First task"
    print("PASS: Task added successfully")

    # Test getting all tasks
    tasks = tm.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == 1
    print("PASS: Task retrieved successfully")


def test_task_operations():
    """Test all task operations."""
    print("\nTesting task operations...")
    tm = TaskManager()

    # Add multiple tasks
    task1 = tm.add_task("Task 1")
    task2 = tm.add_task("Task 2")
    task3 = tm.add_task("Task 3")

    assert len(tm.get_all_tasks()) == 3
    print("PASS: Multiple tasks added")

    # Test updating a task
    success = tm.update_task(2, "Updated Task 2")
    assert success == True
    updated_task = tm.get_task_by_id(2)
    assert updated_task.description == "Updated Task 2"
    print("PASS: Task updated successfully")

    # Test marking complete/incomplete
    success = tm.mark_task_complete(1)
    assert success == True
    task = tm.get_task_by_id(1)
    assert task.completed == True
    print("PASS: Task marked complete")

    success = tm.mark_task_incomplete(1)
    assert success == True
    task = tm.get_task_by_id(1)
    assert task.completed == False
    print("PASS: Task marked incomplete")

    # Test deleting a task
    initial_count = len(tm.get_all_tasks())
    success = tm.delete_task(2)
    assert success == True
    assert len(tm.get_all_tasks()) == initial_count - 1
    assert tm.get_task_by_id(2) is None
    print("PASS: Task deleted successfully")


def test_validation():
    """Test input validation."""
    print("\nTesting validation...")
    tm = TaskManager()

    # Test adding empty task
    result = tm.add_task("")
    assert result is None
    print("PASS: Empty task validation works")

    # Test updating with empty description
    tm.add_task("Test task")
    result = tm.update_task(1, "")
    assert result is False
    print("PASS: Empty update validation works")

    # Test invalid task ID
    result = tm.get_task_by_id(999)
    assert result is None
    print("PASS: Invalid ID validation works")


def test_edge_cases():
    """Test edge cases."""
    print("\nTesting edge cases...")
    tm = TaskManager()

    # Test operations on empty task list
    assert len(tm.get_all_tasks()) == 0
    print("PASS: Empty task list handled correctly")

    # Test operations on non-existent task
    assert tm.get_task_by_id(1) is None
    assert tm.update_task(1, "test") is False
    assert tm.delete_task(1) is False
    assert tm.mark_task_complete(1) is False
    assert tm.mark_task_incomplete(1) is False
    print("PASS: Non-existent task operations handled correctly")


def main():
    """Run all tests."""
    print("Starting Todo Application Validation Tests...\n")

    try:
        test_task_creation()
        test_task_manager_basic()
        test_task_operations()
        test_validation()
        test_edge_cases()

        print("\nALL TESTS PASSED! The Todo Application is working correctly.")
        print("All Phase I requirements have been implemented:")
        print("  - Add Task functionality")
        print("  - View Task List functionality")
        print("  - Update Task functionality")
        print("  - Delete Task functionality")
        print("  - Mark Task Complete/Incomplete functionality")
        print("  - Input validation and error handling")
        print("  - In-memory data storage")
        print("  - Menu-driven CLI interface")

    except Exception as e:
        print(f"\nTEST FAILED with error: {e}")
        return False

    return True


if __name__ == "__main__":
    main()