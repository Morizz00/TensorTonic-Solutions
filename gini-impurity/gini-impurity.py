import numpy as np

def gini_impurity(y_left: list, y_right: list) -> float:
    """
    Returns the impurity as a float.
    """
    # Write code here
    def gini(y):
        if len(y) == 0:
            return 0.0
        _,cnts = np.unique(y,return_counts = True)
        p = cnts/len(y)
        return 1.0 - np.sum(p**2)
    Nl = len(y_left)
    Nr = len(y_right)
    N = Nl + Nr
    if N == 0:
        return 0.0
    y_left = np.array(y_left)
    y_right = np.array(y_right)
    gini_split = (Nl * gini(y_left) + Nr * gini(y_right))/N
    return float(gini_split)
    
    pass