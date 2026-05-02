# Getting Started

## Installation

### Prerequisites
- Python 3.9 or higher
- pip or conda

### Development Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/ml-econometrics.git
cd ml-econometrics

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install package in editable mode
pip install -e .

# For development tools
pip install -e ".[dev]"

# For all features
pip install -e ".[timeseries,dev,docs,agent]"
```

## Your First Analysis

### 1. Load Data

```python
import pandas as pd
from ml_econometrics.utils import data_handling

# Load your data
df = pd.read_csv('your_data.csv', index_col='date', parse_dates=True)

# Clean missing values
df_clean = data_handling.clean_missing_values(df, method='forward_fill')

# Normalize features
df_normalized = data_handling.normalize_features(df_clean)
```

### 2. Time Series Forecasting

```python
from ml_econometrics import timeseries

# TODO: Time series forecasting example
```

### 3. Econometric Modeling

```python
from ml_econometrics import econometrics

# TODO: Econometric modeling example
```

### 4. Machine Learning

```python
from ml_econometrics import ml

# TODO: Machine learning example
```

## Next Steps

- Check out the [examples](../examples/) directory
- Read the [API reference](api_reference.md)
- Explore [AI agent integration](agents_setup.md)
- Run the Jupyter notebooks in [docs/examples/](examples/)
