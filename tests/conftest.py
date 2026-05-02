"""Test configuration and fixtures."""

import pytest
import pandas as pd
import numpy as np


@pytest.fixture
def sample_timeseries():
    """Create a sample time series for testing."""
    dates = pd.date_range('2020-01-01', periods=252, freq='D')
    data = np.random.randn(252).cumsum()
    return pd.Series(data, index=dates)


@pytest.fixture
def sample_dataframe():
    """Create a sample dataframe for testing."""
    np.random.seed(42)
    return pd.DataFrame({
        'A': np.random.randn(100),
        'B': np.random.randn(100),
        'C': np.random.randn(100),
        'target': np.random.randn(100)
    })


@pytest.fixture
def sample_multivariate_timeseries():
    """Create sample multivariate time series for testing."""
    dates = pd.date_range('2020-01-01', periods=252, freq='D')
    data = pd.DataFrame({
        'close': np.random.randn(252).cumsum(),
        'volume': np.abs(np.random.randn(252)),
        'returns': np.random.randn(252) * 0.02,
    }, index=dates)
    return data
