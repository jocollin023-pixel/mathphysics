"""Observed order of accuracy, assuming error ~ C h**p."""

import numpy as np


def observed_orders(h, errors):
    """Order p between each successive pair of step sizes."""
    return np.diff(np.log(errors)) / np.diff(np.log(h))


def fit_order(h, errors):
    """Single least-squares order p over all the data."""
    return float(np.polyfit(np.log(h), np.log(errors), 1)[0])
