"""Tests for the core module."""

from gavel.core import Rule
from gavel.models import EvaluationResult, Status


class ConcreteRule(Rule):
    """Concrete implementation of Rule for testing."""

    def evaluate(self, value):
        """Simple evaluation that approves 'test'."""
        if value == "test":
            return EvaluationResult(
                value=value,
                status=Status.APPROVE,
                confidence=1.0,
                comment="Test approved",
                rule_name=self.name,
            )
        return None


class TestRule:
    """Tests for Rule abstract base class."""

    def test_rule_creation_default_name(self):
        """Test that rule gets default name from class name."""
        rule = ConcreteRule()
        assert rule.name == "ConcreteRule"
        assert rule.stop_on_match is True

    def test_rule_creation_custom_name(self):
        """Test creating rule with custom name."""
        rule = ConcreteRule(name="CustomName")
        assert rule.name == "CustomName"

    def test_rule_stop_on_match(self):
        """Test stop_on_match parameter."""
        rule = ConcreteRule(stop_on_match=False)
        assert rule.stop_on_match is False

    def test_rule_evaluate(self):
        """Test that rule can evaluate values."""
        rule = ConcreteRule()

        # Should approve "test"
        result = rule.evaluate("test")
        assert result is not None
        assert result.status == Status.APPROVE
        assert result.value == "test"

        # Should return None for other values
        result = rule.evaluate("other")
        assert result is None
