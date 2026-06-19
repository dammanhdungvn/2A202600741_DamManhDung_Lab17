# Feature Specification: AI Agent Memory System

**Feature Branch**: `001-agent-memory-system`

**Created**: 2026-06-19

**Status**: Draft

**Input**: User description: "Bạn hãy đọc yêu cầu của lab dưới đây @[README.md] @[Guide.md] @[Rubric.md] . Đây chính là đặc tả yêu cầu của Lab. Từ đó mô tả tính năng cần xây dựng. Lưu ý tôi sử dụng model qwen đọc file @.env trong đây chứa các nội thông tin quan trọng tôi có để name 2 model 1 và 2 (nếu cần thêm model thì hãy nói tôi sẽ bổ sung) và file @qwen-api.md cách call api-key model."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Cross-Session Fact Recall (Priority: P1)

Users want the AI to remember important personal facts across different days or chat threads so they don't have to repeat themselves.

**Why this priority**: Persistent memory is the primary differentiator of an advanced memory system.

**Independent Test**: Can be fully tested by providing a fact in Thread 1, and asking about it in Thread 2.

**Acceptance Scenarios**:

1. **Given** a Baseline Agent, **When** the user provides a fact in Thread A and asks about it in Thread B, **Then** the agent fails to recall it.
2. **Given** an Advanced Agent, **When** the user provides a fact in Thread A and asks about it in Thread B, **Then** the agent successfully recalls it by reading `User.md`.

---

### User Story 2 - Context Management in Long Conversations (Priority: P1)

Users want to have extended conversations without the AI running out of context window limits or costing excessively high token fees.

**Why this priority**: Cost optimization and context limits are fundamental engineering constraints for production AI.

**Independent Test**: Can be tested by running a continuous loop of messages and monitoring token usage rates.

**Acceptance Scenarios**:

1. **Given** an Advanced Agent in a long conversation, **When** the context length exceeds the defined threshold, **Then** the agent summarizes older messages into a compact memory block.
2. **Given** the same long conversation, **When** comparing the prompt token usage of the Baseline and Advanced agents, **Then** the Advanced agent shows significantly fewer prompt tokens processed in later turns.

---

### User Story 3 - Provider-Agnostic LLM Integration (Priority: P2)

Developers want to easily switch between AI models, specifically integrating Qwen via OpenAI SDK, without changing the core memory architecture logic.

**Why this priority**: Avoids vendor lock-in and allows utilizing the best models like Qwen based on `.env` configuration.

**Independent Test**: Can be tested by invoking the completion function using Qwen models.

**Acceptance Scenarios**:

1. **Given** a configured `.env` file with `QWEN_MODEL_NAME1`, **When** the agent generates a response, **Then** it successfully authenticates and routes the request to the Qwen Dashscope API using the OpenAI SDK.
2. **Given** retrieved context, **When** the agent generates an answer, **Then** the answer includes source citations as required by Qwen RAG guidelines.

### Edge Cases

- What happens when a user provides conflicting facts (e.g., changes their location from "Hà Nội" to "TP.HCM")?
- How does the system handle the first message of a brand new user where no `User.md` exists?
- What happens if the Dashscope Qwen API is unreachable or rate limits the request?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a `Baseline Agent` that retains memory exclusively within the active conversational thread.
- **FR-002**: System MUST provide an `Advanced Agent` that integrates three layers of memory: short-term (active thread), persistent (`User.md`), and compact (summarized history).
- **FR-003**: System MUST extract specific user attributes (name, location, preferences) and persist them in `User.md`.
- **FR-004**: System MUST perform memory compaction automatically when a conversation exceeds a predefined token/message threshold.
- **FR-005**: System MUST benchmark both agents against a standardized dataset and track: `Agent tokens only`, `Prompt tokens processed`, `Cross-session recall`, `Response quality`, `Memory growth (bytes)`, and `Compactions`.
- **FR-006**: System MUST authenticate and communicate with Qwen models (`QWEN_MODEL_NAME1`, `QWEN_MODEL_NAME2`) using the OpenAI SDK, reading configuration securely from `.env`.
- **FR-007**: System MUST provide citations `[Source, Year]` when generating RAG-based answers through the Qwen integration.

### Key Entities

- **Persistent Profile**: The `User.md` file representation that stores enduring user traits and facts.
- **Memory Store**: The abstraction layer managing short-term thread history and compact summaries.
- **Benchmark Suite**: The standardized testing harness that measures and compares agent performances.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Advanced Agent achieves 100% Cross-session recall on benchmark datasets where Baseline Agent achieves 0%.
- **SC-002**: On Long-Context Stress Benchmarks, Advanced Agent's `Prompt tokens processed` is at least 30% lower than Baseline Agent's by the end of the conversation.
- **SC-003**: The system successfully executes standard benchmarks producing a comprehensive matrix containing all 6 required benchmark metrics.
- **SC-004**: API calls to Qwen successfully complete in under 5 seconds on average without hardcoded credentials in the source code.

## Assumptions

- Users provide clear, extractable facts during benchmark conversations.
- The Qwen model is capable of identifying and extracting facts for the persistent memory system accurately.
- File system permissions allow dynamic reading, writing, and editing of `User.md` during execution.
