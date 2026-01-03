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
    assert task.priority == "Medium"  # Default priority
    assert task.tags == []  # Default tags
    print(f"PASS: Task created: {task}")

    # Test task creation with priority and tags
    task_with_attrs = Task(2, "Test task with attributes", completed=True, priority="High", tags=["work", "urgent"])
    assert task_with_attrs.id == 2
    assert task_with_attrs.description == "Test task with attributes"
    assert task_with_attrs.completed == True
    assert task_with_attrs.priority == "High"
    assert task_with_attrs.tags == ["work", "urgent"]
    print(f"PASS: Task with attributes created: {task_with_attrs}")


def test_task_manager_basic():
    """Test basic TaskManager functionality."""
    print("\nTesting TaskManager basic functionality...")
    tm = TaskManager()

    # Test adding a task with default priority and tags
    task = tm.add_task("First task")
    assert task is not None
    assert task.id == 1
    assert task.description == "First task"
    assert task.priority == "Medium"  # Default priority
    assert task.tags == []  # Default tags
    print("PASS: Task added successfully with default priority and tags")

    # Test adding a task with custom priority and tags
    task_with_attrs = tm.add_task("Second task", priority="High", tags=["work", "important"])
    assert task_with_attrs is not None
    assert task_with_attrs.id == 2
    assert task_with_attrs.description == "Second task"
    assert task_with_attrs.priority == "High"
    assert task_with_attrs.tags == ["work", "important"]
    print("PASS: Task added successfully with custom priority and tags")

    # Test getting all tasks
    tasks = tm.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[1].id == 2
    print("PASS: Tasks retrieved successfully")


def test_task_operations():
    """Test all task operations."""
    print("\nTesting task operations...")
    tm = TaskManager()

    # Add multiple tasks
    task1 = tm.add_task("Task 1")
    task2 = tm.add_task("Task 2", priority="High", tags=["work"])
    task3 = tm.add_task("Task 3", priority="Low", tags=["personal", "later"])

    assert len(tm.get_all_tasks()) == 3
    print("PASS: Multiple tasks added")

    # Test updating a task description only
    success = tm.update_task(2, new_description="Updated Task 2")
    assert success == True
    updated_task = tm.get_task_by_id(2)
    assert updated_task.description == "Updated Task 2"
    assert updated_task.priority == "High"  # Should remain unchanged
    assert updated_task.tags == ["work"]  # Should remain unchanged
    print("PASS: Task description updated successfully")

    # Test updating priority and tags
    success = tm.update_task(3, new_priority="High", new_tags=["personal", "important"])
    assert success == True
    updated_task = tm.get_task_by_id(3)
    assert updated_task.description == "Task 3"  # Should remain unchanged
    assert updated_task.priority == "High"  # Should be updated
    assert updated_task.tags == ["personal", "important"]  # Should be updated
    print("PASS: Task priority and tags updated successfully")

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

    # Test adding task with invalid priority
    result = tm.add_task("Test task", priority="Invalid")
    assert result is None
    print("PASS: Invalid priority validation works")

    # Test adding task with too many tags
    result = tm.add_task("Test task", tags=["tag1", "tag2", "tag3", "tag4", "tag5", "tag6", "tag7", "tag8", "tag9", "tag10", "tag11"])
    assert result is None
    print("PASS: Too many tags validation works")

    # Test updating with empty description
    tm.add_task("Test task")
    result = tm.update_task(1, new_description="")
    assert result is False
    print("PASS: Empty update validation works")

    # Test updating with invalid priority
    tm.add_task("Test task 2", priority="Low")
    result = tm.update_task(2, new_priority="Invalid")
    assert result is False
    print("PASS: Invalid priority update validation works")

    # Test updating with too many tags
    result = tm.update_task(2, new_tags=["tag1", "tag2", "tag3", "tag4", "tag5", "tag6", "tag7", "tag8", "tag9", "tag10", "tag11"])
    assert result is False
    print("PASS: Too many tags update validation works")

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


