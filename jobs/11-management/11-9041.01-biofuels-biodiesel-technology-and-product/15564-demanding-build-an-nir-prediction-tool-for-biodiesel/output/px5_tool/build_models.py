"""Builds px5_models.json from the bench library, its GC results and the PX-5 scans that have GC.

    python build_models.py INPUT_FOLDER [--report PREFIX]

INPUT_FOLDER holds bench_library_spectra.csv, bench_library_reference.xlsx,
atline_scans_aug-nov_2026.csv and px5_sample_log.xlsx. Takes a few minutes.
Needs scikit-learn in addition to what px5_predict.py needs. Operators do not need to run this.
"""
import argparse
import json
import os
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from sklearn.cross_decomposition import PLSRegression
from sklearn.model_selection import GroupKFold
import px5_core as c

PROPS = ["bound", "meoh", "water"]
# PLS factors, set on the bench library alone by cross-validation with whole runs held out
FACTORS = {"low": {"bound": 6, "meoh": 4, "water": 7}, "R1": {"bound": 5, "meoh": 3, "water": 5}}
N_DIRECTIONS = 4          # instrument / cell-fill directions taken out
N_PC = 6                  # principal components in the spectrum check
SERVICE = pd.Timestamp("2026-11-17")


def load(folder):
    f = lambda n: os.path.join(folder, n)
    b = pd.read_csv(f("bench_library_spectra.csv"))
    wn = b.columns[4:].astype(float).to_numpy()
    bench = b.iloc[:, 4:].to_numpy(float)
    ref = pd.read_excel(f("bench_library_reference.xlsx"))
    ref.columns = ["id", "run", "stage", "date", "feed", "mg", "dg", "tg", "fg", "tot", "meoh", "water",
                   "acid", "gcseq", "analyst"]
    ids = list(dict.fromkeys(b.sample_id))
    bench = np.array([bench[(b.sample_id == i).to_numpy()].mean(0) for i in ids])
    ref = ref.set_index("id", drop=False).loc[ids].reset_index(drop=True)
    info, A = c.read_scans(f("atline_scans_aug-nov_2026.csv"))
    log = c.read_log(f("px5_sample_log.xlsx"))
    log = log[log.tot.notna()].reset_index(drop=True)
    for d in (ref, log):
        d["bound"] = d.tot - d.fg
    return wn, bench, ref, info, A, log


def fit_transfer(wn, bench, px, pairs):
    """Shift, slit width, path ratio and stray light that turn bench scans into PX-5 scans."""
    m = ((c.WL >= 1130) & (c.WL <= 1690)) | ((c.WL >= 1800) & (c.WL <= 2184))
    T = np.c_[np.ones(len(c.WL)), (c.WL - 1600) / 500][m]
    H = np.eye(m.sum()) - T @ np.linalg.pinv(T)
    stray = 0.0020        # analyzer specification: below 0.2 %; little effect outside 1680-1810 nm

    def miss(p):
        return np.concatenate([H @ (px[j] - c.bench_to_px5(wn, bench[i], *p, stray))[m] for i, j in pairs])

    r = least_squares(miss, [0.4, 10.0, 2.5], x_scale=[0.1, 0.1, 0.01])
    return [float(v) for v in r.x] + [stray], float(1000 * np.std(miss(r.x)))


