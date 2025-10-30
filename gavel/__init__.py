"""
GAVEL: Guided Approval & Validation Engine with Logic.

A Python package that validates dataframe values against rule chains,
assigning each a status (approve/reject/review), confidence score, and
interpretable reasoning.
"""

from gavel.core import Rule
from gavel.engine import RuleEngine
from gavel.models import BatchEvaluationResult, EvaluationResult, Status
from gavel.rules import (
    AllowlistRule,
    BlocklistRule,
    CustomRule,
    FuzzyMatchRule,
    RegexRule,
)

__version__ = "1.0.0"

__all__ = [
    # Core classes
    "Rule",
    "RuleEngine",
    # Models
    "Status",
    "EvaluationResult",
    "BatchEvaluationResult",
    # Built-in rules
    "AllowlistRule",
    "BlocklistRule",
    "FuzzyMatchRule",
    "RegexRule",
    "CustomRule",
]
