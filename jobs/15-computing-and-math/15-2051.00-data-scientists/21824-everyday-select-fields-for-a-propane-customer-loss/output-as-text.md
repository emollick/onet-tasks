# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## choose\_fields.py

[Open the file](output/choose_fields.py) · Python code, 55 KB

```
#!/usr/bin/env python3
"""
Tenmile Creek Propane - choose the fields for the customer-loss score.

TO RUN
    Put this script in the same folder as
        accounts_2024-25.csv   accounts_2025-26.csv   field_dictionary.xlsx
    then:   python choose_fields.py
    or say where things are:   python choose_fields.py --data FOLDER --out FOLDER
    It writes tenmile_loss_score_fields.xlsx. Allow about three minutes.

NEEDS   Python 3.10 or later with numpy, pandas, openpyxl, xlsxwriter.
        Built with numpy 2.5, pandas 3.0, openpyxl 3.1, xlsxwriter 3.2.

SAME NUMBERS EVERY TIME
    All random draws come from numpy's RandomState with the fixed SEED below.
    numpy guarantees that stream does not change between versions.

WHAT IT DOES
    1. Reads the dictionary and takes only the fields it says may be used.
    2. Chooses fields on 2024-25: start with none, add the field that improves a
       logistic regression most, repeat, stop when the best remaining field does
       not clear the bar (PENALTY) or the limits are hit (12 fields, 2 outside).
    3. Repeats step 2 on 1,000 resamples of the accounts, and with each route
       left out in turn.
    4. Fits the points for the kept fields on 2024-25.
    5. Opens 2025-26 for the first time and runs the check once.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import xlsxwriter

# ---------------------------------------------------------------- settings
SEED = 20260915
MAX_FIELDS = 12          # rule 1
MAX_OUTSIDE = 2          # rule 3
AUC_ALLOWANCE = 0.01     # rule 5
N_RESAMPLES = 1000       # main count of how often each field is picked
N_SIDE = 500             # the two side counts (scrambled fields; no outside limit)
CV_REPEATS, CV_FOLDS = 5, 10
KEEP_IF_PICKED = 0.80    # share of resamples needed to keep a field (or its exact repeat)
RIDGES = [1, 3, 10, 30, 100]   # shrinkage strengths tried for the second full model
DECIMALS = 4             # points are rounded to this and checked as rounded

FILE_FIT, FILE_CHECK, FILE_DICT = (
    "accounts_2024-25.csv", "accounts_2025-26.csv", "field_dictionary.xlsx")
OUT_NAME = "tenmile_loss_score_fields.xlsx"

# Two fields that say the same thing. The selection sees both. If it lands on the
# first, the second is used instead, and their picks are counted together.
#   cust_since = the year; tenure_yrs = years since then, which moves on by itself.
SWAP = {"cust_since": "tenure_yrs"}

# Pure arithmetic on other fields in the same file, so a model with no shrinkage
# cannot hold them as well: gal_24m = gal_12m + gal_prior_12m, and
# gal_per_hdd = gal_12m / one number for the whole file.
EXACT_REPEATS = ["gal_24m", "gal_per_hdd"]

# Route codes in the 2025-26 file that 2024-25 never had (dictionary, field 2).
ROUTE_MAP = {"R7A": "R7", "R7B": "R7"}

# The code that scores zero for each kept category. Others are set against it.
ZERO_CODE = {"listed_for_sale": "N", "gas_main_on_street": "N", "autopay": "N",
             "tank_owner": "CO", "delivery_type": "KF"}


# ---------------------------------------------------------------- reading
def find_data(arg):
    here = Path(__file__).resolve().parent
    for p in ([Path(arg)] if arg else [here, Path.cwd(), Path.cwd() / "inputs", here.parent / "inputs"]):
        if (p / FILE_FIT).exists():
            return p
    sys.exit(f"Cannot find {FILE_FIT}. Use --data FOLDER.")


def read_accounts(path):
    return pd.read_csv(path, dtype={"svc_zip": str})


def read_dictionary(path):
    d = pd.read_excel(path, sheet_name="Fields", header=3)
    d = d[pd.to_numeric(d["No."], errors="coerce").notna()].copy()
    d["No."] = d["No."].astype(int)
    assert len(d) == 65, "expected 65 candidates in the dictionary"
    return d.set_index("Field")


# ---------------------------------------------------------------- turning fields into columns
class Encoder:
    """Learns the layout from 2024-25 and applies the same layout to any file.
    Number -> one column (plus one for blank, if 2024-25 has blanks).
    Code   -> one column per code other than the zero code; blank is a code."""

    def __init__(self, df, fields):
        self.fields, self.spec, self.idx = fields, {}, {}
        k = 1                                             # column 0 is the constant
        for f in fields:
            s = df[f]
            if pd.api.types.is_numeric_dtype(s):
                sp = dict(kind="num", mean=s.mean(), sd=s.std(), blank=bool(s.isna().any()))
                width = 1 + sp["blank"]
            else:
                s = s.fillna("(blank)")
                zero = ZERO_CODE.get(f, s.value_counts().index[0])
                sp = dict(kind="code", zero=zero, codes=sorted(c for c in s.unique() if c != zero))
                width = len(sp["codes"])
            self.spec[f], self.idx[f] = sp, list(range(k, k + width))
            k += width

    def matrix(self, df):
        cols = [np.ones(len(df))]
        for f in self.fields:
            s, sp = df[f], self.spec[f]
            if sp["kind"] == "num":
                if s.isna().any() and not sp["blank"]:
                    sys.exit(f"{f} has blanks here but none in 2024-25, so there are no points for them.")
                cols.append(((s.fillna(sp["mean"]) - sp["mean"]) / sp["sd"]).to_numpy())
                if sp["blank"]:
                    cols.append(s.isna().to_numpy(float))
            else:
                s = s.fillna("(blank)")
                new = set(s.unique()) - set(sp["codes"]) - {sp["zero"]}
                if new:
                    sys.exit(f"{f} has codes 2024-25 never had: {sorted(new)}")
                cols += [(s == c).to_numpy(float) for c in sp["codes"]]
        return np.column_stack(cols)

    def cols(self, fields):
        return [0] + [j for f in fields for j in self.idx[f]]


# ---------------------------------------------------------------- logistic regression
def fit(X, y, w=None, ridge=0.0, start=None):
    """Logistic regression by Newton's method. w = how many times each account counts."""
    w = np.ones(len(y)) if w is None else w
    b = np.zeros(X.shape[1]) if start is None else start.copy()
    R = max(ridge, 1e-6) * np.eye(X.shape[1])             # 1e-6: numerical safety only
    R[0, 0] = 0
    for _ in range(60):
        p = 1 / (1 + np.exp(-X @ b))
        step = np.linalg.solve((X.T * (w * p * (1 - p))) @ X + R, X.T @ (w * (y - p)) - R @ b)
        b = b + step
        if np.abs(step).max() < 1e-8:
            break
    return b


def auc(y, s):
    r = pd.Series(s).rank().to_numpy()
    n1 = y.sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * (len(y) - n1))


def choose(X, y, enc, outside, w=None, max_outside=MAX_OUTSIDE, stop=True):
    """Add the best field, one at a time. A field's gain is its score statistic less
    PENALTY = log(number of leavers) for every column it needs, so a 13-ZIP field
    must earn 12 times what a single number must. stop=False runs on to 12 fields."""
    w = np.ones(len(y)) if w is None else w
    use = w > 0
    X, y, w = X[use], y[use], w[use]
    penalty = np.log((w * y).sum()) if stop else 0.0
    chosen, cols, b = [], [0], np.zeros(1)
    while len(chosen) < MAX_FIELDS:
        b = fit(X[:, cols], y, w, start=b)
        p = 1 / (1 + np.exp(-X[:, cols] @ b))
        U = X.T @ (w * (y - p))
        I = (X.T * (w * p * (1 - p))) @ X
        V = I - I[:, cols] @ np.linalg.solve(I[np.ix_(cols, cols)] + 1e-9 * np.eye(len(cols)), I[cols, :])
        best, best_gain = None, 0.0
        full_outside = sum(f in outside for f in chosen) >= max_outside
        for f in enc.fields:
            if f in chosen or (f in outside and full_outside):
                continue
            j = [c for c in enc.idx[f] if I[c, c] > 0 and V[c, c] > 1e-4 * I[c, c]]
            if not j:
                continue                                  # nothing new in this field at all
            stat = U[j] @ np.linalg.pinv(V[np.ix_(j, j)], rcond=1e-6) @ U[j]
            if stat - penalty * len(j) > best_gain:
                best, best_gain = f, stat - penalty * len(j)
        if best is None:
            break
        chosen.append(best)
        cols = cols + enc.idx[best]
        b = np.append(b, np.zeros(len(enc.idx[best])))
    return chosen


def folds(y, rng):
    """Ten parts with the same share of leavers in each."""
    part = np.empty(len(y), int)
    for v in (0, 1):
        i = np.flatnonzero(y == v)
        part[rng.permutation(i)] = np.arange(len(i)) % CV_FOLDS
    return part


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data")
    ap.add_argument("--out")
    args = ap.parse_args()
    data = find_data(args.data)
    out = Path(args.out) if args.out else Path(__file__).resolve().parent
    say = lambda *a: print(*a, flush=True)

    dic = read_dictionary(data / FILE_DICT)
    allowed = list(dic.index[dic["May be used for scoring"] == "Yes"])
    late = list(dic.index[dic["Filled in"] == "During or after season"])
    barred = [f for f in dic.index if f not in allowed and f not in late]
    assert not set(late) & set(allowed) and barred == ["credit_band"]
    outside = set(dic.index[dic["Source"].str.startswith("Outside")])

    a = read_accounts(data / FILE_FIT)
    assert len(a) == 3640 and a.left_flag.sum() == 463, "2024-25 file differs from the dictionary's counts"
    y = a.left_flag.to_numpy(float)
    n = len(a)
    enc = Encoder(a, allowed)
    X = enc.matrix(a)

    # ---- choose on all 2024-25 accounts
    first_pick = choose(X, y, enc, outside)
    say("Chosen on all 2024-25 accounts:", first_pick)

    # ---- repeat on resampled accounts
    def count_picks(rng, reps, scramble=None, max_outside=MAX_OUTSIDE):
        picks = []
        for _ in range(reps):
            w = np.bincount(rng.randint(0, n, n), minlength=n).astype(float)
            Z = X
            if scramble:                                  # break the link between these fields and leaving
                Z = X.copy()
                c = enc.cols(scramble)[1:]
                Z[:, c] = X[rng.permutation(n)][:, c]
            picks.append(set(choose(Z, y, enc, outside, w, max_outside)))
        return picks

    say(f"Repeating the choice on {N_RESAMPLES} resamples ...")
    picks = count_picks(np.random.RandomState(SEED), N_RESAMPLES)
    freq = {f: np.mean([f in p for p in picks]) for f in allowed}
    twin = {**SWAP, **{v: k for k, v in SWAP.items()}}
    pair = {f: np.mean([f in p or twin.get(f) in p for p in picks]) for f in allowed}

    # ---- leave one route out
    routes = sorted(a.route_code.unique())
    by_route = {r: choose(X, y, enc, outside, (a.route_code != r).to_numpy(float)) for r in routes}
    route_runs = {f: sum(f in s for s in by_route.values()) for f in allowed}

    # ---- kept list: chosen on all accounts, and in most resamples
    kept = [SWAP.get(f, f) for f in first_pick]
    kept = [f for f in dict.fromkeys(kept) if pair[f] >= KEEP_IF_PICKED]
    dropped = [f for f in allowed if f not in kept]
    assert len(kept) <= MAX_FIELDS and len(outside & set(kept)) <= MAX_OUTSIDE
    same_list = sum({SWAP.get(f, f) for f in s} == set(kept) for s in by_route.values())
    say("Kept:", kept, "| route-out runs giving the same list:", same_list)

    say(f"Side counts ({N_SIDE} resamples each) ...")
    scr = count_picks(np.random.RandomState(SEED + 1), N_SIDE, scramble=dropped)
    noise = [np.mean([f in p for p in scr]) for f in dropped]
    free = count_picks(np.random.RandomState(SEED + 2), N_SIDE, max_outside=99)
    pump_free = np.mean(["heat_pump_permit_24m" in p for p in free])

    # ---- final points, in the field's own units
    C = enc.cols(kept)
    b = fit(X[:, C], y)
    expected = 1 / (1 + np.exp(-X[:, C] @ b))             # chance of leaving from the kept fields alone
    d2 = lambda bb, cc: -2 * np.sum(y * (X[:, cc] @ bb) - np.logaddexp(0, X[:, cc] @ bb))
    loss = {f: d2(fit(X[:, enc.cols([g for g in kept if g != f])], y), enc.cols([g for g in kept if g != f]))
            - d2(b, C) for f in kept}

    def own_units(bb):
        """Standardised coefficients -> {(field, applies to): points} and the constant."""
        pts, const, k = {}, bb[0], 1
        for f in kept:
            sp = enc.spec[f]
            if sp["kind"] == "num":
                slope = bb[k] / sp["sd"]
                const -= slope * sp["mean"]
                pts[f, "each"] = slope
                if sp["blank"]:
                    pts[f, "(blank)"] = bb[k + 1] + slope * sp["mean"]
            else:
                pts[f, sp["zero"]] = 0.0
                pts.update({(f, c): bb[k + i] for i, c in enumerate(sp["codes"])})
            k += len(enc.idx[f])
        return pts, const

    raw_pts, raw_const = own_units(b)
    points = {k: round(v, DECIMALS) + 0.0 for k, v in raw_pts.items()}
    const = round(raw_const, DECIMALS)

    rng = np.random.RandomState(SEED + 3)
    boot = []
    for _ in range(N_RESAMPLES):
        w = np.bincount(rng.randint(0, n, n), minlength=n).astype(float)
        pt, cn = own_units(fit(X[:, C], y, w, start=b))
        boot.append({**pt, "const": cn})
    boot = pd.DataFrame({k: [r[k] for r in boot] for k in boot[0]}.values(),
                        index=range(len(boot[0]))).T
    boot_keys = list(raw_pts) + ["const"]
    rng95 = {k: (boot[i].quantile(.025), boot[i].quantile(.975)) for i, k in enumerate(boot_keys)}

    def field_points(df, f):
        if enc.spec[f]["kind"] == "num":
            p = df[f] * points[f, "each"]
            return p.fillna(points[f, "(blank)"]) if enc.spec[f]["blank"] else p
        return df[f].map({c: v for (g, c), v in points.items() if g == f})

    def table_score(df):
        """Exactly what the scoring table will do: rounded points, multiply and add."""
        s = const + sum(field_points(df, f) for f in kept)
        assert s.notna().all(), "a kept field has a blank or code with no points"
        return s.to_numpy()

    # ---- cross-validated AUC inside 2024-25
    say("Cross-validating inside 2024-25 ...")
    full_cols = enc.cols([f for f in allowed if f not in EXACT_REPEATS])
    all_cols = enc.cols(allowed)

    def cross_validate(sets, extras=False):
        """Average AUC over the repeats. Same folds every time it is called."""
        tally, rng = {}, np.random.RandomState(SEED + 4)
        for _ in range(CV_REPEATS):
            part, score = folds(y, rng), {}
            for k in range(CV_FOLDS):
                tr, te = part != k, part == k

                def hold(name, cols, ridge=0.0):
                    score.setdefault(name, np.zeros(n))[te] = (
                        X[np.ix_(te, cols)] @ fit(X[np.ix_(tr, cols)], y[tr], ridge=ridge))

                for name, s in sets.items():
                    hold(name, enc.cols(s))
                if extras:
                    hold(("redo",), enc.cols(choose(X[tr], y[tr], enc, outside)))
                    hold(("full",), full_cols)
                    for r in RIDGES:
                        hold(("ridge", r), all_cols, r)
            for name, s in score.items():
                tally.setdefault(name, []).append(auc(y, s))
        return {k: np.mean(v) for k, v in tally.items()}

    swap = lambda old, new: [new if g == old else g for g in kept]
    sets = {("kept",): kept}
    sets.update({("out", f): [g for g in kept if g != f] for f in kept})
    sets.update({("add", f): kept + [f] for f in dropped})
    for old, new in [("price_vs_area", "last_price_gal"), ("tenure_yrs", "cust_since"),
                     ("listed_for_sale", "heat_pump_permit_24m"), ("gas_main_on_street", "heat_pump_permit_24m")]:
        sets["swap", old, new] = swap(old, new)
    cv = cross_validate(sets, extras=True)
    worth = {f: cv["kept",] - cv["out", f] for f in kept} | {f: cv["add", f] - cv["kept",] for f in dropped}

    # importance = AUC lost when the field is taken out (fit lost breaks a tie)
    order = sorted(kept, key=lambda f: (-round(worth[f], 4), -loss[f]))
    by_gain = sorted((f for f in dropped if f != "cust_since" and f not in outside), key=lambda f: -freq[f])
    cv.update(cross_validate({("first", k): order[:k] for k in range(1, len(order))} |
                             {("first", len(order) + 2): order + by_gain[:2]}))
    cv["first", len(order)] = cv["kept",]
    ridge = max(RIDGES, key=lambda r: cv["ridge", r])
    cv_full = max(cv["full",], cv["ridge", ridge])
    enough = min(k for k in range(1, len(order) + 1) if cv["first", k] >= cv_full - AUC_ALLOWANCE)

    # ================================================================ THE CHECK
    # 2025-26 is opened here for the first time. Nothing above this line has seen it,
    # and nothing below changes the fields or the points.
    say("Running the 2025-26 check ...")
    c = read_accounts(data / FILE_CHECK)
    assert len(c) == 3534 and c.left_flag.sum() == 387, "2025-26 file differs from the dictionary's counts"
    yc = c.left_flag.to_numpy(float)
    s_short = table_score(c)
    Xc = enc.matrix(c.assign(route_code=c.route_code.replace(ROUTE_MAP)))
    s_full = Xc[:, full_cols] @ fit(X[:, full_cols], y)
    s_ridge = Xc[:, all_cols] @ fit(X[:, all_cols], y, ridge=ridge)
    A = {"short": auc(yc, s_short), "full": auc(yc, s_full), "ridge": auc(yc, s_ridge)}
    rng = np.random.RandomState(SEED + 5)
    diffs = []
    for _ in range(2000):
        i = rng.randint(0, len(c), len(c))
        sh = auc(yc[i], s_short[i])
        diffs.append((sh - auc(yc[i], s_full[i]), sh - auc(yc[i], s_ridge[i])))
    band = np.percentile(np.array(diffs), [2.5, 97.5], axis=0)
    both = c.acct_no.isin(a.acct_no).to_numpy()
    p_short = 1 / (1 + np.exp(-s_short))
    tenth = (pd.Series(-s_short).rank(method="first").to_numpy() - 1) * 10 // len(c)
    blankc = c.gal_chg_pct.isna().to_numpy()
    res = dict(A=A, band=band, both=both, yc=yc, s_short=s_short, s_full=s_full, s_ridge=s_ridge, p=p_short,
               tenth=tenth, ridge=ridge, n=len(c), blank=blankc, p_fit=expected, y_fit=y)
    say({k: round(v, 4) for k, v in A.items()})

    ctx = dict(a=a, c=c, y=y, expected=expected, dic=dic, allowed=allowed, late=late, kept=kept, order=order, enc=enc,
               freq=freq, pair=pair, route_runs=route_runs, routes=routes, same_list=same_list, by_route=by_route,
               first_pick=first_pick, noise=noise, pump_free=pump_free, points=points, const=const, rng95=rng95,
               worth=worth, loss=loss, cv=cv, cv_full=cv_full, enough=enough, by_gain=by_gain, res=res, outside=outside,
               field_points=field_points, table_score=table_score)
    ctx["why"], ctx["repeats"] = reasons(ctx)
    out.mkdir(parents=True, exist_ok=True)
    write_book(out / OUT_NAME, ctx)
    say("Wrote", out / OUT_NAME)


# ---------------------------------------------------------------- the reason for every field
def reasons(x):
    """Wording is fixed; every number in it is worked out from the 2024-25 file."""
    a, y, e = x["a"], x["y"], x["expected"]
    KF, WC = a.delivery_type == "KF", a.delivery_type == "WC"

    def ve(mask):
        m = np.asarray(mask)
        return f"{y[m].sum():.0f} of {m.sum():,} left, {e[m].sum():.0f} expected"

    rate = lambda m: f"{100 * y[np.asarray(m)].mean():.1f}%"
    cor = lambda f, g: f"{a[[f, g]].corr().iloc[0, 1]:.2f}"
    q = lambda f, p: a[f].quantile(p)
    top = lambda f: a[f] >= q(f, .75)
    low = lambda f: a[f] <= q(f, .25)
    cnt = lambda m: f"{int(np.asarray(m).sum()):,}"
    pk = lambda f: f"{100 * x['freq'][f]:.1f}%"
    dz = lambda f: f"{x['worth'][f]:+.4f}"
    zr = a.groupby("svc_zip").left_flag.mean()
    sizes = a.groupby("tank_size_gal").left_flag.agg(["size", "mean"])
    sizes = 100 * sizes[sizes["size"] > 500]["mean"]
    fee_rest = a.fees_12m - 15 * a.late_pays_12m - 35 * a.nsf_12m - 99 * a.runouts_12m
    assert set(fee_rest.round(2)) == {0.0, 45.0} and (fee_rest[KF].round(2) == 0).all()
    assert (a.tank_rent_12m[a.tank_owner == "CU"] == 0).all()
    assert a.gal_chg_pct.isna()[a.intro_price == "Y"].all()
    assert (a.email_on_file[a.ebill == "Y"] == "Y").all()
    lo_rent = (a.tank_owner == "CO") & (a.tank_rent_12m == 0)
    pair = f"{100 * x['pair']['tenure_yrs']:.1f}%"
    cvk = x["cv"]["kept",]
    big = a.past_due_91.nlargest(2)                       # two large balances carry past_due_91
    assert y[big.index].all()
    rest91 = (a.past_due_91 > 0) & ~a.index.isin(big.index)
    for m in (KF, WC):                                    # autopay gap holds in both delivery types
        assert y[m & (a.autopay == "Y")].mean() < y[m & (a.autopay == "N")].mean()

    W, R = {}, {}

    # ---- kept
    W["listed_for_sale"] = f"Strongest single sign. {rate(a.listed_for_sale == 'Y')} of listed houses left against {rate(a.listed_for_sale == 'N')} of the rest. Uses one of the two outside places."
    W["tank_owner"] = f"A customer who owns the tank can switch dealers without a tank swap. {rate(a.tank_owner == 'CU')} left against {rate(a.tank_owner == 'CO')} on company tanks."
    W["gas_main_on_street"] = f"Natural gas is there to switch to. {rate(a.gas_main_on_street == 'Y')} left against {rate(a.gas_main_on_street == 'N')} with no main. Uses the second outside place."
    W["delivery_type"] = f"Will-call customers choose whether to order at all. {rate(WC)} left against {rate(KF)} on keep-full."
    W["price_calls_12m"] = f"Asking about price comes before leaving. Left: {rate(a.price_calls_12m == 0)} with no price call, {rate(a.price_calls_12m == 1)} with one, {rate(a.price_calls_12m >= 2)} with two or more."
    W["gal_chg_pct"] = f"Falling use comes before leaving. {rate(low('gal_chg_pct'))} left where gallons fell {-q('gal_chg_pct', .25):.0f}% or more, {rate(top('gal_chg_pct'))} where they rose {q('gal_chg_pct', .75):.0f}% or more. Blank (under two years) has its own points: {rate(a.gal_chg_pct.isna())} left."
    W["price_vs_area"] = f"What the customer sees when comparing quotes. {rate(top('price_vs_area'))} left where we were {100 * q('price_vs_area', .75):.0f} cents or more above the area, {rate(low('price_vs_area'))} where {-100 * q('price_vs_area', .25):.0f} cents or more below. The dictionary lists it as back office and it loads itself, so I did not count it as outside. With last_price_gal in its place the AUC falls {cvk - x['cv']['swap', 'price_vs_area', 'last_price_gal']:.4f}."
    W["complaints_12m"] = f"Each logged complaint raises the risk. Left: {rate(a.complaints_12m == 0)} with no complaint, {rate(a.complaints_12m == 1)} with one, {rate(a.complaints_12m >= 2)} with two or more."
    W["autopay"] = f"{rate(a.autopay == 'Y')} of automatic payers left against {rate(a.autopay == 'N')} of the rest, and the gap holds within will-call and within keep-full."
    W["tenure_yrs"] = f"{rate(low('tenure_yrs'))} of customers of {q('tenure_yrs', .25):.0f} years or less left, {rate(top('tenure_yrs'))} of those of {q('tenure_yrs', .75):.0f} years or more. cust_since says the same thing, so the two split the picks; one or the other was picked in {pair}. Kept this one because it moves on each year by itself."

    # ---- dropped: repeats another field
    W["cust_since"] = f"The same fact as tenure_yrs, written as a year, and picked slightly more often. One or the other was picked in {pair}, and the AUC is {x['cv']['swap', 'tenure_yrs', 'cust_since']:.4f} with this one against {cvk:.4f} with tenure_yrs. With a year in the table the constant would need resetting every July."
    R["cust_since"] = "tenure_yrs"
    W["gal_24m"] = f"Exactly gal_12m plus gal_prior_12m. Largest quarter: {ve(top('gal_24m'))}. What matters is the change between those two, which gal_chg_pct carries."
    R["gal_24m"] = "gal_12m, gal_prior_12m"
    W["gal_per_hdd"] = "gal_12m divided by the same 5,310 degree days for every account, so it ranks customers exactly as gal_12m does."
    R["gal_per_hdd"] = "gal_12m"
    W["gal_12m"] = f"Size of use does not separate leavers: {rate(low('gal_12m'))} of the smallest quarter left and {rate(top('gal_12m'))} of the largest. The useful part is the change from last year, in gal_chg_pct."
    R["gal_12m"] = "gal_chg_pct"
    W["gal_prior_12m"] = f"Moves with gal_12m (correlation {cor('gal_prior_12m', 'gal_12m')}); its useful part is in gal_chg_pct. Largest quarter: {ve(top('gal_prior_12m'))}. Its blanks are the same {cnt(a.gal_prior_12m.isna())} accounts already given blank points there."
    R["gal_prior_12m"] = "gal_12m, gal_chg_pct"
    W["revenue_12m"] = f"Gallons times price, plus rent and fees; correlation with gal_12m {cor('revenue_12m', 'gal_12m')}. Like gallons, it is flat: {rate(low('revenue_12m'))} of the smallest bills left, {rate(top('revenue_12m'))} of the largest."
    R["revenue_12m"] = "gal_12m"
    W["avg_drop_gal"] = f"gal_12m divided by deliveries_12m, and set largely by tank size (correlation {cor('avg_drop_gal', 'tank_size_gal')}). Largest drops: {ve(top('avg_drop_gal'))}."
    R["avg_drop_gal"] = "gal_12m, deliveries_12m"
    W["last_price_gal"] = f"Our price without the comparison. price_vs_area is this price less the area average (correlation {cor('last_price_gal', 'price_vs_area')}) and tells leavers apart better. Highest-priced quarter: {ve(top('last_price_gal'))}."
    R["last_price_gal"] = "price_vs_area"
    W["avg_price_12m"] = f"A year's average of last_price_gal (correlation {cor('avg_price_12m', 'last_price_gal')}), so price_vs_area covers it too. Highest quarter: {ve(top('avg_price_12m'))}."
    R["avg_price_12m"] = "last_price_gal, price_vs_area"
    W["margin_gal"] = f"Tracks the customer's average price almost exactly (correlation with avg_price_12m {cor('margin_gal', 'avg_price_12m')}). The customer reacts to price, not our margin. Highest quarter: {ve(top('margin_gal'))}."
    R["margin_gal"] = "avg_price_12m, price_vs_area"
    W["tank_rent_12m"] = f"No customer-owned tank is billed rent, so zero rent mostly means the customer owns the tank. Company tanks with rent waived: {ve(lo_rent)}."
    R["tank_rent_12m"] = "tank_owner"
    W["tank_age_yrs"] = f"Tank age follows years as a customer (correlation {cor('tank_age_yrs', 'tenure_yrs')}). Newest quarter: {ve(low('tank_age_yrs'))}. Unreadable plates: {ve(a.tank_age_yrs.isna())}."
    R["tank_age_yrs"] = "tenure_yrs"
    W["intro_price"] = f"All {cnt(a.intro_price == 'Y')} are first-year accounts, which already score through short tenure_yrs and the blank points on gal_chg_pct. On introductory price: {ve(a.intro_price == 'Y')}."
    R["intro_price"] = "tenure_yrs, gal_chg_pct (blank)"
    W["pct_at_fill"] = f"Low gauges on arrival are a will-call habit: average {a.pct_at_fill[WC].mean():.0f}% on will-call, {a.pct_at_fill[KF].mean():.0f}% on keep-full. Lowest quarter: {ve(low('pct_at_fill'))}."
    R["pct_at_fill"] = "delivery_type"
    W["tank_monitor"] = f"{cnt((a.tank_monitor == 'Y') & KF)} of the {cnt(a.tank_monitor == 'Y')} gauges are on keep-full accounts, so delivery_type already covers them. With a gauge: {ve(a.tank_monitor == 'Y')}."
    R["tank_monitor"] = "delivery_type"
    W["budget_plan"] = f"{cnt((a.budget_plan == 'Y') & KF)} of the {cnt(a.budget_plan == 'Y')} level-payment accounts are keep-full, so delivery_type already covers them. On the plan: {ve(a.budget_plan == 'Y')}."
    R["budget_plan"] = "delivery_type"
    W["fees_12m"] = f"Exactly $15 per late_pays_12m, $35 per nsf_12m, $99 per runouts_12m and the $45 trip charge. Only will-call pays the trip charge, and that is its useful part. Any fee: {ve(a.fees_12m > 0)}."
    R["fees_12m"] = "late_pays_12m, nsf_12m, runouts_12m, delivery_type"
    W["calls_12m"] = f"Contains price_calls_12m and complaints_12m, the two kinds that go with leaving. Orders and general questions dilute them. Three or more calls: {ve(a.calls_12m >= 3)}."
    R["calls_12m"] = "price_calls_12m, complaints_12m"
    W["days_since_contact"] = f"Recent contact is mostly a recent call, and the calls that matter are already counted. Longest-silent quarter: {ve(top('days_since_contact'))}. No contact on record: {ve(a.days_since_contact.isna())}, but that is only {cnt(a.days_since_contact.isna())} accounts."
    R["days_since_contact"] = "price_calls_12m, complaints_12m"
    W["route_code"] = f"The codes do not hold still. R8 is gone, and R7A and R7B have no 2024-25 history to set points from. Routes also follow ZIPs. Highest and lowest rates: R8, {ve(a.route_code == 'R8')}; R6, {ve(a.route_code == 'R6')}."
    R["route_code"] = "svc_zip"
    W["svc_zip"] = f"Needs 13 sets of points, some resting on very few leavers ({y[(a.svc_zip == '98276').to_numpy()].sum():.0f} in 98276). Rates run from {100 * zr.min():.1f}% ({zr.idxmin()}) to {100 * zr.max():.1f}% ({zr.idxmax()}), but the ten fields explain part of that: {zr.idxmin()}, {ve(a.svc_zip == zr.idxmin())}; {zr.idxmax()}, {ve(a.svc_zip == zr.idxmax())}."
    R["svc_zip"] = "route_code"
    W["assessed_value"] = f"Bigger houses are worth more (correlation with home_sqft {cor('assessed_value', 'home_sqft')}), and neither separates leavers: {rate(low('assessed_value'))} of the lowest quarter left, {rate(top('assessed_value'))} of the highest. Would also use an outside place."
    R["assessed_value"] = "home_sqft"
    W["avg_days_to_pay"] = f"Slow payers are mostly those not on autopay (average {a.avg_days_to_pay[a.autopay == 'N'].mean():.0f} days against {a.avg_days_to_pay[a.autopay == 'Y'].mean():.0f}). Slowest quarter: {ve(top('avg_days_to_pay'))}."
    R["avg_days_to_pay"] = "autopay"
    W["email_on_file"] = f"Every e-bill customer has an email on file, so it half-repeats ebill, and neither matters. Left: {rate(a.email_on_file == 'Y')} with an email, {rate(a.email_on_file == 'N')} without."
    R["email_on_file"] = "ebill"

    # ---- dropped: rule
    W["heat_pump_permit_24m"] = f"The third outside field, and the limit is two. It does carry something: {ve(a.heat_pump_permit_24m == 'Y')}. With no limit it was picked in {100 * x['pump_free']:.0f}% of resamples; adding it would move AUC {dz('heat_pump_permit_24m')}. Swapping it for either outside field kept lowers AUC by at least {cvk - max(x['cv']['swap', 'listed_for_sale', 'heat_pump_permit_24m'], x['cv']['swap', 'gas_main_on_street', 'heat_pump_permit_24m']):.4f}. First to add if you ever allow a third."
    W["credit_band"] = "The bureau agreement covers credit terms only, so it may not be used for scoring. Never entered."

    # ---- dropped: nothing left for it to add
    W["acct_class"] = f"Rentals ran a little high ({ve(a.acct_class == 'RENT')}) and cabins a little low ({ve(a.acct_class == 'SEAS')}). Those gaps are about ten accounts each, too small to come through in most resamples."
    W["primary_use"] = f"Leave rates are close for every use: space heat {rate(a.primary_use == 'HEAT')}, hot water and cooking {rate(a.primary_use == 'HWCK')}, fireplace {rate(a.primary_use == 'FPL')}, generator {rate(a.primary_use == 'GEN')}."
    W["lead_source"] = f"How they came to us does not tell who goes. Every source, and blank, falls between {100 * a.left_flag.groupby(a.lead_source.fillna('blank')).mean().min():.1f}% and {100 * a.left_flag.groupby(a.lead_source.fillna('blank')).mean().max():.1f}%. Sumas Valley Gas customers: {ve(a.lead_source == 'ACQ')}."
    W["tank_size_gal"] = f"The three common sizes (120, 250 and 500 gallons) all lost between {sizes.min():.1f}% and {sizes.max():.1f}%."
    W["tank_count"] = f"Few accounts have a second tank, and they left slightly less often than others. With two: {ve(a.tank_count == 2)}."
    W["appliance_count"] = f"No steady pattern as appliances rise: {rate(a.appliance_count == 1)} with one, {rate(a.appliance_count == 3)} with three, {rate(a.appliance_count >= 5)} with five or more."
    W["deliveries_12m"] = f"A small leftover. Four or more deliveries: {ve(a.deliveries_12m >= 4)}. It came through in only {pk('deliveries_12m')} of resamples, and adding the field moves AUC {dz('deliveries_12m')}."
    W["days_since_deliv"] = f"Mostly shows where each account was in its fill cycle on 30 June. Longest quarter ({q('days_since_deliv', .75):.0f} days or more): {ve(top('days_since_deliv'))}."
    W["runouts_12m"] = f"Points both ways. One run-out: {ve(a.runouts_12m == 1)}. Two or more: {ve(a.runouts_12m >= 2)}, but that is only {cnt(a.runouts_12m >= 2)} accounts. Most run-outs are will-call, which is already scored."
    W["late_deliv_12m"] = f"A late delivery by itself did not cost customers; a logged complaint did, and complaints_12m is in. One late: {ve(a.late_deliv_12m == 1)}. Two or more: {ve(a.late_deliv_12m >= 2)}."
    W["price_plan"] = f"Plans differ little: market {rate(a.price_plan == 'MKT')}, fixed {rate(a.price_plan == 'FIX')}, capped {rate(a.price_plan == 'CAP')}. Capped: {ve(a.price_plan == 'CAP')}."
    W["price_chg_12m"] = f"Where the price stands against the area matters; how far it moved does not. Biggest rises: {ve(top('price_chg_12m'))}. Smallest rises and cuts: {ve(low('price_chg_12m'))}, the wrong way round for a price effect."
    W["ebill"] = f"Left: {rate(a.ebill == 'Y')} with e-bills, {rate(a.ebill == 'N')} without. Part of that is autopay, which {100 * (a.autopay[a.ebill == 'Y'] == 'Y').mean():.0f}% of e-bill customers have against {100 * (a.autopay[a.ebill == 'N'] == 'Y').mean():.0f}% of others. With e-bills: {ve(a.ebill == 'Y')}."
    W["service_plan"] = f"Plan holders left slightly less often, and the kept fields account for about half of that gap. On the plan: {ve(a.service_plan == 'Y')}, about {e[(a.service_plan == 'Y').to_numpy()].sum() - y[(a.service_plan == 'Y').to_numpy()].sum():.0f} accounts in {cnt(a.service_plan == 'Y')}."
    W["balance_30jun"] = f"Owing money on 30 June made no difference: {rate(a.balance_30jun > 0)} of those with a balance left, {rate(a.balance_30jun == 0)} of those without."
    W["past_due_31_60"] = f"{rate(a.past_due_31_60 > 0)} of those with money this late left, {rate(a.past_due_31_60 == 0)} of the rest. Part of balance_30jun, which shows nothing either."
    W["past_due_61_90"] = f"Few accounts have any, and they left no more often than others. With any: {ve(a.past_due_61_90 > 0)}."
    W["past_due_91"] = f"Its {pk('past_due_91')} rests on two accounts, owing ${big.iloc[0]:,.0f} and ${big.iloc[1]:,.0f}, that left. The other {cnt(rest91)} with any: {ve(rest91)}. Accounts we closed for non-payment are not in the file, so serious arrears hardly show."
    W["late_pays_12m"] = f"Paying late is not leaving. Left: {rate(a.late_pays_12m == 0)} with no late payments, {rate(a.late_pays_12m == 1)} with one, {rate(a.late_pays_12m >= 2)} with two or more."
    W["nsf_12m"] = f"A returned payment does not mark a leaver. With one or more: {ve(a.nsf_12m > 0)}."
    W["credit_hold"] = f"Only {cnt(a.credit_hold == 'Y')} accounts on hold: {ve(a.credit_hold == 'Y')}. Too few to set points on."
    W["service_calls_12m"] = f"A service call is upkeep, not dissatisfaction. Left: {rate(a.service_calls_12m == 0)} with no service calls, {rate(a.service_calls_12m == 1)} with one, {rate(a.service_calls_12m >= 2)} with two or more."
    W["home_yr_built"] = f"Age of house makes no difference: oldest quarter {rate(low('home_yr_built'))}, newest {rate(top('home_yr_built'))}. Would also use an outside place."
    W["home_sqft"] = f"Largest quarter of houses: {ve(top('home_sqft'))}; smallest: {ve(low('home_sqft'))}. Not worth an outside place: adding it moves AUC {dz('home_sqft')}, and the two outside fields kept are worth {x['worth']['listed_for_sale']:.3f} and {x['worth']['gas_main_on_street']:.3f}."

    # ---- dropped: not known on July 1
    L = "Not known on July 1. "
    W["gal_season"] = L + "Gallons in the season being predicted. They are low because the customer left."
    W["acct_status_now"] = L + f"This is the outcome under another name: all {cnt(a.acct_status_now == 'C')} closed accounts are the {y.sum():.0f} leavers."
    R["acct_status_now"] = "left_flag (the outcome)"
    W["final_bill_date"] = L + "Filled only when an account closes, so any date means the customer left."
    R["final_bill_date"] = "left_flag (the outcome)"
    W["tank_pickup_wo"] = L + f"Raised after a customer leaves: all {cnt(a.tank_pickup_wo.notna())} work orders in 2024-25 are on accounts that left."
    R["tank_pickup_wo"] = "left_flag (the outcome)"
    W["winback_mailed"] = L + f"The letter goes out after they leave: all {cnt(a.winback_mailed == 'Y')} mailed in 2024-25 went to leavers."
    R["winback_mailed"] = "left_flag (the outcome)"
    assert y[a.tank_pickup_wo.notna().to_numpy()].all() and y[(a.winback_mailed == "Y").to_numpy()].all()
    assert ((a.acct_status_now == "C") == (a.left_flag == 1)).all()
    assert set(W) == set(x["dic"].index), set(x["dic"].index) ^ set(W)
    return W, R


# ---------------------------------------------------------------- the workbook
def write_book(path, x):
    a, dic, kept, order, enc, points, const = (x[k] for k in ("a", "dic", "kept", "order", "enc", "points", "const"))
    wb = xlsxwriter.Workbook(str(path))
    wb.set_properties({"title": "Customer-loss score: chosen fields", "created": pd.Timestamp("2026-09-25").to_pydatetime()})
    base = {"font_name": "Calibri", "font_size": 11, "valign": "top"}
    F = lambda **k: wb.add_format({**base, **k})
    title, text, bold = F(bold=True, font_size=14), F(text_wrap=True), F(bold=True)
    plain = F()
    head = F(bold=True, text_wrap=True, bg_color="#1F3A4D", font_color="white", border=1, border_color="#BFBFBF", valign="vcenter", align="center")
    B = dict(border=1, border_color="#BFBFBF")
    KEEP = "#E2EFDA"

    def cell(num=None, bg=None, b=False, wrap=True, align=None):
        k = dict(B)
        if num: k["num_format"] = num
        if bg: k["bg_color"] = bg
        if b: k["bold"] = True
        if wrap: k["text_wrap"] = True
        if align: k["align"] = align
        if not num and not align: k.update(align="left", indent=1)
        key = repr(sorted(k.items()))
        return cache.setdefault(key, None) or cache.__setitem__(key, F(**k)) or cache[key]
    cache = {}
    P4 = "0.0000;-0.0000;0.0000"
    SG = "+0.0000;-0.0000;0.0000"

    # ============================================================ sheet 1
    ws = wb.add_worksheet("Chosen fields")
    for i, w in enumerate([8, 22, 22, 11, 12, 12, 12, 12, 43, 46]):
        ws.set_column(i, i, w)
    ws.write(0, 0, "Customer-loss score: the ten fields and their points", title)
    ws.merge_range(1, 0, 1, 9, "Score = constant + the points for each field. A higher score means more likely to leave. Fitted on 2024-25 only.", text)
    h = ["Order", "Field", "Applies to", "Points", "AUC lost without it", "Picked in resamples",
         "Points, 95% low", "Points, 95% high", "How it is entered", "What it means"]
    ws.set_row(3, 32)
    for i, t in enumerate(h):
        ws.write(3, i, t, head)
    up = lambda v: f"Odds of leaving multiplied by {np.exp(v):.2f}"
    pt = points
    info = {
        "listed_for_sale": ({"Y": "House is listed on 30 June"}, {"Y": up(pt["listed_for_sale", "Y"])}),
        "gas_main_on_street": ({"Y": "Gas main on the street"}, {"Y": up(pt["gas_main_on_street", "Y"])}),
        "autopay": ({"Y": "On automatic payment"}, {"Y": up(pt["autopay", "Y"])}),
        "tank_owner": ({"CU": "Customer owns the tank", "CO": "Company tank"}, {"CU": up(pt["tank_owner", "CU"])}),
        "delivery_type": ({"WC": "Will-call", "KF": "Keep-full"}, {"WC": up(pt["delivery_type", "WC"])}),
        "price_calls_12m": ("each call", "Points x number of price calls", "Each call: " + up(pt["price_calls_12m", "each"]).lower()),
        "complaints_12m": ("each complaint", "Points x number of complaints", "Each complaint: " + up(pt["complaints_12m", "each"]).lower()),
        "gal_chg_pct": ("each 1 percent", "Points x the percent as exported (-12 for a 12% fall, not -0.12)",
                        "10% fall in gallons: " + up(-10 * pt["gal_chg_pct", "each"]).lower()),

… (the rest is in the original file)
```

