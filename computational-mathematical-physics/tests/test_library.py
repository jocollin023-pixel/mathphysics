"""The shared package, tested against exact solutions and SciPy."""

import numpy as np
import pytest
from scipy.integrate import solve_ivp
from scipy.special import iv

from computational_physics import analysis, utilities
from computational_physics import numerical_methods as nm


def oscillator(t, y):
    return np.array([y[1], -4 * y[0]])


@pytest.mark.parametrize("step, order", [(nm.euler_step, 1), (nm.euler_cromer_step, 1), (nm.rk4_step, 4)])
def test_ode_order(step, order):
    counts = np.array([200, 400, 800])
    errors = []
    for n in counts:
        t = np.linspace(0, 3, n + 1)
        errors.append(analysis.max_error(nm.integrate(step, oscillator, [1.0, 0.0], t)[:, 0], np.cos(2 * t)))
    assert analysis.fit_order(3 / counts, errors) == pytest.approx(order, abs=0.1)


def test_rk4_on_a_nonautonomous_equation():
    f = lambda t, y: np.array([-2 * t * y[0]])
    t = np.linspace(0, 2, 401)
    assert nm.integrate(nm.rk4_step, f, [1.0], t)[:, 0] == pytest.approx(np.exp(-t**2), abs=1e-9)


def test_rk4_against_scipy_on_a_nonlinear_equation():
    f = lambda t, y: np.array([y[1], -np.sin(y[0])])
    reference = solve_ivp(f, (0, 10), [2.5, 0], rtol=1e-11, atol=1e-12).y[:, -1]
    ours = nm.integrate(nm.rk4_step, f, [2.5, 0.0], np.linspace(0, 10, 2001))[-1]
    assert ours == pytest.approx(reference, abs=1e-8)


def random_symmetric(n, seed):
    """Symmetric matrix with well-separated eigenvalues 1, 2, ..., n."""
    Q, _ = np.linalg.qr(np.random.default_rng(seed).normal(size=(n, n)))
    return Q @ np.diag(np.arange(1.0, n + 1)) @ Q.T


def test_power_iteration():
    A = random_symmetric(6, 0)
    value, vector, _ = nm.power_iteration(A, np.ones(6))
    assert value == pytest.approx(6, rel=1e-9)
    assert np.linalg.norm(A @ vector - value * vector) < 1e-8


def test_power_iteration_reports_failure():
    with pytest.raises(RuntimeError):
        nm.power_iteration(np.array([[0.0, 1.0], [1.0, 0.0]]), np.array([1.0, 0.0]), max_iter=50)


def test_qr_algorithm():
    A = random_symmetric(6, 1)
    values, vectors, _ = nm.qr_algorithm(A)
    assert np.sort(values) == pytest.approx(np.arange(1, 7), abs=1e-9)
    assert A @ vectors == pytest.approx(vectors * values, abs=1e-8)


@pytest.mark.parametrize("n", [1, 2, 3, 40])
def test_tridiagonal_solver(n):
    rng = np.random.default_rng(n)
    lower, upper, rhs, diag = rng.random(n - 1), rng.random(n - 1), rng.random(n), 3 + rng.random(n)
    A = np.diag(diag) + np.diag(lower, -1) + np.diag(upper, 1)
    assert nm.solve_tridiagonal(lower, diag, upper, rhs) == pytest.approx(np.linalg.solve(A, rhs))


@pytest.mark.parametrize("solver, r", [(nm.heat_ftcs, 0.4), (nm.heat_btcs, 4.0), (nm.heat_crank_nicolson, 4.0)])
def test_heat_solvers_reach_the_linear_steady_state(solver, r):
    u0 = np.zeros(21)
    u0[0], u0[-1] = 3.0, 1.0
    assert solver(u0, r, 3000)[-1] == pytest.approx(np.linspace(3, 1, 21), abs=1e-9)


def test_explicit_heat_stability_limit():
    u0 = np.zeros(41)
    u0[20] = 1.0
    assert np.max(np.abs(nm.heat_ftcs(u0, 0.5, 2000)[-1])) < 1
    assert np.max(np.abs(nm.heat_ftcs(u0, 0.53, 2000)[-1])) > 1e3


def test_fourier_round_trip():
    f = lambda x: np.exp(np.cos(np.pi * x)) + np.sin(2 * np.pi * x)       # period 2
    a, b = nm.fourier_coefficients(f, 2, 20)
    x = np.linspace(-1, 3, 50)
    assert a[:4] == pytest.approx(2 * iv(np.arange(4), 1), abs=1e-13)
    assert b[2] == pytest.approx(1, abs=1e-13)
    assert nm.fourier_partial_sum(a, b, 2, x) == pytest.approx(f(x), abs=1e-12)


def test_fourier_refuses_unresolved_harmonics():
    with pytest.raises(ValueError):
        nm.fourier_coefficients(np.sin, 2 * np.pi, 50, n_samples=100)


def test_convergence_tools():
    h = np.array([0.1, 0.05, 0.025])
    assert analysis.observed_orders(h, 7 * h**3) == pytest.approx([3, 3])
    assert analysis.fit_order(h, 7 * h**3) == pytest.approx(3)


def test_error_norms():
    assert analysis.max_error([1, 2], [1, 2.5]) == 0.5
    assert analysis.rms_error([3, 0], [0, 4]) == pytest.approx(np.sqrt(12.5))
    assert analysis.relative_error(1.1, 1.0) == pytest.approx(0.1)


def test_checks_stop_on_failure(capsys):
    utilities.check_close("fine", 1.0, 1.0 + 1e-9, rtol=1e-8)
    assert "PASS" in capsys.readouterr().out
    with pytest.raises(AssertionError):
        utilities.check_close("wrong", [1.0, 2.0], [1.0, 2.1], atol=0.01)
    with pytest.raises(AssertionError):
        utilities.check_below("too large", 2.0, 1.0)


@pytest.mark.parametrize("bad", [np.nan, np.inf])
def test_checks_reject_nonfinite_results(bad):
    with pytest.raises(AssertionError):
        utilities.check_close("not finite", bad, 1.0, atol=1.0)
    with pytest.raises(AssertionError):
        utilities.check_below("not finite", bad, 1.0)


def test_interactive_plot_works_without_ipywidgets(monkeypatch, capsys):
    monkeypatch.setitem(__import__("sys").modules, "ipywidgets", None)     # makes the import fail
    calls = []
    utilities.interactive_plot(lambda **kw: calls.append(kw), k=("wave number", 2.0, (1.0, 5.0, 0.5)))
    assert calls == [{"k": 2.0}]
