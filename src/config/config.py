import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from rich.console import Console
from rich.logging import RichHandler
import logging

load_dotenv()

# Setup Rich logger for beautiful terminal output
console = Console()
logging.basicConfig(
    level="INFO",
    format="%(message)s",
    datefmt="[%X]",
    handlers=[RichHandler(console=console, rich_tracebacks=True, show_path=False)]
)
logger = logging.getLogger("memory_system")

class LabConfig:
    def __init__(self):
        self.api_key = os.getenv("QWEN_API_KEY", "")
        self.base_url = os.getenv("QWEN_BASE_URL", "https://dashscope-intl.aliyuncs.com/compatible-mode/v1")
        self.model_name = os.getenv("QWEN_MODEL_NAME1", "qwen-plus")
        self.compact_threshold = int(os.getenv("COMPACT_THRESHOLD", "1000"))
        self.messages_to_keep = int(os.getenv("MESSAGES_TO_KEEP", "2"))
        
        if not self.api_key:
            logger.warning("[bold red]QWEN_API_KEY is not set. API calls will fail.[/bold red]", extra={"markup": True})

    def get_llm(self):
        logger.debug(f"Initializing ChatOpenAI with model {self.model_name} via Dashscope.")
        return ChatOpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            model=self.model_name
        )

config = LabConfig()
