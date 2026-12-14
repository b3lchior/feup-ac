import json
from pathlib import Path

NOTEBOOKS = Path(__file__).resolve().parent.parent / "notebooks"   # one folder per phase
# the data-preparation notebooks: the modelling notebooks and the notebooks of the test season run them first
DATA_PREP = ["2.1_integration_and_targets.ipynb", "2.2_team_panel.ipynb", "2.3_player_seasons.ipynb"]


def run_notebooks(names, namespace):
    import matplotlib.pyplot as plt
    from IPython.utils.capture import capture_output

    for name in names:
        found = list(NOTEBOOKS.glob(f"*/{name}"))      # a notebook is found by its name, in the folder of its phase
        assert len(found) == 1, f"no single notebook named {name} in the folders of notebooks/"
        cells = json.loads(found[0].read_text(encoding="utf-8"))["cells"]
        for cell in cells:
            source = "".join(cell["source"])
            if cell["cell_type"] != "code" or "run_notebooks(" in source:
                continue
            source = "\n".join(line for line in source.splitlines() if not line.lstrip().startswith(("%", "!")))
            with capture_output():
                exec(compile(source, name, "exec"), namespace)
    plt.close("all")
    return namespace
