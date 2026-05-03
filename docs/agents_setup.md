# AI Agents Setup

This guide explains how to integrate ml_econometrics with AI agents (Claude, GPT-4, etc.) for agentic workflows.

## Overview

The ML Econometrics Toolkit is designed to work with AI agents through a standardized tool interface. Agents should operate at the workflow/pipeline level rather than directly invoking raw models. Agents can:

- Discover available tools
- Call tools with proper parameters
- Chain multiple tool calls together
- Execute domain-specific pipelines
- Perform complex quantitative analysis workflows

The recommended flow is:

1. Agent request -> pipeline task
2. Pipeline orchestrates estimation, forecasting, and optimization
3. Pipeline returns decision + explanation

This keeps the agents focused on decision systems, not low-level model internals.

## Pipeline-Based Agent Example

```python
from ml_econometrics.agents.agent import DecisionAgent

agent = DecisionAgent()
result = agent.run("optimize_price_for_category_X", data=my_category_data)
print(result["explanation"])
```

The agent should call a pipeline task instead of invoking raw econometric or forecasting models directly.

## Tool Registry

The `tools_registry` module manages all available tools:

```python
from ml_econometrics.agents import tools_registry

# Get the global registry
registry = tools_registry.get_registry()

# List all tools
tools = registry.list_tools()

# Filter by category
ml_tools = registry.list_tools(category="ml")
ts_tools = registry.list_tools(category="timeseries")
econ_tools = registry.list_tools(category="econometrics")

# Get tool schema (JSON Schema for function parameters)
schema = registry.get_tool_schema("forecast_timeseries")

# Export all schemas for agent configuration
all_schemas = registry.export_schemas()
```

## Registering Custom Tools

### Method 1: Decorator

```python
from ml_econometrics.agents import tools_registry

@tools_registry.register_tool(
    name="analyze_returns",
    description="Calculate and analyze stock returns from price data",
    category="timeseries"
)
def analyze_returns(
    prices: pd.DataFrame,
    method: str = "log"
) -> dict:
    """
    Analyze stock returns.
    
    Parameters
    ----------
    prices : pd.DataFrame
        DataFrame with price data
    method : str
        Return calculation method ('simple' or 'log')
        
    Returns
    -------
    dict
        Analysis results
    """
    returns = np.log(prices / prices.shift(1)) if method == "log" else prices.pct_change()
    return {
        "mean": returns.mean(),
        "std": returns.std(),
        "sharpe": returns.mean() / returns.std() * np.sqrt(252),
    }
```

### Method 2: Manual Registration

```python
def my_model_function(X: np.ndarray, y: np.ndarray) -> dict:
    """Train a model."""
    # Implementation
    return {"model": model, "score": score}

registry = tools_registry.get_registry()
registry.register_tool(
    name="train_ml_model",
    func=my_model_function,
    description="Train a machine learning model",
    category="ml"
)
```

## Agent Configuration

### Example: Claude Integration

```python
import anthropic
from ml_econometrics.agents import tools_registry

# Get all tool schemas
registry = tools_registry.get_registry()
tools_schemas = registry.export_schemas()

# Convert to Claude format
claude_tools = []
for category, tools in tools_schemas.items():
    for tool_name, schema in tools.items():
        claude_tools.append({
            "name": tool_name,
            "description": schema["description"],
            "input_schema": schema["parameters"]
        })

# Initialize client
client = anthropic.Anthropic()

# Use in agentic loop
messages = [{
    "role": "user",
    "content": "Analyze the stock prices and forecast next month"
}]

while True:
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        tools=claude_tools,
        messages=messages
    )
    
    # Process tool calls
    if response.stop_reason == "tool_use":
        for content_block in response.content:
            if content_block.type == "tool_use":
                tool_name = content_block.name
                tool_input = content_block.input
                
                # Execute tool
                tool = registry.get_tool(tool_name)
                result = tool(**tool_input)
                
                # Add result to messages
                messages.append({
                    "role": "assistant",
                    "content": response.content
                })
                messages.append({
                    "role": "user",
                    "content": [{
                        "type": "tool_result",
                        "tool_use_id": content_block.id,
                        "content": str(result)
                    }]
                })
    else:
        # Agent finished
        break
```

### Example: OpenAI Integration

```python
import openai
from ml_econometrics.agents import tools_registry

registry = tools_registry.get_registry()

# Convert schemas to OpenAI function calling format
functions = []
for category, tools in registry.export_schemas().items():
    for tool_name, schema in tools.items():
        functions.append({
            "name": tool_name,
            "description": schema["description"],
            "parameters": schema["parameters"]
        })

client = openai.OpenAI()

messages = [{
    "role": "user",
    "content": "Predict stock prices for the next quarter"
}]

while True:
    response = client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        functions=functions,
        function_call="auto"
    )
    
    if response.choices[0].finish_reason == "function_call":
        function_name = response.choices[0].message.function_call.name
        function_args = json.loads(response.choices[0].message.function_call.arguments)
        
        # Execute tool
        tool = registry.get_tool(function_name)
        result = tool(**function_args)
        
        # Add to conversation
        messages.append({"role": "assistant", "content": str(response.choices[0].message)})
        messages.append({
            "role": "function",
            "name": function_name,
            "content": json.dumps(result)
        })
    else:
        # Agent finished
        final_response = response.choices[0].message.content
        break
```

## Tool Categories

Tools are organized by category:

- **ml**: Machine learning tools (classification, regression, clustering)
- **timeseries**: Time series analysis and forecasting
- **econometrics**: Econometric modeling and analysis
- **utils**: Data handling and validation
- **financial**: Domain-specific financial tools

## Best Practices

1. **Clear Descriptions**: Write clear, concise tool descriptions for the agent
2. **Type Hints**: Always use type hints for parameters and return types
3. **Error Handling**: Include proper error handling in tools
4. **Documentation**: Include docstrings with parameter and return descriptions
5. **Idempotency**: Make tools deterministic when possible
6. **Performance**: Consider tool execution time for agent workflows
7. **Composition**: Design tools that can be chained together effectively

## Example: Multi-Step Financial Analysis

```python
# Agent can orchestrate complex workflows:
# 1. Load stock data
# 2. Check stationarity
# 3. Forecast returns
# 4. Calculate portfolio metrics
# 5. Generate report

@tools_registry.register_tool(
    name="load_stock_data",
    description="Load historical stock price data",
    category="utils"
)
def load_stock_data(ticker: str, start_date: str, end_date: str) -> dict:
    pass

@tools_registry.register_tool(
    name="check_stationarity",
    description="Test if time series is stationary",
    category="timeseries"
)
def check_stationarity(data: np.ndarray) -> dict:
    pass

@tools_registry.register_tool(
    name="forecast_prices",
    description="Forecast future prices using ARIMA",
    category="timeseries"
)
def forecast_prices(data: np.ndarray, periods: int) -> dict:
    pass

# Agent can now chain these calls automatically
```

## Monitoring and Debugging

```python
# Enable logging for tool execution
import logging
logging.basicConfig(level=logging.DEBUG)

# Access tool execution logs
registry.get_execution_logs("forecast_timeseries")

# Monitor tool performance
stats = registry.get_tool_stats("forecast_timeseries")
print(f"Calls: {stats['calls']}, Avg time: {stats['avg_time']}")
```

## Next Steps

- Implement domain-specific tools for your use case
- Create tool workflows for common analyses
- Integrate with your preferred LLM platform
- Build specialized agents for financial analysis
