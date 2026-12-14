import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x = np.asarray(x, dtype=float)

    s_2 = np.sum( (x - np.mean(x))**2 ) / (len(x) - 1)

    s = np.sqrt(s_2)

    return {"variance": s_2, "standard_deviation": s}