## tenmile\_loss\_score\_fields.xlsx

[Open the file](output/tenmile_loss_score_fields.xlsx) · Excel workbook, 22 KB

**Sheet: Chosen fields**

| Customer-loss score: the ten fields and their points |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Score = constant + the points for each field. A higher score means more likely to leave. Fitted on 2024-25 only. |   |   |   |   |   |   |   |   |   |
| Order | Field | Applies to | Points | AUC lost without it | Picked in resamples | Points, 95% low | Points, 95% high | How it is entered | What it means |
| 1 | listed\_for\_sale | Y | 1.8954 | 0.0229 | 1 | 1.4948 | 2.3273 | House is listed on 30 June | Odds of leaving multiplied by 6.66 |
| 1 | listed\_for\_sale | N | 0 |   |   |   |   | Any other account | Zero point for this field |
| 2 | tank\_owner | CU | 0.9845 | 0.0188 | 0.997 | 0.7531 | 1.2236 | Customer owns the tank | Odds of leaving multiplied by 2.68 |
| 2 | tank\_owner | CO | 0 |   |   |   |   | Company tank | Zero point for this field |
| 3 | gas\_main\_on\_street | Y | 1.1011 | 0.0163 | 0.996 | 0.8666 | 1.3461 | Gas main on the street | Odds of leaving multiplied by 3.01 |
| 3 | gas\_main\_on\_street | N | 0 |   |   |   |   | Any other account | Zero point for this field |
| 4 | gal\_chg\_pct | each 1 percent | -0.0175 | 0.015 | 1 | -0.0232 | -0.0124 | Points x the percent as exported (-12 for a 12% fall, not -0.12) | 10% fall in gallons: odds of leaving multiplied by 1.19 |
| 4 | gal\_chg\_pct | (blank) | 0.7326 |   |   | 0.4295 | 1.0372 | These points instead, when the field is blank (under two years a customer) | Scores like a fall of about 42% in gallons |
| 5 | delivery\_type | WC | 0.8182 | 0.0146 | 0.999 | 0.6082 | 1.0437 | Will-call | Odds of leaving multiplied by 2.27 |
| 5 | delivery\_type | KF | 0 |   |   |   |   | Keep-full | Zero point for this field |
| 6 | price\_calls\_12m | each call | 0.6181 | 0.0142 | 1 | 0.4636 | 0.7793 | Points x number of price calls | Each call: odds of leaving multiplied by 1.86 |
| 7 | price\_vs\_area | each \$1.00 per gallon | 1.5069 | 0.0114 | 0.985 | 1.0534 | 2.0001 | Points x dollars as exported (0.10 for 10 cents above the area, negative if below) | 10 cents dearer: odds of leaving multiplied by 1.16 |
| 8 | complaints\_12m | each complaint | 0.5524 | 0.007 | 0.986 | 0.3513 | 0.7472 | Points x number of complaints | Each complaint: odds of leaving multiplied by 1.74 |
| 9 | tenure\_yrs | each year | -0.0382 | 0.0061 | 0.98 | -0.0571 | -0.0236 | Points x years, with the decimal | 5 more years: odds of leaving multiplied by 0.83 |
| 10 | autopay | Y | -0.6392 | 0.0042 | 0.994 | -0.8842 | -0.404 | On automatic payment | Odds of leaving multiplied by 0.53 |
| 10 | autopay | N | 0 |   |   |   |   | Any other account | Zero point for this field |
|   | Constant | every account | -3.2357 |   |   | -3.5534 | -2.9463 | Added once to every score |   |
| Order is by the AUC lost when the field is taken out. The fourth, fifth and sixth are nearly level and could trade places. |   |   |   |   |   |   |   |   |   |
| AUC is the chance that a customer who left scores higher than one who stayed. 0.50 is guessing. The loss is measured inside 2024-25, on accounts held out of the fit. |   |   |   |   |   |   |   |   |   |
| The 98.0% for tenure\_yrs counts its repeat, cust\_since. Separately they were picked 40.3% for tenure\_yrs and 58.6% for cust\_since. |   |   |   |   |   |   |   |   |   |
| Only gal\_chg\_pct was ever blank, so only it has blank points. A blank in any of the other nine means the record needs fixing. |   |   |   |   |   |   |   |   |   |
| Use the score to rank customers. If you want a chance of leaving, it is 1 / (1 + e^-score), as in the test accounts below. |   |   |   |   |   |   |   |   |   |
| Three 2024-25 accounts to test the table after entry |   |   |   |   |   |   |   |   |   |
| Once the points are in, score these accounts. The table should give the totals below. |   |   |   |   |   |   |   |   |   |
|   | Field | Acct 11149 | Points | Acct 10461 | Points | Acct 12747 | Points |   |   |
|   | Constant |   | -3.2357 |   | -3.2357 |   | -3.2357 |   |   |
|   | listed\_for\_sale | N | 0 | Y | 1.8954 | N | 0 |   |   |
|   | tank\_owner | CO | 0 | CO | 0 | CU | 0.9845 |   |   |
|   | gas\_main\_on\_street | Y | 1.1011 | N | 0 | Y | 1.1011 |   |   |
|   | gal\_chg\_pct | (blank) | 0.7326 | 43.5 | -0.7613 | -19 | 0.3325 |   |   |
|   | delivery\_type | WC | 0.8182 | KF | 0 | KF | 0 |   |   |
|   | price\_calls\_12m | 4 | 2.4724 | 0 | 0 | 0 | 0 |   |   |
|   | price\_vs\_area | -0.079 | -0.119 | -0.233 | -0.3511 | -0.294 | -0.443 |   |   |
|   | complaints\_12m | 0 | 0 | 1 | 0.5524 | 0 | 0 |   |   |
|   | tenure\_yrs | 1.6 | -0.0611 | 4.1 | -0.1566 | 7.6 | -0.2903 |   |   |
|   | autopay | N | 0 | Y | -0.6392 | Y | -0.6392 |   |   |
|   | Score |   | 1.7084 |   | -2.6961 |   | -2.1901 |   |   |
|   | Chance of leaving |   | 0.8466 |   | 0.0632 |   | 0.1006 |   |   |

