import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    # Write code here
    y_pred = np.array(y_pred)
    y_true = np.array(y_true)
    N = len(y_true)
    return 1/N * (np.sum((y_pred - y_true)**2))
    
    pass