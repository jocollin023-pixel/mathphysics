"""Checks that print what they compared, and stop the notebook if they fail."""

import numpy as np


def check_close(label, actual, expected, rtol=0.0, atol=0.0):
    """Require |actual - expected| <= atol + rtol*|expected| (elementwise)."""
    actual, expected = np.asarray(actual), np.asarray(expected)
    error = np.abs(actual - expected)
    passed = bool(np.all(error <= atol + rtol * np.abs(expected)))
    if actual.ndim == 0 and expected.ndim == 0:
        detail = f"got {actual:.6g}, expected {expected:.6g}"
    else:
        detail = f"largest difference {np.max(error):.2e}"
    _report(label, passed, detail)


def check_below(label, value, limit):
    """Require value < limit."""
    _report(label, bool(value < limit), f"{value:.2e} (limit {limit:.0e})")


def _report(label, passed, detail):
    print(f"{'PASS' if passed else 'FAIL'}  {label}: {detail}")
    if not passed:
        raise AssertionError(f"{label}: {detail}")