**Sheet: All 65 candidates**

| All 65 candidates: kept or dropped, how often picked, and why |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Picked = share of 1,000 resamples of the 2024-25 accounts in which the field was chosen, with all 59 permitted fields competing under your limits of 12 fields and 2 outside. |   |   |   |   |   |   |   |   |   |
| For comparison, when the dropped fields were scrambled between accounts, so they could mean nothing, each was still picked in 3.3% of resamples on average and 7.4% at most. |   |   |   |   |   |   |   |   |   |
| Route runs = the choice repeated 8 times, leaving out one route each time. All 8 gave the same ten fields, counting cust\_since and tenure\_yrs as one. |   |   |   |   |   |   |   |   |   |
| Expected = how many of those accounts the ten kept fields alone predict would leave. When it is close to the number that did leave, the field has nothing left to add. |   |   |   |   |   |   |   |   |   |
| AUC effect = for a kept field, what the ten lose without it; for a dropped one, what it would change as an eleventh. Measured inside 2024-25 on held-out accounts. |   |   |   |   |   |   |   |   |   |
| No. | Field | What it is | Source | Decision | Picked | Route runs (of 8) | Repeats or overlaps | AUC effect | Reason |
| 1 | svc\_zip | Service address ZIP | Office | Dropped | 0 | 0 | route\_code | -0.0006 | Needs 13 sets of points, some resting on very few leavers (4 in 98276). Rates run from 6.6% (98244) to 15.7% (98264), but the ten fields explain part of that: 98244, 16 of 241 left, 24 expected; 98264, 80 of 509 left, 70 expected. |
| 2 | route\_code | Delivery route | Office | Dropped | 0.001 | 0 | svc\_zip | -0.0008 | The codes do not hold still. R8 is gone, and R7A and R7B have no 2024-25 history to set points from. Routes also follow ZIPs. Highest and lowest rates: R8, 9 of 49 left, 7 expected; R6, 33 of 362 left, 38 expected. |
| 3 | acct\_class | Occupancy | Office | Dropped | 0.11 | 0 |   | 0.0002 | Rentals ran a little high (62 of 402 left, 51 expected) and cabins a little low (44 of 406 left, 52 expected). Those gaps are about ten accounts each, too small to come through in most resamples. |
| 4 | primary\_use | Main use of propane | Office | Dropped | 0.001 | 0 |   | -0.0017 | Leave rates are close for every use: space heat 12.8%, hot water and cooking 13.8%, fireplace 11.4%, generator 11.5%. |
| 5 | cust\_since | Year account opened | Office | Dropped | 0.586 | 6 | tenure\_yrs | -0.0006 | The same fact as tenure\_yrs, written as a year, and picked slightly more often. One or the other was picked in 98.0%, and the AUC is 0.7897 with this one against 0.7898 with tenure\_yrs. With a year in the table the constant would need resetting every July. |
| 6 | tenure\_yrs | Years as a customer at 30 June | Office | Kept | 0.403 | 2 | cust\_since | 0.0061 | 19.4% of customers of 3 years or less left, 9.4% of those of 13 years or more. cust\_since says the same thing, so the two split the picks; one or the other was picked in 98.0%. Kept this one because it moves on each year by itself. |
| 7 | lead\_source | How the customer came to us | Office | Dropped | 0 | 0 |   | -0.0024 | How they came to us does not tell who goes. Every source, and blank, falls between 11.0% and 13.8%. Sumas Valley Gas customers: 87 of 629 left, 85 expected. |
| 8 | intro\_price | On first-year introductory price | Office | Dropped | 0.107 | 0 | tenure\_yrs, gal\_chg\_pct (blank) | -0.0005 | All 146 are first-year accounts, which already score through short tenure\_yrs and the blank points on gal\_chg\_pct. On introductory price: 25 of 146 left, 21 expected. |
| 9 | tank\_owner | Who owns the tank | Office | Kept | 0.997 | 8 |   | 0.0188 | A customer who owns the tank can switch dealers without a tank swap. 22.5% left against 9.6% on company tanks. |
| 10 | tank\_size\_gal | Tank size | Office | Dropped | 0.032 | 0 |   | 0.0002 | The three common sizes (120, 250 and 500 gallons) all lost between 12.3% and 13.4%. |
| 11 | tank\_count | Tanks at the address | Office | Dropped | 0.02 | 0 |   | 0.0002 | Few accounts have a second tank, and they left slightly less often than others. With two: 23 of 212 left, 27 expected. |
| 12 | tank\_age\_yrs | Age of tank | Office | Dropped | 0.037 | 0 | tenure\_yrs | -0.001 | Tank age follows years as a customer (correlation 0.81). Newest quarter: 161 of 1,015 left, 160 expected. Unreadable plates: 38 of 241 left, 32 expected. |
| 13 | tank\_monitor | Remote gauge fitted | Office | Dropped | 0.009 | 0 | delivery\_type | -0.0007 | 375 of the 405 gauges are on keep-full accounts, so delivery\_type already covers them. With a gauge: 35 of 405 left, 35 expected. |
| 14 | appliance\_count | Propane appliances on the last safety check | Office | Dropped | 0.013 | 0 |   | -0.0006 | No steady pattern as appliances rise: 14.8% with one, 12.7% with three, 13.6% with five or more. |
| 15 | delivery\_type | Delivery type | Office | Kept | 0.999 | 8 |   | 0.0146 | Will-call customers choose whether to order at all. 19.5% left against 8.9% on keep-full. |
| 16 | gal\_12m | Gallons delivered, last 12 months | Office | Dropped | 0 | 0 | gal\_chg\_pct | -0.0003 | Size of use does not separate leavers: 12.5% of the smallest quarter left and 12.4% of the largest. The useful part is the change from last year, in gal\_chg\_pct. |
| 17 | gal\_prior\_12m | Gallons delivered, the 12 months before that | Office | Dropped | 0.02 | 0 | gal\_12m, gal\_chg\_pct | -0.0003 | Moves with gal\_12m (correlation 0.91); its useful part is in gal\_chg\_pct. Largest quarter: 103 of 764 left, 93 expected. Its blanks are the same 589 accounts already given blank points there. |
| 18 | gal\_24m | Gallons delivered, last 24 months | Office | Dropped | 0.008 | 0 | gal\_12m, gal\_prior\_12m | -0.0002 | Exactly gal\_12m plus gal\_prior\_12m. Largest quarter: 100 of 763 left, 87 expected. What matters is the change between those two, which gal\_chg\_pct carries. |
| 19 | gal\_chg\_pct | Change in gallons, last 12 months against prior 12 | Office | Kept | 1 | 8 |   | 0.015 | Falling use comes before leaving. 14.8% left where gallons fell 26% or more, 6.3% where they rose 3% or more. Blank (under two years) has its own points: 19.9% left. |
| 20 | gal\_per\_hdd | Gallons per heating degree day, last 12 months | Office | Dropped | 0.002 | 0 | gal\_12m | -0.0003 | gal\_12m divided by the same 5,310 degree days for every account, so it ranks customers exactly as gal\_12m does. |
| 21 | deliveries\_12m | Deliveries, last 12 months | Office | Dropped | 0.165 | 0 |   | 0.0012 | A small leftover. Four or more deliveries: 125 of 1,083 left, 108 expected. It came through in only 16.5% of resamples, and adding the field moves AUC +0.0012. |
| 22 | avg\_drop\_gal | Average gallons per delivery | Office | Dropped | 0.026 | 0 | gal\_12m, deliveries\_12m | 0.0001 | gal\_12m divided by deliveries\_12m, and set largely by tank size (correlation 0.84). Largest drops: 115 of 911 left, 125 expected. |
| 23 | days\_since\_deliv | Days since last delivery at 30 June | Office | Dropped | 0.014 | 0 |   | -0.0006 | Mostly shows where each account was in its fill cycle on 30 June. Longest quarter (120 days or more): 120 of 910 left, 119 expected. |
| 24 | pct\_at\_fill | Average tank gauge reading on arrival | Office | Dropped | 0.012 | 0 | delivery\_type | -0.0005 | Low gauges on arrival are a will-call habit: average 18% on will-call, 31% on keep-full. Lowest quarter: 167 of 932 left, 173 expected. |
| 25 | runouts\_12m | Times the tank ran empty, last 12 months | Office | Dropped | 0.007 | 0 |   | -0.0005 | Points both ways. One run-out: 39 of 286 left, 47 expected. Two or more: 10 of 31 left, 6 expected, but that is only 31 accounts. Most run-outs are will-call, which is already scored. |
| 26 | late\_deliv\_12m | Deliveries made after the promised date, last 12 months | Office | Dropped | 0.025 | 0 |   | -0.0004 | A late delivery by itself did not cost customers; a logged complaint did, and complaints\_12m is in. One late: 73 of 539 left, 73 expected. Two or more: 22 of 138 left, 19 expected. |
| 27 | price\_plan | Price plan | Office | Dropped | 0.008 | 0 |   | -0.0005 | Plans differ little: market 13.0%, fixed 12.7%, capped 10.9%. Capped: 40 of 367 left, 46 expected. |
| 28 | last\_price\_gal | Price per gallon at 30 June | Office | Dropped | 0.099 | 0 | price\_vs\_area | -0.0004 | Our price without the comparison. price\_vs\_area is this price less the area average (correlation 0.90) and tells leavers apart better. Highest-priced quarter: 147 of 912 left, 154 expected. |
| 29 | avg\_price\_12m | Average price per gallon, last 12 months | Office | Dropped | 0.038 | 0 | last\_price\_gal, price\_vs\_area | -0.0005 | A year's average of last\_price\_gal (correlation 0.95), so price\_vs\_area covers it too. Highest quarter: 142 of 912 left, 151 expected. |
| 30 | price\_vs\_area | Our price at 30 June less the area average for the ZIP | Office | Kept | 0.985 | 8 |   | 0.0114 | What the customer sees when comparing quotes. 18.1% left where we were 18 cents or more above the area, 9.0% where 13 cents or more below. The dictionary lists it as back office and it loads itself, so I did not count it as outside. With last\_price\_gal in its place the AUC falls 0.0045. |
| 31 | price\_chg\_12m | Change in customer's price over 12 months | Office | Dropped | 0.085 | 0 |   | -0.0008 | Where the price stands against the area matters; how far it moved does not. Biggest rises: 110 of 849 left, 109 expected. Smallest rises and cuts: 108 of 848 left, 95 expected, the wrong way round for a price effect. |
| 32 | margin\_gal | Gross margin per gallon, last 12 months | Office | Dropped | 0.009 | 0 | avg\_price\_12m, price\_vs\_area | -0.0007 | Tracks the customer's average price almost exactly (correlation with avg\_price\_12m 0.99). The customer reacts to price, not our margin. Highest quarter: 146 of 911 left, 150 expected. |
| 33 | tank\_rent\_12m | Tank rent billed, last 12 months | Office | Dropped | 0.065 | 0 | tank\_owner | 0.0001 | No customer-owned tank is billed rent, so zero rent mostly means the customer owns the tank. Company tanks with rent waived: 46 of 441 left, 40 expected. |
| 34 | fees\_12m | Fees billed, last 12 months | Office | Dropped | 0.018 | 0 | late\_pays\_12m, nsf\_12m, runouts\_12m, delivery\_type | -0.0004 | Exactly \$15 per late\_pays\_12m, \$35 per nsf\_12m, \$99 per runouts\_12m and the \$45 trip charge. Only will-call pays the trip charge, and that is its useful part. Any fee: 272 of 1,933 left, 273 expected. |
| 35 | revenue\_12m | Total billed, last 12 months | Office | Dropped | 0.004 | 0 | gal\_12m | -0.0003 | Gallons times price, plus rent and fees; correlation with gal\_12m 0.98. Like gallons, it is flat: 13.0% of the smallest bills left, 13.0% of the largest. |
| 36 | budget\_plan | On level monthly payments | Office | Dropped | 0.017 | 0 | delivery\_type | -0.0007 | 669 of the 703 level-payment accounts are keep-full, so delivery\_type already covers them. On the plan: 61 of 703 left, 58 expected. |
| 37 | autopay | On automatic payment | Office | Kept | 0.994 | 8 |   | 0.0042 | 8.6% of automatic payers left against 15.0% of the rest, and the gap holds within will-call and within keep-full. |
| 38 | ebill | Takes bills by email | Office | Dropped | 0.027 | 0 |   | -0.0007 | Left: 11.6% with e-bills, 13.3% without. Part of that is autopay, which 50% of e-bill customers have against 27% of others. With e-bills: 156 of 1,340 left, 163 expected. |
| 39 | email\_on\_file | Email address on file | Office | Dropped | 0.013 | 0 | ebill | -0.0003 | Every e-bill customer has an email on file, so it half-repeats ebill, and neither matters. Left: 12.4% with an email, 13.4% without. |
| 40 | service\_plan | Has the annual appliance service plan | Office | Dropped | 0.077 | 0 |   | 0.0007 | Plan holders left slightly less often, and the kept fields account for about half of that gap. On the plan: 130 of 1,196 left, 141 expected, about 11 accounts in 1,196. |
| 41 | balance\_30jun | Balance owed at 30 June | Office | Dropped | 0.007 | 0 |   | -0.0005 | Owing money on 30 June made no difference: 12.8% of those with a balance left, 12.7% of those without. |
| 42 | past\_due\_31\_60 | Owed, 31 to 60 days past due | Office | Dropped | 0.003 | 0 |   | -0.0004 | 12.9% of those with money this late left, 12.7% of the rest. Part of balance\_30jun, which shows nothing either. |
| 43 | past\_due\_61\_90 | Owed, 61 to 90 days past due | Office | Dropped | 0.037 | 0 |   | -0.0004 | Few accounts have any, and they left no more often than others. With any: 14 of 125 left, 16 expected. |
| 44 | past\_due\_91 | Owed, 91 days or more past due | Office | Dropped | 0.184 | 0 |   | -0.0002 | Its 18.4% rests on two accounts, owing \$1,336 and \$1,105, that left. The other 60 with any: 9 of 60 left, 8 expected. Accounts we closed for non-payment are not in the file, so serious arrears hardly show. |
| 45 | late\_pays\_12m | Late payments, last 12 months | Office | Dropped | 0.008 | 0 |   | -0.0005 | Paying late is not leaving. Left: 12.0% with no late payments, 13.9% with one, 13.2% with two or more. |
| 46 | avg\_days\_to\_pay | Average days from invoice to payment | Office | Dropped | 0.063 | 0 | autopay | 0.0001 | Slow payers are mostly those not on autopay (average 20 days against 11). Slowest quarter: 147 of 992 left, 151 expected. |
| 47 | nsf\_12m | Returned payments, last 12 months | Office | Dropped | 0.005 | 0 |   | -0.0005 | A returned payment does not mark a leaver. With one or more: 28 of 219 left, 26 expected. |
| 48 | credit\_hold | On credit hold at 30 June | Office | Dropped | 0.02 | 0 |   | -0.0005 | Only 45 accounts on hold: 9 of 45 left, 7 expected. Too few to set points on. |
| 49 | credit\_band | Credit bureau band | Office | Dropped | not entered | not entered |   | not entered | The bureau agreement covers credit terms only, so it may not be used for scoring. Never entered. |
| 50 | calls\_12m | All calls logged, last 12 months | Office | Dropped | 0.086 | 0 | price\_calls\_12m, complaints\_12m | -0.0006 | Contains price\_calls\_12m and complaints\_12m, the two kinds that go with leaving. Orders and general questions dilute them. Three or more calls: 188 of 1,150 left, 195 expected. |
| 51 | price\_calls\_12m | Calls about price, last 12 months | Office | Kept | 1 | 8 |   | 0.0142 | Asking about price comes before leaving. Left: 10.9% with no price call, 17.0% with one, 31.2% with two or more. |
| 52 | complaints\_12m | Complaints logged, last 12 months | Office | Kept | 0.986 | 8 |   | 0.007 | Each logged complaint raises the risk. Left: 11.7% with no complaint, 17.1% with one, 21.8% with two or more. |
| 53 | service\_calls\_12m | Service calls, last 12 months | Office | Dropped | 0.025 | 0 |   | -0.0006 | A service call is upkeep, not dissatisfaction. Left: 13.2% with no service calls, 12.3% with one, 10.0% with two or more. |

