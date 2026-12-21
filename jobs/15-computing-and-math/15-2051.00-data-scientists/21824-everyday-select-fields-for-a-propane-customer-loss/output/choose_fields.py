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
        "price_vs_area": ("each $1.00 per gallon", "Points x dollars as exported (0.10 for 10 cents above the area, negative if below)",
                          "10 cents dearer: " + up(.1 * pt["price_vs_area", "each"]).lower()),
        "tenure_yrs": ("each year", "Points x years, with the decimal", "5 more years: " + up(5 * pt["tenure_yrs", "each"]).lower()),
    }
    r, where = 4, {}
    for k, f in enumerate(order, 1):
        bg = "#F3F6F8" if k % 2 == 0 else None
        if enc.spec[f]["kind"] == "num":
            rows = [(info[f][0], "each", info[f][1], info[f][2])]
            if enc.spec[f]["blank"]:
                rows.append(("(blank)", "(blank)", "These points instead, when the field is blank (under two years a customer)",
                             f"Scores like a fall of about {-pt[f, '(blank)'] / pt[f, 'each']:.0f}% in gallons"))
        else:
            rows = [(code, code, info[f][0].get(code, "Any other account" if code == enc.spec[f]["zero"] else ""),
                     info[f][1].get(code, "Zero point for this field")) for code in enc.spec[f]["codes"] + [enc.spec[f]["zero"]]]
        for i, (lab, key, how, mean) in enumerate(rows):
            lo, hi = x["rng95"][f, key]
            ws.write(r, 0, k, cell(bg=bg, align="center"))
            ws.write(r, 1, f, cell(bg=bg, b=True))
            ws.write(r, 2, lab, cell(bg=bg))
            ws.write(r, 3, pt[f, key], cell(P4, bg, True))
            for col, v, nf in [(4, round(x["worth"][f], 4), "0.0000"), (5, round(x["pair"][f], 3), "0.0%")]:
                if i == 0:
                    ws.write(r, col, v, cell(nf, bg))
                else:
                    ws.write_blank(r, col, None, cell(bg=bg))
            for col, v in [(6, lo), (7, hi)]:
                if lo != hi:
                    ws.write(r, col, round(v, 4), cell(P4, bg))
                else:
                    ws.write_blank(r, col, None, cell(bg=bg))
            ws.write(r, 8, how, cell(bg=bg))
            ws.write(r, 9, mean, cell(bg=bg))
            if len(how) > 43:
                ws.set_row(r, 31)
            where[f, key] = f"$D${r + 1}"
            r += 1
    lo, hi = x["rng95"]["const"]
    total = cell(P4, "#D9E2EA", True)
    tb = cell(bg="#D9E2EA", b=True)
    for i in range(10):
        ws.write_blank(r, i, None, tb)
    ws.write(r, 1, "Constant", tb); ws.write(r, 2, "every account", tb); ws.write(r, 3, const, total)
    ws.write(r, 6, round(lo, 4), total); ws.write(r, 7, round(hi, 4), total); ws.write(r, 8, "Added once to every score", tb)
    where["const"] = f"$D${r + 1}"
    r += 2
    tcs = f"{100 * x['freq']['tenure_yrs']:.1f}% for tenure_yrs and {100 * x['freq']['cust_since']:.1f}% for cust_since"
    notes = [
        "Order is by the AUC lost when the field is taken out. The fourth, fifth and sixth are nearly level and could trade places.",
        "AUC is the chance that a customer who left scores higher than one who stayed. 0.50 is guessing. The loss is measured inside 2024-25, on accounts held out of the fit.",
        f"The {100 * x['pair']['tenure_yrs']:.1f}% for tenure_yrs counts its repeat, cust_since. Separately they were picked {tcs}.",
        "Only gal_chg_pct was ever blank, so only it has blank points. A blank in any of the other nine means the record needs fixing.",
        "Use the score to rank customers. If you want a chance of leaving, it is 1 / (1 + e^-score), as in the test accounts below.",
    ]
    for t in notes:
        ws.merge_range(r, 0, r, 9, t, text); r += 1
    r += 1

    # test accounts, with live formulas
    ws.write(r, 0, "Three 2024-25 accounts to test the table after entry", bold); r += 1
    ws.merge_range(r, 0, r, 9, "Once the points are in, score these accounts. The table should give the totals below.", text); r += 1
    take = []
    for m in [a.gal_chg_pct.isna() & (a.delivery_type == "WC") & (a.price_calls_12m > 0) & (a.autopay == "N"),
              (a.listed_for_sale == "Y") & a.gal_chg_pct.notna() & (a.complaints_12m > 0) & (a.delivery_type == "KF"),
              (a.autopay == "Y") & (a.tank_owner == "CU") & (a.gal_chg_pct < 0) & (a.price_vs_area < 0)
              & (a.gas_main_on_street == "Y") & (a.listed_for_sale == "N")]:
        take.append(a[m].iloc[0])
    heads = ["Field"] + [v for t in take for v in (f"Acct {t.acct_no}", "Points")]
    # columns: B field, then C/D, E/F, G/H
    for i, t in enumerate(heads):
        ws.write(r, 1 + i, t, head)
    r += 1
    top_r = r
    tot = [const] * 3
    fp = x["field_points"]
    ws.write(r, 1, "Constant", cell(b=True))
    for j in range(3):
        ws.write_blank(r, 2 + 2 * j, None, cell())
        ws.write_formula(r, 3 + 2 * j, "=" + where["const"], cell(P4), const)
    r += 1
    L = "BCDEFGHI"
    for f in order:
        ws.write(r, 1, f, cell(b=True))
        for j, t in enumerate(take):
            v = t[f]
            blank = isinstance(v, float) and np.isnan(v)
            val = float(fp(pd.DataFrame([t]).infer_objects(), f).iloc[0]) if not blank else pt[f, "(blank)"]
            tot[j] += val
            ref = f"{L[1 + 2 * j]}{r + 1}"
            ws.write(r, 2 + 2 * j, "(blank)" if blank else (v if isinstance(v, str) else float(v)), cell(align="right"))
            if enc.spec[f]["kind"] == "code":
                c1, z = enc.spec[f]["codes"][0], enc.spec[f]["zero"]
                fm = f'=IF({ref}="{c1}",{where[f, c1]},{where[f, z]})'
            elif enc.spec[f]["blank"]:
                fm = f'=IF({ref}="(blank)",{where[f, "(blank)"]},{ref}*{where[f, "each"]})'
            else:
                fm = f"={ref}*{where[f, 'each']}"
            ws.write_formula(r, 3 + 2 * j, fm, cell(P4), val)
        r += 1
    for lab, fmt in (("Score", P4), ("Chance of leaving", "0.0%")):
        ws.write(r, 1, lab, tb)
        for j in range(3):
            col = L[2 + 2 * j]
            ws.write_blank(r, 2 + 2 * j, None, tb)
            if lab == "Score":
                ws.write_formula(r, 3 + 2 * j, f"=SUM({col}{top_r + 1}:{col}{r})", cell(fmt, "#D9E2EA", True), tot[j])
            else:
                ws.write_formula(r, 3 + 2 * j, f"=1/(1+EXP(-{col}{r}))", cell(fmt, "#D9E2EA", True), 1 / (1 + np.exp(-tot[j])))
        r += 1
    check = x["table_score"](pd.DataFrame(take).infer_objects().assign(gal_chg_pct=lambda d: d.gal_chg_pct.astype(float)))
    assert np.allclose(check, tot)
    ws.freeze_panes(4, 0)
    ws.set_landscape(); ws.fit_to_pages(1, 0); ws.hide_gridlines(2); ws.set_paper(1)

    # ============================================================ sheet 2
    ws = wb.add_worksheet("All 65 candidates")
    for i, w in enumerate([5, 22, 32, 10, 10, 11, 10, 24, 11, 92]):
        ws.set_column(i, i, w)
    ws.write(0, 0, "All 65 candidates: kept or dropped, how often picked, and why", title)
    lines = [
        f"Picked = share of {N_RESAMPLES:,} resamples of the 2024-25 accounts in which the field was chosen, with all {len(x['allowed'])} permitted fields competing under your limits of 12 fields and 2 outside.",
        f"For comparison, when the dropped fields were scrambled between accounts, so they could mean nothing, each was still picked in {100 * np.mean(x['noise']):.1f}% of resamples on average and {100 * max(x['noise']):.1f}% at most.",
        f"Route runs = the choice repeated {len(x['routes'])} times, leaving out one route each time. All {len(x['routes'])} gave the same ten fields, counting cust_since and tenure_yrs as one." if x["same_list"] == len(x["routes"]) else
        f"Route runs = the choice repeated {len(x['routes'])} times, leaving out one route each time. {x['same_list']} gave the same list.",
        "Expected = how many of those accounts the ten kept fields alone predict would leave. When it is close to the number that did leave, the field has nothing left to add.",
        "AUC effect = for a kept field, what the ten lose without it; for a dropped one, what it would change as an eleventh. Measured inside 2024-25 on held-out accounts.",
    ]
    for i, t in enumerate(lines):
        ws.merge_range(1 + i, 0, 1 + i, 9, t, text)
    h = ["No.", "Field", "What it is", "Source", "Decision", f"Picked", "Route runs (of 8)", "Repeats or overlaps", "AUC effect", "Reason"]
    hr = 7
    ws.set_row(hr, 32)
    for i, t in enumerate(h):
        ws.write(hr, i, t, head)
    r = hr + 1
    for f, d in dic.iterrows():
        k = f in kept
        bg = KEEP if k else None
        ent = f in x["allowed"]
        ws.write(r, 0, int(d["No."]), cell(bg=bg, align="center"))
        ws.write(r, 1, f, cell(bg=bg, b=k))
        ws.write(r, 2, d["What it is"], cell(bg=bg))
        ws.write(r, 3, "Outside" if f in x["outside"] else "Office", cell(bg=bg))
        ws.write(r, 4, "Kept" if k else "Dropped", cell(bg=bg, b=k))
        if ent:
            ws.write(r, 5, round(x["freq"][f], 3), cell("0.0%", bg, align="right"))
            ws.write(r, 6, x["route_runs"][f], cell(bg=bg, align="right"))
            ws.write(r, 8, round(x["worth"][f], 4), cell(SG, bg, align="right"))
        else:
            for j in (5, 6, 8):
                ws.write(r, j, "not entered", cell(bg=bg, align="right"))
        ws.write(r, 7, ("cust_since" if f == "tenure_yrs" else "") if k else x["repeats"].get(f, ""), cell(bg=bg))
        ws.write(r, 9, x["why"][f], cell(bg=bg))
        ln = max(-(-len(x["why"][f]) // 98), -(-len(str(d["What it is"])) // 29), -(-len(x["repeats"].get(f, "")) // 21))
        ws.set_row(r, 15.5 * ln + 2)
        r += 1
    ws.autofilter(hr, 0, r - 1, 9)
    ws.freeze_panes(hr + 1, 2)
    ws.set_landscape(); ws.fit_to_pages(1, 0); ws.repeat_rows(hr); ws.hide_gridlines(2); ws.set_paper(1)

    # ============================================================ sheet 3
    z = x["res"]
    A = {k: round(v, 4) for k, v in z["A"].items()}
    ws = wb.add_worksheet("2025-26 check")
    for i, w in enumerate([44, 13, 13, 13, 15, 24, 14]):
        ws.set_column(i, i, w)
    best = max(A["full"], A["ridge"])
    ok = A["short"] >= best - AUC_ALLOWANCE
    ws.write(0, 0, "2025-26 check: short model against full", title)
    ws.merge_range(1, 0, 1, 6, f"{'Pass' if ok else 'FAIL'}. The short model's AUC is {A['short']:.4f}; the better of the two full models scored {best:.4f}. All were fitted on 2024-25 and scored on the {z['n']:,} accounts in 2025-26, {z['yc'].sum():.0f} of whom left.", F(bold=True, text_wrap=True, bg_color=KEEP if ok else "#F8CBAD"))
    ws.set_row(1, 32)
    h = ["Model", "Fields", "AUC 2025-26", "Short less full", "Within 0.01?", "95% range of the difference", "AUC inside 2024-25"]
    ws.set_row(3, 32)
    for i, t in enumerate(h):
        ws.write(3, i, t, head)
    rows = [("Short model, points as rounded on sheet 1", len(kept), A["short"], x["cv"]["kept",]),
            ("Full model, ordinary fit", len(x["allowed"]), A["full"], x["cv"]["full",]),
            ("Full model, shrunk to suit many fields", len(x["allowed"]), A["ridge"], x["cv"]["ridge", z["ridge"]])]
    for i, (nm, nf, au, cvv) in enumerate(rows):
        r = 4 + i
        ws.write(r, 0, nm, cell(b=i == 0)); ws.write(r, 1, nf, cell("0")); ws.write(r, 2, au, cell("0.0000", b=i == 0))
        if i == 0:
            for j in (3, 4, 5): ws.write_blank(r, j, None, cell())
        else:
            ws.write_formula(r, 3, f"=$C$5-C{r + 1}", cell(SG), A["short"] - au)
            ws.write_formula(r, 4, f'=IF(D{r + 1}>=-{AUC_ALLOWANCE},"Yes","No")', cell(), "Yes" if A["short"] - au >= -AUC_ALLOWANCE else "No")
            ws.write(r, 5, f"{z['band'][0, i - 1]:+.4f} to {z['band'][1, i - 1]:+.4f}", cell())
        ws.write(r, 6, round(cvv, 4), cell("0.0000"))
    r = 8
    for t, hgt in [
        (f"Full model = all {len(x['allowed'])} permitted fields. In the ordinary fit, gal_24m and gal_per_hdd are carried by the fields they are computed from, because a regression cannot hold an exact copy. The shrunk version pulls all the points toward zero, which suits a long list; how much was set on 2024-25. I added it so the short model faces the stronger opponent.", 47),
        ("For the full model only, routes R7A and R7B take the points of old R7. The short model does not use route.", 17),
        (f"{z['both'].sum():,} of the {z['n']:,} accounts are in both files, so this is a test on a new year, not on new customers. The split is below.", 17)]:
        ws.merge_range(r, 0, r, 6, t, text); ws.set_row(r, hgt); r += 1
    r += 1
    ws.write(r, 0, "By kind of account", bold); r += 1
    for i, t in enumerate(["Accounts", "Number", "Left", "AUC short", "AUC full, ordinary", "AUC full, shrunk"]):
        ws.write(r, i, t, head)
    r += 1
    for nm, m in [("In both files", z["both"]), ("New in the 2025-26 file", ~z["both"])]:
        for i, (v, fm) in enumerate([(nm, None), (int(m.sum()), "#,##0"), (int(z["yc"][m].sum()), "0")] +
                                    [(round(auc(z["yc"][m], z[s][m]), 4), "0.0000") for s in ("s_short", "s_full", "s_ridge")]):
            ws.write(r, i, v, cell(fm))
        r += 1
    r += 1
    ws.write(r, 0, "How well the short score sorted 2025-26 customers", bold); r += 1
    for i, t in enumerate(["Accounts, highest score first", "Number", "Left", "Share that left", "Share predicted", "Running share of all leavers"]):
        ws.write(r, i, t, head)
    ws.set_row(r, 32)
    r += 1
    run = 0
    names = ["Top tenth"] + [f"{w} tenth" for w in ["Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh", "Eighth", "Ninth"]] + ["Lowest tenth"]
    for k in range(10):
        m = z["tenth"] == k
        run += z["yc"][m].sum()
        for i, (v, fm) in enumerate([(names[k], None), (int(m.sum()), "0"), (int(z["yc"][m].sum()), "0"), (round(z["yc"][m].mean(), 4), "0.0%"),
                                     (round(z["p"][m].mean(), 4), "0.0%"), (round(run / z["yc"].sum(), 4), "0.0%")]):
            ws.write(r, i, v, cell(fm))
        r += 1
    for i, (v, fm) in enumerate([("All", None), (z["n"], "#,##0"), (int(z["yc"].sum()), "0"), (round(z["yc"].mean(), 4), "0.0%"), (round(z["p"].mean(), 4), "0.0%"), ("", None)]):
        ws.write(r, i, v, cell(fm, "#D9E2EA", True))
    r += 1
    c = x["c"]
    ws.merge_range(r, 0, r, 6, f"gal_chg_pct is not weather-adjusted. The average went from {a.gal_chg_pct.mean():.0f}% in the 2024-25 file to {c.gal_chg_pct.mean():+.0f}% in 2025-26, which lowers every score that uses it by about {abs(points['gal_chg_pct', 'each'] * (c.gal_chg_pct.mean() - a.gal_chg_pct.mean())):.2f} points but not the scores of customers under two years, where it is blank. Those {z['blank'].sum():,} accounts: {z['p'][z['blank']].mean():.1%} predicted, {z['yc'][z['blank']].mean():.1%} left. All others: {z['p'][~z['blank']].mean():.1%} predicted, {z['yc'][~z['blank']].mean():.1%} left. So it did no harm this time, but check it after an unusually warm or cold year.", text)
    ws.set_row(r, 47); r += 2
    ws.write(r, 0, "Why ten fields (2024-25 only, accounts held out of the fit)", bold); r += 1
    for i, t in enumerate(["Fields, in the order on sheet 1", "Number", "AUC", "Less full model"]):
        ws.write(r, i, t, head)
    ws.set_row(r, 32)
    r += 1
    for k in range(1, len(order) + 1):
        v = x["cv"]["first", k]
        bg = KEEP if k == len(order) else None
        ws.write(r, 0, ("" if k == 1 else "+ ") + order[k - 1], cell(bg=bg)); ws.write(r, 1, k, cell("0", bg)); ws.write(r, 2, round(v, 4), cell("0.0000", bg))
        ws.write(r, 3, round(round(v, 4) - round(x["cv_full"], 4), 4), cell(SG, bg)); r += 1
    g = x["by_gain"][:2]
    for lab, k, v in [(f"+ {g[0]}", len(kept) + 1, x["cv"]["add", g[0]]), (f"+ {g[1]}", len(kept) + 2, x["cv"]["first", len(kept) + 2])]:
        ws.write(r, 0, lab + " (next most picked)", cell()); ws.write(r, 1, k, cell("0")); ws.write(r, 2, round(v, 4), cell("0.0000"))
        ws.write(r, 3, round(round(v, 4) - round(x["cv_full"], 4), 4), cell(SG)); r += 1
    ws.merge_range(r, 0, r, 6, f"The full model scores {x['cv_full']:.4f} on the same basis, so {x['enough']} fields would already be within 0.01 of it. I kept ten because each of the last {len(order) - x['enough']} still adds to the AUC and was picked in at least {100 * min(x['pair'][f] for f in order[x['enough']:]):.0f}% of resamples. An eleventh and twelfth together add only {x['cv']['first', len(kept) + 2] - x['cv']['kept',]:.4f}. These figures flatter the ten slightly, since they were chosen on the same accounts; with the choice redone inside each fold the AUC is {x['cv']['redo',]:.4f}.", text)
    ws.set_row(r, 62)
    ws.set_portrait(); ws.fit_to_pages(1, 1); ws.hide_gridlines(2); ws.set_paper(1)
    wb.close()


if __name__ == "__main__":
    main()
