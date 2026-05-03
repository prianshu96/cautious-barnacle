# Architecture

## Package Structure

```
ml_econometrics/
├── ml/
│   ├── classifiers/          # Classification algorithms
│   ├── regressors/           # Regression models
│   ├── unsupervised/         # Clustering and latent factor models
│   ├── feature_engineering/  # Feature generation and selection
│   ├── foundations.py        # probability, statistics, and optimization foundations
│   └── deep_learning.py      # neural networks, transformers, and sequence models
│
├── timeseries/
│   ├── forecasting.py        # ARIMA, exponential smoothing, and forecasting interfaces
│   ├── decomposition.py      # STL, seasonal decomposition, and trend-cycle separation
│   ├── analysis.py           # ACF, PACF, stationarity tests, and diagnostics
│   ├── preprocessing.py      # Differencing, scaling, missing data handling
│   ├── state_space.py        # State space models and smoother interfaces
│   ├── kalman.py             # Kalman filter, smoother, and initialization
│   ├── nonlinear.py          # Nonlinear filtering, EKF, UKF, particle filtering
│   └── diagnostics.py        # Forecast error tests, outlier detection, structural breaks
│
├── econometrics/
│   ├── fundamentals.py       # Conditional expectations, asymptotics, and projections
│   ├── linear.py             # OLS, IV, score tests, and heteroskedasticity-robust inference
│   ├── systems.py            # System OLS, GLS, SUR, and 3SLS estimation
│   ├── panel.py              # Fixed/re random effects, first differencing, Hausman tests
│   ├── nonlinear.py          # M-estimation, MLE, GMM, and minimum distance estimation
│   ├── causality.py          # Treatment effect estimation, IV, propensity scores
│   ├── count.py              # Poisson, negative binomial, and fractional logit models
│   ├── duration.py           # Hazard models, survival analysis, and duration estimation
│   ├── models.py             # Shared model interfaces and wrappers
│   ├── estimation.py         # Estimation utilities and common solvers
│   └── analysis.py           # Diagnostic tests, specification checks, and inference
│
├── pipelines/
│   ├── pricing.py            # Pricing optimization and simulation
│   ├── forecasting.py        # Demand and planning forecasting pipelines
│   └── elasticity.py         # Elasticity estimation and demand response
│
├── utils/
│   ├── data_handling.py      # Load, clean, and transform data
│   └── validators.py         # Data validation and assumption checks
│
└── agents/
    ├── tools_registry.py     # AI agent tool registration and management
    └── agent.py              # Decision-agent facade that calls pipelines
```

## Design Principles

### 1. Modularity
- Each module is independent and can be used standalone
- Clear separation of concerns between submodules

### 2. Extensibility
- Easy to add new models and algorithms
- Wrapper-based design for external libraries
- Custom implementations alongside wrappers

### 3. Consistency
- Uniform API across modules
- Compatible with scikit-learn conventions (fit/predict/transform)
- Type hints for all functions

### 4. Agent-Ready
- Built-in tool registry for LLM function calling
- Automatic schema generation for function parameters
- Easy integration with agentic workflows

## Data Flow

```
Raw Data
   ↓
[Data Handling] → Clean, Normalize, Resample
   ↓
[Validators] → Check assumptions, stationarity, multicollinearity
   ↓
[ML/TimeSeries/Econometrics] → Model training and inference
   ↓
[Results & Evaluation]
```

## Integration with AI Agents

The package is designed to work seamlessly with AI agents:

1. **Tool Registration**: Expose functions as tools using the `@register_tool` decorator
2. **Schema Generation**: Automatically generate JSON schemas for function parameters
3. **Function Calling**: Agents can call registered tools via standardized interfaces
4. **State Management**: Tools operate on data passed by the agent

Example:

```python
from ml_econometrics.agents import tools_registry

@tools_registry.register_tool(
    name="forecast_timeseries",
    description="Forecast future values using ARIMA model",
    category="timeseries"
)
def forecast_timeseries(data: pd.DataFrame, periods: int) -> dict:
    """Forecast implementation."""
    pass

# Agent retrieves schema and calls the function
schema = tools_registry.get_registry().get_tool_schema("forecast_timeseries")
result = tools_registry.get_registry().get_tool("forecast_timeseries")(
    data=my_data,
    periods=10
)
```

## Dependencies

### Core
- **numpy**: Numerical computing
- **pandas**: Data manipulation
- **scikit-learn**: Machine learning
- **scipy**: Scientific computing
- **matplotlib/seaborn**: Visualization
- **statsmodels**: Statistical modeling

### Optional
- **Time Series**: pmdarima (auto-ARIMA)
- **Agents**: pydantic (data validation), anthropic/openai (LLM clients)
- **Documentation**: sphinx, nbsphinx
- **Testing**: pytest, pytest-cov

## Future Roadmap

- [ ] Deep learning implementations (LSTM, Transformers for time series)
- [ ] GPU acceleration support
- [ ] Portfolio optimization tools
- [ ] Advanced econometric models (VAR, VECM)
- [ ] Enhanced agent integration (tool composition, workflows)
- [ ] MLflow integration for experiment tracking
- [ ] API server for remote model serving
