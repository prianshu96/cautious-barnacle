# API Reference

## Machine Learning (`ml_econometrics.ml`)

### Classifiers

```python
from ml_econometrics.ml.classifiers import ...
```

**TODO**: Add classifier implementations

### Regressors

```python
from ml_econometrics.ml.regressors import ...
```

**TODO**: Add regressor implementations

### Unsupervised Learning

```python
from ml_econometrics.ml.unsupervised import ...
```

**TODO**: Add unsupervised learning implementations

### Feature Engineering

```python
from ml_econometrics.ml.feature_engineering import ...
```

**TODO**: Add feature engineering utilities

---

## Time Series (`ml_econometrics.timeseries`)

### Forecasting

```python
from ml_econometrics.timeseries.forecasting import ...
```

**TODO**: Add forecasting models

### Decomposition

```python
from ml_econometrics.timeseries.decomposition import ...
```

**TODO**: Add decomposition methods

### Analysis

```python
from ml_econometrics.timeseries.analysis import ...
```

**TODO**: Add analysis utilities

### Preprocessing

```python
from ml_econometrics.timeseries.preprocessing import ...
```

**TODO**: Add preprocessing utilities

---

## Econometrics (`ml_econometrics.econometrics`)

### Models

```python
from ml_econometrics.econometrics.models import ...
```

**TODO**: Add econometric models

### Estimation

```python
from ml_econometrics.econometrics.estimation import ...
```

**TODO**: Add estimation methods

### Analysis

```python
from ml_econometrics.econometrics.analysis import ...
```

**TODO**: Add analysis tools

---

## Utilities (`ml_econometrics.utils`)

### Data Handling

```python
from ml_econometrics.utils.data_handling import (
    load_data,
    clean_missing_values,
    normalize_features,
    resample_timeseries,
)
```

[See module documentation](../ml_econometrics/utils/data_handling.py)

### Validators

```python
from ml_econometrics.utils.validators import (
    validate_timeseries,
    check_stationarity,
    check_multicollinearity,
    validate_assumptions,
)
```

[See module documentation](../ml_econometrics/utils/validators.py)

---

## Agents (`ml_econometrics.agents`)

### Tool Registry

```python
from ml_econometrics.agents import tools_registry

registry = tools_registry.get_registry()

# Register a tool
@tools_registry.register_tool(
    name="my_tool",
    description="Tool description",
    category="ml"
)
def my_tool(param1: str) -> str:
    """Tool implementation."""
    pass

# Get tool schema for LLM function calling
schema = registry.get_tool_schema("my_tool")

# Export all schemas
all_schemas = registry.export_schemas()
```

[See module documentation](../ml_econometrics/agents/tools_registry.py)
