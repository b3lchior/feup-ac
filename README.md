# NHL Season Predictions

Machine Learning, FEUP. Group G51.

Predicting, on the day before the first game of an NHL season:
- **(a)** the final regular-season ranking of the teams (conference rank);
- **(b)** which teams will replace their head coach during the season;
- **(c)** penalty minutes (PIM) of each player

The project follows CRISP-DM. The notebooks are numbered by phase, and the two long phases are split into smaller notebooks: 1.1–1.3 for data understanding and 2.1–2.3 for data preparation. The notebooks of one of these phases share one numbering of sections, so a reference such as "1.3, section 6.1" names the notebook and its section. Modelling has one notebook per task (3, 4 and 5), and so has the deployment on the test season (6.2, 6.3 and 6.4, on the rows built in 6.1). 6.5 closes the project with the evaluation and the deployment plan.

| Notebook | Content |
|---|---|
| `1.1_business_and_inventory.ipynb` | Business understanding (goals, success criteria, data mining goals) and the start of data understanding: inventory of the tables, keys and relationships, scope (sections 1–4) |
| `1.2_data_quality.ipynb` | Data quality on six dimensions: missing data, duplicates, consistency, noise, outliers, timeliness, formats (section 5) |
| `1.3_targets_and_drivers.ipynb` | The targets of tasks (a), (b) and (c) and what drives them (section 6) |
| `2.1_integration_and_targets.ipynb` | Data preparation: the actions on data quality, loading and scope, integration (pandas and SQLite), the targets of tasks (a) and (b) (sections 1–4) |
| `2.2_team_panel.ipynb` | The team panel: features, the leakage test, redundancy, outliers, missing values (sections 5–9) |
| `2.3_player_seasons.ipynb` | The player-season table of task (c), and what the modelling notebooks take (sections 10–11) |
| `3_task_a_modeling.ipynb` | Task (a): algorithms, tuning, walk-forward evaluation, feature selection, model improvement with a hold-out check, feature importance and white-box models, results |
| `4_task_b_modeling.ipynb` | Task (b): baselines that need no model, preparation inside the folds, algorithms, tuning, the choice of the model inside the walk-forward, choices on the development seasons checked on hold-out seasons, interpretation |
| `5_task_c_modeling.ipynb` | Task (c): preparation inside the folds, algorithms, tuning, choices on the development seasons, model improvement checked on hold-out seasons, quantile models, interpretation |
| `6.1_test_season_rows.ipynb` | Deployment on the test season, 2010: its rows in the team panel and the player table, built from the test data with the functions of 2.1–2.3. The season is read from the test files, so another season works the same way (section 0) |
| `6.2_test_season_task_a.ipynb` | Task (a) on the test season: the Ridge of notebook 3 trained on 1974–2009, checked against notebook 3, and the predicted standings of each conference |
| `6.3_test_season_task_b.ipynb` | Task (b) on the test season: the random forest of notebook 4 trained on 1974–2009, checked against notebook 4, and the 4 teams flagged, next to the 4 of the coach-record rule |
| `6.4_test_season_task_c.ipynb` | Task (c) on the test season: the gradient boosting of notebook 5 and its 0.8 quantile trained on 1974–2009, checked against notebook 5, the predicted penalty minutes of every player, and the players who start 2010 with Philadelphia |
| `6.5_evaluation_deployment.ipynb` | Evaluation (results against the business success criteria, review of the process, next steps) and deployment (plan, monitoring). Text only, with the map of the project in CRISP-DM |

The development data (22 csv files, 1909–2009) is in `hockey_development_data/hockey_development_data/`. The test season, 2010, is in `hockey_test_season/hockey_test_season/`: 5 csv files with only what is known the day before its first game, and no results or target columns:

| File | Columns | Content |
|---|---|---|
| `Teams.csv` | year, lgID, tmID, franchID, confID, divID, name | The 30 teams, with their conference and division |
| `Coaches.csv` | coachID, year, tmID, lgID | The starting coach of each team |
| `Scoring.csv` | playerID, year, tmID, lgID, pos | Every player, once, with the team he starts the season with |
| `Goalies.csv` | playerID, year, tmID, lgID | Every goalie, once, with the team he starts the season with |
| `Master.csv` | all the columns | Only the people new in 2010 (149 players and 1 coach); the others are in the development `Master.csv` |

