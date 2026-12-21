# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## seroseq\_share.py

[Open the file](output/seroseq_share.py) · Python code, 82 KB

```
#!/usr/bin/env python3
"""seroseq_share.py - serovar shares from CRISPR SeroSeq feature exports.

For every library: which serovars are there, each one's share of the Salmonella
genomes with a 95% interval, and the lowest share that library could have seen.

BATCH WITH ITS OWN CONTROL PLATE (July, SS26-07), with the trial analysis
    python seroseq_share.py --library spacer_library_v3.2.xlsx \
        --plate-sheet SS26-07_plate_sheet.xlsx \
        --features SS26-07_features_P1.csv SS26-07_features_P2.csv SS26-07_features_P3.csv \
        --controls controls_and_blinds.xlsx \
        --trial TF-26-04_trial_records.xlsx --picks TF-26-04_culture_picks.csv \
        --validate --out TF-26-04_SeroSeq_results.xlsx

LATER BATCH (August plates), reusing the July calibration. Mock wells on the new
plates are then scored as checks instead of being used to calibrate.
    python seroseq_share.py --library spacer_library_v3.2.xlsx \
        --plate-sheet <batch>_plate_sheet.xlsx --features <batch>_features_P*.csv \
        --controls controls_and_blinds.xlsx \
        --calibration TF-26-04_SeroSeq_results.xlsx --out <batch>_results.xlsx
    Leave --calibration out if the new batch has its own control plate.

METHOD
 1. Cross-talk. All plates use one index set and wells are not normalized, so reads
    leak between wells that share an i7 (column) or an i5 (row). Two leak rates per
    plate are fitted on the wells that hold no sample. Expected leaked reads are
    then computed for every spacer in every well and carried in the model.
 2. Spacer yield. Spacers amplify unequally and arrays differ in length, so read
    share is not genome share. A yield per spacer is fitted on the mock mixes and
    control strains. Spacers never seen in a control get a yield predicted from GC
    content, with a correspondingly larger error.
 3. Mixture fit. reads(spacer) = yield x sum(genomes of each serovar carrying it)
    + cross-talk, fitted by quasi-likelihood with variance
    mean + phi x signal^2. Shared spacers are split, not given to one serovar.
 4. Calling. A serovar is called when it improves the fit by z >= ZCALL (score test
    with cross-talk error included) and its own spacers are present as a set.
 5. Limit of detection (LOD). Smallest share that would be called 95% of the time
    in that library, computed for every serovar in the library file.
 6. Control strains that lack spacers of their listed profile become separate
    profiles (this is how vaccine and field Typhimurium are told apart). Sets of
    unlisted features that rise and fall together become a provisional profile if
    they carry library spacers with them, otherwise they are reported as off-target.

Needs python >= 3.9 with numpy, scipy, pandas, openpyxl. No network, no random
numbers except in --validate (fixed seed).
"""
import argparse
import glob
import re
import sys
from collections import Counter, defaultdict

import numpy as np
import pandas as pd
from scipy import stats
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.optimize import nnls

ZCALL = 4.0          # call threshold, standard errors above cross-talk and other serovars
POWER_Z = 1.645      # 95% chance of a call at the LOD
REQ = 0.005          # protocol section 5: 0.5% of Salmonella genomes
VFLOOR = 0.5         # variance floor, reads^2, stops calls on a handful of reads
COMPLETE = 0.75      # share of a serovar's own spacers that must be present when expected
ERR_FRAC = 0.02      # one-base variants below this fraction of the parent are sequencing error
TARGET = "Infantis"
Z95 = 1.959964


def say(*a):
    print(*a, file=sys.stderr, flush=True)


# ------------------------------------------------------------------ input
def find_header(path, sheet, must):
    raw = pd.read_excel(path, sheet_name=sheet, header=None, nrows=15)
    for i, r in raw.iterrows():
        if must in [str(v).strip() for v in r]:
            return pd.read_excel(path, sheet_name=sheet, header=i)
    return None


def read_plate_sheet(path):
    out = []
    for sh in pd.ExcelFile(path).sheet_names:
        d = find_header(path, sh, "library_id")
        if d is not None:
            d = d.dropna(subset=["library_id"]).copy()
            d["plate"] = d.library_id.astype(str).str.replace(r"-[A-H]\d{1,2}$", "", regex=True)
            out.append(d)
    if not out:
        sys.exit(f"No sheet in {path} has a library_id column.")
    d = pd.concat(out, ignore_index=True)
    w = d["well"].astype(str) if "well" in d else d.library_id.str.extract(r"([A-H]\d{1,2})$")[0]
    d["row"], d["col"] = w.str[0], w.str[1:].astype(int)
    d["class"] = d["class"].astype(str).str.strip().str.lower()
    d["sample_id"] = d.sample_id.where(d.sample_id.notna(), "(no sample)").astype(str)
    if d.library_id.duplicated().any():
        sys.exit("Plate sheet lists a library_id twice.")
    return d.set_index("library_id")


def is_empty(cls):
    return cls.str.contains("not used|no-template|blank|ntc|^none", regex=True)


def read_features(paths, ids):
    f = pd.concat([pd.read_csv(p) for p in paths], ignore_index=True)
    miss = {"library_id", "feature_seq", "reads"} - set(f.columns)
    if miss:
        sys.exit(f"Feature export lacks column(s) {sorted(miss)}.")
    extra = set(f.library_id) - set(ids)
    if extra:
        sys.exit(f"{len(extra)} libraries in the export are not on the plate sheet, e.g. {sorted(extra)[0]}")
    f["feature_seq"] = f.feature_seq.str.upper().str.strip()
    return f.pivot_table(index="feature_seq", columns="library_id", values="reads", aggfunc="sum", fill_value=0).astype(float)


class Profiles:
    """Array profiles. Identical arrays are merged under a joint name."""

    def __init__(self, path):
        pr = pd.read_excel(path, sheet_name="profiles")
        sp = pd.read_excel(path, sheet_name="spacers")
        self.seq2id = dict(zip(sp.sequence_5to3.str.upper().str.strip(), sp.spacer_id))
        self.id2seq = {v: k for k, v in self.seq2id.items()}
        by = {}
        for r in pr.itertuples():
            name = r.serovar + (f" {r.lineage}" if isinstance(r.lineage, str) else "")
            key = frozenset((r.CRISPR1_array + "-" + r.CRISPR2_array).split("-"))
            by.setdefault(key, []).append((r.genomes, name, r.O_group))
        self.sp, self.group, self.note, self.alias = {}, {}, {}, {}
        prefer = ["Typhimurium", "Hadar"]
        for key, v in by.items():
            v.sort(key=lambda t: (t[1] not in prefer, t[1]))
            nm = v[0][1]
            self.sp[nm], self.group[nm] = set(key), v[0][2]
            for t in v:
                self.alias[t[1]] = nm
            if len(v) > 1:
                self.note[nm] = "same spacers as " + ", ".join(t[1] for t in v[1:]) + "; SeroSeq cannot separate them"
        unknown = set().union(*self.sp.values()) - set(self.id2seq)
        if unknown:
            sys.exit(f"Spacers in profiles but not in the spacers sheet: {sorted(unknown)[:5]}")

    def match(self, text):
        """profile for a strain name typed on the control sheet"""
        t = str(text).split(",")[0].strip()
        if t in self.alias:
            return self.alias[t]
        hit = [n for n in self.alias if n.lower() == t.lower()]
        return self.alias[hit[0]] if hit else None

    def add(self, name, spacers, group, note):
        self.sp[name], self.group[name], self.note[name] = set(spacers), group, note
        self.alias[name] = name


def fold_errors(X, known):
    """Add one-base sequencing variants of an abundant feature back to the parent."""
    feats = list(X.index)
    arr = np.array([list(s.ljust(40, "-")) for s in feats])
    tot = X.values.sum(1)
    order = np.argsort(-tot)
    parents = [i for i in order if feats[i] in known or tot[i] >= 1000]
    V = X.values.copy()
    drop = []
    P = arr[parents]
    for i in order[::-1]:
        if feats[i] in known:
            continue
        near = [parents[j] for j in np.flatnonzero((P != arr[i]).sum(1) == 1)]
        near = [j for j in near if tot[i] < ERR_FRAC * tot[j]]
        if near:
            V[max(near, key=lambda j: tot[j])] += V[i]
            drop.append(i)
    keep = np.setdiff1d(np.arange(len(feats)), drop)
    return pd.DataFrame(V[keep], index=[feats[i] for i in keep], columns=X.columns), len(drop)


# ------------------------------------------------------------------ cross-talk
def fit_crosstalk(X, S, prior=None):
    """Leak rates per plate from the empty wells, and expected leaked reads for every well."""
    E = pd.DataFrame(0.0, index=X.index, columns=X.columns)
    rates, obs_exp = {}, []
    for plate, g in S.groupby("plate"):
        L = [l for l in g.index if l in X.columns]
        T = X[L].values
        rw, cl = np.array(g.row.loc[L], dtype=object), np.array(g.col.loc[L], dtype=object)
        R = (rw[:, None] == rw[None]).astype(float)
        C = (cl[:, None] == cl[None]).astype(float)
        np.fill_diagonal(R, 0), np.fill_diagonal(C, 0)
        rs, cs = T @ R, T @ C
        emp = np.flatnonzero(is_empty(g["class"].loc[L]).values)
        if len(emp) >= 3:
            A = np.c_[rs[:, emp].ravel(), cs[:, emp].ravel()]
            b = T[:, emp].ravel()
            h = np.array([1e-3, 1e-3])
            for _ in range(50):
                w = 1 / np.sqrt(A @ h + 0.05)
                new, _r = nnls(A * w[:, None], b * w)
                if np.allclose(new, h, rtol=1e-6):
                    break
                h = new
            src = f"{len(emp)} empty wells"
        elif prior:
            h, src = np.array(prior), "taken from calibration file: fewer than 3 empty wells on this plate"
        else:
            sys.exit(f"{plate}: fewer than 3 empty wells and no --calibration to take leak rates from.")
        E[L] = rs * h[0] + cs * h[1]
        for i in emp:
            obs_exp.append((L[i], T[:, i].sum(), E[L[i]].sum()))
        rates[plate] = (h[0], h[1], src)
    oe = pd.DataFrame(obs_exp, columns=["library_id", "observed", "expected"])
    if len(oe) >= 5:
        r = oe.observed / oe.expected
        cv = np.sqrt(max(((r - 1) ** 2).mean() - (1 / oe.expected).mean(), 0.05 ** 2))
    else:
        cv = 0.10
    return E, rates, oe, float(cv)


# ------------------------------------------------------------------ fitting
class Cal:
    """Spacer yields: value, variance of log yield, and scale error per profile."""

    def __init__(self):
        self.le, self.v, self.src = {}, {}, {}
        self.scale_sd = defaultdict(float)
        self.phi = 0.0125
        self.sb = 0.07
        self.gc = (0.0, 0.0)
        self.tau = 0.44
        self.cvx = 0.10
        self.hop = None

    def e(self, ids):
        return np.exp([self.le[s] for s in ids])

    def var(self, ids):
        return np.array([self.v[s] for s in ids])


def design(prof, names, ids, cal):
    e = cal.e(ids)
    return np.array([[e[i] if s in prof.sp[n] else 0.0 for n in names] for i, s in enumerate(ids)]).reshape(len(ids), len(names))


def qfit(y, x, A, rel, n_it=40):
    """Quasi-likelihood fit. rel = extra relative variance per spacer (phi + yield error)."""
    if A.shape[1] == 0:
        return np.zeros(0), x + VFLOOR
    th = nnls(A, np.maximum(y - x, 0))[0]
    for _ in range(n_it):
        m = A @ th
        V = m + x + VFLOOR + rel * m ** 2
        w = 1 / np.sqrt(V)
        new = nnls(A * w[:, None], (y - x) * w)[0]
        new = 0.5 * (new + th) if _ > 15 else new
        done = np.allclose(new, th, rtol=1e-5, atol=1e-6)
        th = new
        if done:
            break
    m = A @ th
    return th, m + x + VFLOOR + rel * m ** 2


def score(y, x, A0, th0, V0, a, cvx):
    """Score test for adding one profile with spacer loading a. Returns z, estimate, se."""
    w = 1 / np.sqrt(V0)
    b = a * w
    if A0.shape[1]:
        Q = np.linalg.lstsq(A0 * w[:, None], b, rcond=None)[0]
        b = b - (A0 * w[:, None]) @ Q
    info = b @ b
    if info < 1e-10:
        return 0.0, 0.0, np.inf
    r = (y - x - (A0 @ th0 if A0.shape[1] else 0)) * w
    var = info + cvx ** 2 * (b @ (x * w)) ** 2
    return (b @ r) / np.sqrt(var), (b @ r) / info, np.sqrt(var) / info


class Fit:
    pass


def complete_ok(k, names, A, th, y, x):
    """The spacers this profile explains must be there as a set, not just a shared few."""
    mk = A[:, k] * th[k]
    tot = A @ th
    own = (mk > 0.5 * tot) & (0.75 * mk > 3 * np.sqrt(tot + x + 1))   # absence would be plain to see
    if own.sum() < 2:
        return True
    return np.mean((y - x)[own] > 0.25 * mk[own]) >= COMPLETE


def call_library(y, x, ids, prof, cal, names=None, rel_scale=1.0, zcall=ZCALL):
    """y, x: observed reads and expected cross-talk for spacer ids. Returns a Fit."""
    names = list(names or prof.sp)
    A = design(prof, names, ids, cal)
    rel = cal.phi * rel_scale + cal.var(ids)
    act = [k for k in range(len(names)) if A[:, k].any()]
    th, V = qfit(y, x, A[:, act], rel)
    act = [k for k, t in zip(act, th) if t > 0]
    rejected = set()
    while act:
        th, V = qfit(y, x, A[:, act], rel)
        bad = [k for j, k in enumerate(act) if not complete_ok(j, names, A[:, act], th, y, x)]
        zs = []
        for j, k in enumerate(act):
            o = [m for m in act if m != k]
            t0, V0 = qfit(y, x, A[:, o], rel)
            zs.append(score(y, x, A[:, o], t0, V0, A[:, k], cal.cvx)[0])
        j = int(np.argmin(zs))
        if zs[j] < zcall:
            act.pop(j)
        elif bad:
            j = min((act.index(k) for k in bad), key=lambda q: zs[q])
            rejected.add(names[act[j]])
            act.pop(j)
        else:
            break
    # anything dropped early that belongs after all
    for _ in range(10):
        t0, V0 = qfit(y, x, A[:, act], rel)
        best = (zcall, None)
        for k in range(len(names)):
            if k in act or names[k] in rejected or not A[:, k].any():
                continue
            z = score(y, x, A[:, act], t0, V0, A[:, k], cal.cvx)[0]
            if z > best[0]:
                t1, _v = qfit(y, x, A[:, act + [k]], rel)
                if complete_ok(len(act), names, A[:, act + [k]], t1, y, x):
                    best = (z, k)
        if best[1] is None:
            break
        act.append(best[1])
    # field strains can lack a spacer or two of the listed array: leave those out of that serovar here
    missing = {}
    if act:
        th, V = qfit(y, x, A[:, act], rel)
        tot = A[:, act] @ th
        for j, k in enumerate(act):
            mk = A[:, k] * th[j]
            gone = np.flatnonzero((mk > 0.9 * tot) & (0.75 * mk > 3 * np.sqrt(tot + x + 1)) & (y - x < 0.2 * mk))
            if len(gone) and len(gone) <= 0.25 * (A[:, k] > 0).sum():
                A[gone, k] = 0
                missing[names[k]] = [ids[i] for i in gone]
    f = Fit()
    f.y, f.x, f.ids, f.rel, f.A, f.names, f.missing = y, x, ids, rel, A, names, missing
    f.act, f.cal, f.rejected, f.zcall, f.rel_scale = act, cal, rejected, zcall, rel_scale
    f.th, f.V = qfit(y, x, A[:, act], rel)
    f.called, f.prof = [names[k] for k in act], prof
    f.z = {}
    for k in act:
        o = [m for m in act if m != k]
        t0, V0 = qfit(y, x, A[:, o], rel)
        f.z[names[k]] = score(y, x, A[:, o], t0, V0, A[:, k], cal.cvx)[0]
    return f


def partners(f, n):
    """Uncalled profiles whose array differs from a called one by only a few spacers."""
    return [m for m in f.names if m not in f.called and len(f.prof.sp[n] & f.prof.sp[m]) >= 0.8 * len(f.prof.sp[n] | f.prof.sp[m])]


def shares(f, near=True):
    """{serovar: (share, low, high)} for called serovars, logit-scale delta interval.
    near: lower end also allows for an uncalled near-identical array hiding in the share."""
    if not f.act:
        return {}
    Aa = f.A[:, f.act]
    W = 1 / f.V
    H = np.linalg.pinv(Aa.T @ (Aa * W[:, None]))
    xw = Aa.T @ (W * f.x)
    cov = H @ (Aa.T @ (Aa * W[:, None]) + f.cal.cvx ** 2 * np.outer(xw, xw)) @ H
    sc = np.array([f.cal.scale_sd.get(n, 0.0) for n in f.called])
    cov = cov + np.diag((sc ** 2 + f.rel_scale * f.cal.sb ** 2) * f.th ** 2)
    T = f.th.sum()
    out = {}
    for j, n in enumerate(f.called):
        p = f.th[j] / T
        oth = T - f.th[j]
        if len(f.act) == 1 or oth <= 0:
            out[n] = (1.0, None, 1.0)
            continue
        g = np.full(len(f.th), -1 / oth)
        g[j] = 1 / f.th[j]
        se = np.sqrt(g @ cov @ g)
        lo = np.log(p / (1 - p))
        low = 1 / (1 + np.exp(-(lo - Z95 * se)))
        if near:
            for m in partners(f, n):
                low = min(low, max(p - upper_limit(f, m)[1], 0.0))
        out[n] = (p, low, 1 / (1 + np.exp(-(lo + Z95 * se))))
    return out


def lod(f, name):
    """Smallest share of the library that would be called with 95% probability."""
    T = f.th.sum()
    k = f.names.index(name)
    a = f.A[:, k]
    if T <= 0 or not a.any():
        return 1.0
    o = [m for m in f.act if m != k]
    th = f.th[[f.act.index(m) for m in o]] if o else np.zeros(0)
    A0 = f.A[:, o]
    m0 = A0 @ th if o else np.zeros(len(f.y))
    V0 = m0 + f.x + VFLOOR + f.rel * m0 ** 2
    w = 1 / np.sqrt(V0)
    b = a * w
    if o:
        b = b - (A0 * w[:, None]) @ np.linalg.lstsq(A0 * w[:, None], b, rcond=None)[0]
    info = b @ b
    if info < 1e-10:
        return 1.0
    base = cvterm = f.cal.cvx ** 2 * (b @ (f.x * w)) ** 2
    se0 = np.sqrt(info + cvterm) / info
    t = f.zcall * se0
    for _ in range(30):
        mk = a * t
        extra = mk + f.rel * ((m0 + mk) ** 2 - m0 ** 2)
        se1 = np.sqrt(info + base + (b * w) ** 2 @ extra) / info
        t = f.zcall * se0 + POWER_Z * se1
    return min(t / (T + t) if name not in f.called else t / max(T, t), 1.0)


def upper_limit(f, name):
    """Unthresholded estimate, one-sided 95% upper limit of the share, and z, for one serovar."""
    k = f.names.index(name)
    o = [m for m in f.act if m != k]
    A0, a = f.A[:, o], f.A[:, k]
    th, V = qfit(f.y, f.x, A0, f.rel)
    z, est, _ = score(f.y, f.x, A0, th, V, a, f.cal.cvx)
    if not a.any():
        return np.nan, np.nan, 0.0
    est, T = max(est, 0.0), th.sum()
    up = est
    m0 = A0 @ th if o else np.zeros(len(f.y))
    for _ in range(15):                                   # se at the upper limit itself
        mk = a * up
        V1 = V + mk + f.rel * ((m0 + mk) ** 2 - m0 ** 2)
        se = score(f.y, f.x, A0, th, V1, a, f.cal.cvx)[2]
        if not np.isfinite(se):
            return np.nan, 1.0, 0.0
        up = est + 1.645 * se
    return est / (T + est), up / (T + up), z


def nested_note(f):
    """Called serovar whose array differs from another profile by a few spacers: is the type certain?"""
    out, sh = {}, shares(f, near=False)
    for n in f.called:
        for m in partners(f, n):
            u = upper_limit(f, m)[1]
            if u > 0.15 * sh[n][0]:
                out[n] = f"could include {m}, up to {100 * u:.1f}% of the library"
            k = [f.names.index(m) if q == n else f.names.index(q) for q in f.called]
            t2, V2 = qfit(f.y, f.x, f.A[:, k], f.rel)
            q1 = ((f.y - f.x - f.A[:, f.act] @ f.th) ** 2 / f.V + np.log(f.V)).sum()
            q2 = ((f.y - f.x - f.A[:, k] @ t2) ** 2 / V2 + np.log(V2)).sum()
            if q2 - q1 < 9:
                out[n] = f"cannot be told from {m} at this depth"
    return out


def gof(f):
    """Reduced chi-square of the fit, and spacers a called serovar lacks in this library (left out of its fit)."""
    if not f.act:
        return np.nan, ""
    m = f.A[:, f.act] @ f.th
    use = m > 5
    c = ((f.y - f.x - m) ** 2 / f.V)[use].sum() / max(use.sum() - len(f.act), 1)
    return c, "; ".join(f"{n}: {', '.join(g)}" for n, g in f.missing.items())


# ------------------------------------------------------------------ calibration
def control_tables(path, prof):
    """Mock compositions {mix: {profile: fraction}} and control strains {control_id: (text, profile)}."""
    strains, mixes = {}, {}
    if not path:
        return mixes, strains
    for sh in pd.ExcelFile(path).sheet_names:
        d = find_header(path, sh, "control_id")
        if d is None or "strain" not in d:
            continue
        pct = [c for c in d.columns if str(c).lower().endswith("pct")]
        if pct:
            for c in pct:
                mix = {}
                for n, v in zip(d.strain, d[c]):
                    p = prof.match(n)
                    if p is None:
                        sys.exit(f"Mock strain {n!r} is not in the spacer library.")
                    if pd.notna(v) and v > 0:
                        mix[p] = mix.get(p, 0) + float(v)
                tot = sum(mix.values())
                mixes[str(c).split("_")[0]] = {p: v / tot for p, v in mix.items()}
        else:
            for c, n in zip(d.control_id, d.strain):
                strains[str(c)] = (str(n), prof.match(n))
    return mixes, strains


def derive_profiles(X, E, S, strains, prof):
    """Control strains that lack spacers of the listed profile become their own profile."""
    made = []
    for cid, (text, base) in strains.items():
        L = [l for l in S.index[S.sample_id == cid] if l in X.columns]
        if not L or base is None:
            continue
        ids = [s for s in prof.sp[base]]
        y = np.array([X[L].reindex([prof.id2seq[s]]).fillna(0).sum(axis=1).iloc[0] for s in ids])
        x = np.array([E[L].reindex([prof.id2seq[s]]).fillna(0).sum(axis=1).iloc[0] for s in ids])
        gone = [s for s, a, b in zip(ids, y, x) if a - b < 0.03 * np.median(y)]
        if gone and len(gone) < 0.4 * len(ids):
            name = text if text not in prof.sp else f"{text} [{cid}]"
            prof.add(name, prof.sp[base] - set(gone), prof.group[base],
                     f"{base} array without {', '.join(sorted(gone))}, as seen in {cid}")
            made.append((cid, name, sorted(gone)))
    return made


def gc_of(seq):
    return sum(c in "GC" for c in seq)


def calibrate(X, E, S, mixes, strains, derived, prof, drop_mix=None):
    """Yield per spacer from mock wells (absolute) and control strain wells (relative)."""
    cal = Cal()
    dname = {c: n for c, n, _ in derived}
    wells = []
    for l in S.index:
        if l not in X.columns:
            continue
        sid = S.sample_id[l]
        if sid in mixes and sid != drop_mix and "mock" in S["class"][l]:
            wells.append((l, mixes[sid], True))
        elif sid in strains and strains[sid][1]:
            wells.append((l, {dname.get(sid, strains[sid][1]): 1.0}, False))
    if not any(w[2] for w in wells):
        return None
    ids = sorted(set().union(*[prof.sp[p] for _, m, _ in wells for p in m]))
    seqs = [prof.id2seq[s] for s in ids]
    Y = X.reindex(seqs).fillna(0)[[w[0] for w in wells]].values
    B = E.reindex(seqs).fillna(0)[[w[0] for w in wells]].values
    C = np.array([[sum(v for p, v in m.items() if s in prof.sp[p]) for _, m, _ in wells] for s in ids])
    mock = np.array([w[2] for w in wells])
    absol = C[:, mock].sum(1) > 0
    le, phi = np.zeros(len(ids)), 0.0125
    for it in range(200):
        e = np.exp(le)[:, None]
        N = np.zeros(len(wells))
        for j in range(len(wells)):                        # depth of each well
            u = C[:, j] > 0
            mu = C[u, j] * e[u, 0]
            w = 1 / (1 / np.maximum(Y[u, j], 1) + phi)
            N[j] = np.exp((w * np.log(np.maximum(Y[u, j] - B[u, j], 0.5) / mu)).sum() / w.sum())
        M = C * N
        with np.errstate(divide="ignore", invalid="ignore"):
            mu = M * e
            W = np.where(M > 0, 1 / ((mu + B) / np.maximum(mu, 1e-9) ** 2 + phi), 0)
            W[:, ~mock] *= np.where(absol, 1.0, 1.0)[:, None]
            r = np.where(M > 0, (Y - B - mu) / np.maximum(mu, 1e-9), 0)
        step = (W * np.clip(r, -0.9, 3)).sum(1) / W.sum(1)
        le = le + np.log1p(np.clip(step, -0.5, 1))
        le -= le[absol].mean()
        ok = (mu > 200) & (M > 0)
        dof = max(ok.sum() * (1 - (len(ids) + len(wells)) / (M > 0).sum()), 1)
        phi = float(np.clip((((r ** 2) - (mu + B) / np.maximum(mu, 1e-9) ** 2)[ok]).sum() / dof, 0.002, 0.1))
        if np.abs(step).max() < 1e-6:
            break
    v = 1 / W.sum(1)
    cal.phi = phi
    gc = np.array([gc_of(s) for s in seqs])
    cal.gc = tuple(np.polyfit(gc[absol], le[absol], 1))
    res = le - np.polyval(cal.gc, gc)
    cal.tau = float(res[absol].std(ddof=2))
    for p in {q for w in wells for q in w[1]}:             # strains seen only on their own
        j = [i for i, s in enumerate(ids) if s in prof.sp[p]]
        if not absol[j].any():
            le[j] += np.polyval(cal.gc, gc[j]).mean() - le[j].mean()
            cal.scale_sd[p] = cal.tau / np.sqrt(len(j))
    for i, s in enumerate(ids):
        cal.le[s], cal.v[s] = float(le[i]), float(v[i])
        cal.src[s] = "mock mixes" if absol[i] else "control strain, scale from GC"
    fill_prior(cal, prof)
    return cal


def fill_prior(cal, prof):
    for p, ss in prof.sp.items():
        for s in ss:
            if s not in cal.le:
                cal.le[s] = float(np.polyval(cal.gc, gc_of(prof.id2seq[s])))
                cal.v[s] = cal.tau ** 2
                cal.src[s] = "predicted from GC"


def fit_between(B, mixes, drop_mix=None):
    """Library-to-library error in a whole serovar (not explained by spacer noise), from the
    mock wells: the value that makes mean squared standardized error equal to one."""
    pts, n_par = [], set()
    for l in B.S.index[B.S["class"].str.contains("mock")]:
        mix = B.S.sample_id[l]
        if mix not in mixes or mix == drop_mix or l not in B.X.columns:
            continue
        f = B.fit([l])
        B.cal.sb = 0.0
        sh0 = shares(f, near=False)
        B.cal.sb = 1.0
        sh1 = shares(f, near=False)
        for n, t in mixes[mix].items():
            if n in sh0 and t >= 0.01 and len(mixes[mix]) > 1:
                p = sh0[n][0]
                lg = lambda q: np.log(q / (1 - q))
                v0 = ((lg(sh0[n][2]) - lg(sh0[n][1])) / 2 / Z95) ** 2
                v1 = ((lg(sh1[n][2]) - lg(sh1[n][1])) / 2 / Z95) ** 2 - v0
                pts.append((lg(p) - lg(t), v0, v1))
                n_par.add(n)
    if len(pts) < 60:                                     # too few mock wells to estimate it: use the July value
        B.cal.sb = 0.07
        return
    e, v0, v1 = np.array(pts).T
    target = 1 - len(n_par) / len(pts)
    grid = np.linspace(0, 0.3, 301)
    q = np.array([(e ** 2 / (v0 + s ** 2 * v1)).mean() for s in grid])
    B.cal.sb = float(grid[np.argmin(np.abs(q - target))])


# ------------------------------------------------------------------ unlisted serovars
def discover(X, E, S, prof, cal, fits, min_samples=3):
    """Group unlisted features that rise and fall together. A group that brings library
    spacers with it is kept as a provisional Salmonella profile; the rest are off-target."""
    U = [f for f in X.index if f not in prof.seq2id]
    Z = (X - E).clip(lower=0)
    L = [l for l in X.columns if not is_empty(S["class"]).loc[l]]
    smp = S.sample_id.loc[L]
    U = [u for u in U if Z.loc[u, L].max() >= 60]
    groups = []
    if len(U) >= 2:
        D = np.log10(Z.loc[U, L].values + 1)
        C = np.corrcoef(D)
        cl = fcluster(linkage(1 - C[np.triu_indices(len(U), 1)], "average"), 0.2, "distance")
        groups = [[u for u, c in zip(U, cl) if c == k] for k in sorted(set(cl))]
    # library spacers with reads no called profile accounts for
    orphan = defaultdict(dict)
    for l in L:
        f = fits[l]
        m = (f.A[:, f.act] @ f.th if f.act else 0) + f.x
        for i, s in enumerate(f.ids):
            ex = f.y[i] - m[i]
            if ex > 15 and ex > 6 * np.sqrt(m[i] + f.cal.phi * m[i] ** 2 + 1) * 0.8:
                orphan[s][l] = ex / np.exp(cal.le[s])
    made, off, seen = [], [], sum(n.startswith("Unlisted") for n in prof.sp)
    for g in groups:
        lev = Z.loc[g, L].median()
        libs = [l for l in L if lev[l] >= 25]
        n = smp.loc[libs].nunique()
        top = ", ".join(f"{smp[l]}" for l in lev[libs].sort_values(ascending=False).index[:6])
        anchors = []
        if len(g) >= 3 and n >= min_samples:
            for s, d in orphan.items():
                hit = [l for l in libs if l in d]
                if smp.loc[hit].nunique() >= 2 and 0.25 < np.median([d[l] / lev[l] for l in hit]) < 4:
                    # must be there in every library where no called serovar carries it
                    free = [l for l in libs if not any(s in prof.sp[c] for c in fits[l].called)]
                    if np.mean([l in d for l in free]) >= 0.8:
                        anchors.append(s)
        if len(anchors) >= 2:
            seen += 1
            near = max(prof.sp, key=lambda p: len(prof.sp[p] & set(anchors)))
            name = f"Unlisted-{seen} (O group {prof.group[near]} type)"
            new = []
            for i, u in enumerate(sorted(g, key=lambda u: -Z.loc[u, L].sum())):
                sid = f"Unl{seen}_{i + 1:02d}"
                prof.seq2id[u], prof.id2seq[sid] = sid, u
                new.append(sid)
            clean = [l for l in libs if not any(set(anchors) & prof.sp[c] for c in fits[l].called)]
            for sid in new:
                cal.le[sid] = float(np.polyval(cal.gc, gc_of(prof.id2seq[sid])))
                cal.v[sid], cal.src[sid] = cal.tau ** 2, "predicted from GC"
            if clean:                                     # yields of new spacers against the known anchors
                an = [prof.id2seq[s] for s in anchors]
                ea = cal.e(anchors)
                num, den = np.zeros(len(new)), 0.0
                for l in clean:
                    ya = (X.loc[an, l] - E.loc[an, l]).values
                    wa = 1 / (1 / np.maximum(ya, 1) + cal.phi)
                    level = (wa * np.log(np.maximum(ya, .5) / ea)).sum() / wa.sum()
                    yn = np.array([Z.loc[prof.id2seq[s], l] for s in new])
                    w = 1 / (1 / max(np.exp(level), 1) + cal.phi)
                    num += w * (np.log(np.maximum(yn, .5)) - level)
                    den += w
                for s, v in zip(new, num / den):
                    cal.le[s], cal.v[s] = float(v), 1 / den + float(cal.var(anchors).mean() + cal.phi / len(anchors) / len(clean))
                    cal.src[s] = f"anchored on {len(anchors)} shared spacers, {len(clean)} libraries"
            prof.add(name, set(new) | set(anchors), prof.group[near],
                     f"not in spacer library; {len(new)} new spacers plus {len(anchors)} shared with {near} "
                     f"({', '.join(sorted(anchors))})")
            made.append((name, new, sorted(anchors), near, n, top))
        else:
            off.append((len(g), n, int(Z.loc[g, L].values.sum()), top, "; ".join(g)))
    return made, off


# ------------------------------------------------------------------ calibration file
def save_calibration(cal, prof, rates):
    sp = pd.DataFrame([(s, prof.id2seq[s], np.exp(cal.le[s]), np.sqrt(cal.v[s]), cal.src[s]) for s in sorted(cal.le)],
                      columns=["spacer_id", "sequence", "relative_yield", "sd_log_yield", "source"])
    pf = pd.DataFrame([(n, prof.group[n], "-".join(sorted(prof.sp[n])), cal.scale_sd.get(n, 0.0), prof.note.get(n, ""))
                       for n in prof.sp], columns=["serovar", "O_group", "spacers", "scale_sd", "note"])
    h = np.mean([r[:2] for r in rates.values()], axis=0)
    pa = pd.DataFrame([("phi", cal.phi), ("serovar_sd", cal.sb), ("gc_slope", cal.gc[0]), ("gc_intercept", cal.gc[1]), ("tau", cal.tau),
                       ("crosstalk_cv", cal.cvx), ("leak_row", h[0]), ("leak_column", h[1])], columns=["parameter", "value"])
    return sp, pf, pa


def load_calibration(path, prof):
    sp = find_header(path, "Cal_spacers", "spacer_id")
    pf = find_header(path, "Cal_profiles", "serovar")
    pa = find_header(path, "Cal_parameters", "parameter").set_index("parameter").value.astype(float)
    cal = Cal()
    for r in sp.itertuples():
        if r.spacer_id not in prof.id2seq:
            prof.id2seq[r.spacer_id] = r.sequence
            prof.seq2id[r.sequence] = r.spacer_id
        elif prof.id2seq[r.spacer_id] != r.sequence:
            sys.exit(f"{r.spacer_id} has a different sequence in the calibration file and the library.")
        cal.le[r.spacer_id], cal.v[r.spacer_id], cal.src[r.spacer_id] = np.log(r.relative_yield), r.sd_log_yield ** 2, r.source
    for r in pf.itertuples():
        if r.serovar not in prof.sp and all(s in prof.id2seq for s in r.spacers.split("-")):
            prof.add(r.serovar, r.spacers.split("-"), r.O_group, r.note)
        cal.scale_sd[r.serovar] = r.scale_sd
    cal.sb = pa.serovar_sd
    cal.phi, cal.gc, cal.tau = pa.phi, (pa.gc_slope, pa.gc_intercept), pa.tau
    cal.cvx, cal.hop = pa.crosstalk_cv, (pa.leak_row, pa.leak_column)
    fill_prior(cal, prof)
    return cal


# ------------------------------------------------------------------ batch driver
class Batch:
    def __init__(self, X, S, prof):
        self.X, self.S, self.prof = X, S, prof

    def yx(self, libs):
        seqs = [self.prof.id2seq[s] for s in self.ids]
        return (self.X.reindex(seqs).fillna(0)[libs].values, self.E.reindex(seqs).fillna(0)[libs].values)

    def set_ids(self):
        self.ids = sorted(set().union(*self.prof.sp.values()))

    def fit(self, libs, cal=None):
        """One library, or several PCR wells of one sample fitted together."""
        cal = cal or self.cal
        Y, B = self.yx(list(libs))
        d = np.maximum((Y - B).sum(0), 1)
        return call_library(Y.sum(1), B.sum(1), self.ids, self.prof, cal, rel_scale=float((d ** 2).sum() / d.sum() ** 2))

    def fit_all(self, libs):
        Y, B = self.yx(list(libs))
        return {l: call_library(Y[:, j], B[:, j], self.ids, self.prof, self.cal) for j, l in enumerate(libs)}


# ------------------------------------------------------------------ result tables
CALL_COLS = ["serovar", "share_pct", "low95_pct", "high95_pct", "z", "at_or_above_0p5", "note"]


def call_rows(f, key):
    """Long table of calls for one library, or one sample with its PCR wells fitted together."""
    nest, rows = nested_note(f), []
    for n, (p, lo, hi) in sorted(shares(f).items(), key=lambda t: -t[1][0]):
        if lo is None:                                    # one serovar only: lower end set by what could hide
            lo = 1 - max(upper_limit(f, m)[1] for m in f.names if m != n)
        rows.append(dict(key, serovar=n, share_pct=100 * p, low95_pct=100 * lo, high95_pct=100 * hi, z=f.z[n],
                         at_or_above_0p5="yes" if p >= REQ else "no, below 0.5%",
                         note=nest.get(n, "")))
    if not rows:
        rows.append(dict(key, serovar="no Salmonella serovar called", note="no signal above cross-talk"))
    return rows


def lod_row(f, key):
    L = {n: lod(f, n) for n in f.names}
    over = sorted([n for n in f.names if L[n] > REQ], key=lambda n: -L[n])
    est, up, z = upper_limit(f, TARGET)
    c, gone = gof(f)
    called = TARGET in f.called
    worst = max(L, key=L.get)
    if L[TARGET] > REQ:
        st = f"Cannot support a 0.5% call for {TARGET} (LOD {100 * L[TARGET]:.2f}%)"
        st += f"; {len(over) - 1} other serovars also above 0.5%" if len(over) > 1 else ""
    elif over:
        st = f"Supports 0.5% for {TARGET}. Not for: " + ", ".join(f"{n} ({100 * L[n]:.2f}%)" for n in over[:3])
        st += f" and {len(over) - 3} more" if len(over) > 3 else ""
    else:
        st = "Supports 0.5% for every serovar in the library file"
    return dict(key, reads=int(f.y.sum()), crosstalk_pct_of_reads=100 * f.x.sum() / max(f.y.sum(), 1),
                target_LOD_pct=100 * L[TARGET], median_LOD_pct=100 * float(np.median(list(L.values()))),
                worst_LOD_pct=100 * L[worst], worst_LOD_serovar=worst, serovars_with_LOD_above_0p5=len(over),
                target_called="yes" if called else "no",
                target_upper95_if_not_called_pct=np.nan if called else 100 * up,
                target_z=f.z.get(TARGET, z), statement=st, fit_chi2_per_df=c, missing_spacers=gone), L


def paired(v_by_house, houses, arms):
    """New minus Standard per farm and the t interval over farms."""
    h = houses.assign(v=v_by_house).pivot_table(index="farm", columns="program", values="v")
    d = (h[arms[0]] - h[arms[1]]).dropna()
    n = len(d)
    se = d.std(ddof=1) / np.sqrt(n)
    t = stats.t.ppf(0.975, n - 1)
    return d, d.mean(), d.mean() - t * se, d.mean() + t * se, d.std(ddof=1)


def decision(lo, hi):
    go, stop = hi < 0.5, lo > 0
    return "Both met: sponsor decides" if go and stop else "GO" if go else "STOP" if stop else "HOLD"


# ------------------------------------------------------------------ validation
def thin(rng, y, frac):
    return rng.binomial(y.astype(int), min(max(frac, 0), 1)).astype(float)


def validate(B, mixes, strains, derived, fits, groups):
    """Held-out mocks, specificity, spike-in test of the LOD, PCR replicate agreement."""
    S, prof = B.S, B.prof
    out, main = {}, B.cal
    lg = lambda q: np.log(q / (1 - q))
    rows = []
    for mix in mixes:
        wells = [l for l in S.index[S.sample_id == mix] if l in B.X.columns and "mock" in S["class"][l]]
        if not wells or len(mixes) < 2:
            continue
        cal = calibrate(B.X, B.E, S, mixes, strains, derived, prof, drop_mix=mix)
        cal.cvx = main.cvx
        for s in main.le:
            if main.src[s].startswith("anchored"):
                cal.le[s], cal.v[s] = main.le[s], main.v[s]
        B.cal = cal
        fit_between(B, mixes, drop_mix=mix)
        for l in wells:
            f = B.fit([l])
            sh = shares(f)
            for n, t in mixes[mix].items():
                p, lo, hi = sh.get(n, (np.nan,) * 3)
                rows.append(dict(mix=mix, library_id=l, serovar=n, true_pct=100 * t, est_pct=100 * p, low95_pct=100 * lo,
                                 high95_pct=100 * hi, called=n in sh, covered=bool(n in sh and lo <= t <= hi),
                                 log10_error=(lg(p) - lg(t)) / np.log(10) if n in sh else np.nan,
                                 extra_calls=len(set(sh) - set(mixes[mix]))))
        B.cal = main
    out["mock"] = pd.DataFrame(rows)
    # specificity
    sp = []
    for l in S.index:
        c, sid = S["class"][l], S.sample_id[l]
        if l not in B.X.columns:
            continue
        if is_empty(pd.Series([c]))[0]:
            sp.append(("Empty wells (NTC, extraction blank, unused index pair)", l, len(fits[l].called), ", ".join(fits[l].called)))
        elif sid in strains:
            want = {dict((c_, n_) for c_, n_, _ in derived).get(sid, strains[sid][1])}
            sp.append(("Single control strains", l, len(set(fits[l].called) - want), ", ".join(fits[l].called)))
        elif sid in mixes:
            sp.append(("Mock mixes", l, len(set(fits[l].called) - set(mixes[sid])), ""))
    out["spec"] = pd.DataFrame(sp, columns=["set", "library_id", "wrong_calls", "called"])
    # spike-in: real reads of two control strains thinned onto the real cross-talk of empty wells
    tw = [l for l in S.index if S.sample_id[l] in strains and strains[S.sample_id[l]][1] == TARGET]
    doms = Counter(max(f.called, key=lambda n: shares(f)[n][0]) for f in groups.values() if f.called)
    host = next((h for h, _ in doms.most_common() if any(v[1] == h for v in strains.values())), None)
    hw = [l for l in S.index if S.sample_id[l] in strains and strains[S.sample_id[l]][1] == host]
    emp = [l for l in S.index[is_empty(S["class"])] if l in B.X.columns]
    sim = []
    if tw and hw and emp and host != TARGET:
        rng = np.random.default_rng(20260716)
        (Yh, Eh), (Yt, Et), (Ye, Ee) = B.yx(hw), B.yx(tw), B.yx(emp)
        e = B.cal.e(B.ids)
        ih = np.array([s in prof.sp[host] for s in B.ids])
        it = np.array([s in prof.sp[TARGET] for s in B.ids])

… (the rest is in the original file)
```

