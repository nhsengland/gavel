"""
Core base classes for GAVEL.

This module contains the abstract base class for rules.
"""

from abc import ABC, abstractmethod
from typing import Any, Optional

from gavel.models import EvaluationResult


class Rule(ABC):
    """
    Abstract base class for all validation rules.

    Rules are applied sequentially. Once a rule produces a decisive result
    (approve or reject with high confidence), the chain typically stops.
    Rules can also pass (return None) to let the next rule evaluate.
    """

    def __init__(self, name: Optional[str] = None, stop_on_match: bool = True):
        """
        Initialize a rule.

        Args:
            name: Human-readable rule name (defaults to class name)
            stop_on_match: If True, stop evaluating further rules after this one
                          produces an approve/reject decision
        """
        self.name = name or self.__class__.__name__
        self.stop_on_match = stop_on_match

    @abstractmethod
    def evaluate(self, value: Any) -> Optional[EvaluationResult]:
        """
        Evaluate a single value.

        Returns:
            EvaluationResult if this rule makes a decision
            None if this rule passes and next rule should evaluate
        """
