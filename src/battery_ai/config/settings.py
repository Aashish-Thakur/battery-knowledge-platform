from __future__ import annotations

from pydantic import BaseModel

from battery_ai.config.llm_profiles import (
    LLMProfile,
    QWEN_25_7B,
)


class Settings(BaseModel):
    """
    Global application configuration.
    """

    ollama_url: str = "http://localhost:11434/api/chat"

    llm_profile: LLMProfile = QWEN_25_7B


settings = Settings()