# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## method\_note.docx

[Open the file](output/method_note.docx) · Word document, 233 KB

Delray Fuels Laboratory for Huron Ester Works, PO 26-1187. December 10, 2026. For the plant manager; Tammy Weaver, QA; and Hector Contreras, Process Development.

**The PX-5 can take over about 45 % of the GC samples, not two-thirds.** Of the 60 samples in the last three weeks, NIR settles 28 under the rule in PP-014. With only 12 runs to judge from, the long-run share could lie between 35 and 58 %. At \$210 a sample, 45 % saves about \$5,700 on every 60 samples.

**It gives three properties, not four.** Total glycerin, methanol and water are usable. Free glycerin is not measured, so every finished lot still needs GC.

**The strip-first trial has a product problem that needs attention before any change to testing.** All three strip-first lots with GC results failed free glycerin, at 0.058, 0.047 and 0.039 mass % against a limit of 0.020. NIR cannot see this.

#### 1. Which tests can stop and which must stay

| **Stage**           | **GC from now on**                                                            | **Last three weeks: samples** | **No GC needed** | **Still to GC**      |
|---------------------|-------------------------------------------------------------------------------|-------------------------------|------------------|----------------------|
| R1                  | Stop, except on a feed the tool does not know                                 | 12                            | 11               | 1                    |
| R2                  | Stop when NIR total glycerin is clearly below or above 0.240. GC for the rest | 36                            | 16               | 19, and 1 rescan     |
| Finished ester (FP) | Keep on every lot, unless NIR already shows it failing                        | 12                            | 1                | 11                   |
| **All**             |                                                                               | **60**                        | **28 (47 %)**    | **31, and 1 rescan** |

The count covers the 12 runs sampled from November 19 to December 4: three strip-first runs and one on coconut oil (F-09). The one finished lot that NIR failed will need a fresh FP sample after rework, which is why we say 45 % and not 47 %.

**Why two-thirds is out of reach today.** Finished ester and the coconut run are 16 of the 60 samples, and NIR can release none of them. To reach two-thirds, NIR would have to settle 29 of the other 33 R2 samples. It settles 16, because about half of the R2 samples are too close to 0.240.

**Finished ester stays on GC for two reasons.** The free glycerin limit of 0.020 cannot be judged by NIR. The ester is also sold to ASTM D6751, which names a GC method (D6584) for free and total glycerin, and QA puts these results on the certificate. The same vial gives methanol and water, so keep all four tests.

#### 2. How far off it can be

The figures below are 95 % uncertainties against GC. Each comes from predicting whole runs that were left out of the models. We did this on the 12 PX-5 runs that have GC and on the 46-run bench library, and kept the larger error.

| **Property**           | **R1**       | **R2**                         | **Finished ester**            |
|------------------------|--------------|--------------------------------|-------------------------------|
| Total glycerin, mass % | ± 0.12       | ± 0.053 (strip-first ± 0.060)  | ± 0.051 (strip-first ± 0.055) |
| Methanol, mass %       | ± 0.17       | ± 0.13 above 0.5; ± 0.06 below | ± 0.06                        |
| Water, ppm             | ± 134        | ± 92                           | ± 65                          |
| Free glycerin          | Not reported | Not reported                   | Not reported                  |

R1 needs total glycerin to ± 0.15, so NIR meets it. For R2, the one-sided rule gives a margin of 0.044. **NIR passes a batch at 0.196 or below, fails it above 0.284, and leaves the rest to GC.** Strip-first batches use 0.191 and 0.289.

We tested that rule on R2 samples the models had not seen. On the PX-5 it decided 18 of 36, with no wrong call. On the bench library it decided 73 of 138, with one wrong call: a good batch at 0.233 was sent back. No off-limit batch was passed in either set.

(picture)

*Left: each point was predicted without any sample from its own run. Right: PX-5 runs since October 6. A free glycerin model that works on decant-first runs reads strip-first samples as clean.*

Most of the total glycerin error is shared by all samples of a run. If NIR reads high on one R2 sample, it will read high on the next as well. A rescan does not remove it.

#### 3. Why free glycerin drops out although Norcross found R² above 0.9

In all runs up to November, free glycerin rose and fell with methanol. The Norcross model learned that link. Methanol from GC alone predicts R2 free glycerin to 0.0086 mass %; the full spectrum does no better, at 0.0085. In strip-first runs the methanol is gone before the glycerin settles, and the link breaks. A model built on the library reads 0.009 to 0.016 in strip-first R2 samples that hold 0.069 to 0.091 by GC.

R² is also the wrong yardstick here. It compares the error with the whole range, from 0.1 % in finished ester to 2.6 % at R1. The decision depends on the error near 0.240.

Total glycerin includes free glycerin, so the tool adds an allowance for it. The allowance follows methanol in decant-first runs. In strip-first R2 samples it is a fixed 0.081 mass %, from three runs. **The sequence on the sample log must therefore be right.** Logging a strip-first run as decant-first would lower R2 total glycerin by about 0.07 and could pass a bad batch.

#### 4. How the tool works

- **Checks the analyzer.** CS-2 scans give the wavelength offset and cell path, and every sample scan is corrected for both. The November 17 service moved the wavelength by 0.44 nm and shortened the path by 2 %. Both were inside tolerance, but without the correction NIR would read total glycerin 0.07 to 0.11 too high.

- **Checks the scan.** Scans with bubbles are dropped. If one good scan is left, it is used. If none is left, the code is RESCAN.

- **Checks the sample.** A feed or spectrum outside the calibration goes to GC. Coconut spectra lie far outside, so no figures are given for run 26-076.

- **Predicts.** Partial least squares models use 230 bench samples, converted to what the PX-5 would read, and 60 PX-5 samples. The strongest C-H band (1680 to 1810 nm) is left out because it exceeds the linear range in a 5 mm cell.

- **Decides.** It compares each figure and its one-sided 95 % margin with the PP-014 limits for that stage.

#### 5. Results for November 30 to December 4

Of the 50 samples, 9 are NIR-REPORT, 5 NIR-PASS, 9 NIR-FAIL, 26 GC and 1 RESCAN. Three need attention now:

- **26-077-FP fails on methanol,** at 0.33 ± 0.06 against 0.20. The log shows that the dryer vacuum pump tripped on this lot.

- **26-073-FP and 26-078-FP are strip-first.** Hold both lots out of the sales tank until GC reports free glycerin. The status of earlier strip-first lots 26-065, 26-066 and 26-069 should also be checked, since all three were above the limit.

#### 6. What could go wrong, and what would raise the share

- **Evidence since the service is thin.** Only runs 26-068 and 26-069 have GC. All ten total glycerin figures fell within the stated uncertainty. The 26 vials going to GC now are the first blind check, so please send them all.

- **Use finished ester as a standing check.** Every lot goes to GC anyway. If NIR and GC total glycerin differ by more than 0.055 on an FP sample, stop NIR release until it is explained.

- **Titrate acid number once per run.** It tracks the shared run error. In the bench library, adding it cut the R2 margin from 0.044 to 0.030 and raised the R2 samples NIR can settle from 53 to 67 %. That would bring your share to about 55 %. It has not been tested on the PX-5, and the log has no acid numbers yet.

- **Calibrate coconut oil.** Send every F-09 sample to GC for now. We would want at least three or four runs before adding it.

- **Rebuild after more strip-first runs.** The allowance rests on three. If the sequence changes to cure the free glycerin, it must be set again.

**One item for QA, outside this job.** In the bench library, 22 of the 46 finished esters have an acid number above 0.50 mg KOH/g, the ASTM D6751 limit. PP-014 does not list acid number among the finished-ester limits.

## px5\_tool/build\_models.py

