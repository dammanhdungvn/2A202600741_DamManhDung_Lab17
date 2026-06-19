# Research: Multi-Provider LLM Integration

## Decision 1: Gemini Provider Instantiation Strategy
- **Context**: The `.env` provides `GEMINI_API_KEY` and `GEMINI_MODEL_NAME`. We need to integrate Gemini seamlessly into the existing LangChain agent flow. The file `gemini-api.md` mentions a LiteLLM proxy approach.
- **Decision**: We will install and use `langchain-google-genai` to natively support `ChatGoogleGenerativeAI`, OR rely on Google's new official OpenAI-compatible endpoint via `ChatOpenAI`. To ensure maximum stability and idiomatic LangChain usage, we will use `langchain-google-genai`.
- **Rationale**: Using the official LangChain package for Google GenAI ensures native support for Gemini features (like large context windows and specific token counting mechanics) without relying on intermediate proxies that might complicate setup for the user.

## Decision 2: Fail Fast Configuration Validation
- **Context**: The spec requires the system to halt immediately if an unsupported provider or invalid configuration is detected.
- **Decision**: The `LabConfig` class will validate the `USE_PROVIDER` variable during its `__init__`. If it is `qwen`, it checks for `QWEN_API_KEY`. If `gemini`, it checks for `GEMINI_API_KEY`. If validation fails, it raises a `ValueError` immediately, stopping the application.
- **Rationale**: Validating at instantiation prevents the application from booting up in an invalid state and crashing randomly deep inside an agent's execution flow.