## TF-26-04\_SeroSeq\_note.docx

[Open the file](output/TF-26-04_SeroSeq_note.docx) · Word document, 115 KB

SeroSeq batch SS26-07. For Rachel Thompson, Ruth Harvey and Patricia Fox. July 21, 2026. All numbers are in TF-26-04_SeroSeq_results.xlsx.

#### For Rachel

**The answer is go.** Under section 6 the New program moves to phase 2. One farm, Tullos, has a separate problem to settle before it takes more chicks (section 5).

**Infantis: no rise found.** New houses carried 0.9 times as much Infantis per gram as Standard houses. The 95% range is 0.5 to 1.5 times. The smallest rise the protocol acts on is about 3 times. Kentucky fell about 40-fold. Infantis is still in all 16 houses, so the program did not remove it.

**Why the culture picks said otherwise.** A pick is one colony, and it usually lands on the commonest serovar. In a typical Standard pool Infantis is 0.4% of the Salmonella, so the pick shows Kentucky. In a typical New pool most of the Kentucky is gone and Infantis is 12% of what is left, so picks start to find it. Its share went up. Its amount did not.

**Typhimurium: both picks point to the vaccine.** In the two pools those colonies came from, the only Typhimurium we find is the Corvane vaccine strain. It is in all eight New houses and no Standard house. Field Typhimurium is in one New house (Beasley H1) and one Standard house (Magee East H6). Ruth should confirm the two colonies before a customer hears this. A customer’s lab would still report the vaccine strain as Typhimurium.

