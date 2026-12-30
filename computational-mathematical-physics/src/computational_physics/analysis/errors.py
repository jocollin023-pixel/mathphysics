"""Error norms."""

import numpy as np


def max_error(numerical, reference):
    """Largest absolute pointwise error."""
    return float(np.max(np.abs(np.asarray(numerical) - reference)))


def rms_error(numerical, reference):
    """Root-mean-square error."""
    return float(np.sqrt(np.mean(np.abs(np.asarray(numerical) - reference) ** 2)))


def relative_error(numerical, reference):
    """||numerical - reference|| / ||reference|| in the 2-norm."""
    reference = np.atleast_1d(reference)
    return float(np.linalg.norm(np.atleast_1d(numerical) - reference)
                 / np.linalg.norm(reference))
