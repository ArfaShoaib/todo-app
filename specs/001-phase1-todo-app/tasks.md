---
description: "Task list for Phase I Todo Application implementation"
---

# Tasks: Phase I Todo Application

**Input**: Design documents from `/specs/001-phase1-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `todo_app.py` at repository root, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create single-file Python console application todo_app.py
- [x] T002 Create tests directory structure per implementation plan

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T003 Define Task class and data model in todo_app.py (ref: data-model.md, spec.md FR-001, FR-002, FR-006)
- [x] T004 Implement in-memory task storage using list/dict in todo_app.py (ref: plan.md, data-model.md)
- [x] T005 Create TaskManager class to handle all task operations in todo_app.py (ref: plan.md, data-model.md)
- [x] T006 Implement CLI menu structure and main application loop in todo_app.py (ref: plan.md, spec.md FR-010)
- [x] T007 Implement input validation and error handling framework in todo_app.py (ref: spec.md FR-007, FR-008)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list with a description

**Independent Test**: The application can be fully tested by adding multiple tasks and verifying they appear in the system, delivering the core value of a todo list (ref: spec.md US1).

### Implementation for User Story 1

- [x] T008 [US1] Implement add_task method in TaskManager class (ref: spec.md US1, FR-001, data-model.md)
- [x] T009 [US1] Implement CLI interface for adding tasks in todo_app.py (ref: spec.md US1, FR-010, plan.md)
- [x] T010 [US1] Add validation for empty task descriptions (ref: spec.md US1, FR-008, acceptance scenario 2)
- [x] T011 [US1] Ensure unique ID assignment for each new task (ref: spec.md US1, FR-006, data-model.md)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Enable users to view their list of tasks with ID, description, and completion status

**Independent Test**: The application can be fully tested by viewing the task list after adding tasks, delivering visibility into the todo items (ref: spec.md US2).

### Implementation for User Story 2

- [x] T012 [US2] Implement get_all_tasks method in TaskManager class (ref: spec.md US2, FR-002, data-model.md)
- [x] T013 [US2] Implement CLI interface for viewing task list in todo_app.py (ref: spec.md US2, FR-010, plan.md)
- [x] T014 [US2] Format task display with ID, description, and completion status (ref: spec.md US2, FR-002, acceptance scenario 1)
- [x] T015 [US2] Handle empty task list case with appropriate message (ref: spec.md US2, acceptance scenario 2)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete / Incomplete (Priority: P2)

**Goal**: Enable users to mark tasks as complete or incomplete to track progress

**Independent Test**: The application can be fully tested by adding tasks and changing their completion status, delivering the core value of task management (ref: spec.md US3).

### Implementation for User Story 3

- [x] T016 [US3] Implement mark_task_complete method in TaskManager class (ref: spec.md US3, FR-005, data-model.md)
- [x] T017 [US3] Implement mark_task_incomplete method in TaskManager class (ref: spec.md US3, FR-005, data-model.md)
- [x] T018 [US3] Implement CLI interface for marking tasks in todo_app.py (ref: spec.md US3, FR-010, plan.md)
- [x] T019 [US3] Add validation for invalid task IDs (ref: spec.md US3, FR-007, acceptance scenario 3)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: Enable users to update the description of their tasks

**Independent Test**: The application can be fully tested by adding tasks and updating their descriptions, delivering the value of task modification (ref: spec.md US4).

### Implementation for User Story 4

- [x] T020 [US4] Implement update_task method in TaskManager class (ref: spec.md US4, FR-003, data-model.md)
- [x] T021 [US4] Implement CLI interface for updating tasks in todo_app.py (ref: spec.md US4, FR-010, plan.md)
- [x] T022 [US4] Add validation for invalid task IDs (ref: spec.md US4, FR-007, acceptance scenario 2)
- [x] T023 [US4] Add validation for empty task descriptions (ref: spec.md US4, FR-008)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Enable users to delete tasks from their list

**Independent Test**: The application can be fully tested by adding tasks and deleting them, delivering the value of task management (ref: spec.md US5).

### Implementation for User Story 5

- [x] T024 [US5] Implement delete_task method in TaskManager class (ref: spec.md US5, FR-004, data-model.md)
- [x] T025 [US5] Implement CLI interface for deleting tasks in todo_app.py (ref: spec.md US5, FR-010, plan.md)
- [x] T026 [US5] Add validation for invalid task IDs (ref: spec.md US5, FR-007, acceptance scenario 2)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T027 [P] Add comprehensive error handling for all user inputs (ref: spec.md edge cases, FR-007, FR-008)
- [x] T028 [P] Implement application startup and exit flow in main function (ref: plan.md)
- [x] T029 [P] Add input validation for numeric IDs (ref: spec.md edge cases)
- [x] T030 [P] Handle edge cases like very long task descriptions (ref: spec.md edge cases)
- [x] T031 [P] Add clear user prompts and instructions throughout the CLI (ref: plan.md, quickstart.md)
- [x] T032 Run quickstart.md validation to ensure all features work as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all components for User Story 1:
Task: "Implement add_task method in TaskManager class"
Task: "Implement CLI interface for adding tasks in todo_app.py"
Task: "Add validation for empty task descriptions"
Task: "Ensure unique ID assignment for each new task"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence