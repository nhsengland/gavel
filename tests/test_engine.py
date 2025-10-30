"""Tests for the engine module."""

import pandas as pd

from gavel.engine import RuleEngine
from gavel.models import Status
from gavel.rules import AllowlistRule, BlocklistRule, RegexRule


class TestRuleEngine:
    """Tests for RuleEngine."""

    def test_engine_creation(self):
        """Test creating a rule engine."""
        rules = [
            AllowlistRule(["apple", "banana"]),
            BlocklistRule(["poison"]),
        ]
        engine = RuleEngine(rules=rules)

        assert len(engine.rules) == 2
        assert engine.default_status == Status.REVIEW

    def test_engine_custom_default_status(self):
        """Test engine with custom default status."""
        engine = RuleEngine(rules=[], default_status=Status.REJECT)

        assert engine.default_status == Status.REJECT

    def test_evaluate_value_approve(self):
        """Test evaluating a value that gets approved."""
        rules = [AllowlistRule(["apple", "banana"])]
        engine = RuleEngine(rules=rules)

        result = engine.evaluate_value("apple")
        assert result.status == Status.APPROVE
        assert result.value == "apple"
        assert result.confidence == 1.0

    def test_evaluate_value_reject(self):
        """Test evaluating a value that gets rejected."""
        rules = [BlocklistRule(["poison", "toxic"])]
        engine = RuleEngine(rules=rules)

        result = engine.evaluate_value("poison")
        assert result.status == Status.REJECT
        assert result.value == "poison"

    def test_evaluate_value_default(self):
        """Test evaluating a value that matches no rules."""
        rules = [AllowlistRule(["apple"])]
        engine = RuleEngine(rules=rules)

        result = engine.evaluate_value("unknown")
        assert result.status == Status.REVIEW
        assert result.value == "unknown"
        assert result.rule_name == "Default"
        assert result.confidence == 0.0

    def test_evaluate_value_rule_chain(self):
        """Test that rules are evaluated in order."""
        rules = [
            AllowlistRule(["apple", "banana"]),
            BlocklistRule(["apple"]),  # This should never be reached for 'apple'
        ]
        engine = RuleEngine(rules=rules)

        # Apple is approved by first rule, so second rule is not checked
        result = engine.evaluate_value("apple")
        assert result.status == Status.APPROVE
        assert result.rule_name == "Allowlist"

    def test_evaluate_column_with_list(self):
        """Test evaluating a list of values."""
        rules = [AllowlistRule(["apple", "banana"]), BlocklistRule(["poison"])]
        engine = RuleEngine(rules=rules)

        values = ["apple", "banana", "poison", "unknown"]
        batch_result = engine.evaluate_column(values)

        assert len(batch_result.results) == 4
        assert batch_result.results[0].status == Status.APPROVE
        assert batch_result.results[1].status == Status.APPROVE
        assert batch_result.results[2].status == Status.REJECT
        assert batch_result.results[3].status == Status.REVIEW

    def test_evaluate_column_with_series(self):
        """Test evaluating a pandas Series."""
        rules = [AllowlistRule(["apple", "banana"])]
        engine = RuleEngine(rules=rules)

        series = pd.Series(["apple", "banana", "grape"], name="fruits")
        batch_result = engine.evaluate_column(series)

        assert len(batch_result.results) == 3
        assert batch_result.column_name == "fruits"
        assert batch_result.results[0].status == Status.APPROVE
        assert batch_result.results[1].status == Status.APPROVE
        assert batch_result.results[2].status == Status.REVIEW

    def test_evaluate_dataframe(self):
        """Test evaluating multiple columns in a DataFrame."""
        rules = [AllowlistRule(["apple", "banana", "red", "yellow"])]
        engine = RuleEngine(rules=rules)

        df = pd.DataFrame(
            {"fruit": ["apple", "banana", "grape"], "color": ["red", "yellow", "purple"]}
        )

        results = engine.evaluate_dataframe(df)

        assert "fruit" in results
        assert "color" in results
        assert len(results["fruit"].results) == 3
        assert len(results["color"].results) == 3

        # Check fruit column
        assert results["fruit"].results[0].status == Status.APPROVE
        assert results["fruit"].results[2].status == Status.REVIEW

        # Check color column
        assert results["color"].results[0].status == Status.APPROVE
        assert results["color"].results[2].status == Status.REVIEW

    def test_evaluate_dataframe_specific_columns(self):
        """Test evaluating specific columns in a DataFrame."""
        rules = [AllowlistRule(["apple", "banana"])]
        engine = RuleEngine(rules=rules)

        df = pd.DataFrame(
            {"fruit": ["apple", "banana"], "color": ["red", "yellow"], "count": [1, 2]}
        )

        results = engine.evaluate_dataframe(df, columns=["fruit"])

        assert "fruit" in results
        assert "color" not in results
        assert "count" not in results

    def test_batch_result_summary(self):
        """Test batch result summary."""
        rules = [AllowlistRule(["apple"]), BlocklistRule(["poison"])]
        engine = RuleEngine(rules=rules)

        values = ["apple", "apple", "poison", "unknown", "unknown"]
        batch_result = engine.evaluate_column(values)
        summary = batch_result.summary()

        assert summary["approve"] == 2
        assert summary["reject"] == 1
        assert summary["review"] == 2

    def test_complex_rule_chain(self):
        """Test a complex rule chain with multiple rule types."""
        rules = [
            AllowlistRule(["apple", "banana", "orange"]),
            BlocklistRule(["poison", "toxic"]),
            RegexRule(pattern=r"^\d+$", action=Status.REJECT),
        ]
        engine = RuleEngine(rules=rules)

        test_cases = [
            ("apple", Status.APPROVE),
            ("poison", Status.REJECT),
            ("123", Status.REJECT),
            ("unknown", Status.REVIEW),
        ]

        for value, expected_status in test_cases:
            result = engine.evaluate_value(value)
            assert result.status == expected_status, (
                f"Expected {expected_status} for {value}, got {result.status}"
            )
