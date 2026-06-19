from src.memory import BaseAgent, Message
from src.memory.profile_store import UserProfileStore
from src.config.config import config, logger

class AdvancedAgent(BaseAgent):
    def __init__(self, profile_store: UserProfileStore = None):
        self.llm = config.get_llm()
        self.messages = []
        self.profile_store = profile_store or UserProfileStore()
        self.total_prompt_tokens = 0
        self.total_completion_tokens = 0
        
    def _extract_facts(self, user_id: str, message: str):
        existing_profile = self.profile_store.read_text(user_id)
        prompt = f"""You are a memory extractor.
Existing profile for {user_id}:
{existing_profile}

User's new message: "{message}"

Extract any new facts or update conflicting facts about the user. If nothing new, return the original profile. Do NOT chat. Output ONLY the updated markdown profile."""
        
        logger.debug(f"[Advanced] Analyzing facts for {user_id}...")
        resp = self.llm.invoke([("user", prompt)])
        
        if resp.usage_metadata:
            self.total_prompt_tokens += resp.usage_metadata.get("input_tokens", 0)
            self.total_completion_tokens += resp.usage_metadata.get("output_tokens", 0)
            
        new_profile = resp.content.strip()
        
        # Strip markdown formatting if the model wrapped it in ```markdown
        if new_profile.startswith("```markdown"):
            new_profile = new_profile[11:]
        elif new_profile.startswith("```"):
            new_profile = new_profile[3:]
        if new_profile.endswith("```"):
            new_profile = new_profile[:-3]
            
        self.profile_store.write_text(user_id, new_profile.strip())

    def reply(self, user_id: str, message: str) -> str:
        logger.info(f"[bold green][Advanced][/bold green] Processing message for {user_id}...", extra={"markup": True})
        
        # 1. Update persistent memory
        self._extract_facts(user_id, message)
        
        # 2. Retrieve persistent memory
        profile = self.profile_store.read_text(user_id)
        
        # 3. Construct prompt
        sys_msg = f"You are a helpful assistant. Here is what you know about the user:\n{profile}"
        
        # Compaction logic
        estimated_prompt_tokens = sum(len(m[1]) for m in self.messages) // 4  # Very rough word-count estimate
        if estimated_prompt_tokens > config.compact_threshold and len(self.messages) > config.messages_to_keep:
            from src.memory.memory_store import CompactMemoryManager
            if not hasattr(self, 'compactor'):
                self.compactor = CompactMemoryManager()
            
            messages_to_compact = self.messages[:-config.messages_to_keep]
            summary = self.compactor.summarize(messages_to_compact)
            
            self.messages = [("system", f"Previous context summary: {summary}")] + self.messages[-config.messages_to_keep:]
            logger.info(f"[bold yellow][Advanced][/bold yellow] Compacted memory. Retaining last {config.messages_to_keep} messages.", extra={"markup": True})
            
        context = [("system", sys_msg)] + self.messages + [("user", message)]
        
        resp = self.llm.invoke(context)
        
        if resp.usage_metadata:
            self.total_prompt_tokens += resp.usage_metadata.get("input_tokens", 0)
            self.total_completion_tokens += resp.usage_metadata.get("output_tokens", 0)
            
        reply_content = resp.content
        self.messages.append(("user", message))
        self.messages.append(("assistant", reply_content))
        logger.info(f"[bold green][Advanced][/bold green] Replied to {user_id}.", extra={"markup": True})
        return reply_content
        
    def get_token_usage(self):
        return {
            "prompt_tokens": self.total_prompt_tokens,
            "completion_tokens": self.total_completion_tokens
        }