**What you can say on Wednesday:** “In eight farm pairs we found no increase in Infantis on the New program. The results rule out, with 95% confidence, an increase as large as the limit we set before the trial. Infantis was present in houses on both programs. Total Salmonella was about 27 times lower on the New program.”

#### 1. Trial result (protocol sections 4 and 6)

(picture)

**Figure 1. House burden by farm. Kentucky fell on every farm. Infantis moved little and in both directions.**

**Table 1. New minus Standard, log10 MPN per gram, eight farm differences**

| **Endpoint**           | **Difference** | **95% interval**  | **SD of differences** | **Section 6** |
|------------------------|----------------|-------------------|-----------------------|---------------|
| **Infantis (primary)** | **−0.06**      | **−0.31 to 0.19** | **0.30**              | **Go**        |
| Total Salmonella       | −1.43          | −1.63 to −1.22    | 0.24                  |               |
| Kentucky               | −1.62          | −1.83 to −1.40    | 0.26                  |               |

**Pools with no Infantis call.** The protocol left this rule open. We give such a pool half of its own limit of detection (LOD). Six of 96 pools need it, all in Standard houses, so a low fill-in value works against the New program. The rule was fixed after the data were in, so Table 2 shows the full range.

**Table 2. Does the answer depend on our choices?**

| **Choice**                                                 | **Difference** | **95% interval**         | **Section 6** |
|------------------------------------------------------------|----------------|--------------------------|---------------|
| Uncalled pools set to the full LOD                         | −0.10          | −0.37 to 0.18            | Go            |
| Uncalled pools set to 0.1 × LOD                            | 0.03           | −0.16 to 0.22            | Go            |
| Uncalled pools set to 0.01 × LOD                           | 0.15           | 0.04 to 0.27             | Both rows met |
| Calls under 0.5% ignored, all set to 0.25%                 | −0.13          | −0.44 to 0.18            | Go            |
| Any one farm left out                                      | −0.10 to 0.03  | upper limit 0.17 to 0.25 | Go            |
| Infantis grows 10 times better than the rest in enrichment | 0.01           | −0.26 to 0.28            | Go            |
| Infantis grows 10 times worse than the rest in enrichment  | −0.36          | −0.56 to −0.16           | Go            |

The result changes only if the uncalled pools are given 0.015 × LOD or less. The lower limit then passes zero as well, and section 6 sends the decision to the sponsor. The upper limit stays at 0.27 or below. That would mean Infantis in those six pools is at least 66 times rarer than the libraries could show, which the data neither support nor exclude.

The interval comes from the farm differences, so it already includes MPN error, share error and pool-to-pool variation. The SD was 0.30, against 0.35 in the sample size plan.

The picks agree with the shares. Summing the Infantis shares predicts 7.5 Infantis picks in New houses and 0.4 in Standard. Culture found 9 and 0.

#### 2. How the method works

1.  **Leaked reads.** Wells in one row or column share an index, and each well picks up about 1 read for every 1,000 in each of those neighbors. That matters because routine wells hold up to 80,000 reads and low-DNA trial wells about 2,500. We fit the leak rates on the 28 empty wells and carry the expected leak, spacer by spacer, into every library.

2.  **Reads to genomes.** Infantis has 26 spacers and Kentucky 10, and spacers amplify unequally (4.6-fold from the 5th to the 95th percentile). We fit a yield for each spacer on the mock mixes and control strains.

3.  **Mixture fit.** All serovars are fitted together, so a shared spacer is split between its owners. A serovar is called at 4 standard errors above leaked reads and the other serovars, if its own spacers are there as a set.

4.  **Interval and LOD.** The interval covers counting, PCR noise, yield error and leak error. The LOD is the lowest share that library would call 95 times in 100. Each library gets its own, for every serovar.

5.  **Strains the library file lacks.** The vaccine vial control lacks three Typhimurium spacers, which makes it a separate profile. Unlisted spacers that rise and fall together, and bring known Salmonella spacers with them, become a provisional serovar. Other unlisted sequences (13 groups, likely Citrobacter and similar) stay out of the share.

The old caller did none of this. It put the Infantis share about twice too high where Infantis was 1 to 10%, and it called 1.3% Infantis in BEA-H2-C1, where leaked reads explain the signal.

#### 3. How well it does

| **Test**                                                                                        | **Result**                                                                                  |
|-------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Mock mixes, each scored with yields fitted without it (240 shares, 0.2 to 45%)                  | All 240 called. 95% of intervals hold the truth (227). Typical error 0.05 log10, about 11%. |
| False calls                                                                                     | None in 28 empty wells, 20 mock wells or 32 single-strain wells.                            |
| LOD: Infantis control reads added at the predicted LOD to Kentucky reads, 2,500 to 20,000 reads | Called in 97% of 672 trials (goal 95%). No calls in the same 672 with none added.           |
| Two PCR wells of one sample (119 pairs)                                                         | SD of the difference 0.08 log10. 95% agree within their error.                              |
| Used on new plates: yields from plate 3 only, plates 1 and 2 run as a later batch               | 93% of mock intervals hold the truth. Infantis result unchanged: −0.06 (−0.31 to 0.19).     |
| Infantis LOD in the 96 trial pools                                                              | Median 0.18%. 90 pools support a call at 0.5%.                                              |

The twelve blinds are the one test still to come. Their reads helped define the unlisted serovar; their compositions were not known to us. Table 3 is our commitment. Intervals and what could still be hidden are on the Blinds sheet.

**Table 3. Blinds, percent of genome copies**

| **Blind** | **Composition**                                | **Blind** | **Composition**                                                                     |
|-----------|------------------------------------------------|-----------|-------------------------------------------------------------------------------------|
| BL01      | Kentucky I 99.2, Infantis 0.8                  | BL07      | Schwarzengrund 59.8, unlisted serovar 28.9, Enteritidis 11.3                        |
| BL02      | Kentucky I 100                                 | BL08      | Infantis 48.7, Thompson 47.0, Montevideo I 4.3                                      |
| BL03      | Vaccine strain 75.3, field Typhimurium 24.7    | BL09      | Heidelberg 81.0, field Typhimurium 19.0                                             |
| BL04      | Vaccine strain 100                             | BL10      | Kentucky I 61.7, Schwarzengrund 23.9, Senftenberg 9.8, Mbandaka 3.6, Braenderup 0.9 |
| BL05      | Unlisted serovar 59.1, Kentucky I 40.9         | BL11      | Kentucky I 79.2, Kentucky II 19.0, Hadar 1.8                                        |
| BL06      | Kentucky I 92.1, Infantis 5.1, Enteritidis 2.8 | BL12      | Infantis 87.3, field Typhimurium 12.7                                               |

#### 4. Where not to trust it

- **Shares are from enriched broth, not from the ceca.** If Infantis outgrows the other serovars, or lags them, by the same factor in both programs, the decision holds (Table 2). A bias that differed between programs would have to be twofold to lift the upper limit to 0.5.

- **Six pools cannot support a 0.5% Infantis call:** BEA-H2-C1, BOY-H4-C1, BOY-H4-C4, CLO-H1-C1, FER-H1-C1 and NET-H8-C3. Their LODs are 0.56 to 1.02%. Five had DNA near 5 ng/µL. Only 25 pools support 0.5% for all 47 profiles in use. Most of the rest fall short for Kentucky itself, which is far above 0.5% in every pool. Library_limits has the statement for each library.

- **Vaccine or field strain rests on three spacers.** A field strain missing the same three would be called vaccine. In the low-DNA well of BEA-H1-C2 the two could not be separated; the second well and the pooled fit could.

- **Some serovars look identical:** Typhimurium and I 4,\[5\],12:i:-; Hadar and Istanbul.

- **30 of the 47 profiles include spacers we never ran as a control.** Their yields are predicted from GC content. The intervals are wider and untested. None was called in the trial or the blinds. Thompson (BL08) was run alone but never in a mix, so its split with Infantis is less certain.

- **An unlisted serovar is found only if it is in three or more samples,** and its name has to come from culture or sequencing.

- **The trial is eight farms, one flock and one sampling at processing.** It cannot show what happens to Infantis over several flocks on the program.

#### 5. What needs action

| **Finding**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | **Who**      | **When**                  |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|---------------------------|
| **Tullos.** A group D Salmonella that is not in our library is in all 12 pools, in similar amounts in both houses, so nothing points to the program. The two referred colonies (FSFH-26-5383, FSFH-26-5391: O:9, H antigens not resolved) are from pools that hold it. Unresolved H antigens can mean a nonmotile strain, and the records note down hens from a neighboring pasture. Fowl typhoid or pullorum is a possibility, not a finding. Both are reportable to the State Veterinarian. Call the reference lab, and hold phase 2 chicks from Tullos until it is named. BL05 and BL07 hold the same organism, so the sealed sheet may name it. | Kavita, Ruth | Today                     |
| **Confirm the two Typhimurium colonies** (FSFH-26-5268, FSFH-26-5290) as vaccine by whole genome sequencing or the maker’s strain test.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Ruth         | Before a customer is told |
| **Enteritidis** is in all six pools of BOY-H4 (Standard), at 1.3 to 9.7%. No pick found it.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Kavita       | This week                 |
| **Library file.** Nettles Montevideo lacks two listed spacers (MtvA6, MtvB8). Add it, the vaccine profile and the unlisted serovar.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Ruth, Sven   | Before the August plates  |

**Assumptions.** Mock percentages are taken as exact; an error in one strain’s stock would shift both programs alike. The unlisted serovar counts as Salmonella in the shares because it carries eight Enteritidis spacers and is in two blinds made from pure cultures. Calls under 0.5% are kept and marked: 22 of the 42 Infantis calls in Standard pools are that low.

## TF-26-04\_SeroSeq\_results.xlsx

[Open the file](output/TF-26-04_SeroSeq_results.xlsx) · Excel workbook, 213 KB

**Sheet: Read\_me**

| SeroSeq serovar calls and shares |   |
|---|---|
| Main result | Infantis burden, New minus Standard: -0.06 log10 MPN/g, 95% interval -0.31 to +0.19, 8 farms. Section 6 decision: GO. |
| Share | Percent of Salmonella genomes in the enriched sample, corrected for array length, spacer yield and reads leaked from other wells. Serovars not in the library file are included when recognized. |
| 95% interval | Covers counting, spacer noise, whole-serovar PCR noise, yield error and cross-talk error. It does not cover growth differences in the enrichment. |
| Call | Evidence of at least 4 standard errors above cross-talk and the other serovars, with the serovar's own spacers present as a set. Calls under 0.5% are kept and marked. |
| LOD | Smallest share that would be called 95% of the time in that library. It depends on reads, on neighbors that leak in, and on what else is present. |
| Infantis not called | Share set to 0.5 x LOD for the burden. Change the yellow cell on Program\_results to test another rule. |
| Names | 'Typhimurium' means field-type Typhimurium or I 4,\[5\],12:i:-. 'Typhimurium, live vaccine' means the Corvane ST array pattern. 'Hadar' may be Istanbul. 'Unlisted' profiles are explained on Unlisted\_features. |
| Yields | fitted on this batch. Spacer noise 0.110, whole-serovar noise 0.072, natural log units. |
| Sheets |   |
| Program\_results | Primary and secondary endpoints, decision, sensitivity |
| House\_results | One line per house |
| Pools | One line per pool with burdens |
| Typhimurium | Vaccine strain against field strain, pool by pool |
| Culture\_vs\_SeroSeq | Colony picks against shares |
| Pool\_calls | Every serovar in every pool |
| Blinds | Committed blind compositions |
| Library\_calls | Every serovar in every PCR well |
| Library\_limits | LOD and the 0.5% statement for every well and sample |
| Unlisted\_features | New serovar profile and off-target organisms |
| Performance | Mocks, false calls, LOD test, replicates |
| Cal\_spacers | Yield of every spacer |
| Cal\_profiles | Profiles as used |
| Cal\_parameters | Model parameters |
| Cross\_talk | Leak rates and empty wells |
| Files read | spacer\_library\_v3.2.xlsx, SS26-07\_plate\_sheet.xlsx, SS26-07\_features\_P1.csv, SS26-07\_features\_P2.csv, SS26-07\_features\_P3.csv, controls\_and\_blinds.xlsx, TF-26-04\_trial\_records.xlsx, TF-26-04\_culture\_picks.csv |

**Sheet: Program\_results**

