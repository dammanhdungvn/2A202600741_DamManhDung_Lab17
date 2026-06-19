# Implementation Plan: Multi-Provider Integration

## 1. Technical Context

- **Tech Stack**: Python 3.11, LangChain, `python-dotenv`, `pytest`
- **Dependencies**: 
  - `langchain_openai` (already installed)
  - `langchain-google-genai` (needs to be installed for Gemini support)
- **Architecture**: Factory Pattern inside `src/config/config.py`. The `LabConfig` class acts as a central configuration manager. It reads `USE_PROVIDER` and vends the correct `ChatModel` instance via `get_llm()`.

## 2. Architecture & Design

### Configuration Factory (`src/config/config.py`)
- Read `USE_PROVIDER` (default to `qwen` if not set to maintain backward compatibility).
- In `__init__`, validate API keys based on the selected provider.
  - If `qwen`, check `QWEN_API_KEY`.
  - If `gemini`, check `GEMINI_API_KEY`.
  - Raise `ValueError` immediately if the key is missing or the provider is unknown.
- In `get_llm()`, return `ChatOpenAI` if `qwen`, or `ChatGoogleGenerativeAI` if `gemini`.

### Provider Unit Tests (`src/test_provider.py`)
- Create a dedicated unit test file to verify the active provider's connectivity.
- Test 1: Given the current `.env`, initialize the LLM via `config.get_llm()` and invoke a simple message (e.g., "Hello"). Assert that it returns a valid text response.
- Test 2: Verify `ValueError` is raised when configuring an unsupported provider (by mocking `USE_PROVIDER=invalid`).

### Agent Core Isolation
- `BaselineAgent` and `AdvancedAgent` will continue using `config.get_llm()`. They remain agnostic to the underlying LLM provider.

## 3. Constitution Check

- [x] **No Dirty Tests**: The new tests in `test_provider.py` will hit real APIs using valid keys, serving as an integration/sanity check for the API connection as requested by the user. Mock tests will be used for the Failure paths.
- [x] **One Feature Per Folder**: The spec and plan are isolated in `003-provider-integration`.
- [x] **TDD Enforcement**: The provider connection tests will be written and executed BEFORE refactoring the agents or running the benchmark.

## 4. Work Breakdown Structure

1. **Setup**: Install `langchain-google-genai`.
2. **Tests**: Create `src/test_provider.py` with connectivity tests and fail-fast validation tests.
3. **Core**: Refactor `src/config/config.py` to support `USE_PROVIDER`, load Gemini keys, and implement the factory logic in `get_llm()`.
4. **Integration**: Run the `pytest` suite and `benchmark.py` to ensure the system works seamlessly under both providers.
