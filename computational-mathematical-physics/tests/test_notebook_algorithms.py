"""The algorithms printed in the lessons, tested on problems the lessons do not use."""

import numpy as np
import pytest
from scipy.integrate import simpson, trapezoid

from computational_physics import numerical_methods as nm


def test_ode02(algorithms):
    nb = algorithms("ODE-02")
    f = lambda t, y: np.array([y[1], -np.sin(y[0]) + 0.1 * np.cos(t)])
    y0, t = np.array([1.0, 0.3]), np.linspace(0, 5, 101)
    for name in ("euler_step", "euler_cromer_step", "rk4_step"):
        assert nb["integrate"](nb[name], f, y0, t) == pytest.approx(nm.integrate(getattr(nm, name), f, y0, t), abs=1e-13)
    t = np.linspace(0, 10, 2001)
    assert nb["zero_crossings"](t, np.cos(t)) == pytest.approx(np.pi * np.array([0.5, 1.5, 2.5]), abs=1e-6)


def test_la03(algorithms):
    nb = algorithms("LA-03")
    Q, _ = np.linalg.qr(np.random.default_rng(5).normal(size=(7, 7)))
    spectrum = np.array([1.0, 2.0, 3.5, 5.0, 7.0, 9.0, 12.0])
    A = Q @ np.diag(spectrum) @ Q.T
    start = np.ones(7)

    assert nb["power_iteration"](A, start)[0] == pytest.approx(12, rel=1e-9)
    for target in spectrum:
        value, vector, _ = nb["inverse_iteration"](A, target + 0.2, start)
        assert value == pytest.approx(target, abs=1e-8)
        assert np.linalg.norm(A @ vector - value * vector) < 1e-7

    B = np.random.default_rng(6).normal(size=(5, 5))
    q, r = nb["qr_factorise"](B)
    assert q @ r == pytest.approx(B, abs=1e-12)
    assert q.T @ q == pytest.approx(np.eye(5), abs=1e-12)

    values, vectors, _ = nb["qr_algorithm"](A)
    assert np.sort(values) == pytest.approx(spectrum, abs=1e-8)
    assert A @ vectors == pytest.approx(vectors * values, abs=1e-7)


def test_pde01(algorithms):
    nb = algorithms("PDE-01")
    u0 = np.random.default_rng(7).random(25)                       # rough data, unequal end values
    for name, reference, r in [("heat_explicit", nm.heat_ftcs, 0.45), ("heat_implicit", nm.heat_btcs, 3.0),
                               ("heat_crank_nicolson", nm.heat_crank_nicolson, 3.0)]:
        assert nb[name](u0, r, 40) == pytest.approx(reference(u0, r, 40), abs=1e-13)


def test_ft01(algorithms):
    nb = algorithms("FT-01")
    x = np.linspace(0, 2, 41)
    g = np.exp(x) * np.cos(3 * x)
    assert nb["trapezoid_rule"](g, x[1]) == pytest.approx(trapezoid(g, x))
    assert nb["simpson_rule"](g, x[1]) == pytest.approx(simpson(g, x=x))
    with pytest.raises(ValueError):
        nb["simpson_rule"](g[:-1], x[1])

    f = lambda x: 2 + np.cos(4 * np.pi * x) - 0.5 * np.sin(6 * np.pi * x)      # period 1
    a, b = nb["fourier_coefficients"](f, 1.0, 4)
    assert a == pytest.approx([4, 0, 1, 0, 0], abs=1e-13)
    assert b == pytest.approx([0, 0, 0, -0.5, 0], abs=1e-13)
    points = np.linspace(-1, 1, 30)
    assert nb["partial_sum"](a, b, 1.0, points) == pytest.approx(f(points), abs=1e-12)


def test_ode01(algorithms):
    nb = algorithms("ODE-01")
    f = lambda t, y: np.array([y[1], -y[0] + 0.3 * t])                       # exact: linear drift + rotation
    exact = lambda t: np.array([0.3 * t + np.cos(t) - 0.3 * np.sin(t), 0.3 - np.sin(t) - 0.3 * np.cos(t)])
    for name, order in [("euler_step", 1), ("heun_step", 2), ("midpoint_step", 2), ("rk4_step", 4)]:
        error = [np.abs(nb["solve_fixed"](nb[name], f, [1.0, 0.0], np.linspace(0, 2, n + 1))[-1] - exact(2)).max() for n in (200, 400)]
        assert np.log2(error[0] / error[1]) == pytest.approx(order, abs=0.15)
    t, y, _ = nb["solve_adaptive"](f, [1.0, 0.0], 0, 5, tol=1e-9)
    assert t[-1] == pytest.approx(5)
    assert y[-1] == pytest.approx(exact(5), abs=1e-7)


