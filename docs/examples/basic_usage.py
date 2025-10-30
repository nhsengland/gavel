"""
Example usage of GAVEL package.

This script demonstrates the basic functionality of GAVEL for data validation.
"""

import pandas as pd

from gavel import (
    AllowlistRule,
    BlocklistRule,
    FuzzyMatchRule,
    RegexRule,
    RuleEngine,
    Status,
)


def basic_example():
    """Basic example with simple rules."""
    print("=" * 60)
    print("BASIC EXAMPLE: Simple allowlist and blocklist")
    print("=" * 60)

    # Create a simple rule engine
    engine = RuleEngine(
        [
            AllowlistRule(["apple", "banana", "orange"], name="Approved Fruits"),
            BlocklistRule(["poison", "toxic"], name="Banned Substances"),
        ]
    )

    # Test some values
    test_values = ["apple", "banana", "poison", "grape", "orange", "toxic"]

    print("\nEvaluating individual values:")
    for value in test_values:
        result = engine.evaluate_value(value)
        print(
            f"{value:15} → {result.status.value:8} "
            f"(confidence: {result.confidence:.2f}) - {result.comment}"
        )


def dataframe_example():
    """Example with pandas DataFrame."""
    print("\n" + "=" * 60)
    print("DATAFRAME EXAMPLE: Evaluating DataFrame columns")
    print("=" * 60)

    # Create rules
    engine = RuleEngine(
        [
            AllowlistRule(["apple", "banana", "orange", "red", "yellow", "green"]),
            BlocklistRule(["poison", "toxic"]),
        ]
    )

    # Create a DataFrame
    df = pd.DataFrame(
        {
            "fruit": ["apple", "banana", "grape", "poison"],
            "color": ["red", "yellow", "purple", "green"],
            "quantity": [5, 3, 8, 1],
        }
    )

    print("\nOriginal DataFrame:")
    print(df)

    # Evaluate fruit column
    fruit_results = engine.evaluate_column(df["fruit"], column_name="fruit")

    print("\n\nFruit column evaluation:")
    print(fruit_results.to_dataframe())

    print("\n\nSummary:")
    print(fruit_results.summary())


def complex_rules_example():
    """Example with multiple rule types."""
    print("\n" + "=" * 60)
    print("COMPLEX RULES EXAMPLE: Multiple rule types")
    print("=" * 60)

    # Create a complex rule engine
    engine = RuleEngine(
        [
            # First check allowlist
            AllowlistRule(["apple", "banana", "orange"], name="Approved Fruits"),
            # Then check blocklist
            BlocklistRule(["poison", "toxic"], name="Banned Substances"),
            # Check for email pattern
            RegexRule(
                pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$",
                action=Status.APPROVE,
                name="Email Validator",
            ),
            # Check for numbers (reject)
            RegexRule(pattern=r"^\d+$", action=Status.REJECT, name="Numbers Only"),
            # Fuzzy matching as fallback
            FuzzyMatchRule(
                allowed_values=["apple", "banana"],
                blocked_values=["poison"],
                threshold_approve=0.95,
                threshold_review=0.75,
                name="Fuzzy Check",
            ),
        ]
    )

    test_values = [
        "apple",
        "poison",
        "test@example.com",
        "12345",
        "unknown",
        "banana",
    ]

    print("\nEvaluating complex rules:")
    for value in test_values:
        result = engine.evaluate_value(value)
        print(
            f"{value:25} → {result.status.value:8} "
            f"[{result.rule_name:20}] - {result.comment}"
        )


def batch_evaluation_example():
    """Example with batch evaluation and summary."""
    print("\n" + "=" * 60)
    print("BATCH EVALUATION EXAMPLE")
    print("=" * 60)

    engine = RuleEngine(
        [
            AllowlistRule(["apple", "banana", "orange"]),
            BlocklistRule(["poison", "toxic"]),
        ]
    )

    # Large batch of values
    values = (
        ["apple"] * 10
        + ["banana"] * 8
        + ["orange"] * 5
        + ["poison"] * 3
        + ["unknown"] * 15
    )

    batch_result = engine.evaluate_column(values)

    print(f"\nEvaluated {len(values)} values")
    print("\nSummary:")
    summary = batch_result.summary()
    for status, count in summary.items():
        percentage = (count / len(values)) * 100
        print(f"  {status.upper():10}: {count:3} ({percentage:5.1f}%)")


def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("GAVEL EXAMPLES")
    print("Guided Approval & Validation Engine with Logic")
    print("=" * 60)

    basic_example()
    dataframe_example()
    complex_rules_example()
    batch_evaluation_example()

    print("\n" + "=" * 60)
    print("Examples complete!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
