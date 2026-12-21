# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## family\_shares.py

[Open the file](output/family_shares.py) · Python code, 48 KB

```
#!/usr/bin/env python3
"""
family_shares.py - family composition of pooled samples from SNP allele counts

Estimates the share of each full-sib family in each pooled DNA sample from
reference/alternate read counts, given the genotypes of the parents, and from
those shares the survival of each family in each tank.

USAGE
    python family_shares.py --vcf BROODSTOCK.vcf --counts POOL_COUNTS.csv \\
                            --samples SAMPLE_SHEET.xlsx --out RESULTS.xlsx

Families, parents, pools, tanks, salinities, live counts and mock pools are all
read from the files; nothing about a particular trial is written into the code.

METHOD (details in the methods note)
  1. Allele bias. In a heterozygous parent both alleles are present equally, so
     any departure of its reads from 50:50 is the PCR/sequencing bias of that
     locus. The bias (log odds of alternate to reference reads) is estimated
     for every locus from the read depths of the broodstock.
  2. Parental genotypes are re-evaluated from the allele depths with that bias
     allowed for. A clear genotype becomes 0, 1 or 2; a missing or doubtful one
     becomes a weighted average and its uncertainty is carried forward.
  3. Each family's expected allele frequency is (dam + sire dosage) / 4. A
     pool's frequency is the share-weighted average over families. Shares are
     fitted by weighted least squares over all loci, constrained to be
     non-negative and to sum to one.
  4. Intervals come from a bootstrap over loci.
Mock pools are fitted exactly as trial pools. Their known shares are used only
to score the result, never to fit it.

INPUT LAYOUT (as for LS-26)
  Counts CSV : pool_id, locus, ref, alt, ref_reads, alt_reads
  Crosses tab: family, dam, sire
  Pools tab  : pool_id, tank, salinity_ppt, stage ("day N"), animals_in_pool,
               stocked_day1, live_count. The common stock has tank "stock",
               mock pools have tank "mock".
  Mocks tab  : pool_id and one column per family (percent). May be absent.
  Title lines above and notes below the tables are ignored.

Requires Python 3.8+, numpy, pandas, scipy, openpyxl.
"""
import argparse
import gzip
import os
import re
import sys

import numpy as np
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from scipy.optimize import brentq, nnls
from scipy.special import betaln, expit

ERR = 0.002                          # read error: miscalled base, per allele
THETA = np.linspace(-4, 4, 321)      # grid for log-odds allele bias
CRIT_RMSE, CRIT_MAX, CRIT_ABSENT = 1.5, 4.0, 2.0   # trial plan section 7, points
WARNINGS = []


def warn(msg):
    WARNINGS.append(msg)
    print("WARNING: " + msg, file=sys.stderr)


def stop(msg):
    sys.exit("ERROR: " + msg)


# ---------------------------------------------------------------- input files
def read_vcf(path):
    """Return locus table, sample names, ref depth, alt depth, GT text, GQ."""
    op = gzip.open if str(path).endswith(".gz") else open
    loci, rd, ad, gts, gqs, samples = [], [], [], [], [], None
    skipped = 0
    with op(path, "rt") as fh:
        for line in fh:
            if line.startswith("##") or not line.strip():
                continue
            f = line.rstrip("\r\n").split("\t")
            if line.startswith("#CHROM"):
                samples = f[9:]
                continue
            if samples is None:
                stop(f"{path}: no #CHROM header line")
            if "," in f[4] or f[4] == ".":
                skipped += 1
                continue
            keys = f[8].split(":")
            if "AD" not in keys:
                stop(f"{path}: locus {f[2]} has no AD (allele depth) field")
            r, a, g, q = [], [], [], []
            for s in f[9:]:
                d = dict(zip(keys, s.split(":")))
                x = d.get("AD", ".").split(",")
                ok = len(x) == 2 and all(v.isdigit() for v in x)
                r.append(float(x[0]) if ok else 0.0)
                a.append(float(x[1]) if ok else 0.0)
                g.append(d.get("GT", "./.").replace("|", "/"))
                q.append(d.get("GQ", "."))
            name = f[2] if f[2] != "." else f"{f[0]}:{f[1]}"
            loci.append((name, f[0], int(f[1]), f[3], f[4]))
            rd.append(r); ad.append(a); gts.append(g); gqs.append(q)
    if not loci:
        stop(f"{path}: no biallelic loci found")
    if skipped:
        warn(f"{skipped} VCF loci that are not biallelic were skipped.")
    tab = pd.DataFrame(loci, columns=["locus", "chrom", "pos", "ref", "alt"])
    if tab.locus.duplicated().any():
        stop(f"{path}: duplicate locus names, e.g. {tab.locus[tab.locus.duplicated()].iloc[0]}")
    return tab, samples, np.array(rd), np.array(ad), np.array(gts), np.array(gqs)


def read_table(wb, sheet, required):
    """Read the table on a sheet: find its header row, stop at a blank row."""
    names = {s.lower().strip(): s for s in wb.sheetnames}
    if sheet.lower() not in names:
        return None
    rows = [list(r) for r in wb[names[sheet.lower()]].iter_rows(values_only=True)]
    for i, r in enumerate(rows):
        head = [str(c).strip() if c is not None else "" for c in r]
        if all(k in [h.lower() for h in head] for k in required):
            break
    else:
        stop(f"sheet '{sheet}': no header row with columns {', '.join(required)}")
    keep = [j for j, h in enumerate(head) if h]
    body = []
    for r in rows[i + 1:]:
        if all(c is None or str(c).strip() == "" for c in r):
            break
        body.append([r[j] for j in keep])
    df = pd.DataFrame(body, columns=[head[j] for j in keep])
    low = {c.lower(): c for c in df.columns}
    df = df.rename(columns={low[k]: k for k in required})
    for k in required:
        if df[k].dtype == object or str(df[k].dtype).startswith("str"):
            df[k] = df[k].map(lambda v: v.strip() if isinstance(v, str) else v)
    return df


def read_samples(path):
    wb = load_workbook(path, data_only=True)
    crosses = read_table(wb, "Crosses", ["family", "dam", "sire"])
    pools = read_table(wb, "Pools", ["pool_id", "tank", "salinity_ppt", "stage",
                                     "animals_in_pool", "stocked_day1", "live_count"])
    mocks = read_table(wb, "Mocks", ["pool_id"])
    if crosses is None or pools is None:
        stop(f"{path}: needs sheets 'Crosses' and 'Pools'")
    for t, c in ((crosses, "family"), (pools, "pool_id")):
        if t[c].duplicated().any():
            stop(f"{path}: '{t[c][t[c].duplicated()].iloc[0]}' is listed twice")
    if crosses[["family", "dam", "sire"]].isna().any().any():
        stop(f"{path}: a family on the Crosses sheet lacks a dam or a sire")

    def day(s):
        m = re.search(r"day\s*(\d+)", str(s), re.I)
        return int(m.group(1)) if m else np.nan
    pools["day"] = pools["stage"].map(day)
    tank = pools["tank"].astype(str).str.lower()
    pools["kind"] = np.where(tank == "mock", "mock", np.where(tank == "stock", "stock", "tank"))
    for c in ("salinity_ppt", "animals_in_pool", "stocked_day1", "live_count"):
        pools[c] = pd.to_numeric(pools[c], errors="coerce")
    return crosses, pools, mocks


def read_counts(path, tab, pool_ids):
    """Return ref and alt read matrices (locus x pool) aligned to the VCF."""
    c = pd.read_csv(path)
    need = ["pool_id", "locus", "ref", "alt", "ref_reads", "alt_reads"]
    if [k for k in need if k not in c.columns]:
        stop(f"{path}: needs columns {', '.join(need)}")
    if c.duplicated(["pool_id", "locus"]).any():
        stop(f"{path}: some pool/locus pairs appear twice")
    if c[["ref_reads", "alt_reads"]].isna().any().any() or (c[["ref_reads", "alt_reads"]] < 0).any().any():
        warn("blank or negative read counts were set to zero.")
        c[["ref_reads", "alt_reads"]] = c[["ref_reads", "alt_reads"]].fillna(0).clip(lower=0)
    absent = sorted(set(pool_ids) - set(c.pool_id))
    if absent:
        warn("no counts for pool(s) on the sample sheet, omitted: " + ", ".join(absent))
    extra = sorted(set(c.pool_id) - set(pool_ids))
    if extra:
        warn("pool(s) in the counts file but not on the sample sheet, ignored: " + ", ".join(extra))
    m = c.merge(tab[["locus", "ref", "alt"]], on="locus", suffixes=("", "_v"))
    if not len(m):
        stop("no locus names are shared by the counts file and the VCF")
    n_un = c.locus.nunique() - m.locus.nunique()
    if n_un:
        warn(f"{n_un} loci in the counts file are not in the VCF and were ignored.")
    swap = (m.ref == m.alt_v) & (m.alt == m.ref_v)
    bad = ~swap & ((m.ref != m.ref_v) | (m.alt != m.alt_v))
    if swap.any():
        warn(f"{m.locus[swap].nunique()} loci have ref and alt exchanged between files; counts were turned round.")
        m.loc[swap, ["ref_reads", "alt_reads"]] = m.loc[swap, ["alt_reads", "ref_reads"]].values
    if bad.any():
        warn(f"{m.locus[bad].nunique()} loci have different alleles in the two files and were dropped.")
        m = m[~bad]
    ids = [p for p in pool_ids if p not in absent]
    get = lambda k: (m.pivot(index="locus", columns="pool_id", values=k)
                     .reindex(index=tab.locus, columns=ids).fillna(0).values.astype(float))
    return ids, get("ref_reads"), get("alt_reads")


# --------------------------------------------- allele bias, parental genotypes
def bb_ll(a, r, m, rho):
    """Beta-binomial log likelihood (constant dropped); rho = overdispersion."""
    s = (1 - rho) / rho
    return betaln(a + m * s, r + (1 - m) * s) - betaln(m * s, (1 - m) * s)


def fit_broodstock(rd, ad, iters=15):
    """EM over all genotyped broodstock.

    Returns expected dosage and its variance (locus x parent), bias theta and
    its standard error (per locus), effective number of heterozygotes, and the
    fitted spread of bias (tau) and overdispersion (rho)."""
    nl, ns = rd.shape
    n = rd + ad
    theta, af, tau, rho = np.zeros(nl), np.full(nl, 0.5), 0.5, 0.004
    rhos = np.array([0.0005, 0.001, 0.002, 0.003, 0.004, 0.006, 0.008, 0.012, 0.02, 0.03, 0.05])
    for _ in range(iters):
        mu = np.stack([np.full((nl, ns), ERR), np.repeat(expit(theta)[:, None], ns, 1),
                       np.full((nl, ns), 1 - ERR)], 2)
        ll = bb_ll(ad[..., None], rd[..., None], mu, rho)
        ll[n == 0] = 0
        lp = ll + np.log(np.stack([(1 - af) ** 2, 2 * af * (1 - af), af ** 2], 1))[:, None, :]
        post = np.exp(lp - lp.max(2, keepdims=True))
        post /= post.sum(2, keepdims=True)
        af = ((post[..., 1] + 2 * post[..., 2]).sum(1) + 1) / (2 * ns + 2)
        het = post[..., 1] * (n > 0)
        g = np.stack([(het * bb_ll(ad, rd, expit(t), rho)).sum(1) for t in THETA], 1)
        g -= THETA ** 2 / (2 * tau ** 2)
        w = np.exp(g - g.max(1, keepdims=True))
        w /= w.sum(1, keepdims=True)
        theta = w @ THETA
        var = w @ THETA ** 2 - theta ** 2
        tau = max(0.05, np.sqrt((theta ** 2 + var).mean()))
        # overdispersion: profile likelihood over the heterozygotes, with the
        # degree of freedom spent on each locus' bias allowed for
        nh = np.maximum(het.sum(1, keepdims=True), 1)
        corr = np.sqrt(nh / np.maximum(nh - 1, 1))
        m = expit(theta)[:, None]
        f = np.where(n > 0, ad / np.maximum(n, 1), m)
        f2 = np.clip(m + (f - m) * corr, 0, 1)
        rho = rhos[np.argmax([(het * bb_ll(f2 * n, (1 - f2) * n, m, k)).sum() for k in rhos])]
    dos = post[..., 1] + 2 * post[..., 2]
    dvar = post[..., 1] + 4 * post[..., 2] - dos ** 2
    return dos, dvar, theta, np.sqrt(var), het.sum(1), tau, rho


# ------------------------------------------------------------------ the mixture
def expected(p, theta):
    """Expected alternate-read fraction and its slope at true frequency p."""
    b = np.exp(theta)
    den = b * p + 1 - p
    return ERR + (1 - 2 * ERR) * b * p / den, (1 - 2 * ERR) * b / den ** 2


def simplex_ls(G, c):
    """Minimise w'Gw - 2c'w subject to w >= 0 and sum(w) = 1."""
    k = len(c)
    big = 1e4 * np.trace(G) / k
    H = G + big + np.eye(k) * 1e-9 * big
    U = np.linalg.cholesky(H).T
    w, _ = nnls(U, np.linalg.solve(U.T, c + big))
    return w / w.sum()


class Mixture:
    def __init__(self, Q, M, dvar, theta, se):
        # Q locus x family expected frequency; M family x parent (0.25 each)
        self.Q, self.M, self.dvar, self.theta, self.se = Q, M, dvar, theta, se

    def _known_var(self, w, n, m, d):
        v = (m * (1 - m) / np.maximum(n, 1)                    # read sampling
             + (m * (1 - m) * self.se) ** 2                    # bias estimate
             + d ** 2 * (self.dvar @ (w @ self.M) ** 2))       # genotype doubt
        return v

    def fit(self, r, a):
        n = r + a
        use = n > 0
        f = a / np.maximum(n, 1)
        k = self.Q.shape[1]
        w, rho = np.full(k, 1 / k), 0.004
        for _ in range(100):
            p = self.Q @ w
            m, d = expected(p, self.theta)
            v0 = self._known_var(w, n, m, d)
            e2, mm = (f - m) ** 2, m * (1 - m)
            target = max(1, use.sum() - (k - 1))
            h = lambda x: (e2[use] / (v0 + x * mm)[use]).sum() - target
            rho = 0.0 if h(0) <= 0 else brentq(h, 0, 50)       # extra pool noise
            wt = use / (v0 + rho * mm)
            X, y = d[:, None] * self.Q, f - m + d * p
            new = simplex_ls((X * wt[:, None]).T @ X, X.T @ (wt * y))
            done = np.abs(new - w).max() < 1e-7
            w = new
            if done:
                break
        return w, rho, wt

    def bootstrap(self, w0, r, a, wt, draws):
        """Refit with loci resampled; draws = locus multiplicity per replicate."""
        f = a / np.maximum(r + a, 1)
        out = np.empty((len(draws), len(w0)))
        for b, mult in enumerate(draws):
            w, c = w0, wt * mult
            for _ in range(3):
                p = self.Q @ w
                m, d = expected(p, self.theta)
                X = d[:, None] * self.Q
                w = simplex_ls((X * c[:, None]).T @ X, X.T @ (c * (f - m + d * p)))
            out[b] = w
        return out


def pedigree_check(dos, samples, crosses, fits, R, A, theta, mix):
    """Does any other genotyped animal explain a family better than its listed
    parent? Returns the best alternative for each family and the change in misfit."""
    ix = {s: i for i, s in enumerate(samples)}
    prep = []
    for j, (w, rho, wt) in enumerate(fits):
        n = R[:, j] + A[:, j]
        p = mix.Q @ w
        m, d = expected(p, theta)
        prep.append((np.sqrt(wt)[:, None] * d[:, None], np.sqrt(wt) * (A[:, j] / np.maximum(n, 1) - m + d * p)))

    def misfit(Q):
        t = 0.0
        for sd, y in prep:
            X = sd * Q
            w = simplex_ls(X.T @ X, X.T @ y)
            t += ((y - X @ w) ** 2).sum()
        return t
    base, rows = misfit(mix.Q), []
    for k, c in crosses.iterrows():
        best = None
        for role in ("dam", "sire"):
            keep = c["sire"] if role == "dam" else c["dam"]
            for s in samples:
                if s in (c["dam"], c["sire"]):
                    continue
                Q = mix.Q.copy()
                Q[:, k] = (dos[:, ix[keep]] + dos[:, ix[s]]) / 4
                x = misfit(Q) - base
                if best is None or x < best[0]:
                    best = (x, role, s)
        rows.append((c["family"], c["dam"], c["sire"], best[1], best[2], best[0]))
    flagged = sorted((r for r in rows if r[5] < -25), key=lambda r: r[5])
    for i, (f, dam, sire, role, alt, x) in enumerate(flagged):
        warn(f"{f}: the pools fit better with {alt} as {role} than with the {role} on the sheet ({dam if role == 'dam' else sire}). "
             + ("Check the crosses and sample labels before using these results." if i == 0
                else "This may be a side effect of the error above; correct that first and run again."))
    return pd.DataFrame(rows, columns=["family", "dam", "sire", "role replaced", "best alternative", "change in misfit"])


def score(est, true):
    e = 100 * (est - true)
    zero = true == 0
    return dict(rmse=float(np.sqrt((e ** 2).mean())), max=float(np.abs(e).max()),
                absent=float(100 * est[zero].max()) if zero.any() else np.nan)


# -------------------------------------------------------------------- analysis
def analyse(args):
    rng = np.random.default_rng(args.seed)
    tab, samples, rd, ad, gts, gqs = read_vcf(args.vcf)
    crosses, pools, mocks = read_samples(args.samples)
    parents = list(dict.fromkeys(list(crosses.dam) + list(crosses.sire)))
    lost = [p for p in parents if p not in samples]
    if lost:
        stop("parents on the Crosses sheet are not in the VCF: " + ", ".join(map(str, lost)))
    ids, R, A = read_counts(args.counts, tab, list(pools.pool_id))
    pools = pools.set_index("pool_id").loc[ids]
    fam = list(crosses.family.astype(str))
    K, nl = len(fam), len(tab)
    print(f"{K} families, {len(parents)} parents, {nl} loci, {len(ids)} pools")

    dos, dvar, theta, se, nhet, tau, rho_b = fit_broodstock(rd, ad)
    if (nhet < 1.5).any():
        warn(f"{int((nhet < 1.5).sum())} loci have fewer than two heterozygous broodstock; their allele bias is poorly known and they carry less weight.")
    ix = {s: i for i, s in enumerate(samples)}
    pix = [ix[p] for p in parents]
    M = np.zeros((K, len(parents)))
    for k, c in crosses.reset_index(drop=True).iterrows():
        M[k, parents.index(c.dam)] += 0.25
        M[k, parents.index(c.sire)] += 0.25
    Q = dos[:, pix] @ M.T
    mix = Mixture(Q, M, dvar[:, pix], theta, se)

    # can the families be told apart?
    sep = np.sqrt(((Q[:, :, None] - Q[:, None, :]) ** 2).mean(0))
    sep[np.arange(K), np.arange(K)] = np.inf
    for i in range(K):
        for j in range(i + 1, K):
            if sep[i, j] < 0.05:
                warn(f"{fam[i]} and {fam[j]} have almost the same expected allele frequencies (same or very similar parents); only their combined share is reliable.")

    fits = [mix.fit(R[:, j], A[:, j]) for j in range(len(ids))]
    W = np.array([f[0] for f in fits])
    print(f"bootstrap: {args.boot} resamples of loci")
    draws = rng.multinomial(nl, np.full(nl, 1 / nl), size=args.boot).astype(float)
    # the same resampled loci are used for all pools, so locus errors shared by
    # two pools (day 1 and day 45) cancel in the survival ratio as they should
    B = np.stack([mix.bootstrap(W[j], R[:, j], A[:, j], fits[j][2], draws) for j in range(len(ids))], 0)

    # between-animal sampling: from the animals in the pool to the whole tank
    BT = B.copy()
    for j, p in enumerate(ids):
        na = pools.animals_in_pool[p]
        if pools.kind[p] != "mock" and na > 0:
            BT[j] = rng.multinomial(int(na), B[j] / B[j].sum(1, keepdims=True)) / na
    q = lambda x: np.percentile(x, [2.5, 97.5], axis=1)
    lo, hi = q(B)
    tlo, thi = q(BT)
    long = []
    for j, p in enumerate(ids):
        for k in range(K):
            s = pools.loc[p]
            m = s.kind == "mock"
            long.append((p, s.tank, s.salinity_ppt, s.stage, fam[k], W[j, k], min(lo[j, k], W[j, k]), max(hi[j, k], W[j, k]),
                         np.nan if m else min(tlo[j, k], W[j, k]), np.nan if m else max(thi[j, k], W[j, k])))
    long = pd.DataFrame(long, columns=["pool", "tank", "salinity_ppt", "stage", "family", "share", "low95", "high95", "tank_low95", "tank_high95"])

    depth = (R + A).sum(0) / nl
    trial = [j for j, p in enumerate(ids) if pools.kind[p] != "mock"]
    qc = pd.DataFrame({"pool": ids, "tank": pools.tank.values, "stage": pools.stage.values, "mean depth": depth,
                       "loci with reads": ((R + A) > 0).sum(0), "overdispersion": [f[1] for f in fits],
                       "mean interval width": 100 * (hi - lo).mean(1)})
    med = np.median(depth)
    shallow = [j for j in trial if depth[j] < med / 3]
    for j in shallow:
        warn(f"{ids[j]} ({pools.tank.iloc[j]}, {pools.stage.iloc[j]}) has a mean depth of {depth[j]:.0f} reads per locus against a median of {med:.0f}; its intervals are wider.")

    # mock pools ---------------------------------------------------------------
    mock = None
    mids = [j for j, p in enumerate(ids) if pools.kind[p] == "mock"]
    if mocks is not None and mids:
        mt = mocks.set_index("pool_id")
        mt.columns = [str(c).strip() for c in mt.columns]
        unk = [f for f in fam if f not in mt.columns]
        mids = [j for j in mids if ids[j] in mt.index]
        if unk:
            warn("families missing from the Mocks sheet, mock pools not scored: " + ", ".join(unk))
        elif mids:
            true = mt.loc[[ids[j] for j in mids], fam].astype(float).fillna(0).values
            true = true / true.sum(1, keepdims=True)
            est = W[mids]
            mock = dict(ids=[ids[j] for j in mids], true=true, est=est, lo=lo[mids], hi=hi[mids], all=score(est, true),
                        each=[score(est[i:i + 1], true[i:i + 1]) for i in range(len(mids))],
                        cover=float(((true >= lo[mids] - 1e-9) & (true <= hi[mids] + 1e-9)).mean()))
            m = mock["all"]
            if m["rmse"] > CRIT_RMSE or m["max"] > CRIT_MAX or m["absent"] >= CRIT_ABSENT:
                warn("the mock pools do NOT meet the acceptance limits; the results should not be reported until the cause is found.")
            flat = Mixture(Q, M, dvar[:, pix], np.zeros(nl), se)
            mock["nobias"] = score(np.array([flat.fit(R[:, j], A[:, j])[0] for j in mids]), true)
            # the same mock pools cut down to the depth of the shallowest trial pool
            j0 = min(trial, key=lambda j: depth[j]) if trial else None
            if j0 is not None and depth[j0] < med / 3:
                reps = []
                for _ in range(50):
                    e = []
                    for j in mids:
                        x = min(1, depth[j0] / depth[j])
                        e.append(mix.fit(rng.binomial(R[:, j].astype(int), x).astype(float),
                                         rng.binomial(A[:, j].astype(int), x).astype(float))[0])
                    reps.append(score(np.array(e), true))
                mock["thin"] = dict(pool=ids[j0], depth=depth[j0], n=len(reps), **{k: float(np.mean([r[k] for r in reps])) for k in ("rmse", "max", "absent")},
                                    ok=sum(r["rmse"] <= CRIT_RMSE and r["max"] <= CRIT_MAX and not r["absent"] >= CRIT_ABSENT for r in reps))
                t = mock["thin"]
                if t["ok"] < 0.9 * t["n"]:
                    warn(f"At the depth of {t['pool']} the mock pools met the acceptance limits in only {t['ok']} of {t['n']} trials (average RMSE {t['rmse']:.2f}). "
                         "Shares from that pool should not be quoted as having the accepted accuracy.")

    ped = pedigree_check(dos, samples, crosses.reset_index(drop=True), fits, R, A, theta, mix)

    # survival -----------------------------------------------------------------
    surv = tanks = None
    st = [j for j, p in enumerate(ids) if pools.kind[p] == "stock"]
    tk = pools[pools.kind == "tank"]
    if not st:
        warn("no common-stock pool (tank 'stock'); survival was not calculated.")
    elif not len(tk):
        warn("no tank pools; survival was not calculated.")
    else:
        s0, b0 = W[st].mean(0), BT[st].mean(0)
        rows, per = [], {}
        for p in tk.index:
            j, s = ids.index(p), tk.loc[p]
            if not (s.live_count > 0 and s.stocked_day1 > 0):
                warn(f"{p}: live count or number stocked is missing; left out of survival.")
                continue
            x = s.live_count / s.stocked_day1
            with np.errstate(divide="ignore", invalid="ignore"):
                est = np.where(s0 > 0, W[j] / s0, np.nan) * x
                bt = np.where(b0 > 0, BT[j] / b0, np.nan) * x
            per[p] = (s.salinity_ppt, s.day, est, bt)
            l, h = np.nanpercentile(bt, [2.5, 97.5], axis=0)
            for k in range(K):
                rows.append((s.tank, s.salinity_ppt, s.day, p, fam[k], s0[k], W[j, k], s.stocked_day1, s.live_count, est[k], l[k], h[k]))
        tanks = pd.DataFrame(rows, columns=["tank", "salinity_ppt", "day", "pool", "family", "day1_share", "share", "stocked", "live_count", "survival", "low95", "high95"])
        last = tanks.day.max()
        # real tank-to-tank spread of log survival beyond measurement error:
        # DerSimonian-Laird estimate pooled over families and salinities, each
        # tank weighted by the precision of its share
        sal = sorted({per[p][0] for p in per if per[p][1] == last})
        grp = {z: [p for p in per if per[p][0] == z and per[p][1] == last] for z in sal}
        num = den = 0.0
        for z, ps in grp.items():
            if len(ps) < 2:
                warn(f"only one tank at {z:g} ppt on day {last:g}; no between-tank variation.")
                continue
            js = [ids.index(p) for p in ps]
            for k in range(K):
                if W[js, k].min() < 0.02:                # logs are unstable near zero
                    continue
                x = np.log(W[js, k] * [tk.live_count[p] / tk.stocked_day1[p] for p in ps])
                wt = 1 / np.maximum((BT[js, :, k].std(1) / W[js, k]) ** 2, 1e-6)
                num += (wt * (x - (wt * x).sum() / wt.sum()) ** 2).sum() - (len(ps) - 1)
                den += wt.sum() - (wt ** 2).sum() / wt.sum()
        s_tank = np.sqrt(max(0.0, num / den)) if den else 0.0
        surv = {}
        for z, ps in grp.items():
            e = np.array([per[p][2] for p in ps])
            bt = np.array([per[p][3] for p in ps])
            dev = rng.normal(0, s_tank, bt.shape)
            bm = (bt * np.exp(dev - s_tank ** 2 / 2)).mean(0)
            rk = (-np.nan_to_num(bm)).argsort(1).argsort(1)
            l, h = np.nanpercentile(bm, [2.5, 97.5], axis=0)
            d = pd.DataFrame({"family": fam, "dam": crosses.dam.values, "sire": crosses.sire.values, "day1_share": s0, "mean": e.mean(0),
                              "sd": e.std(0, ddof=1) if len(ps) > 1 else np.nan, "low95": l, "high95": h,
                              "p_top": (rk < args.select).mean(0)})
            for i, p in enumerate(ps):
                d["tank " + str(tk.tank[p])] = e[i]
            d["rank"] = d["mean"].rank(ascending=False, method="first").astype(int)
            d = d.sort_values("rank").reset_index(drop=True)
            x = dict(table=d, boot=bm, tanks=[str(tk.tank[p]) for p in ps], total=float(np.mean([tk.live_count[p] / tk.stocked_day1[p] for p in ps])))
            if K > args.select:
                f4, f5 = (fam.index(d.family[args.select - 1 + i]) for i in (0, 1))
                r45 = bm[:, f4] / np.maximum(bm[:, f5], 1e-12)
                top = [fam.index(f) for f in d.family[:args.select]]
                rest = [i for i in range(K) if i not in top]
                x.update(f4=fam[f4], f5=fam[f5], ratio=float(e.mean(0)[f4] / e.mean(0)[f5]), ratio_ci=np.percentile(r45, [2.5, 97.5]),
                         same_set=float((np.nanmin(bm[:, top], 1) > np.nanmax(bm[:, rest], 1)).mean()),
                         every_tank=[bool(t[top].min() > t[rest].max()) for t in e])
            thin = [i for i, p in enumerate(ps) if ids.index(p) in shallow]
            if thin and len(thin) < len(ps):
                e2 = np.delete(e, thin, 0).mean(0)
                o = np.argsort(-np.nan_to_num(e2))
                x["without"] = dict(tanks=[str(tk.tank[ps[i]]) for i in thin], top=[fam[i] for i in o[:args.select]], val=e2[o[:args.select]],
                                    next=fam[o[args.select]] if K > args.select else None, nval=e2[o[args.select]] if K > args.select else np.nan,
                                    same=set(o[:args.select]) == {fam.index(f) for f in d.family[:args.select]})
            surv[z] = x
        surv = dict(by=surv, last=last, s_tank=s_tank)
        for k in range(K):
            if s0[k] < 0.03:
                warn(f"{fam[k]} made up only {100 * s0[k]:.1f}% of the day 1 stock; its survival is a ratio of two small numbers and is uncertain.")

    # genotype changes ---------------------------------------------------------
    gmap = {"0/0": 0, "0/1": 1, "1/0": 1, "1/1": 2}
    ch = []
    for i in range(nl):
        for s in parents:
            j = ix[s]
            g = gmap.get(gts[i, j])
            if g is None or abs(g - dos[i, j]) > 0.1:
                ch.append((tab.locus[i], s, gts[i, j], gqs[i, j], int(rd[i, j]), int(ad[i, j]), dos[i, j]))
    ch = pd.DataFrame(ch, columns=["locus", "parent", "VCF call", "GQ", "ref reads", "alt reads", "dosage used"])
    loc = tab.copy()
    loc["heterozygous broodstock"] = nhet.round(1)
    loc["alt fraction in heterozygotes"] = expit(theta)
    loc["s.e."] = expit(theta) * (1 - expit(theta)) * se
    return dict(fam=fam, ids=ids, pools=pools, W=W, lo=np.minimum(lo, W), hi=np.maximum(hi, W), long=long, qc=qc, mock=mock, surv=surv, tanks=tanks,
                ped=ped, changes=ch, loci=loc, tau=tau, rho_b=rho_b, args=args, n_loci=nl, theta=theta, B=B, BT=BT)


# -------------------------------------------------------------------- workbook
HEAD = PatternFill("solid", fgColor="1F4E5F")
PALE = PatternFill("solid", fgColor="E3EFF2")
GOOD = PatternFill("solid", fgColor="D9EAD3")
BAD = PatternFill("solid", fgColor="F4CCCC")
LINE = Border(bottom=Side(style="thin", color="C9D3D6"))
FONT = "Calibri"


class Sheet:
    def __init__(self, wb, name, title, sub, widths):
        self.ws = wb.create_sheet(name)
        self.ws.sheet_view.showGridLines = False
        self.r = 1
        for i, w in enumerate(widths, 1):
            self.ws.column_dimensions[get_column_letter(i)].width = w
        self.span = len(widths)
        self.text(title, size=14, bold=True)
        if sub:
            self.text(sub, color="555555", lines=self._lines(sub))
        self.r += 1
        ps = self.ws.page_setup
        ps.orientation, ps.fitToWidth, ps.fitToHeight = "landscape", 1, 0
        self.ws.sheet_properties.pageSetUpPr.fitToPage = True

    def _lines(self, s):
        w = sum(self.ws.column_dimensions[get_column_letter(i)].width for i in range(1, self.span + 1))
        return max(1, int(np.ceil(len(s) * 1.08 / w)))

    def text(self, s, size=11, bold=False, color="000000", lines=None, fill=None):
        c = self.ws.cell(self.r, 1, s)
        c.font = Font(name=FONT, size=size, bold=bold, color=color)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if fill:
            c.fill = fill
        self.ws.merge_cells(start_row=self.r, start_column=1, end_row=self.r, end_column=self.span)
        self.ws.row_dimensions[self.r].height = (lines or self._lines(s)) * (size + 4.5)
        self.r += 1

    def table(self, cols, rows, fmts, fills=None, bold_first=True, height=None):
        top = self.r
        for j, h in enumerate(cols, 1):
            c = self.ws.cell(self.r, j, h)
            c.font = Font(name=FONT, bold=True, color="FFFFFF")
            c.fill = HEAD
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if fmts[j - 1] in (None, "@") else "right", indent=int(j > 1 and fmts[j - 1] in (None, "@")))
        if height:
            self.ws.row_dimensions[self.r].height = height
        for i, row in enumerate(rows):
            self.r += 1
            for j, v in enumerate(row, 1):
                if isinstance(v, (float, np.floating)):
                    v = None if not np.isfinite(v) else float(v) + 0.0
                elif isinstance(v, np.integer):
                    v = int(v)
                elif isinstance(v, (bool, np.bool_)):
                    v = "yes" if v else "no"
                c = self.ws.cell(self.r, j, v)
                c.font = Font(name=FONT, bold=bold_first and j == 1)
                c.border = LINE
                f = fmts[j - 1]
                if f and f != "@":
                    c.number_format = f
                c.alignment = Alignment(horizontal="left" if f in (None, "@") else "right", vertical="top", wrap_text=f == "@", indent=int(j > 1 and f in (None, "@")))
                if fills and fills(i, j - 1) is not None:
                    c.fill = fills(i, j - 1)
        self.r += 2
        return top


def label(pools, p):
    s = pools.loc[p]
    if s.kind == "mock":
        return "mock"
    if s.kind == "stock":
        return f"{s.tank}, {s.stage}"
    return f"{s.tank}, {s.salinity_ppt:g} ppt, {s.stage}"


def without_text(x):
    w = x["without"]
    t = (f"Leaving out tank {', '.join(w['tanks'])} (shallow pool), the top {len(w['top'])} are " + ("the same families" if w["same"] else "DIFFERENT") + ": "
         + ", ".join(f"{f} {100 * v:.2f}%" for f, v in zip(w["top"], w["val"])))
    return t + (f"; the next is {w['next']}, {100 * w['nval']:.2f}%." if w["next"] else ".")


def write_workbook(D, path):
    wb = Workbook()
    wb.properties.creator = ""
    wb.remove(wb.active)
    fam, K, pools, ids, a = D["fam"], len(D["fam"]), D["pools"], D["ids"], D["args"]
    P1, P2 = "0.0", "0.00"
    n_sel = a.select

    # Summary
    s = Sheet(wb, "Summary", a.title or "Family shares and survival from pooled DNA",
              "Sources: " + ", ".join(os.path.basename(x) for x in (a.vcf, a.counts, a.samples)), [24, 18, 18, 18, 18, 18, 18, 18])
    sv, mk = D["surv"], D["mock"]
    if sv:
        low = min(sv["by"])
        x = sv["by"][low]
        d = x["table"]
        s.text(f"The {n_sel} families with the highest survival to day {sv['last']:g} at {low:g} ppt", bold=True, size=12)
        oth = [z for z in sv["by"] if z != low]
        o = {z: sv["by"][z]["table"].set_index("family") for z in oth}
        s.table(["Family", "Dam", "Sire", "Mean survival %", "SD between tanks", "95% low", "95% high"] + [f"Mean survival % at {z:g} ppt" for z in oth][:1],
                [[r.family, r.dam, r.sire, 100 * r["mean"], 100 * r.sd, 100 * r.low95, 100 * r.high95] + [100 * o[z]["mean"][r.family] for z in oth][:1]
                 for _, r in d.head(n_sel).iterrows()], [None, None, None, P2, P2, P2, P2] + [P2] * min(1, len(oth)), height=32)
        if "ratio" in x:
            s.r -= 1
            et = x["every_tank"]
            s.text(f"Separation: {x['f4']}, the lowest of the {n_sel}, survived {x['ratio']:.1f} times as well as {x['f5']}, the next family "
                   f"(95% interval {x['ratio_ci'][0]:.1f} to {x['ratio_ci'][1]:.1f}). These {n_sel} led every other family in {sum(et)} of {len(et)} tanks, "
                   f"and were the top {n_sel} in {100 * x['same_set']:.1f}% of resampled results.")
            if "without" in x:
                s.text(without_text(x))
            s.r += 1
    if mk:
        s.text("Acceptance on the mock pools (trial plan, section 7)", bold=True, size=12)
        acc = [("Root mean square error, points", mk["all"]["rmse"], CRIT_RMSE, mk["all"]["rmse"] <= CRIT_RMSE, "no more than"),
               ("Largest error for one family, points", mk["all"]["max"], CRIT_MAX, mk["all"]["max"] <= CRIT_MAX, "no more than")]
        if np.isfinite(mk["all"]["absent"]):
            acc.append(("Highest estimate for an absent family, %", mk["all"]["absent"], CRIT_ABSENT, mk["all"]["absent"] < CRIT_ABSENT, "less than"))
        s.ws.column_dimensions["A"].width = 38
        s.table(["Criterion", "Result", "Limit", "Met"], [[c, v, f"{w} {l:g}", "yes" if ok else "NO"] for c, v, l, ok, w in acc], [None, P2, None, None],
                fills=lambda i, j: (GOOD if acc[i][3] else BAD) if j == 3 else None)
    if WARNINGS:
        s.text("Points to note", bold=True, size=12)
        for w in WARNINGS:
            s.text("•  " + w)
        s.r += 1
    s.text("Sheets", bold=True, size=12)
    for n, t in [("Family shares", "share of each family in every pool, with 95% limits"), ("Shares, list", "the same, one row per pool and family, with limits for the whole tank"),
                 ("Mock pools", "true and estimated shares, errors and acceptance"), ("Survival", "family survival at each salinity: tank mean, spread and rank"),
                 ("Survival by tank", "the working: shares, counts and survival in each tank and stage"), ("Checks", "depth and fit of each pool, parentage check, genotypes changed"),
                 ("Loci", "allele bias estimated at each locus")]:
        if (n != "Mock pools" or mk) and (not n.startswith("Survival") or sv):
            s.text(f"{n}: {t}")

    # Family shares
    s = Sheet(wb, "Family shares", "Share of each family in each pool, percent of DNA",
              "95% limits cover read sampling, PCR noise, allele bias and genotype doubt. They describe the pool as sequenced; limits for the whole tank, "
              "which add the chance of which animals were sampled, are on 'Shares, list'.", [13, 25] + [8] * K + [9])
    for nm, X in (("Estimate", D["W"]), ("Lower 95% limit", D["lo"]), ("Upper 95% limit", D["hi"])):
        s.text(nm, bold=True, size=12)
        est = nm == "Estimate"
        s.table(["Pool", "Sample"] + fam + (["Total"] if est else []), [[p, label(pools, p)] + list(100 * X[j]) + ([100 * X[j].sum()] if est else []) for j, p in enumerate(ids)],
                [None, None] + [P1] * (K + est))
    s.ws.freeze_panes = "C4"

    # long list
    s = Sheet(wb, "Shares, list", "Share of each family in each pool, percent: one row per pool and family",
              "Tank limits add the sampling of animals into the pool (for example 480 spat) to the pool limits.", [13, 9, 12, 10, 9, 10, 12, 12, 12, 12])
    L = D["long"]
    top = s.table(["Pool", "Tank", "Salinity, ppt", "Stage", "Family", "Share", "Pool, 95% low", "Pool, 95% high", "Tank, 95% low", "Tank, 95% high"],
                  [[r.pool, r.tank, r.salinity_ppt, r.stage, r.family] + [100 * v for v in (r.share, r.low95, r.high95, r.tank_low95, r.tank_high95)] for r in L.itertuples()],
                  [None, None, "0", None, None] + [P2] * 5, height=32)
    s.ws.freeze_panes = s.ws.cell(top + 1, 1)
    s.ws.auto_filter.ref = f"A{top}:J{top + len(L)}"
    s.ws.print_title_rows = f"{top}:{top}"

    # Mock pools
    if mk:
        s = Sheet(wb, "Mock pools", "Recovery of the mock pools", "Known shares were not used in any fitting step, so all mock pools are an independent test. "
                  "Errors are estimate minus known share, in percentage points.", [40] + [9] * K + [10, 10, 12])
        each = mk["each"]
        s.text("Acceptance", bold=True, size=12)
        hdr = ["Test", "RMSE", "Largest error", "Absent family", "All met"]
        ok = lambda z: z["rmse"] <= CRIT_RMSE and z["max"] <= CRIT_MAX and not z["absent"] >= CRIT_ABSENT
        rows = [["Limit (trial plan, section 7)", CRIT_RMSE, CRIT_MAX, CRIT_ABSENT, None], ["Method, all mock pools", mk["all"]["rmse"], mk["all"]["max"], mk["all"]["absent"], "yes" if ok(mk["all"]) else "NO"],
                ["For comparison: no bias correction", mk["nobias"]["rmse"], mk["nobias"]["max"], mk["nobias"]["absent"], "yes" if ok(mk["nobias"]) else "NO"]]
        if "thin" in mk:
            t = mk["thin"]
            rows.append([f"Mock pools cut to the depth of {t['pool']}*", t["rmse"], t["max"], t["absent"], f"{t['ok']} of {t['n']}"])
        s.table(hdr, rows, [None, P2, P2, P2, "0"], height=32, fills=lambda i, j: (GOOD if rows[i][4] == "yes" else BAD if rows[i][4] == "NO" else None) if j == 4 else None)
        if "thin" in mk:
            s.r -= 1
            s.text(f"* Reads removed at random to {mk['thin']['depth']:.0f} per locus, {mk['thin']['n']} times; figures are averages. 'All met' is the number of repeats that met all limits.")
            s.r += 1

… (the rest is in the original file)
```

