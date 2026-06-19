# Interface Contracts

## LabConfig
Defines the unified configuration for the runtime environment, parsed from `.env`.
- `model_name`: string (e.g., `QWEN_MODEL_NAME1`)
- `base_url`: string
- `compact_threshold`: int
- `messages_to_keep`: int

## BaseAgent (Interface)
- `reply(message: str) -> str`: Main entry point for chatting.
- `token_usage() -> dict`: Returns prompt and completion tokens.
- `prompt_token_usage() -> int`: Returns current prompt token load.

## UserProfileStore
- `path_for() -> Path`: Resolves the path to `User.md`.
- `read_text() -> str`: Reads the profile.
- `write_text(content: str)`: Overwrites the profile.
- `edit_text(content: str)`: Mutates the profile.
- `file_size() -> int`: Returns the byte size of the profile for tracking memory growth.

## CompactMemoryManager
- `summarize(messages: List[Message]) -> str`: Calls the LLM to summarize older messages.
- `get_compaction_count() -> int`: Returns the number of times compaction was triggered.
