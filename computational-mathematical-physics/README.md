# Computational Mathematical Physics

A 16-week laboratory course for intermediate undergraduate physics students. Students learn to solve the mathematical problems of physics numerically: they write the algorithms themselves, test them, compare them with SciPy, and use them on real physical systems.

**Contents:** 40 lessons in 8 modules, each with worked solutions, six graded assignments and a final project. All notebooks run without errors in a fresh kernel (tested on Windows with Python 3.12). The course has not yet been reviewed by a second instructor or tried with students.

## The 40 notebooks

**Module 1: Ordinary Differential Equations**

| Notebook | Topic | Applications |
|---|---|---|
| [ODE-01](notebooks/01_ordinary_differential_equations/ODE-01_first_order_differential_equations.ipynb) | First-Order Differential Equations | A radioactive decay chain; Cooling coffee |
| [ODE-02](notebooks/01_ordinary_differential_equations/ODE-02_second_order_differential_equations.ipynb) | Second-Order Differential Equations | The LC circuit; The pendulum, beyond small oscillations |
| [ODE-03](notebooks/01_ordinary_differential_equations/ODE-03_damped_and_driven_oscillators.ipynb) | Damped and Driven Oscillators | Tuning a radio with an RLC circuit; A car on a bumpy road |
| [ODE-04](notebooks/01_ordinary_differential_equations/ODE-04_coupled_differential_equations.ipynb) | Coupled Differential Equations | Energy exchange between two pendulums; Wireless charging with coupled circuits |
| [ODE-05](notebooks/01_ordinary_differential_equations/ODE-05_boundary_value_problems.ipynb) | Boundary-Value Problems | Bending of a beam; A hanging cable |

**Module 2: Linear Algebra and Eigenvalue Problems**

| Notebook | Topic | Applications |
|---|---|---|
| [LA-01](notebooks/02_linear_algebra/LA-01_matrix_operations_and_transformations.ipynb) | Matrix Operations and Transformations | The path of the Sun; Polarized light |
| [LA-02](notebooks/02_linear_algebra/LA-02_solving_linear_systems.ipynb) | Solving Linear Systems | An electrical network; Temperature in a wall |
| [LA-03](notebooks/02_linear_algebra/LA-03_eigenvalues_and_eigenvectors.ipynb) | Eigenvalues and Eigenvectors | Normal modes of a chain of masses; Is this equilibrium stable? |
| [LA-04](notebooks/02_linear_algebra/LA-04_matrix_diagonalization.ipynb) | Matrix Diagonalization | Independent coordinates for a coupled system; A quantum bit |
| [LA-05](notebooks/02_linear_algebra/LA-05_hermitian_matrices_and_physical_operators.ipynb) | Hermitian Matrices and Physical Operators | The Stern–Gerlach experiment; Coupled spins |

**Module 3: Partial Differential Equations**

| Notebook | Topic | Applications |
|---|---|---|
| [PDE-01](notebooks/03_partial_differential_equations/PDE-01_one_dimensional_heat_equation.ipynb) | One-Dimensional Heat Equation | Heating a metal rod |
| [PDE-02](notebooks/03_partial_differential_equations/PDE-02_one_dimensional_wave_equation.ipynb) | One-Dimensional Wave Equation | The sound of a string; Reflection at a joint |
| [PDE-03](notebooks/03_partial_differential_equations/PDE-03_two_dimensional_laplace_equation.ipynb) | Two-Dimensional Laplace Equation | A capacitor with edges; Shielding |
| [PDE-04](notebooks/03_partial_differential_equations/PDE-04_poisson_equation.ipynb) | Poisson Equation | Charges in a metal box; Screening in a plasma or an electrolyte |
| [PDE-05](notebooks/03_partial_differential_equations/PDE-05_boundary_and_initial_conditions.ipynb) | Boundary and Initial Conditions | Wind chill; Does a wave stand or travel? |

**Module 4: Fourier Analysis and Integral Transforms**

| Notebook | Topic | Applications |
|---|---|---|
| [FT-01](notebooks/04_fourier_analysis/FT-01_fourier_series.ipynb) | Fourier Series | The sound of a plucked string; Cooling of a hot rod |
| [FT-02](notebooks/04_fourier_analysis/FT-02_fourier_transform.ipynb) | Fourier Transform | Diffraction; A wave packet of matter |
| [FT-03](notebooks/04_fourier_analysis/FT-03_discrete_fourier_transform_and_fft.ipynb) | Discrete Fourier Transform and FFT | A machine that vibrates; Finding a planet |
| [FT-04](notebooks/04_fourier_analysis/FT-04_convolution_and_filtering.ipynb) | Convolution and Filtering | Cleaning an electrocardiogram; How a detector changes a spectrum |
| [FT-05](notebooks/04_fourier_analysis/FT-05_laplace_transform_applications.ipynb) | Laplace Transform Applications | Switching on a circuit; A surface that is suddenly heated |

**Module 5: Special Functions**

