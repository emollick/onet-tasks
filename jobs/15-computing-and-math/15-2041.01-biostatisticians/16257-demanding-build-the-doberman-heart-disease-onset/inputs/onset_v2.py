#!/usr/bin/env python3
"""
onset_v2.py    DCM onset table for the Registry's annual circular
Brush Creek Doberman Heart Registry

S. Henry    first written 2019-04, last changed 2023-05-11

usage:  python onset_v2.py <folder holding dogs.csv, exams.csv, status.csv>

Prints, for males, females and both together, the percentage with DCM by
ages 3, 5, 7, 9 and 11 and 95% limits. Product-limit method.
Version 1 (2017-2018) was a spreadsheet.
"""
import sys
import pathlib
import numpy as np
import pandas as pd

AGES = [3, 5, 7, 9, 11]


def read(folder):
    p = pathlib.Path(folder)
    dogs = pd.read_csv(p / "dogs.csv", parse_dates=["date_of_birth", "enroll_date"])
    exams = pd.read_csv(p / "exams.csv", parse_dates=["exam_date", "date_lodged"])
    return dogs, exams


def settle_reviews(ex):
    """Manual 5.3: VET finding, then clear at cardiology review within 120 days -> read as clear."""
    rv = ex[(ex.examiner == "CARD") & (ex.result == "C")][["dog_id", "exam_date"]]
    rv = rv.rename(columns={"exam_date": "review"})
    m = ex[(ex.examiner == "VET") & (ex.result == "A")].merge(rv, on="dog_id")
    gap = (m.review - m.exam_date).dt.days
    flow = m.exam_id[(gap >= 0) & (gap <= 120)]
    ex.loc[ex.exam_id.isin(flow), "result"] = "C"
    return ex


def one_row_per_dog(dogs, ex):
    ex = ex[ex.result != "D"].merge(dogs[["dog_id", "date_of_birth"]], on="dog_id")
    ex["age"] = (ex.exam_date - ex.date_of_birth).dt.days / 365.25
    first_a = ex[ex.result == "A"].groupby("dog_id").age.min()
    last_x = ex.groupby("dog_id").age.max()
    d = dogs.set_index("dog_id")
    d["first_a"] = first_a
    d["last_x"] = last_x
    cl = ex[ex.result == "C"].copy()
    cl = cl[cl.age < cl.dog_id.map(first_a).fillna(99)]
    d["last_c"] = cl.groupby("dog_id").age.max()
    # onset taken as half way between the last clear examination and the first affected one;
    # if the first examination on file is already affected, that age is used
    d["event"] = d.first_a.notna()
    d["age"] = np.where(d.event, (d.first_a + d.last_c.fillna(d.first_a)) / 2, d.last_x)
    return d


def product_limit(age, event):
    t = np.sort(np.unique(age[event]))
    n = np.array([(age >= u).sum() for u in t])
    k = np.array([((age == u) & event).sum() for u in t])
    s = np.cumprod(1 - k / n)
    g = np.cumsum(k / (n * (n - k)))
    out = []
    for a in AGES:
        i = np.searchsorted(t, a, side="right") - 1
        sv, se = (1.0, 0.0) if i < 0 else (s[i], s[i] * np.sqrt(g[i]))
        out.append((1 - sv, max(0, 1 - sv - 1.96 * se), min(1, 1 - sv + 1.96 * se)))
    return out


def main():
    dogs, ex = read(sys.argv[1])
    d = one_row_per_dog(dogs, settle_reviews(ex))
    print(f"{len(d)} on file, {int(d.event.sum())} affected")
    print("group     age    pct   lower  upper")
    for name, pick in [("All", d.sex.notna()), ("Males", d.sex.str[0] == "M"), ("Females", d.sex.str[0] == "F")]:
        q = d[pick]
        for a, (f, lo, hi) in zip(AGES, product_limit(q.age.values, q.event.values)):
            print(f"{name:<8}{a:>5}{100*f:>7.1f}{100*lo:>8.1f}{100*hi:>7.1f}")


if __name__ == "__main__":
    main()
