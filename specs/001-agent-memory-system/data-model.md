# Data Model

## Persistent Storage (`User.md`)
- **Format**: Markdown file storing extracted user traits and facts.
- **Responsibilities**: Maintain cross-session memory independent of thread ID.
- **Key Attributes**: 
  - Tên (Name)
  - Nơi ở (Location)
  - Nghề nghiệp (Profession)
  - Sở thích (Preferences)

## Memory Store
- **ShortTermMemory**: A list of recent `Message` objects within the active thread.
- **CompactMemory**: A generated string summarizing older conversational context.
- **Compaction Logic**: Triggered automatically when estimated prompt tokens exceed `COMPACT_THRESHOLD`. Oldest messages are summarized and replaced by a single compact memory block, keeping only the most recent `K` messages intact.