[Open the file](output/px5_tool/build_models.py) · Python code, 13 KB

```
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
```

## px5\_tool/px5\_core.py

[Open the file](output/px5_tool/px5_core.py) · Python code, 8 KB

```
"""Shared routines for the PX-5 tool: reading files, standardising scans, prediction.

Used by px5_predict.py (daily use) and build_models.py (model building).
Needs only numpy, scipy, pandas and openpyxl.
"""
import json
import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline
from scipy.ndimage import convolve1d
from scipy.optimize import least_squares
from scipy.signal import savgol_filter

WL = np.arange(1100, 2201, 2).astype(float)          # PX-5 wavelength axis, nm

# Wavelengths used by the models. 1680-1810 nm is left out: the C-H band there is above 2 AU in
# the 5 mm cell, beyond the linear range of the analyzer and flattened by stray light.
USED = ((WL >= 1330) & (WL <= 1680)) | ((WL >= 1810) & (WL <= 2180))
CS2_FIT = ((WL >= 1110) & (WL <= 1680)) | ((WL >= 1800) & (WL <= 2190))
CH = (WL >= 1150) & (WL <= 1250)                      # C-H band used to scale for path length
PEAK = (WL >= 1715) & (WL <= 1735)                    # strongest C-H band, used to find bubbles

BUBBLE_AU = 2.3      # a full 5 mm cell gives 2.5 to 2.6 AU here; scans with bubbles give 1.4 to 1.7
CHECK = "CS-2"


# ---------------------------------------------------------------- reading
def read_scans(path):
    """PX-5 export -> (table of scan details, absorbance matrix)."""
    d = pd.read_csv(path)
    need = ["scan_id", "sample_id", "scan_no", "scanned_at"]
    miss = [c for c in need if c not in d.columns]
    if miss:
        raise ValueError("The scan file has no column " + ", ".join(miss) + ".")
    cols = [str(int(w)) for w in WL]
    if any(c not in d.columns for c in cols):
        raise ValueError("The scan file does not hold absorbance at 1100 to 2200 nm, every 2 nm.")
    info = d[need].copy()
    info["sample_id"] = info["sample_id"].astype(str).str.strip()
    info["scanned_at"] = pd.to_datetime(info["scanned_at"])
    return info, d[cols].to_numpy(float)


def read_log(path):
    """Sample log -> one table, all sheets together, short column names."""
    names = {"sample id": "id", "run": "run", "stage": "stage", "feed": "feed", "sequence": "seq",
             "gc total": "tot", "gc free": "fg", "methanol": "meoh", "water": "water",
             "cell temp": "temp", "remarks": "remarks"}
    out = []
    for _, d in pd.read_excel(path, sheet_name=None).items():
        ren = {}
        for c in d.columns:
            for k, v in names.items():
                if str(c).strip().lower().startswith(k):
                    ren[c] = v
        d = d.rename(columns=ren)
        if {"id", "run", "stage", "feed", "seq"} <= set(d.columns):
            out.append(d[[c for c in names.values() if c in d.columns]])
    if not out:
        raise ValueError("No sheet of the sample log has Sample ID, Run, Stage, Feed and Sequence.")
    d = pd.concat(out, ignore_index=True)
    d = d[d["id"].notna()].copy()
    for c in ("id", "run", "stage", "feed", "seq"):
        d[c] = d[c].fillna("").astype(str).str.strip()
    return d


def feed_codes(text):
    """'F-02 70 / F-09 30' -> ['F-02', 'F-09']"""
    return [p.split()[0] for p in str(text).split("/") if p.strip()]


# ---------------------------------------------------------------- check standard CS-2
def fit_cs2(x, ref):
    """Shift (nm), path ratio and leftover misfit (mAU) of a CS-2 scan against the reference scan."""
    spl = CubicSpline(WL, ref)
    tilt = (WL - 1600) / 500

    def miss(p):
        return (x - p[1] * spl(WL - p[0]) - p[2] - p[3] * tilt)[CS2_FIT]

    r = least_squares(miss, [0.0, 1.0, 0.0, 0.0], x_scale=[0.1, 0.01, 0.01, 0.01])
    return float(r.x[0]), float(r.x[1]), float(1000 * np.std(miss(r.x)))


def cs2_states(info, A, ref, jump_nm=0.20, jump_path=0.008):
    """Group CS-2 sessions into analyzer states. A new state starts when a session moves by more
    than jump_nm or jump_path from the running mean, as after the service of 17 November 2026."""
    q = np.where((info.sample_id == CHECK).to_numpy())[0]
    if len(q) == 0:
        return []
    states = []
    for day, ix in pd.Series(q).groupby(info.scanned_at.iloc[q].dt.normalize().to_numpy()):
        f = np.array([fit_cs2(A[i], ref) for i in ix])
        m = f.mean(0)
        if states:
            s = states[-1]
            if abs(m[0] - np.mean(s["shift_all"])) <= jump_nm and abs(m[1] - np.mean(s["path_all"])) <= jump_path:
                s["shift_all"] += list(f[:, 0]); s["path_all"] += list(f[:, 1]); s["rms_all"] += list(f[:, 2])
                s["last"] = day
                continue
        states.append(dict(start=day, last=day, shift_all=list(f[:, 0]), path_all=list(f[:, 1]), rms_all=list(f[:, 2])))
    for s in states:
        s["shift"], s["path"], s["rms"] = (float(np.mean(s[k])) for k in ("shift_all", "path_all", "rms_all"))
        s["n"] = len(s["shift_all"])
    return states


def state_for(states, when):
    """State in force at a scan time: the last one that started on or before that day."""
    ok = [s for s in states if s["start"] <= pd.Timestamp(when).normalize()]
    return ok[-1] if ok else states[0]


def to_reference(x, shift, path):
    """Put a scan on the wavelength scale and path length of the reference state."""
    return CubicSpline(WL, x)(WL + shift) / path


# ---------------------------------------------------------------- bench scan -> PX-5 scan
FINE = np.arange(1100, 2220.1, 0.5)


def bench_to_px5(wn, x, shift, fwhm, path, stray):
    """What the PX-5 would read for a sample scanned on the bench instrument: wavenumber to
    wavelength, longer path, wider slit, stray light, wavelength offset."""
    f = CubicSpline(1e7 / wn, x)(np.clip(FINE, None, 1e7 / wn[-1])) * path
    k = np.arange(-40, 40.5, 0.5)
    g = np.exp(-0.5 * (k / (fwhm / 2.35482)) ** 2)
    t = convolve1d(10 ** (-f), g / g.sum(), mode="nearest")
    y = -np.log10(np.maximum((t + stray) / (1 + stray), 1e-6))
    return CubicSpline(FINE, y)(WL - shift)


# ---------------------------------------------------------------- treatment before the models
def features(M, ch_ref):
    """First derivative (22 nm window), scaled on the 1210 nm C-H band, used wavelengths only."""
    M = np.atleast_2d(M)
    s = savgol_filter(M, 15, 2, deriv=1, axis=1)[:, CH] @ ch_ref / (ch_ref @ ch_ref)
    return savgol_filter(M, 11, 2, deriv=1, axis=1)[:, USED] / s[:, None]


def project(F, V):
    """Take out the directions in which only the instrument or the cell fill changes."""
    return F - (F @ V.T) @ V


def total_from(bound, meoh, stage, seq, rules):
    """Total = bound glycerin from NIR + free glycerin from the rule for that stage and sequence."""
    r = [rules[s + "/" + q] for s, q in zip(stage, seq)]
    return np.array([b + k["a"] + k["b"] * max(m, 0) for b, m, k in zip(bound, meoh, r)])


class Models:
    """Fitted models, read from px5_models.json."""

    def __init__(self, path):
        with open(path, encoding="utf-8") as fh:
            self.d = json.load(fh)
        self.ref = np.array(self.d["cs2_reference"])
        self.ch = np.array(self.d["ch_reference"])
        self.V = np.array(self.d["fill_directions"])

    def prepare(self, M):
        return project(features(M, self.ch), self.V)

    def spectrum_check(self, P, group):
        """Distance from the calibration samples, 1.0 = limit. Returns the larger of two ratios."""
        o = self.d["outlier"][group]
        L = np.array(o["loadings"]); z = P - np.array(o["mean"]); t = z @ L.T
        q = ((z - t @ L) ** 2).sum(1) / o["q_limit"]
        h = ((t ** 2) / np.array(o["var"])).sum(1) / o["t_limit"]
        return np.maximum(q, h)

    def predict(self, P, group, prop):
        m = self.d["models"][group][prop]
        return P @ np.array(m["coef"]) + m["intercept"]
```