## LS26\_methods\_note.docx

[Open the file](output/LS26_methods_note.docx) · Word document, 119 KB

Fort George Shellfish Genetics, LLC. Work order FG-2026-014. Client: Salt Run Shellfish Hatchery. June 2026.

#### Families to retain

**Salt Run should retain F08, F05, F10 and F02.** They had the highest survival from day 1 to day 45 at 12 ppt, and they led every other family in all three tanks.

| **Family** | **Dam × sire** | **Survival at 12 ppt** | **95% interval** | **SD of three tanks** | **Survival at 25 ppt** |
|------------|----------------|------------------------|------------------|-----------------------|------------------------|
| **F08**    | D08 × S04      | 3.5%                   | 2.5 to 5.2%      | 0.9                   | 6.1%                   |
| **F05**    | D05 × S03      | 2.7%                   | 2.1 to 3.4%      | 0.2                   | 7.8%                   |
| **F10**    | D10 × S05      | 2.5%                   | 1.9 to 3.2%      | 0.4                   | 6.2%                   |
| **F02**    | D02 × S01      | 2.5%                   | 1.8 to 3.2%      | 0.8                   | 7.3%                   |

The gap below the fourth place is clear: F02 survived 2.1 times as well as F04, the fifth family (95% interval 1.3 to 3.7), and the same four came first in 97% of resampled results. The order among the four is not settled, since their intervals overlap. The four share no parents. F07 was the best family at 25 ppt (10.6%) and the lowest at 12 ppt (0.5%), so performance at normal salinity is no guide here. Average survival over all families was 1.3% at 12 ppt and 6.6% at 25 ppt.