| TF-26-04: New minus Standard program |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Protocol sections 4 and 6. House value = mean of its pool values in log10 MPN/g. Interval = t interval over the farm differences. |   |   |   |   |   |   |   |
| Cells in the first table are formulas on House\_results, which are formulas on Pools. Change the yellow cell to change the rule for pools where Infantis is not called. |   |   |   |   |   |   |   |
| Share used where Infantis is not called, x pool LOD | 0.5 |   |   |   |   |   |   |
| Endpoint | New minus Standard, log10 | 95% low | 95% high | Fold change | SD of farm differences | Farms | Section 6 decision |
| Infantis burden (primary) | -0.0585 | -0.3063 | 0.1893 | 0.8739 | 0.2964 | 8 | GO |
| Total Salmonella | -1.4269 | -1.6295 | -1.2242 | 0.0374 | 0.2424 | 8 |   |
| Kentucky burden | -1.6153 | -1.8296 | -1.4009 | 0.0243 | 0.2564 | 8 |   |
| Farm | Infantis burden (primary), New minus Standard | Total Salmonella, New minus Standard | Kentucky burden, New minus Standard |   |   |   |   |
| Ferris | -0.0487 | -1.205 | -1.2964 |   |   |   |   |
| Boykin | -0.7112 | -1.8533 | -1.9127 |   |   |   |   |
| Clower | 0.187 | -1.1967 | -1.4495 |   |   |   |   |
| Magee East | 0.0131 | -1.5517 | -1.5938 |   |   |   |   |
| Tullos | -0.2028 | -1.44 | -1.641 |   |   |   |   |
| Beasley | -0.0269 | -1.4567 | -1.7101 |   |   |   |   |
| Nettles | 0.1075 | -1.58 | -1.9974 |   |   |   |   |
| Strong River | 0.2136 | -1.1317 | -1.3213 |   |   |   |   |
| Does the answer depend on how uncalled pools are treated, on one farm, or on uneven growth in enrichment? (fixed values from the script) |   |   |   |   |   |   |   |
| Treatment | Difference, log10 | 95% low | 95% high | SD of farm differences | Section 6 decision |   |   |
| 0.5 x LOD (primary) | -0.0585 | -0.3063 | 0.1893 | 0.2964 | GO |   |   |
| 1 x LOD (highest share that could be missed) | -0.0962 | -0.3712 | 0.1789 | 0.329 | GO |   |   |
| 0.1 x LOD | 0.0288 | -0.1584 | 0.2161 | 0.2239 | GO |   |   |
| 0.01 x LOD | 0.1538 | 0.0361 | 0.2715 | 0.1408 | Both met: sponsor decides |   |   |
| Model estimate without a call threshold, floor 0.01% | 0.0039 | -0.2216 | 0.2294 | 0.2697 | GO |   |   |
| Upper 95% limit of the share | -0.0554 | -0.3022 | 0.1915 | 0.2953 | GO |   |   |
| Primary rule, Ferris left out | -0.0599 | -0.356 | 0.2361 | 0.3201 | GO |   |   |
| Primary rule, Boykin left out | 0.0347 | -0.1004 | 0.1699 | 0.1461 | GO |   |   |
| Primary rule, Clower left out | -0.0936 | -0.3726 | 0.1854 | 0.3017 | GO |   |   |
| Primary rule, Magee East left out | -0.0688 | -0.3634 | 0.2259 | 0.3186 | GO |   |   |
| Primary rule, Tullos left out | -0.0379 | -0.3282 | 0.2524 | 0.3139 | GO |   |   |
| Primary rule, Beasley left out | -0.0631 | -0.3588 | 0.2327 | 0.3198 | GO |   |   |
| Primary rule, Nettles left out | -0.0822 | -0.3706 | 0.2061 | 0.3118 | GO |   |   |
| Primary rule, Strong River left out | -0.0974 | -0.3723 | 0.1775 | 0.2973 | GO |   |   |
| Calls under 0.5% ignored, all set to 0.25% | -0.1331 | -0.4433 | 0.1771 | 0.371 | GO |   |   |
| If Infantis grew 3 times better than the other serovars in enrichment | -0.0109 | -0.2737 | 0.2518 | 0.3143 | GO |   |   |
| If Infantis grew 10 times better than the other serovars in enrichment | 0.0092 | -0.2613 | 0.2797 | 0.3235 | GO |   |   |
| If Infantis grew 3 times worse than the other serovars in enrichment | -0.161 | -0.386 | 0.0639 | 0.269 | GO |   |   |
| If Infantis grew 10 times worse than the other serovars in enrichment | -0.363 | -0.5624 | -0.1637 | 0.2385 | GO |   |   |
| 6 of 96 pools have no Infantis call: BEA-H2-C1 (Standard), BOY-H4-C1 (Standard), BOY-H4-C2 (Standard), FER-H1-C6 (Standard), MAG-H6-C2 (Standard), TUL-H2-C6 (Standard). |   |   |   |   |   |   |   |
| Lowering the share given to those pools changes the decision only at 0.015 x LOD or less (then: Both met: sponsor decides). |   |   |   |   |   |   |   |

**Sheet: House\_results**

| House values |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Means are formulas on the Pools sheet. 'Present' counts pools of the six with a call, and the range of shares. |   |   |   |   |   |   |   |   |   |
| The Infantis mean uses the non-detect rule set on Program\_results. |   |   |   |   |   |   |   |   |   |
| House | Farm | Program | Total Salmonella, log10 MPN/g | Pools with Infantis called (of 6) | Infantis burden, log10 MPN/g | Infantis share, median of pools, % | Kentucky burden, log10 MPN/g | Serovars present: pools with a call, range of share % | Field note |
| FER-H1 | Ferris | Standard | 3.6183 | 5 | 1.2766 | 0.3104 | 3.6121 | Kentucky I (ST152): 6 (95.0 to 100.0); Infantis: 5 (0.1 to 5.0) |   |
| FER-H2 | Ferris | New | 2.4133 | 6 | 1.2279 | 6.1618 | 2.3157 | Kentucky I (ST152): 6 (58.3 to 96.7); Typhimurium, live vaccine: 6 (1.9 to 24.0); Infantis: 6 (1.4 to 23.7) |   |
| BOY-H3 | Boykin | New | 2.2533 | 6 | 1.0162 | 6.915 | 2.1709 | Kentucky I (ST152): 6 (71.4 to 96.6); Infantis: 6 (1.0 to 15.7); Typhimurium, live vaccine: 5 (2.4 to 14.8) |   |
| BOY-H4 | Boykin | Standard | 4.1067 | 4 | 1.7274 | 0.9368 | 4.0836 | Kentucky I (ST152): 6 (88.3 to 98.6); Enteritidis: 6 (1.3 to 9.7); Infantis: 4 (0.1 to 2.3) |   |
| CLO-H1 | Clower | Standard | 3.7067 | 6 | 1.3936 | 0.6803 | 3.6874 | Kentucky I (ST152): 6 (91.3 to 99.2); Schwarzengrund: 6 (0.6 to 7.6); Infantis: 6 (0.1 to 1.4) |   |
| CLO-H2 | Clower | New | 2.51 | 6 | 1.5806 | 14.5418 | 2.238 | Kentucky I (ST152): 6 (23.2 to 65.9); Schwarzengrund: 6 (10.2 to 43.7); Infantis: 6 (5.6 to 17.8); Typhimurium, live vaccine: 5 (1.2 to 17.2) |   |
| MAG-H5 | Magee East | New | 2.5717 | 6 | 1.5075 | 8.6767 | 2.5064 | Kentucky I (ST152): 6 (78.0 to 92.0); Infantis: 6 (2.5 to 19.8); Typhimurium, live vaccine: 4 (2.2 to 10.8) |   |
| MAG-H6 | Magee East | Standard | 4.1233 | 5 | 1.4944 | 0.1957 | 4.1002 | Kentucky I (ST152): 6 (92.3 to 97.8); Typhimurium: 6 (2.2 to 7.4); Infantis: 5 (0.2 to 0.6) | Litter not top dressed, reused 5th flock |
| TUL-H2 | Tullos | Standard | 3.9433 | 5 | 1.4786 | 0.2303 | 3.9305 | Kentucky I (ST152): 6 (92.1 to 99.7); Unlisted-1 (O group D1 type): 6 (0.3 to 4.9); Infantis: 5 (0.1 to 3.3) | Down hens from neighboring pasture seen day 30 |
| TUL-H3 | Tullos | New | 2.5033 | 6 | 1.2758 | 6.9817 | 2.2896 | Kentucky I (ST152): 6 (36.4 to 78.1); Unlisted-1 (O group D1 type): 6 (12.8 to 36.2); Infantis: 6 (1.4 to 27.4); Typhimurium, live vaccine: 3 (1.8 to 4.3) |   |
| BEA-H1 | Beasley | New | 2.405 | 6 | 1.6374 | 14.5177 | 2.1472 | Kentucky I (ST152): 6 (36.2 to 83.2); Infantis: 6 (10.3 to 41.4); Typhimurium: 6 (2.3 to 21.2); Typhimurium, live vaccine: 6 (4.2 to 17.0) | Water line down about 20 h on day 14, booster finished day 15 |
| BEA-H2 | Beasley | Standard | 3.8617 | 5 | 1.6642 | 0.541 | 3.8573 | Kentucky I (ST152): 6 (96.8 to 100.0); Infantis: 5 (0.2 to 3.2) |   |
| NET-H7 | Nettles | Standard | 4.0683 | 6 | 1.7703 | 0.321 | 4.0582 | Kentucky I (ST152): 6 (95.3 to 99.0); Infantis: 6 (0.3 to 3.0); Montevideo I: 6 (0.8 to 2.2) |   |
| NET-H8 | Nettles | New | 2.4883 | 6 | 1.8778 | 24.6756 | 2.0609 | Kentucky I (ST152): 6 (11.4 to 75.0); Infantis: 6 (11.9 to 48.4); Montevideo I: 6 (11.9 to 38.8); Typhimurium, live vaccine: 5 (1.3 to 6.1) |   |
| STR-H1 | Strong River | Standard | 3.66 | 6 | 1.6086 | 1.3562 | 3.6536 | Kentucky I (ST152): 6 (96.7 to 99.9); Infantis: 6 (0.1 to 3.3) |   |
| STR-H2 | Strong River | New | 2.5283 | 6 | 1.8223 | 22.3753 | 2.3323 | Kentucky I (ST152): 6 (27.5 to 95.8); Infantis: 6 (4.2 to 69.9); Typhimurium, live vaccine: 5 (1.0 to 13.2) |   |

**Sheet: Pools**

| Cecal pools: one line per pool, PCR wells of a pool fitted together |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Burden = log10 MPN/g + log10(share). Where Infantis is not called the share used is the multiple of the LOD set on Program\_results. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Full list of serovars per pool is on Pool\_calls. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | House | Farm | Program | Total Salmonella, log10 MPN/g | PCR wells | Infantis called? | Infantis share, % | 95% low, % | 95% high, % | Infantis LOD, % | Share used for burden, % | Infantis burden, log10 MPN/g | Kentucky I share, % | Kentucky burden, log10 MPN/g | Other serovars, share % |
| BEA-H1-C1 | BEA-H1 | Beasley | New | 2.42 | 1 | yes | 11.6325 | 9.6922 | 13.9016 | 0.4097 | 11.6325 | 1.4857 | 69.3043 | 2.2608 | Typhimurium, live vaccine 14.15; Typhimurium 4.91 |
| BEA-H1-C2 | BEA-H1 | Beasley | New | 2.24 | 2 | yes | 12.044 | 10.4142 | 13.8893 | 0.447 | 12.044 | 1.3208 | 49.8185 | 1.9374 | Typhimurium 21.19; Typhimurium, live vaccine 16.95 |
| BEA-H1-C3 | BEA-H1 | Beasley | New | 2.29 | 1 | yes | 24.3796 | 21.1552 | 27.9214 | 0.207 | 24.3796 | 1.677 | 45.1626 | 1.9448 | Typhimurium, live vaccine 17.03; Typhimurium 13.43 |
| BEA-H1-C4 | BEA-H1 | Beasley | New | 2.17 | 1 | yes | 41.434 | 37.0325 | 45.9766 | 0.2271 | 41.434 | 1.7874 | 36.2222 | 1.729 | Typhimurium 12.23; Typhimurium, live vaccine 10.12 |
| BEA-H1-C5 | BEA-H1 | Beasley | New | 2.41 | 2 | yes | 16.9914 | 15.1311 | 19.0292 | 0.1993 | 16.9914 | 1.6402 | 60.3928 | 2.191 | Typhimurium 11.34; Typhimurium, live vaccine 11.27 |
| BEA-H1-C6 | BEA-H1 | Beasley | New | 2.9 | 1 | yes | 10.3069 | 8.4823 | 12.4706 | 0.2899 | 10.3069 | 1.9131 | 83.1962 | 2.8201 | Typhimurium, live vaccine 4.20; Typhimurium 2.30 |
| BEA-H2-C1 | BEA-H2 | Beasley | Standard | 4.19 | 1 | no |   |   |   | 0.8999 | 0.45 | 1.8432 | 100 | 4.19 |   |
| BEA-H2-C2 | BEA-H2 | Beasley | Standard | 3.96 | 2 | yes | 0.2067 | 0.1594 | 0.268 | 0.0889 | 0.2067 | 1.2753 | 99.7933 | 3.9591 |   |
| BEA-H2-C3 | BEA-H2 | Beasley | Standard | 3.64 | 1 | yes | 3.2097 | 2.5657 | 4.0086 | 0.1575 | 3.2097 | 2.1465 | 96.7903 | 3.6258 |   |
| BEA-H2-C4 | BEA-H2 | Beasley | Standard | 3.65 | 1 | yes | 0.6319 | 0.473 | 0.8439 | 0.2199 | 0.6319 | 1.4507 | 99.3681 | 3.6472 |   |
| BEA-H2-C5 | BEA-H2 | Beasley | Standard | 3.13 | 2 | yes | 1.7263 | 1.4445 | 2.062 | 0.0839 | 1.7263 | 1.3671 | 98.2737 | 3.1224 |   |
| BEA-H2-C6 | BEA-H2 | Beasley | Standard | 4.6 | 1 | yes | 0.2008 | 0.1104 | 0.365 | 0.2926 | 0.2008 | 1.9027 | 99.7992 | 4.5991 |   |
| BOY-H3-C1 | BOY-H3 | Boykin | New | 2.15 | 1 | yes | 0.9794 | 0.7644 | 1.2541 | 0.1279 | 0.9794 | 0.141 | 96.5912 | 2.1349 | Typhimurium, live vaccine 2.43 |
| BOY-H3-C2 | BOY-H3 | Boykin | New | 2.14 | 2 | yes | 4.8709 | 4.2242 | 5.6108 | 0.114 | 4.8709 | 0.8276 | 80.3689 | 2.0451 | Typhimurium, live vaccine 14.76 |
| BOY-H3-C3 | BOY-H3 | Boykin | New | 2.07 | 1 | yes | 8.9591 | 7.4026 | 10.8046 | 0.0706 | 8.9591 | 1.0223 | 81.6667 | 1.982 | Typhimurium, live vaccine 9.37 |
| BOY-H3-C4 | BOY-H3 | Boykin | New | 2.28 | 1 | yes | 14.1114 | 11.8129 | 16.7721 | 0.3556 | 14.1114 | 1.4296 | 71.3797 | 2.1336 | Typhimurium, live vaccine 14.51 |
| BOY-H3-C5 | BOY-H3 | Boykin | New | 2.42 | 2 | yes | 3.9995 | 3.4242 | 4.6668 | 0.0849 | 3.9995 | 1.022 | 96.0005 | 2.4023 |   |
| BOY-H3-C6 | BOY-H3 | Boykin | New | 2.46 | 1 | yes | 15.6674 | 13.119 | 18.6049 | 0.1529 | 15.6674 | 1.655 | 73.6706 | 2.3273 | Typhimurium, live vaccine 10.66 |
| BOY-H4-C1 | BOY-H4 | Boykin | Standard | 4.31 | 1 | no |   |   |   | 0.6282 | 0.3141 | 1.8071 | 97.0928 | 4.2972 | Enteritidis 2.91 |
| BOY-H4-C2 | BOY-H4 | Boykin | Standard | 4.66 | 2 | no |   |   |   | 0.0602 | 0.0301 | 1.1386 | 98.4463 | 4.6532 | Enteritidis 1.55 |
| BOY-H4-C3 | BOY-H4 | Boykin | Standard | 4.14 | 1 | yes | 0.0758 | 0.0447 | 0.1285 | 0.0792 | 0.0758 | 1.0197 | 98.639 | 4.134 | Enteritidis 1.29 |
| BOY-H4-C4 | BOY-H4 | Boykin | Standard | 3.57 | 1 | yes | 2.0335 | 1.5226 | 2.7112 | 0.5649 | 2.0335 | 1.8782 | 88.3147 | 3.516 | Enteritidis 9.65 |
| BOY-H4-C5 | BOY-H4 | Boykin | Standard | 3.84 | 2 | yes | 1.5595 | 1.3149 | 1.8486 | 0.0613 | 1.5595 | 2.033 | 92.4464 | 3.8059 | Enteritidis 5.99 |
| BOY-H4-C6 | BOY-H4 | Boykin | Standard | 4.12 | 1 | yes | 2.3324 | 1.8652 | 2.9132 | 0.1374 | 2.3324 | 2.4878 | 94.4574 | 4.0952 | Enteritidis 3.21 |
| CLO-H1-C1 | CLO-H1 | Clower | Standard | 3.24 | 1 | yes | 1.041 | 0.6873 | 1.5737 | 0.7393 | 1.041 | 1.2574 | 91.3314 | 3.2006 | Schwarzengrund 7.63 |
| CLO-H1-C2 | CLO-H1 | Clower | Standard | 3.95 | 2 | yes | 1.4032 | 1.1799 | 1.668 | 0.0929 | 1.4032 | 2.0971 | 98.0402 | 3.9414 | Schwarzengrund 0.56 |
| CLO-H1-C3 | CLO-H1 | Clower | Standard | 3.18 | 1 | yes | 0.3945 | 0.299 | 0.5203 | 0.0861 | 0.3945 | 0.776 | 95.4282 | 3.1597 | Schwarzengrund 4.18 |
| CLO-H1-C4 | CLO-H1 | Clower | Standard | 4.17 | 1 | yes | 0.0666 | 0.0379 | 0.117 | 0.0786 | 0.0666 | 0.9934 | 99.232 | 4.1667 | Schwarzengrund 0.70 |
| CLO-H1-C5 | CLO-H1 | Clower | Standard | 3.71 | 2 | yes | 0.3571 | 0.2792 | 0.4566 | 0.1465 | 0.3571 | 1.2628 | 93.2413 | 3.6796 | Schwarzengrund 6.40 |
| CLO-H1-C6 | CLO-H1 | Clower | Standard | 3.99 | 1 | yes | 0.966 | 0.7581 | 1.2302 | 0.1099 | 0.966 | 1.975 | 96.9771 | 3.9767 | Schwarzengrund 2.06 |
| CLO-H2-C1 | CLO-H2 | Clower | New | 2.3 | 1 | yes | 16.8597 | 14.2998 | 19.772 | 0.1809 | 16.8597 | 1.5268 | 60.722 | 2.0833 | Schwarzengrund 17.18; Typhimurium, live vaccine 5.24 |
| CLO-H2-C2 | CLO-H2 | Clower | New | 2.42 | 2 | yes | 15.9129 | 14.2471 | 17.7332 | 0.1323 | 15.9129 | 1.6218 | 23.1897 | 1.7853 | Schwarzengrund 43.71; Typhimurium, live vaccine 17.19 |
| CLO-H2-C3 | CLO-H2 | Clower | New | 2.6 | 1 | yes | 17.7841 | 15.0886 | 20.843 | 0.2939 | 17.7841 | 1.85 | 61.4971 | 2.3889 | Schwarzengrund 20.72 |
| CLO-H2-C4 | CLO-H2 | Clower | New | 2.46 | 1 | yes | 7.5286 | 6.2737 | 9.0103 | 0.2008 | 7.5286 | 1.3367 | 63.8297 | 2.265 | Schwarzengrund 18.82; Typhimurium, live vaccine 9.82 |
| CLO-H2-C5 | CLO-H2 | Clower | New | 2.46 | 2 | yes | 13.1706 | 11.6561 | 14.8489 | 0.1027 | 13.1706 | 1.5796 | 65.9137 | 2.279 | Typhimurium, live vaccine 10.70; Schwarzengrund 10.22 |
| CLO-H2-C6 | CLO-H2 | Clower | New | 2.82 | 1 | yes | 5.6089 | 4.6331 | 6.7757 | 0.3359 | 5.6089 | 1.5689 | 64.0368 | 2.6264 | Schwarzengrund 29.12; Typhimurium, live vaccine 1.23 |
| FER-H1-C1 | FER-H1 | Ferris | Standard | 2.84 | 1 | yes | 5.025 | 3.95 | 6.3733 | 1.0193 | 5.025 | 1.5411 | 94.975 | 2.8176 |   |
| FER-H1-C2 | FER-H1 | Ferris | Standard | 3.75 | 2 | yes | 0.3624 | 0.2881 | 0.4558 | 0.0932 | 0.3624 | 1.3092 | 99.6376 | 3.7484 |   |
| FER-H1-C3 | FER-H1 | Ferris | Standard | 3.85 | 1 | yes | 0.2585 | 0.1863 | 0.3585 | 0.1001 | 0.2585 | 1.2625 | 99.7415 | 3.8489 |   |
| FER-H1-C4 | FER-H1 | Ferris | Standard | 3.01 | 1 | yes | 2.6944 | 2.1649 | 3.3489 | 0.0699 | 2.6944 | 1.4405 | 97.3056 | 2.9981 |   |
| FER-H1-C5 | FER-H1 | Ferris | Standard | 4.12 | 2 | yes | 0.1165 | 0.0788 | 0.172 | 0.0915 | 0.1165 | 1.1862 | 99.8835 | 4.1195 |   |
| FER-H1-C6 | FER-H1 | Ferris | Standard | 4.14 | 1 | no |   |   |   | 0.1205 | 0.0603 | 0.92 | 100 | 4.14 |   |
| FER-H2-C1 | FER-H2 | Ferris | New | 2.68 | 1 | yes | 7.9299 | 6.4622 | 9.6962 | 0.2138 | 7.9299 | 1.5793 | 88.5447 | 2.6272 | Typhimurium, live vaccine 3.53 |
| FER-H2-C2 | FER-H2 | Ferris | New | 2.52 | 2 | yes | 23.6582 | 21.0522 | 26.4786 | 0.1814 | 23.6582 | 1.894 | 65.0069 | 2.333 | Typhimurium, live vaccine 11.33 |
| FER-H2-C3 | FER-H2 | Ferris | New | 2.5 | 1 | yes | 4.3937 | 3.566 | 5.4029 | 0.2266 | 4.3937 | 1.1428 | 88.7783 | 2.4483 | Typhimurium, live vaccine 6.83 |
| FER-H2-C4 | FER-H2 | Ferris | New | 1.67 | 1 | yes | 17.694 | 15.0337 | 20.7103 | 0.3195 | 17.694 | 0.9178 | 58.2655 | 1.4354 | Typhimurium, live vaccine 24.04 |
| FER-H2-C5 | FER-H2 | Ferris | New | 2.38 | 2 | yes | 3.7926 | 3.2357 | 4.441 | 0.1482 | 3.7926 | 0.9589 | 90.1601 | 2.335 | Typhimurium, live vaccine 6.05 |
| FER-H2-C6 | FER-H2 | Ferris | New | 2.73 | 1 | yes | 1.3952 | 1.0937 | 1.7783 | 0.2512 | 1.3952 | 0.8746 | 96.7055 | 2.7155 | Typhimurium, live vaccine 1.90 |
| MAG-H5-C1 | MAG-H5 | Magee East | New | 2.44 | 1 | yes | 8.0435 | 6.5518 | 9.8391 | 0.1344 | 8.0435 | 1.3454 | 91.9565 | 2.4036 |   |
| MAG-H5-C2 | MAG-H5 | Magee East | New | 2.54 | 2 | yes | 13.9218 | 12.1974 | 15.8461 | 0.0752 | 13.9218 | 1.6837 | 81.9768 | 2.4537 | Typhimurium, live vaccine 4.10 |
| MAG-H5-C3 | MAG-H5 | Magee East | New | 2.43 | 1 | yes | 19.7999 | 16.5847 | 23.4631 | 0.3171 | 19.7999 | 1.7267 | 78.0253 | 2.3222 | Typhimurium, live vaccine 2.17 |
| MAG-H5-C4 | MAG-H5 | Magee East | New | 2.93 | 1 | yes | 8.4885 | 6.9099 | 10.3876 | 0.191 | 8.4885 | 1.8588 | 91.5115 | 2.8915 |   |
| MAG-H5-C5 | MAG-H5 | Magee East | New | 2.4 | 2 | yes | 8.8648 | 7.6924 | 10.1962 | 0.1217 | 8.8648 | 1.3477 | 86.9352 | 2.3392 | Typhimurium, live vaccine 4.20 |
| MAG-H5-C6 | MAG-H5 | Magee East | New | 2.69 | 1 | yes | 2.4702 | 1.9914 | 3.0606 | 0.17 | 2.4702 | 1.0827 | 86.7482 | 2.6283 | Typhimurium, live vaccine 10.78 |
| MAG-H6-C1 | MAG-H6 | Magee East | Standard | 4.2 | 1 | yes | 0.1956 | 0.1148 | 0.333 | 0.2418 | 0.1956 | 1.4914 | 95.0447 | 4.1779 | Typhimurium 4.76 |
| MAG-H6-C2 | MAG-H6 | Magee East | Standard | 4.08 | 2 | no |   |   |   | 0.2061 | 0.103 | 1.093 | 97.7736 | 4.0702 | Typhimurium 2.23 |