## px5\_tool/px5\_models.json

[Open the file](output/px5_tool/px5_models.json) · JSON data, 202 KB

```
{"built_from": {"bench_samples": 230, "bench_runs": 46, "px5_samples": 60, "px5_runs": 12}, "feeds": ["F-01", "F-02", "F-03", "F-04", "F-05", "F-06"], "cs2_reference": [0.0016657692307692309, 0.0016569230769230769, 0.0016403846153846154, 0.001616923076923077, 0.0016053846153846153, 0.0015946153846153844, 0.0015746153846153846, 0.0015680769230769231, 0.0015507692307692308, 0.0015346153846153845, 0.0015157692307692307, 0.0014796153846153848, 0.001473846153846154, 0.0014453846153846157, 0.0014065384615384617, 0.0014169230769230771, 0.0013703846153846155, 0.0013680769230769232, 0.0014673076923076922, 0.0015873076923076923, 0.0018399999999999998, 0.002423461538461538, 0.0034719230769230777, 0.005257692307692309, 0.008313076923076923, 0.013086538461538462, 0.020250769230769235, 0.030383076923076922, 0.04381884615384615, 0.060408076923076925, 0.07919846153846152, 0.09839423076923078, 0.11543807692307692, 0.12773384615384614, 0.133175, 0.1313396153846154, 0.1231446153846154, 0.11063115384615384, 0.09610076923076923, 0.08161538461538463, 0.06860346153846154, 0.058163076923076935, 0.05097923076923077, 0.047635769230769225, 0.04857192307692309, 0.0539469230769231, 0.06381884615384616, 0.07784307692307692, 0.09544153846153848, 0.11568307692307693, 0.13745653846153846, 0.15926423076923074, 0.17959, 0.19668076923076924, 0.20912076923076925, 0.21570730769230773, 0.21585153846153846, 0.20960653846153846, 0.19757692307692307, 0.18101384615384616, 0.16118692307692306, 0.13967653846153844, 0.11788423076923078, 0.096995, 0.07782153846153847, 0.060868076923076934, 0.04651769230769231, 0.034725384615384616, 0.025313846153846156, 0.018152307692307693, 0.012783076923076923, 0.008897307692307694, 0.006190000000000001, 0.004349615384615384, 0.003125, 0.002316923076923077, 0.001813846153846154, 0.001523076923076923, 0.0013142307692307691, 0.0012453846153846154, 0.0011334615384615385, 0.0011376923076923077, 0.0010803846153846152, 0.0010765384615384617, 0.0010665384615384617, 0.001021153846153846, 0.0010500000000000002, 0.0010361538461538462, 0.0010242307692307692, 0.0010238461538461538, 0.001039230769230769, 0.0010576923076923077, 0.0010465384615384614, 0.0010692307692307691, 0.0010476923076923076, 0.0010611538461538462, 0.0010876923076923077, 0.00108, 0.0011196153846153847, 0.0010876923076923077, 0.0011403846153846152, 0.0011353846153846154, 0.0011565384615384615, 0.001194230769230769, 0.0012084615384615387, 0.0011992307692307693, 0.0011996153846153847, 0.0012111538461538464, 0.0012561538461538463, 0.0012553846153846152, 0.0012476923076923075, 0.001283846153846154, 0.001280384615384615, 0.0012803846153846153, 0.0013061538461538462, 0.0012776923076923076, 0.0013046153846153845, 0.0012857692307692307, 0.0012596153846153844, 0.001258846153846154, 0.0012630769230769232, 0.0012634615384615384, 0.0012892307692307693, 0.0012842307692307693, 0.0013476923076923078, 0.0014815384615384614, 0.0016911538461538457, 0.002072692307692308, 0.002742692307692307, 0.0038907692307692306, 0.005769615384615386, 0.008592692307692308, 0.012798461538461536, 0.018796538461538462, 0.02700461538461538, 0.03784115384615385, 0.051644230769230776, 0.06856153846153848, 0.08853000000000001, 0.11114076923076924, 0.13580499999999998, 0.16158076923076925, 0.1872846153846154, 0.21154153846153845, 0.23324230769230767, 0.25146884615384607, 0.26556730769230763, 0.2754511538461538, 0.28150846153846165, 0.2842811538461538, 0.28453038461538455, 0.28283807692307694, 0.2796653846153846, 0.2751484615384615, 0.2690834615384616, 0.2612173076923078, 0.25121576923076927, 0.23876807692307686, 0.22382346153846158, 0.20650923076923075, 0.18733115384615381, 0.16684076923076924, 0.14582807692307692, 0.12506846153846155, 0.10516038461538459, 0.08675730769230769, 0.07027653846153847, 0.05592884615384614, 0.043798461538461536, 0.033831153846153844, 0.02585153846153846, 0.01966615384615384, 0.01495730769230769, 0.01150615384615385, 0.008993076923076921, 0.007264230769230771, 0.0060623076923076915, 0.005237307692307693, 0.004708461538461538, 0.004322692307692307, 0.00409423076923077, 0.003935, 0.0038053846153846154, 0.003719230769230769, 0.003636923076923077, 0.0035696153846153846, 0.0034696153846153844, 0.003419230769230769, 0.003313846153846154, 0.003251153846153846, 0.003173076923076922, 0.0031076923076923083, 0.003046153846153846, 0.002935769230769231, 0.0028742307692307687, 0.0027907692307692303, 0.0026873076923076924, 0.002608076923076923, 0.0025342307692307695, 0.002458846153846154, 0.002381923076923077, 0.0023046153846153846, 0.0022419230769230762, 0.0021715384615384613, 0.0020992307692307695, 0.0020273076923076924, 0.001999230769230769, 0.0019173076923076925, 0.0018523076923076922, 0.0018076923076923075, 0.0017603846153846153, 0.001686923076923077, 0.001639230769230769, 0.0015915384615384615, 0.00156, 0.0015184615384615384, 0.0014873076923076925, 0.0014726923076923079, 0.0014226923076923075, 0.0013684615384615384, 0.0013542307692307692, 0.0013292307692307692, 0.001314230769230769, 0.0012557692307692307, 0.001265769230769231, 0.0012773076923076924, 0.0012215384615384614, 0.0012488461538461538, 0.0012334615384615385, 0.0012442307692307692, 0.0012253846153846154, 0.0012100000000000001, 0.0012269230769230768, 0.0012196153846153847, 0.0012288461538461537, 0.0012307692307692308, 0.0012, 0.0012523076923076923, 0.0012353846153846152, 0.0012303846153846154, 0.001245, 0.0012423076923076923, 0.0012973076923076922, 0.0012765384615384613, 0.0013011538461538462, 0.00131, 0.0013103846153846156, 0.001333846153846154, 0.0013415384615384615, 0.0013346153846153846, 0.0013676923076923074, 0.00139, 0.0013873076923076922, 0.0014392307692307693, 0.00144, 0.0014369230769230767, 0.0014415384615384615, 0.0014815384615384614, 0.001483461538461538, 0.0014576923076923076, 0.001508076923076923, 0.001511923076923077, 0.0014957692307692306, 0.001556923076923077, 0.001533076923076923, 0.001576153846153846, 0.0016473076923076925, 0.001842307692307692, 0.0023584615384615384, 0.003389615384615386, 0.005630769230769232, 0.00998076923076923, 0.01779038461538461, 0.031025769230769232, 0.05174, 0.08216230769230769, 0.12409038461538462, 0.17824346153846157, 0.24377615384615386, 0.3172388461538462, 0.3920784615384616, 0.45830692307692306, 0.504578076923077, 0.5226161538461538, 0.5123230769230769, 0.48175923076923066, 0.4429215384615385, 0.40658346153846153, 0.3804630769230769, 0.36900499999999997, 0.3739834615384615, 0.3953115384615385, 0.4314792307692308, 0.48007653846153836, 0.5380107692307693, 0.6021380769230769, 0.6694623076923077, 0.7376426923076923, 0.8055742307692306, 0.8734303846153847, 0.9431053846153846, 1.0175973076923077, 1.1007853846153848, 1.1967442307692309, 1.3088976923076923, 1.4399784615384617, 1.5908373076923075, 1.7598492307692306, 1.942599230769231, 2.128029230769231, 2.3011911538461534, 2.443494999999999, 2.5385011538461537, 2.5797538461538463, 2.5651311538461536, 2.4919023076923077, 2.363221923076923, 2.1947957692307694, 2.012060769230769, 1.8383092307692313, 1.6904165384615386, 1.578151538461539, 1.5073930769230768, 1.4807934615384613, 1.4994592307692314, 1.5621253846153846, 1.6658084615384614, 1.803974615384615, 1.9645907692307694, 2.126423076923077, 2.2530619230769227, 2.2943192307692306, 2.2109969230769226, 2.016816538461539, 1.7619773076923078, 1.49105, 1.229898846153846, 0.9914142307692309, 0.7810811538461538, 0.6008076923076924, 0.4504315384615385, 0.3284107692307693, 0.23230923076923074, 0.15909923076923077, 0.10529961538461537, 0.06732923076923077, 0.04160076923076923, 0.024937307692307693, 0.014654615384615386, 0.008568461538461539, 0.005123846153846154, 0.0032976923076923075, 0.002286538461538462, 0.0018323076923076923, 0.0015873076923076923, 0.0014915384615384617, 0.0014, 0.0013838461538461541, 0.0013580769230769232, 0.0013723076923076922, 0.0013615384615384616, 0.0013650000000000003, 0.0013288461538461538, 0.0012973076923076924, 0.0013346153846153844, 0.0013053846153846154, 0.0013199999999999996, 0.0012938461538461539, 0.0012853846153846153, 0.0013042307692307693, 0.0012669230769230767, 0.001296923076923077, 0.0012946153846153845, 0.0012892307692307693, 0.0012861538461538464, 0.0012869230769230768, 0.001265, 0.0012780769230769232, 0.0013103846153846156, 0.0013307692307692306, 0.0013457692307692307, 0.0013657692307692307, 0.0014176923076923075, 0.001488846153846154, 0.0015419230769230772, 0.0016550000000000002, 0.0017776923076923076, 0.0019688461538461535, 0.002169230769230769, 0.002448846153846154, 0.0028469230769230776, 0.003325, 0.003926923076923077, 0.004748846153846155, 0.005722307692307692, 0.006936923076923078, 0.008466923076923077, 0.010332307692307694, 0.01258346153846154, 0.015224615384615389, 0.018348846153846153, 0.021905, 0.025911153846153848, 0.030335384615384618, 0.035205384615384624, 0.04036076923076923, 0.04570846153846154, 0.05121153846153846, 0.056621153846153835, 0.06184346153846154, 0.06668615384615385, 0.07098192307692307, 0.07463461538461541, 0.07744192307692309, 0.07929346153846156, 0.08011192307692307, 0.07994576923076922, 0.07872153846153848, 0.07655384615384615, 0.07346730769230768, 0.06964846153846152, 0.06519615384615385, 0.060282307692307684, 0.055067307692307686, 0.04975038461538461, 0.04438153846153847, 0.039170384615384614, 0.03423230769230769, 0.029590384615384616, 0.02534538461538462, 0.021523076923076923, 0.018149230769230768, 0.015200384615384616, 0.012689615384615383, 0.010604615384615382, 0.00882076923076923, 0.007398076923076923, 0.006271923076923077, 0.005318461538461537, 0.004623846153846154, 0.004092307692307692, 0.0036923076923076914, 0.003401538461538462, 0.0031703846153846157, 0.0030373076923076925, 0.0029357692307692305, 0.0028699999999999997, 0.002855769230769231, 0.0028315384615384613, 0.002809615384615385, 0.002820000000000001, 0.0028503846153846153, 0.0028757692307692304, 0.002915769230769231, 0.0029196153846153847, 0.0029423076923076916, 0.002966538461538462, 0.002990384615384616, 0.003008846153846154, 0.003087307692307692, 0.003103846153846154, 0.0031115384615384616, 0.0031373076923076923, 0.003146923076923077, 0.003197307692307692, 0.0032696153846153847, 0.0032900000000000004, 0.003347307692307693, 0.003402692307692308, 0.0034619230769230773, 0.003551538461538461, 0.003653076923076923, 0.0037992307692307696, 0.003981153846153845, 0.004158076923076923, 0.004456923076923077, 0.004808846153846155, 0.005188846153846154, 0.0056619230769230765, 0.006276153846153846, 0.006991153846153846, 0.007857307692307693, 0.008887307692307693, 0.010091538461538459, 0.011477692307692309, 0.013114999999999998, 0.015006923076923076, 0.017165000000000003, 0.019604615384615387, 0.022346538461538463, 0.025452307692307687, 0.028913076923076927, 0.03272615384615384, 0.03690076923076923, 0.041433461538461544, 0.04634807692307692, 0.05156692307692307, 0.05715692307692307, 0.06303846153846153, 0.06922461538461538, 0.07562038461538463, 0.0822823076923077, 0.08919884615384616, 0.09634346153846152, 0.10386923076923074, 0.11181307692307696, 0.1203973076923077, 0.129905, 0.14057807692307692, 0.1528584615384615, 0.16713269230769232, 0.1837657692307692, 0.20293615384615388, 0.22479346153846153, 0.24914076923076917, 0.2754084615384615, 0.30279346153846154, 0.3300326923076923, 0.3555296153846154, 0.3776284615384616, 0.3945711538461538, 0.4050115384615385, 0.4081184615384616, 0.40383115384615387, 0.3928373076923077, 0.3763703846153846, 0.35623653846153847, 0.33427846153846147, 0.3121280769230769, 0.29122615384615386, 0.27253846153846156, 0.25661423076923073, 0.24358153846153843, 0.2332638461538461, 0.22503076923076928, 0.2182880769230769, 0.2122869230769231, 0.2062057692307693, 0.19946653846153845, 0.19157230769230774, 0.1822669230769231, 0.17153730769230766, 0.15948423076923077, 0.14640461538461536, 0.13271769230769231, 0.11881884615384614, 0.10519230769230768, 0.09227461538461539, 0.08039423076923076, 0.06995769230769232, 0.0611626923076923], "ch_reference": [0.00722994370785854, 0.008634406216517404, 0.009761029276098598, 0.0104265892002

… (the rest is in the original file)
```

