# Quick Reference Guide

## Project Overview

This is a comprehensive ML/Econometrics/Time Series toolkit designed for:
- Financial analysis and stock prediction
- Quantitative research and pricing frameworks
- Econometric modeling
- Time series forecasting
- **AI agent integration** - all tools can be called by LLMs

## Directory Structure

```
cautious-barnacle/
├── ml_econometrics/              # Main package
│   ├── __init__.py
│   ├── ml/                       # Machine Learning
│   │   ├── classifiers.py
│   │   ├── regressors.py
│   │   ├── unsupervised.py
│   │   └── feature_engineering.py
│   ├── timeseries/               # Time Series
│   │   ├── forecasting.py
│   │   ├── decomposition.py
│   │   ├── analysis.py
│   │   └── preprocessing.py
│   ├── econometrics/             # Econometrics
│   │   ├── models.py
│   │   ├── estimation.py
│   │   └── analysis.py
│   ├── utils/                    # Utilities
│   │   ├── data_handling.py
│   │   └── validators.py
│   └── agents/                   # AI Agent Integration ⭐
│       └── tools_registry.py
├── tests/                        # Test Suite
│   ├── conftest.py
│   ├── test_ml.py
│   ├── test_timeseries.py
│   ├── test_econometrics.py
│   └── test_utils.py
├── docs/                         # Documentation
│   ├── getting_started.md
│   ├── api_reference.md
│   ├── architecture.md
│   ├── agents_setup.md
│   └── examples/
├── examples/                     # Example Scripts
│   ├── stock_prediction_example.py
│   └── pricing_framework_example.py
├── config/                       # Configuration Files
│   ├── agent_config.yaml         # Agent settings
│   └── tool_definitions.yaml     # Tool specifications
├── README.md                     # Project overview
├── ROADMAP.md                    # Development roadmap
├── DEV_SETUP.md                  # Development guide
├── CONTRIBUTING.md               # Contribution guidelines
├── pyproject.toml                # Python project config
├── setup.py                      # Installation script
├── requirements.txt              # Dependencies
└── requirements-dev.txt          # Dev dependencies
```

## Quick Start

### 1. Install

```bash
cd cautious-barnacle
python -m venv venv
source venv/bin/activate
pip install -e ".[dev,agent]"
```

### 2. Run Tests

```bash
pytest tests/
```

### 3. Use Package

```python
import ml_econometrics as mle
from ml_econometrics.utils import data_handling, validators
from ml_econometrics import timeseries, econometrics, ml

# Load and clean data
df = data_handling.load_data("data.csv")
df = data_handling.clean_missing_values(df)

# Validate assumptions
is_stationary, pvalue = validators.check_stationarity(df['price'])

# Forecast
forecast = timeseries.forecasting.forecast_timeseries(df['price'], periods=20)

# Analyze
analysis = econometrics.models.fit_ols_model(y=df['target'], X=df[['feature1', 'feature2']])
```

### 4. Use with AI Agents

```python
from ml_econometrics.agents import tools_registry

# Get all available tools
registry = tools_registry.get_registry()
tools = registry.list_tools()

# Export for LLM function calling
schemas = registry.export_schemas()

# See docs/agents_setup.md for integration with Claude, GPT-4, etc.
```

## Module Organization

### `ml_econometrics.ml` - Machine Learning
- Classification algorithms
- Regression models
- Unsupervised learning
- Feature engineering

**Use for:** Predictive modeling, pattern recognition, clustering

### `ml_econometrics.timeseries` - Time Series
- Forecasting (ARIMA, Prophet, etc.)
- Decomposition (STL, seasonal)
- Analysis (ACF, PACF)
- Preprocessing

**Use for:** Stock prices, economic indicators, any temporal data

### `ml_econometrics.econometrics` - Econometrics
- Statistical models (OLS, GLM, etc.)
- Estimation methods (MLE, GMM)
- Diagnostic tests
- Hypothesis testing

**Use for:** Economic analysis, policy evaluation, financial modeling

### `ml_econometrics.utils` - Utilities
- Data loading and cleaning
- Feature normalization
- Data validation
- Assumption checking