#### How the method works

**1. Allele bias.** PCR and sequencing favor one allele at many loci. A heterozygous parent carries one copy of each allele, so its reads should split evenly; any departure measures the bias. We estimate it at each of the 288 loci from the broodstock read depths. The alternate allele gave between 23% and 78% of reads in heterozygotes, so the correction is essential.

**2. Parental genotypes.** Each genotype is checked again from its read depths with the bias allowed for. Three calls changed, two of them in dam D09, which was sequenced lightly. Missing genotypes are treated as uncertain, not discarded.

**3. Shares.** Each family’s expected allele frequency follows from its two parents. The frequency in a pool is the average of these, weighted by family share. We find the shares that best fit all loci together, with none below zero and a total of 100%.

**4. Intervals and survival.** The fit is repeated 2,000 times on resampled loci to give 95% intervals. Survival follows the formula in the trial plan, with the day 1 share taken as the mean of the two stock extractions. Its intervals also cover which animals were sampled and the variation between tanks.

#### Performance on the mock pools

The method meets all three terms of acceptance. The known shares were not used in fitting, so all six mock pools are a fair test.

| **Measure (percentage points)**           | **Limit**   | **This method**  | **Without bias correction** |
|-------------------------------------------|-------------|------------------|-----------------------------|
| **Root mean square error**                | 1.5 or less | 0.97             | 3.34                        |
| **Largest error, any family**             | 4 or less   | 2.7 (F03 in MK2) | 7.1                         |
| **Highest estimate for an absent family** | below 2%    | 0.15%            | 4.8%                        |

