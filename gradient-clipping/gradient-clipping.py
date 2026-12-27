import numpy as np
from math import sqrt
def clip_gradients(g: list, max_norm: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as g.
    """
    # Write code here
    g = np.array(g)
    g_bars = sqrt(np.sum((g**2)))
    return np.where(g_bars > max_norm, g * max_norm/g_bars, g)
    pass