## px5\_tool/px5\_predict.py

[Open the file](output/px5_tool/px5_predict.py) · Python code, 10 KB

```
"""PX-5 results: one command turns a scan export and the sample log into a results workbook.

    python px5_predict.py SCANS.csv SAMPLE_LOG.xlsx [RESULTS.xlsx] [--cs2 OTHER_SCANS.csv]

If no results name is given, the file is called results_<scan file name>.xlsx and is written in
the current folder. --cs2 takes CS-2 scans from another export when the period file has none.
The models are read from px5_models.json in the same folder as this program. Nothing is refitted.
"""
import argparse
import copy
import os
import sys
import numpy as np
import openpyxl
from scipy.stats import t as student
import px5_core as c

HERE = os.path.dirname(os.path.abspath(__file__))

# CS-2 must look like itself after the correction. Outside these limits the analyzer needs attention.
MAX_SHIFT, PATH_RANGE, MAX_RMS = 1.0, (0.95, 1.05), 0.30
TEMP, TEMP_TOL = 40.0, 0.3
NR = "NR"


def two_sided(e):
    return e["s"] * student.ppf(0.975, e["df"])


def one_sided(e):
    return e["s"] * student.ppf(0.95, e["df"])


def assess(sid, row, spectra, n_bad, M):
    """Values, uncertainties, code and reason for one sample."""
    r = dict(id=sid, tot=NR, tot_u=NR, fg=NR, fg_u=NR, meoh=NR, meoh_u=NR, water=NR, water_u=NR, code="GC", why="")
    if row is None:
        r["why"] = "Not on the sample log. Stage, feed and sequence are needed."
        return r
    stage = {"R1": "R1", "R2": "R2", "FP": "FP"}.get(row.stage.upper()[:2])
    seq = row.seq.upper()
    if stage is None or seq not in ("DF", "SF") or not row.feed:
        r["why"] = "Stage, feed or sequence missing or not recognised on the sample log."
        return r
    # feed first: a rescan cannot help a feed that is not in the calibration
    unknown = [f for f in c.feed_codes(row.feed) if f not in M.d["feeds"]]
    if unknown:
        r["why"] = "Feed " + ", ".join(unknown) + " is not in the calibration."
        if len(spectra):
            x = M.spectrum_check(M.prepare(np.mean(spectra, 0)), "R1" if stage == "R1" else "low")[0]
            r["why"] += " Spectrum is %s the calibration samples." % ("far outside" if x > 10 else "outside" if x > 1 else "not outside")
        return r
    if len(spectra) == 0:
        r["code"] = "RESCAN"
        r["why"] = "No scan in the file." if n_bad == 0 else "Bubbles in the cell on %s. No usable scan." % ("both scans" if n_bad == 2 else "all scans" if n_bad > 1 else "the only scan")
        return r
    temp = getattr(row, "temp", None)
    if temp is not None and temp == temp and abs(float(temp) - TEMP) > TEMP_TOL:
        r["code"] = "RESCAN"; r["why"] = "Cell was at %.1f C. It must be 40.0 C within %.1f." % (float(temp), TEMP_TOL)
        return r
    group = "R1" if stage == "R1" else "low"
    P = M.prepare(np.mean(spectra, 0))
    if M.spectrum_check(P, group)[0] > 1:
        r["why"] = "Spectrum is outside the calibration samples."
        return r

    E, lim = M.d["errors"], M.d["limits"]
    bound, meoh, water = (float(M.predict(P, group, p)[0]) for p in ("bound", "meoh", "water"))
    tot = float(c.total_from([bound], [meoh], [stage], [seq], M.d["free_glycerin_rule"])[0])
    e_tot = E[stage]["tot_SF"] if (seq == "SF" and stage != "R1") else E[stage]["tot"]
    e_me = E["R1"]["meoh"] if stage == "R1" else E["methanol below 0.5" if meoh < 0.5 else "methanol above 0.5"]["meoh"]
    e_w = E[stage]["water"]
    r.update(tot=max(tot, 0), tot_u=two_sided(e_tot), meoh=max(meoh, 0), meoh_u=two_sided(e_me),
             water=max(water, 0), water_u=two_sided(e_w))
    note = "" if n_bad == 0 else " One scan had bubbles, the other is used."
    if len(spectra) == 1 and n_bad == 0:
        note = " Only one scan in the file."

    if stage == "R1":
        if r["tot_u"] <= lim["R1_tolerance"]:
            r["code"] = "NIR-REPORT"; r["why"] = "Total glycerin is known to %.2f, inside the 0.15 needed." % r["tot_u"]
        else:
            r["why"] = "Uncertainty %.2f is more than the 0.15 allowed." % r["tot_u"]
    elif stage == "R2":
        L = lim["R2"]["tot"]; m = one_sided(e_tot)
        if tot + m <= L:
            r["code"] = "NIR-PASS"; r["why"] = "Total glycerin below %.3f at 95 %% confidence (limit %.3f less margin %.3f)." % (L, L, m)
        elif tot - m > L:
            r["code"] = "NIR-FAIL"; r["why"] = "Total glycerin above %.3f at 95 %% confidence (limit %.3f plus margin %.3f). Needs another boost." % (L, L, m)
        else:
            r["why"] = "Total glycerin too close to %.3f. NIR decides only below %.3f or above %.3f." % (L, L - m, L + m)
    else:
        F = lim["FP"]; over = []
        for nm, v, e, k, f in (("Total glycerin", tot, e_tot, "tot", "%.3f"), ("Methanol", meoh, e_me, "meoh", "%.2f"), ("Water", water, e_w, "water", "%.0f")):
            if v - one_sided(e) > F[k]:
                over.append((nm + " above " + f + " at 95 %% confidence (reads " + f + ").") % (F[k], v))
        if over:
            r["code"] = "NIR-FAIL"; r["why"] = " ".join(over) + " A new FP sample is needed after rework."
        else:
            r["why"] = "Free glycerin limit (0.020) cannot be judged by NIR."
            sf = M.d.get("strip_first_fp_fg")
            if seq == "SF" and sf:
                r["why"] += " Hold the lot: earlier strip-first lots were %.3f to %.3f." % tuple(sf)
    r["why"] += note
    return r


def write_workbook(rows, path):
    """Fill the Results sheet of results_template.xlsx, one row per sample."""
    wb = openpyxl.load_workbook(os.path.join(HERE, "results_template.xlsx"))
    ws = wb["Results"]
    style = [copy.copy(ws.cell(2, k)._style) for k in range(1, 12)]
    if ws.max_row > 1:
        ws.delete_rows(2, ws.max_row - 1)
    cols = ["id", "tot", "tot_u", "fg", "fg_u", "meoh", "meoh_u", "water", "water_u", "code", "why"]
    fmt = {"tot": "0.000", "tot_u": "0.000", "meoh": "0.00", "meoh_u": "0.00", "water": "0", "water_u": "0"}
    dec = {"tot": 3, "tot_u": 3, "meoh": 2, "meoh_u": 2, "water": 0, "water_u": 0}
    for i, r in enumerate(rows, 2):
        for k, key in enumerate(cols, 1):
            cell = ws.cell(i, k); cell._style = copy.copy(style[k - 1])
            v = r[key]
            if isinstance(v, float):
                v = round(v, dec[key]); v = int(v) if dec[key] == 0 else v
                cell.number_format = fmt[key]
            cell.value = v
            al = copy.copy(cell.alignment); al.vertical = "top"
            if key == "why":
                al.wrap_text = True
            elif key == "code":
                al.horizontal = "center"
            elif key != "id":
                al.horizontal = "right"
            cell.alignment = al
        ws.row_dimensions[i].height = 13.5 * max(1, -(-len(r["why"]) // 72))
    ws.auto_filter.ref = "A1:K%d" % (len(rows) + 1)
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    ws.print_title_rows = "1:1"
    wb.active = 0
    wb.save(path)


def run(scans, log_path, out, cs2=None, quiet=False):
    say = (lambda *a: None) if quiet else print
    M = c.Models(os.path.join(HERE, "px5_models.json"))
    info, A = c.read_scans(scans)
    log = c.read_log(log_path)
    dup = log.id[log.id.duplicated()].unique()
    if len(dup):
        raise ValueError("On the sample log more than once: " + ", ".join(dup))
    log = {r.id: r for r in log.itertuples(index=False)}

    # 1. state of the analyzer from CS-2
    ci, cA = c.read_scans(cs2) if cs2 else (info, A)
    states = c.cs2_states(ci, cA, M.ref)
    if not states:
        raise ValueError("No CS-2 scan in the file. Scan CS-2 twice and export again, or add --cs2 FILE.")
    for s in states:
        say("CS-2 from %s: wavelength %+.2f nm, path x %.3f, misfit %.2f mAU (%d scans)" % (s["start"].date(), s["shift"], s["path"], s["rms"], s["n"]))
        if abs(s["shift"]) > MAX_SHIFT or not PATH_RANGE[0] <= s["path"] <= PATH_RANGE[1] or s["rms"] > MAX_RMS:
            raise ValueError("CS-2 scans of %s cannot be matched to the reference. Check the cell and the ampoule, "
                             "scan CS-2 again, and have the analyzer checked if it repeats. No results written." % s["start"].date())

    # 2. each sample
    scanned = [i for i in dict.fromkeys(info.sample_id) if i != c.CHECK]
    if not scanned:
        raise ValueError("The scan file holds no samples.")
    # order of the sample log; logged samples of these runs that were never scanned are listed too
    runs = {log[i].run for i in scanned if i in log}
    ids = [i for i, r in log.items() if r.run in runs] + [i for i in scanned if i not in log]
    rows = []
    for sid in ids:
        q = np.where((info.sample_id == sid).to_numpy())[0]; good = []; bad = 0
        for j in q:
            s = c.state_for(states, info.scanned_at.iloc[j])
            x = c.to_reference(A[j], s["shift"], s["path"])
            if np.isfinite(x).all() and x[c.PEAK].max() > c.BUBBLE_AU:
                good.append(x)
            else:
                bad += 1
        rows.append(assess(sid, log.get(sid), good, bad, M))
    write_workbook(rows, out)
    n = {}
    for r in rows:
        n[r["code"]] = n.get(r["code"], 0) + 1
    say("%d samples: " % len(rows) + ", ".join("%s %d" % (k, n[k]) for k in ("NIR-PASS", "NIR-FAIL", "NIR-REPORT", "GC", "RESCAN") if k in n))
    say("Written: " + out)
    return rows


def main():
    ap = argparse.ArgumentParser(description="PX-5 scans and sample log in, results workbook out.")
    ap.add_argument("scans"); ap.add_argument("log"); ap.add_argument("out", nargs="?"); ap.add_argument("--cs2")
    a = ap.parse_args()
    out = a.out or "results_" + os.path.splitext(os.path.basename(a.scans))[0] + ".xlsx"
    try:
        run(a.scans, a.log, out, a.cs2)
    except PermissionError:
        sys.exit("STOPPED: cannot write " + out + ". Close it in Excel and run again.")
    except (ValueError, OSError) as e:
        sys.exit("STOPPED: " + str(e))


if __name__ == "__main__":
    main()
```