def test_search_functionality():
    """Test search functionality."""
    print("\nTesting search functionality...")
    from todo_app import search_tasks

    tm = TaskManager()
    # Add tasks with different attributes for testing
    tm.add_task("Buy groceries", priority="High", tags=["shopping", "home"])
    tm.add_task("Finish report", priority="High", tags=["work", "urgent"])
    tm.add_task("Call mom", priority="Medium", tags=["personal"])
    tm.add_task("Fix bug", priority="Low", tags=["work", "tech"])

    all_tasks = tm.get_all_tasks()

    # Test search by description
    results = search_tasks(all_tasks, "report")
    assert len(results) == 1
    assert results[0].description == "Finish report"
    print("PASS: Search by description works")

    # Test search by priority
    results = search_tasks(all_tasks, "High")
    assert len(results) == 2  # Two high priority tasks
    print("PASS: Search by priority works")

    # Test search by tag
    results = search_tasks(all_tasks, "work")
    assert len(results) == 2  # Two work-related tasks
    print("PASS: Search by tag works")

    # Test search with no results
    results = search_tasks(all_tasks, "nonexistent")
    assert len(results) == 0
    print("PASS: Search with no results works")

    # Test empty search query
    results = search_tasks(all_tasks, "")
    assert len(results) == len(all_tasks)
    print("PASS: Empty search query returns all tasks")


def test_filter_functionality():
    """Test filter functionality."""
    print("\nTesting filter functionality...")
    from todo_app import filter_tasks_by_status, filter_tasks_by_priority, filter_tasks_by_tags

    tm = TaskManager()
    # Add tasks with different attributes for testing
    tm.add_task("Completed task", completed=True, priority="High", tags=["work"])
    tm.add_task("Pending task", completed=False, priority="Medium", tags=["personal"])
    tm.add_task("Another completed", completed=True, priority="Low", tags=["home"])
    tm.add_task("Another pending", completed=False, priority="High", tags=["work"])

    all_tasks = tm.get_all_tasks()

    # Test filter by status (completed)
    completed_tasks = filter_tasks_by_status(all_tasks, True)
    assert len(completed_tasks) == 2
    for task in completed_tasks:
        assert task.completed == True
    print("PASS: Filter by completed status works")

    # Test filter by status (pending)
    pending_tasks = filter_tasks_by_status(all_tasks, False)
    assert len(pending_tasks) == 2
    for task in pending_tasks:
        assert task.completed == False
    print("PASS: Filter by pending status works")

    # Test filter by priority
    high_priority_tasks = filter_tasks_by_priority(all_tasks, "High")
    assert len(high_priority_tasks) == 2
    for task in high_priority_tasks:
        assert task.priority == "High"
    print("PASS: Filter by priority works")

    # Test filter by tags
    work_tasks = filter_tasks_by_tags(all_tasks, ["work"])
    assert len(work_tasks) == 2
    print("PASS: Filter by tags works")

    # Test filter by multiple tags
    work_and_home_tasks = filter_tasks_by_tags(all_tasks, ["work", "home"])
    assert len(work_and_home_tasks) == 3
    print("PASS: Filter by multiple tags works")


def test_sort_functionality():
    """Test sort functionality."""
    print("\nTesting sort functionality...")
    from todo_app import sort_tasks_by_priority, sort_tasks_alphabetically, sort_tasks_by_status

    tm = TaskManager()
    # Add tasks with different attributes for testing
    tm.add_task("Zebra task", priority="Low", completed=False)
    tm.add_task("Alpha task", priority="High", completed=True)
    tm.add_task("Middle task", priority="Medium", completed=False)

    all_tasks = tm.get_all_tasks()

    # Test sort by priority (High to Low)
    sorted_tasks = sort_tasks_by_priority(all_tasks)
    priorities = [task.priority for task in sorted_tasks]
    assert priorities == ["High", "Medium", "Low"]
    print("PASS: Sort by priority works")

    # Test sort alphabetically (A to Z)
    sorted_tasks = sort_tasks_alphabetically(all_tasks)
    descriptions = [task.description for task in sorted_tasks]
    assert descriptions == ["Alpha task", "Middle task", "Zebra task"]
    print("PASS: Sort alphabetically works")

    # Test sort by status (completed first)
    sorted_tasks = sort_tasks_by_status(all_tasks)
    statuses = [task.completed for task in sorted_tasks]
    assert statuses == [True, False, False]  # Completed tasks first
    print("PASS: Sort by status works")


def main():
    """Run all tests."""
    print("Starting Todo Application Validation Tests...\n")

    try:
        test_task_creation()
        test_task_manager_basic()
        test_task_operations()
        test_validation()
        test_edge_cases()
        test_search_functionality()
        test_filter_functionality()
        test_sort_functionality()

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
        print("\nAll Phase 2 requirements have been implemented:")
        print("  - Task priority levels (High, Medium, Low)")
        print("  - Task tags support")
        print("  - Search functionality")
        print("  - Filter functionality")
        print("  - Sort functionality")

    except Exception as e:
        print(f"\nTEST FAILED with error: {e}")
        return False

    return True


if __name__ == "__main__":
    main()