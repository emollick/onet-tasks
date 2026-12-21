"""
Tolliver lead service line model, v2.  Job 25-118.  Replaces lead_model_v1.py.

    python tolliver_lead_model_v2.py [--data FOLDER] [--out FOLDER] [--validate]

Run it from the folder that holds the City files, or point --data at it. Takes about a minute.
--validate also refits v1 and prints the v1 / v2 comparison used in the memo.

Reads    service_lines_2026-04-17.csv, field_verifications.csv, gis_edit_log.csv,
         random_draw_2025.xlsx        (--validate also reads lead_model_v1_scores.csv)
Writes   tolliver_scores_v2.csv            line_id, p_lead, action: every line with no field visit
         january_letters_to_recheck.csv    lines cleared only by a pit visual that could not see
                                           past the new copper at a changed meter setter

What changed from v1, and why
  1. City record. GIS overwrites record_material with the crew's finding after a visit, so on
     visited lines the April extract contains the answer. Here each visited line gets the record it
     had BEFORE its first visit, rebuilt from gis_edit_log.csv.
  2. Labels. A pit visual sees 10-14 in. of pipe. A setter changed in 2009-13 has 24 in. of new
     copper each side, so the pit shows copper whatever is beyond it. Pit visuals on changed setters
     are not used as labels, whichever way they came out (dropping only the "copper" ones would
     bias the rate upward). Potholes, and pit visuals on original setters, are used.
  3. Age. year_built is the present house and main_year the present main; neither dates the pipe.
     Pipe age comes from tap_year, or the block's median tap year where the ledger has no entry.
     The "built 1987 or later = 0" rule is gone.
  4. How lines were picked. Targeted and Complaint visits went to homes likely to have lead. Each
     program gets a flag when fitting, and the flag is set to 0 when scoring.
  5. Testing. Scored on the 2025 random draw, with those lines left out of the fit.
  6. Model. Ridge logistic regression with a term per block. A forest and boosted trees were tried;
     they ranked no better and were overconfident at the top of the list.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import beta
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold

SEED = 7
N_DIGS = 400
MAX_WRONG = 0.02                # Anna Morris, 11 May: no more than 1 letter in 50 wrong
DRAW_DATE = "2025-07-14"        # the random draw's frame: lines unverified on this date
LETTERS_SENT = "2025-12-31"     # January letters covered visits up to here
N_BOOT = 500
POTHOLE = "Pothole - 2 point"
NEUTRAL = ["Meter shop", "Main break", "Random 2025"]   # programs that did not go looking for lead


# ---------------------------------------------------------------------------- load and label
def load(data):
    lines = pd.read_csv(data / "service_lines_2026-04-17.csv")
    visits = pd.read_csv(data / "field_verifications.csv", parse_dates=["verified_on"])
    log = pd.read_csv(data / "gis_edit_log.csv", parse_dates=["edited_at"])
    draw = pd.read_excel(data / "random_draw_2025.xlsx", sheet_name="Draw")
    assert lines.line_id.is_unique and draw.line_id.is_unique

    visits = visits.sort_values(["verified_on", "work_order"])
    visits["lead"] = ((visits.utility_side == "Lead") | (visits.customer_side == "Lead")).astype(int)
    by_line = visits.groupby("line_id")
    lines["first_visit"] = lines.line_id.map(by_line.verified_on.min())
    lines["program"] = lines.line_id.map(by_line.program.first())
    lines["latest"] = lines.line_id.map(by_line.lead.last())          # v1's label, kept for checks
    lines["todo"] = lines.first_visit.isna()
    assert (lines.todo == (lines.verified == "N")).all()

    # label: the pothole if there is one, else a pit visual only where the setter is original
    lines["changed"] = lines.setter_year > 0
    hole = visits[visits.method == POTHOLE].groupby("line_id").lead.last()
    pit = visits[visits.method == "Pit visual"].groupby("line_id").lead.last()
    lines["hole"], lines["pit"] = lines.line_id.map(hole), lines.line_id.map(pit)
    lines["truth"] = lines.hole.where(lines.hole.notna(), lines.pit.where(~lines.changed))

    # City record as it stood before the first visit: undo every edit saved on or after it
    rec = log[log.field == "record_material"].sort_values("edit_id").copy()
    rec["first_visit"] = rec.line_id.map(by_line.verified_on.min())
    undo = rec[rec.edited_at >= rec.first_visit].groupby("line_id").old_value.first()
    lines["record"] = lines.line_id.map(undo).fillna(lines.record_material)

    lines["drawn"] = lines.line_id.isin(draw.line_id)
    lines["random25"] = lines.line_id.isin(visits.loc[visits.program == "Random 2025", "line_id"])
    lines["complaint"] = lines.line_id.isin(visits.loc[visits.program == "Complaint", "line_id"])
    draw = draw.merge(lines[["line_id", "owner_occ"]], on="line_id")
    return lines, visits, draw


# ---------------------------------------------------------------------------- features
def features(L):
    """Two matrices: for fitting (program flags on) and for scoring (program flags zero).
    Column multipliers set how hard the ridge penalty pulls on each group."""
    tap = L.tap_year.where(L.tap_year > 0)
    block_tap = tap.groupby(L.block_id).transform("median")
    assert block_tap.notna().all(), "a block has no tap ledger entry at all; needs a fallback year"
    tap = tap.fillna(block_tap)
    built = L.year_built.where(L.year_built > 0)

    X = pd.DataFrame(index=L.index)
    for m in ["Galvanized", "Lead", "Plastic", "Unknown"]:              # Copper is the baseline
        X["record_" + m] = (L.record == m).astype(float)
    X["block_tap"] = (block_tap - 1930) / 20
    for k in [1920, 1935, 1945, 1950, 1955]:                            # lets the slope change
        X[f"block_tap_{k}"] = np.clip(block_tap - k, 0, 20) / 10
    X["main_renewed"] = (L.main_year > block_tap + 12).astype(float)
    X["house_rebuilt"] = (built.fillna(block_tap) > block_tap + 20).astype(float)
    X["new_tap"] = (tap > block_tap + 20).astype(float)                 # line itself was replaced
    X["not_on_digest"] = built.isna().astype(float)
    X["size_0625"] = (L.service_size_in == 0.625).astype(float)
    X["size_1_up"] = (L.service_size_in >= 1).astype(float) * 2
    X["owner_occ"] = (L.owner_occ == "Y").astype(float)
    X["log_value"] = np.log(L.market_value) - 12
    X["cast_iron"] = (L.main_material == "Cast iron").astype(float)

    hood = pd.get_dummies(L.neighborhood, dtype=float)
    block = pd.get_dummies(L.block_id, dtype=float)
    base = np.hstack([X.values * 1.5, hood.values, block.values * 0.7])
    flags = np.c_[L.program == "Targeted 2023", L.complaint].astype(float) * 1.5
    return np.hstack([base, flags]), np.hstack([base, flags * 0])


def fit_score(Z, idx, L):
    Zfit, Zscore = Z
    m = LogisticRegression(max_iter=2000).fit(Zfit[idx], L.truth[idx].astype(int))
    return pd.Series(m.predict_proba(Zscore)[:, 1], L.index)


def cross_val(Z, idx, L, reps=3):
    out = pd.Series(0.0, L.index)
    for r in range(reps):
        for a, b in StratifiedKFold(10, shuffle=True, random_state=r).split(idx, L.truth[idx]):
            out[idx[b]] += fit_score(Z, idx[a], L)[idx[b]] / reps
    return out.where(L.index.isin(idx))


def draw_weights(L, ev):
    """The draw's answer is missing where the owner did not sign and the setter hides the pipe.
    Weight the lines we can read back up to all 420, by owner occupancy and setter."""
    c = L[L.drawn].groupby(["owner_occ", "changed"]).truth.agg(["size", "count"])
    key = pd.MultiIndex.from_arrays([L.owner_occ[ev], L.changed[ev]])
    return (c["size"] / c["count"]).reindex(key).to_numpy()


# ---------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, default=Path("."))
    ap.add_argument("--out", type=Path, default=Path("."))
    ap.add_argument("--validate", action="store_true")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)

    L, visits, draw = load(args.data)
    Z = features(L)
    idx = L.index[L.truth.notna()]
    todo = L.todo.to_numpy()
    print(f"{len(L)} lines, {todo.sum()} with no field visit, "
          f"{len(idx)} with a usable label ({int(L.truth.sum())} lead)")

    seen = L[~L.todo]
    for col, name in [("record_material", "April extract"), ("record", "before first visit")]:
        says = seen[seen[col] == "Lead"]
        print(f"City record says Lead on visited lines, {name}: {len(says)}, "
              f"{says.latest.mean():.0%} found lead")

    # --- final fit ---------------------------------------------------------
    p = fit_score(Z, idx, L)
    cv = cross_val(Z, idx, L)

    # block bootstrap: how far the scores move if a different set of blocks had been checked
    groups = [g.to_numpy() for _, g in pd.Series(idx).groupby(L.block_id[idx].to_numpy())]
    boot = np.array([fit_score(Z, np.concatenate([groups[i] for i in
                     rng.integers(0, len(groups), len(groups))]), L)[todo] for _ in range(N_BOOT)])

    # --- 1. the count, three ways ------------------------------------------
    ev = (L.drawn & L.truth.notna()).to_numpy()
    y, w, resid = L.truth[ev].to_numpy(), draw_weights(L, ev), (L.truth - cv)[ev].to_numpy()
    in_frame = L.todo | (L.first_visit >= DRAW_DATE)
    found_since = L.truth[in_frame & ~L.todo].fillna(p).sum()
    pick = rng.integers(0, len(y), (4000, len(y)))
    wmean = lambda v: (np.average(v, weights=w),
                       np.percentile((v[pick] * w[pick]).sum(1) / w[pick].sum(1), [2.5, 97.5]))
    share, share_ci = wmean(y)
    adj, adj_ci = wmean(resid)
    a = p[todo].sum()
    b, b_ci = share * in_frame.sum() - found_since, share_ci * in_frame.sum() - found_since
    c, c_ci = a + adj * todo.sum(), a + adj_ci * todo.sum()
    count = round((a + b + c) / 3 / 50) * 50
    print(f"\nCOUNT  {len(y)} of {L.drawn.sum()} drawn lines readable, {int(y.sum())} lead")
    print(f"  a. scores added up                 {a:6.0f}  "
          f"(refits {np.percentile(boot.sum(1), 2.5):.0f}-{np.percentile(boot.sum(1), 97.5):.0f})")
    print(f"  b. random draw read directly       {b:6.0f}  ({b_ci[0]:.0f}-{b_ci[1]:.0f})")
    print(f"  c. scores corrected by the draw    {c:6.0f}  ({c_ci[0]:.0f}-{c_ci[1]:.0f})")
    print(f"  average to nearest 50: {count}; range taken from c")

    # --- 2. the digs: highest scores ---------------------------------------
    out = L.loc[L.todo, ["line_id", "owner_occ", "changed", "year_built", "record"]].copy()
    out["p"] = p[todo]
    out["boot_row"] = np.arange(len(out))
    out = out.sort_values(["p", "line_id"], ascending=[False, True]).reset_index(drop=True)
    boot = boot[:, out.boot_row]
    out["action"] = "hold"
    out.loc[:N_DIGS - 1, "action"] = "dig"
    hits = (rng.random((N_BOOT, N_DIGS)) < boot[:, :N_DIGS]).sum(1)
    dig_cut = out.p[N_DIGS - 1]
    neutral = L.program.isin(NEUTRAL) & cv.notna()
    top = neutral & (cv >= dig_cut)
    print(f"\nDIGS   lowest score {dig_cut:.3f}, expected lead {out.p[:N_DIGS].sum():.0f} "
          f"({np.percentile(hits, 2.5):.0f}-{np.percentile(hits, 97.5):.0f})")
    print(f"  held-out check, programs not looking for lead: {int(L.truth[top].sum())} of "
          f"{top.sum()} at or above that score were lead (predicted {cv[top].sum():.0f})")
    asked = draw[draw.disposition.isin(["Potholed", "Pit only"])]
    sign = (asked.disposition == "Potholed").groupby(asked.owner_occ).mean()
    s = out.owner_occ.map(sign)
    need = int(np.searchsorted(s.cumsum(), N_DIGS)) + 1
    print(f"  form W-31 signed in 2025: homestead {sign['Y']:.0%}, rental/other {sign['N']:.0%}. "
          f"Dig list is {(out.owner_occ[:N_DIGS] == 'N').mean():.0%} non-homestead")
    print(f"  at those rates the 400 yield {s[:N_DIGS].sum():.0f} signatures, "
          f"{(s * out.p)[:N_DIGS].sum():.0f} lead; 400 signed holes means asking the top {need}, "
          f"{(s * out.p)[:need].sum():.0f} lead")
    print(f"  original setters on dig list: {(~out.changed[:N_DIGS]).sum()}")

    # --- 3. the letters: as many as the promise allows, with a margin ------
    # Walk up from the lowest score. Scale the scores to the count above (they add to slightly
    # less), then stop while the 95th percentile of the share wrong is still inside 1 in 50.
    scale = count / a
    asc, basc = out.p[::-1].to_numpy(), boot[:, ::-1]
    n = np.arange(1, len(asc) + 1)
    upper = np.percentile(np.cumsum(basc, 1) / n, 95, axis=0) * scale
    n_letters = int(np.nonzero(upper <= MAX_WRONG)[0].max()) + 1
    n_letters = min(n_letters, len(out) - N_DIGS)
    out.loc[len(out) - n_letters:, "action"] = "letter"
    cut = asc[n_letters - 1]
    wrong = lambda k: asc[:k].sum() * scale
    print(f"\nLETTERS {n_letters}, highest score {cut:.3f}, expected wrong {wrong(n_letters):.0f} "
          f"({wrong(n_letters) / n_letters:.2%}, upper {upper[n_letters - 1]:.2%})")
    k_max = int(np.nonzero(np.cumsum(asc) * scale / n <= MAX_WRONG)[0].max()) + 1
    k_10 = int((asc <= 0.10).sum())
    print(f"  no margin: {k_max}.  stop at 1 in 10: {k_10} letters, {wrong(k_10):.0f} wrong; "
          f"the {n_letters - k_10} above that carry {wrong(n_letters) - wrong(k_10):.0f}")
    print(f"  City record Galvanized among letters: "
          f"{((out.action == 'letter') & (out.record == 'Galvanized')).sum()}")
    low = neutral & (cv <= cut)
    print(f"  held-out check: {int(L.truth[low].sum())} lead of {low.sum()} below the cut "
          f"(predicted {cv[low].sum():.0f})")

    print("\n" + out.groupby("action").p.agg(["size", "sum"]).round(1).to_string())
    out["p_lead"] = out.p.round(4)
    assert len(out) == todo.sum() and (out.action == "dig").sum() == N_DIGS
    out[["line_id", "p_lead", "action"]].to_csv(args.out / "tolliver_scores_v2.csv", index=False)

    # --- January letters that rest on a pit visual at a changed setter -----
    qa = visits[visits.program == "QA re-dig"].merge(L[["line_id", "changed", "pit"]], on="line_id")
    print("\nQA RE-DIGS (every fifth pit visual): lead confirmed by the hole / seen in the pit")
    for ch, g in qa.groupby("changed"):
        print(f"  setter {'changed ' if ch else 'original'}: {g.lead.sum()} / {int(g.pit.sum())};"
              f"  pit said no lead {(g.pit == 0).sum()}, hole found lead {((g.pit == 0) & (g.lead == 1)).sum()}")
    q = qa[qa.changed]
    miss, clear = int(((q.pit == 0) & (q.lead == 1)).sum()), int((q.pit == 0).sum())
    ci = beta.ppf([.025, .975], [miss, miss + 1], [clear - miss + 1, clear - miss])
    sees = q.pit.sum() / q.lead.sum()

    dec = visits[visits.verified_on <= LETTERS_SENT].groupby("line_id").last()
    dec = dec[dec.lead == 0]
    rc = L[L.line_id.isin(dec.index) & L.changed & (L.hole.isna())].copy()
    print(f"January letters {len(dec)}; on a pit visual at a changed setter "
          f"{(L.line_id.isin(dec.index[dec.method == 'Pit visual']) & L.changed).sum()}, "
          f"no hole since {len(rc)}; expected lead {len(rc) * miss / clear:.0f} "
          f"({len(rc) * ci[0]:.0f}-{len(rc) * ci[1]:.0f}) from the QA rate")
    rc["pit_visual_on"] = rc.line_id.map(dec.verified_on).dt.date
    rc["p_lead"] = (p * (1 - sees) / (1 - sees * p))[rc.index].round(4)   # after a clear pit
    print(f"  same lines by score: {rc.p_lead.sum():.0f}")
    rc.sort_values("p_lead", ascending=False)[
        ["line_id", "address", "neighborhood", "pit_visual_on", "setter_year", "p_lead"]
    ].to_csv(args.out / "january_letters_to_recheck.csv", index=False)

    if args.validate:
        validate(args.data, L, Z, p, cut, dig_cut, ev, w, cv)


# ---------------------------------------------------------------------------- v1 against v2
def fit_v1(L, train):
    """v1 as Minh wrote it. Fit on the April record; scored on the record before any visit,
    which is all the City has for a house nobody has been to."""
    from sklearn.ensemble import RandomForestClassifier
    X = pd.get_dummies(L[["neighborhood", "main_material"]], dtype=float)
    X["record_lead"] = (L.record_material == "Lead").astype(int)
    X["setter_changed"] = L.changed.astype(int)
    X["owner_occ"] = (L.owner_occ == "Y").astype(int)
    for c in ["year_built", "main_year", "service_size_in", "market_value", "x_ft", "y_ft"]:
        X[c] = L[c]
    m = RandomForestClassifier(n_estimators=300, min_samples_leaf=3, max_features=8,
                               random_state=SEED, n_jobs=-1)
    m.fit(X[train], L.latest[train].astype(int))
    X["record_lead"] = (L.record == "Lead").astype(int)
    q = pd.Series(m.predict_proba(X)[:, 1], L.index)
    q[L.year_built >= 1987] = 0.0
    return q


def validate(data, L, Z, p, cut, dig_cut, ev, w, cv):
    from sklearn.metrics import roc_auc_score
    v1 = pd.read_csv(data / "lead_model_v1_scores.csv").set_index("line_id").p_lead
    v1_cut = v1.nlargest(N_DIGS).min()
    out_of_draw = ~L.drawn & ~L.random25
    q1 = fit_v1(L, L.latest.notna() & out_of_draw)
    q2 = fit_score(Z, L.index[L.truth.notna() & out_of_draw], L)
    y = L.truth[ev].to_numpy()
    print(f"\nVALIDATION on {len(y)} random-draw lines neither model was fitted on, {int(y.sum())} lead")
    for name, q, top in [("v1", q1, v1_cut), ("v2", q2, dig_cut)]:
        e = q[ev].to_numpy()
        call = e >= 0.5
        print(f"  {name}  AUC {roc_auc_score(y, e):.2f} (weighted {roc_auc_score(y, e, sample_weight=w):.2f})"
              f"  lead found at 0.5: {int(y[call].sum())} of {int(y.sum())}"
              f"  non-lead calls wrong {int(y[~call].sum())} of {(~call).sum()}"
              f"  dig range {int(y[e >= top].sum())} of {(e >= top).sum()}"
              f"  predicted total {e.sum():.0f}")
    e = q2[ev].to_numpy()
    k, m = int(y[e <= cut].sum()), int((e <= cut).sum())
    print(f"  v2 letter range: {k} lead of {m} ({k / m:.1%}, 95% up to {beta.ppf(.975, k + 1, m - k):.1%};"
          f" weighted {np.average(y[e <= cut], weights=w[e <= cut]):.1%})")

    # larger check: ten-fold, lines from programs that did not go looking for lead
    neutral = L.program.isin(NEUTRAL) & L.truth.notna()
    al, o1 = L.index[L.latest.notna()], pd.Series(0.0, L.index)
    for a, b in StratifiedKFold(10, shuffle=True, random_state=0).split(al, L.latest[al]):
        o1[al[b]] = fit_v1(L, L.index.isin(al[a]))[al[b]]
    for name, o, top in [("v1", o1, v1_cut), ("v2", cv, dig_cut)]:
        t = neutral & (o >= top)
        print(f"  ten-fold, {neutral.sum()} lines: {name} dig range {int(L.truth[t].sum())} of "
              f"{t.sum()} lead ({L.truth[t].mean():.0%})")
    bins = [0, .02, .1, .2, .4, .6, .8, 1]
    tab = pd.DataFrame({"pred": cv[neutral], "lead": L.truth[neutral]})
    print(tab.groupby(pd.cut(tab.pred, bins, include_lowest=True), observed=True)
          .agg(lines=("lead", "size"), predicted=("pred", "mean"), found=("lead", "mean")).round(3).to_string())

    t = L[L.todo].assign(p=p, v1=L.line_id.map(v1))
    no = t[t.v1 < 0.5]
    late = t.year_built >= 1987
    print(f"  v1 as published, judged by v2: top 400 hold {t.nlargest(N_DIGS, 'v1').p.sum():.0f} lead; "
          f"{len(no)} non-lead calls hold {no.p.sum():.0f}")
    print(f"  houses built 1987+: {int(L.latest[L.year_built >= 1987].sum())} already found lead; "
          f"{late.sum()} unchecked hold {t.p[late].sum():.0f}")


if __name__ == "__main__":
    main()
