# Examples

Real-world examples of using GAVEL.

## Basic Validation

### Simple Approval/Rejection

```python
from gavel import RuleEngine, AllowlistRule, BlocklistRule

# Create engine with basic rules
engine = RuleEngine([
    AllowlistRule(['apple', 'banana', 'orange'], name="Approved Fruits"),
    BlocklistRule(['poison', 'toxic'], name="Banned Substances"),
])

# Test values
test_values = ['apple', 'banana', 'poison', 'grape', 'orange']

for value in test_values:
    result = engine.evaluate_value(value)
    print(f"{value:10} → {result.status.value:8} - {result.comment}")
```

**Output:**

```text
apple      → approve  - Exact match in allowlist
banana     → approve  - Exact match in allowlist
poison     → reject   - Exact match in blocklist
grape      → review   - No rule matched; flagged for review
orange     → approve  - Exact match in allowlist
```

## DataFrame Validation

### Validate Multiple Columns

```python
import pandas as pd
from gavel import RuleEngine, AllowlistRule

# Create engine
engine = RuleEngine([
    AllowlistRule(['apple', 'banana', 'orange', 'red', 'yellow', 'green'])
])

# Sample data
df = pd.DataFrame({
    'fruit': ['apple', 'banana', 'grape'],
    'color': ['red', 'yellow', 'purple']
})

# Evaluate each column
results = engine.evaluate_dataframe(df)

# Display results
for col_name, batch_result in results.items():
    print(f"\n{col_name}:")
    print(batch_result.summary())
    print(batch_result.to_dataframe())
```

### Add Validation Results to DataFrame

```python
# Evaluate column
batch_result = engine.evaluate_column(df['fruit'])

# Add results as new columns
df['status'] = [r.status.value for r in batch_result.results]
df['confidence'] = [r.confidence for r in batch_result.results]
df['comment'] = [r.comment for r in batch_result.results]

print(df)
```

## Email Validation

### Using Regex Rules

```python
from gavel import RuleEngine, RegexRule, Status

# Email validation pattern
email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

engine = RuleEngine([
    RegexRule(pattern=email_pattern, action=Status.APPROVE, name="Email Validator")
])

# Test emails
emails = [
    'valid@example.com',
    'user.name@domain.co.uk',
    'invalid-email',
    'missing@domain',
]

for email in emails:
    result = engine.evaluate_value(email)
    status = "PASS" if result.status == Status.APPROVE else "FAIL"
    print(f"{status} {email:30} - {result.comment}")
```

## Complex Validation Chain

### Multi-Stage Validation

```python
from gavel import (
    RuleEngine, AllowlistRule, BlocklistRule, 
    RegexRule, FuzzyMatchRule, Status
)

# Create comprehensive validation engine
engine = RuleEngine([
    # Stage 1: Known good values
    AllowlistRule(
        ['apple', 'banana', 'orange'],
        name="Approved Fruits"
    ),
    
    # Stage 2: Known bad values
    BlocklistRule(
        ['poison', 'toxic'],
        name="Banned Substances"
    ),
    
    # Stage 3: Pattern matching
    RegexRule(
        pattern=r'^\d+$',
        action=Status.REJECT,
        name="Numbers Only"
    ),
    
    # Stage 4: Fuzzy matching
    FuzzyMatchRule(
        allowed_values=['apple', 'banana'],
        blocked_values=['poison'],
        threshold_approve=0.95,
        threshold_review=0.75,
        name="Fuzzy Check"
    ),
])

# Test with various inputs
test_values = [
    'apple',      # Exact match in allowlist
    'aple',       # Fuzzy match to apple
    'poison',     # Exact match in blocklist
    'poisen',     # Fuzzy match to poison
    '12345',      # Regex match - numbers only
    'unknown',    # No match - goes to review
]

print("Complex Validation Results:")
print("-" * 70)
for value in test_values:
    result = engine.evaluate_value(value)
    print(f"{value:15} → {result.status.value:8} [{result.rule_name:20}]")
    print(f"                {result.comment}")
    print()
```

