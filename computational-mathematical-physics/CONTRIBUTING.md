# Contributing

## Writing a notebook

1. Read the notebook's row in the [implementation plan](docs/implementation_plan.md). Titles, methods and applications there are fixed; propose changes before you write.
2. Copy `notebooks/TEMPLATE.ipynb` to `notebooks/<module>/<ID>_<snake_case_title>.ipynb` and fill in the `course` metadata.
3. Follow the four parts. Aim for about 20% mathematics, 50% numerical methods and 30% applications.
4. Write the solutions as `exercises/solutions/<ID>_solutions.ipynb`.
5. Work through the checklist below.

### Rules

- **Show the algorithms.** Taught algorithms are written out in cells with the tag `algorithm`. Lessons never import from `computational_physics.numerical_methods`. A method already taught in an earlier notebook may be repeated in compact form.
- **Stand alone.** No notebook depends on another notebook, a data download or an earlier run.
- **Validate with numbers.** Use `check_close` and `check_below`. The strongest tests, in order: an exact property of the numerical method, the measured order, a conserved quantity, an independent method.
- **Do not tune a tolerance to make a check pass.** Derive the expected error, or find the bug.
- **Compare the text with the figures.** Every number in the prose must be visible in an output.
- **Reproducible.** Random numbers come from `np.random.default_rng(seed)`.
- **Small.** Under 30 s in total where possible (hard limit 120 s) and below 1 GB. See the problem sizes in the plan.

### Cell tags

| Tag | Meaning |
|---|---|
| `setup` | imports |
| `algorithm` | a taught algorithm; may use only NumPy (as `np`) and other `algorithm` cells |
| `validation` | checks |
| `interactive` | widgets; the same content must also appear in a static figure |
| `optional` | extension that may be skipped |

### Figures

Call `set_course_style()` once. Label both axes, with units. Use a title that states the finding if there is one. Distinguish curves by line style or marker as well as colour. Keep the same colour for the same method within a notebook. Explain every figure in the text below it.

### Language

Many readers are not native speakers. Prefer short sentences and common words, and define technical terms when they first appear.

## Checklist: when is a notebook complete?

- [ ] `pytest -k "ODE-02 or ode02"` (with the new ID) passes: structure, algorithms, execution
- [ ] A test in `tests/test_notebook_algorithms.py` runs its algorithms on a problem the notebook does not use
- [ ] The mathematics was checked by someone other than the author
- [ ] Every figure was looked at, and every sentence about it is true
- [ ] All exercises were solved, and the solutions run
- [ ] Its status in the implementation plan was updated

## Tests

```
pytest -m "not execution"                               # fast
pytest tests/test_notebook_execution.py -k ODE-02       # one notebook, fresh kernel
pytest                                                  # everything
```

Save notebooks with their outputs, after *Restart Kernel and Run All Cells*.
