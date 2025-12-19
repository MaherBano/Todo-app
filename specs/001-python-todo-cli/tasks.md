---
description: "Task list for Python Todo CLI App implementation"
---

# Tasks: Python Todo CLI App

**Input**: Design documents from `/specs/001-python-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directories: `src/todo_app/`, `tests/unit/`, `tests/integration/`
- [X] T002 Initialize `pyproject.toml` for UV and `pytest` at `pyproject.toml`
- [X] T003 [P] Create `src/__init__.py` and `src/todo_app/__init__.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create `Todo` data structure (class or dict) in `src/todo_app/todo_manager.py`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add a New Todo (Priority: P1) 🎯 MVP

**Goal**: Users can add new todo items with a description, and verify their addition.

**Independent Test**: Run `add` command, then `list` command. Verify the new todo is present and has the correct status.

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T005 [P] [US1] Write unit test for `add_todo` (valid input) in `tests/unit/test_todo_manager.py`
- [X] T006 [P] [US1] Write unit test for `add_todo` (empty description) in `tests/unit/test_todo_manager.py`
- [X] T007 [P] [US1] Write integration test for `add` command in `tests/integration/test_app.py`

### Implementation for User Story 1

- [X] T008 [US1] Implement `add_todo(description)` in `src/todo_app/todo_manager.py`
- [X] T009 [US1] Implement `add` CLI command in `src/todo_app/cli.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - List All Todos (Priority: P1)

**Goal**: Users can view all current todo items, along with their status.

**Independent Test**: Run `list` command. Verify all added todos are displayed correctly with their status.

### Tests for User Story 2

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T010 [P] [US2] Write unit test for `list_todos` (multiple todos) in `tests/unit/test_todo_manager.py`
- [X] T011 [P] [US2] Write unit test for `list_todos` (empty list) in `tests/unit/test_todo_manager.py`
- [X] T012 [P] [US2] Write integration test for `list` command in `tests/integration/test_app.py`

### Implementation for User Story 2

- [X] T013 [US2] Implement `list_todos()` in `src/todo_app/todo_manager.py`
- [X] T014 [US2] Implement `list` CLI command in `src/todo_app/cli.py`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Todo as Completed (Priority: P1)

**Goal**: Users can mark an existing todo item as completed using its identifier.

**Independent Test**: Add a todo, mark it complete, then list. Verify its status change.

### Tests for User Story 3

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T015 [P] [US3] Write unit test for `mark_todo_complete` (valid ID) in `tests/unit/test_todo_manager.py`
- [X] T016 [P] [US3] Write unit test for `mark_todo_complete` (invalid ID) in `tests/unit/test_todo_manager.py`
- [X] T017 [P] [US3] Write integration test for `complete` command in `tests/integration/test_app.py`

### Implementation for User Story 3

- [X] T018 [US3] Implement `mark_todo_complete(todo_id)` in `src/todo_app/todo_manager.py`
- [X] T019 [US3] Implement `complete` CLI command in `src/todo_app/cli.py`

**Checkpoint**: All user stories up to US3 should now be independently functional

---

## Phase 6: User Story 4 - Remove a Todo (Priority: P2)

**Goal**: Users can remove a todo item from their list using its identifier.

**Independent Test**: Add a todo, remove it, then list. Verify its absence.

### Tests for User Story 4

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T020 [P] [US4] Write unit test for `remove_todo` (valid ID) in `tests/unit/test_todo_manager.py`
- [X] T021 [P] [US4] Write unit test for `remove_todo` (invalid ID) in `tests/unit/test_todo_manager.py`
- [X] T022 [P] [US4] Write integration test for `remove` command in `tests/integration/test_app.py`

### Implementation for User Story 4

- [X] T023 [US4] Implement `remove_todo(todo_id)` in `src/todo_app/todo_manager.py`
- [X] T024 [US4] Implement `remove` CLI command in `src/todo_app/cli.py`

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T025 Refine error handling and user feedback messages across `src/todo_app/cli.py`
- [X] T026 Update `README.md` with setup, usage instructions, and feature overview
- [X] T027 Create `CLAUDE.md` with Claude Code specific instructions for the project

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 (e.g., listing added todos) but should be independently testable
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Core manager logic (`todo_manager.py`) before CLI implementation (`cli.py`)

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- Unit and integration tests for a given User Story can be written in parallel (`test_todo_manager.py`, `test_cli.py`, `test_app.py`)
- Different User Stories (e.g., US1 and US2, or US3 and US4) can be worked on in parallel by different team members once the Foundational phase is complete.

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Write unit test for add_todo (valid input) in tests/unit/test_todo_manager.py"
Task: "Write unit test for add_todo (empty description) in tests/unit/test_todo_manager.py"
Task: "Write integration test for add command in tests/integration/test_app.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 & 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Todo)
4. Complete Phase 4: User Story 2 (List Todos)
5. **STOP and VALIDATE**: Test User Stories 1 & 2 independently
6. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (Add functionality)
3. Add User Story 2 → Test independently → Deploy/Demo (Add + List functionality)
4. Add User Story 3 → Test independently → Deploy/Demo (Add + List + Complete functionality)
5. Add User Story 4 → Test independently → Deploy/Demo (Add + List + Complete + Remove functionality)
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Add Todo)
   - Developer B: User Story 2 (List Todos)
   - Developer C: User Story 3 (Complete Todo)
   - Developer D: User Story 4 (Remove Todo)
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
