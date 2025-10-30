"""
Built-in rule implementations for GAVEL.

This module contains concrete rule classes that can be used to validate data.
"""

import re
from typing import Any, Callable, Optional

from gavel.core import Rule
from gavel.models import EvaluationResult, Status


class AllowlistRule(Rule):
    """
    Exact match against an allowlist.
    Approved if value is in the list, otherwise passes to next rule.
    """

    def __init__(
        self,
        allowed_values: list[Any],
        name: Optional[str] = None,
        case_sensitive: bool = True,
    ):
        """
        Initialize an allowlist rule.

        Args:
            allowed_values: List of values to approve
            name: Rule name (defaults to "Allowlist")
            case_sensitive: Whether to match case-sensitively
        """
        super().__init__(name or "Allowlist", stop_on_match=True)
        self.allowed_values = (
            set(allowed_values) if case_sensitive else {str(v).lower() for v in allowed_values}
        )
        self.case_sensitive = case_sensitive

    def evaluate(self, value: Any) -> Optional[EvaluationResult]:
        """Evaluate a value against the allowlist."""
        check_value = value if self.case_sensitive else str(value).lower()

        if check_value in self.allowed_values:
            return EvaluationResult(
                value=value,
                status=Status.APPROVE,
                confidence=1.0,
                comment="Exact match in allowlist",
                rule_name=self.name,
            )
        return None


class BlocklistRule(Rule):
    """
    Exact match against a blocklist.
    Rejected if value is in the list, otherwise passes to next rule.
    """

    def __init__(
        self,
        blocked_values: list[Any],
        name: Optional[str] = None,
        case_sensitive: bool = True,
    ):
        """
        Initialize a blocklist rule.

        Args:
            blocked_values: List of values to reject
            name: Rule name (defaults to "Blocklist")
            case_sensitive: Whether to match case-sensitively
        """
        super().__init__(name or "Blocklist", stop_on_match=True)
        self.blocked_values = (
            set(blocked_values) if case_sensitive else {str(v).lower() for v in blocked_values}
        )
        self.case_sensitive = case_sensitive

    def evaluate(self, value: Any) -> Optional[EvaluationResult]:
        """Evaluate a value against the blocklist."""
        check_value = value if self.case_sensitive else str(value).lower()

        if check_value in self.blocked_values:
            return EvaluationResult(
                value=value,
                status=Status.REJECT,
                confidence=1.0,
                comment="Exact match in blocklist",
                rule_name=self.name,
            )
        return None


class FuzzyMatchRule(Rule):
    """
    Fuzzy matching against allowlist and blocklist.
    Uses string similarity to find close matches and decide based on confidence thresholds.

    Note: This is a placeholder implementation. For production use, integrate a
    fuzzy matching library like rapidfuzz, thefuzz, or difflib.
    """

    def __init__(
        self,
        allowed_values: Optional[list[str]] = None,
        blocked_values: Optional[list[str]] = None,
        threshold_approve: float = 0.95,
        threshold_review: float = 0.75,
        name: Optional[str] = None,
    ):
        """
        Initialize a fuzzy match rule.

        Args:
            allowed_values: List of approved strings to fuzzy match against
            blocked_values: List of rejected strings to fuzzy match against
            threshold_approve: Score >= this results in automatic approval (0-1)
            threshold_review: Score >= this results in review flag (0-1)
                             Below this is no match
            name: Rule name
        """
        super().__init__(name or "Fuzzy Match", stop_on_match=True)
        self.allowed_values = allowed_values or []
        self.blocked_values = blocked_values or []
        self.threshold_approve = threshold_approve
        self.threshold_review = threshold_review

    def evaluate(self, value: Any) -> Optional[EvaluationResult]:
        """Evaluate a value using fuzzy matching."""
        value_str = str(value).lower()

        # Check against allowlist
        if self.allowed_values:
            best_match, score = self._best_fuzzy_match(value_str, self.allowed_values)
            if score >= self.threshold_approve:
                return EvaluationResult(
                    value=value,
                    status=Status.APPROVE,
                    confidence=score,
                    comment=f"Fuzzy match to approved value '{best_match}'",
                    rule_name=self.name,
                )
            if score >= self.threshold_review:
                return EvaluationResult(
                    value=value,
                    status=Status.REVIEW,
                    confidence=score,
                    comment=f"Possible match to approved value '{best_match}'",
                    rule_name=self.name,
                )

        # Check against blocklist
        if self.blocked_values:
            best_match, score = self._best_fuzzy_match(value_str, self.blocked_values)
            if score >= self.threshold_approve:
                return EvaluationResult(
                    value=value,
                    status=Status.REJECT,
                    confidence=score,
                    comment=f"Fuzzy match to blocked value '{best_match}'",
                    rule_name=self.name,
                )
            if score >= self.threshold_review:
                return EvaluationResult(
                    value=value,
                    status=Status.REVIEW,
                    confidence=score,
                    comment=f"Possible match to blocked value '{best_match}'",
                    rule_name=self.name,
                )

        return None

    @staticmethod
    def _best_fuzzy_match(value: str, candidates: list[str]) -> tuple:
        """
        Find best match and return (match, score).

        Note: This is a simple placeholder using string equality.
        For production, use a proper fuzzy matching library.
        """
        if not candidates:
            return ("", 0.0)

        # Simple placeholder - exact match only
        for candidate in candidates:
            if value == candidate.lower():
                return (candidate, 1.0)

        # For demonstration, calculate simple similarity
        # Replace this with proper fuzzy matching library
        best_score = 0.0
        best_candidate = candidates[0]

        for candidate in candidates:
            # Simple character overlap ratio as placeholder
            candidate_lower = candidate.lower()
            overlap = sum(1 for c in value if c in candidate_lower)
            score = overlap / max(len(value), len(candidate_lower))

            if score > best_score:
                best_score = score
                best_candidate = candidate

        return (best_candidate, best_score)


class RegexRule(Rule):
    """Pattern matching using regular expressions."""

    def __init__(self, pattern: str, action: Status = Status.APPROVE, name: Optional[str] = None):
        """
        Initialize a regex rule.

        Args:
            pattern: Regex pattern to match against
            action: Status to assign if pattern matches
            name: Rule name
        """
        super().__init__(name or "Regex", stop_on_match=True)
        self.pattern = re.compile(pattern)
        self.action = action

    def evaluate(self, value: Any) -> Optional[EvaluationResult]:
        """Evaluate a value against the regex pattern."""
        if self.pattern.search(str(value)):
            return EvaluationResult(
                value=value,
                status=self.action,
                confidence=1.0,
                comment="Matched regex pattern",
                rule_name=self.name,
            )
        return None


class CustomRule(Rule):
    """User-defined custom logic via a callable."""

    def __init__(
        self,
        func: Callable[[Any], Optional[EvaluationResult]],
        name: Optional[str] = None,
    ):
        """
        Initialize a custom rule.

        Args:
            func: Function that takes a value and returns EvaluationResult or None
            name: Rule name
        """
        super().__init__(name or "Custom", stop_on_match=True)
        self.func = func

    def evaluate(self, value: Any) -> Optional[EvaluationResult]:
        """Evaluate a value using the custom function."""
        result = self.func(value)
        if result:
            result.rule_name = self.name
        return result