… (40 more rows and more columns in the original file)

**Sheet: Typhimurium**

| Typhimurium: vaccine strain or field strain |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The control well of the vaccine (Typhimurium, live vaccine) lacks TymA9, TymB13, TymB6, which the field control strain and the spacer library profile carry. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vaccine alone leaves those spacers empty. Only pools with a Typhimurium call are listed. SeroSeq cannot separate field Typhimurium from I 4,\[5\],12:i:-. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | Program | Vaccine strain, % | 95% low, % | 95% high, % | Field type, % | 95% low, % | 95% high, % | Field type upper 95% limit if not called, % | Vaccine upper 95% limit if not called, % | Reads on the telltale spacers | Reads expected there if all were field type | Field type burden, log10 MPN/g | Culture pick |
| BEA-H1-C1 | New | 14.1525 | 11.4499 | 17.3679 | 4.9106 | 3.4573 | 6.931 |   |   | 59 | 225.019 | 1.1111 | Infantis |
| BEA-H1-C2 | New | 16.9486 | 13.0831 | 21.6715 | 21.1889 | 17.2181 | 25.7902 |   |   | 381 | 654.515 | 1.5661 | Infantis |
| BEA-H1-C3 | New | 17.0293 | 13.7194 | 20.9438 | 13.4286 | 10.6435 | 16.8054 |   |   | 362 | 804.252 | 1.418 | Kentucky |
| BEA-H1-C4 | New | 10.1173 | 7.5484 | 13.4334 | 12.2266 | 9.6114 | 15.4318 |   |   | 269 | 501.767 | 1.2573 | Kentucky |
| BEA-H1-C5 | New | 11.274 | 9.2943 | 13.6121 | 11.3418 | 9.4778 | 13.5177 |   |   | 525 | 1001.67 | 1.4647 | Kentucky |
| BEA-H1-C6 | New | 4.1993 | 3.1352 | 5.6036 | 2.2976 | 1.5419 | 3.4108 |   |   | 42 | 117.788 | 1.2613 | Kentucky |
| BOY-H3-C1 | New | 2.4294 | 1.9406 | 3.0375 |   |   |   | 0.1398 |   | 0 | 66.9801 |   | Kentucky |
| BOY-H3-C2 | New | 14.7602 | 12.9421 | 16.7843 |   |   |   | 0.0749 |   | 0 | 802.554 |   | Kentucky |
| BOY-H3-C3 | New | 9.3742 | 7.7484 | 11.2994 |   |   |   | 0.0695 |   | 0 | 514.765 |   | Kentucky |
| BOY-H3-C4 | New | 14.5089 | 12.1525 | 17.2326 |   |   |   | 0.1887 |   | 0 | 292.288 |   | Kentucky |
| BOY-H3-C6 | New | 10.662 | 8.8653 | 12.7717 |   |   |   | 0.1879 |   | 0 | 226.579 |   | Kentucky |
| CLO-H2-C1 | New | 5.2368 | 4.3499 | 6.2927 |   |   |   | 0.2668 |   | 1 | 102.322 |   | Kentucky |
| CLO-H2-C2 | New | 17.1905 | 15.412 | 19.1279 |   |   |   | 0.0936 |   | 0 | 693.928 |   | Kentucky |
| CLO-H2-C4 | New | 9.824 | 8.2227 | 11.6975 |   |   |   | 0.2018 |   | 0 | 185.764 |   | Kentucky |
| CLO-H2-C5 | New | 10.6999 | 9.4438 | 12.1007 |   |   |   | 0.0774 |   | 0 | 540.352 |   | Typhimurium |
| CLO-H2-C6 | New | 1.2323 | 0.9767 | 1.5537 |   |   |   | 0.2248 |   | 0 | 21.8016 |   | Schwarzengrund |
| FER-H2-C1 | New | 3.5255 | 2.8373 | 4.3732 |   |   |   | 0.232 |   | 0 | 60.1549 |   | Kentucky |
| FER-H2-C2 | New | 11.3348 | 9.9539 | 12.88 |   |   |   | 0.1209 |   | 1 | 393.513 |   | Infantis |
| FER-H2-C3 | New | 6.828 | 5.5716 | 8.3426 |   |   |   | 0.1295 |   | 0 | 198.951 |   | Kentucky |
| FER-H2-C4 | New | 24.0405 | 20.612 | 27.8391 |   |   |   | 0.2032 |   | 0 | 467.199 |   | Typhimurium |
| FER-H2-C5 | New | 6.0473 | 5.1828 | 7.0452 |   |   |   | 0.099 |   | 1 | 289.865 |   | Kentucky |
| FER-H2-C6 | New | 1.8993 | 1.5089 | 2.3883 |   |   |   | 0.1493 |   | 0 | 49.1375 |   | Kentucky |
| MAG-H5-C2 | New | 4.1013 | 3.5535 | 4.7295 |   |   |   | 0.0632 |   | 0 | 251.914 |   | Kentucky |
| MAG-H5-C3 | New | 2.1748 | 1.7582 | 2.6874 |   |   |   | 0.163 |   | 0 | 50.3827 |   | Infantis |
| MAG-H5-C5 | New | 4.1999 | 3.6176 | 4.8713 |   |   |   | 0.1061 |   | 1 | 170.079 |   | Kentucky |
| MAG-H5-C6 | New | 10.7816 | 8.8617 | 13.0579 |   |   |   | 0.1375 |   | 0 | 297.789 |   | Kentucky |
| MAG-H6-C1 | Standard |   |   |   | 4.7597 | 3.7799 | 5.8839 |   | 0.9798 | 127 | 115.73 | 2.8776 | Kentucky |
| MAG-H6-C2 | Standard |   |   |   | 2.2264 | 1.7476 | 2.6259 |   | 0.4788 | 92 | 83.4761 | 2.4276 | Kentucky |
| MAG-H6-C3 | Standard |   |   |   | 6.2954 | 5.1157 | 7.725 |   | 1.0891 | 223 | 208.279 | 3.039 | Kentucky |
| MAG-H6-C4 | Standard |   |   |   | 2.5236 | 1.7908 | 3.1612 |   | 0.7327 | 54 | 55.4996 | 2.752 | Kentucky |
| MAG-H6-C5 | Standard |   |   |   | 7.3733 | 5.5534 | 8.5146 |   | 1.8198 | 406 | 468.808 | 2.8677 | Kentucky |
| MAG-H6-C6 | Standard |   |   |   | 6.1831 | 4.8418 | 7.6285 |   | 1.3413 | 104 | 97.4622 | 2.6612 | Kentucky |
| NET-H8-C2 | New | 3.7146 | 3.24 | 4.2558 |   |   |   | 0.2452 |   | 2 | 103.713 |   | Montevideo |
| NET-H8-C3 | New | 3.6203 | 2.9654 | 4.4133 |   |   |   | 0.4076 |   | 0 | 33.7207 |   | Kentucky |
| NET-H8-C4 | New | 1.4494 | 1.1736 | 1.7889 |   |   |   | 0.2104 |   | 0 | 31.896 |   | Infantis |
| NET-H8-C5 | New | 1.2816 | 1.0875 | 1.5098 |   |   |   | 0.1328 |   | 1 | 49.0969 |   | Kentucky |
| NET-H8-C6 | New | 6.0517 | 5.0818 | 7.1928 |   |   |   | 0.1916 |   | 1 | 140.997 |   | Kentucky |
| STR-H2-C2 | New | 2.5951 | 2.2074 | 3.0489 |   |   |   | 0.1755 |   | 3 | 84.4515 |   | Infantis |
| STR-H2-C3 | New | 1.521 | 1.2268 | 1.8843 |   |   |   | 0.196 |   | 1 | 34.0967 |   | Infantis |
| STR-H2-C4 | New | 13.1546 | 11.0334 | 15.6121 |   |   |   | 0.297 |   | 0 | 195.016 |   | Infantis |
| STR-H2-C5 | New | 4.9974 | 4.3328 | 5.7578 |   |   |   | 0.1151 |   | 1 | 201.793 |   | Kentucky |
| STR-H2-C6 | New | 1.0221 | 0.8095 | 1.2897 |   |   |   | 0.1299 |   | 1 | 33.2453 |   | Kentucky |
| TUL-H3-C3 | New | 3.0128 | 2.4648 | 3.6781 |   |   |   | 0.238 |   | 0 | 57.2491 |   | Kentucky |
| TUL-H3-C5 | New | 4.2921 | 3.7403 | 4.9212 |   |   |   | 0.0876 |   | 1 | 207.163 |   | Infantis |
| TUL-H3-C6 | New | 1.7529 | 1.3891 | 2.2098 |   |   |   | 0.3157 |   | 1 | 23.0464 |   | referred, result pending |

**Sheet: Culture\_vs\_SeroSeq**

| Why one colony per pool gave a different picture |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Expected picks = sum over pools of the Infantis share. One colony mostly returns the commonest serovar in the pool. |   |   |   |   |   |   |
| Program | Picks | Infantis picks seen | Picks expected from SeroSeq shares | SD | Pools with Infantis called | Houses with Infantis called |
| New | 48 | 9 | 7.5103 | 2.3396 | 48 | 8 |
| Standard | 48 | 0 | 0.4459 | 0.6598 | 42 | 8 |
| Pool | Program | Isolate | Culture pick | Antigens | SeroSeq on the same pool | Infantis share, % |
| BEA-H1-C1 | New | FSFH-26-5200 | Infantis | 6,7,14:r:1,5 | in pool, Infantis 11.6% | 11.6325 |
| BEA-H1-C2 | New | FSFH-26-5203 | Infantis | 6,7,14:r:1,5 | in pool, Infantis 12.0% | 12.044 |
| BEA-H1-C3 | New | FSFH-26-5205 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 45.2% | 24.3796 |
| BEA-H1-C4 | New | FSFH-26-5206 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 36.2% | 41.434 |
| BEA-H1-C5 | New | FSFH-26-5208 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 60.4% | 16.9914 |
| BEA-H1-C6 | New | FSFH-26-5210 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 83.2% | 10.3069 |
| BEA-H2-C1 | Standard | FSFH-26-5212 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 100.0% |   |
| BEA-H2-C2 | Standard | FSFH-26-5215 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 99.8% | 0.2067 |
| BEA-H2-C3 | Standard | FSFH-26-5216 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 96.8% | 3.2097 |
| BEA-H2-C4 | Standard | FSFH-26-5219 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 99.4% | 0.6319 |
| BEA-H2-C5 | Standard | FSFH-26-5220 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 98.3% | 1.7263 |
| BEA-H2-C6 | Standard | FSFH-26-5222 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 99.8% | 0.2008 |
| BOY-H3-C1 | New | FSFH-26-5225 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 96.6% | 0.9794 |
| BOY-H3-C2 | New | FSFH-26-5226 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 80.4% | 4.8709 |
| BOY-H3-C3 | New | FSFH-26-5228 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 81.7% | 8.9591 |
| BOY-H3-C4 | New | FSFH-26-5231 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 71.4% | 14.1114 |
| BOY-H3-C5 | New | FSFH-26-5232 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 96.0% | 3.9995 |
| BOY-H3-C6 | New | FSFH-26-5235 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 73.7% | 15.6674 |
| BOY-H4-C1 | Standard | FSFH-26-5237 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 97.1% |   |
| BOY-H4-C2 | Standard | FSFH-26-5239 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 98.4% |   |
| BOY-H4-C3 | Standard | FSFH-26-5241 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 98.6% | 0.0758 |
| BOY-H4-C4 | Standard | FSFH-26-5242 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 88.3% | 2.0335 |
| BOY-H4-C5 | Standard | FSFH-26-5245 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 92.4% | 1.5595 |
| BOY-H4-C6 | Standard | FSFH-26-5246 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 94.5% | 2.3324 |
| CLO-H1-C1 | Standard | FSFH-26-5248 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 91.3% | 1.041 |
| CLO-H1-C2 | Standard | FSFH-26-5250 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 98.0% | 1.4032 |
| CLO-H1-C3 | Standard | FSFH-26-5253 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 95.4% | 0.3945 |
| CLO-H1-C4 | Standard | FSFH-26-5254 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 99.2% | 0.0666 |
| CLO-H1-C5 | Standard | FSFH-26-5256 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 93.2% | 0.3571 |
| CLO-H1-C6 | Standard | FSFH-26-5258 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 97.0% | 0.966 |
| CLO-H2-C1 | New | FSFH-26-5260 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 60.7% | 16.8597 |
| CLO-H2-C2 | New | FSFH-26-5263 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 23.2% | 15.9129 |
| CLO-H2-C3 | New | FSFH-26-5264 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 61.5% | 17.7841 |
| CLO-H2-C4 | New | FSFH-26-5267 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 63.8% | 7.5286 |
| CLO-H2-C5 | New | FSFH-26-5268 | Typhimurium | 1,4,\[5\],12:i:1,2 | in pool, Typhimurium, live vaccine 10.7% | 13.1706 |
| CLO-H2-C6 | New | FSFH-26-5270 | Schwarzengrund | 1,4,12,27:d:1,7 | in pool, Schwarzengrund 29.1% | 5.6089 |
| FER-H1-C1 | Standard | FSFH-26-5272 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 95.0% | 5.025 |
| FER-H1-C2 | Standard | FSFH-26-5275 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 99.6% | 0.3624 |
| FER-H1-C3 | Standard | FSFH-26-5276 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 99.7% | 0.2585 |
| FER-H1-C4 | Standard | FSFH-26-5279 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 97.3% | 2.6944 |
| FER-H1-C5 | Standard | FSFH-26-5281 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 99.9% | 0.1165 |
| FER-H1-C6 | Standard | FSFH-26-5282 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 100.0% |   |
| FER-H2-C1 | New | FSFH-26-5285 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 88.5% | 7.9299 |
| FER-H2-C2 | New | FSFH-26-5286 | Infantis | 6,7,14:r:1,5 | in pool, Infantis 23.7% | 23.6582 |
| FER-H2-C3 | New | FSFH-26-5289 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 88.8% | 4.3937 |
| FER-H2-C4 | New | FSFH-26-5290 | Typhimurium | 1,4,\[5\],12:i:1,2 | in pool, Typhimurium, live vaccine 24.0% | 17.694 |
| FER-H2-C5 | New | FSFH-26-5292 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 90.2% | 3.7926 |
| FER-H2-C6 | New | FSFH-26-5294 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 96.7% | 1.3952 |
| MAG-H5-C1 | New | FSFH-26-5296 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 92.0% | 8.0435 |
| MAG-H5-C2 | New | FSFH-26-5299 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 82.0% | 13.9218 |
| MAG-H5-C3 | New | FSFH-26-5301 | Infantis | 6,7,14:r:1,5 | in pool, Infantis 19.8% | 19.7999 |
| MAG-H5-C4 | New | FSFH-26-5303 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 91.5% | 8.4885 |
| MAG-H5-C5 | New | FSFH-26-5304 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 86.9% | 8.8648 |
| MAG-H5-C6 | New | FSFH-26-5306 | Kentucky | 8,20:i:z6 | in pool, Kentucky I (ST152) 86.7% | 2.4702 |

… (42 more rows in the original file)

**Sheet: Pool\_calls**

