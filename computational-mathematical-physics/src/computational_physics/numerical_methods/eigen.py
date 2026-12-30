"""Basic eigenvalue iterations."""

import numpy as np


def power_iteration(A, x0, tol=1e-10, max_iter=10_000):
    """Dominant eigenpair of a real matrix.

    Returns (eigenvalue, unit eigenvector, history of eigenvalue estimates).
    Stops when the residual ||Ax - lam x|| falls below tol * |lam|.
    """
    x = x0 / np.linalg.norm(x0)
    history = []
    for _ in range(max_iter):
        y = A @ x
        lam = x @ y
        history.append(lam)
        if np.linalg.norm(y - lam * x) <= tol * abs(lam):
            return lam, x, np.array(history)
        x = y / np.linalg.norm(y)
    raise RuntimeError(f"power iteration did not converge in {max_iter} iterations")


def qr_algorithm(A, tol=1e-10, max_iter=10_000):
    """Eigen-decomposition of a real symmetric matrix by unshifted QR iteration.

    Returns (eigenvalues, eigenvectors in columns, number of iterations),
    in the order in which they appear on the diagonal.
    """
    T = np.array(A, dtype=float)
    V = np.eye(len(T))
    scale = np.linalg.norm(T)
    for k in range(1, max_iter + 1):
        Q, R = np.linalg.qr(T)
        T = R @ Q
        V = V @ Q
        if np.linalg.norm(np.tril(T, -1)) <= tol * scale:
            return np.diag(T).copy(), V, k
    raise RuntimeError(f"QR iteration did not converge in {max_iter} iterations")
