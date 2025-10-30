# Contributing to GAVEL

Thank you for considering contributing to GAVEL! This document provides guidelines for contributing.

## Development Setup

### Prerequisites

- Python 3.9 or higher
- UV package manager (recommended)
- Git

### Setup Steps

### Fork and clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/gavel.git
cd gavel
```

### Install dependencies

```bash
uv sync --all-extras
```

### Install pre-commit hooks

```bash
uv run pre-commit install
```

### Verify installation

```bash
uv run pytest
uv run ruff check
```

## Development Workflow

### 1. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

### 2. Make Changes

- Write your code in the `gavel/` directory
- Add tests in the `tests/` directory
- Update documentation as needed

### 3. Run Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=gavel --cov-report=term-missing

# Run specific test file
uv run pytest tests/test_rules.py -v
```

### 4. Check Code Quality

```bash
# Lint code
uv run ruff check

# Format code
uv run ruff format

# Run pre-commit on all files
uv run pre-commit run --all-files
```

### 5. Commit Changes

```bash
git add .
git commit -m "feat: add new feature"
# or
git commit -m "fix: resolve bug in validation"
```

**Commit Message Format:**
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `test:` Test changes
- `refactor:` Code refactoring
- `style:` Code style changes
- `chore:` Build/tooling changes

### 6. Push and Create PR

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub.

## Code Standards

### Code Style

- Follow PEP 8 guidelines
- Use type hints throughout
- Maximum line length: 100 characters
- Use descriptive variable names

### Documentation

- Add docstrings to all public classes and methods
- Use NumPy-style docstrings
- Update relevant documentation pages
- Add examples where appropriate

**Docstring Example:**

```python
def evaluate_value(self, value: Any) -> EvaluationResult:
    """
    Evaluate a single value through the rule chain.

    Parameters
    ----------
    value : Any
        The value to evaluate

    Returns
    -------
    EvaluationResult
        Result containing status, confidence, and explanation

    Examples
    --------
    >>> engine = RuleEngine([AllowlistRule(['apple'])])
    >>> result = engine.evaluate_value('apple')
    >>> result.status.value
    'approve'
    """
```

### Testing

- Write tests for all new features
- Aim for high code coverage (>90%)
- Use descriptive test names
- Include edge cases

**Test Example:**

```python
class TestNewFeature:
    """Tests for new feature."""

    def test_basic_functionality(self):
        """Test basic feature works correctly."""
        # Arrange
        engine = RuleEngine([AllowlistRule(['apple'])])
        
        # Act
        result = engine.evaluate_value('apple')
        
        # Assert
        assert result.status == Status.APPROVE
```

## Project Structure

```text
gavel/
├── gavel/                  # Main package code
│   ├── __init__.py        # Package exports
│   ├── core.py            # Base classes
│   ├── models.py          # Data models
│   ├── rules.py           # Rule implementations
│   └── engine.py          # Rule engine
├── tests/                 # Test suite
│   ├── test_core.py
│   ├── test_models.py
│   ├── test_rules.py
│   └── test_engine.py
├── docs/                  # Documentation
│   ├── mkdocs.yml
│   └── content/
├── examples/              # Example scripts
└── pyproject.toml        # Project metadata
```

## Adding New Features

### New Rule Type

1. Create rule class in `gavel/rules.py`
2. Inherit from `Rule` base class
3. Implement `evaluate()` method
4. Add docstring with examples
5. Export from `gavel/__init__.py`
6. Add tests in `tests/test_rules.py`
7. Document in `docs/content/usage/`

**Example:**

```python
class NewRule(Rule):
    """
    Description of new rule.
    
    Parameters
    ----------
    param1 : type
        Description
    
    Examples
    --------
    >>> rule = NewRule(param1='value')
    >>> result = rule.evaluate('test')
    """
    
    def __init__(self, param1: str, name: Optional[str] = None):
        super().__init__(name or "NewRule", stop_on_match=True)
        self.param1 = param1
    
    def evaluate(self, value: Any) -> Optional[EvaluationResult]:
        # Implementation
        pass
```

### Documentation Changes

Documentation is in `docs/content/`:

- **index.md**: Home page
- **getting_started.md**: Installation and quick start
- **usage/**: Usage guides for different features
- **examples.md**: Code examples
- **api_reference/**: Auto-generated API docs

Build and preview:

```bash
uv run mkdocs serve
```

Visit <http://127.0.0.1:8000>

## Pull Request Process

1. **Update documentation** - Add/update relevant docs
2. **Add tests** - Ensure good test coverage
3. **Run checks** - All tests and linting must pass
4. **Update CHANGELOG** - Add entry describing changes
5. **Create PR** - Provide clear description
6. **Respond to reviews** - Address feedback promptly

### PR Checklist

- [ ] Tests pass locally
- [ ] Code is formatted (ruff format)
- [ ] Linting passes (ruff check)
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] Commit messages follow convention
- [ ] PR description is clear

## Running Tests

### Run Full Test Suite

```bash
# All tests
uv run pytest

# With coverage
uv run pytest --cov=gavel --cov-report=html

# Specific test
uv run pytest tests/test_rules.py::TestAllowlistRule -v
```

### Multi-Version Testing

```bash
# Test all Python versions
tox

# Specific version
tox -e py39
tox -e py312

# Linting
tox -e lint

# Coverage
tox -e coverage
```

## Getting Help

- **Questions**: Open a [Discussion](https://github.com/nhsengland/gavel/discussions)
- **Bugs**: Open an [Issue](https://github.com/nhsengland/gavel/issues)
- **Security**: Email datascience@nhs.net

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Provide constructive feedback
- Focus on what is best for the community

## Recognition

Contributors will be recognized in:
- CHANGELOG.md
- GitHub contributors page
- Release notes

Thank you for contributing to GAVEL! 🎉
