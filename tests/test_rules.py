"""Tests for the rules module."""

from gavel.models import EvaluationResult, Status
from gavel.rules import (
    AllowlistRule,
    BlocklistRule,
    CustomRule,
    FuzzyMatchRule,
    RegexRule,
)


class TestAllowlistRule:
    """Tests for AllowlistRule."""

    def test_allowlist_exact_match(self):
        """Test exact match in allowlist."""
        rule = AllowlistRule(["apple", "banana", "orange"])

        result = rule.evaluate("apple")
        assert result is not None
        assert result.status == Status.APPROVE
        assert result.confidence == 1.0
        assert result.value == "apple"

    def test_allowlist_no_match(self):
        """Test value not in allowlist."""
        rule = AllowlistRule(["apple", "banana"])

        result = rule.evaluate("grape")
        assert result is None

    def test_allowlist_case_insensitive(self):
        """Test case-insensitive matching."""
        rule = AllowlistRule(["Apple", "Banana"], case_sensitive=False)

        result = rule.evaluate("apple")
        assert result is not None
        assert result.status == Status.APPROVE

        result = rule.evaluate("BANANA")
        assert result is not None
        assert result.status == Status.APPROVE

    def test_allowlist_case_sensitive(self):
        """Test case-sensitive matching."""
        rule = AllowlistRule(["Apple"], case_sensitive=True)

        result = rule.evaluate("Apple")
        assert result is not None
        assert result.status == Status.APPROVE

        result = rule.evaluate("apple")
        assert result is None


class TestBlocklistRule:
    """Tests for BlocklistRule."""

    def test_blocklist_exact_match(self):
        """Test exact match in blocklist."""
        rule = BlocklistRule(["poison", "toxic"])

        result = rule.evaluate("poison")
        assert result is not None
        assert result.status == Status.REJECT
        assert result.confidence == 1.0

    def test_blocklist_no_match(self):
        """Test value not in blocklist."""
        rule = BlocklistRule(["poison", "toxic"])

        result = rule.evaluate("apple")
        assert result is None

    def test_blocklist_case_insensitive(self):
        """Test case-insensitive matching."""
        rule = BlocklistRule(["Poison"], case_sensitive=False)

        result = rule.evaluate("poison")
        assert result is not None
        assert result.status == Status.REJECT


class TestFuzzyMatchRule:
    """Tests for FuzzyMatchRule."""

    def test_fuzzy_match_exact_allowed(self):
        """Test exact match with allowed values."""
        rule = FuzzyMatchRule(allowed_values=["apple", "banana"])

        result = rule.evaluate("apple")
        assert result is not None
        assert result.status == Status.APPROVE

    def test_fuzzy_match_exact_blocked(self):
        """Test exact match with blocked values."""
        rule = FuzzyMatchRule(blocked_values=["poison"])

        result = rule.evaluate("poison")
        assert result is not None
        assert result.status == Status.REJECT

    def test_fuzzy_match_no_match(self):
        """Test value that doesn't match anything."""
        rule = FuzzyMatchRule(
            allowed_values=["apple"], blocked_values=["poison"], threshold_review=0.8
        )

        result = rule.evaluate("xyz")
        # Should return None or low confidence review depending on implementation
        assert result is None or result.status == Status.REVIEW


class TestRegexRule:
    """Tests for RegexRule."""

    def test_regex_approve_match(self):
        """Test regex pattern matching with approve action."""
        rule = RegexRule(pattern=r"^\d{3}-\d{3}-\d{4}$", action=Status.APPROVE)

        result = rule.evaluate("123-456-7890")
        assert result is not None
        assert result.status == Status.APPROVE
        assert result.confidence == 1.0

    def test_regex_reject_match(self):
        """Test regex pattern matching with reject action."""
        rule = RegexRule(pattern=r"^\d+$", action=Status.REJECT)

        result = rule.evaluate("12345")
        assert result is not None
        assert result.status == Status.REJECT

    def test_regex_no_match(self):
        """Test regex pattern not matching."""
        rule = RegexRule(pattern=r"^\d+$")

        result = rule.evaluate("abc")
        assert result is None

    def test_regex_email_pattern(self):
        """Test email validation pattern."""
        rule = RegexRule(pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$", action=Status.APPROVE)

        result = rule.evaluate("test@example.com")
        assert result is not None
        assert result.status == Status.APPROVE

        result = rule.evaluate("invalid-email")
        assert result is None


class TestCustomRule:
    """Tests for CustomRule."""

    def test_custom_rule_with_function(self):
        """Test custom rule with a user-defined function."""

        # Create a proper custom function that returns EvaluationResult
        def custom_validator(value):
            if len(str(value)) <= 5:
                return EvaluationResult(
                    value=value,
                    status=Status.APPROVE,
                    confidence=1.0,
                    comment="Short value approved",
                    rule_name="Custom",
                )
            return None

        rule = CustomRule(func=custom_validator, name="LengthCheck")

        result = rule.evaluate("abc")
        assert result is not None
        assert result.status == Status.APPROVE
        assert result.rule_name == "LengthCheck"

        result = rule.evaluate("verylongvalue")
        assert result is None

    def test_custom_rule_default_name(self):
        """Test custom rule gets default name."""

        def simple_func(_value):
            return None

        rule = CustomRule(func=simple_func)
        assert rule.name == "Custom"
