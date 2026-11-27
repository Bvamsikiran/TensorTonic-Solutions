import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    a = np.asarray(A)
    n, m = a.shape
    
    transpose = np.empty((m, n))

    
    
    
    for i in range(n):
        for j in range(m):
            transpose[j][i] = a[i][j]
        
    return transpose
