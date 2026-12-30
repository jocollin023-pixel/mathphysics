# Instructor guide

## Running a session

One notebook is planned as about three hours of student work. A two-hour laboratory session works well like this:

| Time | Activity |
|---|---|
| 15 min | The physical question. Students write down a prediction. |
| 15 min | Part I at the board. Do not go through all of it; students can read. |
| 50 min | Part II in pairs. Students type the central algorithm themselves. |
| 10 min | Discussion: *how do we know that it is right?* |
| 25 min | Part III, changing parameters. |
| 5 min | Summary and assignment. |

Some weeks contain three notebooks. Teach the one marked **in class** in the [course guide](../COURSE_GUIDE.md) and give the others as independent study.

## Notes on the notebooks

*Key moment*: the result worth stopping for. *Misconception*: what students often believe before or after the notebook.

### Module 1: Ordinary Differential Equations

| Notebook | Key moment | Misconception |
|---|---|---|
| ODE-01 | Beyond a certain step size the solution explodes, although the exact one decays. | "The error tolerance of a solver is the error of my result." It is only the error per step. |
| ODE-02 | Euler's oscillation grows although the step looks small. Ask for explanations before showing the energy formula. | "A higher order is always better." Euler and Euler–Cromer have the same order but behave quite differently. |
| ODE-03 | The start looks irregular, but in the end every start gives the same cosine. | "At resonance force and displacement are in step." It is the velocity that is in step. |
| ODE-04 | One pendulum comes almost to rest while the other swings, and then the energy returns. | "Coupled systems have the frequencies of their parts." Coupling pushes them apart. |
| ODE-05 | A trial shot misses, a second one misses on the other side, the third one hits. | "A differential equation always has exactly one solution." With conditions at two ends there may be none. |

### Module 2: Linear Algebra and Eigenvalue Problems

| Notebook | Key moment | Misconception |
|---|---|---|
| LA-01 | A third polarizer between two crossed ones lets light through *again*. | "The order of rotations does not matter." |
| LA-02 | A tiny residual together with a large error. | "I can check a solution by inserting it." Only if the condition number is moderate. |
| LA-03 | The matrix that turns diagonal in front of your eyes. | "A different sign of an eigenvector is an error." |
| LA-04 | In the right coordinates the coupled wagons move independently. | "Every matrix can be diagonalized." |
| LA-05 | The Stern–Gerlach chain: an *additional* magnet lets atoms through. | "A measurement only reveals a value that was already there." |

### Module 3: Partial Differential Equations

| Notebook | Key moment | Misconception |
|---|---|---|
| PDE-01 | r = 0.48 against r = 0.52. Let students choose the time step first. | "Stable means accurate." The Crank–Nicolson spikes at r = 20 are the antidote. |
| PDE-02 | One careless first step spoils the order of the whole calculation. | "A smaller time step is always better." At Courant number 1 leapfrog is exact; below it ripples appear. |
| PDE-03 | Over-relaxation with the best parameter needs far fewer sweeps. | "The iteration stopped, so the result is right." The discretization error remains. |
| PDE-04 | A manufactured solution tests any solver. | "A neutral object has no field nearby." |
| PDE-05 | A careless formula at *one* end lowers the order everywhere. | "Boundary conditions are a detail." |

### Module 4: Fourier Analysis and Integral Transforms

| Notebook | Key moment | Misconception |
|---|---|---|
| FT-01 | The trapezoidal rule beats Simpson's rule for periodic functions. | "Enough harmonics will remove the Gibbs overshoot." |
| FT-02 | No pulse gets below the limit ½ for the product of the widths. | "The uncertainty relation is only quantum mechanics." It holds for every wave. |
| FT-03 | A 9 Hz wave whose samples look exactly like 1 Hz. | "A longer list of zeros improves the resolution." Only a longer measurement does. |
| FT-04 | Plain division gives nonsense where the blur has removed a frequency. | "A filter can restore everything." |
| FT-05 | The poles of the transform predict the ringing before anything is solved. | "More points always give a better inversion." Rounding errors take over. |

### Module 5: Special Functions

| Notebook | Key moment | Misconception |
|---|---|---|
| SF-01 | The recurrence is accurate where the sum of powers fails. | "The same formula on paper gives the same result in a program." |
| SF-02 | The same recurrence is excellent in one direction and useless in the other. | "A drum has harmonics like a string." |
| SF-03 | A displaced ground state swings without changing its shape. | "A quantum particle always spreads." |
| SF-04 | Excited atoms are huge, and they live long. | "The electron moves on an orbit with the radius n²." |
| SF-05 | Combining s and p orbitals makes them point in definite directions. | "The orbitals of a chemistry book are the only possible ones." |
| SF-06 | Quantum carpet: a packet spreads, disappears, and comes back. | "Gram–Schmidt always works on a computer." |

### Module 6: Complex Analysis

| Notebook | Key moment | Misconception |
|---|---|---|
| CA-01 | The complex step gives a derivative without loss of digits. | "Every smooth function of x and y is analytic." |
| CA-02 | The same integral, once oscillating wildly and once decaying quickly. | "The path never matters." It does, as soon as a singular point lies between the paths. |
| CA-03 | A *tiny* circle is a bad choice for a derivative. | "Values on the boundary say little about the inside." |
| CA-04 | Each peak of the response belongs to one pole. | "Residues are a trick for integrals." They describe physical modes. |
| CA-05 | After one turn around the branch point the root has changed its sign. | "The cut is a property of the function." It is our choice, except for its ends. |

