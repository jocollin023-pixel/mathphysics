"""Error and convergence analysis."""

from .convergence import fit_order, observed_orders
from .errors import max_error, relative_error, rms_error

__all__ = ["fit_order", "observed_orders", "max_error", "relative_error", "rms_error"]