The 95% intervals contained the known share in 94% of cases. Other versions of the fitting step tried during development gave errors of 0.94 to 1.00, so the result does not hang on that choice. In 25 simulated trials with 14 families and other crosses, the error was 0.9 points and 95% of intervals held the true share.

(picture)

*Left: all 72 family shares in the mock pools; the line marks perfect recovery. Right: bars are tank means, lines are 95% intervals, and circles are tanks L1, L2 and L3 from left to right.*

#### Limits

- **Tank L1, day 45 (pool P12) is below the accepted standard.** It had 86 reads per locus against about 700 elsewhere. Mock pools cut to that depth averaged an error of 1.67 points and met the terms in only 2 of 50 trials. Its intervals are about twice as wide. The survival means include L1, as the trial plan requires. Without it, the same four families lead, and the fourth (F10, 2.2%) is still twice the fifth (F04, 1.0%).

- **Small shares are uncertain.** At normal depth an interval is typically ±2 points, so a family at 1% to 2% often cannot be told from one that is absent. F09 was about 2% of the day 1 stock. Its survival at 12 ppt (0.7%) has an interval of 0.1% to 2.3%, so it is the one family whose exclusion is less than firm.

- **Related families are harder to separate.** F11 and F12 share a sire and their dams are full sisters, so an error in one is largely offset in the other. Neither is near the top four.

- **Shares are of DNA, not of animals.** Larger larvae count for more on days 1 and 14. The equal tissue punches avoid this on day 45. The mock pools were mixed from extracted DNA and so do not test the extraction step.

- **Parental alleles are assumed to pass on equally.** Early deaths linked to particular genes could disturb this at some loci. The day 45 pools fitted nearly as well as the mock pools, with no sign of a serious effect.

- **The trial is one spawn, with one pair of parents per family and three tanks per salinity.** It ranks these families to day 45. It does not show how well the trait will be inherited, or performance at later ages.

## LS26\_results.xlsx

[Open the file](output/LS26_results.xlsx) · Excel workbook, 89 KB

**Sheet: Summary**

| LS-26: family shares and survival |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sources: FG26\_broodstock\_panel\_v2.vcf, LS26\_pool\_allele\_counts.csv, LS26\_sample\_sheet.xlsx |   |   |   |   |   |   |   |
| The 4 families with the highest survival to day 45 at 12 ppt |   |   |   |   |   |   |   |
| Family | Dam | Sire | Mean survival % | SD between tanks | 95% low | 95% high | Mean survival % at 25 ppt |
| F08 | FG26-D08 | FG26-S04 | 3.5382 | 0.8986 | 2.5069 | 5.2236 | 6.1337 |
| F05 | FG26-D05 | FG26-S03 | 2.6532 | 0.2353 | 2.0523 | 3.4081 | 7.7556 |
| F10 | FG26-D10 | FG26-S05 | 2.4956 | 0.4344 | 1.9197 | 3.2459 | 6.207 |
| F02 | FG26-D02 | FG26-S01 | 2.456 | 0.8212 | 1.842 | 3.2369 | 7.2712 |
| Separation: F02, the lowest of the 4, survived 2.1 times as well as F04, the next family (95% interval 1.3 to 3.7). These 4 led every other family in 3 of 3 tanks, and were the top 4 in 96.9% of resampled results. |   |   |   |   |   |   |   |
| Leaving out tank L1 (shallow pool), the top 4 are the same families: F08 3.68%, F02 2.56%, F05 2.52%, F10 2.24%; the next is F04, 1.01%. |   |   |   |   |   |   |   |
| Acceptance on the mock pools (trial plan, section 7) |   |   |   |   |   |   |   |
| Criterion | Result | Limit | Met |   |   |   |   |
| Root mean square error, points | 0.9737 | no more than 1.5 | yes |   |   |   |   |
| Largest error for one family, points | 2.7089 | no more than 4 | yes |   |   |   |   |
| Highest estimate for an absent family, % | 0.1475 | less than 2 | yes |   |   |   |   |
| Points to note |   |   |   |   |   |   |   |
| •  LS26-P12 (L1, day 45) has a mean depth of 86 reads per locus against a median of 717; its intervals are wider. |   |   |   |   |   |   |   |
| •  At the depth of LS26-P12 the mock pools met the acceptance limits in only 2 of 50 trials (average RMSE 1.67). Shares from that pool should not be quoted as having the accepted accuracy. |   |   |   |   |   |   |   |
| •  F09 made up only 2.1% of the day 1 stock; its survival is a ratio of two small numbers and is uncertain. |   |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |   |
| Family shares: share of each family in every pool, with 95% limits |   |   |   |   |   |   |   |
| Shares, list: the same, one row per pool and family, with limits for the whole tank |   |   |   |   |   |   |   |
| Mock pools: true and estimated shares, errors and acceptance |   |   |   |   |   |   |   |
| Survival: family survival at each salinity: tank mean, spread and rank |   |   |   |   |   |   |   |
| Survival by tank: the working: shares, counts and survival in each tank and stage |   |   |   |   |   |   |   |
| Checks: depth and fit of each pool, parentage check, genotypes changed |   |   |   |   |   |   |   |
| Loci: allele bias estimated at each locus |   |   |   |   |   |   |   |

**Sheet: Family shares**