| Every serovar called in every pool or sample |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| PCR wells of one sample are fitted together. Calls below 0.5% are kept and marked. |   |   |   |   |   |   |   |   |
| Sample | PCR wells | Serovar | Share of Salmonella genomes, % | 95% low, % | 95% high, % | Evidence, z (call at 4) | At or above 0.5%? | Note |
| BEA-H1-C1 | 1 | Kentucky I (ST152) | 69.3043 | 65.1358 | 73.1797 | 252.042 | yes |   |
| BEA-H1-C1 | 1 | Typhimurium, live vaccine | 14.1525 | 11.4499 | 17.3679 | 7.5925 | yes |   |
| BEA-H1-C1 | 1 | Infantis | 11.6325 | 9.6922 | 13.9016 | 174.978 | yes |   |
| BEA-H1-C1 | 1 | Typhimurium | 4.9106 | 3.4573 | 6.931 | 37.6273 | yes |   |
| BEA-H1-C2 | 2 | Kentucky I (ST152) | 49.8185 | 45.7414 | 53.898 | 162.455 | yes |   |
| BEA-H1-C2 | 2 | Typhimurium | 21.1889 | 17.2181 | 25.7902 | 204.091 | yes |   |
| BEA-H1-C2 | 2 | Typhimurium, live vaccine | 16.9486 | 13.0831 | 21.6715 | 6.0814 | yes |   |
| BEA-H1-C2 | 2 | Infantis | 12.044 | 10.4142 | 13.8893 | 161.125 | yes |   |
| BEA-H1-C3 | 1 | Kentucky I (ST152) | 45.1626 | 40.6457 | 49.7606 | 432.304 | yes |   |
| BEA-H1-C3 | 1 | Infantis | 24.3796 | 21.1552 | 27.9214 | 727.225 | yes |   |
| BEA-H1-C3 | 1 | Typhimurium, live vaccine | 17.0293 | 13.7194 | 20.9438 | 7.2188 | yes |   |
| BEA-H1-C3 | 1 | Typhimurium | 13.4286 | 10.6435 | 16.8054 | 241.032 | yes |   |
| BEA-H1-C4 | 1 | Infantis | 41.434 | 37.0325 | 45.9766 | 1136.16 | yes |   |
| BEA-H1-C4 | 1 | Kentucky I (ST152) | 36.2222 | 31.9019 | 40.7772 | 230.621 | yes |   |
| BEA-H1-C4 | 1 | Typhimurium | 12.2266 | 9.6114 | 15.4318 | 176.005 | yes |   |
| BEA-H1-C4 | 1 | Typhimurium, live vaccine | 10.1173 | 7.5484 | 13.4334 | 5.3323 | yes |   |
| BEA-H1-C5 | 2 | Kentucky I (ST152) | 60.3928 | 57.1997 | 63.4996 | 460.998 | yes |   |
| BEA-H1-C5 | 2 | Infantis | 16.9914 | 15.1311 | 19.0292 | 505.868 | yes |   |
| BEA-H1-C5 | 2 | Typhimurium | 11.3418 | 9.4778 | 13.5177 | 348.527 | yes |   |
| BEA-H1-C5 | 2 | Typhimurium, live vaccine | 11.274 | 9.2943 | 13.6121 | 8.2719 | yes |   |
| BEA-H1-C6 | 1 | Kentucky I (ST152) | 83.1962 | 80.3301 | 85.7189 | 470.426 | yes |   |
| BEA-H1-C6 | 1 | Infantis | 10.3069 | 8.4823 | 12.4706 | 220.944 | yes |   |
| BEA-H1-C6 | 1 | Typhimurium, live vaccine | 4.1993 | 3.1352 | 5.6036 | 5.3649 | yes |   |
| BEA-H1-C6 | 1 | Typhimurium | 2.2976 | 1.5419 | 3.4108 | 25.1858 | yes |   |
| BEA-H2-C1 | 1 | Kentucky I (ST152) | 100 | 98.5549 | 100 | 122.325 | yes |   |
| BEA-H2-C2 | 2 | Kentucky I (ST152) | 99.7933 | 99.732 | 99.8406 | 1485.38 | yes |   |
| BEA-H2-C2 | 2 | Infantis | 0.2067 | 0.1594 | 0.268 | 14.0739 | no, below 0.5% |   |
| BEA-H2-C3 | 1 | Kentucky I (ST152) | 96.7903 | 95.9914 | 97.4343 | 757.33 | yes |   |
| BEA-H2-C3 | 1 | Infantis | 3.2097 | 2.5657 | 4.0086 | 132.526 | yes |   |
| BEA-H2-C4 | 1 | Kentucky I (ST152) | 99.3681 | 99.1561 | 99.527 | 825.969 | yes |   |
| BEA-H2-C4 | 1 | Infantis | 0.6319 | 0.473 | 0.8439 | 17.7348 | yes |   |
| BEA-H2-C5 | 2 | Kentucky I (ST152) | 98.2737 | 97.938 | 98.5555 | 1436.37 | yes |   |
| BEA-H2-C5 | 2 | Infantis | 1.7263 | 1.4445 | 2.062 | 123.176 | yes |   |
| BEA-H2-C6 | 1 | Kentucky I (ST152) | 99.7992 | 99.635 | 99.8896 | 769.804 | yes |   |
| BEA-H2-C6 | 1 | Infantis | 0.2008 | 0.1104 | 0.365 | 4.1669 | no, below 0.5% |   |
| BOY-H3-C1 | 1 | Kentucky I (ST152) | 96.5912 | 95.8417 | 97.2096 | 987.464 | yes |   |
| BOY-H3-C1 | 1 | Typhimurium, live vaccine | 2.4294 | 1.9406 | 3.0375 | 128.759 | yes |   |
| BOY-H3-C1 | 1 | Infantis | 0.9794 | 0.7644 | 1.2541 | 49.9563 | yes |   |
| BOY-H3-C2 | 2 | Kentucky I (ST152) | 80.3689 | 78.0187 | 82.5242 | 1158.63 | yes |   |
| BOY-H3-C2 | 2 | Typhimurium, live vaccine | 14.7602 | 12.9421 | 16.7843 | 1362.59 | yes |   |
| BOY-H3-C2 | 2 | Infantis | 4.8709 | 4.2242 | 5.6108 | 259.596 | yes |   |
| BOY-H3-C3 | 1 | Kentucky I (ST152) | 81.6667 | 78.6315 | 84.3565 | 1755.16 | yes |   |
| BOY-H3-C3 | 1 | Typhimurium, live vaccine | 9.3742 | 7.7484 | 11.2994 | 1071.63 | yes |   |
| BOY-H3-C3 | 1 | Infantis | 8.9591 | 7.4026 | 10.8046 | 815.59 | yes |   |
| BOY-H3-C4 | 1 | Kentucky I (ST152) | 71.3797 | 67.2806 | 75.1549 | 730.641 | yes |   |
| BOY-H3-C4 | 1 | Typhimurium, live vaccine | 14.5089 | 12.1525 | 17.2326 | 749.634 | yes |   |
| BOY-H3-C4 | 1 | Infantis | 14.1114 | 11.8129 | 16.7721 | 238.187 | yes |   |
| BOY-H3-C5 | 2 | Kentucky I (ST152) | 96.0005 | 95.3332 | 96.5758 | 1583.2 | yes |   |
| BOY-H3-C5 | 2 | Infantis | 3.9995 | 3.4242 | 4.6668 | 291.283 | yes |   |
| BOY-H3-C6 | 1 | Kentucky I (ST152) | 73.6706 | 69.7414 | 77.256 | 700.98 | yes |   |
| BOY-H3-C6 | 1 | Infantis | 15.6674 | 13.119 | 18.6049 | 666.871 | yes |   |
| BOY-H3-C6 | 1 | Typhimurium, live vaccine | 10.662 | 8.8653 | 12.7717 | 473.99 | yes |   |
| BOY-H4-C1 | 1 | Kentucky I (ST152) | 97.0928 | 95.8848 | 97.9538 | 182.267 | yes |   |
| BOY-H4-C1 | 1 | Enteritidis | 2.9072 | 2.0462 | 4.1152 | 12.5351 | yes |   |
| BOY-H4-C2 | 2 | Kentucky I (ST152) | 98.4463 | 98.1314 | 98.7088 | 1440.6 | yes |   |
| BOY-H4-C2 | 2 | Enteritidis | 1.5537 | 1.2912 | 1.8686 | 85.0589 | yes |   |
| BOY-H4-C3 | 1 | Kentucky I (ST152) | 98.639 | 98.2565 | 98.9385 | 1507.07 | yes |   |

… (222 more rows in the original file)

**Sheet: Blinds**

| Blind panel: committed compositions, made before the sealed sheet was opened |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Both PCR wells fitted together. Shares are percent of genome copies. The first table also gives what could still be hidden in each mix. |   |   |   |   |   |   |   |   |   |
| Serovars that share one array pattern cannot be separated: Hadar or Istanbul; Typhimurium or I 4,\[5\],12:i:-. |   |   |   |   |   |   |   |   |   |
| Blind | PCR wells | Committed composition, % | Infantis LOD where not called, % | Median LOD, % | Uncalled serovar with the widest limit | Its upper 95% limit, % | Uncalled serovar with most evidence | Its z (call at 4) | What the pair of wells can support |
| BL01 | 2 | Kentucky I (ST152) 99.2 + Infantis 0.8 |   | 0.0504 | Senftenberg | 0.0523 | Senftenberg | 1.2402 | Supports 0.5% for every serovar in the library file |
| BL02 | 2 | Kentucky I (ST152) 100.0 | 0.3393 | 0.2357 | Cerro | 0.28 | Cerro | 1.7921 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.73%), Enteritidis (0.62%) |
| BL03 | 2 | Typhimurium, live vaccine 75.3 + Typhimurium 24.7 | 0.2234 | 0.1142 | Kentucky I (ST152) | 0.0953 | Kiambu | 1.4698 | Supports 0.5% for Infantis. Not for: Typhimurium, live vaccine (9.18%) |
| BL04 | 2 | Typhimurium, live vaccine 100.0 | 0.1653 | 0.1114 | Kentucky I (ST152) | 0.1705 | Give | 1.6877 | Supports 0.5% for every serovar in the library file |
| BL05 | 2 | Unlisted-1 (O group D1 type) 59.1 + Kentucky I (ST152) 40.9 | 0.0776 | 0.0648 | Enteritidis | 0.0941 | Typhimurium, live vaccine | 1.7091 | Supports 0.5% for every serovar in the library file |
| BL06 | 2 | Kentucky I (ST152) 92.1 + Infantis 5.1 + Enteritidis 2.8 |   | 0.0494 | Kentucky II (ST198) | 0.0559 | Alachua | 0.804 | Supports 0.5% for every serovar in the library file |
| BL07 | 2 | Schwarzengrund 59.8 + Unlisted-1 (O group D1 type) 28.9 + Enteritidis 11.3 | 0.0818 | 0.0482 | Kentucky I (ST152) | 0.0814 | Infantis | 2.2095 | Supports 0.5% for every serovar in the library file |
| BL08 | 2 | Infantis 48.7 + Thompson 47.0 + Montevideo I 4.3 |   | 0.0681 | Give | 0.0707 | Putten | 1.9629 | Supports 0.5% for every serovar in the library file |
| BL09 | 2 | Heidelberg 81.0 + Typhimurium 19.0 | 0.205 | 0.1068 | Typhimurium, live vaccine | 2.1191 | Montevideo I | 1.5591 | Supports 0.5% for Infantis. Not for: Typhimurium, live vaccine (6.92%) |
| BL10 | 2 | Kentucky I (ST152) 61.7 + Schwarzengrund 23.9 + Senftenberg 9.8 + Mbandaka 3.6 + Braenderup 0.9 | 0.0909 | 0.061 | Enteritidis | 0.0706 | Bareilly | 1.7588 | Supports 0.5% for every serovar in the library file |
| BL11 | 2 | Kentucky I (ST152) 79.2 + Kentucky II (ST198) 19.0 + Hadar 1.8 | 0.0912 | 0.0526 | Newport III | 0.0382 | Braenderup | 1.4791 | Supports 0.5% for every serovar in the library file |
| BL12 | 2 | Infantis 87.3 + Typhimurium 12.7 |   | 0.113 | Typhimurium, live vaccine | 1.8469 | Newport III | 1.2332 | Supports 0.5% for Infantis. Not for: Typhimurium, live vaccine (5.14%) |
| Every serovar with its interval |   |   |   |   |   |   |   |   |   |
| Sample | PCR wells | Serovar | Share of Salmonella genomes, % | 95% low, % | 95% high, % | Evidence, z (call at 4) | Note |   |   |
| BL01 | 2 | Kentucky I (ST152) | 99.2375 | 99.0884 | 99.3623 | 3194.67 |   |   |   |
| BL01 | 2 | Infantis | 0.7625 | 0.6377 | 0.9116 | 48.3872 |   |   |   |
| BL02 | 2 | Kentucky I (ST152) | 100 | 99.72 | 100 | 852.877 |   |   |   |
| BL03 | 2 | Typhimurium, live vaccine | 75.2958 | 70.9919 | 79.1487 | 14.497 |   |   |   |
| BL03 | 2 | Typhimurium | 24.7042 | 20.8513 | 29.0081 | 384.346 |   |   |   |
| BL04 | 2 | Typhimurium, live vaccine | 100 | 99.8295 | 100 | 4217.41 |   |   |   |
| BL05 | 2 | Unlisted-1 (O group D1 type) | 59.0855 | 55.2438 | 62.8194 | 6140.32 |   |   |   |
| BL05 | 2 | Kentucky I (ST152) | 40.9145 | 37.1806 | 44.7562 | 1336.58 |   |   |   |
| BL06 | 2 | Kentucky I (ST152) | 92.0634 | 90.9701 | 93.0345 | 4568.45 |   |   |   |
| BL06 | 2 | Infantis | 5.1224 | 4.417 | 5.9335 | 309.713 |   |   |   |
| BL06 | 2 | Enteritidis | 2.8142 | 2.3951 | 3.3041 | 178.714 |   |   |   |
| BL07 | 2 | Schwarzengrund | 59.774 | 56.401 | 63.0571 | 7396.22 |   |   |   |
| BL07 | 2 | Unlisted-1 (O group D1 type) | 28.9256 | 26.0245 | 32.0102 | 3914.19 |   |   |   |
| BL07 | 2 | Enteritidis | 11.3003 | 9.864 | 12.9158 | 1102.95 |   |   |   |
| BL08 | 2 | Infantis | 48.7115 | 43.0923 | 54.3634 | 2706.74 |   |   |   |
| BL08 | 2 | Thompson | 46.9846 | 41.1026 | 52.9516 | 3295.25 |   |   |   |
| BL08 | 2 | Montevideo I | 4.3039 | 3.6597 | 5.0556 | 213.308 |   |   |   |
| BL09 | 2 | Heidelberg | 80.9539 | 78.4916 | 83.1947 | 5923.94 |   |   |   |
| BL09 | 2 | Typhimurium | 19.0461 | 16.8053 | 21.5084 | 709.322 |   |   |   |
| BL10 | 2 | Kentucky I (ST152) | 61.7247 | 58.4527 | 64.8938 | 2356.15 |   |   |   |
| BL10 | 2 | Schwarzengrund | 23.9309 | 21.3981 | 26.6618 | 1316.15 |   |   |   |
| BL10 | 2 | Senftenberg | 9.7569 | 8.5698 | 11.0885 | 1166.68 |   |   |   |
| BL10 | 2 | Mbandaka | 3.649 | 3.1875 | 4.1744 | 460.62 |   |   |   |
| BL10 | 2 | Braenderup | 0.9385 | 0.7995 | 1.1014 | 62.9152 |   |   |   |
| BL11 | 2 | Kentucky I (ST152) | 79.2088 | 76.5686 | 81.6228 | 3777.43 |   |   |   |
| BL11 | 2 | Kentucky II (ST198) | 18.9769 | 16.6644 | 21.5275 | 2161.49 |   |   |   |
| BL11 | 2 | Hadar | 1.8143 | 1.5579 | 2.112 | 164.494 |   |   |   |
| BL12 | 2 | Infantis | 87.3317 | 85.5528 | 88.92 | 2975.58 |   |   |   |
| BL12 | 2 | Typhimurium | 12.6683 | 10.8213 | 14.4472 | 525.476 |   |   |   |

**Sheet: Library\_calls**

