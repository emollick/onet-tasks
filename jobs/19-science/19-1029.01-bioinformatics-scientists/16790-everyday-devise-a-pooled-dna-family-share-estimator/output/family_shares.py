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
        s.text(f"Intervals: {100 * mk['cover']:.0f}% of the known shares lie inside their 95% limits. The known shares themselves carry a preparation error, which the limits do not include.")
        s.r += 1
        T, E = 100 * mk["true"], 100 * mk["est"]
        for nm, X in (("Known share, %", T), ("Estimated share, %", E), ("Error, points", E - T), ("Lower 95% limit, %", 100 * mk["lo"]), ("Upper 95% limit, %", 100 * mk["hi"])):
            s.text(nm, bold=True, size=12)
            er = nm.startswith("Error")
            s.table(["Pool"] + fam + (["RMSE", "Largest error"] if er else []), [[p] + list(X[i]) + ([each[i]["rmse"], each[i]["max"]] if er else []) for i, p in enumerate(mk["ids"])],
                    [None] + [("+0.0;-0.0;0.0" if er else P1)] * K + [P2, P2], height=32 if er else None)

    # Survival
    if sv:
        s = Sheet(wb, "Survival", f"Family survival from day 1 to day {sv['last']:g}, percent",
                  "For one tank: (family share x live count) / (day 1 share x number stocked). The mean, standard deviation (SD) and tank columns are the observed tanks. The 95% limits are for the mean and "
                  f"cover error in the shares, the sampling of animals and tank-to-tank variation (estimated at {100 * sv['s_tank']:.0f}% of a family's survival). Live counts are taken as exact. Shaded rows are the {n_sel} families ranked highest at the lowest salinity.",
                  [10, 12, 12, 11, 8, 12, 10, 10, 10] + [10] * max(len(x["tanks"]) for x in sv["by"].values()) + [15])
        blocks = []
        kept = set(sv["by"][min(sv["by"])]["table"].family[:n_sel])
        for z in sorted(sv["by"]):
            x = sv["by"][z]
            d = x["table"]
            s.text(f"{z:g} ppt   (all families together: {100 * x['total']:.2f}%)", bold=True, size=12)
            top = s.table(["Family", "Dam", "Sire", "Day 1 share %", "Rank", "Mean survival %", "SD of tanks", "95% low", "95% high"] + [f"Tank {t}" for t in x["tanks"]] + [f"Chance of being in top {n_sel}"],
                          [[r.family, r.dam, r.sire, 100 * r.day1_share, r["rank"], 100 * r["mean"], 100 * r.sd, 100 * r.low95, 100 * r.high95] + [100 * r["tank " + t] for t in x["tanks"]] + [r.p_top] for _, r in d.iterrows()],
                          [None, None, None, P1, "0", P2, P2, P2, P2] + [P2] * len(x["tanks"]) + ["0.0%"], height=32, fills=lambda i, j: PALE if d.family[i] in kept else None)
            blocks.append((z, top))
            if "ratio" in x:
                s.r -= 1
                s.text(f"Rank {n_sel} ({x['f4']}) to rank {n_sel + 1} ({x['f5']}): {x['ratio']:.2f} times, 95% interval {x['ratio_ci'][0]:.2f} to {x['ratio_ci'][1]:.2f}.")
                if "without" in x:
                    s.text(without_text(x))
                s.r += 1
        # chart data in family order, kept beside the tables
        zs, c0 = sorted(sv["by"]), s.span + 3
        ws = s.ws
        r0 = blocks[0][1]
        ws.cell(r0, c0, "Chart data").font = Font(name=FONT, bold=True, color="777777")
        order = list(sv["by"][zs[0]]["table"].family)
        for i, f in enumerate(order, 1):
            ws.cell(r0 + i, c0, f).font = Font(name=FONT, color="777777")
        for q, z in enumerate(zs, 1):
            ws.cell(r0, c0 + q, f"{z:g} ppt").font = Font(name=FONT, bold=True, color="777777")
            t = sv["by"][z]["table"].set_index("family")["mean"]
            for i, f in enumerate(order, 1):
                c = ws.cell(r0 + i, c0 + q, float(100 * t[f]))
                c.number_format, c.font = P2, Font(name=FONT, color="777777")
        pal = ["C8553D", "2F7F93", "8A8A8A", "E0A030"]
        ws.print_area = f"A1:{get_column_letter(s.span)}{s.r + 16 * ((len(zs) + 1) // 2)}"
        ws.page_setup.fitToHeight = 1
        for q, z in enumerate(zs, 1):
            ch = BarChart()
            ch.type, ch.style, ch.height, ch.width = "col", 10, 7, 11.8
            ch.title = f"Mean survival %, {z:g} ppt"
            ch.add_data(Reference(ws, min_col=c0 + q, min_row=r0, max_row=r0 + K), titles_from_data=True)
            ch.set_categories(Reference(ws, min_col=c0, min_row=r0 + 1, max_row=r0 + K))
            ch.series[0].graphicalProperties.solidFill = pal[(q - 1) % 4]
            ch.legend, ch.gapWidth = None, 50
            ch.x_axis.delete = ch.y_axis.delete = False
            ch.y_axis.number_format = "0"
            ws.add_chart(ch, f"{get_column_letter(1 if q % 2 else 7)}{s.r + 16 * ((q - 1) // 2)}")

        t = D["tanks"]
        s = Sheet(wb, "Survival by tank", "Survival of each family in each tank at every stage sampled", "Limits for one tank cover error in the shares and the sampling of animals.",
                  [8, 12, 7, 13, 9, 12, 11, 12, 12, 12, 10, 10])
        top = s.table(["Tank", "Salinity, ppt", "Day", "Pool", "Family", "Day 1 share %", "Share %", "Stocked day 1", "Live count", "Survival %", "95% low", "95% high"],
                      [[r.tank, r.salinity_ppt, r.day, r.pool, r.family, 100 * r.day1_share, 100 * r.share, r.stocked, r.live_count, 100 * r.survival, 100 * r.low95, 100 * r.high95] for r in t.itertuples()],
                      [None, "0", "0", None, None, P2, P2, "#,##0", "#,##0", P2, P2, P2], height=32)
        s.ws.freeze_panes = s.ws.cell(top + 1, 1)
        s.ws.auto_filter.ref = f"A{top}:L{top + len(t)}"
        s.ws.print_title_rows = f"{top}:{top}"

    # Checks
    s = Sheet(wb, "Checks", "Checks on the data and the fit", None, [14, 14, 14, 16, 18, 18, 18])
    s.text("Pools", bold=True, size=12)
    s.text("Overdispersion is noise between loci beyond read sampling (0 = none). Interval width is the average over families, in points.")
    s.table(["Pool", "Tank", "Stage", "Reads per locus", "Loci with reads", "Overdispersion", "Mean interval width"], D["qc"].values.tolist(), [None, None, None, "0", "0", "0.0000", P1], height=32)
    s.text("Parentage", bold=True, size=12)
    s.text("Each parent was replaced in turn by every other genotyped animal. A positive change means that the listed parents fit better than the best alternative; below -25 the crosses should be checked.")
    s.table(["Family", "Dam", "Sire", "Role replaced", "Best alternative", "Change in misfit"], D["ped"].values.tolist(), [None] * 5 + ["+0;-0;0"], height=18)
    s.text("Parental genotypes that differ from the VCF call", bold=True, size=12)
    s.text("Dosage is the number of alternate alleles used. Fractions are averages over the possible genotypes where the reads do not settle the matter.")
    if len(D["changes"]):
        s.table(["Locus", "Parent", "VCF call", "GQ", "Ref reads", "Alt reads", "Dosage used"], D["changes"].values.tolist(), [None, None, None, None, "0", "0", P2])
    else:
        s.text("None.")
        s.r += 1
    s.text("Settings", bold=True, size=12)
    s.text(f"Loci {D['n_loci']}; bootstrap resamples {a.boot}; random seed {a.seed}; spread of allele bias between loci {D['tau']:.2f} (log odds, SD); broodstock overdispersion {D['rho_b']:.4f}; read error {ERR}.")

    s = Sheet(wb, "Loci", "Allele bias at each locus", "Alternate reads as a fraction of all reads in heterozygous broodstock; 0.50 means no bias.", [13, 15, 13, 7, 7, 16, 18, 9])
    top = s.table(["Locus", "Chromosome", "Position", "Ref", "Alt", "Heterozygous broodstock", "Alt fraction in heterozygotes", "s.e."], D["loci"].values.tolist(), [None, None, "0", None, None, "0.0", "0.000", "0.000"], height=32)
    s.ws.freeze_panes = s.ws.cell(top + 1, 1)
    s.ws.print_title_rows = f"{top}:{top}"
    wb.save(path)


