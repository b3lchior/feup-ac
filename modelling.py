"""Code shared by the modelling notebooks (3, 4 and 5) and the notebooks of the test season (6.2 and 6.4): the paired comparison
of two methods over the test seasons and its plot, the walk-forward, the scoring of task (a) and the gradient boosting of task (c)."""
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import stats
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import roc_auc_score
from statsmodels.stats.multitest import multipletests


# ---- comparing methods over the test seasons (notebooks 3, 4 and 5)

def paired_stats(gain, n_boot=10_000, seed=0):
    """Per-season gains of a method over a reference (a series indexed by season; positive = better): mean, bootstrap 95% interval
    over seasons, wins and Wilcoxon signed-rank p-value."""
    d = gain.dropna().to_numpy()
    boot = np.random.default_rng(seed).choice(d, (n_boot, len(d))).mean(axis=1)
    return {"diff": d.mean(), "lo": np.percentile(boot, 2.5), "hi": np.percentile(boot, 97.5),
            "wins": int((d > 0).sum()), "n": len(d), "p": stats.wilcoxon(d).pvalue if np.any(d != 0) and len(d) > 1 else np.nan}


def holm(p):
    """Holm-Bonferroni adjusted p-values (several methods compared with the same reference); a missing p-value stays missing."""
    p = pd.Series(p, dtype=float)
    known = p.dropna()
    if known.empty:
        return p
    return pd.Series(multipletests(known, method="holm")[1], index=known.index).reindex(p.index)


def forest_plot(ax, table, title, column, xlabel, colors=None):
    """The mean per-season difference with the reference (`column` of `table`) and its 95% interval, one line per row of `table`."""
    t = table.sort_values(column)
    for yi, (name, r) in enumerate(t.iterrows()):
        ax.errorbar(r[column], yi, xerr=[[r[column] - r["CI low"]], [r["CI high"] - r[column]]], fmt="o", capsize=3,
                    color=(colors or {}).get(name, "C0"))
    ax.axvline(0, color="k", lw=0.8)
    ax.set_yticks(range(len(t)), t.index)
    ax.set(title=title, xlabel=xlabel)


# ---- the walk-forward (notebooks 3, 4 and 5, and the test season)

def inner_splits(years, n_inner):
    """The `n_inner` last seasons of a training set, each predicted from the seasons before it: positions in the training rows,
    whose seasons are `years`."""
    seasons = np.sort(np.unique(years))
    return [(np.flatnonzero(years < v), np.flatnonzero(years == v)) for v in seasons[-n_inner:]]


def run_walk_forward(run_fold, years, make, grid=None, window=None):
    """Nested walk-forward evaluation of notebooks 4 and 5: `run_fold(make, year, grid, window)`, one outer split per test season
    of `years`, in parallel."""
    out = Parallel(n_jobs=-1)(delayed(run_fold)(make, year, grid, window) for year in years)
    return {"preds": pd.concat([o["preds"] for o in out], ignore_index=True),
            "folds": pd.DataFrame([o["fold"] for o in out]).set_index("year"),
            "estimators": {o["fold"]["year"]: o["estimator"] for o in out}}


def clip_columns(X, n, limit=3.0):
    """Clip the first n columns (the standardised continuous features) at ±limit."""
    X = np.array(X, dtype=float, copy=True)
    X[:, :n] = np.clip(X[:, :n], -limit, limit)
    return X


# ---- task (a): the scoring of a ranking (notebook 3, section 3; 6.2)

GROUP = ["year", "confID"]


def season_scores(df, score, auc=False):
    """Spearman correlation and mean absolute rank error between the ranks predicted by `score` (higher = better) and `conf_rank`,
    and optionally the AUC of `score` for the label top_half. Everything is computed inside each conference and season, the two
    conferences are averaged, and one row per season is returned.
    Tied scores share the average rank: breaking ties by row order would use the true order, because the rows are sorted by it."""
    d = df.assign(_score=np.asarray(score, dtype=float))
    d["pred_rank"] = d.groupby(GROUP)["_score"].rank(ascending=False, method="average")
    rows = []
    for (year, _), g in d.groupby(GROUP):
        rows.append({"year": year,
                     "spearman": 0.0 if g["pred_rank"].nunique() == 1 else stats.spearmanr(g["pred_rank"], g["conf_rank"])[0],
                     "auc": roc_auc_score(g["top_half"], g["_score"]) if auc else np.nan})
    out = pd.DataFrame(rows).groupby("year").mean()
    out["rank_mae"] = (d["pred_rank"] - d["conf_rank"]).abs().groupby(d["year"]).mean()
    return out[["spearman", "rank_mae", "auc"] if auc else ["spearman", "rank_mae"]]


def model_score(estimator, X):
    """One number per team, higher = better: the prediction of a regressor, or the decision value / log-odds of the class 'top half'."""
    if hasattr(estimator, "decision_function"):
        return estimator.decision_function(X)
    if hasattr(estimator, "predict_log_proba"):
        log_p = estimator.predict_log_proba(X)
        return np.nan_to_num(log_p[:, 1] - log_p[:, 0], nan=0.0, posinf=1e9, neginf=-1e9)
    if hasattr(estimator, "predict_proba"):
        return estimator.predict_proba(X)[:, 1]
    return estimator.predict(X)


class RankScorer:
    """Scorer for GridSearchCV: mean per-season Spearman of the conference ranks the model predicts.
    It is the same for both tasks, which is what makes a regressor and a classifier comparable. `meta` holds year, confID, conf_rank
    and top_half of the rows that X is sliced from (X keeps their index)."""

    def __init__(self, meta):
        self.meta = meta

    def __call__(self, estimator, X, y=None):
        return season_scores(self.meta.loc[X.index], model_score(estimator, X))["spearman"].mean()


# ---- task (c): the gradient boosting (notebook 5, sections 7 and 9; 6.4)

def boosting(loss="absolute_error", leaves=31, random_state=42, **kw):
    return HistGradientBoostingRegressor(loss=loss, learning_rate=0.05, max_iter=300, max_leaf_nodes=leaves, random_state=random_state, **kw)
