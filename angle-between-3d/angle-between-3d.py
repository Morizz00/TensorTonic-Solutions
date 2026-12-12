import numpy as np

def angle_between_3d(v: list, w: list) -> float:
    """
    Returns the angle as a float.
    """
    # Write code here
    v = np.array(v)
    w = np.array(w)
    cost = np.dot(v,w)/(np.linalg.norm(v) * np.linalg.norm(w))
    return np.arccos(cost)
    
    pass