### Module 7: Vector Calculus and Tensor Analysis

| Notebook | Key moment | Misconception |
|---|---|---|
| VC-01 | The divergence uncovers hidden charges in a measured field. | "Field lines that turn have a curl." Compare rigid rotation with the free vortex. |
| VC-02 | Moving the charge out of the closed surface makes the flux jump to zero. | "Zero flux means zero field." |
| VC-03 | The arrows inside cancel; only the edge remains. | "The theorems hold only approximately on a grid." |
| VC-04 | Twist a piece of chalk: it breaks at 45°. | "The stress at a point is one number." |

### Module 8: Variational Methods and Advanced Mathematical Physics

| Notebook | Key moment | Misconception |
|---|---|---|
| VM-01 | Beyond a certain distance the soap film has no solution any more. | "The straight line is the fastest way." |
| VM-02 | The program derives the equations of motion from L alone. | "Nature always chooses the *smallest* action." Only stationary; see exercise 8. |
| VM-03 | Reciprocity holds even for the string with unequal halves. | "The image charge is really there." |
| VM-04 | Counting negative pivots finds an eigenvalue without solving anything. | "A tube closed at one end always lacks the even harmonics." The cone does not. |
| VM-05 | The Born series diverges although the solution exists. | "If the iteration diverges, there is no solution." |

**Short of time?** Teach Parts I and II and only one of the two applications. In ODE-02 omit the frequency scan of the LC circuit, in LA-03 the shifted QR method and the sensitivity section, in PDE-01 the comparison of cost.

## Grading

Weights and suggested assignments are in [exercises/problem_sets](../exercises/problem_sets/README.md). The solutions contain a marking guide for each Level 4 investigation.

For open questions, grade the *evidence* and not agreement with the sample solution. A careful negative result deserves full marks. A correct number without validation should not receive more than half.

If you grade the exercises, remove `exercises/solutions/` from the version that students receive.

## Computer requirements

Measured in fresh kernels on a 4-core Windows server with Python 3.12, one notebook at a time. Peak memory includes Python itself.

| Notebook | Lesson | Memory | Solutions | Memory |
|---|---|---|---|---|
| ODE-01 | 6 s | 166 MB | 5 s | 148 MB |
| ODE-02 | 8 s | 169 MB | 6 s | 159 MB |
| ODE-03 | 12 s | 156 MB | 11 s | 169 MB |
| ODE-04 | 7 s | 156 MB | 5 s | 171 MB |
| ODE-05 | 6 s | 162 MB | 5 s | 148 MB |
| LA-01 | 7 s | 145 MB | 6 s | 151 MB |
| LA-02 | 6 s | 140 MB | 11 s | 137 MB |
| LA-03 | 10 s | 171 MB | 4 s | 127 MB |
| LA-04 | 6 s | 139 MB | 4 s | 108 MB |
| LA-05 | 5 s | 126 MB | 6 s | 111 MB |
| PDE-01 | 8 s | 178 MB | 4 s | 136 MB |
| PDE-02 | 5 s | 180 MB | 6 s | 502 MB |
| PDE-03 | 7 s | 127 MB | 4 s | 110 MB |
| PDE-04 | 7 s | 156 MB | 6 s | 147 MB |
| PDE-05 | 4 s | 134 MB | 4 s | 127 MB |
| FT-01 | 10 s | 176 MB | 6 s | 207 MB |
| FT-02 | 16 s | 454 MB | 8 s | 236 MB |
| FT-03 | 6 s | 230 MB | 10 s | 129 MB |
| FT-04 | 7 s | 192 MB | 6 s | 207 MB |
| FT-05 | 6 s | 195 MB | 6 s | 162 MB |
| SF-01 | 5 s | 234 MB | 6 s | 154 MB |
| SF-02 | 8 s | 158 MB | 18 s | 143 MB |
| SF-03 | 5 s | 173 MB | 4 s | 120 MB |
| SF-04 | 6 s | 140 MB | 4 s | 132 MB |
| SF-05 | 6 s | 254 MB | 7 s | 531 MB |
| SF-06 | 5 s | 161 MB | 13 s | 158 MB |
| CA-01 | 5 s | 196 MB | 4 s | 122 MB |
| CA-02 | 7 s | 381 MB | 5 s | 159 MB |
| CA-03 | 7 s | 210 MB | 6 s | 242 MB |
| CA-04 | 5 s | 153 MB | 3 s | 135 MB |
| CA-05 | 4 s | 173 MB | 5 s | 163 MB |
| VC-01 | 5 s | 256 MB | 3 s | 303 MB |
| VC-02 | 6 s | 135 MB | 6 s | 141 MB |
| VC-03 | 6 s | 363 MB | 20 s | 190 MB |
| VC-04 | 6 s | 247 MB | 4 s | 173 MB |
| VM-01 | 22 s | 155 MB | 27 s | 156 MB |
| VM-02 | 21 s | 162 MB | 15 s | 120 MB |
| VM-03 | 5 s | 199 MB | 10 s | 266 MB |
| VM-04 | 18 s | 165 MB | 7 s | 163 MB |
| VM-05 | 10 s | 201 MB | 8 s | 168 MB |