def test_ode03(algorithms):
    nb = algorithms("ODE-03")
    amplitude, phase = nb["steady_state"](2.0, 0.5, 1.3)
    X = 1 / (2.0**2 - 1.3**2 + 0.5j * 1.3)
    assert amplitude == pytest.approx(abs(X), rel=1e-4)
    assert phase == pytest.approx(-np.angle(X), abs=1e-4)


def test_ode04(algorithms):
    from scipy.linalg import eigh, expm
    nb = algorithms("ODE-04")
    M, K = np.array([[2.0, 0.3], [0.3, 1.0]]), np.array([[5.0, -1.0], [-1.0, 3.0]])
    omega, U = nb["normal_modes"](M, K)
    assert omega**2 == pytest.approx(eigh(K, M, eigvals_only=True))
    A, y0, t = nb["system_matrix"](M, K), np.array([1.0, -0.5, 0.2, 0.0]), np.linspace(0, 3, 601)
    exact = expm(A * 3.0) @ y0
    assert nb["matrix_exponential"](A * 3.0) == pytest.approx(expm(A * 3.0), abs=1e-10)
    assert nb["rk4_linear"](A, y0, t)[-1] == pytest.approx(exact, abs=1e-8)
    assert nb["solve_by_modes"](M, K, y0[:2], y0[2:], t)[-1] == pytest.approx(exact[:2], abs=1e-11)


def test_ode05(algorithms):
    nb = algorithms("ODE-05")
    exact = lambda x: np.sinh(2 * x) / np.sinh(2) - x / 4 + np.sinh(2 * (1 - x)) / np.sinh(2) * 0.5 + x * 0.0   # y'' = 4y + x
    p, q = lambda x: 4 * np.ones_like(x), lambda x: 1.0 * x
    y_a, y_b = exact(0.0), exact(1.0)
    x, y = nb["finite_difference_bvp"](p, q, 0, 1, y_a, y_b, 200)
    assert y == pytest.approx(exact(x), abs=1e-5)
    x, y, _, _ = nb["shoot"](lambda x, y, s: 4 * y + x, 0, 1, y_a, y_b, 0.0, 1.0)
    assert y == pytest.approx(exact(x), abs=1e-8)
    x, y, _, _ = nb["relax_bvp"](p, q, 0, 1, y_a, y_b, 20)
    assert y == pytest.approx(nb["finite_difference_bvp"](p, q, 0, 1, y_a, y_b, 20)[1], abs=1e-6)


# ---------------------------------------------------------------- Module 2: Linear algebra


def test_la01(algorithms):
    nb = algorithms("LA-01")
    rng = np.random.default_rng(0)
    A, B = rng.normal(size=(4, 3)), rng.normal(size=(3, 5))
    assert nb["multiply_loops"](A, B) == pytest.approx(A @ B)
    assert nb["multiply_rows"](A, B) == pytest.approx(A @ B)
    from scipy.spatial.transform import Rotation
    axis = np.array([1.0, -2.0, 0.5]) / np.linalg.norm([1.0, -2.0, 0.5])
    R = nb["rotation"](axis, 0.8)
    assert R == pytest.approx(Rotation.from_rotvec(0.8 * axis).as_matrix())
    found_axis, angle = nb["axis_and_angle"](R)
    assert angle == pytest.approx(0.8)
    assert found_axis == pytest.approx(axis)
    Q = nb["reorthonormalise"](R + 1e-3 * rng.normal(size=(3, 3)))
    assert Q.T @ Q == pytest.approx(np.eye(3), abs=1e-13)


def test_la02(algorithms):
    nb = algorithms("LA-02")
    rng = np.random.default_rng(0)
    A, b = rng.normal(size=(12, 12)), rng.normal(size=12)
    exact = np.linalg.solve(A, b)
    assert nb["gauss_solve"](A, b) == pytest.approx(exact)
    L, U, rows = nb["lu_factorise"](A)
    assert L @ U == pytest.approx(A[rows])
    assert np.abs(L).max() <= 1.0
    assert nb["lu_solve"](L, U, rows, b) == pytest.approx(exact)
    assert nb["gauss_solve"](np.array([[0.0, 1.0], [2.0, 0.0]]), [3.0, 4.0]) == pytest.approx([2.0, 3.0])
    D = A + 40 * np.eye(12)
    assert nb["jacobi"](D, b)[0] == pytest.approx(np.linalg.solve(D, b), abs=1e-9)
    assert nb["gauss_seidel"](D, b)[0] == pytest.approx(np.linalg.solve(D, b), abs=1e-9)


