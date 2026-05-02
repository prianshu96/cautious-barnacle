# Development Setup Guide

## Prerequisites

- Python 3.9 or higher
- Git
- pip or conda package manager
- Virtual environment tool (venv or conda)

## Initial Setup

### 1. Clone and Environment Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/ml-econometrics.git
cd ml-econometrics

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Upgrade pip
pip install --upgrade pip
```

### 2. Install Dependencies

```bash
# Install in development mode with all extras
pip install -e ".[dev,timeseries,docs,agent]"

# Or install requirements files separately
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 3. Verify Installation

```bash
# Run a simple import test
python -c "import ml_econometrics; print(f'Version: {ml_econometrics.__version__}')"

# Run tests
pytest tests/ -v

# Check code quality
flake8 ml_econometrics --count --select=E9,F63,F7,F82 --show-source --statistics
```

## Development Workflow

### Code Quality Standards

Before committing code:

```bash
# Format code with Black
black ml_econometrics tests

# Sort imports with isort
isort ml_econometrics tests

# Lint code
flake8 ml_econometrics tests

# Type check
mypy ml_econometrics

# Run tests with coverage
pytest --cov=ml_econometrics --cov-report=html tests/
```

### Pre-commit Hook (Optional)

```bash
# Install pre-commit
pip install pre-commit

# Create .pre-commit-config.yaml (optional) and install hooks
pre-commit install
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_utils.py

# Run with coverage report
pytest --cov=ml_econometrics --cov-report=term-missing tests/

# Run with verbose output
pytest -v --tb=short tests/

# Run specific test function
pytest tests/test_utils.py::TestDataHandling::test_load_data -v
```

### Building Documentation

```bash
# Build HTML documentation
cd docs
sphinx-build -b html . _build

# Serve documentation locally
python -m http.server --directory _build 8000
# Visit http://localhost:8000
```

### Running Jupyter Notebooks

```bash
# Start Jupyter
jupyter notebook

# Or use Jupyter Lab
jupyter lab
```

## Adding New Features

### 1. Create Module File

Place new implementations in appropriate submodule:
- ML models → `ml_econometrics/ml/`
- Time series → `ml_econometrics/timeseries/`
- Econometrics → `ml_econometrics/econometrics/`
- Utilities → `ml_econometrics/utils/`

### 2. Write Implementation

Follow the template:

```python
"""Module docstring explaining purpose."""

from typing import Optional, Union
import numpy as np
import pandas as pd


def my_function(
    data: pd.DataFrame,
    param1: str = "default",
    param2: Optional[int] = None
) -> dict:
    """
    Short description.
    
    Longer description if needed.
    
    Parameters
    ----------
    data : pd.DataFrame
        Description of parameter
    param1 : str, default='default'
        Description
    param2 : int, optional
        Description
        
    Returns
    -------
    dict
        Description of return value
        
    Examples
    --------
    >>> result = my_function(data)
    >>> print(result)
    
    Notes
    -----
    Any relevant implementation notes.
    
    References
    ----------
    Citation if applicable.
    """
    # Implementation
    pass
```

### 3. Add Tests

Create test file in `tests/test_module.py`:

```python
import pytest
import numpy as np
import pandas as pd
from ml_econometrics.module import my_function


class TestMyFunction:
    """Test my_function."""
    
    def test_basic_functionality(self):
        """Test basic behavior."""
        # Setup
        data = pd.DataFrame(...)
        
        # Execute
        result = my_function(data)
        
        # Assert
        assert isinstance(result, dict)
        assert "key" in result
    
    def test_edge_cases(self):
        """Test edge cases."""
        pass
    
    def test_error_handling(self):
        """Test error handling."""
        with pytest.raises(ValueError):
            my_function(invalid_data)
```

### 4. Register Tool (if applicable)

For agent-accessible functions:

