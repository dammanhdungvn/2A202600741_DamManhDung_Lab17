# Tasks: Multi-Provider Integration

**Input**: Design documents from `/specs/003-provider-integration/`

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, quickstart.md

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Install `langchain-google-genai` to support native Gemini initialization in the environment (e.g., via `uv pip install langchain-google-genai`).

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented
*(No blocking foundational prerequisites for this feature besides Phase 1)*

---

## Phase 3: User Story 1 - Testing Provider Connections (Priority: P1) 🎯 MVP

**Goal**: Ensure system includes robust unit tests to verify successful network and authentication connections to the configured provider before modifying core logic.

**Independent Test**: The `pytest` command runs and correctly asserts the behavior of connection tests.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T002 [US1] Create connection and validation unit tests in `src/test_provider.py`. The tests should mock `USE_PROVIDER`, invoke `LabConfig()`, test LLM initialization, and verify `ValueError` is raised on invalid configurations.

---

## Phase 4: User Story 2 - Switching Providers Seamlessly (Priority: P2)

**Goal**: Update the configuration factory to vend the correct LLM (`ChatOpenAI` or `ChatGoogleGenerativeAI`) without breaking existing agents.

**Independent Test**: Running the benchmark works with both `USE_PROVIDER=qwen` and `USE_PROVIDER=gemini`.

### Implementation for User Story 2

- [x] T003 [US2] Update `LabConfig.__init__` in `src/config/config.py` to validate API keys based on the `USE_PROVIDER` environment variable and raise `ValueError` on missing configuration or unsupported provider.
- [x] T004 [US2] Update `LabConfig.get_llm()` in `src/config/config.py` to instantiate and return the correct LangChain chat model based on `USE_PROVIDER`.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T005 Run all tests using `pytest src/test_provider.py -v` to ensure connection tests pass.
- [x] T006 Run the benchmark using `python src/benchmark/benchmark.py --data data/conversations.json` to verify that the agents continue to function perfectly with the newly refactored `config.py`.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: N/A
- **User Stories (Phase 3+)**: US1 (Test) must complete before US2 (Implementation).
- **Polish (Final Phase)**: Depends on all user stories being complete.

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Setup.
- **User Story 2 (P2)**: Must start after US1 is written so that TDD (Test-Driven Development) is respected.

### Implementation Strategy

#### Incremental Delivery

1. Complete Setup (Install SDK).
2. Complete US1 (Write Tests). Tests will fail initially.
3. Complete US2 (Update Config). Tests will pass.
4. Run Polish phase to validate end-to-end functionality using the benchmark.
