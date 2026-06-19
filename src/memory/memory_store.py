from typing import List, Tuple
from src.config.config import config, logger

class CompactMemoryManager:
    def __init__(self):
        self.llm = config.get_llm()
        self.compaction_count = 0
        
    def summarize(self, messages: List[Tuple[str, str]]) -> str:
        prompt = "Summarize the following conversation context succinctly:\n\n"
        for role, content in messages:
            prompt += f"{role.capitalize()}: {content}\n"
            
        logger.info("[bold yellow][Compaction][/bold yellow] Triggering summarization to reduce tokens...", extra={"markup": True})
        resp = self.llm.invoke([("user", prompt)])
        self.compaction_count += 1
        logger.info("[bold yellow][Compaction][/bold yellow] Summary complete.", extra={"markup": True})
        return resp.content
