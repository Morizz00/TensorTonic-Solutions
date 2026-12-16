import numpy as np

def cosine_embedding_loss(x1: list, x2: list, label: int, margin: float) -> float:
    """
    Returns the cosine embedding loss as a float.
    """
    # Write code here
    nx1 = np.linalg.norm(x1)
    nx2 = np.linalg.norm(x2)

    cosine = np.dot(x1,x2)/(nx1*nx2)
    if label == 1:
        return (1 - cosine)
    if label == -1 :
        return max(0,cosine - margin)
    return 0.0
    pass