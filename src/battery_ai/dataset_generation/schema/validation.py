from __future__ import annotations

from pydantic import BaseModel, Field

from battery_ai.dataset_generation.schema.common import ValidationStatus


class ValidationResult(BaseModel):
    """
    Result returned by the dataset validator.
    """

    status: ValidationStatus

    errors: list[str] = Field(default_factory=list)


__all__ = ["ValidationResult"]