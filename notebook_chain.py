"""Run the code of earlier notebooks inside a later one, without showing their output.

The notebooks continue one another: 1.2 continues 1.1, 2.2 continues 2.1, and the modelling notebooks
(3, 4 and 5) take the tables that 2.1, 2.2 and 2.3 build. A notebook that needs an earlier one runs its
code cells first, so nothing is copied or saved from one notebook to the next.
"""
import json
from pathlib import Path


def run_notebooks(paths, namespace):
    """Run the code cells of the notebooks in `paths`, in order, inside `namespace`, and return it.

    Pass `globals()` to continue those notebooks in this one, or a new dict to keep their variables apart.
    Their output (text, tables, figures) is not shown. Lines of IPython magics (`%`, `!`) are skipped, and
    so is a cell that itself calls `run_notebooks`: the notebooks it would run are already in `paths`.
    """
    import matplotlib.pyplot as plt
    from IPython.utils.capture import capture_output

    for path in paths:
        cells = json.loads(Path(path).read_text(encoding="utf-8"))["cells"]
        for cell in cells:
            source = "".join(cell["source"])
            if cell["cell_type"] != "code" or "run_notebooks(" in source:
                continue
            source = "\n".join(line for line in source.splitlines() if not line.lstrip().startswith(("%", "!")))
            with capture_output():
                exec(compile(source, path, "exec"), namespace)
    plt.close("all")
    return namespace
