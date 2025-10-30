# GAVEL

[![RAP Status: Gold](https://img.shields.io/badge/RAP_Status-Gold-gold)](https://nhsdigital.github.io/rap-community-of-practice/introduction_to_RAP/levels_of_RAP/#gold-rap---analysis-as-a-product "Gold RAP")
[![Python: 3.9 | 3.10 | 3.11 | 3.12](https://img.shields.io/badge/Python-3.9%20%7C%203.10%20%7C%203.11%20%7C%203.12-blue.svg)](https://www.python.org/downloads/ "Python 3.9, 3.10, 3.11, 3.12")
[![Code Style: Ruff](https://img.shields.io/badge/Code%20Style-Ruff-D7FF64.svg)](https://github.com/astral-sh/ruff)
[![Linting: Ruff](https://img.shields.io/badge/Linting-Ruff-red.svg)](https://github.com/astral-sh/ruff)
[![Testing: tox](https://img.shields.io/badge/Testing-tox-green.svg)](https://tox.readthedocs.io/)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](https://github.com/pre-commit/pre-commit)
[![licence: MIT](https://img.shields.io/badge/Licence-MIT-yellow.svg)](https://opensource.org/licenses/MIT "MIT License")
[![licence: OGL3](https://img.shields.io/badge/Licence-OGL3-darkgrey "licence: Open Government Licence 3")](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)
[![Tests and Linting](https://github.com/nhsengland/gavel/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/nhsengland/gavel/actions/workflows/ci.yml)
[![Documentation build with Material for MkDocs](https://img.shields.io/badge/Material_for_MkDocs-526CFE?style=for-the-badge&logo=MaterialForMkDocs&logoColor=white)](https://squidfunk.github.io/mkdocs-material/)

**GAVEL** (Guided Approval & Validation Engine with Logic) is a Python package for validating dataframe values against configurable rule chains. Each value is assigned a status (approve/reject/review), confidence score, and interpretable reasoning.

## Features

- **Rule-based validation**: Apply sequential rules to validate data
- **Multiple rule types**: Allowlist, Blocklist, Regex, Fuzzy matching, and Custom rules
- **Flexible evaluation**: Evaluate single values, lists, pandas Series, or entire DataFrames
- **Detailed results**: Get status, confidence scores, and explanatory comments for each evaluation
- **Batch processing**: Process multiple columns efficiently
- **Type-safe**: Full type hints for better IDE support
- **Well-tested**: Comprehensive test suite with 94% coverage

## Installation

### Using UV (Recommended)

[UV](https://github.com/astral-sh/uv) is a fast Python package manager. Install directly from GitHub:

```bash
# Install UV if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install GAVEL from GitHub
uv pip install git+https://github.com/nhsengland/gavel.git
```

### Using pip

Install directly from GitHub:

```bash
pip install git+https://github.com/nhsengland/gavel.git
```

### Development Installation

For contributing or development:

```bash
# Clone the repository
git clone https://github.com/nhsengland/gavel.git
cd gavel

# Install with all dependencies
uv sync --all-extras
```

## Quick Start

```python
import pandas as pd
from gavel import RuleEngine, AllowlistRule, BlocklistRule

# Create a rule engine
engine = RuleEngine([
    AllowlistRule(['apple', 'banana', 'orange'], name="Approved Fruits"),
    BlocklistRule(['poison', 'toxic'], name="Banned Substances"),
])

# Evaluate a single value
result = engine.evaluate_value('apple')
print(f"Status: {result.status.value}")  # Status: approve
print(f"Comment: {result.comment}")      # Comment: Exact match in allowlist

# Evaluate a DataFrame column
df = pd.DataFrame({'fruit': ['apple', 'banana', 'poison', 'grape']})
batch_result = engine.evaluate_column(df['fruit'])

# Get summary
print(batch_result.summary())
# {'approve': 2, 'reject': 1, 'review': 1}

# Convert to DataFrame for inspection
results_df = batch_result.to_dataframe()
print(results_df)
```

## Documentation

Full documentation is available at [https://nhsengland.github.io/gavel/](https://nhsengland.github.io/gavel/)

### Rule Types

#### AllowlistRule

Approves values that exactly match items in the allowlist.

```python
from gavel import AllowlistRule

rule = AllowlistRule(
    allowed_values=['apple', 'banana', 'orange'],
    name="Approved Fruits",
    case_sensitive=False  # Optional: default is True
)
```

#### BlocklistRule

Rejects values that exactly match items in the blocklist.

```python
from gavel import BlocklistRule

rule = BlocklistRule(
    blocked_values=['poison', 'toxic'],
    name="Banned Substances",
    case_sensitive=False  # Optional: default is True
)
```

#### RegexRule

Matches values against a regular expression pattern.

```python
from gavel import RegexRule, Status

# Approve emails
rule = RegexRule(
    pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$',
    action=Status.APPROVE,
    name="Email Validator"
)

# Reject numbers only
rule = RegexRule(
    pattern=r'^\d+$',
    action=Status.REJECT,
    name="Numbers Only"
)
```

#### FuzzyMatchRule

Performs fuzzy string matching against allowlist and blocklist.

```python
from gavel import FuzzyMatchRule

rule = FuzzyMatchRule(
    allowed_values=['apple', 'banana'],
    blocked_values=['poison'],
    threshold_approve=0.95,  # High confidence approval
    threshold_review=0.75,   # Medium confidence review
    name="Fuzzy Check"
)
```

**Note**: The current implementation uses a simple placeholder fuzzy matching algorithm. For production use, consider integrating a dedicated fuzzy matching library like `rapidfuzz` or `thefuzz`.

#### CustomRule

Execute custom validation logic via a callable function.

```python
from gavel import CustomRule, EvaluationResult, Status

def length_validator(value):
    if len(str(value)) <= 5:
        return EvaluationResult(
            value=value,
            status=Status.APPROVE,
            confidence=1.0,
            comment="Value is short enough",
            rule_name="LengthCheck"
        )
    return None  # Pass to next rule

rule = CustomRule(func=length_validator, name="LengthCheck")
```

### RuleEngine

The `RuleEngine` orchestrates rule evaluation.

```python
from gavel import RuleEngine, Status

engine = RuleEngine(
    rules=[rule1, rule2, rule3],
    default_status=Status.REVIEW  # Default if no rule matches
)

# Evaluate single value
result = engine.evaluate_value("test")

# Evaluate list
batch_result = engine.evaluate_column(['val1', 'val2', 'val3'])

# Evaluate pandas Series
batch_result = engine.evaluate_column(df['column_name'])

# Evaluate entire DataFrame
results = engine.evaluate_dataframe(df, columns=['col1', 'col2'])
```

### Evaluation Results

#### EvaluationResult

Result for a single value evaluation.

- `value`: The evaluated value
- `status`: Status enum (APPROVE, REJECT, or REVIEW)
- `confidence`: Confidence score (0.0 to 1.0)
- `comment`: Explanatory comment
- `rule_name`: Name of the rule that made the decision
- `metadata`: Optional additional information

#### BatchEvaluationResult

Collection of results for multiple values.

```python
batch_result = engine.evaluate_column(values)

# Get summary counts
summary = batch_result.summary()
# {'approve': 10, 'reject': 5, 'review': 3}

# Convert to DataFrame
df = batch_result.to_dataframe()
```

## Development

### Setup

```bash
# Using UV
uv sync --all-extras

# Install pre-commit hooks
uv run pre-commit install
```

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=gavel --cov-report=term-missing

# Run specific test file
uv run pytest tests/test_rules.py -v
```

### Code Quality

```bash
# Run ruff linting
uv run ruff check

# Run ruff formatting
uv run ruff format

# Run pre-commit on all files
uv run pre-commit run --all-files
```

### Using Tox

```bash
# Test across multiple Python versions
tox

# Run specific environment
tox -e py312
tox -e lint
tox -e coverage
```

## Examples

See the `examples/` directory for comprehensive examples:

```bash
uv run python examples/basic_usage.py
```

For more examples, visit the [documentation](https://nhsengland.github.io/gavel/examples/).

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and linting (`uv run pytest && uv run ruff check`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## About

This package is developed and maintained by the NHS England Data Science and Applied AI Team.

For questions or support, please contact [datascience@nhs.net](mailto:datascience@nhs.net)

## Links

- [Documentation](https://nhsengland.github.io/gavel/)
- [Issue Tracker](https://github.com/nhsengland/gavel/issues)
- [Changelog](CHANGELOG.md)
- [NHS England Data Science](https://nhsengland.github.io/datascience/)

--------

## Licence

Unless stated otherwise, the codebase is released under the [MIT Licence](./LICENSE). This covers both the codebase and any sample code in the documentation.

HTML and Markdown documentation is © Crown copyright and available under the terms of the [Open Government 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) licence.