## Custom Validation Logic

### Length-Based Validation

```python
from gavel import RuleEngine, CustomRule, EvaluationResult, Status

def length_validator(value):
    """Approve short values, reject very long ones."""
    length = len(str(value))
    
    if length <= 5:
        return EvaluationResult(
            value=value,
            status=Status.APPROVE,
            confidence=1.0,
            comment=f"Short value (length: {length})",
            rule_name="LengthCheck"
        )
    elif length > 20:
        return EvaluationResult(
            value=value,
            status=Status.REJECT,
            confidence=1.0,
            comment=f"Value too long (length: {length})",
            rule_name="LengthCheck"
        )
    return None  # Pass to next rule

engine = RuleEngine([
    CustomRule(func=length_validator, name="LengthCheck")
])

# Test different lengths
test_values = ['hi', 'hello', 'this is a medium value', 'x' * 25]

for value in test_values:
    result = engine.evaluate_value(value)
    print(f"Length {len(value):2}: {result.status.value:8} - {result.comment}")
```

### Range Validation

```python
def range_validator(value):
    """Validate numeric ranges."""
    try:
        num = float(value)
        if 0 <= num <= 100:
            return EvaluationResult(
                value=value,
                status=Status.APPROVE,
                confidence=1.0,
                comment=f"Value in valid range: {num}",
                rule_name="RangeCheck"
            )
        else:
            return EvaluationResult(
                value=value,
                status=Status.REJECT,
                confidence=1.0,
                comment=f"Value out of range: {num}",
                rule_name="RangeCheck"
            )
    except (ValueError, TypeError):
        return EvaluationResult(
            value=value,
            status=Status.REJECT,
            confidence=1.0,
            comment="Not a valid number",
            rule_name="RangeCheck"
        )

engine = RuleEngine([
    CustomRule(func=range_validator, name="RangeCheck")
])

# Test range validation
test_values = [50, 0, 100, 101, -5, 'abc', '75.5']

for value in test_values:
    result = engine.evaluate_value(value)
    print(f"{str(value):6} → {result.status.value:8} - {result.comment}")
```

## Batch Processing

### Process Large Dataset

```python
import pandas as pd
from gavel import RuleEngine, AllowlistRule, BlocklistRule

# Create engine
engine = RuleEngine([
    AllowlistRule(['apple', 'banana', 'orange']),
    BlocklistRule(['poison', 'toxic'])
])

# Generate large dataset
import random
fruits = ['apple', 'banana', 'orange', 'grape', 'poison', 'unknown']
df = pd.DataFrame({
    'fruit': [random.choice(fruits) for _ in range(1000)]
})

# Batch evaluate
batch_result = engine.evaluate_column(df['fruit'])

# Get summary
summary = batch_result.summary()
print("\nValidation Summary:")
print(f"  Approved: {summary['approve']:4d} ({summary['approve']/10:.1f}%)")
print(f"  Rejected: {summary['reject']:4d} ({summary['reject']/10:.1f}%)")
print(f"  Review:   {summary['review']:4d} ({summary['review']/10:.1f}%)")

# Add results to DataFrame
results_df = batch_result.to_dataframe()
df = df.join(results_df[['status', 'confidence']])

# Filter items needing review
needs_review = df[df['status'] == 'review']
print(f"\n{len(needs_review)} items need manual review")
```

## Running the Examples

All examples are available in the repository:

```bash
# Run the comprehensive example script
uv run python examples/basic_usage.py

# Or create your own
uv run python my_example.py
```

## Next Steps

- Learn more about [Rule Types](usage/index.md)
- See the [API Reference](api_reference/index.md)
- Read the [Getting Started](getting_started.md) guide
- [Contribute](contributing.md) your own examples!
