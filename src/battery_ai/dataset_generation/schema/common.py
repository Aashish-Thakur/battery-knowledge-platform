from __future__ import annotations

from enum import Enum


class GenerationStrategy(str, Enum):
    SINGLE_CHUNK_QA = "single_chunk_qa"


class Difficulty(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class ValidationStatus(str, Enum):
    PASSED = "passed"
    FAILED = "failed"


__all__ = [
    "GenerationStrategy",
    "Difficulty",
    "ValidationStatus",
]