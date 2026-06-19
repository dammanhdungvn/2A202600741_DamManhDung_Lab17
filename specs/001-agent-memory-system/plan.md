# Implementation Plan: AI Agent Memory System

**Branch**: `001-agent-memory-system` | **Date**: 2026-06-19 | **Spec**: [spec.md](../spec.md)

**Input**: Feature specification from `specs/001-agent-memory-system/spec.md`

## Summary

Implement a two-tier AI agent system (Baseline vs Advanced) using Qwen API to demonstrate the tradeoffs between short-term memory, persistent file-based memory (`User.md`), and automated context compaction. The system will strictly follow TDD and a feature-based directory structure.

## Technical Context

**Language/Version**: Python 3.11+

**Primary Dependencies**: `langchain`, `langgraph`, `langchain-openai`, `python-dotenv`, `tabulate`

**Storage**: Local file system (`User.md`) for persistent memory profiles

**Testing**: `pytest` (Strict TDD mandatory)

**Target Platform**: CLI / Local Python execution

**Project Type**: AI Library / Benchmark Suite

**Performance Goals**: Fast prompt building, < 5s latency for Qwen API calls

**Constraints**: Qwen Dashscope compatible mode via OpenAI SDK. Must track accurate token counts.

**Scale/Scope**: Manage extremely long conversation contexts via compaction to avoid token limits.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Feature-based architecture**: Pass. The implementation will utilize `src/config/`, `src/memory/`, `src/agents/baseline/`, `src/agents/advanced/`, `src/benchmark/`.
- **TDD (Test-Driven Development)**: Pass. Unit tests are planned via `test_agents.py` and will be written before implementation.
- **Provider Independent**: Pass. Uses abstract interfaces with OpenAI SDK pointing to Dashscope.
- **Package Management**: Pass. `uv venv` will be strictly enforced.

## Project Structure

### Documentation (this feature)

```text
specs/001-agent-memory-system/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output (pending)
```

### Source Code (repository root)

```text
src/
├── config/
│   ├── __init__.py
│   └── config.py
├── memory/
│   ├── __init__.py
│   ├── memory_store.py
│   └── profile_store.py
├── agents/
│   ├── __init__.py
│   ├── baseline/
│   │   ├── __init__.py
│   │   └── agent_baseline.py
│   └── advanced/
│   │   ├── __init__.py
│   │   └── agent_advanced.py
├── benchmark/
│   ├── __init__.py
│   └── benchmark.py
└── test_agents.py
```

**Structure Decision**: The source code follows a strictly feature-based approach (Rule #2 of Constitution) separating configuration, memory logic, distinct agents, and benchmarking into their own dedicated subdirectories.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | N/A | N/A |
