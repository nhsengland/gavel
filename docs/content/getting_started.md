# Getting Started

This guide will help you get up and running with GAVEL quickly.

## Prerequisites

- Python 3.9 or higher
- pandas >= 2.0.0
- numpy >= 1.24.0

## Installation

### Using UV (Recommended)

[UV](https://github.com/astral-sh/uv) is a fast Python package manager.

```bash
# Install UV if you haven't already
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install GAVEL directly from GitHub
uv pip install git+https://github.com/nhsengland/gavel.git
```

### Using pip

```bash
# Install directly from GitHub
pip install git+https://github.com/nhsengland/gavel.git
```

### Development Installation

For contributing or development work:

```bash
# Clone the repository
git clone https://github.com/nhsengland/gavel.git
cd gavel

# Install with all development dependencies
uv sync --all-extras
```

## Verify Installation

```python
import gavel

# Check version
print(gavel.__version__)

# Import main classes
from gavel import RuleEngine, AllowlistRule, Status
print("GAVEL installed successfully!")
```

## Your First GAVEL Program

Let's create a simple validation workflow:

```python
from gavel import RuleEngine, AllowlistRule, BlocklistRule

# Step 1: Create rules
rules = [
    AllowlistRule(['apple', 'banana', 'orange'], name="Approved Fruits"),
    BlocklistRule(['poison'], name="Banned Items"),
]

# Step 2: Create engine
engine = RuleEngine(rules)

# Step 3: Evaluate values
result = engine.evaluate_value('apple')

# Step 4: Check the result
print(f"Value: {result.value}")
print(f"Status: {result.status.value}")
print(f"Confidence: {result.confidence}")
print(f"Comment: {result.comment}")
print(f"Rule: {result.rule_name}")
```

**Output:**

```text
Value: apple
Status: approve
Confidence: 1.0
Comment: Exact match in allowlist
Rule: Approved Fruits
```

## Working with DataFrames

GAVEL is designed to work seamlessly with pandas DataFrames:

```python
import pandas as pd
from gavel import RuleEngine, AllowlistRule, BlocklistRule

# Create sample data
df = pd.DataFrame({
    'fruit': ['apple', 'banana', 'poison', 'grape', 'orange'],
    'quantity': [5, 3, 1, 8, 2]
})

# Create engine
engine = RuleEngine([
    AllowlistRule(['apple', 'banana', 'orange']),
    BlocklistRule(['poison']),
])

# Evaluate the column
batch_result = engine.evaluate_column(df['fruit'], column_name='fruit')

# Get summary statistics
summary = batch_result.summary()
print(f"Approved: {summary['approve']}")
print(f"Rejected: {summary['reject']}")
print(f"Review: {summary['review']}")

# Convert to DataFrame for detailed inspection
results_df = batch_result.to_dataframe()
print(results_df)
```

## Next Steps

Now that you have GAVEL installed, explore these topics:

1. **[Usage Guide](usage/index.md)**: Learn about all rule types and evaluation methods
2. **[Examples](examples.md)**: See real-world usage examples
3. **[API Reference](api_reference/index.md)**: Complete API documentation

## Getting Help

- **Issues**: [GitHub Issues](https://github.com/nhsengland/gavel/issues)
- **Email**: [datascience@nhs.net](mailto:datascience@nhs.net)
- **Documentation**: [https://nhsengland.github.io/gavel](https://nhsengland.github.io/gavel)

## Quick Reference

| Task | Code |
|------|------|
| Import GAVEL | `from gavel import RuleEngine, AllowlistRule` |
| Create rule | `rule = AllowlistRule(['value1', 'value2'])` |
| Create engine | `engine = RuleEngine([rule1, rule2])` |
| Evaluate value | `result = engine.evaluate_value('test')` |
| Evaluate column | `batch = engine.evaluate_column(df['col'])` |
| Get summary | `summary = batch.summary()` |
| Convert to DataFrame | `df = batch.to_dataframe()` |
