import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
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
        self.compact_threshold = int(os.getenv("COMPACT_THRESHOLD", "1000"))
        self.messages_to_keep = int(os.getenv("MESSAGES_TO_KEEP", "2"))
        
        self.provider = os.getenv("USE_PROVIDER", "qwen").lower()
        
        if self.provider == "qwen":
            self.api_key = os.getenv("QWEN_API_KEY", "")
            self.base_url = os.getenv("QWEN_BASE_URL", "https://dashscope-intl.aliyuncs.com/compatible-mode/v1")
            self.model_name = os.getenv("QWEN_MODEL_NAME1", "qwen-plus")
            if not self.api_key:
                raise ValueError("Missing QWEN_API_KEY")
        elif self.provider == "gemini":
            self.api_key = os.getenv("GEMINI_API_KEY", "")
            self.base_url = os.getenv("GEMINI_BASE_URL", "https://ai-gateway.antco.ai/v1")
            self.model_name = os.getenv("GEMINI_MODEL_NAME", "gemini-3.1-flash-lite")
            if not self.api_key:
                raise ValueError("Missing GEMINI_API_KEY")
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")

    def get_llm(self):
        if self.provider == "qwen":
            logger.debug(f"Initializing ChatOpenAI with model {self.model_name} via Dashscope.")
            return ChatOpenAI(
                api_key=self.api_key,
                base_url=self.base_url,
                model=self.model_name
            )
        elif self.provider == "gemini":
            logger.debug(f"Initializing ChatOpenAI for Gemini via Proxy with model {self.model_name}.")
            return ChatOpenAI(
                api_key=self.api_key,
                base_url=self.base_url,
                model=self.model_name
            )

config = LabConfig()
