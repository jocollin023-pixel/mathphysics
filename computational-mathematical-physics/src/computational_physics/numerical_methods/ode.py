"""Fixed-step integrators for y' = f(t, y)."""

import numpy as np


def euler_step(f, t, y, h):
    """One forward Euler step (global order 1)."""
    return y + h * f(t, y)


def euler_cromer_step(f, t, y, h):
    """One semi-implicit Euler step for y = [positions, velocities].

    The velocity is updated first and the *new* velocity moves the position.
    Assumes f(t, y) = [v, a(t, x)], with a independent of v. Global order 1.
    """
    n = len(y) // 2
    v_new = y[n:] + h * f(t, y)[n:]
    return np.concatenate([y[:n] + h * v_new, v_new])


def rk4_step(f, t, y, h):
    """One classical Runge-Kutta step (global order 4)."""
    k1 = f(t, y)
    k2 = f(t + h / 2, y + h / 2 * k1)
    k3 = f(t + h / 2, y + h / 2 * k2)
    k4 = f(t + h, y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def integrate(step, f, y0, t):
    """Apply `step` across the time grid `t`; returns shape (len(t), len(y0))."""
    y = np.empty((len(t), len(y0)))
    y[0] = y0
    for i in range(len(t) - 1):
        y[i + 1] = step(f, t[i], y[i], t[i + 1] - t[i])
    return y
