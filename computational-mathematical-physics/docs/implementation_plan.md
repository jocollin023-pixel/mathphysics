# Implementation plan

## Phases

| Phase | Content | Status |
|---|---|---|
| 1 | Repository, environment, documentation, template | done |
| 2 | Prototypes ODE-02, LA-03, PDE-01, FT-01, with solutions | done |
| 3 | Review of the prototypes | automated and author review done. The project owner asked for all phases to continue; **an independent review by an instructor is still open** |
| 4 | The other 36 notebooks with solutions, module by module | done |
| 5 | Full test and validation | done: see below |
| 6 | Final documentation | done |

## What is tested and what is not

| Question | Evidence | Open point |
|---|---|---|
| Structure | All 40 lessons pass the template tests | Is the balance of the four parts right for your students? |
| Mathematical and numerical correctness | Each lesson contains at least 8 checks; the algorithms are tested again on a second problem. Of 200 bugs planted at random in the taught algorithms, 185 were caught; 12 of the other 15 could not change the tested result (for example a stopping limit), and tests were added for the remaining 3 | An independent reading of the derivations and solutions |
| Execution | All 80 notebooks run in a fresh kernel on Windows, Python 3.12, without warnings, below 120 s and 1 GB | Linux, macOS and conda were not tried |
| Figures | Each figure was looked at by the author | Sliders were tested by program, not by hand |
| Usability | | A trial with real students: is three hours per notebook realistic? |

## Validation strategy

1. **Inside the notebook:** `check_close` and `check_below` stop the notebook when a result is wrong.
2. **Algorithm tests:** the code in the notebook cells is extracted and run on different problems.
3. **Library tests:** the reference implementations are tested against exact solutions and SciPy.
4. **Structure tests:** headings, metadata, exercises, explained figures, seeded random numbers.
5. **Execution tests:** a fresh kernel for each notebook, at most 120 s and 1 GB, no warnings, working widgets.

Tests cannot judge explanations, physical interpretation or figure quality. Those need a human reader.

## Problem sizes

| Type | Size |
|---|---|
| ODE | 100–2,000 time steps |
| 1D PDE | 50–300 points |
| 2D PDE | 30×30 to 100×100 |
| Eigenvalue problems | 2×2 to 100×100 |
| Fourier signals | 256–4,096 samples |
| Special functions | 100–1,000 points |
| Complex-plane grids | 100×100 to 300×300 |

Short convergence studies may go beyond these sizes if the notebook stays within its time limit.

## The 40 notebooks

*From scratch* lists what students implement themselves. *Reference* is what the result is checked against. ✔ = finished.

### Module 1: Ordinary Differential Equations

| | ID | Title | From scratch | Applications | Reference |
|---|---|---|---|---|---|
| ✔ | ODE-01 | First-Order Differential Equations | Euler, improved Euler, RK2, RK4, adaptive step control | Radioactive decay, Newton cooling, rate equations | Exponential solutions, `solve_ivp` |
| ✔ | ODE-02 | Second-Order Differential Equations | Euler, Euler–Cromer, RK4 | LC circuit, pendulum | Exact oscillator, energy laws, elliptic integral |
| ✔ | ODE-03 | Damped and Driven Oscillators | RK4, extraction of steady-state amplitude and phase | Damping, resonance, driven RLC circuit | Exact transient and resonance curve, power balance |
| ✔ | ODE-04 | Coupled Differential Equations | Vector RK4, mode decomposition | Coupled oscillators and circuits | Mode frequencies, beat period, matrix exponential |
| ✔ | ODE-05 | Boundary-Value Problems | Shooting with bisection, finite differences, relaxation | Beam deflection, equilibrium profiles | Polynomial beam solutions, `solve_bvp` |

### Module 2: Linear Algebra and Eigenvalue Problems

