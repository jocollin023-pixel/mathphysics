# Course guide

**Audience:** intermediate undergraduate physics students. **Length:** 16 weeks, 8 modules, 40 notebooks.

**Prerequisites:** calculus including partial derivatives, introductory mechanics and electromagnetism, basic Python (functions, loops, NumPy arrays). Quantum mechanics is introduced where it is needed.

## Learning outcomes

After the course, students can

1. turn a physical problem into a mathematical model and state its assumptions;
2. choose a numerical method and explain how it works;
3. implement fundamental algorithms with NumPy and use SciPy correctly;
4. show that a result is right, with convergence studies, conserved quantities and independent comparisons;
5. judge accuracy, stability and cost;
6. interpret results physically and present them clearly;
7. carry out a computational investigation of their own.

## Schedule

Each notebook is about three hours of work. The notebook in **bold** is suggested for class; the others are guided independent study.

| Week | Topic | Notebooks | Milestone |
|---|---|---|---|
| 1 | First- and second-order ODEs | ODE-01, **ODE-02** | |
| 2 | Oscillators, coupled systems, boundary values | **ODE-03**, ODE-04, ODE-05 | |
| 3 | Matrix operations, linear systems | LA-01, **LA-02** | Assignment 1 |
| 4 | Eigenvalues, diagonalization, Hermitian matrices | **LA-03**, LA-04, LA-05 | |
| 5 | Heat and wave equations | **PDE-01**, PDE-02 | Assignment 2 |
| 6 | Laplace, Poisson, boundary conditions | **PDE-03**, PDE-04, PDE-05 | |
| 7 | Fourier series and transforms | **FT-01**, FT-02 | Assignment 3 |
| 8 | DFT, FFT, convolution, Laplace transforms | **FT-03**, FT-04, FT-05 | |
| 9 | Legendre, Bessel, Hermite | SF-01, **SF-02**, SF-03 | Assignment 4 |
| 10 | Laguerre, spherical harmonics, orthogonality | SF-04, **SF-05**, SF-06 | Project proposal |
| 11 | Complex functions and integration | CA-01, **CA-02**, CA-03 | Assignment 5 |
| 12 | Residues and branch cuts | **CA-04**, CA-05 | |
| 13 | Vector calculus and tensors | **VC-01**, VC-02, VC-03, VC-04 | Project prototype |
| 14 | Variational methods | VM-01, **VM-02** | Assignment 6 |
| 15 | Green's functions, Sturm–Liouville problems | VM-03, **VM-04** | Project draft |
| 16 | Integral equations, review | VM-05 | Project and presentation |

Weeks with three or four notebooks are heavy (9 to 12 hours if everything is done in full). In those weeks, assign Parts I to III of the independent notebooks and exercises from only one of them. In week 13, VC-04 can be made optional for students who will not continue with continuum mechanics or relativity.

## How the modules connect

- **Modules 1 and 2** supply the tools: stepping in time, solving linear systems, eigenvalues.
- **Module 3** combines them: a partial differential equation becomes a large system of ordinary ones, or one large linear system.
- **Modules 4 and 5** solve the same problems by expansion in special functions, and explain where those functions come from.
- **Modules 6 and 7** provide the language of fields and response functions.
- **Module 8** brings everything together: minimum principles, Green's functions and operators.

Four questions return in every module: *How large is the error? Is the method stable? What does it cost? How do we know that the answer is right?*

## Assessment

| Component | Weight |
|---|---|
| Mathematical and conceptual exercises | 20% |
| Numerical implementation assignments | 25% |
| Physics application investigations | 25% |
| Final computational project | 30% |

Assignments are listed in [exercises/problem_sets](exercises/problem_sets/README.md); the final project is described in [final_project.md](exercises/problem_sets/final_project.md).
