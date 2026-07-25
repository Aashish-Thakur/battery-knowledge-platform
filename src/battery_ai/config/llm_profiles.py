from pydantic import BaseModel


class LLMProfile(BaseModel):
    model_name: str
    temperature: float
    timeout: float


QWEN_25_7B = LLMProfile(
    model_name="qwen2.5:7b",
    temperature=0.2,
    timeout=60.0,
)

LLAMA_32_3B = LLMProfile(
    model_name="llama3.2:3b",
    temperature=0.2,
    timeout=60.0,
)

GEMMA3_4B = LLMProfile(
    model_name="gemma3:4b",
    temperature=0.2,
    timeout=60.0,
)