def test_la04(algorithms):
    from scipy.linalg import expm
    nb = algorithms("LA-04")
    B = np.random.default_rng(1).normal(size=(9, 9))
    A = B + B.T
    values, V, _ = nb["jacobi_diagonalise"](A)
    assert np.sort(values) == pytest.approx(np.linalg.eigvalsh(A), abs=1e-9)
    assert A @ V == pytest.approx(V * values, abs=1e-9)
    H = A + 1j * (B - B.T)
    assert nb["matrix_function"](np.exp, H / 10) == pytest.approx(expm(H / 10))
    assert nb["matrix_function_general"](np.exp, B / 3) == pytest.approx(expm(B / 3), abs=1e-9)


def test_la05(algorithms):
    nb = algorithms("LA-05")
    rng = np.random.default_rng(2)
    Z = rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5))
    H = Z + Z.conj().T
    values, V = nb["hermitian_eigen"](H)
    assert values == pytest.approx(np.linalg.eigvalsh(H))
    assert V.conj().T @ H @ V == pytest.approx(np.diag(values), abs=1e-11)
    _, estimates = nb["rayleigh_iteration"](H, V[:, 2] + 0.02)
    assert estimates[-1] == pytest.approx(values[2])
    psi = V[:, 0] * 0.6 + V[:, 4] * 0.8j
    results, P = nb["measurement_probabilities"](H, psi)
    assert P == pytest.approx([0.36, 0, 0, 0, 0.64], abs=1e-12)
    assert nb["expectation"](H, psi) == pytest.approx(0.36 * values[0] + 0.64 * values[4])
    assert nb["uncertainty"](H, psi) == pytest.approx(0.48 * (values[4] - values[0]))


# ------------------------------------------------------- Module 3: Partial differential equations


def test_pde02(algorithms):
    nb = algorithms("PDE-02")
    x = np.linspace(0, 2, 201)
    dt = 0.7 * x[1] / 3.0
    k = 1.5 * np.pi / 2                                       # free at 0, fixed at 2
    u = nb["solve_wave"](0 * x, np.cos(k * x), 3.0, x[1], dt, 500, ends=("free", "fixed"))
    assert u[-1] == pytest.approx(np.cos(k * x) * np.sin(3 * k * 500 * dt) / (3 * k), abs=1e-4)
    assert np.ptp(nb["wave_energy"](u, 3.0, x[1], dt)) < 1e-11
    assert nb["amplification"](1.0, np.array([0.5, 3.0])) == pytest.approx(1.0)
    assert nb["amplification"](1.2, np.array([np.pi]))[0] > 1.5


def test_pde03(algorithms):
    nb = algorithms("PDE-03")
    y, x = np.meshgrid(np.linspace(0, 1, 21), np.linspace(0, 1, 21), indexing="ij")
    exact = x**2 - y**2 + 3 * x * y                           # harmonic, exact on the grid
    start = exact.copy()
    start[1:-1, 1:-1] = 0
    fixed = np.zeros_like(exact, dtype=bool)
    fixed[8:11, 5:15] = True
    start[8:11, 5:15] = exact[8:11, 5:15]
    assert nb["relax_jacobi"](start, fixed, tol=1e-10)[0] == pytest.approx(exact, abs=1e-7)
    slow, changes = nb["relax_sor"](start, fixed, tol=1e-10)
    fast, fewer = nb["relax_sor"](start, 0 * fixed, nb["best_omega"](20), tol=1e-10)
    assert slow == pytest.approx(exact, abs=1e-7)
    assert fast == pytest.approx(exact, abs=1e-7)
    assert len(fewer) < len(changes)


def test_pde04(algorithms):
    nb = algorithms("PDE-04")
    s = np.arange(1, 32) / 32
    X, Y = np.meshgrid(s, s)
    phi = X * (1 - X) * np.sin(np.pi * Y)
    f = nb["minus_laplacian"](phi, 1 / 32)
    assert f == pytest.approx(2 * np.sin(np.pi * Y) + np.pi**2 * phi, rel=2e-3)
    found, history = nb["conjugate_gradient"](lambda v: nb["minus_laplacian"](v, 1 / 32), f)
    assert found == pytest.approx(phi, abs=1e-9)
    B = np.random.default_rng(3).normal(size=(10, 10))
    A, b = B @ B.T + np.eye(10), np.arange(10.0)
    x, history = nb["conjugate_gradient"](lambda v: A @ v, b)
    assert x == pytest.approx(np.linalg.solve(A, b))
    assert history[-1] == pytest.approx(np.linalg.norm(A @ x - b) / np.linalg.norm(b), abs=1e-9)


def test_pde05(algorithms):
    nb = algorithms("PDE-05")
    x = np.linspace(0, 1, 41)
    M, s = nb["second_derivative"](41, x[1], ("slope", -2.0), ("robin", 3.0, 1.0))
    u = np.linalg.solve(M, -s)                                # steady: u' = 2 everywhere, and 2 = 3 (1 - u(1))
    assert u == pytest.approx(1 / 3 + 2 * (x - 1), abs=1e-10)
    ring = nb["heat_steps"](np.cos(4 * np.pi * np.arange(50) / 50), 0.1, 0.02, 1e-3, 100, "ring", "ring")
    assert ring[-1, 0] == pytest.approx(np.exp(-0.1 * 16 * np.pi**2 * 0.1), rel=0.02)
    k = nb["robin_wavenumber"](2.0)
    assert k * np.tan(k) == pytest.approx(2.0)
    assert nb["total_heat"](x**2, x[1]) == pytest.approx(1 / 3, abs=1e-3)


# ------------------------------------------------------- Module 4: Fourier analysis and transforms


def test_ft02(algorithms):
    nb = algorithms("FT-02")
    x, k = np.linspace(-15, 15, 1501), np.linspace(-20, 20, 801)
    f = np.exp(-(x - 1)**2) * x
    F = nb["fourier_transform"](f, x, k)
    exact = np.sqrt(np.pi) * np.exp(-k**2 / 4 - 1j * k) * (1 - 0.5j * k)
    assert F == pytest.approx(exact, abs=1e-12)
    assert nb["inverse_transform"](F, k, x) == pytest.approx(f, abs=1e-10)
    assert nb["mean_and_width"](np.exp(-(x - 2)**2 / 8), x) == pytest.approx((2, 2), rel=1e-6)
    assert nb["spectral_derivative"](f, x, 15.0).real == pytest.approx(np.exp(-(x - 1)**2) * (1 - 2 * x * (x - 1)), abs=1e-10)


def test_ft03(algorithms):
    nb = algorithms("FT-03")
    x = np.random.default_rng(1).normal(size=128)
    assert nb["dft"](x) == pytest.approx(np.fft.fft(x), abs=1e-10)
    assert nb["fft"](x) == pytest.approx(np.fft.fft(x), abs=1e-11)
    assert nb["inverse_dft"](np.fft.fft(x)) == pytest.approx(x, abs=1e-11)
    with pytest.raises(ValueError):
        nb["fft"](np.ones(12))
    t = np.arange(500) / 250.0
    f, a = nb["amplitude_spectrum"](3 + 0.7 * np.sin(2 * np.pi * 40 * t), 250.0, nb["hann"](500))
    assert f[np.argmax(a)] == pytest.approx(40.0)
    assert a.max() == pytest.approx(0.7, rel=1e-6)


def test_ft04(algorithms):
    nb = algorithms("FT-04")
    rng = np.random.default_rng(1)
    f, g = rng.normal(size=50), rng.normal(size=9)
    assert nb["convolve_direct"](f, g) == pytest.approx(np.convolve(f, g))
    assert nb["convolve_fft"](f, g) == pytest.approx(np.convolve(f, g))
    assert nb["smooth_same"](f, g) == pytest.approx(np.convolve(f, g, "same"))
    kernel = np.zeros(50)
    kernel[[0, 1, -1]] = [0.6, 0.2, 0.2]
    blurred = 0.6 * f + 0.2 * np.roll(f, 1) + 0.2 * np.roll(f, -1)
    assert nb["deconvolve"](blurred, kernel, 0.0) == pytest.approx(f)


def test_ft05(algorithms):
    nb = algorithms("FT-05")
    assert nb["laplace_transform"](lambda t: t * np.exp(-t), 2.0) == pytest.approx(1 / 9, rel=1e-6)
    t = np.array([0.3, 1.0, 2.5])
    assert nb["inverse_laplace"](lambda s: 1 / (s + 1)**2, t) == pytest.approx(t * np.exp(-t), abs=1e-9)
    y, poles = nb["inverse_by_poles"]([2.0, 1.0], [1.0, 3.0, 2.0], t)
    assert y == pytest.approx(3 * np.exp(-2 * t) - np.exp(-t))
    assert np.sort(poles) == pytest.approx([-2, -1])


# ------------------------------------------------------------------ Module 5: Special functions


def test_sf01(algorithms):
    from scipy.special import eval_legendre
    nb = algorithms("SF-01")
    x = np.linspace(-1, 1, 21)
    P = nb["legendre"](35, x)
    assert P[35] == pytest.approx(eval_legendre(35, x), abs=1e-13)
    assert nb["legendre"](0, 0.3).shape == (1, 1)
    points, weights = nb["gauss_legendre"](12, 0.0, 3.0)
    assert weights @ points**23 == pytest.approx(3.0**24 / 24, rel=1e-12)
    assert weights @ np.sin(points) == pytest.approx(1 - np.cos(3.0), abs=1e-13)