| Share of each family in each pool, percent of DNA |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 95% limits cover read sampling, PCR noise, allele bias and genotype doubt. They describe the pool as sequenced; limits for the whole tank, which add the chance of which animals were sampled, are on 'Shares, list'. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Estimate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | Sample | F01 | F02 | F03 | F04 | F05 | F06 | F07 | F08 | F09 | F10 | F11 | F12 | Total |
| LS26-P01 | stock, day 1 | 8.7571 | 7.2106 | 11.5987 | 5.8866 | 8.2953 | 13.1117 | 10.8101 | 5.4812 | 1.5332 | 8.2625 | 11.9907 | 7.0623 | 100 |
| LS26-P02 | stock, day 1 | 9.3854 | 7.5586 | 11.3725 | 6.9923 | 8.2428 | 12.1821 | 10.2662 | 3.8863 | 2.7101 | 9.2073 | 9.0745 | 9.1218 | 100 |
| LS26-P03 | C1, 25 ppt, day 14 | 9.1999 | 7.7056 | 12.6374 | 4.8278 | 8.4679 | 11.1722 | 13.405 | 3.8043 | 0.8463 | 8.9041 | 12.7769 | 6.2527 | 100 |
| LS26-P04 | C2, 25 ppt, day 14 | 10.7188 | 8.3815 | 11.1781 | 5.286 | 8.3776 | 8.9368 | 11.5933 | 6.0791 | 0.6795 | 9.1946 | 12.8897 | 6.6849 | 100 |
| LS26-P05 | C3, 25 ppt, day 14 | 7.9699 | 7.7244 | 12.3972 | 6.665 | 9.8661 | 10.8493 | 12.7991 | 5.6391 | 0 | 8.7364 | 11.8308 | 5.5226 | 100 |
| LS26-P06 | L1, 12 ppt, day 14 | 4.8924 | 10.1448 | 8.7614 | 6.4629 | 14.4604 | 9.3847 | 7.1597 | 7.6267 | 2.7509 | 12.1092 | 11.7189 | 4.5279 | 100 |
| LS26-P07 | L2, 12 ppt, day 14 | 8.0838 | 8.1432 | 9.4756 | 5.3583 | 13.6643 | 10.2169 | 7.3348 | 10.2216 | 0.8262 | 11.0185 | 10.9387 | 4.7181 | 100 |
| LS26-P08 | L3, 12 ppt, day 14 | 6.0881 | 9.7831 | 9.9518 | 5.3007 | 14.3863 | 9.0812 | 6.7249 | 6.6153 | 1.8865 | 11.115 | 13.1213 | 5.9457 | 100 |
| LS26-P09 | C1, 25 ppt, day 45 | 8.1576 | 7.3857 | 13.667 | 3.5697 | 8.3945 | 9.579 | 19.8266 | 3.6186 | 0.1538 | 5.5949 | 12.6764 | 7.3761 | 100 |
| LS26-P10 | C2, 25 ppt, day 45 | 10.4229 | 9.2769 | 10.6667 | 3.2141 | 9.5053 | 8.6035 | 16.1702 | 5.1501 | 1.2065 | 7.3761 | 12.5408 | 5.8669 | 100 |
| LS26-P11 | C3, 25 ppt, day 45 | 7.5604 | 7.7664 | 11.8092 | 2.9301 | 11.6297 | 5.9206 | 14.9898 | 4.3159 | 1.6414 | 12.333 | 11.0346 | 8.0688 | 100 |
| LS26-P12 | L1, 12 ppt, day 45 | 4.6916 | 12.2462 | 2.9074 | 7.2821 | 17.7839 | 3.6418 | 4.3011 | 11.2146 | 1.4069 | 19.2491 | 13.0385 | 2.2369 | 100 |
| LS26-P13 | L2, 12 ppt, day 45 | 4.8933 | 10.8373 | 6.8998 | 4.1824 | 17.4355 | 4.7179 | 2.6109 | 17.8099 | 1.8398 | 16.5105 | 6.5778 | 5.6848 | 100 |
| LS26-P14 | L3, 12 ppt, day 45 | 6.7037 | 18.7201 | 7.1988 | 6.0667 | 15.6961 | 6.7163 | 4.5412 | 9.9484 | 0.369 | 14.7085 | 7.5248 | 1.8064 | 100 |
| LS26-MK1 | mock | 8.2544 | 9.2874 | 10.0113 | 6.6155 | 8.5964 | 8.3197 | 8.1201 | 9.7744 | 6.9049 | 8.1811 | 8.7257 | 7.209 | 100 |
| LS26-MK2 | mock | 19.6874 | 2.2764 | 12.2911 | 6.7384 | 12.4289 | 1.7007 | 12.5524 | 8.9951 | 1.0679 | 9.1809 | 7.9493 | 5.1313 | 100 |
| LS26-MK3 | mock | 0 | 15.9654 | 9.3561 | 0.1475 | 16.2887 | 8.9721 | 20.4373 | 0.0335 | 7.6209 | 5.8632 | 11.6474 | 3.668 | 100 |
| LS26-MK4 | mock | 0.4753 | 12.8576 | 12.2787 | 12.9917 | 1.4586 | 10.7544 | 12.4345 | 9.9745 | 13.1003 | 1.1289 | 10.0298 | 2.5157 | 100 |
| LS26-MK5 | mock | 3.1694 | 2.8134 | 3.9111 | 3.6266 | 3.835 | 2.3117 | 2.8899 | 29.9303 | 2.6377 | 39.4828 | 2.2391 | 3.153 | 100 |
| LS26-MK6 | mock | 6.055 | 5.416 | 3.977 | 5.7574 | 13.761 | 4.6025 | 4.5737 | 4.5475 | 4.4158 | 5.4727 | 35.6088 | 5.8126 | 100 |
| Lower 95% limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | Sample | F01 | F02 | F03 | F04 | F05 | F06 | F07 | F08 | F09 | F10 | F11 | F12 |   |
| LS26-P01 | stock, day 1 | 7.2209 | 5.7641 | 9.9091 | 3.9556 | 6.6947 | 11.6449 | 8.9801 | 3.8558 | 0 | 6.9484 | 9.8094 | 5.1729 |   |
| LS26-P02 | stock, day 1 | 7.7045 | 5.7071 | 9.6571 | 5.0195 | 6.1547 | 10.257 | 7.8994 | 2.0997 | 0.7127 | 7.6601 | 6.8211 | 6.8947 |   |
| LS26-P03 | C1, 25 ppt, day 14 | 7.5098 | 6.1045 | 10.6966 | 2.5907 | 6.6928 | 9.4364 | 11.3421 | 2.1722 | 0 | 7.2881 | 10.1388 | 3.6398 |   |
| LS26-P04 | C2, 25 ppt, day 14 | 8.8381 | 6.6149 | 8.9558 | 2.9909 | 6.5255 | 7.2286 | 9.5789 | 4.2137 | 0 | 7.5585 | 10.3573 | 4.2421 |   |
| LS26-P05 | C3, 25 ppt, day 14 | 6.1721 | 5.941 | 10.564 | 4.3563 | 7.8101 | 9.1833 | 10.6015 | 3.6007 | 0 | 7.1227 | 9.4577 | 3.1664 |   |
| LS26-P06 | L1, 12 ppt, day 14 | 3.1422 | 8.5138 | 6.667 | 4.1612 | 12.6583 | 7.4773 | 5.0259 | 5.9415 | 0.8608 | 10.5864 | 9.0643 | 1.9657 |   |
| LS26-P07 | L2, 12 ppt, day 14 | 6.2196 | 6.3593 | 7.4171 | 3.1807 | 11.8076 | 8.1996 | 5.0234 | 8.3322 | 0 | 9.4044 | 8.1979 | 2.164 |   |
| LS26-P08 | L3, 12 ppt, day 14 | 4.3552 | 8.1949 | 8.4191 | 3.2801 | 12.6782 | 7.3858 | 4.8989 | 4.9678 | 0.1208 | 9.7486 | 11.2759 | 3.8928 |   |
| LS26-P09 | C1, 25 ppt, day 45 | 6.4625 | 5.3453 | 11.7281 | 1.3365 | 6.4807 | 7.6421 | 17.6084 | 1.7585 | 0 | 4.1715 | 10.1854 | 5.0799 |   |
| LS26-P10 | C2, 25 ppt, day 45 | 8.8818 | 7.5663 | 8.8064 | 0.9281 | 7.6957 | 6.992 | 14.1359 | 3.4142 | 0 | 5.8416 | 10.2257 | 3.6802 |   |
| LS26-P11 | C3, 25 ppt, day 45 | 5.5748 | 5.8567 | 9.9538 | 0.8399 | 9.6141 | 3.8899 | 12.7466 | 2.371 | 0 | 10.6661 | 8.5403 | 5.5409 |   |
| LS26-P12 | L1, 12 ppt, day 45 | 1.5714 | 8.5842 | 0 | 3.3581 | 14.0056 | 0.1717 | 0.3626 | 7.8174 | 0 | 16.155 | 8.6513 | 0 |   |
| LS26-P13 | L2, 12 ppt, day 45 | 2.8524 | 8.6235 | 4.5982 | 1.6743 | 15.2742 | 2.6912 | 0.1147 | 15.9286 | 0 | 14.6265 | 3.7068 | 3.0163 |   |
| LS26-P14 | L3, 12 ppt, day 45 | 4.7761 | 16.7282 | 5.2102 | 3.9044 | 13.8163 | 5.1009 | 2.2485 | 7.7382 | 0 | 13.1271 | 5.0112 | 0 |   |
| LS26-MK1 | mock | 6.5506 | 7.6121 | 8.2775 | 4.6325 | 6.6572 | 6.7729 | 5.9963 | 8.0326 | 5.0908 | 6.6828 | 6.3597 | 4.8119 |   |
| LS26-MK2 | mock | 17.9773 | 0.7736 | 10.4417 | 4.7411 | 10.4758 | 0.0256 | 10.4526 | 7.2135 | 0 | 7.6966 | 5.7958 | 2.9419 |   |
| LS26-MK3 | mock | 0 | 14.3278 | 7.3712 | 0 | 14.7209 | 7.2018 | 18.4306 | 0 | 5.5798 | 4.2221 | 9.4755 | 1.3971 |   |
| LS26-MK4 | mock | 0 | 10.9557 | 10.4355 | 10.7209 | 0 | 9.1741 | 10.403 | 8.1044 | 11.0733 | 0 | 7.8298 | 0.2419 |   |
| LS26-MK5 | mock | 1.7459 | 1.2859 | 2.5859 | 2.2166 | 2.5439 | 0.925 | 1.3165 | 28.4244 | 0.9584 | 38.232 | 0.5944 | 1.408 |   |
| LS26-MK6 | mock | 4.4002 | 3.6302 | 1.9602 | 3.442 | 11.8262 | 3.1308 | 2.3886 | 2.66 | 2.4798 | 3.9236 | 33.2142 | 3.2978 |   |
| Upper 95% limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | Sample | F01 | F02 | F03 | F04 | F05 | F06 | F07 | F08 | F09 | F10 | F11 | F12 |   |
| LS26-P01 | stock, day 1 | 10.3556 | 8.8977 | 13.2027 | 7.6385 | 9.9128 | 14.4706 | 12.6835 | 7.0366 | 3.1591 | 9.6052 | 14.1358 | 8.928 |   |
| LS26-P02 | stock, day 1 | 11.0901 | 9.4812 | 13.179 | 9.0052 | 10.1823 | 13.9701 | 12.7718 | 5.5862 | 4.563 | 10.9009 | 11.3903 | 11.34 |   |
| LS26-P03 | C1, 25 ppt, day 14 | 10.8924 | 9.3574 | 14.7931 | 6.8273 | 10.0268 | 12.9297 | 15.453 | 5.4286 | 2.6651 | 10.5113 | 15.3285 | 8.7575 |   |
| LS26-P04 | C2, 25 ppt, day 14 | 12.524 | 10.1975 | 13.4447 | 7.3996 | 10.2111 | 10.715 | 13.4193 | 7.7995 | 2.2734 | 10.7989 | 15.3828 | 9.0884 |   |
| LS26-P05 | C3, 25 ppt, day 14 | 9.7721 | 9.6186 | 14.3866 | 8.8188 | 11.7538 | 12.5825 | 14.8589 | 7.2158 | 1.562 | 10.3376 | 14.085 | 7.925 |   |
| LS26-P06 | L1, 12 ppt, day 14 | 6.6168 | 11.853 | 10.8576 | 8.6255 | 16.227 | 11.2292 | 9.2121 | 9.2301 | 4.6146 | 13.6592 | 14.4167 | 7.1467 |   |
| LS26-P07 | L2, 12 ppt, day 14 | 9.7761 | 10.077 | 11.4756 | 7.4903 | 15.5572 | 12.124 | 9.5009 | 11.9652 | 2.8117 | 12.6889 | 13.5835 | 7.2995 |   |
| LS26-P08 | L3, 12 ppt, day 14 | 7.9552 | 11.3281 | 11.597 | 7.1502 | 16.1014 | 10.7137 | 8.7048 | 8.1061 | 3.4729 | 12.5148 | 15.2003 | 7.922 |   |
| LS26-P09 | C1, 25 ppt, day 45 | 10.0554 | 9.12 | 15.7344 | 5.6462 | 10.1947 | 11.3173 | 21.7781 | 5.1538 | 2.263 | 7.2128 | 14.821 | 9.5585 |   |
| LS26-P10 | C2, 25 ppt, day 45 | 12.0381 | 11.0708 | 12.6823 | 5.5309 | 11.2777 | 10.1878 | 18.1712 | 6.8844 | 2.9344 | 8.9208 | 14.9122 | 8.1382 |   |
| LS26-P11 | C3, 25 ppt, day 45 | 9.4733 | 9.5757 | 13.6641 | 5.1086 | 13.7441 | 7.8161 | 17.1956 | 6.0413 | 3.6028 | 14.0596 | 13.6251 | 10.5458 |   |
| LS26-P12 | L1, 12 ppt, day 45 | 7.9431 | 16.042 | 6.3159 | 11.0174 | 21.569 | 6.6558 | 8.0189 | 14.2607 | 5.0453 | 22.4047 | 16.8135 | 6.8736 |   |

… (8 more rows in the original file)

**Sheet: Shares, list**

| Share of each family in each pool, percent: one row per pool and family |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Tank limits add the sampling of animals into the pool (for example 480 spat) to the pool limits. |   |   |   |   |   |   |   |   |   |
| Pool | Tank | Salinity, ppt | Stage | Family | Share | Pool, 95% low | Pool, 95% high | Tank, 95% low | Tank, 95% high |
| LS26-P01 | stock |   | day 1 | F01 | 8.7571 | 7.2209 | 10.3556 | 7.0995 | 10.52 |
| LS26-P01 | stock |   | day 1 | F02 | 7.2106 | 5.7641 | 8.8977 | 5.62 | 8.9405 |
| LS26-P01 | stock |   | day 1 | F03 | 11.5987 | 9.9091 | 13.2027 | 9.6195 | 13.46 |
| LS26-P01 | stock |   | day 1 | F04 | 5.8866 | 3.9556 | 7.6385 | 3.9 | 7.72 |
| LS26-P01 | stock |   | day 1 | F05 | 8.2953 | 6.6947 | 9.9128 | 6.6395 | 10.1205 |
| LS26-P01 | stock |   | day 1 | F06 | 13.1117 | 11.6449 | 14.4706 | 11.439 | 14.86 |
| LS26-P01 | stock |   | day 1 | F07 | 10.8101 | 8.9801 | 12.6835 | 8.78 | 12.9 |
| LS26-P01 | stock |   | day 1 | F08 | 5.4812 | 3.8558 | 7.0366 | 3.759 | 7.1805 |
| LS26-P01 | stock |   | day 1 | F09 | 1.5332 | 0 | 3.1591 | 0 | 3.1805 |
| LS26-P01 | stock |   | day 1 | F10 | 8.2625 | 6.9484 | 9.6052 | 6.78 | 9.82 |
| LS26-P01 | stock |   | day 1 | F11 | 11.9907 | 9.8094 | 14.1358 | 9.759 | 14.28 |
| LS26-P01 | stock |   | day 1 | F12 | 7.0623 | 5.1729 | 8.928 | 5 | 9.2005 |
| LS26-P02 | stock |   | day 1 | F01 | 9.3854 | 7.7045 | 11.0901 | 7.52 | 11.32 |
| LS26-P02 | stock |   | day 1 | F02 | 7.5586 | 5.7071 | 9.4812 | 5.5595 | 9.68 |
| LS26-P02 | stock |   | day 1 | F03 | 11.3725 | 9.6571 | 13.179 | 9.38 | 13.4005 |
| LS26-P02 | stock |   | day 1 | F04 | 6.9923 | 5.0195 | 9.0052 | 4.9595 | 9.12 |
| LS26-P02 | stock |   | day 1 | F05 | 8.2428 | 6.1547 | 10.1823 | 6.02 | 10.3605 |
| LS26-P02 | stock |   | day 1 | F06 | 12.1821 | 10.257 | 13.9701 | 10.02 | 14.1605 |
| LS26-P02 | stock |   | day 1 | F07 | 10.2662 | 7.8994 | 12.7718 | 7.78 | 12.96 |
| LS26-P02 | stock |   | day 1 | F08 | 3.8863 | 2.0997 | 5.5862 | 1.9595 | 5.7005 |
| LS26-P02 | stock |   | day 1 | F09 | 2.7101 | 0.7127 | 4.563 | 0.68 | 4.6405 |
| LS26-P02 | stock |   | day 1 | F10 | 9.2073 | 7.6601 | 10.9009 | 7.46 | 11.0405 |
| LS26-P02 | stock |   | day 1 | F11 | 9.0745 | 6.8211 | 11.3903 | 6.7795 | 11.5805 |
| LS26-P02 | stock |   | day 1 | F12 | 9.1218 | 6.8947 | 11.34 | 6.7195 | 11.58 |
| LS26-P03 | C1 | 25 | day 14 | F01 | 9.1999 | 7.5098 | 10.8924 | 7.32 | 11.08 |
| LS26-P03 | C1 | 25 | day 14 | F02 | 7.7056 | 6.1045 | 9.3574 | 6.0195 | 9.5405 |
| LS26-P03 | C1 | 25 | day 14 | F03 | 12.6374 | 10.6966 | 14.7931 | 10.62 | 14.92 |
| LS26-P03 | C1 | 25 | day 14 | F04 | 4.8278 | 2.5907 | 6.8273 | 2.62 | 6.9605 |
| LS26-P03 | C1 | 25 | day 14 | F05 | 8.4679 | 6.6928 | 10.0268 | 6.56 | 10.2 |
| LS26-P03 | C1 | 25 | day 14 | F06 | 11.1722 | 9.4364 | 12.9297 | 9.26 | 13.2005 |
| LS26-P03 | C1 | 25 | day 14 | F07 | 13.405 | 11.3421 | 15.453 | 11.1595 | 15.76 |
| LS26-P03 | C1 | 25 | day 14 | F08 | 3.8043 | 2.1722 | 5.4286 | 2.12 | 5.52 |
| LS26-P03 | C1 | 25 | day 14 | F09 | 0.8463 | 0 | 2.6651 | 0 | 2.8 |
| LS26-P03 | C1 | 25 | day 14 | F10 | 8.9041 | 7.2881 | 10.5113 | 7.1195 | 10.7405 |
| LS26-P03 | C1 | 25 | day 14 | F11 | 12.7769 | 10.1388 | 15.3285 | 10.06 | 15.62 |
| LS26-P03 | C1 | 25 | day 14 | F12 | 6.2527 | 3.6398 | 8.7575 | 3.58 | 8.9205 |
| LS26-P04 | C2 | 25 | day 14 | F01 | 10.7188 | 8.8381 | 12.524 | 8.72 | 12.781 |
| LS26-P04 | C2 | 25 | day 14 | F02 | 8.3815 | 6.6149 | 10.1975 | 6.4595 | 10.46 |
| LS26-P04 | C2 | 25 | day 14 | F03 | 11.1781 | 8.9558 | 13.4447 | 8.84 | 13.62 |
| LS26-P04 | C2 | 25 | day 14 | F04 | 5.286 | 2.9909 | 7.3996 | 2.9995 | 7.48 |
| LS26-P04 | C2 | 25 | day 14 | F05 | 8.3776 | 6.5255 | 10.2111 | 6.38 | 10.42 |
| LS26-P04 | C2 | 25 | day 14 | F06 | 8.9368 | 7.2286 | 10.715 | 7.08 | 10.9005 |
| LS26-P04 | C2 | 25 | day 14 | F07 | 11.5933 | 9.5789 | 13.4193 | 9.4395 | 13.6205 |
| LS26-P04 | C2 | 25 | day 14 | F08 | 6.0791 | 4.2137 | 7.7995 | 4.16 | 7.96 |
| LS26-P04 | C2 | 25 | day 14 | F09 | 0.6795 | 0 | 2.2734 | 0 | 2.32 |
| LS26-P04 | C2 | 25 | day 14 | F10 | 9.1946 | 7.5585 | 10.7989 | 7.42 | 11.04 |
| LS26-P04 | C2 | 25 | day 14 | F11 | 12.8897 | 10.3573 | 15.3828 | 10.28 | 15.5805 |
| LS26-P04 | C2 | 25 | day 14 | F12 | 6.6849 | 4.2421 | 9.0884 | 4.14 | 9.1805 |
| LS26-P05 | C3 | 25 | day 14 | F01 | 7.9699 | 6.1721 | 9.7721 | 6.02 | 9.9 |
| LS26-P05 | C3 | 25 | day 14 | F02 | 7.7244 | 5.941 | 9.6186 | 5.84 | 9.84 |
| LS26-P05 | C3 | 25 | day 14 | F03 | 12.3972 | 10.564 | 14.3866 | 10.44 | 14.58 |
| LS26-P05 | C3 | 25 | day 14 | F04 | 6.665 | 4.3563 | 8.8188 | 4.26 | 8.9605 |
| LS26-P05 | C3 | 25 | day 14 | F05 | 9.8661 | 7.8101 | 11.7538 | 7.7195 | 11.8805 |
| LS26-P05 | C3 | 25 | day 14 | F06 | 10.8493 | 9.1833 | 12.5825 | 9.02 | 12.82 |
| LS26-P05 | C3 | 25 | day 14 | F07 | 12.7991 | 10.6015 | 14.8589 | 10.459 | 15.1 |
| LS26-P05 | C3 | 25 | day 14 | F08 | 5.6391 | 3.6007 | 7.2158 | 3.5 | 7.42 |
| LS26-P05 | C3 | 25 | day 14 | F09 | 0 | 0 | 1.562 | 0 | 1.6005 |

