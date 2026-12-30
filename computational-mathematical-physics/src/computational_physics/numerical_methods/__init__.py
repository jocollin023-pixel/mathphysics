"""Reference implementations of the course algorithms."""

from .eigen import power_iteration, qr_algorithm
from .fourier import fourier_coefficients, fourier_partial_sum
from .heat import heat_btcs, heat_crank_nicolson, heat_ftcs, solve_tridiagonal
from .ode import euler_cromer_step, euler_step, integrate, rk4_step

__all__ = [
    "euler_cromer_step", "euler_step", "integrate", "rk4_step",
    "power_iteration", "qr_algorithm",
    "heat_btcs", "heat_crank_nicolson", "heat_ftcs", "solve_tridiagonal",
    "fourier_coefficients", "fourier_partial_sum",
]
