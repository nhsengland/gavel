# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2025-10-30

### Added

- Initial stable release of GAVEL (Guided Approval & Validation Engine with Logic)
- Core `Rule` abstract base class for creating validation rules
- Built-in rule implementations:
    - `AllowlistRule`: Exact match validation against approved values
    - `BlocklistRule`: Exact match rejection against banned values
    - `FuzzyMatchRule`: Fuzzy string matching with configurable thresholds
    - `RegexRule`: Regular expression pattern matching
    - `CustomRule`: User-defined validation logic via callable functions
- `RuleEngine` orchestrator for sequential rule chain evaluation
- Data models:
    - `Status` enum with APPROVE, REJECT, and REVIEW states
    - `EvaluationResult` dataclass for single value validation results
    - `BatchEvaluationResult` for collections of validation results
- Multi-format evaluation support:
    - Single value evaluation
    - List evaluation
    - Pandas Series evaluation
    - Full DataFrame evaluation with multiple columns
- Result aggregation and reporting:
    - Summary statistics (counts by status)
    - DataFrame conversion for detailed inspection
    - Individual result iteration
- Comprehensive test suite:
    - 38 tests with 100% passing rate
    - 94% code coverage
    - Tests for all rule types and evaluation methods
- Full type hints throughout the codebase
- Documentation:
    - README with usage examples
    - MkDocs website with API reference
    - Inline docstrings with NumPy style formatting
    - Example scripts in `examples/` directory
- Development tooling:
    - UV package manager support
    - Pre-commit hooks with Ruff linter and formatter
    - Tox configuration for multi-version testing (Python 3.9-3.12)
    - GitHub Actions CI/CD pipeline
    - Code quality checks and automated testing

### Dependencies

- Python 3.9 or higher
- pandas >= 2.0.0
- numpy >= 1.24.0

[Unreleased]: https://github.com/nhsengland/gavel/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/nhsengland/gavel/releases/tag/v1.0.0
