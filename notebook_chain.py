import json
from pathlib import Path


def run_notebooks(paths, namespace):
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
