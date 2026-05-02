# Architecture

## Package Structure

```
ml_econometrics/
├── ml/
│   ├── classifiers/          # Classification algorithms
│   ├── regressors/           # Regression models
│   ├── unsupervised/         # Clustering, dimensionality reduction
│   └── feature_engineering/  # Feature generation and selection
│
├── timeseries/
│   ├── forecasting/          # ARIMA, exponential smoothing, neural networks
│   ├── decomposition/        # STL, seasonal decomposition
│   ├── analysis/             # ACF, PACF, stationarity tests
│   └── preprocessing/        # Differencing, scaling, missing values
│
├── econometrics/
│   ├── models/               # OLS, GLM, fixed effects, IV
│   ├── estimation/           # MLE, GMM, regression methods
│   └── analysis/             # Diagnostic tests, hypothesis testing
│
├── utils/
│   ├── data_handling.py      # Load, clean, transform data
│   └── validators.py         # Data validation and assumption checks
│
└── agents/
    └── tools_registry.py     # AI agent tool registration and management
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
