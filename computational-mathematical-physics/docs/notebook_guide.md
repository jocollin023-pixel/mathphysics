# How to work with the notebooks

Each notebook is a laboratory session of about three hours. Reading it takes an hour; *learning* it takes the rest.

## A good way to work

1. **Make a copy** and work in the copy.
2. Run the notebook once from top to bottom (*Run → Run All Cells*).
3. Go through it slowly. Before you run a cell again, **predict** what the plot will look like.
4. Change one number at a time and explain what happens.
5. Close the algorithm cell and write the algorithm again from its numbered steps.
6. Do the exercises in order. Levels 1 and 2 prepare you for levels 3 and 4.

If something behaves strangely, use *Kernel → Restart Kernel and Run All Cells*. A result that does not survive this step is not a result.

## Reading the checks

```
PASS  RK4 order: got 4.00206, expected 4
```

A check compares a computed value with something we know independently: an exact solution, a conserved quantity, a theoretical order, or a trusted library. If it fails, the notebook stops. Use `check_close` and `check_below` in your own work:

```python
from computational_physics.utilities import check_close, check_below
check_close("energy (J)", computed, expected, rtol=1e-6)     # relative tolerance
check_below("largest error (m)", error, 1e-3)
```

Set the tolerance *before* you see the result, and give a reason for it. Widening a tolerance until the check passes proves nothing.

## Is my result right?

Ask, in this order:

1. **Units and size.** Is the answer plausible?
2. **Special cases.** Does it reproduce a case with a known answer?
3. **Refinement.** Does it stop changing when the step gets smaller, at the expected rate?
4. **Physics.** Are energy, charge or probability conserved?
5. **Independence.** Does a different method agree?

## Notation

| Symbol | Meaning |
|---|---|
| $h$, $\Delta t$, $\Delta x$ | step sizes |
| $N$, $M$ | number of unknowns, harmonics or samples (defined in each notebook) |
| $O(h^p)$ | an error that shrinks like $h^p$: "order $p$" |
| rms | root mean square |

Units are SI unless stated. "Relative" on an axis means that the quantity was divided by a reference value.