## px5\_tool/README.txt

[Open the file](output/px5_tool/README.txt) · text, 4 KB

```
PX-5 RESULTS TOOL
Huron Ester Works pilot plant, PX-5 serial PX5-2217

WHAT IT DOES
Reads a PX-5 scan export and the sample log, and writes a results workbook in the layout of
results_template.xlsx: total glycerin, methanol and water with 95 % uncertainty, one disposition
code per sample, and the reason. Free glycerin is always NR, because NIR does not measure it here.

INSTALL
Copy the whole px5_tool folder to the analyzer PC, for example to C:\px5_tool. It needs Python 3.11
with numpy, scipy, pandas and openpyxl, which are on that PC already. No network is needed.

RUN
1. Scan CS-2 twice on Monday morning and after any work on the analyzer.
2. Fill in the sample log: stage, feed and sequence (DF or SF) are needed for every sample.
3. Export the scans, open a command prompt, and type:

      cd C:\px5_tool
      python px5_predict.py SCANS.csv SAMPLE_LOG.xlsx RESULTS.xlsx

   Put file names with spaces in quotes. If you leave out RESULTS.xlsx, the file is named after the
   scan file. An existing results file of the same name is overwritten.
   If the export holds no CS-2 scan, add one from another export of the same analyzer state:

      python px5_predict.py SCANS.csv SAMPLE_LOG.xlsx RESULTS.xlsx --cs2 LAST_MONDAY.csv

CODES
NIR-PASS     R2 only. Total glycerin is below the limit at 95 % confidence.
NIR-FAIL     Outside a limit at 95 % confidence. R2: boost again. FP: rework, then a new FP sample.
NIR-REPORT   R1 only. Put the figure in the run record.
GC           Send the vial to Delray. The reason says why.
RESCAN       Bubbles, no scan, or wrong cell temperature. Warm the vial to 40 C, refill, scan twice.
             If it happens again, send the vial to GC.

MESSAGES THAT STOP THE RUN
"No CS-2 scan in the file"        Scan CS-2, or use --cs2.
"CS-2 scans ... cannot be matched" Check the cell for bubbles and the ampoule, then scan CS-2 again.
                                  If it repeats, have the analyzer checked. No results are written.
"On the sample log more than once" Correct the sample log.
"cannot write ..."                Close the results workbook in Excel and run again.

WHEN TO CALL DELRAY
- A new feed (F-07, F-08, F-09 or a new code). The tool sends these to GC until they are calibrated.
- A change of process sequence. The free glycerin allowance is only known for DF and SF.
- NIR and GC total glycerin on an FP sample differ by more than 0.055. Stop using NIR-PASS and
  NIR-FAIL until it is explained.
- Service on the analyzer, or a new lot of CS-2. A new lot needs to be scanned next to the old one,
  and the reference in px5_models.json replaced.

FILES
px5_predict.py          the tool
px5_core.py             routines shared by the tool and the model builder
px5_models.json         the fitted models, the CS-2 reference, the error figures and the limits
results_template.xlsx   the empty workbook the tool fills in
build_models.py         the script that built px5_models.json

REBUILDING THE MODELS (not for daily use; also needs scikit-learn)
      python build_models.py INPUT_FOLDER --report CHECK
INPUT_FOLDER holds bench_library_spectra.csv, bench_library_reference.xlsx,
atline_scans_aug-nov_2026.csv and px5_sample_log.xlsx. It overwrites px5_models.json and writes two
CHECK_..._held_out.csv files with every held-out prediction next to its GC result. It takes under a
minute. To add runs with new GC results, put the scans into the August to November scan file and the
GC figures into the sample log, then rebuild.

TESTED WITH
Python 3.11, numpy 1.26, scipy 1.11, pandas 2.1, scikit-learn 1.3, openpyxl 3.1, on Linux.
Not yet run on the analyzer PC itself. First run there: use the 30 November to 4 December files and
compare with the workbook sent with this tool. The screen should say: NIR-PASS 5, NIR-FAIL 9,
NIR-REPORT 9, GC 26, RESCAN 1.
```

