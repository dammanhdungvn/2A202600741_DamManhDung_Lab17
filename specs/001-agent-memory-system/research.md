# Phase 0: Research & Technical Decisions

## Technology Choices

1. **Programming Language**
   - **Decision**: Python 3.11+
   - **Rationale**: Standard requirement for the lab. Provides excellent ecosystem for AI.
   - **Alternatives**: None (required by lab).

2. **Package & Environment Management**
   - **Decision**: `uv venv`
   - **Rationale**: Explicitly required by the project constitution for fast and isolated environment management.
   - **Alternatives**: `venv` + `pip` (rejected per constitution).

3. **Agent & LLM Framework**
   - **Decision**: LangChain and LangGraph
   - **Rationale**: Required by the lab setup and standard in modern agent orchestration.

4. **Model Integration**
   - **Decision**: Qwen API via OpenAI SDK
   - **Rationale**: Explicit requirement. Dashscope provides OpenAI-compatible endpoints allowing seamless usage of `OpenAI()` client.

5. **Testing Framework**
   - **Decision**: `pytest`
   - **Rationale**: Clean, powerful, and standard Python testing framework. Align with TDD requirements.