```python
from ml_econometrics.agents import tools_registry

@tools_registry.register_tool(
    name="my_function",
    description="Clear description for LLM",
    category="ml"  # or "timeseries", "econometrics", "utils"
)
def my_function(data: pd.DataFrame, param1: str = "default") -> dict:
    """Implementation..."""
    pass
```

### 5. Update Documentation

- Add docstring to module `__init__.py`
- Update API reference in `docs/api_reference.md`
- Add example in `docs/examples/` if significant

### 6. Commit and Test

```bash
# Run full test suite and linting
pytest --cov=ml_econometrics tests/
black ml_econometrics tests
isort ml_econometrics tests
flake8 ml_econometrics tests
mypy ml_econometrics

# Commit
git add .
git commit -m "feat: add my_function for [purpose]"
```

## Agent Integration Development

### Adding Agent Tools

```python
from ml_econometrics.agents import tools_registry

# Register a tool
@tools_registry.register_tool(
    name="analyze_data",
    description="Analyze data distributions and summary statistics",
    category="utils"
)
def analyze_data(df: pd.DataFrame) -> dict:
    """Tool implementation with clear parameter types."""
    return {
        "mean": df.mean().to_dict(),
        "std": df.std().to_dict(),
        "shape": df.shape
    }

# Get registry
registry = tools_registry.get_registry()

# Export schemas for agent
schemas = registry.export_schemas()
```

### Testing Agent Workflows

```python
# agent_test.py
from ml_econometrics.agents import tools_registry
import json

registry = tools_registry.get_registry()

# Get tool info
print(registry.list_tools())
print(registry.get_tool_schema("my_tool"))

# Execute tool
tool = registry.get_tool("my_tool")
result = tool(param1="value")
print(json.dumps(result, indent=2))
```

## Common Tasks

### Add New Dependency

```bash
# Add to requirements or pyproject.toml
pip install package_name

# Update requirements.txt
pip freeze > requirements.txt

# Or manually edit pyproject.toml:
# [project]
# dependencies = [
#     "existing>=1.0",
#     "new_package>=2.0",
# ]
```

### Create Release

```bash
# Update version in ml_econometrics/__init__.py and pyproject.toml
# Create tag
git tag v0.2.0

# Build distribution
python -m build

# Upload to PyPI
twine upload dist/*
```

### Debug Issues

```bash
# Run with Python debugger
python -m pdb -c "from ml_econometrics import ml; ml.my_function()"

# IPython debugger
%pdb on  # In Jupyter

# Print debug info
import sys
print(f"Python version: {sys.version}")
print(f"Package version: {ml_econometrics.__version__}")
```

## IDE Setup

### VS Code

Install extensions:
- Python
- Pylance
- Jupyter
- Black Formatter

`.vscode/settings.json`:

```json
{
    "python.linting.enabled": true,
    "python.linting.flake8Enabled": true,
    "python.formatting.provider": "black",
    "[python]": {
        "editor.formatOnSave": true,
        "editor.codeActionsOnSave": {
            "source.organizeImports": true
        }
    }
}
```

### PyCharm

- Set Python interpreter to venv
- Enable Black formatter
- Configure pytest as test runner

## Troubleshooting

### Virtual Environment Issues

```bash
# Recreate venv
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -e ".[dev,agent]"
```

### Import Errors

```bash
# Reinstall package in editable mode
pip install -e . --force-reinstall

# Clear Python cache
find . -type d -name __pycache__ -exec rm -r {} +
find . -type f -name "*.pyc" -delete
```

### Test Failures

```bash
# Run specific test with detailed output
pytest tests/test_file.py::TestClass::test_method -vvv --tb=long

# Run with print statements
pytest -s tests/test_file.py
```

## Resources

- [Python Packaging Guide](https://packaging.python.org/)
- [pytest Documentation](https://docs.pytest.org/)
- [NumPy/Pandas Documentation](https://pandas.pydata.org/)
- [Sphinx Documentation](https://www.sphinx-doc.org/)
- [Type Hints PEP 484](https://www.python.org/dev/peps/pep-0484/)