def test_sf02(algorithms):
    from scipy.special import jn_zeros, jv
    nb = algorithms("SF-02")
    x = np.array([0.05, 1.0, 7.3, 60.0, 250.0])
    J = nb["bessel_all"](25, x)
    assert J == pytest.approx(jv(np.arange(26)[:, None], x), abs=1e-12)
    assert nb["bessel_series"](4, 3.0) == pytest.approx(jv(4, 3.0), abs=1e-14)
    assert nb["bessel_upward"](5, 20.0) == pytest.approx(jv(np.arange(6), 20.0), abs=1e-12)
    for m in (0, 3, 12):
        assert nb["bessel_zeros"](m, 5) == pytest.approx(jn_zeros(m, 5), rel=1e-12)


def test_sf03(algorithms):
    nb = algorithms("SF-03")
    x = np.linspace(-15, 15, 3001)
    psi = nb["oscillator_functions"](40, x)
    second = np.gradient(np.gradient(psi[7], x), x)
    middle = np.abs(x) < 4
    assert (-0.5 * second + 0.5 * x**2 * psi[7])[middle] == pytest.approx(7.5 * psi[7][middle], abs=5e-3)
    points, weights = nb["gauss_hermite"](20)
    assert weights @ np.cos(points) == pytest.approx(np.sqrt(np.pi) * np.exp(-0.25), abs=1e-13)
    X4 = nb["matrix_elements"](lambda s: s**4, 12)
    n = np.arange(12)
    assert np.diag(X4) == pytest.approx(0.75 * (2 * n**2 + 2 * n + 1), rel=1e-10)


def test_sf04(algorithms):
    from scipy.special import eval_genlaguerre, gammaln
    nb = algorithms("SF-04")
    x = np.linspace(0, 20, 30)
    assert nb["laguerre"](9, 3, x)[9] == pytest.approx(eval_genlaguerre(9, 3, x), rel=1e-10)
    assert nb["log_factorial"](40) == pytest.approx(gammaln(41), rel=1e-13)
    r = np.linspace(1e-9, 120, 60001)
    for n, l in [(1, 0), (4, 2), (5, 4)]:
        assert np.trapezoid(nb["radial_function"](n, l, r)**2 * r**2, r) == pytest.approx(1, abs=1e-6)
    overlap = nb["radial_function"](4, 1, r) * nb["radial_function"](2, 1, r) * r**2
    assert np.trapezoid(overlap, r) == pytest.approx(0, abs=1e-7)


def test_sf05(algorithms):
    from scipy.special import sph_harm_y
    nb = algorithms("SF-05")
    T, F, W = nb["sphere_rule"](16)
    for l, m in [(0, 0), (3, -3), (7, 4), (15, 0)]:
        assert nb["spherical_harmonic"](l, m, T, F) == pytest.approx(sph_harm_y(l, m, T, F), abs=1e-12)
    f = 1 + np.cos(T)**3 + np.sin(T)**2 * np.sin(2 * F)
    c = nb["expand"](f, 6, T, F, W)
    assert nb["synthesise"](c, T[:, 0], F[0]) == pytest.approx(f, abs=1e-12)
    assert np.sum(np.abs(c)**2) == pytest.approx(np.sum(W * f**2), rel=1e-12)


def test_sf06(algorithms):
    nb = algorithms("SF-06")
    x, w = np.polynomial.legendre.leggauss(200)
    a, b = nb["stieltjes"](x, w * np.sqrt(1 - x**2), 8)       # Chebyshev polynomials of the second kind
    assert b == pytest.approx(0.5, abs=1e-6)
    points, weights = nb["gauss_rule"](a, b, np.pi / 2)
    assert np.sort(points) == pytest.approx(np.cos(np.pi * np.arange(8, 0, -1) / 9), abs=1e-6)
    assert weights.sum() == pytest.approx(np.pi / 2, rel=1e-12)
    F = np.array([np.ones_like(x), x, 2 * x + 3, np.exp(1j * x)])
    Q = nb["gram_schmidt"](F, w)
    assert len(Q) == 3                                        # the third function is a combination of the first two
    assert (Q.conj() * w) @ Q.T == pytest.approx(np.eye(3), abs=1e-13)
    Q = nb["classical_gram_schmidt"](F[[0, 1, 3]], w)         # harmless for three functions
    assert (Q.conj() * w) @ Q.T == pytest.approx(np.eye(3), abs=1e-12)


def test_ca01(algorithms):
    nb = algorithms("CA-01")
    z = np.array([0.3 + 0.2j, -1.1 + 2j])
    dz, dzbar = nb["wirtinger"](lambda s: s**2 * np.conj(s), z)
    assert dz == pytest.approx(2 * np.abs(z)**2, abs=1e-8)
    assert dzbar == pytest.approx(z**2, abs=1e-8)
    assert list(nb["is_analytic"](np.sinh, z)) == [True, True]
    assert not nb["is_analytic"](np.abs, z).any()
    assert nb["complex_step"](lambda x: x**3 * np.exp(-x), 2.0) == pytest.approx(4 * np.exp(-2.0), rel=1e-14)
    assert nb["turns_of_colour"](lambda s: (s - 0.2)**3 / (s + 0.1j), 0, 1.0) == pytest.approx(2, abs=1e-9)
    assert nb["colour_code"](np.array([0, 1, -1, np.inf]))[1:3, 0] == pytest.approx([0, 0.5])


