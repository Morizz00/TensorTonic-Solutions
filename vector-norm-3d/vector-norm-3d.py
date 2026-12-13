import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    # Write code here
    v = np.array(v,dtype=float)
    return np.linalg.norm(v,axis=-1)
    pass