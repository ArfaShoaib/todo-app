# Data Model: Phase I Todo Application

## Task Entity

**Fields:**
- `id`: Integer - Unique identifier for the task, auto-incremented
- `description`: String - Text description of what needs to be done
- `completed`: Boolean - Status indicating whether the task is complete (true) or incomplete (false)

**Validation Rules:**
- `id` must be unique within the application session
- `description` must not be empty or null
- `completed` defaults to `False` when a task is created

**State Transitions:**
- When created: `completed` = `False`
- When marked complete: `completed` = `True`
- When marked incomplete: `completed` = `False`

## Task Collection

**Structure:**
- In-memory list of Task entities
- Maintained during application session only
- Not persisted beyond runtime

**Operations:**
- Add: Append new Task to the list
- Read: Retrieve Task by ID
- Update: Modify Task description or completion status
- Delete: Remove Task from the list by ID