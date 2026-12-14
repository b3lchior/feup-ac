import pandas as pd

PLAYOFF_DEPTH = {"SC": 5, "F": 4, "SF": 3, "CF": 3, "QF": 2, "DF": 2, "CSF": 2, "PRE": 1, "DSF": 1, "CQF": 1}   # blank = missed = 0
MONTHS = ["Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar", "Apr"]


def birth_dates(people):
    parts = people[["birthYear", "birthMon", "birthDay"]]
    known = parts["birthYear"].notna()
    out = pd.Series(pd.NaT, index=people.index, dtype="datetime64[ns]")
    out[known] = pd.to_datetime(pd.DataFrame({"year": parts.loc[known, "birthYear"].astype(int),
                                              "month": parts.loc[known, "birthMon"].fillna(7).astype(int),
                                              "day": parts.loc[known, "birthDay"].fillna(15).astype(int)}), errors="coerce")
    return out


def age_on_oct1(born, season):
    start = pd.to_datetime(pd.Series(season, index=born.index).astype(int).astype(str) + "-10-01")
    return (start - born).dt.days / 365.25