| Notebook | Topic | Applications |
|---|---|---|
| [SF-01](notebooks/05_special_functions/SF-01_legendre_polynomials.ipynb) | Legendre Polynomials | The multipole expansion; A conducting sphere in a field |
| [SF-02](notebooks/05_special_functions/SF-02_bessel_functions.ipynb) | Bessel Functions | The drum; A wave meets a post |
| [SF-03](notebooks/05_special_functions/SF-03_hermite_polynomials.ipynb) | Hermite Polynomials | A molecule absorbs infrared light; A quantum pendulum that swings |
| [SF-04](notebooks/05_special_functions/SF-04_laguerre_polynomials.ipynb) | Laguerre Polynomials | The size of atoms; How long does an excited atom shine? |
| [SF-05](notebooks/05_special_functions/SF-05_spherical_harmonics.ipynb) | Spherical Harmonics | Atomic orbitals and the direction of bonds; A map of a planet |
| [SF-06](notebooks/05_special_functions/SF-06_orthogonality_and_completeness.ipynb) | Orthogonality and Completeness | A quantum particle between two walls |

**Module 6: Complex Analysis**

| Notebook | Topic | Applications |
|---|---|---|
| [CA-01](notebooks/06_complex_analysis/CA-01_complex_functions_and_analyticity.ipynb) | Complex Functions and Analyticity | Electric fields in two dimensions; Flow around a cylinder and around a wing |
| [CA-02](notebooks/06_complex_analysis/CA-02_complex_integration.ipynb) | Complex Integration | Circulation and flux from one integral; Light at an edge |
| [CA-03](notebooks/06_complex_analysis/CA-03_cauchys_integral_theorem.ipynb) | Cauchy's Integral Theorem | The temperature of a round plate; Absorption and refraction belong together |
| [CA-04](notebooks/06_complex_analysis/CA-04_residue_theorem.ipynb) | Residue Theorem | What happens after a kick?; A molecule with two springs |
| [CA-05](notebooks/06_complex_analysis/CA-05_branch_cuts_and_multivalued_functions.ipynb) | Branch Cuts and Multivalued Functions | The phase of a filter; Flow around a flat plate |

**Module 7: Vector Calculus and Tensor Analysis**

| Notebook | Topic | Applications |
|---|---|---|
| [VC-01](notebooks/07_vector_calculus/VC-01_gradient_divergence_and_curl.ipynb) | Gradient, Divergence, and Curl | Finding hidden charges; A wire and a whirlwind |
| [VC-02](notebooks/07_vector_calculus/VC-02_line_and_surface_integrals.ipynb) | Line and Surface Integrals | Which fields have a potential?; Gauss's law and the field of view |
| [VC-03](notebooks/07_vector_calculus/VC-03_green_gauss_and_stokes_theorems.ipynb) | Green, Gauss, and Stokes Theorems | Weighing a charge from outside; Currents and closed paths |
| [VC-04](notebooks/07_vector_calculus/VC-04_curvilinear_coordinates_and_tensors.ipynb) | Curvilinear Coordinates and Tensors | Flow around a ball in the right coordinates; Where does a shaft break? |

**Module 8: Variational Methods and Advanced Mathematical Physics**

| Notebook | Topic | Applications |
|---|---|---|
| [VM-01](notebooks/08_variational_methods/VM-01_calculus_of_variations.ipynb) | Calculus of Variations | The fastest slide; A soap film that bursts |
| [VM-02](notebooks/08_variational_methods/VM-02_euler_lagrange_equations.ipynb) | Euler–Lagrange Equations | A bead on a turning hoop; The double pendulum |
| [VM-03](notebooks/08_variational_methods/VM-03_greens_functions.ipynb) | Green's Functions | A charge near a metal wall; Many sources at once |
| [VM-04](notebooks/08_variational_methods/VM-04_sturm_liouville_problems.ipynb) | Sturm–Liouville Problems | Clarinet, saxophone, trumpet; A layer for infrared light |
| [VM-05](notebooks/08_variational_methods/VM-05_integral_equations.ipynb) | Integral Equations | A quantum particle hits an obstacle; The true capacitance of two discs |

## Quick start

You need Python 3.11 or newer.

```
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux, macOS
pip install -r requirements.txt
jupyter lab
```

Open a notebook and choose *Run → Run All Cells*. More detail, including conda and JupyterHub: [docs/installation.md](docs/installation.md).

## How a notebook is built

1. **Mathematical foundation:** a short derivation and one problem with an exact answer.
2. **Numerical methods:** the main part. Each algorithm is explained, written out, tested and pushed until it fails.
3. **Real physics applications:** realistic numbers and units, with a physical interpretation.
4. **Exercises:** from conceptual questions to an open investigation.

Lines that begin with `PASS` are checks against an exact result or an independent method. If a check fails, the notebook stops.

## Where to find things

| Path | Contents |
|---|---|
| `notebooks/` | The lessons, one folder per module, and `TEMPLATE.ipynb` |
| `exercises/` | Worked solutions, assignments and the final project |
| `src/computational_physics/` | Shared plotting, error-analysis and checking tools, and reference algorithms |
| `tests/` | Tests of the algorithms, the notebook structure, and full execution |
| `docs/` | Installation, guides for students and instructors, plan, references |

**Students** start with the [notebook guide](docs/notebook_guide.md), **instructors** with the [course guide](COURSE_GUIDE.md) and the [instructor guide](docs/instructor_guide.md), **authors** with [CONTRIBUTING.md](CONTRIBUTING.md).

## Tests

```
pytest -m "not execution"       # a few seconds
pytest                          # also runs all 80 notebooks in fresh kernels, about 10 minutes
```

License: [MIT](LICENSE).