## px5\_tool/results\_template.xlsx

[Open the file](output/px5_tool/results_template.xlsx) · Excel workbook, 8 KB

**Sheet: Results**

| Sample ID | Total glycerin, mass % | ± 95 % | Free glycerin, mass % | ± 95 % | Methanol, mass % | ± 95 % | Water, ppm | ± 95 % | Disposition | Reason |
|---|---|---|---|---|---|---|---|---|---|---|
| 26-071-R1 |   |   |   |   |   |   |   |   |   |   |
| 26-071-R2-1 |   |   |   |   |   |   |   |   |   |   |
| 26-071-R2-2 |   |   |   |   |   |   |   |   |   |   |
| 26-071-R2-3 |   |   |   |   |   |   |   |   |   |   |
| 26-071-FP |   |   |   |   |   |   |   |   |   |   |
| 26-072-R1 |   |   |   |   |   |   |   |   |   |   |
| 26-072-R2-1 |   |   |   |   |   |   |   |   |   |   |
| 26-072-R2-2 |   |   |   |   |   |   |   |   |   |   |
| 26-072-R2-3 |   |   |   |   |   |   |   |   |   |   |
| 26-072-FP |   |   |   |   |   |   |   |   |   |   |
| 26-073-R1 |   |   |   |   |   |   |   |   |   |   |
| 26-073-R2-1 |   |   |   |   |   |   |   |   |   |   |
| 26-073-R2-2 |   |   |   |   |   |   |   |   |   |   |
| 26-073-R2-3 |   |   |   |   |   |   |   |   |   |   |
| 26-073-FP |   |   |   |   |   |   |   |   |   |   |
| 26-074-R1 |   |   |   |   |   |   |   |   |   |   |
| 26-074-R2-1 |   |   |   |   |   |   |   |   |   |   |
| 26-074-R2-2 |   |   |   |   |   |   |   |   |   |   |
| 26-074-R2-3 |   |   |   |   |   |   |   |   |   |   |
| 26-074-FP |   |   |   |   |   |   |   |   |   |   |
| 26-075-R1 |   |   |   |   |   |   |   |   |   |   |
| 26-075-R2-1 |   |   |   |   |   |   |   |   |   |   |
| 26-075-R2-2 |   |   |   |   |   |   |   |   |   |   |
| 26-075-R2-3 |   |   |   |   |   |   |   |   |   |   |
| 26-075-FP |   |   |   |   |   |   |   |   |   |   |
| 26-076-R1 |   |   |   |   |   |   |   |   |   |   |
| 26-076-R2-1 |   |   |   |   |   |   |   |   |   |   |
| 26-076-R2-2 |   |   |   |   |   |   |   |   |   |   |
| 26-076-R2-3 |   |   |   |   |   |   |   |   |   |   |
| 26-076-FP |   |   |   |   |   |   |   |   |   |   |
| 26-077-R1 |   |   |   |   |   |   |   |   |   |   |
| 26-077-R2-1 |   |   |   |   |   |   |   |   |   |   |
| 26-077-R2-2 |   |   |   |   |   |   |   |   |   |   |
| 26-077-R2-3 |   |   |   |   |   |   |   |   |   |   |
| 26-077-FP |   |   |   |   |   |   |   |   |   |   |
| 26-078-R1 |   |   |   |   |   |   |   |   |   |   |
| 26-078-R2-1 |   |   |   |   |   |   |   |   |   |   |
| 26-078-R2-2 |   |   |   |   |   |   |   |   |   |   |
| 26-078-R2-3 |   |   |   |   |   |   |   |   |   |   |
| 26-078-FP |   |   |   |   |   |   |   |   |   |   |
| 26-079-R1 |   |   |   |   |   |   |   |   |   |   |
| 26-079-R2-1 |   |   |   |   |   |   |   |   |   |   |
| 26-079-R2-2 |   |   |   |   |   |   |   |   |   |   |
| 26-079-R2-3 |   |   |   |   |   |   |   |   |   |   |
| 26-079-FP |   |   |   |   |   |   |   |   |   |   |
| 26-080-R1 |   |   |   |   |   |   |   |   |   |   |
| 26-080-R2-1 |   |   |   |   |   |   |   |   |   |   |
| 26-080-R2-2 |   |   |   |   |   |   |   |   |   |   |
| 26-080-R2-3 |   |   |   |   |   |   |   |   |   |   |
| 26-080-FP |   |   |   |   |   |   |   |   |   |   |

