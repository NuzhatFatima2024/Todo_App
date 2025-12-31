---

description: "Task list for Todo CLI App implementation"
---

# Tasks: Todo CLI App

**Input**: Design documents from `/specs/001-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan
- [X] T002 Initialize Python project with UV dependencies
- [X] T003 [P] Configure linting and formatting tools

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T004 Create Task data model in src/models/task.py
- [X] T005 [P] Implement TodoService in src/services/todo_service.py
- [X] T006 Create CLI argument parser in src/cli/main.py
- [X] T007 Create utility functions in src/lib/utils.py
- [X] T008 Configure error handling infrastructure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list via the command line interface with required title and optional description

**Independent Test**: Can be fully tested by running the add task command with a title and optional description, and verifying that a new task with a unique ID and incomplete status is created in memory.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T009 [P] [US1] Unit test for Task model in tests/unit/test_task.py
- [X] T010 [P] [US1] Contract test for add task functionality in tests/contract/test_add_task.py

### Implementation for User Story 1

- [X] T011 [P] [US1] Create Task model in src/models/task.py (depends on T004)
- [X] T012 [US1] Implement add_task method in TodoService in src/services/todo_service.py (depends on T011, T005)
- [X] T013 [US1] Implement add command in CLI interface in src/cli/main.py (depends on T006, T012)
- [X] T014 [US1] Add validation for task title length in src/lib/utils.py (depends on T007)
- [X] T015 [US1] Add error handling for missing title in src/services/todo_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Tasks (Priority: P1)

**Goal**: Enable users to see all their tasks in the todo list with their ID, title, description, and completion status

**Independent Test**: Can be fully tested by adding tasks and then running the view tasks command, verifying that all tasks are displayed with their ID, title, description, and status.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T016 [P] [US2] Contract test for view tasks functionality in tests/contract/test_view_tasks.py
- [X] T017 [P] [US2] Unit test for list_tasks method in tests/unit/test_todo_service.py

### Implementation for User Story 2

- [X] T018 [P] [US2] Implement list_tasks method in TodoService in src/services/todo_service.py (depends on T005)
- [X] T019 [US2] Implement list command in CLI interface in src/cli/main.py (depends on T006, T018)
- [X] T020 [US2] Add formatting for task display in src/lib/utils.py (depends on T007)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete / Incomplete (Priority: P2)

**Goal**: Enable users to update the status of a task to mark it as complete or incomplete by providing the task ID

**Independent Test**: Can be fully tested by running the mark complete command with a task ID and verifying that the task's status is updated accordingly.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T021 [P] [US3] Contract test for mark complete functionality in tests/contract/test_mark_complete.py
- [X] T022 [P] [US3] Contract test for mark incomplete functionality in tests/contract/test_mark_incomplete.py

### Implementation for User Story 3

- [X] T023 [P] [US3] Implement mark_complete method in TodoService in src/services/todo_service.py (depends on T005)
- [X] T024 [P] [US3] Implement mark_incomplete method in TodoService in src/services/todo_service.py (depends on T023)
- [X] T025 [US3] Implement complete command in CLI interface in src/cli/main.py (depends on T006, T023)
- [X] T026 [US3] Implement incomplete command in CLI interface in src/cli/main.py (depends on T006, T024)
- [X] T027 [US3] Add error handling for non-existent task IDs in src/services/todo_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update Task (Priority: P3)

**Goal**: Enable users to modify the title and/or description of an existing task by providing the task ID and new title/description

**Independent Test**: Can be fully tested by running the update task command with a task ID and new title/description, verifying that the task is updated in memory.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T028 [P] [US4] Contract test for update task functionality in tests/contract/test_update_task.py
- [X] T029 [P] [US4] Unit test for update_task method in tests/unit/test_todo_service.py

### Implementation for User Story 4

- [X] T030 [P] [US4] Implement update_task method in TodoService in src/services/todo_service.py (depends on T005)
- [X] T031 [US4] Implement update command in CLI interface in src/cli/main.py (depends on T006, T030)
- [X] T032 [US4] Add validation for updated title length in src/lib/utils.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Enable users to remove a task from their todo list by providing the task ID

**Independent Test**: Can be fully tested by running the delete task command with a task ID and verifying that the task is removed from memory.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [X] T033 [P] [US5] Contract test for delete task functionality in tests/contract/test_delete_task.py
- [X] T034 [P] [US5] Unit test for delete_task method in tests/unit/test_todo_service.py

### Implementation for User Story 5

- [X] T035 [P] [US5] Implement delete_task method in TodoService in src/services/todo_service.py (depends on T005)
- [X] T036 [US5] Implement delete command in CLI interface in src/cli/main.py (depends on T006, T035)
- [X] T037 [US5] Add error handling for non-existent task IDs in delete functionality in src/services/todo_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T038 [P] Documentation updates in docs/
- [X] T039 Code cleanup and refactoring
- [X] T040 Performance optimization for large task lists
- [X] T041 [P] Additional unit tests (if requested) in tests/unit/
- [X] T042 Security hardening
- [X] T043 Run quickstart.md validation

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for add task functionality in tests/contract/test_add_task.py"
Task: "Unit test for Task model in tests/unit/test_task.py"

# Launch all models for User Story 1 together:
Task: "Create Task model in src/models/task.py"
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

## Constitution Compliance

- Agentic Development Workflow: Tasks will be implemented by AI agents following the workflow: /sp.constitution → /sp.spec → /sp.plan → /sp.tasks → Implementation
- Technical Standards: Implementation will use Python 3.13+, UV for environment management, CLI interface
- Constraints: No manual code writing, no persistence to files/databases, no web/GUI frameworks
- Spec-driven development is mandatory: All tasks must be based on the specification in spec.md

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence