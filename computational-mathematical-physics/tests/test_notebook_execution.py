"""Run every notebook from start to finish in a fresh kernel.

Select one with, for example:  pytest tests/test_notebook_execution.py -k ODE-02
"""

import json
import re
import time

import pytest
from nbclient import NotebookClient
from nbformat.v4 import new_code_cell

from conftest import load

MAX_SECONDS = 120
MAX_MEGABYTES = 1000

MEMORY_PROBE = """
import psutil as _p
_m = _p.Process().memory_info()
try:
    import resource as _r, sys as _s                    # Linux and macOS
    _peak = _r.getrusage(_r.RUSAGE_SELF).ru_maxrss * (1 if _s.platform == 'darwin' else 1024)
except ImportError:                                     # Windows
    _peak = _m.peak_wset
print('PEAK_MB', _peak / 1e6)
"""


@pytest.mark.execution
def test_runs_in_a_fresh_kernel(any_notebook, record_property):
    nb = load(any_notebook)
    nb.cells.append(new_code_cell(MEMORY_PROBE))
    client = NotebookClient(nb, timeout=MAX_SECONDS, kernel_name="python3",
                            resources={"metadata": {"path": str(any_notebook.parent)}})
    start = time.perf_counter()
    client.execute()                                    # raises if any cell fails, checks included
    seconds = time.perf_counter() - start
    megabytes = float(re.search(r"PEAK_MB ([\d.]+)", nb.cells[-1].outputs[0].text).group(1))
    print(f"\n{any_notebook.stem}: {seconds:.1f} s, peak {megabytes:.0f} MB")

    assert seconds < MAX_SECONDS
    assert megabytes < MAX_MEGABYTES

    for cell in nb.cells:                               # warnings would confuse students
        for output in cell.get("outputs", []):
            assert not (output.output_type == "stream" and output.name == "stderr"), output.text

    # Errors inside a widget callback do not stop the notebook; look for them explicitly.
    widgets = json.dumps(nb.metadata.get("widgets", {}))
    assert '"output_type": "error"' not in widgets
    if "interactive_plot(" in "".join(c.source for c in nb.cells):
        assert "image/png" in widgets, "the interactive figure was not drawn"