… (12 more rows in the original file)

**Sheet: 2025-26 check**

| 2025-26 check: short model against full |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Pass. The short model's AUC is 0.7980; the better of the two full models scored 0.7924. All were fitted on 2024-25 and scored on the 3,534 accounts in 2025-26, 387 of whom left. |   |   |   |   |   |   |
| Model | Fields | AUC 2025-26 | Short less full | Within 0.01? | 95% range of the difference | AUC inside 2024-25 |
| Short model, points as rounded on sheet 1 | 10 | 0.798 |   |   |   | 0.7898 |
| Full model, ordinary fit | 59 | 0.7899 | 0.0081 | Yes | -0.0037 to +0.0201 | 0.7723 |
| Full model, shrunk to suit many fields | 59 | 0.7924 | 0.0056 | Yes | -0.0034 to +0.0150 | 0.7759 |
| Full model = all 59 permitted fields. In the ordinary fit, gal\_24m and gal\_per\_hdd are carried by the fields they are computed from, because a regression cannot hold an exact copy. The shrunk version pulls all the points toward zero, which suits a long list; how much was set on 2024-25. I added it … |   |   |   |   |   |   |
| For the full model only, routes R7A and R7B take the points of old R7. The short model does not use route. |   |   |   |   |   |   |
| 3,129 of the 3,534 accounts are in both files, so this is a test on a new year, not on new customers. The split is below. |   |   |   |   |   |   |
| By kind of account |   |   |   |   |   |   |
| Accounts | Number | Left | AUC short | AUC full, ordinary | AUC full, shrunk |   |
| In both files | 3129 | 303 | 0.7949 | 0.7885 | 0.7885 |   |
| New in the 2025-26 file | 405 | 84 | 0.7497 | 0.7378 | 0.7473 |   |
| How well the short score sorted 2025-26 customers |   |   |   |   |   |   |
| Accounts, highest score first | Number | Left | Share that left | Share predicted | Running share of all leavers |   |
| Top tenth | 354 | 150 | 0.4237 | 0.4263 | 0.3876 |   |
| Second tenth | 353 | 64 | 0.1813 | 0.2115 | 0.553 |   |
| Third tenth | 354 | 52 | 0.1469 | 0.1368 | 0.6873 |   |
| Fourth tenth | 353 | 39 | 0.1105 | 0.0946 | 0.7881 |   |
| Fifth tenth | 353 | 27 | 0.0765 | 0.0703 | 0.8579 |   |
| Sixth tenth | 354 | 23 | 0.065 | 0.0516 | 0.9173 |   |
| Seventh tenth | 353 | 12 | 0.034 | 0.0374 | 0.9483 |   |
| Eighth tenth | 354 | 15 | 0.0424 | 0.0272 | 0.9871 |   |
| Ninth tenth | 353 | 2 | 0.0057 | 0.0179 | 0.9922 |   |
| Lowest tenth | 353 | 3 | 0.0085 | 0.0087 | 1 |   |
| All | 3534 | 387 | 0.1095 | 0.1083 |   |   |
| gal\_chg\_pct is not weather-adjusted. The average went from -12% in the 2024-25 file to +1% in 2025-26, which lowers every score that uses it by about 0.23 points but not the scores of customers under two years, where it is blank. Those 615 accounts: 19.5% predicted, 19.7% left. All others: 9.0% … |   |   |   |   |   |   |
| Why ten fields (2024-25 only, accounts held out of the fit) |   |   |   |   |   |   |
| Fields, in the order on sheet 1 | Number | AUC | Less full model |   |   |   |
| listed\_for\_sale | 1 | 0.5365 | -0.2394 |   |   |   |
| + tank\_owner | 2 | 0.6291 | -0.1468 |   |   |   |
| + gas\_main\_on\_street | 3 | 0.6683 | -0.1076 |   |   |   |
| + gal\_chg\_pct | 4 | 0.7204 | -0.0555 |   |   |   |
| + delivery\_type | 5 | 0.7399 | -0.036 |   |   |   |
| + price\_calls\_12m | 6 | 0.7597 | -0.0162 |   |   |   |
| + price\_vs\_area | 7 | 0.7726 | -0.0033 |   |   |   |
| + complaints\_12m | 8 | 0.7797 | 0.0038 |   |   |   |
| + tenure\_yrs | 9 | 0.7856 | 0.0097 |   |   |   |
| + autopay | 10 | 0.7898 | 0.0139 |   |   |   |
| + past\_due\_91 (next most picked) | 11 | 0.7895 | 0.0136 |   |   |   |
| + deliveries\_12m (next most picked) | 12 | 0.7907 | 0.0148 |   |   |   |
| The full model scores 0.7759 on the same basis, so 7 fields would already be within 0.01 of it. I kept ten because each of the last 3 still adds to the AUC and was picked in at least 98% of resamples. An eleventh and twelfth together add only 0.0010. These figures flatter the ten slightly, since … |   |   |   |   |   |   |
