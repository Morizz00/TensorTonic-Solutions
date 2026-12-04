import numpy as np

def kl_divergence(p: list, q: list, eps: float = 1e-12) -> float:
    """
    Returns the divergence as a float.
    """
    # Write code here
    p = np.array(p,dtype=float)
    q = np.maximum(np.array(q,dtype=float),eps)
    i = p > 0
    t = np.log(p[i]/q[i])
    D = np.sum(p[i]*t)
    return float(D)
    
    pass