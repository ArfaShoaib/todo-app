# Quickstart Guide: Phase I Todo Application

## Running the Application

1. Ensure Python 3.8+ is installed on your system
2. Navigate to the project directory
3. Run the application: `python todo_app.py`
4. Follow the on-screen menu prompts

## Basic Usage

1. **Add Task**: Select option 1 and enter your task description
2. **View Tasks**: Select option 2 to see all tasks with their status
3. **Update Task**: Select option 3 and provide the task ID and new description
4. **Delete Task**: Select option 4 and provide the task ID
5. **Mark Complete/Incomplete**: Select option 5, choose the action, and provide the task ID
6. **Exit**: Select option 6 to quit the application

## Example Workflow

```
Welcome to the Todo App!
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit

Enter your choice: 1
Enter task description: Buy groceries
Task added successfully with ID: 1

Enter your choice: 2
ID: 1 | Description: Buy groceries | Status: Incomplete

Enter your choice: 5
1. Mark Complete
2. Mark Incomplete
Enter your choice: 1
Enter task ID: 1
Task marked as complete
```