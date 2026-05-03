"""Panel data econometric models and unobserved effects estimation."""

__all__ = [
    "PooledOLS",
    "RandomEffects",
    "FixedEffects",
    "first_difference",
    "hausman_test",
]


class PooledOLS:
    def fit(self):
        raise NotImplementedError("PooledOLS.fit is not implemented yet")


class RandomEffects:
    def fit(self):
        raise NotImplementedError("RandomEffects.fit is not implemented yet")


class FixedEffects:
    def fit(self):
        raise NotImplementedError("FixedEffects.fit is not implemented yet")


def first_difference(data):
    raise NotImplementedError("first_difference is not implemented yet")


def hausman_test(model_fe, model_re):
    raise NotImplementedError("hausman_test is not implemented yet")
