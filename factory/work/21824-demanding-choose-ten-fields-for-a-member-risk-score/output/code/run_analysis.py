"""Choose the fields, fit the weights, test on a January file as it was loaded.

    python run_analysis.py --inputs ../../inputs --work work

Writes CSV tables and results.json to the work folder. build_workbook.py reads them.
"""
import argparse
import json
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import chi2

import riskfields as rf
from riskfields import OUTCOME


def field_checks(matrix, january, dictionary):
    """One line per field: does January show the same value the history shows?"""
    m = matrix[matrix.feature_year == rf.SCORED_YEAR].set_index("member_id")
    j = january.set_index("member_id").loc[m.index]
    rows = []
    for _, d in dictionary.iterrows():
        f = d.Field
        same = ((m[f] == j[f]) | (m[f].isna() & j[f].isna())).mean()
        numeric = pd.api.types.is_numeric_dtype(m[f])
        share = j[f].sum() / m[f].sum() if numeric else np.nan   # January total / settled total
        if not numeric:
            rule = "not a number"
        elif f in rf.CODES:
            rule = "code label"
        elif f in rf.HINDSIGHT:
            rule = "hindsight"
        elif f in rf.ENDED:
            rule = "feed ended"
        elif same < rf.SAME_IN_JANUARY or share < rf.TOTAL_IN_JANUARY:
            rule = "late in January"
        else:
            rule = "candidate"
        rows.append({"no": d["No."], "field": f, "source": d.Source, "same_in_january": same, "january_share": share,
                     "jan_mean": j[f].mean() if numeric else np.nan,
                     "settled_mean": m[f].mean() if numeric else np.nan,
                     "blank": matrix[f].isna().mean(), "rule": rule})
    return pd.DataFrame(rows).set_index("field")


def honest_grouper(matrix, train):
    """Rows of the last fitting year with the grouper run that was really on file that January.

    For 2023 rows this is the June 2023 run, which the matrix carries on the 2022 rows.
    """
    last = rf.TRAIN_YEARS[-1]
    earlier_run = matrix[matrix.feature_year == last - 1].set_index("member_id").risk_score
    t = train[train.feature_year == last].copy()
    t["risk_score"] = t.member_id.map(earlier_run)
    return t[t.risk_score.notna()].reset_index(drop=True)


