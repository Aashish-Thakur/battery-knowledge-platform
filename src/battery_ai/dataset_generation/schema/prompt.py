from __future__ import annotations

from pydantic import BaseModel


class Prompt(BaseModel):
    """
    A provider-agnostic prompt ready to be sent to an LLM.
    """

    system_message: str
    """
    Instructions that define the LLM's behaviour.
    """

    user_message: str
    """
    The task-specific input provided to the LLM.
    """