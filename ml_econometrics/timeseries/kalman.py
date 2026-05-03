"""Kalman filtering, smoothing, and initialisation methods."""

__all__ = [
    "KalmanFilter",
    "KalmanSmoother",
    "ExactInitialisation",
]


class KalmanFilter:
    def __init__(self, model=None):
        self.model = model

    def run(self, observations):
        raise NotImplementedError("KalmanFilter.run is not implemented yet")


class KalmanSmoother(KalmanFilter):
    def smooth(self, observations):
        raise NotImplementedError("KalmanSmoother.smooth is not implemented yet")


def ExactInitialisation():
    raise NotImplementedError("ExactInitialisation is not implemented yet")
