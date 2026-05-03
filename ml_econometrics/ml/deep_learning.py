"""Deep learning modules for tabular, sequential, and structured data."""

__all__ = [
    "NeuralNetwork",
    "ConvolutionalNetwork",
    "RecurrentNetwork",
    "Transformer",
]


class NeuralNetwork:
    def fit(self, X, y):
        raise NotImplementedError("NeuralNetwork.fit is not implemented yet")


class ConvolutionalNetwork(NeuralNetwork):
    def fit(self, X, y):
        raise NotImplementedError("ConvolutionalNetwork.fit is not implemented yet")


class RecurrentNetwork(NeuralNetwork):
    def fit(self, X, y):
        raise NotImplementedError("RecurrentNetwork.fit is not implemented yet")


class Transformer(NeuralNetwork):
    def fit(self, X, y):
        raise NotImplementedError("Transformer.fit is not implemented yet")
