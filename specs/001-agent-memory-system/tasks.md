---
description: "Task list for AI Agent Memory System implementation"
---

# Tasks: AI Agent Memory System

**Input**: Design documents from `specs/001-agent-memory-system/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/agent-interfaces.md

**Tests**: Tests are MANDATORY as per the project constitution (TDD required).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- `src/` at repository root
- `tests/` at repository root (we use `src/test_agents.py`)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize `uv venv` and install dependencies
- [x] T002 [P] Create base file structure (`src/config/`, `src/memory/`, `src/agents/`)
- [x] T003 [P] Load configuration from `.env` in `src/config/config.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Define `BaseAgent` and data structures in `src/memory/__init__.py`
- [x] T005 [P] Setup initial TDD framework in `src/test_agents.py`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Cross-Session Fact Recall (Priority: P1) 🎯 MVP

**Goal**: Implement Baseline Agent (short-term only) and Advanced Agent (`User.md` persistence).

**Independent Test**: Provide fact in Thread A, verify Advanced recalls in Thread B while Baseline fails.

### Tests for User Story 1 (MANDATORY TDD) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T006 [P] [US1] Write test for `User.md` read/write/edit operations in `src/test_agents.py`
- [x] T007 [P] [US1] Write test for Cross-Session recall (Baseline fails, Advanced passes) in `src/test_agents.py`

### Implementation for User Story 1

- [x] T008 [P] [US1] Implement `UserProfileStore` in `src/memory/profile_store.py`
- [x] T009 [P] [US1] Implement `BaselineAgent` in `src/agents/baseline/agent_baseline.py`
- [x] T010 [US1] Implement `AdvancedAgent` profile logic in `src/agents/advanced/agent_advanced.py` (depends on T008)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. MVP is achieved.

---

## Phase 4: User Story 2 - Context Management in Long Conversations (Priority: P1)

**Goal**: Trigger summarization for Advanced Agent to save prompt tokens on long conversations.

**Independent Test**: Measure prompt tokens over a long loop, ensuring Advanced is bounded.

### Tests for User Story 2 (MANDATORY TDD) ⚠️

- [x] T011 [P] [US2] Write test verifying compaction trigger thresholds in `src/test_agents.py`
- [x] T012 [P] [US2] Write test asserting prompt load reduction vs Baseline in `src/test_agents.py`

### Implementation for User Story 2

- [x] T013 [P] [US2] Implement `CompactMemoryManager` in `src/memory/memory_store.py`
- [x] T014 [US2] Update `AdvancedAgent` to integrate compaction logic in `src/agents/advanced/agent_advanced.py`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently.

---

## Phase 5: User Story 3 - Provider-Agnostic LLM Integration (Priority: P2)

**Goal**: Integrate Qwen via OpenAI SDK dynamically from config.

**Independent Test**: Validate Dashscope endpoint hits successfully with citations.

### Tests for User Story 3 (MANDATORY TDD) ⚠️

- [x] T015 [P] [US3] Write mock integration test for LLM Dashscope adapter in `src/test_agents.py`

### Implementation for User Story 3

- [x] T016 [P] [US3] Implement dynamic client instantiation in `src/config/config.py`
- [x] T017 [US3] Connect LangChain/LangGraph pipelines to Qwen models in agents.

**Checkpoint**: All user stories should now be independently functional.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T018 Implement Standard & Stress Benchmark suite in `src/benchmark/benchmark.py`
- [x] T019 Run full benchmark and ensure all 6 metrics (Tokens, Recall, Compactions, etc.) correctly display.
- [x] T020 Run quickstart.md validation to ensure everything works flawlessly.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel.
- Test implementations `T006` and `T007` can be written in parallel.
- `BaselineAgent` and `UserProfileStore` can be coded in parallel since they don't depend on each other.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently (`pytest`).
5. Proceed to compaction and benchmark.
