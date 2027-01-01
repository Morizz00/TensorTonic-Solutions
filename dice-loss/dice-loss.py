import numpy as np

def dice_loss(p: list, y: list, eps: float = 1e-8) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    p = np.array(p)
    y = np.array(y)
    py = np.sum(p*y)
    pi = np.sum(p)
    yi = np.sum(y)
    N = 2 * py + eps
    D = pi + yi + eps
    dice = N/D
    return 1 - dice
    pass