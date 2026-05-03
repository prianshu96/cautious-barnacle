"""Duration analysis and hazard models."""

__all__ = [
    "hazard_function",
    "survival_model",
    "cox_partial_likelihood",
]


def hazard_function(time, covariates=None):
    raise NotImplementedError("hazard_function is not implemented yet")


def survival_model(data):
    raise NotImplementedError("survival_model is not implemented yet")


def cox_partial_likelihood(data):
    raise NotImplementedError("cox_partial_likelihood is not implemented yet")