**Sheet: Codes**

| NIR-PASS | Meets the stage limits. No GC. |
|---|---|
| NIR-FAIL | Outside a stage limit. No GC, goes straight to rework. |
| NIR-REPORT | R1 only. NIR figure goes in the run record. No GC. |
| GC | Vial goes to Delray. |
| RESCAN | Refill the cell and scan again. |
| NR | Use in a value cell when no figure is reported. |

## results\_30nov-04dec\_2026.xlsx

[Open the file](output/results_30nov-04dec_2026.xlsx) · Excel workbook, 9 KB

**Sheet: Results**

| Sample ID | Total glycerin, mass % | ± 95 % | Free glycerin, mass % | ± 95 % | Methanol, mass % | ± 95 % | Water, ppm | ± 95 % | Disposition | Reason |
|---|---|---|---|---|---|---|---|---|---|---|
| 26-071-R1 | 0.806 | 0.12 | NR | NR | 2.23 | 0.17 | 983 | 134 | NIR-REPORT | Total glycerin is known to 0.12, inside the 0.15 needed. |
| 26-071-R2-1 | 0.303 | 0.053 | NR | NR | 1.66 | 0.13 | 940 | 92 | NIR-FAIL | Total glycerin above 0.240 at 95 % confidence (limit 0.240 plus margin 0.044). Needs another boost. |
| 26-071-R2-2 | 0.202 | 0.053 | NR | NR | 0.82 | 0.13 | 756 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.196 or above 0.284. |
| 26-071-R2-3 | 0.128 | 0.053 | NR | NR | 1.34 | 0.13 | 1189 | 92 | NIR-PASS | Total glycerin below 0.240 at 95 % confidence (limit 0.240 less margin 0.044). |
| 26-071-FP | 0.105 | 0.051 | NR | NR | 0.09 | 0.06 | 178 | 65 | GC | Free glycerin limit (0.020) cannot be judged by NIR. |
| 26-072-R1 | 1.494 | 0.12 | NR | NR | 3.69 | 0.17 | 1028 | 134 | NIR-REPORT | Total glycerin is known to 0.12, inside the 0.15 needed. |
| 26-072-R2-1 | 0.279 | 0.053 | NR | NR | 1.87 | 0.13 | 643 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.196 or above 0.284. |
| 26-072-R2-2 | NR | NR | NR | NR | NR | NR | NR | NR | RESCAN | Bubbles in the cell on both scans. No usable scan. |
| 26-072-R2-3 | 0.178 | 0.053 | NR | NR | 1.07 | 0.13 | 828 | 92 | NIR-PASS | Total glycerin below 0.240 at 95 % confidence (limit 0.240 less margin 0.044). |
| 26-072-FP | 0.141 | 0.051 | NR | NR | 0.03 | 0.06 | 362 | 65 | GC | Free glycerin limit (0.020) cannot be judged by NIR. |
| 26-073-R1 | 1.405 | 0.12 | NR | NR | 2.22 | 0.17 | 615 | 134 | NIR-REPORT | Total glycerin is known to 0.12, inside the 0.15 needed. |
| 26-073-R2-1 | 0.336 | 0.06 | NR | NR | 0.07 | 0.06 | 855 | 92 | NIR-FAIL | Total glycerin above 0.240 at 95 % confidence (limit 0.240 plus margin 0.049). Needs another boost. |
| 26-073-R2-2 | 0.292 | 0.06 | NR | NR | 0.08 | 0.06 | 521 | 92 | NIR-FAIL | Total glycerin above 0.240 at 95 % confidence (limit 0.240 plus margin 0.049). Needs another boost. |
| 26-073-R2-3 | 0.272 | 0.06 | NR | NR | 0.1 | 0.06 | 1099 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.191 or above 0.289. |
| 26-073-FP | 0.245 | 0.055 | NR | NR | 0.1 | 0.06 | 292 | 65 | GC | Free glycerin limit (0.020) cannot be judged by NIR. Hold the lot: earlier strip-first lots were 0.039 to 0.058. |
| 26-074-R1 | 1.63 | 0.12 | NR | NR | 2.16 | 0.17 | 772 | 134 | NIR-REPORT | Total glycerin is known to 0.12, inside the 0.15 needed. |
| 26-074-R2-1 | 0.371 | 0.053 | NR | NR | 1.65 | 0.13 | 1137 | 92 | NIR-FAIL | Total glycerin above 0.240 at 95 % confidence (limit 0.240 plus margin 0.044). Needs another boost. |
| 26-074-R2-2 | 0.288 | 0.053 | NR | NR | 0.84 | 0.13 | 1139 | 92 | NIR-FAIL | Total glycerin above 0.240 at 95 % confidence (limit 0.240 plus margin 0.044). Needs another boost. |
| 26-074-R2-3 | 0.223 | 0.053 | NR | NR | 2.06 | 0.13 | 784 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.196 or above 0.284. |
| 26-074-FP | 0.171 | 0.051 | NR | NR | 0.03 | 0.06 | 174 | 65 | GC | Free glycerin limit (0.020) cannot be judged by NIR. |
| 26-075-R1 | 1.973 | 0.12 | NR | NR | 2.75 | 0.17 | 1270 | 134 | NIR-REPORT | Total glycerin is known to 0.12, inside the 0.15 needed. |
| 26-075-R2-1 | 0.249 | 0.053 | NR | NR | 0.93 | 0.13 | 652 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.196 or above 0.284. |
| 26-075-R2-2 | 0.197 | 0.053 | NR | NR | 1.07 | 0.13 | 1165 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.196 or above 0.284. |
| 26-075-R2-3 | 0.18 | 0.053 | NR | NR | 1.52 | 0.13 | 724 | 92 | NIR-PASS | Total glycerin below 0.240 at 95 % confidence (limit 0.240 less margin 0.044). |
| 26-075-FP | 0.138 | 0.051 | NR | NR | 0.15 | 0.06 | 370 | 65 | GC | Free glycerin limit (0.020) cannot be judged by NIR. |
| 26-076-R1 | NR | NR | NR | NR | NR | NR | NR | NR | GC | Feed F-09 is not in the calibration. Spectrum is far outside the calibration samples. |
| 26-076-R2-1 | NR | NR | NR | NR | NR | NR | NR | NR | GC | Feed F-09 is not in the calibration. Spectrum is far outside the calibration samples. |
| 26-076-R2-2 | NR | NR | NR | NR | NR | NR | NR | NR | GC | Feed F-09 is not in the calibration. Spectrum is far outside the calibration samples. |
| 26-076-R2-3 | NR | NR | NR | NR | NR | NR | NR | NR | GC | Feed F-09 is not in the calibration. Spectrum is far outside the calibration samples. |
| 26-076-FP | NR | NR | NR | NR | NR | NR | NR | NR | GC | Feed F-09 is not in the calibration. Spectrum is far outside the calibration samples. |
| 26-077-R1 | 1.315 | 0.12 | NR | NR | 1.68 | 0.17 | 838 | 134 | NIR-REPORT | Total glycerin is known to 0.12, inside the 0.15 needed. |
| 26-077-R2-1 | 0.34 | 0.053 | NR | NR | 2.03 | 0.13 | 988 | 92 | NIR-FAIL | Total glycerin above 0.240 at 95 % confidence (limit 0.240 plus margin 0.044). Needs another boost. |
| 26-077-R2-2 | 0.277 | 0.053 | NR | NR | 1.48 | 0.13 | 891 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.196 or above 0.284. |
| 26-077-R2-3 | 0.19 | 0.053 | NR | NR | 0.93 | 0.13 | 1166 | 92 | NIR-PASS | Total glycerin below 0.240 at 95 % confidence (limit 0.240 less margin 0.044). One scan had bubbles, the other is used. |
| 26-077-FP | 0.181 | 0.051 | NR | NR | 0.33 | 0.06 | 274 | 65 | NIR-FAIL | Methanol above 0.20 at 95 % confidence (reads 0.33). A new FP sample is needed after rework. |
| 26-078-R1 | 1.147 | 0.12 | NR | NR | 2.85 | 0.17 | 897 | 134 | NIR-REPORT | Total glycerin is known to 0.12, inside the 0.15 needed. |
| 26-078-R2-1 | 0.26 | 0.06 | NR | NR | 0.17 | 0.06 | 539 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.191 or above 0.289. |
| 26-078-R2-2 | 0.222 | 0.06 | NR | NR | 0.14 | 0.06 | 623 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.191 or above 0.289. |
| 26-078-R2-3 | 0.199 | 0.06 | NR | NR | 0.11 | 0.06 | 848 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.191 or above 0.289. |
| 26-078-FP | 0.174 | 0.055 | NR | NR | 0.16 | 0.06 | 341 | 65 | GC | Free glycerin limit (0.020) cannot be judged by NIR. Hold the lot: earlier strip-first lots were 0.039 to 0.058. |
| 26-079-R1 | 0.766 | 0.12 | NR | NR | 2.23 | 0.17 | 1249 | 134 | NIR-REPORT | Total glycerin is known to 0.12, inside the 0.15 needed. |
| 26-079-R2-1 | 0.397 | 0.053 | NR | NR | 2.26 | 0.13 | 925 | 92 | NIR-FAIL | Total glycerin above 0.240 at 95 % confidence (limit 0.240 plus margin 0.044). Needs another boost. |
| 26-079-R2-2 | 0.334 | 0.053 | NR | NR | 2.37 | 0.13 | 569 | 92 | NIR-FAIL | Total glycerin above 0.240 at 95 % confidence (limit 0.240 plus margin 0.044). Needs another boost. |
| 26-079-R2-3 | 0.269 | 0.053 | NR | NR | 2.26 | 0.13 | 639 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.196 or above 0.284. |
| 26-079-FP | 0.199 | 0.051 | NR | NR | 0.01 | 0.06 | 333 | 65 | GC | Free glycerin limit (0.020) cannot be judged by NIR. |
| 26-080-R1 | 1.206 | 0.12 | NR | NR | 3.44 | 0.17 | 733 | 134 | NIR-REPORT | Total glycerin is known to 0.12, inside the 0.15 needed. |
| 26-080-R2-1 | 0.276 | 0.053 | NR | NR | 1.71 | 0.13 | 644 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.196 or above 0.284. |
| 26-080-R2-2 | 0.198 | 0.053 | NR | NR | 1.04 | 0.13 | 682 | 92 | GC | Total glycerin too close to 0.240. NIR decides only below 0.196 or above 0.284. |
| 26-080-R2-3 | 0.172 | 0.053 | NR | NR | 0.71 | 0.13 | 876 | 92 | NIR-PASS | Total glycerin below 0.240 at 95 % confidence (limit 0.240 less margin 0.044). |
| 26-080-FP | 0.16 | 0.051 | NR | NR | 0.01 | 0.06 | 182 | 65 | GC | Free glycerin limit (0.020) cannot be judged by NIR. |

**Sheet: Codes**

| NIR-PASS | Meets the stage limits. No GC. |
|---|---|
| NIR-FAIL | Outside a stage limit. No GC, goes straight to rework. |
| NIR-REPORT | R1 only. NIR figure goes in the run record. No GC. |
| GC | Vial goes to Delray. |
| RESCAN | Refill the cell and scan again. |
| NR | Use in a value cell when no figure is reported. |
