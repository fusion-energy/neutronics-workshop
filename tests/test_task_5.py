from pathlib import Path

import pytest

from .utils import _notebook_run


@pytest.mark.parametrize("filename", Path().rglob("tasks/task_05_*/*.ipynb"))
def test_task(filename):

    print(f"Attempting to run {filename}")
    notebook, errors = _notebook_run(filename)
    assert errors == []

    if filename.name == "1_example_tritium_production.ipynb":
        output = "".join(item.get("text", "") for item in notebook.cells[-1].outputs)
        # A 1 GW D-T source consumes approximately 154 g of tritium per day.
        assert "Tritium consumed: 153.5 g/day" in output
        assert "Idealized tritium bred:" in output
