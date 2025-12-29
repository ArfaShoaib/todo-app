# Phase I Todo Application

This is the implementation of Phase I of the Evolution of Todo project. It's a single-file Python console application that provides in-memory task management functionality.

## Features

- Add new tasks with descriptions
- View all tasks with their completion status
- Update task descriptions
- Delete tasks
- Mark tasks as complete/incomplete
- Input validation and error handling
- Menu-driven interface

## Requirements

- Python 3.8 or higher

## How to Run

```bash
python todo_app.py
```

## Architecture

The application follows a clean architecture pattern with:

- `Task` class: Represents individual todo items
- `TaskManager` class: Handles all task operations
- CLI functions: Handle user interface and input processing
- Main application loop: Coordinates the entire application flow

## Implementation Details

- All data is stored in-memory only (no persistence beyond runtime)
- Tasks are assigned unique IDs using an auto-increment mechanism
- Comprehensive input validation and error handling
- Menu-driven interface with clear user prompts
- All functionality follows the Phase I specification exactly