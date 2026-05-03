"""Causal inference, treatment effects, and instrumental variables methods."""

__all__ = [
    "estimate_ate",
    "local_average_treatment_effect",
    "iv_treatment_effect",
    "propensity_score_match",
]


def estimate_ate(data, treatment, outcome, covariates=None):
    raise NotImplementedError("estimate_ate is not implemented yet")


def local_average_treatment_effect(data, instrument, treatment, outcome):
    raise NotImplementedError("local_average_treatment_effect is not implemented yet")


def iv_treatment_effect(data, instrument, treatment, outcome):
    raise NotImplementedError("iv_treatment_effect is not implemented yet")


def propensity_score_match(data, treatment, covariates):
    raise NotImplementedError("propensity_score_match is not implemented yet")
