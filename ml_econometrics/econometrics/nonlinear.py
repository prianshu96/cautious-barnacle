"""Nonlinear econometric estimation: M-estimation, MLE, GMM, and minimum distance."""

__all__ = [
    "MEstimator",
    "MaximumLikelihoodEstimator",
    "GeneralizedMethodOfMoments",
    "minimum_distance",
]


class MEstimator:
    def fit(self):
        raise NotImplementedError("MEstimator.fit is not implemented yet")


class MaximumLikelihoodEstimator:
    def fit(self):
        raise NotImplementedError("MaximumLikelihoodEstimator.fit is not implemented yet")


class GeneralizedMethodOfMoments:
    def fit(self):
        raise NotImplementedError("GeneralizedMethodOfMoments.fit is not implemented yet")


def minimum_distance(moment_conditions):
    raise NotImplementedError("minimum_distance is not implemented yet")
