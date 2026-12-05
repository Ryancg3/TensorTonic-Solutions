import numpy as np

def matrix_rank(A: list) -> int:
    """
    Returns the numerical rank as a Python integer.
    """
    A = np.asarray(A, dtype=float)
    rank = np.linalg.matrix_rank(A)
    return rank