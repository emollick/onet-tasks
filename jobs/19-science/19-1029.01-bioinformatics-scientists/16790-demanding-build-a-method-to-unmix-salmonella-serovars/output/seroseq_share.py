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
        for depth in (2500, 5000, 10000, 20000):
            for j in range(len(emp)):
                for r in range(6):
                    a, b = r % len(hw), (r // 2) % len(tw)
                    fr = depth / Yh[:, a].sum()
                    y0 = thin(rng, Yh[:, a], fr)
                    x0 = Ee[:, j] + fr * Eh[:, a]         # the control wells carry leaked reads of their own
                    th = y0[ih].sum() / e[ih].sum()
                    f0 = call_library(Ye[:, j] + y0, x0, B.ids, prof, B.cal, names=[host, TARGET])
                    L = lod(f0, TARGET)
                    null = TARGET in f0.called
                    if null:                              # LOD is defined on the well without the target
                        f0.called.remove(TARGET)
                        L = lod(f0, TARGET)
                    want = L / (1 - L) * th * e[it].sum()
                    ft = want / Yt[:, b].sum()
                    y1 = y0 + thin(rng, Yt[:, b], ft)
                    f1 = call_library(Ye[:, j] + y1, x0 + ft * np.where(it, 0, Et[:, b]), B.ids, prof, B.cal, names=[host, TARGET])
                    sim.append((depth, 100 * L, null, TARGET in f1.called))
    out["spike"] = pd.DataFrame(sim, columns=["host_reads", "predicted_LOD_pct", "called_without_target", "called_at_LOD"])
    out["spike_host"] = host
    # PCR replicates
    rp = []
    for sid, g in S[S["class"].isin(["trial", "blind"])].groupby("sample_id"):
        if len(g) != 2:
            continue
        a, b = (shares(fits[l], near=False) for l in g.index)
        for n in sorted(set(a) | set(b)):
            pa, pb = a.get(n), b.get(n)
            if pa and pb and max(pa[0], pb[0]) < 1:
                se = np.hypot(lg(pa[2]) - lg(pa[1]), lg(pb[2]) - lg(pb[1])) / 2 / Z95
                d = lg(pa[0]) - lg(pb[0])
                rp.append((sid, n, 100 * pa[0], 100 * pb[0], d / np.log(10), d / se, "both wells"))
            elif not (pa and pb):
                rp.append((sid, n, 100 * pa[0] if pa else np.nan, 100 * pb[0] if pb else np.nan, np.nan, np.nan, "one well only"))
    out["reps"] = pd.DataFrame(rp, columns=["sample_id", "serovar", "well_1_pct", "well_2_pct", "log10_difference", "difference_in_se", "called_in"])
    return out


# ------------------------------------------------------------------ workbook
class Book:
    def __init__(self):
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
        from openpyxl.worksheet.properties import PageSetupProperties
        self.PS = PageSetupProperties
        self.wb = Workbook()
        self.wb.remove(self.wb.active)
        self.F = lambda **k: Font(name="Calibri", **{"size": 11, **k})
        self.A, self.P = Alignment, PatternFill
        self.line = Border(bottom=Side(style="thin", color="999999"))

    def sheet(self, name, title, notes=()):
        ws = self.wb.create_sheet(name[:31])
        ws["A1"] = title
        ws["A1"].font = self.F(bold=True, size=13)
        r = 2
        for n in notes:
            ws.cell(r, 1, n).font = self.F(italic=True, color="444444")
            r += 1
        ws.sheet_view.showGridLines = False
        ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
        ws.sheet_properties.pageSetUpPr = self.PS(fitToPage=True)
        return ws, r + (1 if notes else 0)

    def table(self, ws, df, r, heads=None, fmt=None, widths=None, freeze=False, col=1, filt=False, flag=None, wrap=()):
        fmt, widths = fmt or {}, widths or {}
        heads = heads or {}
        for j, c in enumerate(df.columns):
            x = ws.cell(r, col + j, heads.get(c, c))
            x.font, x.fill = self.F(bold=True, color="FFFFFF"), self.P("solid", fgColor="2F5572")
            num = c in fmt or (len(df) and pd.api.types.is_numeric_dtype(df[c]))
            x.alignment = self.A(wrap_text=True, vertical="center", horizontal="right" if num else "left", indent=0 if num else 1)
            L = x.column_letter
            longest = max([len(str(v)) for v in df[c].head(300) if not (isinstance(v, str) and v.startswith("="))] + [7]) if c not in fmt else 9
            w = widths.get(c, min(max(longest + 2, 10), 46))
            ws.column_dimensions[L].width = max(w, ws.column_dimensions[L].width if ws.column_dimensions[L].customWidth else 0)
        for i, row in enumerate(df.itertuples(index=False), r + 1):
            for j, v in enumerate(row):
                if v is None or (isinstance(v, float) and not np.isfinite(v)):
                    v = None
                v = v.item() if isinstance(v, np.generic) else v
                x = ws.cell(i, col + j, v)
                x.border, x.font = self.line, self.F()
                if isinstance(v, str) and not v.startswith("="):
                    x.alignment = self.A(horizontal="left", indent=1, vertical="top", wrap_text=df.columns[j] in wrap)
                else:
                    x.alignment = self.A(vertical="top")
                f = fmt.get(df.columns[j])
                if f:
                    x.number_format = f
                    x.alignment = self.A(horizontal="right", vertical="top")
                if flag and flag(df.columns[j], v, row):
                    x.fill = self.P("solid", fgColor="FCE4D6")
        if freeze:
            ws.freeze_panes = ws.cell(r + 1, col + (freeze if isinstance(freeze, int) and freeze is not True else 0))
        if filt:
            ws.auto_filter.ref = f"{ws.cell(r, col).coordinate}:{ws.cell(r + len(df), col + len(df.columns) - 1).coordinate}"
        ws.row_dimensions[r].height = 64
        return r + len(df) + 2


PCT = "0.00"
CALL_HEAD = dict(library_id="Library", sample_id="Sample", pool_id="Pool", house="House", program="Program", wells="PCR wells",
                 serovar="Serovar", share_pct="Share of Salmonella genomes, %", low95_pct="95% low, %", high95_pct="95% high, %",
                 z="Evidence, z (call at 4)", at_or_above_0p5="At or above 0.5%?", note="Note", dna_ng_ul="DNA, ng/uL", plate="Plate")
LOD_HEAD = dict(CALL_HEAD, reads="Library-spacer reads", crosstalk_pct_of_reads="Of which expected cross-talk, %",
                target_LOD_pct=f"{TARGET} LOD, %", median_LOD_pct="Median LOD over all serovars, %", worst_LOD_pct="Worst LOD, %",
                worst_LOD_serovar="Serovar with worst LOD", serovars_with_LOD_above_0p5="Serovars with LOD above 0.5%",
                target_called=f"{TARGET} called?", target_upper95_if_not_called_pct=f"{TARGET} upper 95% limit if not called, %",
                target_z=f"{TARGET} z", statement="What this library can support", fit_chi2_per_df="Fit, chi-square/df",
                missing_spacers="Spacers missing from a called array")
LOD_FMT = dict(crosstalk_pct_of_reads="0.0", target_LOD_pct=PCT, median_LOD_pct=PCT, worst_LOD_pct=PCT, target_z="0.0",
               target_upper95_if_not_called_pct=PCT, fit_chi2_per_df=PCT, dna_ng_ul="0.0")
CALL_FMT = dict(share_pct=PCT, low95_pct=PCT, high95_pct=PCT, z="0.0")


def trial_tables(book, args, gfit, glod, glods, S, prof, derived):
    """Pools, houses, program results. Formulas are left live so the rule for non-detects can be changed."""
    H = find_header(args.trial, "houses", "house").dropna(subset=["house"])
    C = find_header(args.trial, "cecal_pools", "pool_id").dropna(subset=["pool_id"])
    arms = args.arms
    C = C.merge(H[["house", "farm", "program"]], on="house", how="left")
    miss = [p for p in C.pool_id if p not in gfit]
    if miss:
        say(f"WARNING: {len(miss)} pools in the trial records have no library: {miss[:5]}")
    C = C[C.pool_id.isin(gfit)].reset_index(drop=True)
    host = "Kentucky I (ST152)"
    mpn = C.salmonella_log10_mpn_g.values
    sh = {p: shares(gfit[p]) for p in C.pool_id}
    get = lambda n: np.array([sh[p].get(n, (np.nan,) * 3)[0] for p in C.pool_id])
    rng = lambda n, i: np.array([sh[p].get(n, (np.nan,) * 3)[i] for p in C.pool_id])
    inf, L = get(TARGET), np.array([glods[p][TARGET] for p in C.pool_id])
    up = np.array([upper_limit(gfit[p], TARGET)[1] for p in C.pool_id])
    est = np.array([upper_limit(gfit[p], TARGET)[0] for p in C.pool_id])
    called = ~np.isnan(inf)
    hs = H.set_index("house")
    house = lambda v: pd.Series(v).groupby(C.house.values).mean()

    def run(v):
        return paired(house(v).reindex(hs.index).values, hs.reset_index(), arms)
    burden = lambda sub: mpn + np.log10(np.where(called, inf, sub))
    res = {}
    sens = []
    for lab, sub in [(f"{args.nd:g} x LOD (primary)", args.nd * L), ("1 x LOD (highest share that could be missed)", L), ("0.1 x LOD", 0.1 * L),
                     ("0.01 x LOD", 0.01 * L), ("Model estimate without a call threshold, floor 0.01%", np.maximum(est, 1e-4)),
                     ("Upper 95% limit of the share", up)]:
        d, m, lo, hi, sd = run(burden(sub))
        res[lab] = (d, m, lo, hi, sd)
        sens.append((lab, m, lo, hi, sd, decision(lo, hi)))
    prim = list(res.values())[0]
    v0 = burden(args.nd * L)
    for farm in hs.farm.unique():                          # leave one farm out
        keep = hs.reset_index()
        d, m, lo, hi, sd = paired(house(v0).reindex(hs.index).values[(keep.farm != farm).values], keep[keep.farm != farm], arms)
        sens.append((f"Primary rule, {farm} left out", m, lo, hi, sd, decision(lo, hi)))
    flip = None                                           # at what multiple would the Infantis decision change?
    for q in np.geomspace(args.nd, 1e-3, 120):
        d, m, lo, hi, sd = run(burden(q * L))
        if decision(lo, hi) != decision(prim[2], prim[3]):
            flip = (q, decision(lo, hi))
            break
    ok = inf >= REQ
    v = mpn + np.log10(np.where(ok, np.nan_to_num(inf), REQ / 2))
    d, m, lo, hi, sd = run(v)
    sens.append(("Calls under 0.5% ignored, all set to 0.25%", m, lo, hi, sd, decision(lo, hi)))
    used = np.where(called, inf, args.nd * L)
    for k, lab in [(3, "3 times better"), (10, "10 times better"), (1 / 3, "3 times worse"), (0.1, "10 times worse")]:
        d, m, lo, hi, sd = run(mpn + np.log10(used / (used + k * (1 - used))))     # share before enrichment
        sens.append((f"If {TARGET} grew {lab} than the other serovars in enrichment", m, lo, hi, sd, decision(lo, hi)))
    # ---- program sheet (formulas refer to the pool and house sheets)
    ws, r = book.sheet("Program_results", f"{args.trial_id}: {arms[0]} minus {arms[1]} program",
                       ["Protocol sections 4 and 6. House value = mean of its pool values in log10 MPN/g. Interval = t interval over the farm differences.",
                        "Cells in the first table are formulas on House_results, which are formulas on Pools. Change the yellow cell to change the rule for pools where Infantis is not called."])
    ws.cell(r, 1, f"Share used where {TARGET} is not called, x pool LOD").font = book.F(bold=True)
    nd = ws.cell(r, 2, args.nd)
    nd.fill = book.P("solid", fgColor="FFFF00")
    ND = f"Program_results!$B${r}"
    r += 2
    top = r
    n_farm = hs.farm.nunique()
    ends = [(f"{TARGET} burden (primary)", "F"), ("Total Salmonella", "D"), ("Kentucky burden", "H")]
    hh = ["Endpoint", f"{arms[0]} minus {arms[1]}, log10", "95% low", "95% high", "Fold change", "SD of farm differences", "Farms", "Section 6 decision"]
    book.table(ws, pd.DataFrame(columns=hh), r, widths={"Endpoint": 62, "Section 6 decision": 24, "Fold change": 14, "SD of farm differences": 14}, fmt={h: "0.00" for h in hh[1:7]})
    hr0 = r + 1 + len(ends) + 3
    farms = list(hs.farm.unique())
    for i, (lab, _c) in enumerate(ends):
        c = "BCD"[i]
        R = f"{c}{hr0}:{c}{hr0 + n_farm - 1}"
        q = r + 1 + i
        cells = [lab, f"=AVERAGE({R})", f"=B{q}-TINV(0.05,G{q}-1)*F{q}/SQRT(G{q})", f"=B{q}+TINV(0.05,G{q}-1)*F{q}/SQRT(G{q})",
                 f"=10^B{q}", f"=STDEV({R})", f"=COUNT({R})",
                 f'=IF(AND(D{q}<0.5,C{q}>0),"Sponsor decides",IF(D{q}<0.5,"GO",IF(C{q}>0,"STOP","HOLD")))' if i == 0 else None]
        for j, v in enumerate(cells):
            x = ws.cell(q, 1 + j, v)
            x.border = book.line
            x.number_format = "0.000" if j == 4 else "0.00" if 0 < j < 6 else "General"
            x.alignment = book.A(horizontal="right") if 0 < j < 7 else book.A(horizontal="left", indent=1)
            x.font = book.F()
            if i == 0:
                x.font = book.F(bold=True)
    r = hr0 - 1
    book.table(ws, pd.DataFrame(columns=["Farm"] + [e[0] + f", {arms[0]} minus {arms[1]}" for e in ends]), r, fmt={e[0] + f", {arms[0]} minus {arms[1]}": "0.00" for e in ends})
    hpos = {h: i for i, h in enumerate(hs.index)}
    hrow0 = 6
    for i, fm in enumerate(farms):
        x = ws.cell(hr0 + i, 1, fm)
        x.border, x.font, x.alignment = book.line, book.F(), book.A(horizontal="left", indent=1)
        hn = [h for h in hs.index if hs.farm[h] == fm and hs.program[h] == arms[0]][0]
        ho = [h for h in hs.index if hs.farm[h] == fm and hs.program[h] == arms[1]][0]
        for j, (_l, c) in enumerate(ends):
            x = ws.cell(hr0 + i, 2 + j, f"=House_results!{c}{hrow0 + hpos[hn]}-House_results!{c}{hrow0 + hpos[ho]}")
            x.number_format, x.border, x.font = "0.00", book.line, book.F()
    r = hr0 + n_farm + 1
    ws.cell(r, 1, "Does the answer depend on how uncalled pools are treated, on one farm, or on uneven growth in enrichment? (fixed values from the script)").font = book.F(bold=True)
    sdf = pd.DataFrame(sens, columns=["Treatment", "Difference, log10", "95% low", "95% high", "SD of farm differences", "Section 6 decision"])
    r = book.table(ws, sdf, r + 1, fmt={c: "0.00" for c in sdf.columns[1:5]})
    n_nd = int((~called).sum())
    ws.cell(r, 1, f"{n_nd} of {len(C)} pools have no {TARGET} call: " + ", ".join(f"{p} ({g})" for p, g in zip(C.pool_id[~called], C.program[~called])) + ".")
    ws.cell(r + 1, 1, f"Lowering the share given to those pools changes the decision only at {flip[0]:.3f} x LOD or less (then: {flip[1]})." if flip
            else "No multiple of the LOD between 0.001 and the primary value changes the decision.")
    # ---- house sheet
    ws, r = book.sheet("House_results", "House values", ["Means are formulas on the Pools sheet. 'Present' counts pools of the six with a call, and the range of shares.",
                                                         f"The {TARGET} mean uses the non-detect rule set on Program_results."])
    assert r == hrow0 - 1
    n0, n1 = 6, 5 + len(C)
    hd = ["House", "Farm", "Program", "Total Salmonella, log10 MPN/g", f"Pools with {TARGET} called (of 6)", f"{TARGET} burden, log10 MPN/g",
          f"{TARGET} share, median of pools, %", "Kentucky burden, log10 MPN/g", "Serovars present: pools with a call, range of share %", "Field note"]
    note = hs["field_note"] if "field_note" in hs else pd.Series("", index=hs.index)
    book.table(ws, pd.DataFrame(columns=hd), r, widths={hd[8]: 95, hd[9]: 60, hd[1]: 16}, fmt={h: "0.00" for h in hd[3:8]})
    present = {}
    for i, h in enumerate(hs.index):
        pools = list(C.pool_id[C.house == h])
        d = defaultdict(list)
        for p in pools:
            for n, t in sh[p].items():
                d[n].append(100 * t[0])
        present[h] = d
        med = [100 * inf[j] if called[j] else 100 * args.nd * L[j] for j in np.flatnonzero((C.house == h).values)]
        txt = "; ".join(f"{n}: {len(v)} ({min(v):.1f} to {max(v):.1f})" if len(v) > 1 else f"{n}: 1 ({v[0]:.1f})"
                        for n, v in sorted(d.items(), key=lambda t: (-len(t[1]), -max(t[1]))))
        rr = hrow0 + i
        rg = lambda c: f"Pools!${c}${n0}:${c}${n1}"
        vals = [h, hs.farm[h], hs.program[h], f"=AVERAGEIFS({rg('E')},{rg('B')},A{rr})", f'=COUNTIFS({rg("B")},A{rr},{rg("G")},"yes")',
                f"=AVERAGEIFS({rg('M')},{rg('B')},A{rr})", float(np.median(med)), f"=AVERAGEIFS({rg('O')},{rg('B')},A{rr})", txt,
                note[h] if isinstance(note[h], str) else None]
        for j, v in enumerate(vals):
            x = ws.cell(rr, 1 + j, v)
            x.border = book.line
            x.alignment, x.font = book.A(vertical="top", horizontal="right") if 3 <= j <= 7 else book.A(wrap_text=j >= 8, vertical="top", horizontal="left", indent=1), book.F()
            x.number_format = "0.00" if j in (3, 5, 6, 7) else "General"
    ws.freeze_panes = "B6"
    # ---- pools
    picks = None
    if args.picks:
        picks = pd.read_csv(args.picks).set_index("pool_id")
    ws, r = book.sheet("Pools", "Cecal pools: one line per pool, PCR wells of a pool fitted together",
                       [f"Burden = log10 MPN/g + log10(share). Where {TARGET} is not called the share used is the multiple of the LOD set on Program_results.",
                        "Full list of serovars per pool is on Pool_calls."])
    assert r == n0 - 1
    df = pd.DataFrame(dict(pool=C.pool_id, house=C.house, farm=C.farm, program=C.program, mpn=mpn, wells=[int((S.sample_id == p).sum()) for p in C.pool_id],
                           called=np.where(called, "yes", "no"), inf=100 * inf, lo=100 * rng(TARGET, 1), hi=100 * rng(TARGET, 2), lod=100 * L,
                           used=[f'=IF(G{n0 + i}="yes",H{n0 + i},{ND}*K{n0 + i})' for i in range(len(C))],
                           burden=[f"=E{n0 + i}+LOG10(L{n0 + i}/100)" for i in range(len(C))],
                           ken=100 * get(host), kb=[f"=E{n0 + i}+LOG10(N{n0 + i}/100)" for i in range(len(C))],
                           others=["; ".join(f"{n} {100 * t[0]:.2f}" for n, t in sorted(sh[p].items(), key=lambda q: -q[1][0]) if n not in (TARGET, host)) for p in C.pool_id],
                           support=[glod[p]["statement"] for p in C.pool_id],
                           pick=[picks.serotype.get(p, "") if picks is not None else "" for p in C.pool_id]))
    heads = dict(pool="Pool", house="House", farm="Farm", program="Program", mpn="Total Salmonella, log10 MPN/g", wells="PCR wells", called=f"{TARGET} called?",
                 inf=f"{TARGET} share, %", lo="95% low, %", hi="95% high, %", lod=f"{TARGET} LOD, %", used="Share used for burden, %", burden=f"{TARGET} burden, log10 MPN/g",
                 ken="Kentucky I share, %", kb="Kentucky burden, log10 MPN/g", others="Other serovars, share %", support="What this pool can support", pick="Culture pick")
    fm = {k: "0.00" for k in ("mpn", "inf", "lo", "hi", "lod", "used", "burden", "ken", "kb")}
    book.table(ws, df, r, heads, fm, widths=dict(others=74, support=78, farm=15, pick=26), freeze=1, filt=True,
               flag=lambda c, v, row: (c == "called" and v == "no") or (c == "support" and str(v).startswith("Cannot")))
    # ---- vaccine and field strain
    vac = [(n, b) for c, n, g_ in derived for b in [prof.match(n)] if b]
    vt = None
    if vac:
        vn, bn = vac[0]
        gone = [g_ for c, n, g_ in derived if n == vn][0]
        rows = []
        for j, p in enumerate(C.pool_id):
            f = gfit[p]
            if vn not in f.called and bn not in f.called:
                continue
            ix = [f.ids.index(s) for s in gone]
            rest = [i for i, s in enumerate(f.ids) if s in prof.sp[vn] and s not in gone and sum(s in prof.sp[c] for c in f.called if c not in (vn, bn)) == 0]
            e = f.cal.e(f.ids)
            lev = (f.y - f.x)[rest].sum() / e[rest].sum()
            tv, tb = sh[p].get(vn), sh[p].get(bn)
            uv, ub = upper_limit(f, vn)[1], upper_limit(f, bn)[1]
            rows.append((p, C.program[j], 100 * tv[0] if tv else np.nan, 100 * tv[1] if tv and tv[1] else np.nan, 100 * tv[2] if tv else np.nan,
                         100 * tb[0] if tb else np.nan, 100 * tb[1] if tb and tb[1] else np.nan, 100 * tb[2] if tb else np.nan,
                         100 * ub if not tb else np.nan, 100 * uv if not tv else np.nan,
                         f.y[ix].sum(), f.x[ix].sum() + lev * e[ix].sum(),
                         mpn[j] + np.log10(tb[0]) if tb else np.nan, picks.serotype.get(p, "") if picks is not None else ""))
        vt = pd.DataFrame(rows, columns=["Pool", "Program", "Vaccine strain, %", "95% low, %", "95% high, % ", "Field type, %", "95% low, % ", "95% high, %",
                                         "Field type upper 95% limit if not called, %", "Vaccine upper 95% limit if not called, %",
                                         "Reads on the telltale spacers", "Reads expected there if all were field type", "Field type burden, log10 MPN/g", "Culture pick"])
        ws, r = book.sheet("Typhimurium", "Typhimurium: vaccine strain or field strain",
                           [f"The control well of the vaccine ({vn}) lacks {', '.join(gone)}, which the field control strain and the spacer library profile carry.",
                            "Vaccine alone leaves those spacers empty. Only pools with a Typhimurium call are listed. SeroSeq cannot separate field Typhimurium from I 4,[5],12:i:-."])
        book.table(ws, vt, r, fmt={c: "0.00" for c in vt.columns[2:10]} | {vt.columns[10]: "0", vt.columns[11]: "0", vt.columns[12]: "0.00"}, freeze=1)
    # ---- culture
    cult = None
    if picks is not None:
        rows = []
        for j, p in enumerate(C.pool_id):
            if p not in picks.index:
                continue
            t = str(picks.serotype[p])
            m = [n for n in sh[p] if n.split(",")[0].split(" ")[0] == t.split(" ")[0]]
            if m:
                verdict = "in pool, " + ", ".join(f"{n} {100 * sh[p][n][0]:.1f}%" for n in m)
            else:
                un = [n for n in sh[p] if n.startswith("Unlisted")]
                verdict = ("pool holds " + ", ".join(f"{n} {100 * sh[p][n][0]:.1f}%" for n in un) if un and "pending" in t else "NOT FOUND IN POOL")
            rows.append((p, C.program[j], picks.isolate_id[p], t, picks.antigens[p], verdict, 100 * inf[j] if called[j] else np.nan))
        cult = pd.DataFrame(rows, columns=["Pool", "Program", "Isolate", "Culture pick", "Antigens", "SeroSeq on the same pool", f"{TARGET} share, %"])
        agg = []
        for a in arms:
            k = cult.Program == a
            q = cult[f"{TARGET} share, %"][k].fillna(0) / 100
            agg.append((a, int(k.sum()), int((cult["Culture pick"][k] == TARGET).sum()), q.sum(), np.sqrt((q * (1 - q)).sum()),
                        int((q > 0).sum()), C.house[(C.program == a) & called].nunique()))
        ws, r = book.sheet("Culture_vs_SeroSeq", "Why one colony per pool gave a different picture",
                           [f"Expected picks = sum over pools of the {TARGET} share. One colony mostly returns the commonest serovar in the pool."])
        adf = pd.DataFrame(agg, columns=["Program", "Picks", f"{TARGET} picks seen", "Picks expected from SeroSeq shares", "SD", f"Pools with {TARGET} called", f"Houses with {TARGET} called"])
        r = book.table(ws, adf, r, fmt={"Picks expected from SeroSeq shares": "0.0", "SD": "0.0"})
        book.table(ws, cult, r, fmt={f"{TARGET} share, %": PCT}, widths={"SeroSeq on the same pool": 62, "Antigens": 30, "Culture pick": 26})
        res["picks"] = adf
    res["prim"], res["sens"], res["pools"], res["present"], res["typh"], res["cult"] = prim, sdf, df, present, vt, cult
    res["total"], res["ken"] = run(mpn), run(mpn + np.log10(get(host)))
    res["flip"] = flip
    res["houses"], res["v0"], res["C"] = hs, v0, C
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--library", required=True, help="spacer library workbook (profiles and spacers sheets)")
    ap.add_argument("--plate-sheet", required=True, help="plate sheet workbook, one sheet per plate")
    ap.add_argument("--features", required=True, nargs="+", help="feature exports, one CSV per plate")
    ap.add_argument("--controls", help="workbook with control strains and mock mixes")
    ap.add_argument("--calibration", help="workbook written by an earlier run: reuse its yields and added profiles")
    ap.add_argument("--trial", help="trial records workbook (houses and cecal_pools sheets)")
    ap.add_argument("--picks", help="culture picks CSV")
    ap.add_argument("--trial-id", default="TF-26-04")
    ap.add_argument("--arms", nargs=2, default=["New", "Standard"], metavar=("TEST", "REFERENCE"))
    ap.add_argument("--nd", type=float, default=0.5, help="share used where Infantis is not called, as a multiple of the LOD")
    ap.add_argument("--classes", nargs="+", default=["trial", "blind"], help="plate sheet classes to report (default: trial blind)")
    ap.add_argument("--validate", action="store_true", help="add the performance tests (about 1 more minute)")
    ap.add_argument("--out", required=True, help="workbook to write")
    args = ap.parse_args(argv)

    args.features = [q for p in args.features for q in (sorted(glob.glob(p)) or [p])]   # Windows does not expand *
    prof = Profiles(args.library)
    if TARGET not in prof.sp:
        sys.exit(f"{TARGET} is not in the spacer library.")
    S = read_plate_sheet(args.plate_sheet)
    X = read_features(args.features, S.index)
    S = S[S.plate.isin({l.rsplit("-", 1)[0] for l in X.columns})]
    gaps = [l for l in S.index if l not in X.columns]
    for l in gaps:
        X[l] = 0.0
    say(f"{X.shape[1]} libraries on {S.plate.nunique()} plates, {X.shape[0]} features" + (f"; {len(gaps)} libraries without reads" if gaps else ""))

    if "feature_reads" in S:
        off_by = (X.sum() - S.feature_reads.reindex(X.columns)).abs()
        if (off_by > 0).any():
            say(f"WARNING: reads on the plate sheet and in the export differ for {int((off_by > 0).sum())} libraries, e.g. {off_by.idxmax()}")
    mixes, strains = control_tables(args.controls, prof)
    cal = load_calibration(args.calibration, prof) if args.calibration else None
    X, n_fold = fold_errors(X, prof.seq2id)
    E, rates, oe, cvx = fit_crosstalk(X, S, cal.hop if cal else None)
    for p, (a, b, src) in rates.items():
        say(f"  {p}: leak per read {a:.5f} within row, {b:.5f} within column ({src})")
    derived = []
    if cal is None:
        derived = derive_profiles(X, E, S, strains, prof)
        cal = calibrate(X, E, S, mixes, strains, derived, prof)
        if cal is None:
            sys.exit("No mock wells in this batch, so spacer yields cannot be fitted. Give --calibration <earlier results workbook>.")
        cal_src = "fitted on this batch"
        n_mock = int(S.sample_id.isin(mixes).sum())
        if n_mock < 8:
            say(f"WARNING: yields rest on only {n_mock} mock wells. An earlier control plate through --calibration is safer.")
        if not derived:
            say("WARNING: no control-strain wells show a vaccine array in this batch, so vaccine and field Typhimurium are NOT separated. "
                "Use --calibration with a workbook from a batch that had the control plate.")
    else:
        for n in prof.sp:
            if " array without " in str(prof.note.get(n, "")):
                derived.append((n, n, prof.note[n].split(" array without ")[1].split(", as seen")[0].split(", ")))
        cal_src = f"taken from {args.calibration}"
    cal.cvx = max(cvx, cal.cvx if args.calibration else 0.05)
    B = Batch(X, S, prof)
    B.E, B.cal = E, cal
    B.set_ids()
    sample = [l for l in S.index if not is_empty(S["class"])[l]]
    say("first pass: fitting every library with listed serovars")
    fits = B.fit_all(sample)
    made, off = discover(X, E, S, prof, cal, fits)
    for m in made:
        say(f"  unlisted serovar kept as {m[0]}: {len(m[1])} new spacers + {len(m[2])} shared with {m[3]}, in {m[4]} samples")
    B.set_ids()
    if not args.calibration:
        fit_between(B, mixes)
    say(f"  spacer noise {np.sqrt(cal.phi):.3f}, whole-serovar noise {cal.sb:.3f} (natural log), yields {cal_src}")
    say("second pass")
    fits = B.fit_all(list(S.index))

    classes = [c for c in args.classes if (S["class"] == c).any()]
    if not classes:
        classes = sorted(set(S["class"][~is_empty(S["class"])]) - {"mock", "control strain"})
    rep = S[S["class"].isin(classes)]
    libkey = lambda l: dict(library_id=l, sample_id=S.sample_id[l])
    lib_calls, lib_lod = [], []
    for l in rep.index:
        lib_calls += call_rows(fits[l], libkey(l))
        lib_lod.append(lod_row(fits[l], dict(libkey(l), dna_ng_ul=S.dna_ng_ul.get(l) if "dna_ng_ul" in S else None))[0])
    gfit, glod, glods, pool_calls = {}, {}, {}, []
    for sid, g in rep.groupby("sample_id", sort=True):
        L = list(g.index)
        gfit[sid] = fits[L[0]] if len(L) == 1 else B.fit(L)
        glod[sid], glods[sid] = lod_row(gfit[sid], dict(sample_id=sid, wells=len(L)))
        pool_calls += call_rows(gfit[sid], dict(sample_id=sid, wells=len(L)))

    book = Book()
    tr = None
    ws0, r0 = book.sheet("Read_me", "SeroSeq serovar calls and shares")
    if args.trial:
        tr = trial_tables(book, args, gfit, glod, glods, S, prof, derived)
    pc = pd.DataFrame(pool_calls)
    for c in CALL_COLS:
        if c not in pc:
            pc[c] = np.nan
    blind = set(S.sample_id[S["class"] == "blind"])
    if (~pc.sample_id.isin(blind)).any():
        ws, r = book.sheet("Pool_calls", "Every serovar called in every pool or sample", ["PCR wells of one sample are fitted together. Calls below 0.5% are kept and marked."])
        book.table(ws, pc[~pc.sample_id.isin(blind)], r, CALL_HEAD, CALL_FMT, freeze=2, filt=True)
    if blind:
        b = pc[pc.sample_id.isin(blind)].copy()
        ws, r = book.sheet("Blinds", "Blind panel: committed compositions, made before the sealed sheet was opened",
                           ["Both PCR wells fitted together. Shares are percent of genome copies. The first table also gives what could still be hidden in each mix.",
                            "Serovars that share one array pattern cannot be separated: Hadar or Istanbul; Typhimurium or I 4,[5],12:i:-."])
        rows = []
        for s in sorted(blind):
            f = gfit[s]
            u = {n: upper_limit(f, n) for n in f.names if n not in f.called}
            w = max(u, key=lambda n: u[n][1])
            zt = max(u, key=lambda n: u[n][2])
            rows.append((s, glod[s]["wells"], " + ".join(f"{n} {100 * t[0]:.1f}" for n, t in sorted(shares(f).items(), key=lambda q: -q[1][0])), glod[s]["target_LOD_pct"] if TARGET not in f.called else np.nan,
                         glod[s]["median_LOD_pct"], w, 100 * u[w][1], zt, u[zt][2], glod[s]["statement"]))
        bl = pd.DataFrame(rows, columns=["Blind", "PCR wells", "Committed composition, %", f"{TARGET} LOD where not called, %", "Median LOD, %", "Uncalled serovar with the widest limit", "Its upper 95% limit, %",
                                         "Uncalled serovar with most evidence", "Its z (call at 4)", "What the pair of wells can support"])
        B_ = bl.columns
        r = book.table(ws, bl, r, fmt={B_[3]: PCT, B_[4]: PCT, B_[6]: PCT, B_[8]: "0.0"}, widths={B_[2]: 62, B_[5]: 24, B_[7]: 24, B_[9]: 60}, wrap=(B_[2], B_[9]))
        ws.cell(r, 1, "Every serovar with its interval").font = book.F(bold=True)
        book.table(ws, b.drop(columns=["at_or_above_0p5"]), r + 1, CALL_HEAD, CALL_FMT)
    lc = pd.DataFrame(lib_calls)
    for c in CALL_COLS:
        if c not in lc:
            lc[c] = np.nan
    ws, r = book.sheet("Library_calls", "Every serovar called in every library (single PCR wells)", ["Calls below 0.5% are kept and marked."])
    book.table(ws, lc, r, CALL_HEAD, CALL_FMT, freeze=2, filt=True)
    ws, r = book.sheet("Library_limits", "How low each library could have seen",
                       ["LOD = smallest share of Salmonella genomes that would be called 95 times in 100 in that library. Orange: cannot support a call at 0.5% for Infantis.",
                        "'Worst LOD' looks at every serovar in the library file, including the ones present. Samples run in two wells appear once per well here and combined in the lower table."])
    fl = lambda c, v, row: c == "statement" and str(v).startswith("Cannot")
    ll = pd.DataFrame(lib_lod)
    r = book.table(ws, ll, r, LOD_HEAD, LOD_FMT, widths=dict(statement=92, missing_spacers=34, worst_LOD_serovar=28), freeze=2, flag=fl)
    ws.cell(r, 1, "Samples, PCR wells fitted together").font = book.F(bold=True)
    gl = pd.DataFrame(glod.values())
    gl = gl.rename(columns={"sample_id": "library_id", "wells": "sample_id"})
    gl.insert(2, "dna_ng_ul", np.nan)
    book.table(ws, gl, r + 1, dict(LOD_HEAD, library_id="Sample", sample_id="PCR wells"), LOD_FMT, flag=fl)
    # unlisted and off-target
    ws, r = book.sheet("Unlisted_features", "Features that are not in the spacer library",
                       ["Kept as a provisional Salmonella profile when the group brings library spacers with it (they enter the share). Otherwise treated as other Enterobacteriaceae and left out.",
                        f"{n_fold} one-base sequencing variants were added back to their parent spacer first."])
    known_unl = []
    for n in prof.sp:
        if n.startswith("Unlisted"):
            new = sorted(q for q in prof.sp[n] if q.startswith("Unl"))
            known_unl.append((n, len(new), prof.note.get(n, ""), len(prof.sp[n]) - len(new), "; ".join(prof.id2seq[q] for q in new)))
    wd = {"Provisional profile": 34, "Basis": 62, "New spacer sequences": 78, "Where it is strongest": 62, "Sequences": 78, "Samples": 12, "Reads": 12, "New spacers": 12, "Shared spacers": 12}
    r = book.table(ws, pd.DataFrame(known_unl, columns=["Provisional profile", "New spacers", "Basis", "Shared spacers", "New spacer sequences"]), r, widths=wd, wrap=("Basis", "New spacer sequences"))
    book.table(ws, pd.DataFrame([(f"Group {i}, {o[0]} features", o[1], o[3], o[2], o[4]) for i, o in enumerate(sorted(off, key=lambda o: -o[2]), 1)],
                                columns=["Off-target group", "Samples", "Where it is strongest", "Reads", "Sequences"]), r, widths=wd, wrap=("Where it is strongest", "Sequences"))
    val = None
    if args.validate and mixes:
        say("performance tests")
        val = validate(B, mixes, strains, derived, fits, gfit)
        write_performance(book, val)
    elif args.calibration and mixes:
        rows = []
        for l in S.index[S.sample_id.isin(mixes)]:
            sh = shares(fits[l])
            for n, t in mixes[S.sample_id[l]].items():
                p = sh.get(n, (np.nan,) * 3)
                rows.append((l, S.sample_id[l], n, 100 * t, *[100 * q for q in p], "yes" if p[1] <= t <= p[2] else "no"))
        if rows:
            d = pd.DataFrame(rows, columns=["Library", "Mock", "Serovar", "True, %", "Estimate, %", "95% low, %", "95% high, %", "Interval holds truth"])
            cov = (d[d.columns[-1]] == "yes").mean()
            ws, r = book.sheet("Mock_check", "Mock wells of this batch scored with the imported calibration",
                               [f"{100 * cov:.0f}% of intervals hold the true share. Below about 85%, do not use the imported calibration: run a control plate."])
            book.table(ws, d, r, fmt={c: PCT for c in d.columns[3:7]})
            say(f"  mock wells on imported calibration: {100 * cov:.0f}% of intervals hold the truth")
    sp, pf, pa = save_calibration(cal, prof, rates)
    for nm, ti, d, fm in [("Cal_spacers", "Spacer yields (1 = average spacer in the mock mixes)", sp, dict(relative_yield="0.000", sd_log_yield="0.000")),
                          ("Cal_profiles", "Array profiles used, with identical arrays merged and added profiles", pf, dict(scale_sd="0.000")),
                          ("Cal_parameters", "Model parameters", pa, dict(value="0.000000"))]:
        ws, r = book.sheet(nm, ti, ["Read back by --calibration. Do not edit."])
        book.table(ws, d, r, fmt=fm, freeze=True)
    ws, r = book.sheet("Cross_talk", "Cross-talk between wells", ["Leak rates are fitted on empty wells. The second table compares observed and expected reads in those wells."])
    r = book.table(ws, pd.DataFrame([(p, *v) for p, v in rates.items()], columns=["Plate", "Leak per read, same row", "Leak per read, same column", "Source"]), r,
                   fmt={"Leak per read, same row": "0.00000", "Leak per read, same column": "0.00000"})
    oe = oe.assign(sample=[S.sample_id[l] for l in oe.library_id], called=[", ".join(fits[l].called) or "nothing" for l in oe.library_id])
    book.table(ws, oe[["library_id", "sample", "observed", "expected", "called"]], r, dict(library_id="Library", sample="Well", observed="Reads seen", expected="Reads expected from leaks", called="Serovars called"), dict(expected="0"))
    read_me(book, ws0, args, rates, cal, cal_src, bool(val), tr)
    book.wb.save(args.out)
    if tr:
        d, m, lo, hi, sd = tr["prim"]
        say(f"{TARGET} burden, {args.arms[0]} minus {args.arms[1]}: {m:+.2f} log10 (95% {lo:+.2f} to {hi:+.2f}) -> {decision(lo, hi)}")
    say(f"wrote {args.out}")
    return dict(B=B, fits=fits, gfit=gfit, glod=glod, trial=tr, val=val, calls=pc, libs=ll, made=made, rates=rates, oe=oe)


def write_performance(book, val):
    ws, r = book.sheet("Performance", "How well the method does", ["Mock mixes: each mix is scored with yields fitted without it, so the truth was not used."])
    H = lambda t, r: setattr(ws.cell(r, 1, t), "font", book.F(bold=True))
    m = val["mock"]
    if len(m):
        bins = pd.cut(m.true_pct, [0, 0.45, 1.05, 3.05, 9, 100], labels=["0.2%", "0.5 to 1%", "1.5 to 3%", "5 to 8.3%", "11 to 45%"])
        a = m.groupby(bins, observed=True).agg(n=("called", "size"), called=("called", "sum"), cov=("covered", "mean"),
                                               rms=("log10_error", lambda e: np.sqrt((e ** 2).mean()))).reset_index()
        a["cov"] *= 100
        a.loc[len(a)] = ["All", a.n.sum(), a.called.sum(), 100 * m.covered.mean(), np.sqrt((m.log10_error ** 2).mean())]
        H("Held-out mock mixes by true share", r)
        r = book.table(ws, a, r + 1, dict(true_pct="True share", n="Serovar x well", called="Called", cov="Intervals holding the truth, %", rms="Typical error, log10"), dict(cov="0", rms="0.000"))
        g = m.groupby(["mix", "serovar"], sort=False).agg(wells=("called", "size"), called=("called", "sum"), true=("true_pct", "first"), est=("est_pct", "mean"),
                                                          lo=("est_pct", "min"), hi=("est_pct", "max"), cov=("covered", "sum")).reset_index()
        H("By mix and serovar", r)
        r = book.table(ws, g, r + 1, dict(mix="Mix", serovar="Serovar", wells="Wells", called="Called", true="True, %", est="Mean estimate, %", lo="Lowest, %", hi="Highest, %", cov="Intervals holding the truth"),
                       dict(true="0.0", est=PCT, lo=PCT, hi=PCT))
    s = val["spec"].groupby("set").agg(wells=("wrong_calls", "size"), wrong=("wrong_calls", "sum")).reset_index()
    H("Serovars called that should not be there", r)
    r = book.table(ws, s, r + 1, dict(set="Set", wells="Wells", wrong="Wrong calls"))
    k = val["spike"]
    if len(k):
        g = k.groupby("host_reads").agg(n=("called_at_LOD", "size"), L=("predicted_LOD_pct", "median"), lo=("predicted_LOD_pct", "min"), hi=("predicted_LOD_pct", "max"),
                                        hit=("called_at_LOD", "mean"), null=("called_without_target", "sum")).reset_index()
        g["hit"] *= 100
        H(f"LOD test: real {TARGET} control reads added at the predicted LOD to thinned {val['spike_host']} reads, on the real cross-talk of each empty well (goal 95%)", r)
        r = book.table(ws, g, r + 1, dict(host_reads="Reads in library", n="Trials", L="Predicted LOD, median %", lo="Lowest %", hi="Highest %", hit=f"{TARGET} called at LOD, %", null=f"{TARGET} called with none added"),
                       dict(L=PCT, lo=PCT, hi=PCT, hit="0"))
    p = val["reps"]
    if len(p):
        b = p[p.called_in == "both wells"]
        H("Agreement of the two PCR wells (trial pools and blinds)", r)
        t = pd.DataFrame([("Serovar pairs called in both wells", len(b)), ("Called in one well only", int((p.called_in != "both wells").sum())),
                          ("Typical difference, log10 (SD)", float(b.log10_difference.std())), ("Difference within its 95% range, %", float(100 * (b.difference_in_se.abs() < Z95).mean()))], columns=["Measure", "Value"])
        r = book.table(ws, t, r + 1, fmt=dict(Value="0.00"))
        book.table(ws, p, r, dict(sample_id="Sample", serovar="Serovar", well_1_pct="Well 1, %", well_2_pct="Well 2, %", log10_difference="Difference, log10", difference_in_se="Difference in standard errors", called_in="Called in"),
                   dict(well_1_pct=PCT, well_2_pct=PCT, log10_difference="0.00", difference_in_se="0.0"))


def read_me(book, ws, args, rates, cal, cal_src, has_val, tr):
    rows = []
    if tr:
        d, m, lo, hi, sd = tr["prim"]
        rows += [("Main result", f"{TARGET} burden, {args.arms[0]} minus {args.arms[1]}: {m:+.2f} log10 MPN/g, 95% interval {lo:+.2f} to {hi:+.2f}, {len(d)} farms. Section 6 decision: {decision(lo, hi)}.")]
    rows += [("Share", "Percent of Salmonella genomes in the enriched sample, corrected for array length, spacer yield and reads leaked from other wells. Serovars not in the library file are included when recognized."),
             ("95% interval", "Covers counting, spacer noise, whole-serovar PCR noise, yield error and cross-talk error. It does not cover growth differences in the enrichment."),
             ("Call", f"Evidence of at least {ZCALL:g} standard errors above cross-talk and the other serovars, with the serovar's own spacers present as a set. Calls under 0.5% are kept and marked."),
             ("LOD", "Smallest share that would be called 95% of the time in that library. It depends on reads, on neighbors that leak in, and on what else is present."),
             (f"{TARGET} not called", f"Share set to {args.nd:g} x LOD for the burden. Change the yellow cell on Program_results to test another rule.") if tr else None,
             ("Names", "'Typhimurium' means field-type Typhimurium or I 4,[5],12:i:-. 'Typhimurium, live vaccine' means the Corvane ST array pattern. 'Hadar' may be Istanbul. 'Unlisted' profiles are explained on Unlisted_features."),
             ("Yields", f"{cal_src}. Spacer noise {np.sqrt(cal.phi):.3f}, whole-serovar noise {cal.sb:.3f}, natural log units."),
             ("", ""), ("Sheets", "")]
    desc = dict(Program_results="Primary and secondary endpoints, decision, sensitivity", House_results="One line per house", Pools="One line per pool with burdens",
                Pool_calls="Every serovar in every pool", Blinds="Committed blind compositions", Typhimurium="Vaccine strain against field strain, pool by pool",
                Culture_vs_SeroSeq="Colony picks against shares", Library_calls="Every serovar in every PCR well", Library_limits="LOD and the 0.5% statement for every well and sample",
                Unlisted_features="New serovar profile and off-target organisms", Performance="Mocks, false calls, LOD test, replicates", Mock_check="Mock wells against imported yields",
                Cal_spacers="Yield of every spacer", Cal_profiles="Profiles as used", Cal_parameters="Model parameters", Cross_talk="Leak rates and empty wells")
    rows = [q for q in rows if q]
    rows += [(n, desc.get(n, "")) for n in book.wb.sheetnames if n != "Read_me"]
    rows += [("", ""), ("Files read", ", ".join(re.split(r"[\\/]", p)[-1] for p in [args.library, args.plate_sheet, *args.features, args.controls, args.calibration, args.trial, args.picks] if p))]
    for i, (a, b) in enumerate(rows, 3):
        ws.cell(i, 1, a).font = book.F(bold=True)
        ws.cell(i, 2, b).alignment = book.A(wrap_text=True, vertical="top")
        ws.cell(i, 1).alignment = book.A(vertical="top")
        ws.cell(i, 2).font = book.F()
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 24, 110


if __name__ == "__main__":
    main()
