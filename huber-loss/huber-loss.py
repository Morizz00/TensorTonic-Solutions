import numpy as np

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    y_true = np.array(y_true,dtype=float)
    y_pred = np.array(y_pred,dtype=float)
    e = np.abs(y_true - y_pred)
    res = np.where(e <= delta, 0.5 * e**2 , delta * (e - 0.5 * delta))
    return np.mean(res)
    pass