def test_ca02(algorithms):
    from scipy.special import fresnel
    nb = algorithms("CA-02")
    assert nb["polygon_integral"](lambda z: 1 / z, [1, 1j, -1, -1j, 1]) == pytest.approx(2j * np.pi, abs=1e-10)
    value = nb["path_integral"](np.exp, lambda t: t + 1j * t**2, lambda t: 1 + 2j * t, 0, 1)
    assert value == pytest.approx(np.exp(1 + 1j) - 1, abs=1e-12)
    s, c = fresnel(np.array([-3.0, 0.0, 0.4, 12.0]))
    assert nb["fresnel_tail"](np.array([-3.0, 0.0, 0.4, 12.0])) == pytest.approx(0.5 + 0.5j - c - 1j * s, abs=1e-12)


def test_ca03(algorithms):
    nb = algorithms("CA-03")
    zeta = nb["circle_points"](1 + 1j, 2.0, 100)
    assert nb["cauchy_value"](np.sin(zeta), zeta, 1 + 1j, 0.5) == pytest.approx(np.sin(0.5), abs=1e-12)
    assert nb["closed_integral"](lambda z: 1 / z, 0.1, 1.0, 64) == pytest.approx(2j * np.pi, abs=1e-12)
    c = nb["taylor_coefficients"](lambda z: 1 / (2 - z), 0.0, 1.0, 12)
    assert c == pytest.approx(0.5**np.arange(1, 14), abs=1e-14)


def test_ca04(algorithms):
    nb = algorithms("CA-04")
    assert nb["residue"](lambda z: np.exp(z) / z**2, 0, 1.0) == pytest.approx(1, abs=1e-13)
    c = nb["laurent_coefficients"](lambda z: np.exp(1 / z), 0, 1.0, 3)
    assert c == pytest.approx([1 / 6, 1 / 2, 1, 1, 0, 0, 0], abs=1e-13)
    poles, residues = nb["find_poles"](lambda z: 1 / np.sin(np.pi * z) + z**2, 0.0, 2.5)
    assert poles == pytest.approx([-2, -1, 0, 1, 2], abs=1e-8)
    assert residues == pytest.approx(np.array([1, -1, 1, -1, 1]) / np.pi, abs=1e-7)
    assert len(nb["find_poles"](np.cos, 0.0, 1.0)[0]) == 0


def test_ca05(algorithms):
    nb = algorithms("CA-05")
    t = np.linspace(0, 3, 200)
    path = (1 + t) * np.exp(-2j * np.pi * t)
    assert nb["continuous_phase"](path) == pytest.approx(np.unwrap(np.angle(path)))
    assert nb["continuous_power"](path, 0.5)[-1] == pytest.approx(-2.0, abs=1e-12)
    assert nb["continuous_power"](path, 1 / 3, turns=1)[0] == pytest.approx(np.exp(2j * np.pi / 3), abs=1e-12)
    z = np.array([2 + 1j, -2 + 1j, -2 - 1j, 0.1j])
    assert nb["sqrt_with_cut"](z, 0.3)**2 == pytest.approx(z, abs=1e-13)
    w = nb["sqrt_segment"](z, -1.0, 0.5j)
    assert w**2 == pytest.approx((z + 1) * (z - 0.5j), abs=1e-12)
    assert nb["sqrt_segment"](np.array([-1e4 + 0j]), -1.0, 0.5j)[0].real < 0


def test_vc01(algorithms):
    nb = algorithms("VC-01")
    h = 0.05
    x, y, z = np.meshgrid(*[h * np.arange(12)] * 3, indexing="ij")
    # The fourth-order formulas are exact for polynomials up to degree 4, also at the boundary.
    phi = x**4 + y**3 * z - 2 * x * z**2
    exact = np.array([4 * x**3 - 2 * z**2, 3 * y**2 * z, y**3 - 4 * x * z])
    assert nb["gradient"](phi, h, 4) == pytest.approx(exact, abs=1e-11)
    v = np.array([y * z, x**2, x * y])
    assert nb["divergence"](v, h, 2) == pytest.approx(np.zeros_like(x), abs=1e-12)
    assert nb["curl"](v, h, 2) == pytest.approx(np.array([x, 0 * x, 2 * x - z]), abs=1e-11)


