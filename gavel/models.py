"""
Data models and enums for GAVEL.

This module contains the core data structures used throughout the GAVEL package.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Any, Optional

import pandas as pd


class Status(Enum):
    """Outcome status for evaluated values."""

    APPROVE = "approve"
    REJECT = "reject"
    REVIEW = "review"


@dataclass
class EvaluationResult:
    """Result of evaluating a single value."""

    value: Any
    status: Status
    confidence: float  # 0.0 to 1.0
    comment: str
    rule_name: str  # which rule made the decision
    metadata: Optional[dict[str, Any]] = None  # extra info from the rule


@dataclass
class BatchEvaluationResult:
    """Collection of results from evaluating a column or multiple columns."""

    results: list[EvaluationResult]
    column_name: Optional[str] = None

    def to_dataframe(self) -> pd.DataFrame:
        """Convert results to a DataFrame for easy inspection."""
        return pd.DataFrame(
            [
                {
                    "value": r.value,
                    "status": r.status.value,
                    "confidence": r.confidence,
                    "comment": r.comment,
                    "rule_name": r.rule_name,
                }
                for r in self.results
            ]
        )

    def summary(self) -> dict[str, int]:
        """Quick summary of approval/rejection/review counts."""
        return {
            "approve": sum(1 for r in self.results if r.status == Status.APPROVE),
            "reject": sum(1 for r in self.results if r.status == Status.REJECT),
            "review": sum(1 for r in self.results if r.status == Status.REVIEW),
        }
