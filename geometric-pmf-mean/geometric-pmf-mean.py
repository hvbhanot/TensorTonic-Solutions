import numpy as np

def geometric_pmf_mean(k: list, p: float) -> dict:
    """
    Returns a dictionary with pmf and mean.
    """
    k = np.asarray(k,dtype=int)

    P_X = ((1-p)**(k-1))*p

    E_X = 1.0/p


    return {"pmf": P_X.tolist(), "mean": E_X}