def test_vc02(algorithms):
    nb = algorithms("VC-02")
    F = lambda r: np.array([-r[1], r[0], r[2]])
    helix = lambda t: (2 * np.cos(t), 2 * np.sin(t), 3 * t)
    assert nb["line_integral"](F, helix, 0, 2 * np.pi) == pytest.approx(8 * np.pi + 18 * np.pi**2, rel=1e-12)
    assert nb["curve_length"](helix, 0, 2 * np.pi) == pytest.approx(2 * np.pi * np.sqrt(13), rel=1e-12)
    cone = lambda s, phi: (s * np.cos(phi), s * np.sin(phi), s)
    ranges = ((0, 1), (0, 2 * np.pi))
    assert nb["surface_area"](cone, *ranges) == pytest.approx(np.pi * np.sqrt(2), rel=1e-10)
    assert nb["flux"](lambda r: np.array([0 * r[0], 0 * r[0], r[2]]), cone, *ranges) == pytest.approx(2 * np.pi / 3, rel=1e-10)


def test_vc03(algorithms):
    nb = algorithms("VC-03")
    ellipsoid = lambda s, t, p: (s * np.sin(t) * np.cos(p), 2 * s * np.sin(t) * np.sin(p), 3 * s * np.cos(t))
    volume = nb["volume_integral"](lambda r: 1.0 + 0 * r[0], ellipsoid, [(0, 1), (0, np.pi), (0, 2 * np.pi)])
    assert volume == pytest.approx(8 * np.pi, rel=1e-10)
    skin = lambda t, p: ellipsoid(1.0, t, p)
    assert nb["surface_integral"](lambda r: r, skin, [(0, np.pi), (0, 2 * np.pi)]) == pytest.approx(24 * np.pi, rel=1e-10)
    ellipse = lambda t: (3 * np.cos(t), np.sin(t), 0 * t)
    assert nb["closed_line_integral"](lambda r: np.array([-r[1], r[0], r[2]]), ellipse) == pytest.approx(6 * np.pi, rel=1e-12)

    t = 2 * np.pi * np.arange(400) / 400
    wire = 0.7 * np.array([np.cos(t), np.sin(t), 0 * t])
    dr = 0.7 * np.array([-np.sin(t), np.cos(t), 0 * t]) * t[1]
    B = nb["biot_savart"](np.array([0.0, 0.0, 0.4]), wire, dr)
    assert B == pytest.approx([0, 0, 0.49 / (2 * (0.49 + 0.16)**1.5)], abs=1e-12)


def test_vc04(algorithms):
    nb = algorithms("VC-04")
    cylinder = lambda s, p, z: (s * np.cos(p), s * np.sin(p), z)
    assert nb["metric"](cylinder, [2.0, 0.4, 1.0]) == pytest.approx(np.diag([1, 4, 1]), abs=1e-13)
    axes = [np.linspace(1, 2, 41), np.linspace(0, 1, 41), np.linspace(0, 1, 11)]
    q = list(np.meshgrid(*axes, indexing="ij"))
    spacing = [a[1] - a[0] for a in axes]
    f = q[0]**2 * np.cos(q[1]) + q[2]**2                      # Laplacian 3 cos p + 2
    inner = (slice(1, -1),) * 3
    assert nb["curved_laplacian"](f, cylinder, q, spacing) == pytest.approx((3 * np.cos(q[1]) + 2)[inner], abs=2e-3)
    h = nb["scale_factors"](cylinder, q)
    assert nb["curved_divergence"](np.array([q[0], 0 * q[0], q[2]]), h, spacing) == pytest.approx(3 + 0 * q[0], abs=1e-9)
    assert nb["curved_gradient"](q[0] * q[1], h, spacing)[1] == pytest.approx(1 + 0 * q[0], abs=1e-10)

    R = nb["rotation"]([1, 2, 2], 0.8)
    assert R @ R.T == pytest.approx(np.eye(3), abs=1e-14)
    assert R @ [1, 2, 2] == pytest.approx([1, 2, 2], abs=1e-14)
    assert np.trace(R) == pytest.approx(1 + 2 * np.cos(0.8))
    T = nb["turn_tensor"](np.diag([5.0, 1.0, -2.0]), R)
    assert nb["principal_values"](T)[0] == pytest.approx([5, 1, -2], abs=1e-13)
    assert nb["invariants"](T) == pytest.approx([4, -7, -10], abs=1e-12)
    assert nb["von_mises"](np.diag([7.0, 0, 0])) == pytest.approx(7)
    assert nb["von_mises"](np.eye(3) * 4) == pytest.approx(0, abs=1e-12)


