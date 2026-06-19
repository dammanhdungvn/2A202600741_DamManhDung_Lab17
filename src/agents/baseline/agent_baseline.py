from src.memory import BaseAgent, Message
from src.config.config import config, logger

class BaselineAgent(BaseAgent):
    def __init__(self):
        self.llm = config.get_llm()
        self.messages = []
        self.total_prompt_tokens = 0
        self.total_completion_tokens = 0
        
    def reply(self, user_id: str, message: str) -> str:
        logger.info(f"[bold blue][Baseline][/bold blue] Processing message for {user_id}...", extra={"markup": True})
        self.messages.append(("user", message))
        
        response = self.llm.invoke(self.messages)
        
        if response.usage_metadata:
            self.total_prompt_tokens += response.usage_metadata.get("input_tokens", 0)
            self.total_completion_tokens += response.usage_metadata.get("output_tokens", 0)
            
        reply_content = response.content
        self.messages.append(("assistant", reply_content))
        logger.info(f"[bold blue][Baseline][/bold blue] Replied to {user_id}.", extra={"markup": True})
        return reply_content
        
    def get_token_usage(self):
        return {
            "prompt_tokens": self.total_prompt_tokens,
            "completion_tokens": self.total_completion_tokens
        }
