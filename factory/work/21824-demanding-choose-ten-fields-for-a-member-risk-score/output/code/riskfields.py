"""Shared pieces: file loading, field groups, feed costs, logistic fit, field search."""
from itertools import combinations
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
import statsmodels.api as sm
from sklearn.metrics import roc_auc_score

# ---- Change these for a later run -------------------------------------------
SCORING_FILE = "scoring_file_2025-01-06.csv"    # the January file the score is tested on
SCORED_YEAR = 2024       # feature year that file describes; its outcomes fall in the year after
TRAIN_YEARS = (2022, 2023)   # feature years used to choose fields and fit weights, oldest first
PILOT_YEAR = 2022        # feature year the pilot was built on
RATES_FILE, RATES_SHEET = "feed_rates_2027.xlsx", "2027 rates"
FORMS_COUNT = "Questionnaires returned, 2025"   # row of the billing sheet used for the questionnaire
# ------------------------------------------------------------------------------

N_CALLS = 200          # people Ann calls each January
MAX_FIELDS = 10        # limit of the scoring table
BUDGET = 25_000        # recurring dollars a year, 2027 rates
SAME_IN_JANUARY = 0.99 # a field must match its settled value for this share of adults ...
TOTAL_IN_JANUARY = 0.95 # ... and January must hold this share of the settled total
SEED = 20261030
OUTCOME = "acute_next_year"
PAID = ["RX", "AD", "HR", "CE", "GR"]   # feeds with a 2027 price

# Numbers that are only labels; a weight on them would mean nothing.
CODES = ["employer_no", "zip5", "lodge_no", "ce_life_stage"]
# Overwritten in place or run after the year being predicted has begun.
HINDSIGHT = ["chronic_cond_count", "pcp_on_file", "risk_score"]
# Supplier contract ended 30 June 2024.
ENDED = ["nurseline_calls_12m"]


def load(inputs):
    inputs = Path(inputs)
    matrix = pd.read_csv(inputs / "member_year_matrix.csv")
    january = pd.read_csv(inputs / SCORING_FILE)
    dictionary = pd.read_excel(inputs / "field_dictionary.xlsx", sheet_name="Fields")
    known = matrix[matrix.feature_year == SCORED_YEAR].set_index("member_id")[OUTCOME]
    january[OUTCOME] = january.member_id.map(known)   # blank = lost eligibility
    return matrix, january, dictionary


def zero_blanks(df):
    """The scoring table reads a blank as zero, so the fit must do the same."""
    out = df.copy()
    num = [c for c in out if pd.api.types.is_numeric_dtype(out[c]) and c != OUTCOME]
    out[num] = out[num].fillna(0)
    return out


def feed_costs(inputs):
    """Recurring and set-up dollars for each feed at 2027 rates."""
    wb = openpyxl.load_workbook(Path(inputs) / RATES_FILE, data_only=True)
    rates = {r[0].value: [c.value for c in r] for r in wb[RATES_SHEET].iter_rows(min_row=6)}
    counts = {r[0].value: r[1].value for r in wb["Counts for billing"].iter_rows(min_row=2)}
    lives = counts["Covered lives, all ages"]
    adults = counts["Adults aged 18 to 64"]
    forms = counts[FORMS_COUNT]
    units = {"RX": 12, "AD": lives * 12, "HR": forms, "CE": adults, "GR": lives * 12}
    return pd.DataFrame(
        {f: {"rate": rates[f][4], "units": u, "other": rates[f][5] or 0,
             "recurring": rates[f][4] * u + (rates[f][5] or 0), "setup": rates[f][6] or 0}
         for f, u in units.items()}).T


# ---------------------------------------------------------------- model fit
def _design(df, fields):
    return np.column_stack([np.ones(len(df)), df[fields].to_numpy(float)])


def irls(X, y, ridge=1e-6, iters=100):
    """Plain logistic regression by Newton steps, halving any step that fails to improve the fit.

    Columns are scaled inside for stability. The tiny ridge only guards singular trials.
    Column 0 must be the constant.
    """
    mu, sd = X.mean(0), X.std(0)
    sd = np.where(sd > 0, sd, 1.0)
    mu[0], sd[0] = 0.0, 1.0
    A = (X - mu) / sd

    def loglik(b):
        eta = A @ b
        return (y * eta - np.logaddexp(0, eta)).sum() - ridge * (b @ b) / 2

    b = np.zeros(X.shape[1])
    b[0] = np.log(y.mean() / (1 - y.mean()))
    ll = loglik(b)
    for _ in range(iters):
        p = 1 / (1 + np.exp(-np.clip(A @ b, -500, 500)))
        H = A.T @ (A * (p * (1 - p))[:, None]) + ridge * np.eye(len(b))
        step = np.linalg.solve(H, A.T @ (y - p) - ridge * b)
        size = 1.0
        while (new := loglik(b + size * step)) < ll and size > 1e-6:
            size /= 2
        gain = new - ll
        if gain <= 0:
            break
        b, ll = b + size * step, new
        if gain < 1e-9:
            break
    p = 1 / (1 + np.exp(-np.clip(A @ b, -500, 500)))
    coef = b / sd
    coef[0] = b[0] - (b[1:] * mu[1:] / sd[1:]).sum()
    return coef, ll, p