The case description and the assignment are in `instructions/`.

## Tools

| Use | Tools |
|---|---|
| Analysis and modelling | Python 3.13; pandas and NumPy; SciPy (statistical tests); statsmodels (logistic regression with clustered errors, confidence intervals); scikit-learn (models, pipelines, grid search, imputation, feature selection); imbalanced-learn (SMOTE-NC and resampling inside the pipelines); joblib (parallel walk-forward, caching) |
| Database | SQLite, through Python's `sqlite3`: matching entities, consistency checks, the previous season, the targets of tasks (a) and (b), the career of the starting coach and the player-seasons of task (c) in SQL, with window functions (2.1, sections 3.4 and 4.3; 2.2, section 5.4; 2.3, section 10.1) |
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

`run_all.py` executes the notebooks in order (1.1, 1.2, 1.3, 2.1, 2.2, 2.3, 3, 4, 5, 6.1, 6.2, 6.3, 6.4) and saves their outputs (tables and figures) in the notebooks themselves, replacing the old ones. Figures are rendered at 200 dpi. It stops at the first notebook with an error, after saving it. 6.5 has no code, so there is nothing to run.

```
python run_all.py          # all the notebooks with code (1.1 to 5, then 6.1 to 6.4)
python run_all.py 2 4      # only some of them, by the start of their name (here 2.1, 2.2, 2.3 and 4)
python run_all.py 1.3      # a single one of the split notebooks
```

Approximate run times on a 12-core machine (about 40 minutes in all):

| Notebook | Time |
|---|---|
| 1.1, 1.2, 1.3 | 3 s, 5 s, 15 s |
| 2.1, 2.2, 2.3 | 3 s, 10 s, 11 s |
| 3 | 14 min |
| 4 | 12 min |
| 5 | 12 min |
| 6.1, 6.2, 6.3, 6.4 | 22 s, 32 s, 75 s, 49 s (6.2–6.4 include running 2.1–2.3 and 6.1) |

If a notebook fails, the script prints the error and the path of a log with the kernel's own messages. That log also collects harmless KeyError tracebacks that joblib's worker cleanup prints on Windows while 3, 4 and 5 run.

The notebooks can also be run interactively (Jupyter or VS Code, with the `.venv` kernel). Run them from the repository root, because the data paths are relative to it. Any notebook can be opened and run on its own: one that continues an earlier notebook runs that notebook's code first (section 0).

## Notes

- A notebook that needs the results of earlier ones runs their code cells first, quietly, with `run_notebooks` from `notebook_chain.py`: 1.2 runs 1.1, 1.3 runs 1.1 and 1.2, 2.2 runs 2.1, 2.3 runs 2.1 and 2.2, 3, 4 and 5 run 2.1–2.3 and take their tables and feature lists, and 6.2, 6.3 and 6.4 run 2.1–2.3 and 6.1. So the features are never copied between notebooks and nothing is saved from one notebook to the next.
- `conversions.py` holds the format conversions found in 1.2 (section 5.7): the playoff depth, the months of `TeamSplits`, the birth dates and the age on 1 October. 1.2 and 2.1 import them, so both use the same mapping and functions.
- `modelling.py` holds the code that the modelling notebooks share: the paired comparison of two methods over the test seasons (bootstrap interval, Wilcoxon test, Holm correction) and its plot, the walk-forward, the scoring of task (a) and the gradient boosting of task (c). 6.2 and 6.4 take the last two from it, so the test season is predicted with the code of notebooks 3 and 5.
- Every random step (models, resampling, bootstrap) has a fixed seed, so a run reproduces the saved results. On another operating system a few scores can move in the third decimal: notebook 3's k-NN and boosting moved by about 0.001 between Linux and Windows, and the training times are those of the machine.
- In 4 and 5, `QUICK = True` (section 0) runs 3 test seasons and the first value of every grid, in seconds, to check that the code runs.