class Data:
    """Everything on the PX-5 scale, ready for fitting with or without one run."""

    def __init__(self, folder):
        wn, bench, self.L, info, A, self.X = load(folder)
        cs = (info.sample_id == c.CHECK).to_numpy()
        self.cs2 = A[cs & (info.scanned_at < SERVICE).to_numpy()].mean(0)
        self.states = c.cs2_states(info, A, self.cs2)
        S = A.copy()
        for i in np.where(~cs)[0]:
            s = c.state_for(self.states, info.scanned_at.iloc[i])
            if s is not self.states[0]:
                S[i] = c.to_reference(A[i], s["shift"], s["path"])
        self.raw = A
        good = S[:, c.PEAK].max(1) > c.BUBBLE_AU
        self.fills = [S[(info.sample_id == i).to_numpy() & good] for i in self.X.id]
        self.fills_raw = [A[(info.sample_id == i).to_numpy() & good] for i in self.X.id]
        px = np.array([f.mean(0) for f in self.fills])
        lib_ix = {i: k for k, i in enumerate(self.L.id)}
        self.pairs = [(lib_ix[i], j) for j, i in enumerate(self.X.id) if i in lib_ix]
        self.transfer, self.transfer_rms = fit_transfer(wn, bench, px, self.pairs)
        sim = np.array([c.bench_to_px5(wn, x, *self.transfer) for x in bench])
        from scipy.signal import savgol_filter
        self.ch = savgol_filter(sim.mean(0), 15, 2, deriv=1)[c.CH]
        self.fl, self.fx = c.features(sim, self.ch), c.features(px, self.ch)

    def without(self, run=None):
        """Feature matrices and fill directions, using nothing from the named run."""
        pr = [(i, j) for i, j in self.pairs if self.X.run[j] != run]
        D = np.array([self.fx[j] - self.fl[i] for i, j in pr]); off = D.mean(0)
        R = []
        for j, f in enumerate(self.fills):
            if len(f) == 2 and self.X.run[j] != run:
                z = c.features(f, self.ch); R.append((z[1] - z[0]) / 2)
        V = np.linalg.svd(np.r_[D - off, np.array(R)], full_matrices=False)[2][:N_DIRECTIONS]
        return c.project(self.fl + off, V), c.project(self.fx, V), V, off


def is_group(d, g):
    return ((d.stage == "R1") if g == "R1" else (d.stage != "R1")).to_numpy()


def pls(P, y, n):
    m = PLSRegression(n_components=n, scale=False, max_iter=2000).fit(P, y)
    b = np.ravel(m.coef_)
    if b.size != P.shape[1]:
        raise RuntimeError("unexpected coefficient shape")
    return b, float(np.mean(y) - P.mean(0) @ b)


def free_rules(L, X):
    """Free glycerin is not measured. It is only needed to turn bound into total glycerin.
    Decant-first (and all R1): line on methanol, by stage. Strip-first after the stripper: mean."""
    out = {}
    both = pd.concat([L.assign(seq="DF"), X[~X.id.isin(L.id)]], ignore_index=True)
    for st in ("R1", "R2", "FP"):
        q = both[(both.stage == st) & ((both.seq == "DF") | (st == "R1"))]
        A = np.c_[np.ones(len(q)), q.meoh.astype(float)]
        y = q.fg.to_numpy(float)
        k = np.linalg.lstsq(A, y, rcond=None)[0]
        out[st + "/DF"] = dict(a=float(k[0]), b=float(k[1]), sd=float(np.sqrt(((y - A @ k) ** 2).sum() / (len(y) - 2))),
                               df=int(q.run.nunique() - 2))
        if st == "R1":
            out["R1/SF"] = out["R1/DF"]
            continue
        s = X[(X.stage == st) & (X.seq == "SF")]
        n = s.run.nunique()
        if n >= 2:
            rm = s.groupby("run").fg.mean()
            within = s.fg - s.run.map(rm)
            vw = (within ** 2).sum() / max(len(s) - n, 1)
            out[st + "/SF"] = dict(a=float(rm.mean()), b=0.0, sd=float(np.sqrt(rm.var(ddof=1) * (1 + 1 / n) + vw)), df=int(n - 1))
    return out


