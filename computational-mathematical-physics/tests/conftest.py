"""Notebook discovery shared by the tests."""

from pathlib import Path

import nbformat
import pytest

ROOT = Path(__file__).resolve().parents[1]
LESSONS = sorted((ROOT / "notebooks").glob("0*/*.ipynb"))
SOLUTIONS = sorted((ROOT / "exercises" / "solutions").glob("*.ipynb"))
TEMPLATE = ROOT / "notebooks" / "TEMPLATE.ipynb"


def load(path):
    return nbformat.read(path, as_version=4)


def pytest_generate_tests(metafunc):
    groups = {"lesson": LESSONS, "any_notebook": [TEMPLATE, *LESSONS, *SOLUTIONS],
              "lesson_or_template": [TEMPLATE, *LESSONS]}
    for name, paths in groups.items():
        if name in metafunc.fixturenames:
            metafunc.parametrize(name, paths, ids=lambda p: p.stem)


@pytest.fixture(scope="session")
def algorithms():
    """Return a function that runs only the `algorithm` cells of a lesson.

    The tests can then call exactly the code that students see.
    """
    def run(notebook_id):
        import numpy as np
        path = next(p for p in LESSONS if p.stem.startswith(notebook_id))
        namespace = {"np": np}
        for cell in load(path).cells:
            if cell.cell_type == "code" and "algorithm" in cell.metadata.get("tags", []):
                exec(compile(cell.source, f"{path.name}:{cell.id}", "exec"), namespace)
        return namespace
    return run
