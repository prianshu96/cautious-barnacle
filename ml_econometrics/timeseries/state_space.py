"""State space models and core state-space analysis for time series."""

__all__ = [
    "StateSpaceModel",
    "KalmanFilterModel",
    "StateSmoother",
]


class StateSpaceModel:
    def __init__(self, transition=None, observation=None):
        self.transition = transition
        self.observation = observation

    def fit(self, data):
        raise NotImplementedError("StateSpaceModel.fit is not implemented yet")


class KalmanFilterModel(StateSpaceModel):
    def filter(self, data):
        raise NotImplementedError("KalmanFilterModel.filter is not implemented yet")


class StateSmoother(StateSpaceModel):
    def smooth(self, data):
        raise NotImplementedError("StateSmoother.smooth is not implemented yet")