def leave_run_out(D):
    """Each PX-5 run predicted by models that never saw it, on either instrument."""
    X, L = D.X, D.L
    out = pd.DataFrame({p: np.nan for p in PROPS}, index=X.index)
    out["tot"] = np.nan; out["q"] = np.nan; out["t"] = np.nan
    for run in X.run.unique():
        pl, px, V, off = D.without(run)
        for g in ("low", "R1"):
            tl = is_group(L, g) & (L.run != run).to_numpy()
            tx = is_group(X, g) & (X.run != run).to_numpy(); te = is_group(X, g) & (X.run == run).to_numpy()
            T = np.r_[pl[tl], px[tx]]
            for p in PROPS:
                b, a = pls(T, np.r_[L[p][tl], X[p][tx]].astype(float), FACTORS[g][p])
                out.loc[te, p] = px[te] @ b + a
            mu, ld, var = pca(T)
            out.loc[te, "q"], out.loc[te, "t"] = distances(px[te], mu, ld, var)
        rules = free_rules(L[L.run != run], X[X.run != run])
        te = (X.run == run).to_numpy()
        out.loc[te, "tot"] = c.total_from(out.bound[te], out.meoh[te], X.stage[te], X.seq[te], rules)
    return out


def library_cv(D, folds=10):
    """Bench library only, whole runs held out. Used to set the factors."""
    pl, px, V, off = D.without(None)
    L = D.L; res = {}; pred = pd.DataFrame(np.nan, index=L.index, columns=PROPS)
    qt = np.full((len(L), 2), np.nan)
    for g in ("low", "R1"):
        ix = np.where(is_group(L, g))[0]
        for p in PROPS:
            y = L[p].to_numpy(float); res[g + "/" + p] = []
            for n in range(1, 11):
                o = np.zeros(len(ix))
                for tr, te in GroupKFold(folds).split(ix, groups=L.run.to_numpy()[ix]):
                    b, a = pls(pl[ix[tr]], y[ix[tr]], n); o[te] = pl[ix[te]] @ b + a
                res[g + "/" + p].append(float(np.sqrt(np.mean((o - y[ix]) ** 2))))
                if n == FACTORS[g][p]:
                    pred.loc[ix, p] = o
        for tr, te in GroupKFold(folds).split(ix, groups=L.run.to_numpy()[ix]):
            mu, ld, var = pca(pl[ix[tr]]); qt[ix[te]] = np.array(distances(pl[ix[te]], mu, ld, var)).T
    pred["q"], pred["t"] = qt[:, 0], qt[:, 1]
    return res, pred


def pca(T):
    mu = T.mean(0)
    u, s, v = np.linalg.svd(T - mu, full_matrices=False)
    return mu, v[:N_PC], s[:N_PC] ** 2 / (len(T) - 1)