def test_vm01(algorithms):
    nb = algorithms("VM-01")
    x = np.linspace(0, 2, 81)
    L = lambda s, y, dy: dy**2 / 2 + 2 * y**2                 # y'' = 4y: y = sinh 2x / sinh 4
    y, history = nb["minimise"](L, x, x / 2)
    assert y == pytest.approx(np.sinh(2 * x) / np.sinh(4), abs=1e-3)
    assert np.all(np.diff(history) <= 0)
    assert np.abs(nb["functional_gradient"](L, x, y)).max() < 1e-7
    assert history[-1] == pytest.approx(1 / np.tanh(4), rel=1e-3)


def test_vm02(algorithms):
    nb = algorithms("VM-02")
    central = lambda q, v, t: (v[0]**2 + q[0]**2 * v[1]**2) / 2 + 1 / q[0]
    acceleration = nb["lagrange_acceleration"](central, [2.0, 0.3], [0.5, 0.4])
    assert acceleration == pytest.approx([2 * 0.4**2 - 1 / 4, -2 * 0.5 * 0.4 / 2], abs=1e-7)
    q, v = nb["lagrange_motion"](central, [1.0, 0.0], [0.0, 1.2], np.linspace(0, 5, 501))
    assert q[:, 0]**2 * v[:, 1] == pytest.approx(1.2, abs=1e-6)
    assert nb["energy_function"](central, q[-1], v[-1]) == pytest.approx(1.2**2 / 2 - 1, abs=1e-6)
    t = np.linspace(0, 1, 101)
    fall = lambda q, v: v**2 / 2 - 9.81 * q
    assert nb["stationary_path"](fall, t, 0 * t) == pytest.approx(9.81 / 2 * t * (1 - t), abs=1e-8)


def test_vm03(algorithms):
    nb = algorithms("VM-03")
    x = np.linspace(0, 1, 201)
    p, q = lambda s: np.exp(s), lambda s: 0 * s
    f = lambda s: np.exp(s) * (2 - 1 + 2 * s)                 # u = x(1 - x)
    result = nb["superposition"](*nb["two_solutions"](p, q, x), f(x), x[1])
    assert result == pytest.approx(x * (1 - x), abs=1e-4)
    G = nb["green_matrix"](p, q, x)
    assert G == pytest.approx(G.T, abs=1e-13)
    assert G @ f(x[1:-1]) * x[1] == pytest.approx(result[1:-1], abs=1e-10)

    h = 0.05
    g = (np.arange(120) + 0.5) * h - 3
    X, Y = np.meshgrid(g, g, indexing="ij")
    r = np.hypot(X, Y)
    u = nb["open_space_2d"](np.exp(-4 * r**2) * 4 / np.pi, h)
    outside = r > 2
    assert u[outside] == pytest.approx(-np.log(r[outside]) / (2 * np.pi), abs=1e-4)


def test_vm04(algorithms):
    nb = algorithms("VM-04")
    one = np.ones_like
    values, u, x = nb["sturm_liouville"](one, lambda s: s**2, one, -8, 8, 500, 5)
    assert values == pytest.approx([1, 3, 5, 7, 9], abs=5e-3)  # harmonic oscillator
    assert u.T @ u * 16 / 500 == pytest.approx(np.eye(5), abs=1e-7)
    d, e, _, _ = nb["sturm_liouville_matrix"](lambda s: 1 + s, lambda s: 9 * s, lambda s: 2 - s, 0, 1, 60, (0.7, 0))
    exact = np.linalg.eigvalsh(np.diag(d) + np.diag(e, 1) + np.diag(e, -1))
    for mu in (-1, 5, 300, 1e5):
        assert nb["count_below"](mu, d, e) == np.sum(exact < mu)


def test_vm05(algorithms):
    nb = algorithms("VM-05")
    x, w = nb["gauss"](0, np.pi, 20)
    points, weights = nb["midpoints"](2, 5, 6)
    assert points == pytest.approx([2.25, 2.75, 3.25, 3.75, 4.25, 4.75])
    assert weights == pytest.approx(0.5)
    K = lambda x, y: np.sin(x) * np.sin(y)
    f = lambda s: np.sin(s) + 1
    c = (2 + np.pi / 2) / (1 - 0.3 * np.pi / 2)               # c = ∫ sin(y) u(y) dy
    exact = lambda s: f(s) + 0.3 * c * np.sin(s)
    u, everywhere = nb["nystrom"](K, f, 0.3, x, w)
    assert u == pytest.approx(exact(x), abs=1e-12)
    assert everywhere(np.array([0.1, 3.0])) == pytest.approx(exact(np.array([0.1, 3.0])), abs=1e-12)
    assert nb["neumann_series"](K, f, 0.3, x, w, 80)[-1] == pytest.approx(u, abs=1e-12)
    t = np.linspace(0, 2, 401)
    assert nb["volterra"](lambda t, s: 0 * s + 1.0 if np.ndim(s) else 1.0, np.ones_like, t) == pytest.approx(np.exp(t), rel=1e-4)
