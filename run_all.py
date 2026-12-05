"""Execute the project's notebooks in order and save their outputs in place.

    python run_all.py            # 1.1 -> 1.2 -> 1.3 -> 2.1 -> 2.2 -> 2.3 -> 3 -> 4 -> 5
    python run_all.py 2 4        # only the notebooks whose name starts with these prefixes (2.1-2.3 and 4)
    python run_all.py 1.3        # only one of the split notebooks

Every notebook runs from the repository root (the data paths are relative to it), in a fresh
kernel of the Python that runs this script. Figures are rendered at 200 dpi, the resolution
of the saved outputs. A notebook is saved even if one of its cells fails; the run then stops,
because the later notebooks execute the code of the earlier ones (1.2 and 1.3 run 1.1 and 1.2,
2.2 and 2.3 run 2.1 and 2.2, and 3, 4 and 5 run 2.1-2.3; see notebook_chain.py).
"""
import os
import re
import shutil
import sys
import tempfile
import time
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOTEBOOKS = ["1.1_business_and_inventory.ipynb", "1.2_data_quality.ipynb", "1.3_targets_and_drivers.ipynb",
             "2.1_integration_and_targets.ipynb", "2.2_team_panel.ipynb", "2.3_player_seasons.ipynb",
             "3_task_a_modeling.ipynb", "4_task_b_modeling.ipynb", "5_task_c_modeling.ipynb"]
FIGURE_DPI = 200

# The kernel reads this matplotlibrc when it starts, so every figure is drawn at FIGURE_DPI.
RC_DIR = tempfile.mkdtemp(prefix="nhl_mplrc_")
Path(RC_DIR, "matplotlibrc").write_text(f"figure.dpi: {FIGURE_DPI}\n", encoding="utf-8")
os.environ["MATPLOTLIBRC"] = RC_DIR

import nbformat                        # noqa: E402  (after MATPLOTLIBRC is set)
from nbclient import NotebookClient    # noqa: E402

# Harmless on Windows: zmq falls back to a selector thread for the default asyncio event loop.
warnings.filterwarnings("ignore", message="Proactor event loop does not implement add_reader")


# The kernel's own console messages go to a log file instead of the terminal: on Windows, joblib's
# worker cleanup prints harmless KeyError tracebacks there while 3, 4 and 5 run.
KERNEL_LOG = Path(RC_DIR, "kernel.log")


def run(path):
    """Execute one notebook in place. Returns True if every cell ran without an error."""
    nb = nbformat.read(path, as_version=4)
    client = NotebookClient(nb, timeout=None, kernel_name="python3", record_timing=False,
                            resources={"metadata": {"path": str(ROOT)}})
    start = time.time()
    ok = True
    try:
        with open(KERNEL_LOG, "a", encoding="utf-8") as log:
            client.execute(stdout=log, stderr=log)
    except Exception as error:          # a failing cell, or a kernel that died
        ok = False
        message = re.sub(r"\x1b\[[0-9;]*m", "", str(error)).strip().splitlines()   # drop terminal colours
        print(f"  {message[-1] if message else type(error).__name__}")
        print(f"  kernel messages: {KERNEL_LOG}")
    finally:
        nbformat.write(nb, path)        # keep the outputs computed so far, even after an error
    print(f"  {'done' if ok else 'FAILED'} in {time.time() - start:.0f} s, saved {path.name}")
    return ok


def main(prefixes):
    chosen = [n for n in NOTEBOOKS if not prefixes or any(n.startswith(p) for p in prefixes)]
    if not chosen:
        sys.exit(f"no notebook starts with {prefixes}; choose from {NOTEBOOKS}")
    for name in chosen:
        print(f"-> {name}", flush=True)
        if not run(ROOT / name):
            sys.exit(1)                 # the temporary folder stays, with the kernel log
    shutil.rmtree(RC_DIR, ignore_errors=True)
    print("all notebooks ran without errors")


if __name__ == "__main__":
    main(sys.argv[1:])
