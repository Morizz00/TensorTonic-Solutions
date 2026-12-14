def rank_transform(values: list) -> list:
    """
    Returns the one-based average rank of every value.
    """
    # Write code here
    s = sorted(values)
    n = len(values)
    res = []
    for x in values:
        first = s.index(x)
        cnt = s.count(x)
        rank = float((2*first + 1 + cnt)/2)
        res.append(rank)
    return res
    
    
    pass