… (183 more rows in the original file)

**Sheet: Mock pools**

| Recovery of the mock pools |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Known shares were not used in any fitting step, so all mock pools are an independent test. Errors are estimate minus known share, in percentage points. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Acceptance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | RMSE | Largest error | Absent family | All met |   |   |   |   |   |   |   |   |   |   |
| Limit (trial plan, section 7) | 1.5 | 4 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| Method, all mock pools | 0.9737 | 2.7089 | 0.1475 | yes |   |   |   |   |   |   |   |   |   |   |
| For comparison: no bias correction | 3.3376 | 7.0588 | 4.8272 | NO |   |   |   |   |   |   |   |   |   |   |
| Mock pools cut to the depth of LS26-P12\* | 1.6705 | 4.4009 | 1.1775 | 2 of 50 |   |   |   |   |   |   |   |   |   |   |
| \* Reads removed at random to 86 per locus, 50 times; figures are averages. 'All met' is the number of repeats that met all limits. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Intervals: 94% of the known shares lie inside their 95% limits. The known shares themselves carry a preparation error, which the limits do not include. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Known share, % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | F01 | F02 | F03 | F04 | F05 | F06 | F07 | F08 | F09 | F10 | F11 | F12 |   |   |
| LS26-MK1 | 8.3333 | 8.3333 | 8.3333 | 8.3333 | 8.3333 | 8.3333 | 8.3333 | 8.3333 | 8.3333 | 8.3333 | 8.3333 | 8.3333 |   |   |
| LS26-MK2 | 20 | 2 | 15 | 5 | 10 | 3 | 12 | 8 | 2 | 10 | 8 | 5 |   |   |
| LS26-MK3 | 0 | 15 | 10 | 0 | 15 | 10 | 20 | 0 | 10 | 5 | 10 | 5 |   |   |
| LS26-MK4 | 1 | 12 | 12 | 12 | 2 | 12 | 12 | 12 | 12 | 1 | 10 | 2 |   |   |
| LS26-MK5 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 30 | 3 | 40 | 3 | 3 |   |   |
| LS26-MK6 | 5 | 5 | 5 | 5 | 15 | 5 | 5 | 5 | 5 | 5 | 35 | 5 |   |   |
| Estimated share, % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | F01 | F02 | F03 | F04 | F05 | F06 | F07 | F08 | F09 | F10 | F11 | F12 |   |   |
| LS26-MK1 | 8.2544 | 9.2874 | 10.0113 | 6.6155 | 8.5964 | 8.3197 | 8.1201 | 9.7744 | 6.9049 | 8.1811 | 8.7257 | 7.209 |   |   |
| LS26-MK2 | 19.6874 | 2.2764 | 12.2911 | 6.7384 | 12.4289 | 1.7007 | 12.5524 | 8.9951 | 1.0679 | 9.1809 | 7.9493 | 5.1313 |   |   |
| LS26-MK3 | 0 | 15.9654 | 9.3561 | 0.1475 | 16.2887 | 8.9721 | 20.4373 | 0.0335 | 7.6209 | 5.8632 | 11.6474 | 3.668 |   |   |
| LS26-MK4 | 0.4753 | 12.8576 | 12.2787 | 12.9917 | 1.4586 | 10.7544 | 12.4345 | 9.9745 | 13.1003 | 1.1289 | 10.0298 | 2.5157 |   |   |
| LS26-MK5 | 3.1694 | 2.8134 | 3.9111 | 3.6266 | 3.835 | 2.3117 | 2.8899 | 29.9303 | 2.6377 | 39.4828 | 2.2391 | 3.153 |   |   |
| LS26-MK6 | 6.055 | 5.416 | 3.977 | 5.7574 | 13.761 | 4.6025 | 4.5737 | 4.5475 | 4.4158 | 5.4727 | 35.6088 | 5.8126 |   |   |
| Error, points |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | F01 | F02 | F03 | F04 | F05 | F06 | F07 | F08 | F09 | F10 | F11 | F12 | RMSE | Largest error |
| LS26-MK1 | -0.0789 | 0.9541 | 1.678 | -1.7178 | 0.263 | -0.0136 | -0.2132 | 1.4411 | -1.4284 | -0.1522 | 0.3923 | -1.1243 | 1.0147 | 1.7178 |
| LS26-MK2 | -0.3126 | 0.2764 | -2.7089 | 1.7384 | 2.4289 | -1.2993 | 0.5524 | 0.9951 | -0.9321 | -0.8191 | -0.0507 | 0.1313 | 1.3222 | 2.7089 |
| LS26-MK3 | 0 | 0.9654 | -0.6439 | 0.1475 | 1.2887 | -1.0279 | 0.4373 | 0.0335 | -2.3791 | 0.8632 | 1.6474 | -1.332 | 1.1244 | 2.3791 |
| LS26-MK4 | -0.5247 | 0.8576 | 0.2787 | 0.9917 | -0.5414 | -1.2456 | 0.4345 | -2.0255 | 1.1003 | 0.1289 | 0.0298 | 0.5157 | 0.8992 | 2.0255 |
| LS26-MK5 | 0.1694 | -0.1866 | 0.9111 | 0.6266 | 0.835 | -0.6883 | -0.1101 | -0.0697 | -0.3623 | -0.5172 | -0.7609 | 0.153 | 0.5382 | 0.9111 |
| LS26-MK6 | 1.055 | 0.416 | -1.023 | 0.7574 | -1.239 | -0.3975 | -0.4263 | -0.4525 | -0.5842 | 0.4727 | 0.6088 | 0.8126 | 0.7406 | 1.239 |
| Lower 95% limit, % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | F01 | F02 | F03 | F04 | F05 | F06 | F07 | F08 | F09 | F10 | F11 | F12 |   |   |
| LS26-MK1 | 6.5506 | 7.6121 | 8.2775 | 4.6325 | 6.6572 | 6.7729 | 5.9963 | 8.0326 | 5.0908 | 6.6828 | 6.3597 | 4.8119 |   |   |
| LS26-MK2 | 17.9773 | 0.7736 | 10.4417 | 4.7411 | 10.4758 | 0.0256 | 10.4526 | 7.2135 | 0 | 7.6966 | 5.7958 | 2.9419 |   |   |
| LS26-MK3 | 0 | 14.3278 | 7.3712 | 0 | 14.7209 | 7.2018 | 18.4306 | 0 | 5.5798 | 4.2221 | 9.4755 | 1.3971 |   |   |
| LS26-MK4 | 0 | 10.9557 | 10.4355 | 10.7209 | 0 | 9.1741 | 10.403 | 8.1044 | 11.0733 | 0 | 7.8298 | 0.2419 |   |   |
| LS26-MK5 | 1.7459 | 1.2859 | 2.5859 | 2.2166 | 2.5439 | 0.925 | 1.3165 | 28.4244 | 0.9584 | 38.232 | 0.5944 | 1.408 |   |   |
| LS26-MK6 | 4.4002 | 3.6302 | 1.9602 | 3.442 | 11.8262 | 3.1308 | 2.3886 | 2.66 | 2.4798 | 3.9236 | 33.2142 | 3.2978 |   |   |
| Upper 95% limit, % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool | F01 | F02 | F03 | F04 | F05 | F06 | F07 | F08 | F09 | F10 | F11 | F12 |   |   |
| LS26-MK1 | 10.0049 | 10.9993 | 11.5795 | 8.4501 | 10.3642 | 9.9189 | 10.2389 | 11.5627 | 8.595 | 9.6906 | 11.3943 | 9.5796 |   |   |
| LS26-MK2 | 21.3946 | 3.9145 | 14.3121 | 8.7816 | 14.2825 | 3.2651 | 14.6296 | 10.6175 | 2.6587 | 10.6643 | 10.2614 | 7.2746 |   |   |
| LS26-MK3 | 1.1262 | 17.4047 | 10.7902 | 2.0429 | 18.0336 | 10.4738 | 22.3701 | 1.6479 | 9.3349 | 7.1806 | 13.9379 | 5.8535 |   |   |
| LS26-MK4 | 2.166 | 14.6585 | 14.1283 | 15.0426 | 3.4752 | 12.3028 | 14.3885 | 11.7301 | 15.0441 | 2.684 | 12.2597 | 5.0233 |   |   |
| LS26-MK5 | 4.5598 | 4.2965 | 5.0745 | 5.0928 | 5.1918 | 3.6471 | 4.5176 | 31.5265 | 4.1651 | 40.7754 | 4.0213 | 4.6911 |   |   |
| LS26-MK6 | 7.6235 | 7.0913 | 6.1181 | 7.9124 | 15.5665 | 6.2008 | 6.8249 | 6.4947 | 6.3534 | 7.1627 | 38.0886 | 8.3203 |   |   |

**Sheet: Survival**

