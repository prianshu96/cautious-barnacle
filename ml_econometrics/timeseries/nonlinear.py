"""Nonlinear and non-Gaussian time series models, filtering, and smoothing."""

__all__ = [
    "ExtendedKalmanFilter",
    "UnscentedKalmanFilter",
    "ParticleFilter",
]


class ExtendedKalmanFilter:
    def run(self, observations):
        raise NotImplementedError("ExtendedKalmanFilter.run is not implemented yet")


class UnscentedKalmanFilter:
    def run(self, observations):
        raise NotImplementedError("UnscentedKalmanFilter.run is not implemented yet")


class ParticleFilter:
    def run(self, observations):
        raise NotImplementedError("ParticleFilter.run is not implemented yet")