def main(inputs, work):
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    matrix, january, dictionary = rf.load(inputs)
    res = {}

    # 1. Which fields may compete ------------------------------------------------
    checks = field_checks(matrix, january, dictionary)
    cand = {s: checks.index[(checks.source == s) & (checks.rule == "candidate")].tolist()
            for s in checks.source.unique()}
    late = checks.index[(checks.rule == "late in January")].tolist()
    late12 = [f for f in late if f.endswith("_12m")]
    free = cand["FO"] + cand["MC"]
    costs = rf.feed_costs(inputs)

    # Fields and weights are settled on TRAIN_YEARS only. The January file and the
    # outcomes of the year it was loaded in are kept for the test.
    assert rf.SCORED_YEAR not in rf.TRAIN_YEARS, "the test year must stay out of the fit"
    train = rf.zero_blanks(matrix[matrix.feature_year.isin(rf.TRAIN_YEARS)]).reset_index(drop=True)
    jan = rf.zero_blanks(january)

    # 2. Which feeds ------------------------------------------------------------
    rows = []
    for n in range(len(rf.PAID) + 1):
        for combo in combinations(rf.PAID, n):
            rows.append({"feeds": "+".join(combo) or "none",
                         "cost": costs.loc[list(combo), "recurring"].sum() if combo else 0.0})
    combos = pd.DataFrame(rows)
    combos["affordable"] = combos.cost <= rf.BUDGET
    combos.to_csv(work / "feed_combinations.csv", index=False)

    tests = {"none": [], "RX": ["RX"], "AD": ["AD"], "RX+AD": ["RX", "AD"], "RX+HR": ["RX", "HR"],
             "RX+CE": ["RX", "CE"], "AD+CE": ["AD", "CE"], "HR+CE": ["HR", "CE"],
             "RX+AD+HR": ["RX", "AD", "HR"], "RX+AD+HR+CE": ["RX", "AD", "HR", "CE"]}
    rows = []
    for name, feeds in tests.items():
        for label, extra in (("settled fields only", []), ("late claims fields let in", late12)):
            pool = free + [f for s in feeds for f in cand[s]] + extra
            S, ll = rf.search(train, pool)
            b, _, _ = rf.irls(rf._design(train, S), train[OUTCOME].to_numpy(float))
            c, c_year, hits = rf.cross_validate(train, pool, repeats=3)
            rows.append({"feeds": name, "pool": label,
                         "cost": costs.loc[feeds, "recurring"].sum() if feeds else 0.0,
                         "cv_c": c, **{f"cv_c_{v}": x for v, x in zip(rf.TRAIN_YEARS, c_year)},
                         **{f"cv_events_{v}": x for v, x in zip(rf.TRAIN_YEARS, hits)},
                         "cv_events": hits.mean(),
                         **{"jan_" + k: v for k, v in rf.january_result(jan, rf.linear(jan, S, b)).items()},
                         "fields": ", ".join(S)})
            print(rows[-1], flush=True)
    feeds = pd.DataFrame(rows)
    feeds.to_csv(work / "feed_tests.csv", index=False)

    # Grouper, tested with the run that would really have been on file in January.
    g = honest_grouper(matrix, train)
    rows = []
    for name, f in {"AD+GR": ["AD"], "RX+GR": ["RX"], "RX+GR+CE": ["RX", "CE"], "HR+GR": ["HR"],
                    "RX+AD": ["RX", "AD"], "RX+AD+GR": ["RX", "AD"]}.items():
        pool = free + late12 + [x for s in f for x in cand[s]] + (["risk_score"] if "GR" in name else [])
        S, _ = rf.search(g, pool)
        b, _, _ = rf.irls(rf._design(g, S), g[OUTCOME].to_numpy(float))
        rows.append({"feeds": name, **rf.january_result(jan, rf.linear(jan, S, b)), "fields": ", ".join(S)})
        print(rows[-1], flush=True)
    pd.DataFrame(rows).to_csv(work / "grouper_tests.csv", index=False)

    # 3. The ten fields ---------------------------------------------------------
    pool = free + cand["RX"] + cand["AD"]
    ten, _ = rf.search(train, pool)
    ten = [f for f in checks.index if f in ten]          # dictionary order
    m = rf.fit(train, ten)
    quick, _, _ = rf.irls(rf._design(train, pool), train[OUTCOME].to_numpy(float))
    assert np.allclose(quick, rf.fit(train, pool).params, atol=1e-3), "the fast fit disagrees with statsmodels"
    confirm = rf.fit(jan[jan[OUTCOME].notna()], ten)     # separate fit on the test year
    weights = pd.DataFrame({"weight": m.params.round(4), "se": m.bse, "p": m.pvalues,
                            "weight_test_year": confirm.params, "p_test_year": confirm.pvalues})
    weights.index = ["constant"] + ten
    weights.to_csv(work / "weights.csv", index_label="field")
    w = weights.weight.values                            # four decimals, as loaded

    # 4. Test on the January file ------------------------------------------------------
    score = rf.linear(jan, ten, w)
    top = rf.top_calls(january.assign(score=score), score)
    top = top.assign(rank=range(1, len(top) + 1))
    top[["rank", "member_id", "score", *ten, OUTCOME]].to_csv(work / "top200.csv", index=False)
    known = january[OUTCOME].notna().values
    res["ours"] = rf.january_result(jan, score)
    res["pilot_live"] = rf.january_result(jan, january.pilot_score)
    rng = np.random.default_rng(rf.SEED)
    y = january[OUTCOME].fillna(0).to_numpy()
    b_hits, b_pilot, b_c = [], [], []
    for _ in range(2000):
        i = rng.integers(0, len(y), len(y))
        b_hits.append(y[i][np.argsort(-score[i], kind="stable")[:rf.N_CALLS]].sum())
        b_pilot.append(y[i][np.argsort(-january.pilot_score.values[i], kind="stable")[:rf.N_CALLS]].sum())
        k = i[known[i]]
        b_c.append(rf.roc_auc_score(y[k], score[k]))
    pct = lambda v: [float(x) for x in np.percentile(v, [2.5, 97.5])]
    res["ours"].update(events_range=pct(b_hits), c_range=pct(b_c))
    res["gain_over_pilot_range"] = pct(np.array(b_hits) - np.array(b_pilot))
    res["january"] = {"adults": len(january), "known": int(known.sum()), "events": int(y.sum())}
    jp = 1 / (1 + np.exp(-score))
    res["expected_events_top200"] = float(jp[january.member_id.isin(top.member_id).values].sum())
    new = known & ~january.member_id.isin(train.member_id).values
    res["new_people"] = {"n": int(new.sum()), "c": float(rf.roc_auc_score(y[new], score[new]))}

    # Same ten, weights refitted with the test year's rows added: does the list change much?
    allrows = rf.zero_blanks(matrix[matrix.feature_year.isin([*rf.TRAIN_YEARS, rf.SCORED_YEAR])])
    refit = rf.fit(allrows, ten)
    res["refit_overlap"] = len(set(top.member_id) & set(
        rf.top_calls(january, rf.linear(jan, ten, refit.params.values)).member_id))

    # Forward in time: choose and fit on all but the last fitting year, test on that last year.
    last = rf.TRAIN_YEARS[-1]
    a, z = train[train.feature_year < last], train[train.feature_year == last]
    S, _ = rf.search(a, pool)
    b, _, _ = rf.irls(rf._design(a, S), a[OUTCOME].to_numpy(float))
    sc = rf.linear(z, S, b)
    res["forward_test"] = {"c": float(rf.roc_auc_score(z[OUTCOME], sc)),
                           "events": int(rf.top_calls(z, sc)[OUTCOME].sum())}

    # How close was the last place? Put each runner-up where the weakest field is.
    weakest = m.pvalues[ten].idxmax()
    res["last_place"] = {"field": weakest}
    for alt in ("dx_copd", "retiree"):
        S = [f for f in ten if f != weakest] + [alt]
        b, ll_alt, _ = rf.irls(rf._design(train, S), train[OUTCOME].to_numpy(float))
        res["last_place"][alt] = {**rf.january_result(jan, rf.linear(jan, S, b)), "loglik_behind": float(m.llf - ll_alt)}

    # 5. The limits -------------------------------------------------------------
    def wide(fields):
        b, _, _ = rf.irls(rf._design(train, fields), train[OUTCOME].to_numpy(float))
        return rf.january_result(jan, rf.linear(jan, fields, b))
    all_settled = pool + cand["HR"] + cand["CE"]
    res["limits"] = {
        "ten_fields_our_feeds": res["ours"],
        "no_field_limit_our_feeds": {**wide(pool), "n": len(pool)},
        "no_field_limit_all_feeds": {**wide(all_settled), "n": len(all_settled)},
        "ten_plus_q1": wide(ten + ["hra_done", "hra_q1"]),
        "ten_plus_all_questions": wide(ten + cand["HR"])}
    from sklearn.ensemble import HistGradientBoostingClassifier as GB
    p = sum(GB(max_iter=120, learning_rate=.04, max_leaf_nodes=6, min_samples_leaf=40, l2_regularization=5,
               max_features=.3, random_state=s).fit(train[all_settled], train[OUTCOME]).predict_proba(
                   jan[all_settled])[:, 1] for s in range(5))
    res["limits"]["boosted_trees_all_feeds"] = rf.january_result(jan, p)

    # 6. Evidence per field: alone, and as an eleventh field --------------------
    g_rows = {}
    for f in checks.index:
        if checks.rule[f] in ("not a number", "code label"):
            continue
        data = g if f == "risk_score" else train
        one = rf.fit(data, [f])
        e = {"p_alone": one.pvalues.iloc[1], "sign_alone": np.sign(one.params.iloc[1])}
        if f in ten:
            e["p_in_ten"] = m.pvalues[f]
        else:
            eleven = rf.fit(data, ten + [f])
            e.update(p_eleventh=eleven.pvalues[f], weight_eleventh=eleven.params[f])
            b, _, _ = rf.irls(rf._design(data, ten + [f]), data[OUTCOME].to_numpy(float))
            e["jan_events_eleventh"] = rf.january_result(jan, rf.linear(jan, ten + [f], b))["events"]
        corr = train[ten].corrwith(train[f]).drop(f, errors="ignore")
        e.update(nearest=corr.abs().idxmax(), nearest_r=corr[corr.abs().idxmax()])
        g_rows[f] = e
    checks = checks.join(pd.DataFrame(g_rows).T)
    checks["kept"] = checks.index.isin(ten)
    rng = np.random.default_rng(rf.SEED)
    ids, groups = train.member_id.unique(), train.groupby("member_id").indices
    count = pd.Series(0, index=checks.index)
    B = 100
    for _ in range(B):                                   # resample people, repeat the search
        draw = rng.choice(ids, len(ids))
        S, _ = rf.search(train.iloc[np.concatenate([groups[i] for i in draw])], pool)
        count[S] += 1
    checks["picked_in_100"] = count.where(checks.index.isin(pool))
    checks.to_csv(work / "field_checks.csv")

    # 7. Questionnaire ----------------------------------------------------------
    back = train[train.hra_done == 1].reset_index(drop=True)
    r = back.groupby("hra_q1")[OUTCOME].agg(["size", "sum", "mean"])
    r_all = matrix[matrix.hra_done == 1].groupby("hra_q1")[OUTCOME].agg(["size", "sum", "mean"])
    base, plus = rf.irls(rf._design(back, ten), back[OUTCOME].to_numpy(float)), rf.irls(
        rf._design(back, ten + ["hra_q1"]), back[OUTCOME].to_numpy(float))
    item_p = {}
    for f in [x for x in cand["HR"] if x != "hra_done"]:   # people who answered only, so no blanks
        e = rf.fit(back, ten + [f])
        item_p[f] = [float(e.params[f]), float(e.pvalues[f])]
    res["questionnaire_items_returners"] = item_p
    res["questionnaire"] = {"returned_share": float(matrix.hra_done.mean()),
                            "rate_by_q1": r.reset_index().values.tolist(),
                            "rate_by_q1_all_years": r_all.reset_index().values.tolist(),
                            "q1_p_given_ten": float(chi2.sf(2 * (plus[1] - base[1]), 1)),
                            "returned_top200_jan": int(january.set_index("member_id").loc[top.member_id].hra_done.sum()),
                            "rate_returned": float(train[train.hra_done == 1][OUTCOME].mean()),
                            "rate_not": float(train[train.hra_done == 0][OUTCOME].mean())}

    # 8. Pilot: how 0.93 came about --------------------------------------------
    pf = ["chronic_cond_count", "pcp_on_file", "risk_score", "nurseline_calls_12m"]
    p22 = matrix[matrix.feature_year == rf.PILOT_YEAR]
    pm = rf.fit(p22, pf)
    res["pilot_rebuilt"] = {"c": float(rf.roc_auc_score(p22[OUTCOME], pm.fittedvalues)),
                            "events": int(rf.top_calls(p22, pm.fittedvalues)[OUTCOME].sum()),
                            "weights": pm.params.round(4).tolist()}
    settled = matrix[matrix.feature_year == rf.SCORED_YEAR].set_index("member_id")
    j = january.set_index("member_id").loc[settled.index]
    had = settled[OUTCOME] == 1
    stay = january.adt_disch_90d > 0             # everyone in the January file, as it stood that day
    res["recent_stays"] = {"people": int(stay.sum()),
                           "no_days_in_january_claims": int((stay & (january.ip_days_90d.fillna(0) == 0)).sum())}
    res["chronic_count"] = {"jan_event": j.chronic_cond_count[had].mean(), "later_event": settled.chronic_cond_count[had].mean(),
                            "jan_none": j.chronic_cond_count[~had].mean(), "later_none": settled.chronic_cond_count[~had].mean(),
                            "same_every_year": bool((matrix.groupby("member_id").chronic_cond_count.nunique() == 1).all())}
    res["grouper_check"] = {"c_run_in_outcome_year": float(rf.roc_auc_score(g[OUTCOME], train[train.feature_year == last].set_index("member_id").risk_score.loc[g.member_id])),
                           "c_run_on_file_in_january": float(rf.roc_auc_score(g[OUTCOME], g.risk_score)), "n": len(g)}
    heavy = train[train.saba_fills_12m > 3]
    few = heavy.controller_fills_12m <= 3
    many = heavy.controller_fills_12m > 6
    res["inhalers_over_3_rescue_fills"] = {
        "controller_0_to_3": [int(few.sum()), float(heavy[OUTCOME][few].mean())],
        "controller_over_6": [int(many.sum()), float(heavy[OUTCOME][many].mean())]}
    res["costs"] = costs.reset_index().to_dict("records")
    (work / "results.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--inputs", default="../../inputs")
    ap.add_argument("--work", default="work")
    main(**vars(ap.parse_args()))
