import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    c = sum(np.array(x) * np.array(y))
    return float(c)
    pass