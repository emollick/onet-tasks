"""
Loss cost model comparison on HO-26, for the new-business quote engine (NB-2027.1).

Run:   python loss_cost_comparison.py --inputs <folder with the HO-26 package> --out <folder>
Needs: Python 3.10+, numpy, pandas, openpyxl, matplotlib.  Two to five minutes.  Random seed is fixed.
Writes results.json, tables/*.csv, fig_memo.png and loss_cost_scorecard.xlsx into --out.

No model is refitted.  Everything is computed from the score files as delivered.

How each score is put on the same footing (dollars per pet-year, net paid):
  NB-2023   inc_lc_mo x 12
  TWD-26    twd_pp
  FS-26     fs_freq x exp(fs_sev_ln + s^2/2); s = residual SD by species and age band, model card C.
            exp(fs_sev_ln) alone is the median claim, not the average claim.
  GBM v7    gbm_exp_paid / exposure_yrs
  Larkmoor  vci x filed deductible factor x filed reimbursement factor (PA-2026-118 s.4).
            Blank index (designer crosses) falls back to NB-2023 (s.5).

Main test: pets enrolled 1 Oct 2025 - 31 Mar 2026.  GBM v7 was tuned and then refitted on the HO-26
quarters starting Jul-Sep 2025, so these are the only new customers no model has seen.
Each pet keeps the score from its first policy quarter (age at quote, no claims history) for all
later quarters, because the engine calls the model once and fixes the result for the term (s.3).
"""
import argparse, json
from pathlib import Path
import numpy as np
import pandas as pd

SEED, B = 20261022, 2000
MODELS = ["FS-26", "Larkmoor", "GBM v7", "TWD-26", "NB-2023"]
CLEAN_FROM = pd.Timestamp("2025-10-01")      # first quarter start the GBM has not seen
NEW_FROM = pd.Timestamp("2025-07-01")
AS_OF = pd.Period("2026-08", "M")
P = 1.55                                     # Tweedie power on TWD-26's card, used for the fit measure
SIGMA = {"Dog": {"0": 0.75, "1-4": 1.03, "5-8": 1.34, "9+": 1.48},
         "Cat": {"0": 0.82, "1-4": 1.14, "5-8": 1.48, "9+": 1.61}}
DED = {0: 1.18, 250: 1.00, 500: 0.86, 1000: 0.68}
REIMB = {70: 0.78, 80: 0.89, 90: 1.00}


# ------------------------------------------------------------------ data
def development(path):
    """Volume-weighted month-to-month factors, all rows, chained to month 12."""
    t = pd.read_excel(path, sheet_name="Paid triangle", header=4).iloc[:, :14]
    t = t[pd.to_datetime(t.iloc[:, 0], errors="coerce").notna()]
    m = t.iloc[:, 1:].to_numpy(float)
    link = []
    for j in range(12):
        ok = ~np.isnan(m[:, j + 1])
        link.append(m[ok, j + 1].sum() / m[ok, j].sum())
    link = np.array(link)
    cum = np.append(np.cumprod(link[::-1])[::-1], 1.0)
    return t, link, cum


