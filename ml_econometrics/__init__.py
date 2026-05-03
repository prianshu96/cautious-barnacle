"""
ML Econometrics Toolkit
A comprehensive package for machine learning, time series, and econometrics tools.
Designed for financial modeling, forecasting, and quantitative analysis with AI agent integration.
"""

__version__ = "0.1.0"
__author__ = "Prianshu Chatterjee"

from . import ml
from . import timeseries
from . import econometrics
from . import utils
from . import agents
from . import pipelines

__all__ = [
    "ml",
    "timeseries",
    "econometrics",
    "utils",
    "agents",
    "pipelines",
]