def fit(df, fields):
    """Final-quality fit: standard errors allow for one person appearing in several years."""
    X = sm.add_constant(df[fields].astype(float), has_constant="add")
    groups = df.member_id.astype("category").cat.codes.values
    return sm.Logit(df[OUTCOME].astype(float), X).fit(
        disp=0, maxiter=100, cov_type="cluster", cov_kwds={"groups": groups})


def linear(df, fields, coef):
    return coef[0] + df[fields].to_numpy(float) @ np.asarray(coef[1:])


def search(df, candidates, k=MAX_FIELDS):
    """Best k fields by likelihood.

    Adds one field at a time, then keeps swapping one or two fields for one or two
    others until nothing improves. The pair swaps matter: some fields only show their
    worth together (rescue and controller inhalers; 'form returned' and its answers).
    """
    y = df[OUTCOME].to_numpy(float)
    Z = df[candidates].to_numpy(float)
    sd = Z.std(0)
    usable = sd > 0
    Z = (Z - Z.mean(0)) / np.where(usable, sd, 1)
    one, m = np.ones((len(y), 1)), len(candidates)
    k = min(k, int(usable.sum()))

    def X(S):
        return np.hstack([one, Z[:, S]])

    def best_add(S, q):
        """Shortlist by score test, settle by exact likelihood."""
        A = X(S)
        _, _, p = irls(A, y)
        W = p * (1 - p)
        C = A.T @ (Z * W[:, None])
        V = Z.T @ (Z * W[:, None]) - C.T @ np.linalg.solve(A.T @ (A * W[:, None]) + 1e-6 * np.eye(A.shape[1]), C)
        U = Z.T @ (y - p)
        scale = W.sum()
        o = [j for j in range(m) if j not in S and usable[j] and V[j, j] > 1e-4 * scale]
        if len(o) < q:
            return -np.inf, S
        U, V = U[o], V[np.ix_(o, o)]
        dg = np.diag(V)
        if q == 1:
            picks = [[o[j]] for j in np.argsort(-U ** 2 / dg)[:3]]
        else:
            prod = dg[:, None] * dg[None]
            det = prod - V ** 2
            stat = (U[:, None] ** 2 * dg[None] + U[None] ** 2 * dg[:, None] - 2 * np.outer(U, U) * V)
            stat = np.triu(np.where(det > 1e-3 * prod, stat / np.maximum(det, 1e-12), 0), 1)
            flat = np.argsort(-stat, axis=None)[:3]
            picks = [[o[f // len(o)], o[f % len(o)]] for f in flat]
            picks = [t for t in picks if t[0] != t[1]] or [[o[0], o[1]]]
        return max((irls(X(S + t), y)[1], S + t) for t in picks)

    S, ll = [], -np.inf
    while len(S) < k:
        ll, S = best_add(S, 1)
    while True:
        top = (ll, S)
        for q in (1, 2):
            for drop in combinations(S, q):
                trial = best_add([j for j in S if j not in drop], q)
                if len(trial[1]) == k and trial[0] > top[0] + 1e-6:
                    top = trial
        if top[0] <= ll + 1e-6:
            return [candidates[j] for j in S], ll
        ll, S = top


# ---------------------------------------------------------------- performance
def top_calls(df, score, n=N_CALLS):
    """Highest scores first; ties broken by member_id so the list can be repeated."""
    t = df.assign(_s=np.round(np.asarray(score, float), 6))
    return t.sort_values(["_s", "member_id"], ascending=[False, True]).head(n)


def january_result(january, score):
    score = np.asarray(score, float)
    known = january[OUTCOME].notna().values
    top = top_calls(january, score)
    return {"c": roc_auc_score(january[OUTCOME][known], score[known]),
            "events": int(top[OUTCOME].sum()), "not_covered": int(top[OUTCOME].isna().sum())}


def cross_validate(df, candidates, repeats=5, folds=5, k=MAX_FIELDS):
    """Whole search repeated inside each fold; a person is never in both sides.

    Returns the c-statistic over all years, then the c-statistic and the events among
    the top 200 for each year in turn.
    """
    ids = df.member_id.unique()
    y = df[OUTCOME].to_numpy(float)
    years = [df.feature_year.values == v for v in sorted(df.feature_year.unique())]
    cs, cs_year, hits = [], [], []
    for r in range(repeats):
        rng = np.random.default_rng(SEED + r)
        fold = df.member_id.map(dict(zip(ids, rng.integers(0, folds, len(ids))))).values
        s = np.zeros(len(df))
        for f in range(folds):
            tr, te = df[fold != f], df[fold == f]
            S, _ = search(tr, candidates, k)
            b, _, _ = irls(_design(tr, S), tr[OUTCOME].to_numpy(float))
            s[fold == f] = linear(te, S, b)
        cs.append(roc_auc_score(y, s))
        cs_year.append([roc_auc_score(y[yr], s[yr]) for yr in years])
        hits.append([y[yr][np.argsort(-s[yr], kind="stable")[:N_CALLS]].sum() for yr in years])
    return np.mean(cs), np.mean(cs_year, axis=0), np.mean(hits, axis=0)
