"""Single-equation linear econometric models and OLS/IV estimation."""

__all__ = [
    "OLSModel",
    "IVModel",
    "heteroskedasticity_robust_inference",
    "score_test",
]


class OLSModel:
    """Placeholder for ordinary least squares estimation."""

    def __init__(self, X=None, y=None):
        self.X = X
        self.y = y

    def fit(self):
        raise NotImplementedError("OLSModel.fit is not implemented yet")

    def predict(self, X_new):
        raise NotImplementedError("OLSModel.predict is not implemented yet")


class IVModel:
    """Placeholder for instrumental variable and 2SLS estimation."""

    def __init__(self, X=None, y=None, Z=None):
        self.X = X
        self.y = y
        self.Z = Z

    def fit(self):
        raise NotImplementedError("IVModel.fit is not implemented yet")

    def predict(self, X_new):
        raise NotImplementedError("IVModel.predict is not implemented yet")


def heteroskedasticity_robust_inference(model):
    raise NotImplementedError("heteroskedasticity_robust_inference is not implemented yet")


def score_test(model):
    raise NotImplementedError("score_test is not implemented yet")
