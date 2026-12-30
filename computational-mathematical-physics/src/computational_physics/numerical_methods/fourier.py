"""Fourier-series coefficients by quadrature, and partial sums."""

import numpy as np


def fourier_coefficients(f, period, n_max, n_samples=2048):
    """Coefficients (a, b), n = 0..n_max, by the periodic trapezoidal rule.

    Convention: f(x) = a[0]/2 + sum_n a[n] cos(n w x) + b[n] sin(n w x),
    with w = 2 pi / period.
    """
    if n_max >= n_samples / 2:
        raise ValueError("need n_samples > 2 * n_max to resolve the highest harmonic")
    x = period * np.arange(n_samples) / n_samples
    phase = 2 * np.pi / period * np.outer(np.arange(n_max + 1), x)
    fx = f(x)
    return 2 / n_samples * np.cos(phase) @ fx, 2 / n_samples * np.sin(phase) @ fx


def fourier_partial_sum(a, b, period, x):
    """Evaluate the truncated series at the points x."""
    n = np.arange(1, len(a))
    phase = 2 * np.pi / period * np.outer(np.asarray(x), n)
    return a[0] / 2 + np.cos(phase) @ a[1:] + np.sin(phase) @ b[1:]