def distances(P, mu, ld, var):
    z = P - mu; t = z @ ld.T
    return ((z - t @ ld) ** 2).sum(1), (t ** 2 / var).sum(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder"); ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "px5_models.json"))
    ap.add_argument("--report")
    a = ap.parse_args()
    D = Data(a.folder); X, L = D.X, D.L
    print("CS-2 states:", [(str(s["start"].date()), round(s["shift"], 3), round(s["path"], 4), s["n"]) for s in D.states])
    print("Bench to PX-5: shift, slit, path ratio, stray =", np.round(D.transfer, 4), " misfit mAU", round(D.transfer_rms, 2))
    cv, lp = library_cv(D)
    for k, v in cv.items():
        print("library, runs held out", k, np.round(v, 4 if "water" not in k else 1))
    lo = leave_run_out(D)

    # Error of each figure: root mean square difference from GC with whole runs held out, worked out
    # twice (PX-5 runs; bench library) and the larger one kept. Degrees of freedom = runs - 1.
    rules = free_rules(L, X)
    lp["tot"] = c.total_from(lp.bound, lp.meoh, L.stage, ["DF"] * len(L), rules)
    err = {}

    def rms(d, pred, p, q):
        e = (pred[p] - d[p])[q].astype(float)
        return dict(rmse=float(np.sqrt((e ** 2).mean())), bias=float(e.mean()), n=int(q.sum()), runs=int(d.run[q].nunique()))

    def keep(key, p, qx, ql):
        x, l = rms(X, lo, p, qx), rms(L, lp, p, ql)
        w = x if x["rmse"] >= l["rmse"] else l
        err.setdefault(key, {})[p] = dict(s=w["rmse"], df=w["runs"] - 1, px5=x, library=l)
        print(key, p, "PX-5 %.4f (bias %.4f, n %d)  library %.4f (n %d)" % (x["rmse"], x["bias"], x["n"], l["rmse"], l["n"]))

    for st in ("R1", "R2", "FP"):
        for p in ("bound", "tot", "water"):
            keep(st, p, (X.stage == st).to_numpy(), (L.stage == st).to_numpy())
    # methanol error grows with methanol, so it is split at 0.5 mass % and not by stage
    keep("R1", "meoh", (X.stage == "R1").to_numpy(), (L.stage == "R1").to_numpy())
    nr1x, nr1l = (X.stage != "R1").to_numpy(), (L.stage != "R1").to_numpy()
    keep("methanol below 0.5", "meoh", nr1x & (X.meoh < 0.5).to_numpy(), nr1l & (L.meoh < 0.5).to_numpy())
    keep("methanol above 0.5", "meoh", nr1x & (X.meoh >= 0.5).to_numpy(), nr1l & (L.meoh >= 0.5).to_numpy())
    # strip-first, after the stripper: free glycerin is an allowance from few runs, so its error is added
    for st in ("R2", "FP"):
        b, f = err[st]["bound"], rules[st + "/SF"]
        v1, v2 = b["s"] ** 2, f["sd"] ** 2
        err[st]["tot_SF"] = dict(s=float(np.sqrt(v1 + v2)), df=float((v1 + v2) ** 2 / (v1 ** 2 / b["df"] + v2 ** 2 / f["df"])))
        print(st, "tot strip-first", err[st]["tot_SF"])

    pl, px, V, off = D.without(None)
    models, outl = {}, {}
    for g in ("low", "R1"):
        tl, tx = is_group(L, g), is_group(X, g)
        T = np.r_[pl[tl], px[tx]]; models[g] = {}
        for p in PROPS:
            b, i = pls(T, np.r_[L[p][tl], X[p][tx]].astype(float), FACTORS[g][p])
            models[g][p] = dict(factors=FACTORS[g][p], intercept=i, coef=[float(v) for v in b])
        mu, ld, var = pca(T)
        outl[g] = dict(mean=mu.tolist(), loadings=ld.tolist(), var=var.tolist(),
                       q_limit=float(1.25 * max(lp.q[tl].max(), lo.q[tx].max())), t_limit=float(1.25 * max(lp.t[tl].max(), lo.t[tx].max())))
        print(g, "spectrum check: library q max, PX-5 q max, t max, t max", lp.q[tl].max(), lo.q[tx].max(), lp.t[tl].max(), lo.t[tx].max())
    feeds = sorted({f for t in list(L.feed) + list(X.feed) for f in c.feed_codes(t)})
    print(rules)
    out = dict(built_from=dict(bench_samples=len(L), bench_runs=int(L.run.nunique()), px5_samples=len(X), px5_runs=int(X.run.nunique())),
               feeds=feeds, cs2_reference=D.cs2.tolist(), ch_reference=D.ch.tolist(), fill_directions=V.tolist(), models=models,
               outlier=outl, errors=err, free_glycerin_rule=rules, transfer=D.transfer,
               limits=dict(R2=dict(tot=0.240), FP=dict(tot=0.240, fg=0.020, meoh=0.20, water=500), R1_tolerance=0.15),
               strip_first_fp_fg=[float(X.fg[q].min()), float(X.fg[q].max())] if (q := ((X.stage == "FP") & (X.seq == "SF"))).any() else None)
    with open(a.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh)
    print("written", a.out)
    if a.report:
        lo.columns = ["nir_" + k for k in lo.columns]; lp.columns = ["nir_" + k for k in lp.columns]
        pd.concat([X, lo], axis=1).to_csv(a.report + "_px5_runs_held_out.csv", index=False)
        pd.concat([L, lp], axis=1).to_csv(a.report + "_library_runs_held_out.csv", index=False)
    return D, lo, lp


if __name__ == "__main__":
    main()
