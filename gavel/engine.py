"""
Rule engine for GAVEL.

This module contains the RuleEngine class that orchestrates rule evaluation.
"""

from typing import Any, Optional, Union

import pandas as pd

from gavel.core import Rule
from gavel.models import BatchEvaluationResult, EvaluationResult, Status


class RuleEngine:
    """Main orchestrator that applies a chain of rules to values."""

    def __init__(self, rules: list[Rule], default_status: Status = Status.REVIEW):
        """
        Initialize the rule engine.

        Args:
            rules: List of Rule objects to apply in order
            default_status: Status assigned if no rule matches (typically REVIEW)
        """
        self.rules = rules
        self.default_status = default_status

    def evaluate_value(self, value: Any) -> EvaluationResult:
        """
        Evaluate a single value through the rule chain.

        Returns first decisive result (approve/reject), or default if no match.

        Args:
            value: The value to evaluate

        Returns:
            EvaluationResult for the value
        """
        for rule in self.rules:
            result = rule.evaluate(value)
            if result is not None and rule.stop_on_match:
                return result

        # No rule matched—assign default status
        return EvaluationResult(
            value=value,
            status=self.default_status,
            confidence=0.0,
            comment="No rule matched; flagged for review",
            rule_name="Default",
        )

    def evaluate_column(
        self, column: Union[pd.Series, list[Any]], column_name: Optional[str] = None
    ) -> BatchEvaluationResult:
        """
        Evaluate all values in a column/list.

        Args:
            column: pandas Series or list of values
            column_name: Name for the column (for metadata)

        Returns:
            BatchEvaluationResult with all results
        """
        if isinstance(column, pd.Series):
            values = column.tolist()
            column_name = column_name or column.name
        else:
            values = column

        results = [self.evaluate_value(v) for v in values]
        return BatchEvaluationResult(results, column_name=column_name)

    def evaluate_dataframe(
        self, df: pd.DataFrame, columns: Optional[list[str]] = None
    ) -> dict[str, BatchEvaluationResult]:
        """
        Evaluate multiple columns in a dataframe.

        Args:
            df: DataFrame to evaluate
            columns: List of column names to evaluate (defaults to all)

        Returns:
            Dict mapping column names to BatchEvaluationResult
        """
        cols = columns or df.columns.tolist()
        return {col: self.evaluate_column(df[col], column_name=col) for col in cols}
