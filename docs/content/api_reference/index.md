# API Reference

Complete API documentation for GAVEL.

## Core Components

### [Models](models.md)

Data models and enums used throughout GAVEL:

- `Status`: Enumeration for validation outcomes
- `EvaluationResult`: Result of evaluating a single value
- `BatchEvaluationResult`: Collection of evaluation results

### [Core](core.md)

Base classes and abstract interfaces:

- `Rule`: Abstract base class for all validation rules

### [Rules](rules.md)

Built-in rule implementations:

- `AllowlistRule`: Exact match against allowlist
- `BlocklistRule`: Exact match against blocklist  
- `FuzzyMatchRule`: Fuzzy string matching
- `RegexRule`: Regular expression pattern matching
- `CustomRule`: User-defined validation logic

### [Engine](engine.md)

Rule orchestration and evaluation:

- `RuleEngine`: Main orchestrator for applying rule chains

## Quick Navigation

- [Getting Started](../getting_started.md)
- [Usage Guide](../usage/index.md)
- [Examples](../examples.md)
- [Contributing](../contributing.md)