| Every serovar called in every library (single PCR wells) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Calls below 0.5% are kept and marked. |   |   |   |   |   |   |   |   |
| Library | Sample | Serovar | Share of Salmonella genomes, % | 95% low, % | 95% high, % | Evidence, z (call at 4) | At or above 0.5%? | Note |
| SS26-07-P1-A01 | MAG-H5-C2 | Kentucky I (ST152) | 81.4829 | 78.2796 | 84.3085 | 828.044 | yes |   |
| SS26-07-P1-A01 | MAG-H5-C2 | Infantis | 14.0282 | 11.6444 | 16.8073 | 823.632 | yes |   |
| SS26-07-P1-A01 | MAG-H5-C2 | Typhimurium, live vaccine | 4.4889 | 3.6727 | 5.4761 | 296.03 | yes |   |
| SS26-07-P1-B01 | FER-H1-C1 | Kentucky I (ST152) | 94.975 | 93.6267 | 96.05 | 256.113 | yes |   |
| SS26-07-P1-B01 | FER-H1-C1 | Infantis | 5.025 | 3.95 | 6.3733 | 29.9001 | yes |   |
| SS26-07-P1-C01 | FER-H1-C2 | Kentucky I (ST152) | 99.6302 | 99.4781 | 99.7381 | 710.543 | yes |   |
| SS26-07-P1-C01 | FER-H1-C2 | Infantis | 0.3698 | 0.2619 | 0.5219 | 13.8797 | no, below 0.5% |   |
| SS26-07-P1-D01 | MAG-H6-C5 | Kentucky I (ST152) | 92.0929 | 90.3761 | 93.5255 | 1140.07 | yes |   |
| SS26-07-P1-D01 | MAG-H6-C5 | Typhimurium | 7.5062 | 5.1841 | 9.1816 | 563.818 | yes | could include Typhimurium, live vaccine, up to 2.3% of the library |
| SS26-07-P1-D01 | MAG-H6-C5 | Infantis | 0.4008 | 0.3017 | 0.5324 | 24.1965 | no, below 0.5% |   |
| SS26-07-P1-E01 | FER-H1-C3 | Kentucky I (ST152) | 99.7415 | 99.6415 | 99.8137 | 1113.23 | yes |   |
| SS26-07-P1-E01 | FER-H1-C3 | Infantis | 0.2585 | 0.1863 | 0.3585 | 16.9072 | no, below 0.5% |   |
| SS26-07-P1-F01 | MAG-H6-C2 | Kentucky I (ST152) | 97.6308 | 97.0114 | 98.1244 | 503.683 | yes |   |
| SS26-07-P1-F01 | MAG-H6-C2 | Typhimurium | 2.3692 | 1.6169 | 2.9886 | 88.6336 | yes | could include Typhimurium, live vaccine, up to 0.8% of the library |
| SS26-07-P1-G01 | FER-H1-C4 | Kentucky I (ST152) | 97.3056 | 96.6511 | 97.8351 | 1704.6 | yes |   |
| SS26-07-P1-G01 | FER-H1-C4 | Infantis | 2.6944 | 2.1649 | 3.3489 | 250.976 | yes |   |
| SS26-07-P1-A02 | FER-H1-C5 | Kentucky I (ST152) | 99.892 | 99.7988 | 99.942 | 1031.24 | yes |   |
| SS26-07-P1-A02 | FER-H1-C5 | Infantis | 0.108 | 0.058 | 0.2012 | 4.4731 | no, below 0.5% |   |
| SS26-07-P1-C02 | FER-H1-C6 | Kentucky I (ST152) | 100 | 99.9131 | 100 | 1366.78 | yes |   |
| SS26-07-P1-D02 | FER-H2-C1 | Kentucky I (ST152) | 88.5447 | 86.3484 | 90.4267 | 620.249 | yes |   |
| SS26-07-P1-D02 | FER-H2-C1 | Infantis | 7.9299 | 6.4622 | 9.6962 | 240.081 | yes |   |
| SS26-07-P1-D02 | FER-H2-C1 | Typhimurium, live vaccine | 3.5255 | 2.8373 | 4.3732 | 116.853 | yes |   |
| SS26-07-P1-E02 | FER-H2-C2 | Kentucky I (ST152) | 65.9908 | 61.461 | 70.2459 | 541.832 | yes |   |
| SS26-07-P1-E02 | FER-H2-C2 | Infantis | 23.1236 | 19.6825 | 26.9644 | 1144.85 | yes |   |
| SS26-07-P1-E02 | FER-H2-C2 | Typhimurium, live vaccine | 10.8856 | 9.109 | 12.9593 | 552.735 | yes |   |
| SS26-07-P1-H02 | CLO-H2-C2 | Schwarzengrund | 46.0482 | 41.5804 | 50.5804 | 1676.89 | yes |   |
| SS26-07-P1-H02 | CLO-H2-C2 | Kentucky I (ST152) | 22.485 | 19.2692 | 26.0643 | 128.705 | yes |   |
| SS26-07-P1-H02 | CLO-H2-C2 | Typhimurium, live vaccine | 15.9141 | 13.6149 | 18.5183 | 550.959 | yes |   |
| SS26-07-P1-H02 | CLO-H2-C2 | Infantis | 15.5526 | 13.2987 | 18.1088 | 372.639 | yes |   |
| SS26-07-P1-A03 | FER-H2-C3 | Kentucky I (ST152) | 88.7783 | 86.6834 | 90.5794 | 1054.67 | yes |   |
| SS26-07-P1-A03 | FER-H2-C3 | Typhimurium, live vaccine | 6.828 | 5.5716 | 8.3426 | 398.697 | yes |   |
| SS26-07-P1-A03 | FER-H2-C3 | Infantis | 4.3937 | 3.566 | 5.4029 | 118.295 | yes |   |
| SS26-07-P1-C03 | FER-H2-C4 | Kentucky I (ST152) | 58.2655 | 53.4978 | 62.8836 | 472.102 | yes |   |
| SS26-07-P1-C03 | FER-H2-C4 | Typhimurium, live vaccine | 24.0405 | 20.612 | 27.8391 | 949.038 | yes |   |
| SS26-07-P1-C03 | FER-H2-C4 | Infantis | 17.694 | 15.0337 | 20.7103 | 339.914 | yes |   |
| SS26-07-P1-D03 | FER-H2-C5 | Kentucky I (ST152) | 90.0056 | 88.1113 | 91.6268 | 1362.03 | yes |   |
| SS26-07-P1-D03 | FER-H2-C5 | Typhimurium, live vaccine | 5.9727 | 4.8624 | 7.3171 | 355.57 | yes |   |
| SS26-07-P1-D03 | FER-H2-C5 | Infantis | 4.0216 | 3.2587 | 4.954 | 121.099 | yes |   |
| SS26-07-P1-F03 | FER-H2-C6 | Kentucky I (ST152) | 96.7055 | 95.9871 | 97.2989 | 979.73 | yes |   |
| SS26-07-P1-F03 | FER-H2-C6 | Typhimurium, live vaccine | 1.8993 | 1.5089 | 2.3883 | 96.4458 | yes |   |
| SS26-07-P1-F03 | FER-H2-C6 | Infantis | 1.3952 | 1.0937 | 1.7783 | 33.8041 | yes |   |
| SS26-07-P1-D04 | BOY-H4-C1 | Kentucky I (ST152) | 97.0928 | 95.8848 | 97.9538 | 182.267 | yes |   |
| SS26-07-P1-D04 | BOY-H4-C1 | Enteritidis | 2.9072 | 2.0462 | 4.1152 | 12.5351 | yes |   |
| SS26-07-P1-E04 | BOY-H4-C2 | Kentucky I (ST152) | 98.2513 | 97.7738 | 98.6278 | 1642.91 | yes |   |
| SS26-07-P1-E04 | BOY-H4-C2 | Enteritidis | 1.7487 | 1.3722 | 2.2262 | 64.573 | yes |   |
| SS26-07-P1-F04 | BOY-H4-C3 | Kentucky I (ST152) | 98.639 | 98.2565 | 98.9385 | 1507.07 | yes |   |
| SS26-07-P1-F04 | BOY-H4-C3 | Enteritidis | 1.2852 | 0.9951 | 1.6584 | 44.2103 | yes |   |
| SS26-07-P1-F04 | BOY-H4-C3 | Infantis | 0.0758 | 0.0447 | 0.1285 | 6.4012 | no, below 0.5% |   |
| SS26-07-P1-G04 | BOY-H4-C4 | Kentucky I (ST152) | 88.3147 | 85.6214 | 90.5592 | 164.545 | yes |   |
| SS26-07-P1-G04 | BOY-H4-C4 | Enteritidis | 9.6518 | 7.6218 | 12.1513 | 44.1451 | yes |   |
| SS26-07-P1-G04 | BOY-H4-C4 | Infantis | 2.0335 | 1.5226 | 2.7112 | 23.7705 | yes |   |
| SS26-07-P1-H04 | BOY-H4-C5 | Kentucky I (ST152) | 92.2992 | 90.688 | 93.6512 | 1857.15 | yes |   |
| SS26-07-P1-H04 | BOY-H4-C5 | Enteritidis | 6.1765 | 4.9944 | 7.616 | 226.191 | yes |   |
| SS26-07-P1-H04 | BOY-H4-C5 | Infantis | 1.5243 | 1.2245 | 1.896 | 130.881 | yes |   |
| SS26-07-P1-A05 | BOY-H4-C6 | Kentucky I (ST152) | 94.4574 | 93.29 | 95.4316 | 1014.08 | yes |   |
| SS26-07-P1-A05 | BOY-H4-C6 | Enteritidis | 3.2102 | 2.5444 | 4.0429 | 152.76 | yes |   |
| SS26-07-P1-A05 | BOY-H4-C6 | Infantis | 2.3324 | 1.8652 | 2.9132 | 108.071 | yes |   |

… (372 more rows in the original file)

**Sheet: Library\_limits**

| How low each library could have seen |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LOD = smallest share of Salmonella genomes that would be called 95 times in 100 in that library. Orange: cannot support a call at 0.5% for Infantis. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 'Worst LOD' looks at every serovar in the library file, including the ones present. Samples run in two wells appear once per well here and combined in the lower table. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Library | Sample | DNA, ng/uL | Library-spacer reads | Of which expected cross-talk, % | Infantis LOD, % | Median LOD over all serovars, % | Worst LOD, % | Serovar with worst LOD | Serovars with LOD above 0.5% | Infantis called? | Infantis upper 95% limit if not called, % | Infantis z | What this library can support | Fit, chi-square/df | Spacers missing from a called array |
| SS26-07-P1-A01 | MAG-H5-C2 | 21.2 | 17449 | 1.1511 | 0.1108 | 0.1173 | 0.5918 | Kentucky I (ST152) | 1 | yes |   | 823.632 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.59%) | 1.0323 |   |
| SS26-07-P1-B01 | FER-H1-C1 | 5.5 | 3792 | 7.6663 | 1.0193 | 0.5006 | 2.2287 | Kentucky I (ST152) | 24 | yes |   | 29.9001 | Cannot support a 0.5% call for Infantis (LOD 1.02%); 23 other serovars also above 0.5% | 0.8591 |   |
| SS26-07-P1-C01 | FER-H1-C2 | 22 | 10114 | 3.2139 | 0.1716 | 0.1792 | 0.8519 | Kentucky I (ST152) | 1 | yes |   | 13.8797 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.85%) | 1.2901 |   |
| SS26-07-P1-D01 | MAG-H6-C5 | 24.5 | 17283 | 1.2972 | 0.1088 | 0.1139 | 4.1664 | Typhimurium, live vaccine | 1 | yes |   | 24.1965 | Supports 0.5% for Infantis. Not for: Typhimurium, live vaccine (4.17%) | 0.9371 |   |
| SS26-07-P1-E01 | FER-H1-C3 | 20.7 | 15645 | 1.6098 | 0.1001 | 0.1077 | 0.535 | Kentucky I (ST152) | 1 | yes |   | 16.9072 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.54%) | 0.8253 |   |
| SS26-07-P1-F01 | MAG-H6-C2 | 19.6 | 8119 | 3.3949 | 0.2161 | 0.2294 | 2.5391 | Typhimurium, live vaccine | 2 | no | 0.1032 | 1.011 | Supports 0.5% for Infantis. Not for: Typhimurium, live vaccine (2.54%), Kentucky I (ST152) (1.17%) | 1.0787 |   |
| SS26-07-P1-G01 | FER-H1-C4 | 16.2 | 22899 | 1.4364 | 0.0699 | 0.0765 | 0.3412 | Kentucky I (ST152) | 0 | yes |   | 250.976 | Supports 0.5% for every serovar in the library file | 0.5792 |   |
| SS26-07-P1-A02 | FER-H1-C5 | 23.9 | 12675 | 1.7527 | 0.1557 | 0.1337 | 0.5933 | Kentucky I (ST152) | 1 | yes |   | 4.4731 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.59%) | 1.0404 |   |
| SS26-07-P1-C02 | FER-H1-C6 | 22.1 | 15347 | 2.1462 | 0.1205 | 0.1162 | 0.4511 | Kentucky I (ST152) | 0 | no | 0.0642 | 1.3291 | Supports 0.5% for every serovar in the library file | 0.8157 |   |
| SS26-07-P1-D02 | FER-H2-C1 | 20.9 | 9171 | 2.7386 | 0.2138 | 0.2123 | 0.8509 | Kentucky I (ST152) | 2 | yes |   | 240.081 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.85%), Typhimurium (0.67%) | 0.997 |   |
| SS26-07-P1-E02 | FER-H2-C2 | 26 | 14594 | 1.8285 | 0.1373 | 0.1619 | 0.7463 | Kentucky I (ST152) | 2 | yes |   | 1144.85 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.75%), Typhimurium (0.50%) | 0.7554 |   |
| SS26-07-P1-H02 | CLO-H2-C2 | 22.1 | 12307 | 2.979 | 0.2573 | 0.2218 | 1.0591 | Kentucky I (ST152) | 2 | yes |   | 372.639 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (1.06%), Typhimurium (0.64%) | 1.0883 |   |
| SS26-07-P1-A03 | FER-H2-C3 | 26.5 | 15731 | 2.0664 | 0.2266 | 0.1258 | 0.5086 | Kentucky I (ST152) | 1 | yes |   | 118.295 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.51%) | 0.7175 |   |
| SS26-07-P1-C03 | FER-H2-C4 | 19.5 | 14108 | 3.1157 | 0.3195 | 0.1907 | 0.7604 | Kentucky I (ST152) | 2 | yes |   | 339.914 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.76%), Typhimurium (0.59%) | 0.7169 |   |
| SS26-07-P1-D03 | FER-H2-C5 | 24.6 | 16863 | 2.053 | 0.2026 | 0.1164 | 0.4048 | Kentucky I (ST152) | 0 | yes |   | 121.099 | Supports 0.5% for every serovar in the library file | 1.0436 |   |
| SS26-07-P1-F03 | FER-H2-C6 | 12.5 | 12681 | 3.069 | 0.2512 | 0.1436 | 0.5859 | Kentucky I (ST152) | 1 | yes |   | 33.8041 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.59%) | 1.0889 |   |
| SS26-07-P1-D04 | BOY-H4-C1 | 5.2 | 2632 | 9.0381 | 0.6282 | 0.6949 | 3.2238 | Kentucky I (ST152) | 46 | no | 0.387 | 1.7888 | Cannot support a 0.5% call for Infantis (LOD 0.63%); 45 other serovars also above 0.5% | 0.9072 |   |
| SS26-07-P1-E04 | BOY-H4-C2 | 24.2 | 20529 | 1.1321 | 0.0687 | 0.0807 | 0.3606 | Kentucky I (ST152) | 0 | no | 0.0291 | 0.6932 | Supports 0.5% for every serovar in the library file | 0.7654 |   |
| SS26-07-P1-F04 | BOY-H4-C3 | 25.5 | 19142 | 1.2839 | 0.0792 | 0.0884 | 0.4014 | Kentucky I (ST152) | 0 | yes |   | 6.4012 | Supports 0.5% for every serovar in the library file | 0.6815 |   |
| SS26-07-P1-G04 | BOY-H4-C4 | 5.3 | 2932 | 11.9928 | 0.5649 | 0.644 | 3.1788 | Kentucky I (ST152) | 45 | yes |   | 23.7705 | Cannot support a 0.5% call for Infantis (LOD 0.56%); 44 other serovars also above 0.5% | 0.8974 |   |
| SS26-07-P1-H04 | BOY-H4-C5 | 20.4 | 25385 | 1.2609 | 0.0737 | 0.0697 | 0.2974 | Kentucky I (ST152) | 0 | yes |   | 130.881 | Supports 0.5% for every serovar in the library file | 0.7205 |   |
| SS26-07-P1-A05 | BOY-H4-C6 | 18.3 | 13791 | 1.6134 | 0.1374 | 0.1276 | 0.5736 | Kentucky I (ST152) | 1 | yes |   | 108.071 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.57%) | 0.8076 |   |
| SS26-07-P1-F05 | BOY-H3-C1 | 14.2 | 13608 | 2.0705 | 0.1279 | 0.1335 | 0.5861 | Kentucky I (ST152) | 1 | yes |   | 49.9563 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.59%) | 0.688 |   |
| SS26-07-P1-G05 | BOY-H3-C2 | 21 | 17934 | 1.9671 | 0.1114 | 0.1229 | 0.5173 | Kentucky I (ST152) | 1 | yes |   | 307.776 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.52%) | 1.0115 |   |
| SS26-07-P1-H05 | BOY-H3-C3 | 21.3 | 31195 | 1.0797 | 0.0706 | 0.069 | 0.2801 | Kentucky I (ST152) | 0 | yes |   | 815.59 | Supports 0.5% for every serovar in the library file | 0.6409 |   |
| SS26-07-P1-A06 | FER-H1-C2 | 19.8 | 13938 | 2.1318 | 0.1322 | 0.1201 | 0.4974 | Kentucky I (ST152) | 0 | yes |   | 17.3566 | Supports 0.5% for every serovar in the library file | 0.9562 |   |
| SS26-07-P1-B06 | BOY-H3-C4 | 26.6 | 12761 | 2.8666 | 0.3556 | 0.1822 | 0.5913 | Kentucky I (ST152) | 3 | yes |   | 238.187 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.59%), Typhimurium (0.53%), Ohio (0.53%) | 1.112 |   |
| SS26-07-P1-C06 | BOY-H3-C5 | 19.7 | 13145 | 3.1208 | 0.1342 | 0.1411 | 0.5323 | Kentucky I (ST152) | 1 | yes |   | 184.225 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.53%) | 0.9607 |   |
| SS26-07-P1-D06 | BOY-H3-C6 | 25.4 | 13176 | 2.4399 | 0.1529 | 0.1719 | 0.6442 | Kentucky I (ST152) | 3 | yes |   | 666.871 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.64%), Typhimurium (0.54%), Ohio (0.50%) | 0.8955 |   |
| SS26-07-P1-E06 | CLO-H1-C1 | 3.8 | 2547 | 14.3069 | 0.7393 | 0.7636 | 3.5736 | Kentucky I (ST152) | 47 | yes |   | 9.0646 | Cannot support a 0.5% call for Infantis (LOD 0.74%); 46 other serovars also above 0.5% | 1.1296 |   |
| SS26-07-P1-A07 | BOY-H4-C2 | 29.1 | 11320 | 1.7306 | 0.1556 | 0.1485 | 0.7992 | Kentucky I (ST152) | 1 | no | 0.0463 | -0.3399 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.80%) | 1.0673 |   |
| SS26-07-P1-B07 | CLO-H1-C5 | 22.9 | 11297 | 2.3247 | 0.3118 | 0.152 | 0.6747 | Kentucky I (ST152) | 1 | yes |   | 5.9965 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.67%) | 1.2273 |   |
| SS26-07-P1-C07 | BOY-H4-C5 | 17.9 | 10365 | 2.9839 | 0.16 | 0.1706 | 0.8721 | Kentucky I (ST152) | 1 | yes |   | 67.0579 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.87%) | 0.8624 |   |
| SS26-07-P1-D07 | CLO-H1-C2 | 20.4 | 9501 | 2.337 | 0.1715 | 0.181 | 0.8968 | Kentucky I (ST152) | 1 | yes |   | 61.9314 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.90%) | 0.9425 |   |
| SS26-07-P1-E07 | CLO-H1-C3 | 23.8 | 17652 | 1.3206 | 0.0861 | 0.0965 | 0.4994 | Kentucky I (ST152) | 0 | yes |   | 31.1544 | Supports 0.5% for every serovar in the library file | 1.0197 |   |
| SS26-07-P1-F07 | CLO-H1-C4 | 20.4 | 19912 | 1.2067 | 0.0786 | 0.0833 | 0.4235 | Kentucky I (ST152) | 0 | yes |   | 5.2955 | Supports 0.5% for every serovar in the library file | 0.6326 |   |
| SS26-07-P1-H07 | CLO-H1-C5 | 21.6 | 16474 | 2.0092 | 0.1253 | 0.1126 | 0.5763 | Kentucky I (ST152) | 1 | yes |   | 19.5713 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.58%) | 0.6449 |   |
| SS26-07-P1-E08 | CLO-H1-C6 | 23 | 16181 | 1.5872 | 0.1099 | 0.1067 | 0.4413 | Kentucky I (ST152) | 0 | yes |   | 57.7157 | Supports 0.5% for every serovar in the library file | 0.9414 |   |
| SS26-07-P1-F08 | CLO-H2-C1 | 17.5 | 12151 | 2.2605 | 0.1809 | 0.1857 | 0.8325 | Kentucky I (ST152) | 2 | yes |   | 609.931 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.83%), Typhimurium (0.61%) | 0.9561 |   |
| SS26-07-P1-H08 | BOY-H3-C5 | 21.6 | 17478 | 2.0055 | 0.1288 | 0.107 | 0.4386 | Kentucky I (ST152) | 0 | yes |   | 202.182 | Supports 0.5% for every serovar in the library file | 1.0091 |   |
| SS26-07-P1-A09 | CLO-H2-C2 | 26.4 | 17418 | 1.134 | 0.1649 | 0.1501 | 0.6918 | Kentucky I (ST152) | 1 | yes |   | 632.231 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.69%) | 0.8663 |   |
| SS26-07-P1-B09 | CLO-H2-C3 | 25 | 15173 | 1.7663 | 0.2939 | 0.1422 | 0.4844 | Kentucky I (ST152) | 0 | yes |   | 365.467 | Supports 0.5% for every serovar in the library file | 0.8317 |   |
| SS26-07-P1-C09 | MAG-H5-C5 | 22.4 | 11382 | 2.8071 | 0.1865 | 0.1819 | 0.7133 | Kentucky I (ST152) | 2 | yes |   | 308.437 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.71%), Typhimurium (0.56%) | 1.2398 |   |
| SS26-07-P1-F09 | CLO-H2-C4 | 13.9 | 11455 | 2.3272 | 0.2008 | 0.1934 | 0.8473 | Kentucky I (ST152) | 2 | yes |   | 239.231 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.85%), Typhimurium (0.57%) | 0.8756 |   |
| SS26-07-P1-G09 | CLO-H1-C2 | 20.4 | 13861 | 2.4591 | 0.1338 | 0.1273 | 0.4905 | Kentucky I (ST152) | 0 | yes |   | 60.8198 | Supports 0.5% for every serovar in the library file | 1.0327 |   |
| SS26-07-P1-H09 | CLO-H2-C5 | 23.7 | 15272 | 2.259 | 0.1829 | 0.1547 | 0.6735 | Kentucky I (ST152) | 1 | yes |   | 416.476 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.67%) | 0.7198 |   |
| SS26-07-P1-A10 | FER-H2-C2 | 21.1 | 8668 | 3.0668 | 0.4681 | 0.2796 | 1.1844 | Kentucky I (ST152) | 2 | yes |   | 320.837 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (1.18%), Typhimurium (0.87%) | 0.828 |   |
| SS26-07-P1-E10 | BOY-H3-C2 | 26.7 | 14374 | 2.1156 | 0.232 | 0.1468 | 0.5753 | Kentucky I (ST152) | 1 | yes |   | 115.114 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.58%) | 1.2267 |   |
| SS26-07-P1-F10 | CLO-H2-C6 | 21.8 | 10039 | 3.212 | 0.3359 | 0.2026 | 0.8563 | Kentucky I (ST152) | 2 | yes |   | 101.782 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (0.86%), Typhimurium (0.65%) | 0.6023 |   |
| SS26-07-P1-G10 | MAG-H6-C1 | 21.9 | 12635 | 3.1374 | 0.2418 | 0.1541 | 3.2891 | Typhimurium, live vaccine | 2 | yes |   | 4.9575 | Supports 0.5% for Infantis. Not for: Typhimurium, live vaccine (3.29%), Kentucky I (ST152) (0.55%) | 1.1446 |   |
| SS26-07-P1-A11 | FER-H2-C5 | 11.4 | 8503 | 2.1544 | 0.2243 | 0.2181 | 1.183 | Kentucky I (ST152) | 2 | yes |   | 97.4764 | Supports 0.5% for Infantis. Not for: Kentucky I (ST152) (1.18%), Typhimurium (0.75%) | 0.9262 |   |
| SS26-07-P1-B11 | MAG-H6-C2 | 16.2 | 10722 | 2.2953 | 0.3312 | 0.1637 | 2.1063 | Typhimurium, live vaccine | 2 | no | 0.1031 | 0.1007 | Supports 0.5% for Infantis. Not for: Typhimurium, live vaccine (2.11%), Kentucky I (ST152) (0.70%) | 1.2422 |   |
| SS26-07-P1-C11 | MAG-H6-C3 | 25.5 | 17723 | 1.5759 | 0.1007 | 0.1072 | 3.6465 | Typhimurium, live vaccine | 2 | yes |   | 40.7508 | Supports 0.5% for Infantis. Not for: Typhimurium, live vaccine (3.65%), Kentucky I (ST152) (0.51%) | 1.1755 |   |
| SS26-07-P1-D11 | MAG-H6-C4 | 20.2 | 10787 | 1.876 | 0.1539 | 0.163 | 2.3283 | Typhimurium, live vaccine | 2 | yes |   | 7.756 | Supports 0.5% for Infantis. Not for: Typhimurium, live vaccine (2.33%), Kentucky I (ST152) (0.78%) | 0.724 |   |
| SS26-07-P1-E11 | MAG-H6-C5 | 19.4 | 16401 | 1.3276 | 0.1027 | 0.1156 | 4.1144 | Typhimurium, live vaccine | 2 | yes |   | 22.2288 | Supports 0.5% for Infantis. Not for: Typhimurium, live vaccine (4.11%), Kentucky I (ST152) (0.60%) | 0.6818 |   |
| SS26-07-P1-F11 | MAG-H6-C6 | 22.3 | 8279 | 2.9293 | 0.2072 | 0.2206 | 4.4644 | Typhimurium, live vaccine | 2 | yes |   | 6.2393 | Supports 0.5% for Infantis. Not for: Typhimurium, live vaccine (4.46%), Kentucky I (ST152) (1.20%) | 0.6834 |   |

