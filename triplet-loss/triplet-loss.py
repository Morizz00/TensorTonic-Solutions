import numpy as np

def triplet_loss(anchor: list, positive: list, negative: list, margin: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    
    
    anchor = np.array(anchor)
    positive = np.array(positive)
    negative = np.array(negative)
    dap = np.sum((anchor - positive)**2,axis = -1)
    dan = np.sum((anchor - negative)**2,axis = -1)
    Li = np.maximum(0,dap - dan + margin)
    return np.mean(Li)
    
    
    pass