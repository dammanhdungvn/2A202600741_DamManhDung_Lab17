import os
from pathlib import Path

class UserProfileStore:
    def __init__(self, base_dir: str = "memory_data"):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)
        
    def path_for(self, user_id: str) -> Path:
        return self.base_dir / f"{user_id}.md"
        
    def read_text(self, user_id: str) -> str:
        path = self.path_for(user_id)
        if not path.exists():
            return ""
        return path.read_text(encoding="utf-8")
        
    def write_text(self, user_id: str, content: str):
        self.path_for(user_id).write_text(content, encoding="utf-8")
        
    def edit_text(self, user_id: str, content: str):
        self.write_text(user_id, content)
        
    def file_size(self, user_id: str) -> int:
        path = self.path_for(user_id)
        return path.stat().st_size if path.exists() else 0
