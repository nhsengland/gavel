# Usage Guide

Learn how to use GAVEL for data validation.

## Overview

GAVEL provides a flexible, rule-based approach to data validation. The core workflow is:

1. **Create rules** - Define validation logic
2. **Build engine** - Combine rules into a chain
3. **Evaluate data** - Apply rules to your values
4. **Review results** - Analyze outcomes and take action

## Rule Types

GAVEL includes several built-in rule types:

### Allowlist Rule

Approve values that exactly match items in a list.

```python
from gavel import AllowlistRule

AllowlistRule(['apple', 'banana', 'orange'])
```

### Blocklist Rule

Reject values that exactly match items in a list.

```python
from gavel import BlocklistRule

BlocklistRule(['poison', 'toxic'])
```

### Regex Rule

Match values against regular expression patterns.

```python
from gavel import RegexRule, Status

RegexRule(pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$', action=Status.APPROVE)
```

### Fuzzy Match Rule

Perform fuzzy string matching with confidence thresholds.

```python
from gavel import FuzzyMatchRule

FuzzyMatchRule(
    allowed_values=['apple', 'banana'],
    threshold_approve=0.95,
    threshold_review=0.75
)
```

### Custom Rule

Define your own validation logic.

```python
from gavel import CustomRule, EvaluationResult, Status

def my_validator(value):
    if len(str(value)) <= 5:
        return EvaluationResult(
            value=value,
            status=Status.APPROVE,
            confidence=1.0,
            comment="Short value approved"
        )
    return None

CustomRule(func=my_validator)
```

## Evaluation Methods

### Single Value

Evaluate one value at a time:

```python
result = engine.evaluate_value('apple')
print(result.status.value)  # 'approve'
```

### List of Values

Evaluate a Python list:

```python
values = ['apple', 'banana', 'grape']
batch_result = engine.evaluate_column(values)
print(batch_result.summary())
```

### Pandas Series

Evaluate a DataFrame column:

```python
batch_result = engine.evaluate_column(df['fruit_column'])
```

### Multiple Columns

Evaluate entire DataFrame:

```python
results = engine.evaluate_dataframe(df, columns=['col1', 'col2'])
```

## Working with Results

### Single Results

```python
result = engine.evaluate_value('apple')

# Access properties
result.value        # The original value
result.status       # Status enum (APPROVE, REJECT, REVIEW)
result.confidence   # Confidence score (0.0 to 1.0)
result.comment      # Explanation
result.rule_name    # Which rule made the decision
result.metadata     # Optional additional data
```

### Batch Results

```python
batch_result = engine.evaluate_column(values)

# Get summary counts
summary = batch_result.summary()
# {'approve': 10, 'reject': 5, 'review': 3}

# Convert to DataFrame
df = batch_result.to_dataframe()
print(df)

# Access individual results
for result in batch_result.results:
    print(f"{result.value}: {result.status.value}")
```

## Example Workflows

### Data Quality Check

```python
from gavel import RuleEngine, AllowlistRule, RegexRule, Status

# Define valid values and patterns
engine = RuleEngine([
    AllowlistRule(['NHS', 'Private', 'Other']),
    RegexRule(pattern=r'^[A-Z]{3}$', action=Status.REVIEW)
])

# Check data quality
df = pd.DataFrame({'provider_type': ['NHS', 'Private', 'XYZ', 'Invalid']})
results = engine.evaluate_column(df['provider_type'])

# Get items needing review
df['status'] = [r.status.value for r in results.results]
needs_review = df[df['status'] == 'review']
```

### Multi-Stage Validation

```python
# Create layered validation
engine = RuleEngine([
    # First: Check against known good values
    AllowlistRule(approved_list),
    
    # Second: Check against known bad values
    BlocklistRule(banned_list),
    
    # Third: Pattern matching
    RegexRule(pattern=email_pattern),
    
    # Fourth: Fuzzy matching as fallback
    FuzzyMatchRule(allowed_values=approved_list, threshold_review=0.75)
])

# Everything else goes to review
result = engine.evaluate_value(user_input)
```

## Next Steps

- Check out [Examples](../examples.md) for real-world use cases
- See [API Reference](../api_reference/index.md) for complete documentation
- Review [Contributing Guide](../contributing.md) to help improve GAVEL