| | ID | Title | From scratch | Applications | Reference |
|---|---|---|---|---|---|
| ✔ | LA-01 | Matrix Operations and Transformations | Matrix product, rotation matrices, composition | Rotations, coordinate changes, polarization | Orthogonality, determinant, Malus's law |
| ✔ | LA-02 | Solving Linear Systems | Gaussian elimination with pivoting, LU, Jacobi, Gauss–Seidel | Resistor networks, discretized rod | Residual, `np.linalg.solve`, Kirchhoff's laws |
| ✔ | LA-03 | Eigenvalues and Eigenvectors | Power and inverse iteration, QR algorithm | Normal modes, stability | Exact chain spectrum, `eigh` |
| ✔ | LA-04 | Matrix Diagonalization | Similarity transformation, Jacobi rotations | Coupled mechanical systems, two- and three-level quantum systems | Trace and determinant, Rabi oscillation |
| ✔ | LA-05 | Hermitian Matrices and Physical Operators | Rayleigh quotient, expectation values | Quantum observables, spin systems | Pauli algebra, spin spectra, `eigh` |

### Module 3: Partial Differential Equations

| | ID | Title | From scratch | Applications | Reference |
|---|---|---|---|---|---|
| ✔ | PDE-01 | One-Dimensional Heat Equation | Explicit, implicit, Crank–Nicolson, Thomas algorithm | Heated metal rod | Amplification factors, series solution, heat balance |
| ✔ | PDE-02 | One-Dimensional Wave Equation | Leapfrog, first step, Courant condition | Vibrating string, reflection of pulses | d'Alembert's solution, energy, exactness at Courant number 1 |
| ✔ | PDE-03 | Two-Dimensional Laplace Equation | Jacobi, Gauss–Seidel, SOR | Electrostatic potential | Series solution, optimal SOR parameter, maximum principle |
| ✔ | PDE-04 | Poisson Equation | Sparse five-point matrix, conjugate gradients | Potential of charge distributions | Manufactured solution, Gauss's law, `spsolve` |
| ✔ | PDE-05 | Boundary and Initial Conditions | Dirichlet, Neumann, Robin and periodic conditions, ghost points | Thermal, electrostatic, wave systems | Conservation with insulated ends, convergence order at boundaries |

### Module 4: Fourier Analysis and Integral Transforms

| | ID | Title | From scratch | Applications | Reference |
|---|---|---|---|---|---|
| ✔ | FT-01 | Fourier Series | Trapezoidal and Simpson coefficients, partial sums | Plucked string, cooling rod | Exact coefficients, Parseval, d'Alembert, erf solution |
| ✔ | FT-02 | Fourier Transform | Fourier integral by quadrature | Wave packets, diffraction | Gaussian pair, uncertainty product, sinc² pattern |
| ✔ | FT-03 | Discrete Fourier Transform and FFT | DFT matrix, radix-2 FFT | Signal and vibration analysis | `np.fft`, Parseval, known signal frequencies |
| ✔ | FT-04 | Convolution and Filtering | Direct and FFT convolution with zero padding | Noise reduction, instrument response | Convolution theorem, `scipy.signal`, Gaussian widths |
| ✔ | FT-05 | Laplace Transform Applications | Transform by quadrature, numerical inversion (Talbot) | Transient circuits, damped systems | SymPy transforms, `solve_ivp` |

### Module 5: Special Functions

| | ID | Title | From scratch | Applications | Reference |
|---|---|---|---|---|---|
| ✔ | SF-01 | Legendre Polynomials | Three-term recurrence, Gauss–Legendre nodes | Multipole expansion | Orthogonality, `scipy.special`, exact point-charge potential |
| ✔ | SF-02 | Bessel Functions | Power series, upward and downward recurrence, zeros | Cylindrical waves, circular membrane | `scipy.special`, Wronskian, tabulated zeros |
| ✔ | SF-03 | Hermite Polynomials | Normalized recurrence | Quantum harmonic oscillator | Orthonormality, energy levels, uncertainty product |
| ✔ | SF-04 | Laguerre Polynomials | Recurrence, weighted quadrature | Hydrogen-like radial functions | Norm, mean radius, energy levels |
| ✔ | SF-05 | Spherical Harmonics | Associated Legendre recurrence, angular quadrature | Atomic orbitals, multipole fields | Orthonormality, addition theorem, `scipy.special` |
| ✔ | SF-06 | Orthogonality and Completeness | Gauss quadrature, Gram–Schmidt, expansion | Function and quantum-state expansion | Parseval, convergence rates, conservation of norm |