def main():
    ap = argparse.ArgumentParser(description="Estimate family shares in pooled samples from SNP allele counts and parental genotypes, and family survival by tank.")
    ap.add_argument("--vcf", required=True, help="broodstock VCF with allele depths (AD); may be .gz")
    ap.add_argument("--counts", required=True, help="pool allele counts, CSV")
    ap.add_argument("--samples", required=True, help="sample sheet, XLSX with Crosses, Pools and Mocks tabs")
    ap.add_argument("--out", required=True, help="results workbook to write, XLSX")
    ap.add_argument("--title", default="", help="title for the Summary sheet")
    ap.add_argument("--select", type=int, default=4, help="number of families to retain (default 4)")
    ap.add_argument("--boot", type=int, default=2000, help="bootstrap resamples (default 2000)")
    ap.add_argument("--seed", type=int, default=1, help="random seed; the same seed repeats the same limits (default 1)")
    args = ap.parse_args()
    for f in (args.vcf, args.counts, args.samples):
        if not os.path.exists(f):
            stop(f"file not found: {f}")
    if args.boot < 100:
        stop("--boot must be at least 100")
    if args.select < 1:
        stop("--select must be at least 1")
    D = analyse(args)
    try:
        write_workbook(D, args.out)
    except PermissionError:
        stop(f"cannot write {args.out}; is it open in Excel?")
    if D["mock"]:
        m = D["mock"]["all"]
        print(f"mock pools: RMSE {m['rmse']:.2f}, largest error {m['max']:.2f} points, highest absent family {m['absent']:.2f}%")
    if D["surv"]:
        for z, x in D["surv"]["by"].items():
            print(f"{z:g} ppt: highest survival to day {D['surv']['last']:g}: " + ", ".join(f"{r.family} {100 * r['mean']:.2f}%" for _, r in x["table"].head(args.select).iterrows()))
    print("wrote " + args.out)
    return D


if __name__ == "__main__":
    main()