… (207 more rows in the original file)

**Sheet: Unlisted\_features**

| Features that are not in the spacer library |   |   |   |   |
|---|---|---|---|---|
| Kept as a provisional Salmonella profile when the group brings library spacers with it (they enter the share). Otherwise treated as other Enterobacteriaceae and left out. |   |   |   |   |
| 287 one-base sequencing variants were added back to their parent spacer first. |   |   |   |   |
| Provisional profile | New spacers | Basis | Shared spacers | New spacer sequences |
| Unlisted-1 (O group D1 type) | 13 | not in spacer library; 13 new spacers plus 8 shared with Enteritidis (EntA1, EntA2, EntA3, EntB1, EntB2, EntB3, EntB4, EntB5) | 8 | AGTGGACTTGTGTGTGAGCGACTATCTGATGT; GTTTCCAACATTGCCCGGATCCGGGCCTCCCC; GACATATCGTTAATACGATAGTGTTCGTGCTT; CCTGCACTCCTAACCGCTTCGTCCTGGTGAAG; GGCTTACCCTATACGGAGATAACCCGTGTCTA; CCTTAAGAAGCGTGAGGGTCGGCCATTTTGAT; GAGGAGATGGCTTCGGAGTTTTAAAAGATTCT; GCGCGGCAGGCGAGTCTTCTCCAACTTGGTAG; … |
| Off-target group | Samples | Where it is strongest | Reads | Sequences |
| Group 1, 8 features | 5 | RS26-4571, RS26-4453, RS26-4441, RS26-4466, CLO-H1-C5 | 7372 | AAGCTTGAGATCGCGCAGGCTAATACAGGTTG; CATATGATTGATTTAATAATGATTGCATGAGT; CCAGTGATGCCACGCCTCACCGTCCCTTCCAA; CCTATCCACTCCCCTCATCTCAGAACCCCGCT; CTAACAACCATATTAACAGTCGGCCATCGCGT; GGTGCATCCTGTTGCCGTTGGGATGGGAGCAA; TCACTCAATTGTCAATATAAGCAGTACGTTGC; TTTAACTCGCGGTAGCTGCTAGGTCCCGCTCG |
| Group 2, 7 features | 3 | RS26-4467, RS26-4476, FER-H1-C2 | 5605 | AATTACAGACGTTTTGCCTATAGCACGCGGGT; ACCTAACTATCAATGATAGGCGTAAAGGACAC; ACTACCGCCACGTAAACAGACCCTAAGCGGGC; AGACGGCCCCTCGTTCAAGTACGAGGGCCGGT; CAACGCGTACCCCGTAAGCAGTGCATACCGCA; GAGTTGCCTTTATGAATCGTACTATGAACGTT; TTTATGTCGCTATGTAATCCGCAAATAAGATC |
| Group 3, 9 features | 4 | RS26-4580, RS26-4443, BEA-H2-C5, BEA-H1-C5 | 4910 | AGTCTTGAGCCCCTCAAGAAGGGTCGCGACGC; CAGCATGGAATTTGCGTCGAAGCACGTAGGGC; GCTTGGCTGACCTATGCGGAGGGCATTCGATC; GTACGGGTAGATCCGCTTGTTGATGGCCTTAG; GTCCGAGACGCAGCCATTCGAATAGGGCAATA; GTCTGGTAAAGCCTTGTCGGTTCTTACGTATG; TACTACCGGAACGTCACTCGTGTTTCGCCAGC; TGCTGAGTTCCTAACACGGTCCCTGATCGGGT; … |
| Group 4, 5 features | 7 | RS26-4555, NET-H8-C6, MAG-H6-C5, TUL-H3-C5, CLO-H2-C3, FER-H2-C3 | 3699 | AAAACCCGCTCCTCCAGGCTTCTGCGGCCTGC; AATAAACGTACGGTCATATGGCTCTAAGCTTC; CCGTCCCGACTGCAAGCAGCGCTTCGACGGCG; GGGTGGGTTGCGCCAAGGCTCAGGCTGATTCT; TGTATGCACTAGGACCTGACGAAACACGCCAG |
| Group 5, 4 features | 4 | RS26-4525, BOY-H4-C2, FER-H2-C1, CLO-H2-C5 | 3346 | AGCCTAGCTGTCCTTCACCGGTGATTAATACG; ATTCTCGGGTGGAACGATGTGAGTCACGCTGG; GTATCGGGCCTGACGCTTGAGATAGGAACTGG; GTGCATATAACTACCAGCGGGCGAGCGTAATT |
| Group 6, 9 features | 3 | RS26-4566, FER-H1-C4, TUL-H3-C1 | 3110 | AAAGCTTGAAGTGGGAGCCTCGAGACCGTAGA; AGGACCGCAACTTCACGCATACGAGGTCCTGG; CAATTTGGGGCTCCCTGCAGTCCAGATCGGGC; CACTGCCATTGTCCTGCAAGTGCAGGTCTATA; CCCTGGCGTGTTTATCACTCGTCCGGCCACCA; CCGTGGAACAGTGCGGTTAATGAACAACGGGA; CGCAGTGACGTGACGTAACCGCTAAGTGAATC; CTGTAGGCCAGCTCTGTGGTTCCTGCTGCAGA; … |
| Group 7, 4 features | 3 | RS26-4537, BOY-H3-C2, TUL-H3-C6 | 3105 | AAACACTGGTGTTGAGTATATTCAGATCCGCA; ACGTGAACGATCCGCAGGTACCAAGAGGCACG; CCGTCCCGACTGGGCGTTCAGGCTGAGCGGCT; TCTGGCACTAGTGACGGCGATCAGTACCCGCA |
| Group 8, 9 features | 4 | RS26-4551, BEA-H1-C5, FER-H1-C5, RS26-4451 | 2930 | AGACAACCGCGGGGATTTGAACACAGACCCCG; AGACGTCACTCGAGTGTGTTCCCCAAATGGGA; CCGCCAGCAGTCGCTACCCAAAATATTACGCA; GGTTTGCGACATTAAGCGTAGGGGATGACTCA; TAACAGCAGGTCACCAGTTGTGAGACATGCAG; TCAAGCCATCACGGCTGTTAGCCTTGAAGTCT; TCCCGAAGACGGTGATATGTTCTGTCCTGTAA; TTAAGTAAGTGGCTGTTCAAATGTTGAAGTAC; … |
| Group 9, 4 features | 3 | RS26-4432, BEA-H1-C3, MAG-H6-C6 | 2638 | CAGTAATGAGCTGTAGTAGTAAGACAGTACCA; CGGTGCCCGCCTCTTGCCTCGTCGACCGGGCA; GTGAAGTTCGGATGAACCTATTACGTCGACAA; GTTTAATCCGTTGTCTTTGCTGCGATGCTCGC |
| Group 10, 6 features | 6 | BOY-H4-C5, CLO-H1-C2, BEA-H2-C3, RS26-4511, MAG-H6-C4, RS26-4562 | 1747 | AATACGTATCCCTTGTTGGGTCCACCATAATG; CATAATGGGCTATTAACGGAGGATTGTTCTTT; GCTTCCCTAATCTCTAGAAAGTCCAGGGATCC; GTAATTATAGGAGGGGCGCATGCGCGTTGGAG; GTCGCACGGGTAGTCGTTGTTACACCCTCTCA; TTGTGGGGCTCATTCTGCACGGGGCTGAAGTG |
| Group 11, 8 features | 2 | MAG-H6-C3, RS26-4417 | 1508 | AGGGATCGCAGTTTGTTCAGTGCCGACTCGCC; ATGAGGTCCCTGAGACACTAGCGAGGACGCTC; ATTCCACACGCTATGGGCGATGGATCGTGAAC; GAAAACATATGACCTTTTATCGGCTGTAACTG; GGGAAGCTGAAACTCATTACATTCGTGGTCAT; TGAGCATGGTATGTTAGGGTTCAGAATTTCGC; TGCTAGTGATTAAAGCCATAAGTAGTAAGATA; TTAACTAGAAGCTAAGCTCAAGTTTTCTTGCG |
| Group 12, 6 features | 2 | NET-H7-C5, RS26-4481 | 1493 | AATAGTTCATCGGAAAAGAAAATTAATAAATG; AGGAGGTAAACGCGCGTTTATGGAGTCGGATG; CACGATAAAGGCTTGTCCCCAAGCACATAATC; CAGTTTTGAAACTTGACTGCGGGATGCCTAGC; CTACGACTTCCCTTGAACTTTAGTTATTGATT; GCGGATCAGACATCTAAGGTGCTGCTGGCTCT |
| Group 13, 4 features | 4 | RS26-4430, RS26-4420, NET-H8-C2, BEA-H1-C4 | 1274 | CGGCCTGGCGGCCAGGCCAGCGGCACCGAGGT; GGCATGGGCCAGCTGACATGTATCTTGGAACA; GTCCTTCCATGTTAGCTAGTAGTCATAAAACC; TTGCAACAGTTGCATGTCATGTAAGAAGAGAT |

**Sheet: Performance**

| How well the method does |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Mock mixes: each mix is scored with yields fitted without it, so the truth was not used. |   |   |   |   |   |   |   |   |
| Held-out mock mixes by true share |   |   |   |   |   |   |   |   |
| True share | Serovar x well | Called | Intervals holding the truth, % | Typical error, log10 |   |   |   |   |
| 0.2% | 12 | 12 | 100 | 0.0699 |   |   |   |   |
| 0.5 to 1% | 36 | 36 | 91.6667 | 0.0684 |   |   |   |   |
| 1.5 to 3% | 36 | 36 | 88.8889 | 0.0485 |   |   |   |   |
| 5 to 8.3% | 120 | 120 | 95.8333 | 0.0382 |   |   |   |   |
| 11 to 45% | 36 | 36 | 97.2222 | 0.0318 |   |   |   |   |
| All | 240 | 240 | 94.5833 | 0.0467 |   |   |   |   |
| By mix and serovar |   |   |   |   |   |   |   |   |
| Mix | Serovar | Wells | Called | True, % | Mean estimate, % | Lowest, % | Highest, % | Intervals holding the truth |
| ME | Kentucky I (ST152) | 8 | 8 | 8.3333 | 8.4045 | 7.5698 | 9.6883 | 8 |
| ME | Infantis | 8 | 8 | 8.3333 | 8.3684 | 7.9851 | 8.9835 | 8 |
| ME | Enteritidis | 8 | 8 | 8.3333 | 8.051 | 6.8601 | 9.4095 | 7 |
| ME | Typhimurium | 8 | 8 | 8.3333 | 7.7838 | 7.1163 | 8.3067 | 7 |
| ME | Schwarzengrund | 8 | 8 | 8.3333 | 8.5512 | 7.4214 | 9.2326 | 8 |
| ME | Montevideo I | 8 | 8 | 8.3333 | 8.7795 | 7.6639 | 9.2593 | 8 |
| ME | Senftenberg | 8 | 8 | 8.3333 | 8.5234 | 7.3757 | 10.3066 | 7 |
| ME | Heidelberg | 8 | 8 | 8.3333 | 8.5113 | 7.0381 | 9.4026 | 7 |
| ME | Mbandaka | 8 | 8 | 8.3333 | 8.6182 | 8.0073 | 9.4307 | 8 |
| ME | Braenderup | 8 | 8 | 8.3333 | 7.9655 | 7.112 | 9.1354 | 7 |
| ME | Hadar | 8 | 8 | 8.3333 | 8.0466 | 7.3765 | 8.8418 | 8 |
| ME | Kentucky II (ST198) | 8 | 8 | 8.3333 | 8.3968 | 7.9994 | 9.0485 | 8 |
| MA | Kentucky I (ST152) | 6 | 6 | 45 | 44.5729 | 42.6224 | 47.1931 | 6 |
| MA | Infantis | 6 | 6 | 11 | 11.4087 | 10.8385 | 12.372 | 6 |
| MA | Enteritidis | 6 | 6 | 2 | 2.108 | 1.9386 | 2.4128 | 5 |
| MA | Typhimurium | 6 | 6 | 5 | 5.2236 | 4.6956 | 5.7591 | 6 |
| MA | Schwarzengrund | 6 | 6 | 22 | 21.9205 | 20.1754 | 23.9061 | 6 |
| MA | Montevideo I | 6 | 6 | 8 | 7.6964 | 7.1899 | 8.3865 | 6 |
| MA | Senftenberg | 6 | 6 | 3 | 2.975 | 2.469 | 3.5132 | 5 |
| MA | Heidelberg | 6 | 6 | 1 | 0.9586 | 0.7835 | 1.1394 | 5 |
| MA | Mbandaka | 6 | 6 | 0.8 | 0.7755 | 0.7339 | 0.8397 | 6 |
| MA | Braenderup | 6 | 6 | 1.5 | 1.6084 | 1.4222 | 1.9252 | 5 |
| MA | Hadar | 6 | 6 | 0.2 | 0.1984 | 0.1528 | 0.2545 | 6 |
| MA | Kentucky II (ST198) | 6 | 6 | 0.5 | 0.5541 | 0.4845 | 0.6233 | 6 |
| MB | Kentucky I (ST152) | 6 | 6 | 2 | 2.0649 | 1.6114 | 2.3679 | 6 |
| MB | Infantis | 6 | 6 | 45 | 44.2979 | 40.9673 | 46.7438 | 5 |
| MB | Enteritidis | 6 | 6 | 5 | 4.9861 | 4.2201 | 5.9048 | 6 |
| MB | Typhimurium | 6 | 6 | 1.5 | 1.5617 | 1.3509 | 1.7371 | 6 |
| MB | Schwarzengrund | 6 | 6 | 0.8 | 0.773 | 0.5822 | 0.8823 | 5 |
| MB | Montevideo I | 6 | 6 | 0.2 | 0.2049 | 0.1649 | 0.2349 | 6 |
| MB | Senftenberg | 6 | 6 | 0.5 | 0.4616 | 0.3144 | 0.6023 | 6 |
| MB | Heidelberg | 6 | 6 | 8 | 8.1483 | 7.0373 | 9.2589 | 6 |
| MB | Mbandaka | 6 | 6 | 3 | 2.9282 | 2.6247 | 3.5923 | 5 |
| MB | Braenderup | 6 | 6 | 1 | 1.0202 | 0.9252 | 1.3371 | 5 |
| MB | Hadar | 6 | 6 | 22 | 22.8499 | 21.8368 | 24.6991 | 6 |
| MB | Kentucky II (ST198) | 6 | 6 | 11 | 10.7034 | 9.8599 | 12.0389 | 6 |
| Serovars called that should not be there |   |   |   |   |   |   |   |   |
| Set | Wells | Wrong calls |   |   |   |   |   |   |
| Empty wells (NTC, extraction blank, unused index pair) | 28 | 0 |   |   |   |   |   |   |
| Mock mixes | 20 | 0 |   |   |   |   |   |   |
| Single control strains | 32 | 0 |   |   |   |   |   |   |
| LOD test: real Infantis control reads added at the predicted LOD to thinned Kentucky I (ST152) reads, on the real cross-talk of each empty well (goal 95%) |   |   |   |   |   |   |   |   |
| Reads in library | Trials | Predicted LOD, median % | Lowest % | Highest % | Infantis called at LOD, % | Infantis called with none added |   |   |
| 2500 | 168 | 0.9704 | 0.6562 | 1.4644 | 97.0238 | 0 |   |   |
| 5000 | 168 | 0.5046 | 0.3513 | 0.7492 | 97.619 | 0 |   |   |
| 10000 | 168 | 0.2653 | 0.19 | 0.3851 | 95.8333 | 0 |   |   |
| 20000 | 168 | 0.1447 | 0.1076 | 0.204 | 97.619 | 0 |   |   |
| Agreement of the two PCR wells (trial pools and blinds) |   |   |   |   |   |   |   |   |

… (127 more rows in the original file)

… (4 more sheets in the original file: Cal\_spacers, Cal\_profiles, Cal\_parameters, Cross\_talk)