def load(inp):
    pets = pd.read_csv(inp / "HO26_pets.csv.gz", parse_dates=["enrol_date"])
    rows = pd.read_csv(inp / "HO26_rows.csv.gz", parse_dates=["period_start", "period_end"])
    d = rows.merge(pets, on="pet_id", how="left", validate="m:1")
    for f in ["scores_glm", "scores_gbm_v7", "scores_larkmoor_vci42"]:
        d = d.merge(pd.read_csv(inp / f"{f}.csv.gz"), on="row_id", how="left", validate="1:1")
    assert len(d) == 107791 and d.pet_id.nunique() == 49737
    assert d[["species", "inc_lc_mo", "twd_pp", "fs_freq", "gbm_exp_paid"]].notna().all().all()
    assert (d.vci.isna() == d.match_cd.eq("NM")).all()

    tri, link, cum = development(inp / "paid_development_2026-08.xlsx")
    age = AS_OF.year * 12 + AS_OF.month - d.period_end.dt.year * 12 - d.period_end.dt.month
    d["dev_month"] = age
    d["dev_factor"] = cum[age.clip(0, 12)]
    d["ult_usd"] = d.paid_usd * d.dev_factor

    d["age_band"] = np.select([d.age_mo < 12, d.age_mo < 60, d.age_mo < 108], ["0", "1-4", "5-8"], "9+")
    d["sigma"] = [SIGMA[s][a] for s, a in zip(d.species, d.age_band)]
    d["plan_factor"] = d.deductible.map(DED) * d.reimb_pct.map(REIMB)
    d["wt"] = d.pet_wt * d.exposure_yrs
    d["NB-2023"] = d.inc_lc_mo * 12
    d["TWD-26"] = d.twd_pp
    d["FS-26 uncorrected"] = d.fs_freq * np.exp(d.fs_sev_ln)
    d["FS-26"] = d["FS-26 uncorrected"] * np.exp(d.sigma ** 2 / 2)
    d["GBM v7"] = d.gbm_exp_paid / d.exposure_yrs
    d["vci_plan"] = d.vci * d.plan_factor
    d["trend"] = np.exp(0.116 * (d.period_start - CLEAN_FROM).dt.days / 365.25)
    d["new"] = d.enrol_date >= NEW_FROM
    return d, tri, link, cum


def freeze_at_quote(d):
    """Give every row the pet's first-policy-quarter score.  Only possible for pets whose first
    policy quarter is in HO-26, i.e. enrolled on or after 1 July 2025."""
    n = d[d.new].copy()
    first = n[n.policy_qtr == 1].set_index("pet_id")
    assert first.index.is_unique and set(n.pet_id) == set(first.index) and (n.term_no == 1).all()
    assert (first.prior12_clm_ct == 0).all()
    n["GBM v7 live history"] = n["GBM v7"]
    for c in ["NB-2023", "TWD-26", "FS-26", "FS-26 uncorrected", "GBM v7", "vci_plan", "trend", "age_band"]:
        n[c] = n.pet_id.map(first[c])
    return n


def add_larkmoor(z, scale=None):
    """Index x plan factors, scaled so the pets it can score average the same as NB-2023 does on
    those pets; NB-2023 for the rest.  No claims data is used in the scaling."""
    z = z.copy()
    k = z.vci_plan.notna()
    if scale is None:
        scale = np.average(z.loc[k, "NB-2023"], weights=z.wt[k]) / np.average(z.loc[k, "vci_plan"], weights=z.wt[k])
    z["Larkmoor"] = np.where(k, z.vci_plan * scale, z["NB-2023"])
    return z


# ------------------------------------------------------------------ measures
def measure(z, models, loss="ult_usd", power=P, b=B, seed=SEED):
    """Gini, share of deviance explained (after re-basing each model to the actual total) and
    predicted/actual; point value in row 0, bootstrap by pet in rows 1..b."""
    codes, _ = pd.factorize(z.pet_id)
    npet = codes.max() + 1
    rng = np.random.default_rng(seed)
    w = z.wt.to_numpy(float)
    L = (z[loss] * z.pet_wt).to_numpy(float)
    y = L / w
    pet = lambda v: np.bincount(codes, v, minlength=npet)
    sw, sL = pet(w), pet(L)
    ylog = pet(np.where(y > 0, L * np.log(np.where(y > 0, y, 1)), 0)) if power == 1 else pet(w * y ** (2 - power))
    prep = {}
    for m in models:
        s = z[m].to_numpy(float)
        o = np.argsort(s, kind="stable")
        ends = np.flatnonzero(np.append(np.diff(s[o]) > 0, True))          # ties share one point
        a = pet(L * np.log(s)) if power == 1 else pet(L * s ** (1 - power))
        c = pet(w * s) if power == 1 else pet(w * s ** (2 - power))
        prep[m] = (codes[o], w[o], L[o], ends, pet(w * s), a, c)
    gini = {m: np.empty(b + 1) for m in models}
    fit = {m: np.empty(b + 1) for m in models}
    level = {m: np.empty(b + 1) for m in models}

    def dev(W, T, Y, a, c, k):                                             # deviance of k x score
        if power == 1:
            return 2 * (Y - a - np.log(k) * T - T + k * c)
        q = power
        return 2 * (Y / ((1 - q) * (2 - q)) - k ** (1 - q) * a / (1 - q) + k ** (2 - q) * c / (2 - q))

    for i in range(b + 1):
        n = np.ones(npet) if i == 0 else np.bincount(rng.integers(0, npet, npet), minlength=npet).astype(float)
        W, T, Y = n @ sw, n @ sL, n @ ylog
        mean = T / W
        null = dev(W, T, Y, T * np.log(mean), W * mean, 1) if power == 1 else \
            dev(W, T, Y, T * mean ** (1 - power), W * mean ** (2 - power), 1)
        for m in models:
            co, wo, Lo, ends, sp, a, c = prep[m]
            no = n[co]
            cw = np.append(0, np.cumsum(no * wo)[ends]) / W
            cl = np.append(0, np.cumsum(no * Lo)[ends]) / T
            gini[m][i] = 1 - np.sum(np.diff(cw) * (cl[1:] + cl[:-1]))
            pred = n @ sp
            level[m][i] = pred / T
            fit[m][i] = 1 - dev(W, T, Y, n @ a, n @ c, T / pred) / null
    return gini, fit, level


