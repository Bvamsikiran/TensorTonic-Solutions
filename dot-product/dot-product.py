import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    x = np.asarray(x)
    y = np.asarray(y)
    c = sum(np.multiply(x, y))
    return float(c)