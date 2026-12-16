import numpy as np

def wasserstein_critic_loss(real_scores: list, fake_scores: list) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    Nr = len(real_scores)
    Nf = len(fake_scores)
    rs = np.array(real_scores,dtype=float)
    fs = np.array(fake_scores,dtype=float)
    Dxf = np.sum(fs)/Nf
    Dxr = np.sum(rs)/Nr
    return Dxf - Dxr
    
    pass