**Use for:** Data preparation and quality assurance

### `ml_econometrics.agents` - AI Agent Integration ⭐
- Tool registry and discovery
- Function calling support
- Schema generation for LLMs
- Tool composition

**Use for:** Agentic AI workflows, LLM function calling

## Key Design Principles

1. **Modular**: Use any module independently
2. **Compatible**: Follows scikit-learn conventions (fit/predict)
3. **Agent-Ready**: All tools exportable for AI function calling
4. **Extensible**: Easy to add custom implementations
5. **Well-Documented**: Comprehensive docstrings and examples

## Common Workflows

### Stock Price Prediction

```python
# See examples/stock_prediction_example.py
from ml_econometrics import timeseries, utils

prices = utils.data_handling.load_data("AAPL.csv")
is_stationary = utils.validators.check_stationarity(prices['Close'])

if not is_stationary:
    prices['Close'] = prices['Close'].diff().dropna()

forecast = timeseries.forecasting.forecast_timeseries(
    prices['Close'],
    periods=20
)
```

### Pricing Framework

```python
# See examples/pricing_framework_example.py
from ml_econometrics.examples import pricing_framework_example

framework = pricing_framework_example.PricingFramework(features, prices)
framework.prepare_data()
results = framework.fit_econometric_model()
predictions = framework.price_assets(new_features)
```

### Agentic Workflow

```python
# AI agent can automatically:
# 1. Load data
# 2. Check stationarity
# 3. Handle non-stationarity
# 4. Fit ARIMA model
# 5. Generate forecast
# 6. Calculate confidence intervals
# 7. Return results

# See docs/agents_setup.md for full integration examples
```

## File Purpose Reference

| File | Purpose |
|------|---------|
| `pyproject.toml` | Project metadata, dependencies, build config |
| `setup.py` | Installation script |
| `requirements.txt` | Production dependencies |
| `requirements-dev.txt` | Development dependencies |
| `.gitignore` | Git ignore patterns |
| `ROADMAP.md` | Development roadmap and milestones |
| `DEV_SETUP.md` | Detailed development setup guide |
| `CONTRIBUTING.md` | Contribution guidelines |
| `README.md` | Project overview and quick start |
| `config/agent_config.yaml` | Agent configuration |
| `config/tool_definitions.yaml` | Tool specifications for LLMs |
| `docs/agents_setup.md` | ⭐ Guide to AI agent integration |

## Next Steps

1. **Read** [README.md](README.md) for overview
2. **Setup** using [DEV_SETUP.md](DEV_SETUP.md)
3. **Learn** from [docs/getting_started.md](docs/getting_started.md)
4. **Explore** examples in [examples/](examples/)
5. **Integrate** with agents via [docs/agents_setup.md](docs/agents_setup.md)
6. **Develop** following [CONTRIBUTING.md](CONTRIBUTING.md)
7. **Plan** using [ROADMAP.md](ROADMAP.md)

## Tips

- Start with utility functions in `utils/` to clean and validate data
- Build custom tools and register them with `@register_tool` decorator
- Export all tool schemas for your LLM platform
- Check `examples/` for working workflows
- Run tests frequently: `pytest --cov`
- Format code: `black ml_econometrics && isort ml_econometrics`

## Getting Help

- Check [docs/api_reference.md](docs/api_reference.md) for API docs
- Review docstrings: `help(ml_econometrics.module.function)`
- Look at tests in `tests/` for usage examples
- Check [ROADMAP.md](ROADMAP.md) for development status

## Features You'll Develop

- ✅ Package structure (DONE)
- ✅ Documentation (DONE)
- ✅ Test framework (DONE)
- ✅ Agent integration scaffold (DONE)
- ⏳ Core implementations (IN PROGRESS)
  - Time series models
  - ML algorithms
  - Econometric models
  - Utility functions
- ⏳ Agent workflows (COMING SOON)
- ⏳ Advanced features (FUTURE)

---

**Ready to start?** Follow the setup in [DEV_SETUP.md](DEV_SETUP.md) and begin implementing! 🚀
