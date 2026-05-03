"""Systems of equations, GLS, SUR, and system IV estimation."""

__all__ = [
    "SystemOLS",
    "GLSEstimator",
    "SURModel",
    "ThreeStageLS",
]


class SystemOLS:
    def fit(self):
        raise NotImplementedError("SystemOLS.fit is not implemented yet")


class GLSEstimator:
    def fit(self):
        raise NotImplementedError("GLSEstimator.fit is not implemented yet")


class SURModel:
    def fit(self):
        raise NotImplementedError("SURModel.fit is not implemented yet")


class ThreeStageLS:
    def fit(self):
        raise NotImplementedError("ThreeStageLS.fit is not implemented yet")
