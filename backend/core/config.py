import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    PROJECT_NAME: str = "Ultimate AI Forge"
    VERSION: str = "1.0.0"
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    PERPLEXITY_API_KEY: str = os.getenv("PERPLEXITY_API_KEY", "")


# This MUST be named 'settings'
settings = Config()