ci = lambda v: [float(x) for x in np.percentile(v[1:], [2.5, 97.5])]


def summarise(z, models, best="FS-26", **kw):
    g, f, l = measure(z, models, **kw)
    out = {}
    for m in models:
        out[m] = dict(gini=g[m][0], gini_ci=ci(g[m]), fit=f[m][0], fit_ci=ci(f[m]), level=l[m][0], level_ci=ci(l[m]))
        if m != best:
            out[m].update(lead=g[best][0] - g[m][0], lead_ci=ci(g[best] - g[m]), p_ahead=float((g[best] > g[m])[1:].mean()),
                          fit_lead=f[best][0] - f[m][0], fit_lead_ci=ci(f[best] - f[m]), p_fit=float((f[best] > f[m])[1:].mean()))
    others = [m for m in models if m != best]
    out["_first"] = float(np.mean(np.all([g[best][1:] > g[m][1:] for m in others], axis=0)))
    out["_first_fit"] = float(np.mean(np.all([f[best][1:] > f[m][1:] for m in others], axis=0)))
    return out


def relativity(z, m):
    """Score re-based so the group total equals actual, as the engine's base loss cost does."""
    return z[m] * (z.ult_usd * z.pet_wt).sum() / (z[m] * z.wt).sum()


def bands(z, key, k):
    z = z.assign(_k=key).sort_values("_k", kind="stable")
    return z, np.minimum(((z.wt.cumsum() - z.wt / 2) / z.wt.sum() * k).astype(int), k - 1) + 1


def mean_by(z, v, by):
    return (v * z.wt).groupby(by).sum() / z.wt.groupby(by).sum()


def two_way(z, a, b, k=5):
    """Sort pets by how much higher a is than b; compare both with actual."""
    z = z.assign(ra=relativity(z, a), rb=relativity(z, b), act=z.ult_usd / z.exposure_yrs)
    z, q = bands(z, z.ra / z.rb, k)
    return pd.DataFrame({"pet_years": z.exposure_yrs.groupby(q).sum(), a: mean_by(z, z.ra, q), b: mean_by(z, z.rb, q),
                         "actual": mean_by(z, z.act, q)}).rename_axis("fifth").reset_index()


def cell_r2(z, models, min_py=100):
    """R2 the way Larkmoor computes theirs: breed x age-band averages, cells of min_py pet-years
    or more, weighted by pet-years.  Pets with no index are left out for every model."""
    z = z[z.vci_plan.notna()]
    out = {}
    row = row_r2(z, models)
    z = z.assign(cell=z.breed + "|" + z.age_band)
    py = z.exposure_yrs.groupby(z.cell).sum()
    z = z[z.cell.map(py) >= min_py]
    W = z.wt.groupby(z.cell).sum()
    A = (z.ult_usd * z.pet_wt).groupby(z.cell).sum() / W
    abar = np.average(A, weights=W)
    for m in models:
        C = (relativity(z, m) * z.wt).groupby(z.cell).sum() / W
        out[m] = dict(cells=int(len(A)), r2_cell=float(1 - (W * (A - C) ** 2).sum() / (W * (A - abar) ** 2).sum()),
                      r2_row=float(row[m][0]), r2_row_fs_minus_this=ci(row["FS-26"] - row[m]))
    return out


