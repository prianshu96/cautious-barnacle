"""Count data regression models and quasi-likelihood estimation."""

__all__ = [
    "PoissonRegression",
    "NegativeBinomialRegression",
    "fractional_logit",
]


class PoissonRegression:
    def fit(self):
        raise NotImplementedError("PoissonRegression.fit is not implemented yet")


class NegativeBinomialRegression:
    def fit(self):
        raise NotImplementedError("NegativeBinomialRegression.fit is not implemented yet")


def fractional_logit(X, y):
    raise NotImplementedError("fractional_logit is not implemented yet")
