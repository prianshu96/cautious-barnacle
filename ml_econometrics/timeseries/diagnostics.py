"""Diagnostic checks for time series forecasting and model validation."""

__all__ = [
    "forecast_error_tests",
    "outlier_detection",
    "structural_break_detection",
]


def forecast_error_tests(residuals):
    raise NotImplementedError("forecast_error_tests is not implemented yet")


def outlier_detection(series):
    raise NotImplementedError("outlier_detection is not implemented yet")


def structural_break_detection(series):
    raise NotImplementedError("structural_break_detection is not implemented yet")
