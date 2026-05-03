# ML Econometrics Toolkit

A comprehensive Python package for machine learning, time series analysis, and econometric modeling. Designed for financial applications, quantitative analysis, and AI agent integration.

## Features

- **Machine Learning**: Custom implementations and wrappers for classification, regression, and unsupervised learning
- **Time Series**: Forecasting, decomposition, analysis, and preprocessing tools
- **Econometrics**: Statistical modeling, estimation, and hypothesis testing
- **Utilities**: Data handling, validation, and preprocessing utilities
- **AI Agent Ready**: Built-in tool registry and function calling support for agentic workflows

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/ml-econometrics.git
cd ml-econometrics

# Install in development mode
pip install -e .

# For development (testing, docs, linting)
pip install -e ".[dev]"

# For agent integration
pip install -e ".[agent]"
```

### Basic Usage

```python
import ml_econometrics as mle
from ml_econometrics.utils import data_handling, validators

# TODO: Add usage examples
```

## Documentation

- [Getting Started](docs/getting_started.md)
- [API Reference](docs/api_reference.md)
- [Architecture](docs/architecture.md)
- [Examples](docs/examples/)
- [AI Agents Setup](docs/agents_setup.md)

## Use Cases

- Stock market prediction and analysis
- Pricing framework design
- Economic forecasting
- Risk modeling
- Portfolio optimization
- Quantitative research

## Project Structure

```
ml_econometrics/
├── ml/               # Machine learning tools
│   ├── classifiers/          # classification algorithms
│   ├── regressors/           # regression models
│   ├── unsupervised/         # clustering and latent models
│   ├── feature_engineering/  # feature generation and selection
│   ├── foundations.py        # probability, statistics, and optimization
│   └── deep_learning.py      # neural networks, transformers, and sequence models
├── timeseries/       # Time series analysis
│   ├── forecasting.py        # ARIMA, exponential smoothing, neural forecasting
│   ├── decomposition.py      # STL, seasonal decomposition, state space components
│   ├── analysis.py           # ACF, PACF, stationarity, and diagnostics
│   ├── preprocessing.py      # differencing, scaling, missing values
│   ├── state_space.py        # state space models and Kalman smoothing
│   ├── kalman.py             # Kalman filter and initialization
│   ├── nonlinear.py          # EKF, UKF, particle filtering, non-Gaussian models
│   └── diagnostics.py        # forecast error tests, outlier detection
├── econometrics/     # Econometric models
│   ├── fundamentals.py       # conditional expectations and asymptotic theory
│   ├── linear.py             # OLS, IV, robust inference, and single-equation models
│   ├── systems.py            # system OLS, GLS, SUR, and 3SLS
│   ├── panel.py              # fixed effects, random effects, and panel estimators
│   ├── nonlinear.py          # M-estimation, MLE, GMM, and minimum distance
│   ├── causality.py          # treatment effects, IV, and causal estimands
│   ├── count.py              # Poisson, negative binomial, and count regression
│   ├── duration.py           # hazard models and duration analysis
│   ├── models.py             # model wrappers and shared structures
│   ├── estimation.py         # general estimation utilities
│   └── analysis.py           # diagnostic tests and specification checks
├── pipelines/        # Decision-system pipelines for end-to-end workflows
│   ├── pricing.py            # pricing optimization and simulation
│   ├── forecasting.py        # demand and planning forecasting pipelines
│   └── elasticity.py         # elasticity estimation and demand response
├── utils/            # Utilities
└── agents/           # AI agent integration
tests/               # Test suite
docs/                # Documentation
examples/            # Example scripts
config/              # Configuration files
```

## Development

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

### Running Tests

```bash
pytest
pytest --cov=ml_econometrics
```

### Code Quality

```bash
black .
isort .
flake8 .
mypy ml_econometrics
```

## License

MIT

## Citation

If you use this toolkit in your research, please cite it as:

```
@software{ml_econometrics_2024,
  title = {ML Econometrics Toolkit},
  author = {Prianshu Chatterjee},
  year = {2024},
  url = {https://github.com/yourusername/ml-econometrics}
}
```
