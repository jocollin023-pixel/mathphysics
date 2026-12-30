"""Finite-difference solvers for u_t = alpha u_xx with fixed-temperature ends.

Each solver takes the initial profile u0 (its end values are the boundary
temperatures), r = alpha dt / dx**2 and the number of steps, and returns an
array of shape (n_steps + 1, len(u0)).
"""

import numpy as np


def solve_tridiagonal(lower, diag, upper, rhs):
    """Thomas algorithm. lower and upper have one element fewer than diag."""
    n = len(diag)
    c = np.zeros(n)
    d = np.zeros(n)
    c[0] = upper[0] / diag[0] if n > 1 else 0.0
    d[0] = rhs[0] / diag[0]
    for i in range(1, n):
        pivot = diag[i] - lower[i - 1] * c[i - 1]
        if i < n - 1:
            c[i] = upper[i] / pivot
        d[i] = (rhs[i] - lower[i - 1] * d[i - 1]) / pivot
    x = np.zeros(n)
    x[-1] = d[-1]
    for i in range(n - 2, -1, -1):
        x[i] = d[i] - c[i] * x[i + 1]
    return x


def heat_ftcs(u0, r, n_steps):
    """Explicit scheme; stable only for r <= 1/2."""
    u = np.empty((n_steps + 1, len(u0)))
    u[0] = u0
    for n in range(n_steps):
        u[n + 1] = u[n]
        u[n + 1, 1:-1] += r * (u[n, 2:] - 2 * u[n, 1:-1] + u[n, :-2])
    return u


def _theta_scheme(u0, r, n_steps, theta):
    m = len(u0) - 2
    off = np.full(m - 1, -theta * r)
    diag = np.full(m, 1 + 2 * theta * r)
    u = np.empty((n_steps + 1, len(u0)))
    u[0] = u0
    for n in range(n_steps):
        lap = u[n, 2:] - 2 * u[n, 1:-1] + u[n, :-2]
        rhs = u[n, 1:-1] + (1 - theta) * r * lap
        rhs[0] += theta * r * u0[0]
        rhs[-1] += theta * r * u0[-1]
        u[n + 1, 0], u[n + 1, -1] = u0[0], u0[-1]
        u[n + 1, 1:-1] = solve_tridiagonal(off, diag, off, rhs)
    return u


def heat_btcs(u0, r, n_steps):
    """Fully implicit scheme; unconditionally stable, first order in time."""
    return _theta_scheme(u0, r, n_steps, 1.0)


def heat_crank_nicolson(u0, r, n_steps):
    """Crank-Nicolson; unconditionally stable, second order in time."""
    return _theta_scheme(u0, r, n_steps, 0.5)
