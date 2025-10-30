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

**GAVEL** (Guided Approval & Validation Engine with Logic) is a Python package that validates dataframe values against rule chains, assigning each a status (approve/reject/review), confidence score, and interpretable reasoning.

## Features

- **Rule-based validation**: Apply sequential rules to validate data
- **Multiple rule types**: Allowlist, Blocklist, Regex, Fuzzy matching, and Custom rules
- **Flexible evaluation**: Evaluate single values, lists, pandas Series, or entire DataFrames
- **Detailed results**: Get status, confidence scores, and explanatory comments for each evaluation
- **Batch processing**: Process multiple columns efficiently
- **Type-safe**: Full type hints for better IDE support
- **Well-tested**: Comprehensive test suite with 94% coverage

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
```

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

## Documentation Structure

- **[Getting Started](getting_started.md)**: Installation and setup
- **[Usage Guide](usage/index.md)**: Comprehensive usage examples
- **[Examples](examples.md)**: Real-world use cases
- **[API Reference](api_reference/index.md)**: Complete API documentation
- **[Contributing](contributing.md)**: How to contribute

## Use Cases

- **Data Quality**: Validate incoming data against approved values
- **Data Governance**: Apply organizational rules to datasets
- **Data Cleaning**: Identify and flag problematic values
- **ETL Pipelines**: Validate data transformations
- **Data Auditing**: Track and explain validation decisions

## NHS England

This package is developed and maintained by the NHS England Data Science and Applied AI Team.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Quick Links

- [GitHub Repository](https://github.com/nhsengland/gavel)
- [Issue Tracker](https://github.com/nhsengland/gavel/issues)
- [NHS England Data Science](https://nhsengland.github.io/datascience/)