### Module 6: Complex Analysis

| | ID | Title | From scratch | Applications | Reference |
|---|---|---|---|---|---|
| ✔ | CA-01 | Complex Functions and Analyticity | Domain colouring, Cauchy–Riemann test by differences | Complex potentials in electrostatics and flow | Exact derivatives, Laplace's equation |
| ✔ | CA-02 | Complex Integration | Contour quadrature for parametrized paths | Complex integrals in physical models | Antiderivatives, Fresnel integrals |
| ✔ | CA-03 | Cauchy's Integral Theorem | Closed contours, Cauchy formula, derivatives on a circle | Mean-value property of potentials, integral identities | Exact values, geometric convergence |
| ✔ | CA-04 | Residue Theorem | Pole search, residues from small circles | Real integrals, response integrals | `quad`, SymPy residues, damped-oscillator response |
| ✔ | CA-05 | Branch Cuts and Multivalued Functions | Continuous phase along a path, choice of branch | Phase and complex response functions | Jump across the cut, continuity on the Riemann surface |

### Module 7: Vector Calculus and Tensor Analysis

| | ID | Title | From scratch | Applications | Reference |
|---|---|---|---|---|---|
| ✔ | VC-01 | Gradient, Divergence, and Curl | Second- and fourth-order differences on grids | Electric, magnetic and fluid fields | Exact fields, curl grad = 0, div curl = 0 |
| ✔ | VC-02 | Line and Surface Integrals | Quadrature on paths and parametrized surfaces | Work, electric and magnetic flux | Potential differences, Gauss's law, solid angle |
| ✔ | VC-03 | Green, Gauss, and Stokes Theorems | Both sides of each theorem | Electrostatics, magnetostatics | Agreement of the two sides under refinement |
| ✔ | VC-04 | Curvilinear Coordinates and Tensors | Jacobian, metric, tensor rotation | Cylindrical and spherical fields, stress and strain | Invariants, principal stresses, Cartesian results |

### Module 8: Variational Methods and Advanced Mathematical Physics

| | ID | Title | From scratch | Applications | Reference |
|---|---|---|---|---|---|
| ✔ | VM-01 | Calculus of Variations | Discretized functional, gradient descent | Shortest paths, minimum-energy shapes | Straight line, catenary, cycloid, `scipy.optimize` |
| ✔ | VM-02 | Euler–Lagrange Equations | Discrete action, comparison with the ODE solution | Classical mechanics, action principle | `solve_ivp`, energy, stationarity of the action |
| ✔ | VM-03 | Green's Functions | Discrete Green's matrix, superposition integral | Electrostatics, localized sources | Exact 1D Green's function, symmetry, direct solution |
| ✔ | VM-04 | Sturm–Liouville Problems | Finite-difference matrices with a weight | Normal modes, quantum bound states | Exact spectra, orthogonality with weight, `eigh_tridiagonal` |
| ✔ | VM-05 | Integral Equations | Nyström method, Neumann series | Simple scattering, response models | Separable kernels, equivalent ODE, convergence with nodes |

## Design decisions

- **ODE-02 also teaches Euler–Cromer.** The specification asks for Euler, RK4 and SciPy solvers. Euler–Cromer changes one line of Euler's method and shows most clearly that order and long-time behaviour are different things.
- **Outputs are saved** in the notebooks, so that they can be read without running them. Widgets are drawn only when the notebook runs.
- **The helper package is linked** (`pip install -e .`), with a fallback to `../../src`, so that a copied course folder works without installation.
- **Files added to the specified structure:** `pyproject.toml`, `.gitignore`, `notebooks/TEMPLATE.ipynb`, this plan, and `exercises/problem_sets/final_project.md`.