def row_r2(z, models, b=1000):
    """R2 one pet and one policy quarter at a time (exposure weighted, re-based), no cells dropped.
    Row 0 is the point value, the rest are bootstrap resamples of pets."""
    codes, _ = pd.factorize(z.pet_id)
    n, rng = codes.max() + 1, np.random.default_rng(SEED)
    w, y = z.wt.to_numpy(float), (z.ult_usd / z.exposure_yrs).to_numpy(float)
    pet = lambda v: np.bincount(codes, v, minlength=n)
    W, Y, YY = pet(w), pet(w * y), pet(w * y * y)
    S = {m: [pet(w * z[m].to_numpy() ** i * y ** j) for i, j in [(1, 0), (2, 0), (1, 1)]] for m in models}
    out = {m: np.empty(b + 1) for m in models}
    for i in range(b + 1):
        u = np.ones(n) if i == 0 else np.bincount(rng.integers(0, n, n), minlength=n)
        tw, ty, tyy = u @ W, u @ Y, u @ YY
        for m in models:
            p, pp, py = (u @ v for v in S[m])
            k = ty / p
            out[m][i] = 1 - (tyy - 2 * k * py + k * k * pp) / (tyy - ty * ty / tw)
    return out


# ------------------------------------------------------------------ run
def analyse(inp):
    d, tri, link, cum = load(inp)
    new = add_larkmoor(freeze_at_quote(d))
    main = add_larkmoor(new[new.enrol_date >= CLEAN_FROM])
    book = add_larkmoor(d)
    R = {"main_rows": len(main), "main_pets": int(main.pet_id.nunique()), "main_py": main.exposure_yrs.sum(),
         "main_claims": int(main.clm_ct.sum()), "main_lc": (main.ult_usd * main.pet_wt).sum() / main.wt.sum(),
         "nm_share_new": float(main.drop_duplicates("pet_id").vci_plan.isna().mean()),
         "zero_share": float((main.paid_usd == 0).mean()),
         "dev_uplift_main": main.ult_usd.sum() / main.paid_usd.sum(),
         "dev_uplift_book": (d.ult_usd * d.pet_wt).sum() / (d.paid_usd * d.pet_wt).sum(), "link": link.tolist(), "cum": cum.tolist()}
    nm = main.vci_plan.isna()
    lc = lambda z: (z.ult_usd * z.pet_wt).sum() / z.wt.sum()
    R["nm_lc"], R["matched_lc"] = lc(main[nm]), lc(main[~nm])
    R["main"] = summarise(main, MODELS)

    # level
    late = add_larkmoor(d[d.period_start >= CLEAN_FROM])
    first_term = add_larkmoor(d[d.term_no == 1])
    R["level"] = {}
    for name, z in [("Whole book, all of HO-26", book), ("Whole book, quarters starting Oct 2025 - Mar 2026", late),
                    ("First-term rows, scores as delivered", first_term), ("New customers since 1 Oct 2025, score at quote", main)]:
        g, f, l = measure(z, [m for m in MODELS if m != "Larkmoor"], b=1000)
        R["level"][name] = {"actual_usd": (z.ult_usd * z.pet_wt).sum(), "paid_usd": (z.paid_usd * z.pet_wt).sum(), "pet_years": z.wt.sum(),
                            "models": {m: dict(pred_usd=(z[m] * z.wt).sum(), ci=ci(l[m])) for m in l}}
    R["vci_mean_book"] = float(np.average(d.vci[d.vci.notna()], weights=d.wt[d.vci.notna()]))

    # does another reasonable choice change the answer?
    S = []
    def chk(label, z, models=MODELS, **kw):
        s = R["main"] if label == "Main test" else summarise(z, models, b=1000, **kw)
        S.append(dict(check=label, pets=int(z.pet_id.nunique()), **{m: s[m]["gini"] if m in s else None for m in MODELS},
                      **{m + " fit": s[m]["fit"] if m in s else None for m in MODELS}, p_first=s["_first"], p_first_fit=s["_first_fit"]))
    chk("Main test", main)
    chk("First policy quarter only", add_larkmoor(main[main.policy_qtr == 1]))
    chk("Second policy quarter only", add_larkmoor(main[main.policy_qtr == 2]))
    chk("Claims as paid to date, no development", main, loss="paid_usd")
    chk("Only quarters with 4+ months of payments", add_larkmoor(main[main.dev_month >= 4]))
    chk("Paid per row limited to $10,000", main.assign(ult_usd=main.ult_usd.clip(upper=10000)))
    chk("Fit measure with Poisson deviance (the GBM's own objective)", main, power=1)
    chk("Fit measure with Tweedie power 1.9", main, power=1.9)
    chk("FS-26 without the average-claim correction", main.assign(**{"FS-26": main["FS-26 uncorrected"]}))
    chk("TWD-26 with its calendar trend removed", main.assign(**{"TWD-26": main["TWD-26"] / main.trend}))
    k = main.vci_plan.notna()
    best = (main.ult_usd * main.pet_wt)[k].sum() / (main.vci_plan * main.wt)[k].sum() * (main["NB-2023"] * main.wt)[~k].sum() / (main.ult_usd * main.pet_wt)[~k].sum()
    chk("Larkmoor scaled with hindsight to actual claims", add_larkmoor(main, best))
    chk("Only pets Larkmoor can score", main[k])
    chk("Dogs only", add_larkmoor(main[main.species == "Dog"]))
    chk("Cats only", add_larkmoor(main[main.species == "Cat"]))
    chk("Pets enrolled Jul 2025 - Mar 2026 (GBM has seen Jul-Sep claims)", new)
    chk("Same pets, quarters from Oct 2025 (GBM has seen some pets' first quarter)", add_larkmoor(new[new.period_start >= CLEAN_FROM]))
    chk("All first-term rows, scores as delivered, GBM left out", first_term, [m for m in MODELS if m != "GBM v7"])
    R["checks"] = S

    # what claims history is worth to the GBM, and the renewal side
    R["history"] = summarise(main.assign(**{"GBM v7": main["GBM v7 live history"]}), ["FS-26", "GBM v7"], b=1000)
    q1 = new[new.policy_qtr == 1]
    R["gbm_seen"] = {n: {m: measure(z, [m], b=0)[0][m][0] for m in ["GBM v7", "FS-26"]} | {"pets": len(z)} for n, z in
                     [("Enrolled Jul-Sep 2025 (GBM was fitted on these rows)", q1[q1.enrol_date < CLEAN_FROM]),
                      ("Enrolled Oct 2025 - Mar 2026 (GBM has not seen them)", q1[q1.enrol_date >= CLEAN_FROM])]}
    ren = d[(d.term_no > 1) & (d.policy_qtr == 1) & (d.period_start >= CLEAN_FROM)]
    R["renewal"] = summarise(ren, ["FS-26", "GBM v7"], b=1000)
    R["renewal_pets"] = int(ren.pet_id.nunique())

    # Larkmoor's yardstick applied to everyone
    R["r2"] = {"New customers, score at quote (main test)": cell_r2(main, MODELS), "All of HO-26": cell_r2(book, MODELS)}
    R["r2_min50"] = cell_r2(main, MODELS, 50)

    # pictures of fit
    T = {"two_way": pd.concat([two_way(main, "FS-26", m).rename(columns={m: "rival"}).assign(rival_model=m) for m in MODELS[1:]])}
    dec, top = [], {}
    for m in MODELS:
        z, q = bands(main, main[m], 10)
        dec.append(pd.DataFrame({"model": m, "predicted": mean_by(z, relativity(z, m), q), "actual": mean_by(z, z.ult_usd / z.exposure_yrs, q)}).rename_axis("tenth").reset_index())
        loss = (z.ult_usd * z.pet_wt)
        top[m] = float(loss[q >= 9].sum() / loss.sum())
    T["tenths"], R["top20"] = pd.concat(dec), top

    seg = []
    for lab, col in [("Age at quote", "age_band"), ("Species", "species"), ("State", "state"), ("Deductible", "deductible"),
                     ("Breed group", "breed_group"), ("Policy quarter", "policy_qtr")]:
        for zname, z in (("main", main), ("all_new", new)):
            act = (z.ult_usd * z.pet_wt).groupby(z[col]).sum()
            o = pd.DataFrame({"pet_years": z.exposure_yrs.groupby(z[col]).sum(), "actual": act / z.wt.groupby(z[col]).sum()})
            for m in MODELS:
                o[m] = act / (relativity(z, m) * z.wt).groupby(z[col]).sum()
            seg.append(o.rename_axis("group").reset_index().assign(split=lab, sample=zname))
    T["segments"] = pd.concat(seg)
    # interval for FS-26 on older pets
    old = main[main.age_band == "9+"]
    rng, k_all = np.random.default_rng(SEED), relativity(main, "FS-26")
    pp = pd.DataFrame({"a": old.ult_usd * old.pet_wt, "p": k_all[old.index] * old.wt}).groupby(old.pet_id).sum().to_numpy()
    R["old_fs_ae"] = [pp[:, 0].sum() / pp[:, 1].sum()] + np.percentile([(lambda s: s[0] / s[1])(pp[rng.integers(0, len(pp), len(pp))].sum(0)) for _ in range(2000)], [2.5, 97.5]).tolist()
    R["old_pets"], R["old_share_claims"] = len(pp), pp[:, 0].sum() / (main.ult_usd * main.pet_wt).sum()
    oldb = book[book.age_band == "9+"]
    R["old_fs_ae_book"] = (oldb.ult_usd * oldb.pet_wt).sum() / (relativity(book, "FS-26")[oldb.index] * oldb.wt).sum()

    # is the average-claim correction right?  single-claim rows: actual mean / exp(fs_sev_ln)
    one = d[d.clm_ct == 1]
    T["claim_spread"] = pd.DataFrame([dict(species=s, age_band=a, claims=len(x), card_sd=x.sigma.iloc[0],
        holdout_sd=float(np.std(np.log(x.paid_usd) - x.fs_sev_ln, ddof=1)), card_factor=float(np.exp(x.sigma.iloc[0] ** 2 / 2)),
        holdout_factor=x.paid_usd.sum() / np.exp(x.fs_sev_ln).sum()) for (s, a), x in one.groupby(["species", "age_band"])])

    # reproduce the 29 September draft, to show where it came from
    dr = []
    for m, s in [("NB-2023", d["NB-2023"]), ("TWD-26", d["TWD-26"]), ("FS-26", d["FS-26 uncorrected"]), ("GBM v7", d["GBM v7"]), ("Larkmoor", d.vci)]:
        k = s.notna(); p = (s * d.exposure_yrs)[k]; y = d.paid_usd[k]
        p = p * (y.sum() / p.sum() if m == "Larkmoor" else 1); e = y - p
        dr.append(dict(model=m, rows=int(k.sum()), mae=e.abs().mean(), rmse=(e ** 2).mean() ** .5, r2=1 - (e ** 2).sum() / ((y - y.mean()) ** 2).sum()))
    T["draft"] = pd.DataFrame(dr)
    R["mae_zero"] = float(d.paid_usd.mean())              # MAE of a model that predicts $0 for every pet
    T["triangle"] = tri
    return R, T


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("rerun"))
    a = ap.parse_args()
    (a.out / "tables").mkdir(parents=True, exist_ok=True)
    R, T = analyse(a.inputs)
    (a.out / "results.json").write_text(json.dumps(R, indent=1, default=float))
    for k, v in T.items():
        v.to_csv(a.out / "tables" / f"{k}.csv", index=False)
    try:
        from build_scorecard import figure, workbook
    except ImportError:
        print("build_scorecard.py not found next to this script: numbers written, workbook and figure skipped")
        return
    figure(R, T, a.out / "fig_memo.png")
    workbook(R, T, a.out / "loss_cost_scorecard.xlsx")


if __name__ == "__main__":
    main()
