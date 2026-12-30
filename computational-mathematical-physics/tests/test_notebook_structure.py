"""Every lesson must follow the course template."""

import re

import nbformat

from conftest import load

HEADINGS = [
    "## Setup",
    "## Part I — Mathematical Foundation",
    "## Part II — Numerical Methods",
    "## Part III — Real Physics Applications",
    "## Part IV — Exercises and Investigation",
    "### Level 1 — Conceptual understanding",
    "### Level 2 — Numerical implementation",
    "### Level 3 — New physical applications",
    "### Level 4 — Independent computational investigation",
    "## Summary",
]


def markdown(nb):
    return "\n".join(c.source for c in nb.cells if c.cell_type == "markdown")


def code_cells(nb, tag=None):
    return [c for c in nb.cells if c.cell_type == "code" and (tag is None or tag in c.metadata.get("tags", []))]


def test_valid_format(any_notebook):
    nbformat.validate(load(any_notebook))


def test_headings_in_order(lesson_or_template):
    lines = markdown(load(lesson_or_template)).splitlines()
    assert [line for line in lines if line in HEADINGS] == HEADINGS


def test_metadata_and_filename(lesson):
    nb = load(lesson)
    course = nb.metadata["course"]
    assert {"id", "title", "module", "week", "estimated_minutes", "version"} <= set(course)
    assert re.fullmatch(r"[A-Z]+-\d\d_[a-z0-9_]+", lesson.stem)
    assert lesson.stem.startswith(course["id"] + "_")
    assert int(lesson.parent.name[:2]) == course["module"]
    assert nb.cells[0].source.startswith(f"# {course['id']} · ")


def test_content(lesson):
    nb = load(lesson)
    everything = "\n".join(c.source for c in code_cells(nb))
    assert len(code_cells(nb, "algorithm")) >= 2, "algorithms must be visible in the notebook"
    assert len(re.findall(r"\bcheck_(?:close|below)\(", everything)) >= 8, "too little validation"
    assert "interactive_plot(" in everything
    exercises = markdown(nb).split("## Part IV")[1]
    assert len(re.findall(r"^\d+\. ", exercises, flags=re.M)) >= 8
    assert "numerical_methods" not in everything, "lessons must show their algorithms, not import them"


def test_every_figure_is_explained(lesson):
    """A plotting cell is followed by text, possibly after a validation cell."""
    cells = load(lesson).cells
    for i, cell in enumerate(cells):
        if cell.cell_type == "code" and "plt.show()" in cell.source:
            following = [c.cell_type for c in cells[i + 1:i + 3]]
            assert "markdown" in following, f"figure in {cell.id} has no explanation"


def test_random_numbers_are_seeded(any_notebook):
    source = "\n".join(c.source for c in code_cells(load(any_notebook)))
    assert "default_rng()" not in source
    assert not re.search(r"np\.random\.(?!default_rng)", source)


def test_saved_outputs_have_no_errors_or_private_paths(any_notebook):
    for cell in code_cells(load(any_notebook)):
        for output in cell.outputs:
            assert output.output_type != "error"
            text = str(output.get("text", "")) + str(output.get("data", {}).get("text/plain", ""))
            assert not re.search(r"[A-Za-z]:\\Users|/home/|/Users/", text), f"personal path in output of {cell.id}"


def test_text_is_finished(any_notebook):
    """No placeholders are left over; LaTeX delimiters and environments are balanced."""
    template = any_notebook.stem == "TEMPLATE"
    for cell in load(any_notebook).cells:
        if cell.cell_type != "markdown":
            continue
        text = cell.source
        assert not re.search(r"TODO|FIXME|XXX|[A-Z]+_TEXT", text), f"placeholder in {cell.id}"
        assert template or "*(" not in re.sub(r"\$\$.*?\$\$|\$.*?\$", "", text, flags=re.S), f"author instruction left in {cell.id}"
        assert text.replace("$$", "").count("$") % 2 == 0, f"unbalanced $ in {cell.id}"
        assert text.count(r"\begin{") == text.count(r"\end{"), f"unbalanced environment in {cell.id}"
