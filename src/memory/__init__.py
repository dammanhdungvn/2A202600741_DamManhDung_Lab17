from typing import List, Dict

class Message:
    def __init__(self, role: str, content: str):
        self.role = role
        self.content = content
        
    def to_dict(self):
        return {"role": self.role, "content": self.content}

class BaseAgent:
    def reply(self, user_id: str, message: str) -> str:
        """Main entry point to chat."""
        raise NotImplementedError
        
    def get_token_usage(self) -> Dict[str, int]:
        """Return total tracked tokens: prompt and completion."""
        raise NotImplementedError
