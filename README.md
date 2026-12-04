# NHL Season Predictions

Machine Learning, FEUP. Group G51.

Predicting, on the day before the first game of an NHL season:
- **(a)** the final regular-season ranking of the teams (conference rank);
- **(b)** which teams will replace their head coach during the season;
- **(c)** penalty minutes (PIM) of each player

The project follows CRISP-DM, one notebook per phase:

| Notebook | Content |
|---|---|
| `01_eda.ipynb` | Business understanding and data understanding (exploratory analysis, data quality) |
| `02_data_prep.ipynb` | Data preparation: integration (pandas and SQLite), targets, features, leakage test, redundancy, outliers, missing values |
| `03_task_a_modeling.ipynb` | Task (a): algorithms, tuning, walk-forward evaluation, feature selection, model improvement with a hold-out check, feature importance and white-box models, results |
| `04_task_b_modeling.ipynb` | Task (b): baselines that need no model, preparation inside the folds, algorithms, tuning, the choice of the model inside the walk-forward, choices on the development seasons checked on hold-out seasons, interpretation |
| `05_task_c_modeling.ipynb` | Task (c): preparation inside the folds, algorithms, tuning, choices on the development seasons, model improvement checked on hold-out seasons, quantile models, interpretation |
| `06_evaluation_deployment.ipynb` | Evaluation (results against the business success criteria, review of the process, next steps) and deployment (plan, monitoring). Text only, with the map of the project in CRISP-DM |

The data (22 csv files) is in `hockey_development_data/hockey_development_data/`. The case description and the assignment are in `instructions/`.

## Tools

| Use | Tools |
|---|---|
| Analysis and modelling | Python 3.13; pandas and NumPy; SciPy (statistical tests); statsmodels (logistic regression with clustered errors, confidence intervals); scikit-learn (models, pipelines, grid search, imputation, feature selection); imbalanced-learn (SMOTE-NC and resampling inside the pipelines); joblib (parallel walk-forward, caching) |
| Database | SQLite, through Python's `sqlite3`: matching entities, consistency checks, the previous season, the targets of tasks (a) and (b), the career of the starting coach and the player-seasons of task (c) in SQL, with window functions (02, sections 3.4, 4.3, 5.4 and 10.1) |
| Visualisation | matplotlib, seaborn |
| Notebooks and reproducibility | Jupyter and VS Code; nbclient, nbformat and ipykernel (`run_all.py`); a virtual environment with pinned versions (`requirements.txt`) |
| Collaboration | Git and GitHub (a branch per member, merged into `main`); WhatsApp and Discord for communication |
| Methodology | CRISP-DM 1.0 |

## Setup

Python 3.13 (tested with 3.13.13 and 3.13.18; the saved outputs come from 3.13.18).

```
python -m venv .venv
.venv\Scripts\activate          (Windows)   |   source .venv/bin/activate   (Linux/macOS)
pip install -r requirements.txt
python run_all.py
```

- If `python` is not Python 3.13, name the version explicitly: `py -3.13 -m venv .venv` (Windows) or `python3.13 -m venv .venv` (Linux/macOS).
- If PowerShell refuses to run the activation script, skip activating and call the environment's Python directly: `.venv\Scripts\python -m pip install -r requirements.txt`, then `.venv\Scripts\python run_all.py`.

## Running the notebooks

`run_all.py` executes the notebooks in order (01, 02, 03, 04, 05) and saves their outputs (tables and figures) in the notebooks themselves, replacing the old ones. Figures are rendered at 200 dpi. It stops at the first notebook with an error, after saving it. 06 has no code, so there is nothing to run.

```
python run_all.py          # all the notebooks with code (01 to 05)
python run_all.py 02 04    # only some of them, by the start of their name
```

Approximate run times on a 12-core machine (about 50 minutes in all):

| Notebook | Time |
|---|---|
| 01 | 2 min |
| 02 | 20 s |
| 03 | 14 min |
| 04 | 17 min |
| 05 | 17 min |

If a notebook fails, the script prints the error and the path of a log with the kernel's own messages. That log also collects harmless KeyError tracebacks that joblib's worker cleanup prints on Windows while 03, 04 and 05 run.

The notebooks can also be run interactively (Jupyter or VS Code, with the `.venv` kernel). Run them from the repository root, because the data paths are relative to it.

## Notes

- 03, 04 and 05 execute the code cells of 02 and take its feature table, so the features are never copied between notebooks and nothing is saved from one notebook to the next.
- Every random step (models, resampling, bootstrap) has a fixed seed, so a run reproduces the saved results.
- In 04 and 05, `QUICK = True` (section 0) runs 3 test seasons and the first value of every grid, in seconds, to check that the code runs.