| Family survival from day 1 to day 45, percent |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For one tank: (family share x live count) / (day 1 share x number stocked). The mean, standard deviation (SD) and tank columns are the observed tanks. The 95% limits are for the mean and cover error in the shares, the sampling of animals and tank-to-tank variation (estimated at 14% of a family's … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 ppt   (all families together: 1.29%) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Family | Dam | Sire | Day 1 share % | Rank | Mean survival % | SD of tanks | 95% low | 95% high | Tank L1 | Tank L2 | Tank L3 | Chance of being in top 4 | Chart data | 12 ppt | 25 ppt |
| F08 | FG26-D08 | FG26-S04 | 4.6838 | 1 | 3.5382 | 0.8986 | 2.5069 | 5.2236 | 3.2563 | 4.544 | 2.8143 | 0.999 | F08 | 3.5382 | 6.1337 |
| F05 | FG26-D05 | FG26-S03 | 8.269 | 2 | 2.6532 | 0.2353 | 2.0523 | 3.4081 | 2.9249 | 2.5197 | 2.5151 | 0.9925 | F05 | 2.6532 | 7.7556 |
| F10 | FG26-D10 | FG26-S05 | 8.7349 | 3 | 2.4956 | 0.4344 | 1.9197 | 3.2459 | 2.997 | 2.2588 | 2.2311 | 0.994 | F10 | 2.4956 | 6.207 |
| F02 | FG26-D02 | FG26-S01 | 7.3846 | 4 | 2.456 | 0.8212 | 1.842 | 3.2369 | 2.2553 | 1.7537 | 3.3589 | 0.983 | F02 | 2.456 | 7.2712 |
| F04 | FG26-D04 | FG26-S02 | 6.4395 | 5 | 1.1875 | 0.3845 | 0.7273 | 1.7773 | 1.538 | 0.7762 | 1.2483 | 0.005 | F04 | 1.1875 | 3.317 |
| F11 | FG26-D11 | FG26-S06 | 10.5326 | 6 | 1.1255 | 0.4936 | 0.7658 | 1.5188 | 1.6836 | 0.7463 | 0.9466 | 0 | F11 | 1.1255 | 7.5696 |
| F01 | FG26-D01 | FG26-S01 | 9.0712 | 7 | 0.7757 | 0.1786 | 0.4719 | 1.1378 | 0.7034 | 0.6446 | 0.9792 | 0 | F01 | 0.7757 | 6.3619 |
| F09 | FG26-D09 | FG26-S04 | 2.1217 | 8 | 0.7228 | 0.4317 | 0.0664 | 2.2562 | 0.9018 | 1.0363 | 0.2305 | 0.0265 | F09 | 0.7228 | 3.0193 |
| F03 | FG26-D03 | FG26-S02 | 11.4856 | 9 | 0.6309 | 0.2545 | 0.4074 | 0.9029 | 0.3443 | 0.7179 | 0.8305 | 0 | F03 | 0.6309 | 6.8882 |
| F06 | FG26-D06 | FG26-S03 | 12.6469 | 10 | 0.5137 | 0.1667 | 0.3045 | 0.7482 | 0.3916 | 0.4458 | 0.7037 | 0 | F06 | 0.5137 | 4.2252 |
| F12 | FG26-D12 | FG26-S06 | 8.0921 | 11 | 0.5037 | 0.2935 | 0.201 | 0.9215 | 0.3759 | 0.8395 | 0.2958 | 0 | F12 | 0.5037 | 5.7218 |
| F07 | FG26-D07 | FG26-S04 | 10.5381 | 12 | 0.474 | 0.1543 | 0.2076 | 0.7464 | 0.5551 | 0.2961 | 0.571 | 0 | F07 | 0.474 | 10.6444 |
| Rank 4 (F02) to rank 5 (F04): 2.07 times, 95% interval 1.25 to 3.70. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leaving out tank L1 (shallow pool), the top 4 are the same families: F08 3.68%, F02 2.56%, F05 2.52%, F10 2.24%; the next is F04, 1.01%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 25 ppt   (all families together: 6.57%) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Family | Dam | Sire | Day 1 share % | Rank | Mean survival % | SD of tanks | 95% low | 95% high | Tank C1 | Tank C2 | Tank C3 | Chance of being in top 4 |   |   |   |
| F07 | FG26-D07 | FG26-S04 | 10.5381 | 1 | 10.6444 | 2.1698 | 8.261 | 13.7982 | 12.756 | 10.7564 | 8.4208 | 0.997 |   |   |   |
| F05 | FG26-D05 | FG26-S03 | 8.269 | 2 | 7.7556 | 0.7676 | 5.8205 | 10.271 | 6.8828 | 8.058 | 8.326 | 0.717 |   |   |   |
| F11 | FG26-D11 | FG26-S06 | 10.5326 | 3 | 7.5696 | 1.1879 | 5.7456 | 9.8858 | 8.16 | 8.3465 | 6.2022 | 0.6585 |   |   |   |
| F02 | FG26-D02 | FG26-S01 | 7.3846 | 4 | 7.2712 | 1.3582 | 5.1716 | 9.9723 | 6.781 | 8.8063 | 6.2261 | 0.5165 |   |   |   |
| F03 | FG26-D03 | FG26-S02 | 11.4856 | 5 | 6.8882 | 1.0432 | 5.3403 | 8.9365 | 8.0677 | 6.5102 | 6.0868 | 0.3695 |   |   |   |
| F01 | FG26-D01 | FG26-S01 | 9.0712 | 6 | 6.3619 | 1.577 | 4.7656 | 8.3672 | 6.0971 | 8.0545 | 4.934 | 0.202 |   |   |   |
| F10 | FG26-D10 | FG26-S05 | 8.7349 | 7 | 6.207 | 2.0233 | 4.5919 | 8.1781 | 4.3428 | 5.9195 | 8.3586 | 0.154 |   |   |   |
| F08 | FG26-D08 | FG26-S04 | 4.6838 | 8 | 6.1337 | 1.3676 | 3.7381 | 9.0428 | 5.2382 | 7.7079 | 5.4551 | 0.201 |   |   |   |
| F12 | FG26-D12 | FG26-S06 | 8.0921 | 9 | 5.7218 | 0.5708 | 3.9931 | 7.9036 | 6.1801 | 5.0824 | 5.9029 | 0.096 |   |   |   |
| F06 | FG26-D06 | FG26-S03 | 12.6469 | 10 | 4.2252 | 1.2723 | 3.1407 | 5.5112 | 5.1353 | 4.7688 | 2.7714 | 0.001 |   |   |   |
| F04 | FG26-D04 | FG26-S02 | 6.4395 | 11 | 3.317 | 0.5552 | 1.7248 | 5.2054 | 3.7584 | 3.4989 | 2.6937 | 0.0005 |   |   |   |
| F09 | FG26-D09 | FG26-S04 | 2.1217 | 12 | 3.0193 | 2.2091 | 0.2705 | 10.5568 | 0.4916 | 3.9864 | 4.58 | 0.087 |   |   |   |
| Rank 4 (F02) to rank 5 (F03): 1.06 times, 95% interval 0.70 to 1.57. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: Survival by tank**

| Survival of each family in each tank at every stage sampled |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Limits for one tank cover error in the shares and the sampling of animals. |   |   |   |   |   |   |   |   |   |   |   |
| Tank | Salinity, ppt | Day | Pool | Family | Day 1 share % | Share % | Stocked day 1 | Live count | Survival % | 95% low | 95% high |
| C1 | 25 | 14 | LS26-P03 | F01 | 9.0712 | 9.1999 | 2000000 | 916000 | 46.4495 | 36.9152 | 56.5624 |
| C1 | 25 | 14 | LS26-P03 | F02 | 7.3846 | 7.7056 | 2000000 | 916000 | 47.791 | 35.622 | 63.0024 |
| C1 | 25 | 14 | LS26-P03 | F03 | 11.4856 | 12.6374 | 2000000 | 916000 | 50.393 | 41.3754 | 61.7912 |
| C1 | 25 | 14 | LS26-P03 | F04 | 6.4395 | 4.8278 | 2000000 | 916000 | 34.3372 | 18.8891 | 52.8826 |
| C1 | 25 | 14 | LS26-P03 | F05 | 8.269 | 8.4679 | 2000000 | 916000 | 46.9014 | 36.5475 | 59.066 |
| C1 | 25 | 14 | LS26-P03 | F06 | 12.6469 | 11.1722 | 2000000 | 916000 | 40.4595 | 33.8593 | 48.0628 |
| C1 | 25 | 14 | LS26-P03 | F07 | 10.5381 | 13.405 | 2000000 | 916000 | 58.2595 | 47.0119 | 71.3581 |
| C1 | 25 | 14 | LS26-P03 | F08 | 4.6838 | 3.8043 | 2000000 | 916000 | 37.1998 | 21.4982 | 57.5541 |
| C1 | 25 | 14 | LS26-P03 | F09 | 2.1217 | 0.8463 | 2000000 | 916000 | 18.2684 | 0 | 68.752 |
| C1 | 25 | 14 | LS26-P03 | F10 | 8.7349 | 8.9041 | 2000000 | 916000 | 46.6869 | 36.8754 | 57.6355 |
| C1 | 25 | 14 | LS26-P03 | F11 | 10.5326 | 12.7769 | 2000000 | 916000 | 55.5593 | 42.7621 | 71.3606 |
| C1 | 25 | 14 | LS26-P03 | F12 | 8.0921 | 6.2527 | 2000000 | 916000 | 35.3893 | 21.012 | 52.0326 |
| C2 | 25 | 14 | LS26-P04 | F01 | 9.0712 | 10.7188 | 2000000 | 887000 | 52.4052 | 43.3046 | 62.3658 |
| C2 | 25 | 14 | LS26-P04 | F02 | 7.3846 | 8.3815 | 2000000 | 887000 | 50.337 | 39.7004 | 64.8868 |
| C2 | 25 | 14 | LS26-P04 | F03 | 11.4856 | 11.1781 | 2000000 | 887000 | 43.1624 | 34.7076 | 52.9103 |
| C2 | 25 | 14 | LS26-P04 | F04 | 6.4395 | 5.286 | 2000000 | 887000 | 36.4059 | 22.2159 | 53.5378 |
| C2 | 25 | 14 | LS26-P04 | F05 | 8.269 | 8.3776 | 2000000 | 887000 | 44.9323 | 34.2041 | 57.3002 |
| C2 | 25 | 14 | LS26-P04 | F06 | 12.6469 | 8.9368 | 2000000 | 887000 | 31.3397 | 25.1676 | 37.9956 |
| C2 | 25 | 14 | LS26-P04 | F07 | 10.5381 | 11.5933 | 2000000 | 887000 | 48.7906 | 39.6456 | 59.1949 |
| C2 | 25 | 14 | LS26-P04 | F08 | 4.6838 | 6.0791 | 2000000 | 887000 | 57.5625 | 41.0386 | 82.5099 |
| C2 | 25 | 14 | LS26-P04 | F09 | 2.1217 | 0.6795 | 2000000 | 887000 | 14.2049 | 0 | 55.3311 |
| C2 | 25 | 14 | LS26-P04 | F10 | 8.7349 | 9.1946 | 2000000 | 887000 | 46.6839 | 37.4121 | 57.179 |
| C2 | 25 | 14 | LS26-P04 | F11 | 10.5326 | 12.8897 | 2000000 | 887000 | 54.2751 | 43.2397 | 66.6885 |
| C2 | 25 | 14 | LS26-P04 | F12 | 8.0921 | 6.6849 | 2000000 | 887000 | 36.638 | 23.8509 | 50.2823 |
| C3 | 25 | 14 | LS26-P05 | F01 | 9.0712 | 7.9699 | 2000000 | 908000 | 39.8881 | 30.8813 | 49.3991 |
| C3 | 25 | 14 | LS26-P05 | F02 | 7.3846 | 7.7244 | 2000000 | 908000 | 47.4892 | 35.6297 | 61.6047 |
| C3 | 25 | 14 | LS26-P05 | F03 | 11.4856 | 12.3972 | 2000000 | 908000 | 49.0034 | 41.4147 | 57.8266 |
| C3 | 25 | 14 | LS26-P05 | F04 | 6.4395 | 6.665 | 2000000 | 908000 | 46.9897 | 31.5561 | 65.7745 |
| C3 | 25 | 14 | LS26-P05 | F05 | 8.269 | 9.8661 | 2000000 | 908000 | 54.1685 | 43.386 | 67.1825 |
| C3 | 25 | 14 | LS26-P05 | F06 | 12.6469 | 10.8493 | 2000000 | 908000 | 38.9471 | 32.759 | 46.3237 |
| C3 | 25 | 14 | LS26-P05 | F07 | 10.5381 | 12.7991 | 2000000 | 908000 | 55.1404 | 44.6045 | 66.8788 |
| C3 | 25 | 14 | LS26-P05 | F08 | 4.6838 | 5.6391 | 2000000 | 908000 | 54.6606 | 36.4087 | 78.4582 |
| C3 | 25 | 14 | LS26-P05 | F09 | 2.1217 | 0 | 2000000 | 908000 | 0 | 0 | 33.1107 |
| C3 | 25 | 14 | LS26-P05 | F10 | 8.7349 | 8.7364 | 2000000 | 908000 | 45.4076 | 36.6523 | 55.4017 |
| C3 | 25 | 14 | LS26-P05 | F11 | 10.5326 | 11.8308 | 2000000 | 908000 | 50.996 | 39.8961 | 63.6133 |
| C3 | 25 | 14 | LS26-P05 | F12 | 8.0921 | 5.5226 | 2000000 | 908000 | 30.9842 | 18.6322 | 44.7043 |
| L1 | 12 | 14 | LS26-P06 | F01 | 9.0712 | 4.8924 | 2000000 | 517000 | 13.9418 | 8.9602 | 18.9589 |
| L1 | 12 | 14 | LS26-P06 | F02 | 7.3846 | 10.1448 | 2000000 | 517000 | 35.5121 | 28.5262 | 45.4494 |
| L1 | 12 | 14 | LS26-P06 | F03 | 11.4856 | 8.7614 | 2000000 | 517000 | 19.7187 | 15.2287 | 24.7489 |
| L1 | 12 | 14 | LS26-P06 | F04 | 6.4395 | 6.4629 | 2000000 | 517000 | 25.9441 | 17.344 | 36.3605 |
| L1 | 12 | 14 | LS26-P06 | F05 | 8.269 | 14.4604 | 2000000 | 517000 | 45.205 | 37.1459 | 55.9508 |
| L1 | 12 | 14 | LS26-P06 | F06 | 12.6469 | 9.3847 | 2000000 | 517000 | 19.1823 | 15.0758 | 23.4092 |
| L1 | 12 | 14 | LS26-P06 | F07 | 10.5381 | 7.1597 | 2000000 | 517000 | 17.5627 | 12.2105 | 23.3268 |
| L1 | 12 | 14 | LS26-P06 | F08 | 4.6838 | 7.6267 | 2000000 | 517000 | 42.0924 | 30.3698 | 60.2159 |
| L1 | 12 | 14 | LS26-P06 | F09 | 2.1217 | 2.7509 | 2000000 | 517000 | 33.5171 | 11.6213 | 94.0021 |
| L1 | 12 | 14 | LS26-P06 | F10 | 8.7349 | 12.1092 | 2000000 | 517000 | 35.8357 | 29.873 | 43.2321 |
| L1 | 12 | 14 | LS26-P06 | F11 | 10.5326 | 11.7189 | 2000000 | 517000 | 28.7616 | 22.2488 | 35.9808 |
| L1 | 12 | 14 | LS26-P06 | F12 | 8.0921 | 4.5279 | 2000000 | 517000 | 14.4643 | 6.9367 | 22.5444 |
| L2 | 12 | 14 | LS26-P07 | F01 | 9.0712 | 8.0838 | 2000000 | 450000 | 20.0509 | 15.7757 | 24.5803 |
| L2 | 12 | 14 | LS26-P07 | F02 | 7.3846 | 8.1432 | 2000000 | 450000 | 24.8112 | 19.177 | 31.7502 |
| L2 | 12 | 14 | LS26-P07 | F03 | 11.4856 | 9.4756 | 2000000 | 450000 | 18.5624 | 14.5705 | 22.8569 |
| L2 | 12 | 14 | LS26-P07 | F04 | 6.4395 | 5.3583 | 2000000 | 450000 | 18.7222 | 11.6307 | 26.946 |
| L2 | 12 | 14 | LS26-P07 | F05 | 8.269 | 13.6643 | 2000000 | 450000 | 37.1806 | 30.9068 | 45.5505 |
| L2 | 12 | 14 | LS26-P07 | F06 | 12.6469 | 10.2169 | 2000000 | 450000 | 18.1768 | 14.7051 | 21.6701 |
| L2 | 12 | 14 | LS26-P07 | F07 | 10.5381 | 7.3348 | 2000000 | 450000 | 15.6604 | 11.053 | 19.8862 |
| L2 | 12 | 14 | LS26-P07 | F08 | 4.6838 | 10.2216 | 2000000 | 450000 | 49.1027 | 36.2213 | 69.9914 |
| L2 | 12 | 14 | LS26-P07 | F09 | 2.1217 | 0.8262 | 2000000 | 450000 | 8.7621 | 0 | 33.5614 |

… (87 more rows in the original file)

**Sheet: Checks**

| Checks on the data and the fit |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Pools |   |   |   |   |   |   |
| Overdispersion is noise between loci beyond read sampling (0 = none). Interval width is the average over families, in points. |   |   |   |   |   |   |
| Pool | Tank | Stage | Reads per locus | Loci with reads | Overdispersion | Mean interval width |
| LS26-P01 | stock | day 1 | 780.743 | 288 | 0.001 | 3.3392 |
| LS26-P02 | stock | day 1 | 749.337 | 288 | 0.0021 | 3.9061 |
| LS26-P03 | C1 | day 14 | 766.316 | 288 | 0.0018 | 3.7799 |
| LS26-P04 | C2 | day 14 | 708.035 | 288 | 0.0019 | 3.8458 |
| LS26-P05 | C3 | day 14 | 676.392 | 288 | 0.002 | 3.7451 |
| LS26-P06 | L1 | day 14 | 644.26 | 288 | 0.0014 | 3.9687 |
| LS26-P07 | L2 | day 14 | 637.167 | 288 | 0.0024 | 4.0037 |
| LS26-P08 | L3 | day 14 | 788.299 | 288 | 0.0011 | 3.4623 |
| LS26-P09 | C1 | day 45 | 803.962 | 288 | 0.0025 | 3.7547 |
| LS26-P10 | C2 | day 45 | 715.823 | 288 | 0.002 | 3.7151 |
| LS26-P11 | C3 | day 45 | 733.299 | 288 | 0.0023 | 4.0715 |
| LS26-P12 | L1 | day 45 | 86.125 | 288 | 0.0028 | 6.8569 |
| LS26-P13 | L2 | day 45 | 624.094 | 288 | 0.003 | 4.4873 |
| LS26-P14 | L3 | day 45 | 733.931 | 288 | 0.0024 | 3.8346 |
| LS26-MK1 | mock |   | 732.646 | 288 | 0.0015 | 3.7417 |
| LS26-MK2 | mock |   | 696.01 | 288 | 0.0018 | 3.6268 |
| LS26-MK3 | mock |   | 599.302 | 288 | 0.0014 | 3.1225 |
| LS26-MK4 | mock |   | 662.99 | 288 | 0.0019 | 3.6637 |
| LS26-MK5 | mock |   | 752.014 | 288 | 0.0006 | 2.9435 |
| LS26-MK6 | mock |   | 717.639 | 288 | 0.002 | 3.9503 |
| Parentage |   |   |   |   |   |   |
| Each parent was replaced in turn by every other genotyped animal. A positive change means that the listed parents fit better than the best alternative; below -25 the crosses should be checked. |   |   |   |   |   |   |
| Family | Dam | Sire | Role replaced | Best alternative | Change in misfit |   |
| F01 | FG26-D01 | FG26-S01 | sire | FG26-D03 | 637.079 |   |
| F02 | FG26-D02 | FG26-S01 | sire | FG26-S04 | 815.123 |   |
| F03 | FG26-D03 | FG26-S02 | sire | FG26-S06 | 983.187 |   |
| F04 | FG26-D04 | FG26-S02 | sire | FG26-S04 | 217.224 |   |
| F05 | FG26-D05 | FG26-S03 | sire | FG26-S04 | 1228.44 |   |
| F06 | FG26-D06 | FG26-S03 | sire | FG26-D07 | 782.465 |   |
| F07 | FG26-D07 | FG26-S04 | sire | FG26-S03 | 996.956 |   |
| F08 | FG26-D08 | FG26-S04 | sire | FG26-S02 | 1195.87 |   |
| F09 | FG26-D09 | FG26-S04 | sire | FG26-S06 | 124.523 |   |
| F10 | FG26-D10 | FG26-S05 | dam | FG26-D08 | 3448.92 |   |
| F11 | FG26-D11 | FG26-S06 | sire | FG26-D02 | 1406.54 |   |
| F12 | FG26-D12 | FG26-S06 | sire | FG26-S04 | 231.972 |   |
| Parental genotypes that differ from the VCF call |   |   |   |   |   |   |
| Dosage is the number of alternate alleles used. Fractions are averages over the possible genotypes where the reads do not settle the matter. |   |   |   |   |   |   |
| Locus | Parent | VCF call | GQ | Ref reads | Alt reads | Dosage used |
| CvFG-027 | FG26-D07 | ./. | . | 0 | 0 | 1.4209 |
| CvFG-040 | FG26-D09 | ./. | . | 7 | 0 | 0.0011 |
| CvFG-043 | FG26-D09 | 1/1 | 11 | 3 | 21 | 1.001 |
| CvFG-105 | FG26-S04 | ./. | . | 0 | 0 | 1.148 |
| CvFG-115 | FG26-D09 | 1/1 | 29 | 3 | 27 | 1.0124 |
| CvFG-136 | FG26-D09 | ./. | . | 6 | 0 | 0.0045 |
| CvFG-163 | FG26-D08 | ./. | . | 0 | 0 | 1.1 |
| CvFG-165 | FG26-S01 | ./. | . | 0 | 0 | 0.2632 |
| CvFG-165 | FG26-S02 | ./. | . | 0 | 0 | 0.2632 |
| CvFG-178 | FG26-D02 | ./. | . | 0 | 0 | 1.1173 |
| CvFG-178 | FG26-D08 | ./. | . | 0 | 0 | 1.1173 |
| CvFG-178 | FG26-S02 | ./. | . | 0 | 0 | 1.1173 |
| CvFG-178 | FG26-S03 | ./. | . | 0 | 0 | 1.1173 |
| CvFG-182 | FG26-D09 | ./. | . | 0 | 0 | 1.8499 |
| CvFG-220 | FG26-D09 | ./. | . | 0 | 7 | 1.9756 |
| CvFG-248 | FG26-D09 | ./. | . | 0 | 7 | 1.9974 |
| CvFG-261 | FG26-D05 | ./. | . | 0 | 0 | 0.7895 |
| CvFG-261 | FG26-S04 | ./. | . | 0 | 0 | 0.7895 |

… (3 more rows in the original file)

**Sheet: Loci**

| Allele bias at each locus |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Alternate reads as a fraction of all reads in heterozygous broodstock; 0.50 means no bias. |   |   |   |   |   |   |   |
| Locus | Chromosome | Position | Ref | Alt | Heterozygous broodstock | Alt fraction in heterozygotes | s.e. |
| CvFG-001 | NC\_035780.1 | 9094489 | G | A | 9 | 0.5746 | 0.0169 |
| CvFG-002 | NC\_035780.1 | 10263474 | G | T | 6 | 0.536 | 0.0217 |
| CvFG-003 | NC\_035780.1 | 12755460 | C | G | 9 | 0.5586 | 0.0137 |
| CvFG-004 | NC\_035780.1 | 12882446 | A | G | 5 | 0.4033 | 0.0264 |
| CvFG-005 | NC\_035780.1 | 16311362 | G | A | 7 | 0.4659 | 0.0204 |
| CvFG-006 | NC\_035780.1 | 20202080 | G | A | 13 | 0.5244 | 0.0209 |
| CvFG-007 | NC\_035780.1 | 20347542 | A | G | 7 | 0.5196 | 0.0257 |
| CvFG-008 | NC\_035780.1 | 22570785 | A | C | 5 | 0.311 | 0.0285 |
| CvFG-009 | NC\_035780.1 | 23129412 | T | G | 7 | 0.4818 | 0.0236 |
| CvFG-010 | NC\_035780.1 | 27475705 | G | A | 7 | 0.6273 | 0.0174 |
| CvFG-011 | NC\_035780.1 | 28475584 | A | C | 6 | 0.5332 | 0.0343 |
| CvFG-012 | NC\_035780.1 | 35461746 | A | C | 8 | 0.5245 | 0.0161 |
| CvFG-013 | NC\_035780.1 | 38968745 | T | C | 12 | 0.5413 | 0.0236 |
| CvFG-015 | NC\_035780.1 | 42904326 | T | C | 11 | 0.5882 | 0.0131 |
| CvFG-016 | NC\_035780.1 | 47070925 | T | C | 10 | 0.5143 | 0.0201 |
| CvFG-017 | NC\_035780.1 | 51729163 | C | T | 7 | 0.6073 | 0.0231 |
| CvFG-018 | NC\_035780.1 | 54188808 | C | T | 3 | 0.4277 | 0.0267 |
| CvFG-019 | NC\_035780.1 | 55778490 | C | T | 11 | 0.5395 | 0.0136 |
| CvFG-020 | NC\_035780.1 | 56852452 | G | A | 10 | 0.6126 | 0.0175 |
| CvFG-021 | NC\_035780.1 | 57092054 | C | G | 8 | 0.4261 | 0.0166 |
| CvFG-022 | NC\_035780.1 | 58907926 | G | A | 6 | 0.6562 | 0.0268 |
| CvFG-023 | NC\_035780.1 | 59672627 | A | C | 13 | 0.3158 | 0.0215 |
| CvFG-024 | NC\_035780.1 | 60276581 | A | G | 10 | 0.686 | 0.0215 |
| CvFG-025 | NC\_035780.1 | 60709278 | A | G | 5 | 0.5966 | 0.0288 |
| CvFG-026 | NC\_035780.1 | 60785812 | T | C | 6 | 0.5377 | 0.0273 |
| CvFG-027 | NC\_035780.1 | 63305131 | A | G | 2 | 0.4879 | 0.0375 |
| CvFG-028 | NC\_035780.1 | 63841984 | A | G | 8 | 0.4545 | 0.0167 |
| CvFG-029 | NC\_035780.1 | 64749557 | G | A | 9 | 0.6521 | 0.0178 |
| CvFG-030 | NC\_035781.1 | 1534650 | T | G | 10 | 0.4536 | 0.0185 |
| CvFG-031 | NC\_035781.1 | 1538255 | T | C | 10 | 0.474 | 0.0183 |
| CvFG-032 | NC\_035781.1 | 2728914 | G | A | 7 | 0.6003 | 0.0215 |
| CvFG-033 | NC\_035781.1 | 3424638 | A | G | 3 | 0.6307 | 0.0275 |
| CvFG-034 | NC\_035781.1 | 3683453 | T | G | 12 | 0.5956 | 0.0165 |
| CvFG-035 | NC\_035781.1 | 5750387 | A | G | 11 | 0.6155 | 0.0141 |
| CvFG-036 | NC\_035781.1 | 8075047 | T | C | 9 | 0.3337 | 0.0151 |
| CvFG-037 | NC\_035781.1 | 8519502 | G | T | 8 | 0.5215 | 0.0205 |
| CvFG-038 | NC\_035781.1 | 14326558 | C | T | 12 | 0.405 | 0.0166 |
| CvFG-039 | NC\_035781.1 | 16778911 | A | T | 12 | 0.3235 | 0.0124 |
| CvFG-040 | NC\_035781.1 | 17025949 | G | A | 5 | 0.5858 | 0.0338 |
| CvFG-041 | NC\_035781.1 | 18703922 | T | C | 11 | 0.504 | 0.0161 |
| CvFG-042 | NC\_035781.1 | 20500141 | A | C | 11 | 0.485 | 0.0171 |
| CvFG-043 | NC\_035781.1 | 24115275 | G | A | 10 | 0.7109 | 0.0167 |
| CvFG-044 | NC\_035781.1 | 25333617 | G | A | 8 | 0.5036 | 0.0265 |
| CvFG-045 | NC\_035781.1 | 25346774 | T | C | 7 | 0.5666 | 0.0217 |
| CvFG-046 | NC\_035781.1 | 27397083 | C | A | 10 | 0.5761 | 0.0194 |
| CvFG-047 | NC\_035781.1 | 28766933 | C | T | 12 | 0.4974 | 0.0138 |
| CvFG-048 | NC\_035781.1 | 35409342 | T | G | 13 | 0.3775 | 0.014 |
| CvFG-051 | NC\_035781.1 | 36816253 | A | C | 7 | 0.4364 | 0.0182 |
| CvFG-052 | NC\_035781.1 | 42538742 | T | C | 9 | 0.3218 | 0.0146 |
| CvFG-053 | NC\_035781.1 | 48787442 | A | G | 5 | 0.3217 | 0.0323 |
| CvFG-054 | NC\_035781.1 | 49095062 | C | T | 12 | 0.5611 | 0.015 |
| CvFG-055 | NC\_035781.1 | 51026555 | C | A | 4 | 0.5823 | 0.0302 |
| CvFG-056 | NC\_035781.1 | 54232896 | T | C | 9 | 0.3074 | 0.0133 |
| CvFG-057 | NC\_035781.1 | 56038823 | C | T | 7 | 0.4882 | 0.0224 |
| CvFG-058 | NC\_035782.1 | 2462602 | G | A | 6 | 0.7073 | 0.0164 |
| CvFG-059 | NC\_035782.1 | 9950243 | C | T | 5 | 0.4267 | 0.0244 |
| CvFG-060 | NC\_035782.1 | 11807948 | G | A | 9 | 0.6126 | 0.015 |

… (231 more rows in the original file)
