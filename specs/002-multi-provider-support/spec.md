# Feature Specification: Multi-Provider LLM Support

## 1. Feature Description
This feature introduces multi-provider support for the AI Agent Memory System. The goal is to allow seamless switching between different LLM providers (e.g., from Qwen to Gemini, or from OpenAI to Qwen) by changing a single environment variable (`USE_PROVIDER`). This eliminates the need to hardcode models or API keys in the agent logic.

## 2. Target Audience
- System Administrators and Operators who deploy the AI Agent Memory System.
- Developers extending the system to support additional LLMs in the future.

## 3. User Scenarios & Testing
- **Scenario 1: Switching to Gemini**
  - Developer updates `.env` with `USE_PROVIDER=gemini` and populates `GEMINI_API_KEY` and `GEMINI_MODEL_NAME`.
  - The system automatically initializes the LangChain Chat adapter for Gemini.
  - Baseline and Advanced agents execute their conversational and compaction flows without any code changes.
- **Scenario 2: Fallback/Default Behavior**
  - If `USE_PROVIDER` is set to an unsupported value, the system throws a clear startup error.

## 4. Functional Requirements
- **FR-001 (Configurable Provider)**: The system MUST read the `USE_PROVIDER` variable from the environment.
- **FR-002 (Dynamic Client Instantiation)**: The `config.py` module MUST return an appropriate LangChain `ChatModel` instance based on `USE_PROVIDER` (e.g., loading `langchain-google-genai` or using the OpenAI SDK proxy configuration).
- **FR-003 (Provider Isolation)**: The core Agent logic (`agent_baseline.py`, `agent_advanced.py`) MUST NOT contain provider-specific logic. They must rely solely on the interface provided by `config.get_llm()`.

## 5. Non-Functional Requirements
- **NFR-001 (Maintainability)**: Adding a third provider in the future should require modifying only the config factory, with zero changes to agent logic.

## 6. Success Criteria
- **SC-001**: Running `benchmark.py` with `USE_PROVIDER=gemini` successfully executes all tests using the Gemini model.
- **SC-002**: Running `benchmark.py` with `USE_PROVIDER=qwen` successfully executes all tests using the Qwen model.
- **SC-003**: 100% of existing Unit Tests pass regardless of the chosen (valid) provider.

## 7. Assumptions & Constraints
- It is assumed that the Gemini provider can be integrated either via `langchain-google-genai` or an OpenAI-compatible proxy interface as described in `gemini-api.md`.
