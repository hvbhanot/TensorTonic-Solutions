from math import sqrt
from scipy.stats import norm

def z_test_one_sample(x_bar: float, mu_0: float, sigma: float, n: int, alpha: float) -> list:
    """
    Returns the z-statistic, two-sided p-value, and rejection decision.
    """
    z_statistic = (x_bar - mu_0) / (sigma / sqrt(n))
    p_value = 2.0 * norm.sf(abs(z_statistic))
    return [round(float(z_statistic), 4), round(float(p_value), 4), bool(p_value < alpha)]
