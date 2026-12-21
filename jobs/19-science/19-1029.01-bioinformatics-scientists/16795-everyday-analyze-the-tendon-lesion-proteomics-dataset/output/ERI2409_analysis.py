"""ERI-2409: lesion versus adjacent normal tendon, following analysis plan v1.2.

Usage:  python ERI2409_analysis.py <inputs folder> <output folder>
Writes the result tables as CSV. Needs numpy, pandas, scipy, openpyxl.
"""
import os
import sys
import numpy as np
import pandas as pd
from scipy import optimize, special, stats

BLOOD = ["HBA1", "HBB", "HBD", "CA1"]          # plan section 6
MIN_PAIRS, LFC_CUT, ALPHA = 9, 1.0, 0.05       # plan sections 4 and 5
RHO = 0.01                                     # cameraPR default inter-gene correlation


# ---------------------------------------------------------------- statistics
def bh(p):
    """Benjamini-Hochberg adjusted P values."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty_like(q)
    out[o] = np.minimum(q, 1)
    return out


def fit_f_dist(s2, df):
    """Prior variance and prior df, moment estimator of Smyth 2004 (limma fitFDist)."""
    z = np.log(np.maximum(s2, 1e-5 * np.median(s2)))
    e = z - special.digamma(df / 2) + np.log(df / 2)
    m = e.mean()
    v = ((e - m) ** 2).sum() / (len(e) - 1) - special.polygamma(1, df / 2).mean()
    if v <= 0:
        return np.exp(m), np.inf
    half = optimize.brentq(lambda t: special.polygamma(1, t) - v, 1e-8, 1e8)
    return np.exp(m + special.digamma(half) - np.log(half)), 2 * half


def limma_paired(E, genes, participants, covariate=None, prior=fit_f_dist):
    """Per protein OLS: participant + region (+ covariate), then eBayes moderation.

    E has columns <participant>_L and <participant>_N. Missing values are dropped.
    """
    cols = [p + "_L" for p in participants] + [p + "_N" for p in participants]
    n = len(participants)
    parts = [np.r_[np.ones(n), np.zeros(n)][:, None]]
    if covariate is not None:
        parts.append(covariate[cols].to_numpy()[:, None])
    M = np.hstack(parts + [np.vstack([np.eye(n)] * 2)])
    rows = []
    for g in genes:
        y = E.loc[g, cols].to_numpy()
        ok = ~np.isnan(y)
        A = M[ok]
        A = A[:, (A != 0).any(axis=0)]
        b, _, rank, _ = np.linalg.lstsq(A, y[ok], rcond=None)
        assert rank == A.shape[1]
        df = ok.sum() - rank
        s2 = ((y[ok] - A @ b) ** 2).sum() / df
        rows.append((b[0], np.linalg.inv(A.T @ A)[0, 0] ** 0.5, s2, df))
    r = pd.DataFrame(rows, index=genes, columns=["lfc", "u", "s2", "df"])
    s0, d0 = prior(r.s2.to_numpy(), r.df.to_numpy())
    s2post = s0 if np.isinf(d0) else (d0 * s0 + r.df * r.s2) / (d0 + r.df)
    df_total = np.minimum(r.df + d0, r.df.sum())
    se = r.u * s2post ** 0.5
    r["t"] = r.lfc / se
    r["p"] = 2 * stats.t.sf(r.t.abs(), df_total)
    r["q"] = bh(r.p)
    half = stats.t.ppf(0.975, df_total) * se
    r["lo"], r["hi"] = r.lfc - half, r.lfc + half
    r.attrs = {"prior_var": float(s0), "prior_df": float(d0)}
    return r


def camera_pr(t, first_gene, sets):
    """Competitive gene-set test on moderated t (cameraPR, fixed correlation, G-2 df)."""
    G, rows = len(t), []
    for name, members in sets.items():
        hit = first_gene[t.index].isin(members).to_numpy()
        m1, m2 = hit.sum(), (~hit).sum()
        delta = G / m2 * (t[hit].mean() - t.mean())
        v = ((G - 1) * t.var(ddof=1) - delta ** 2 * m1 * m2 / G) / (G - 2)
        T = delta / np.sqrt(v * ((1 + (m1 - 1) * RHO) / m1 + 1 / m2))
        rows.append((name, len(set(members)), m1, T, 2 * stats.t.sf(abs(T), G - 2)))
    r = pd.DataFrame(rows, columns=["set", "size", "n", "T", "p"]).set_index("set")
    r["q"] = bh(r.p)
    return r


# ---------------------------------------------------------------- analysis
def run(folder):
    f = lambda n: os.path.join(folder, n)
    raw = pd.read_csv(f("report.gg_matrix.tsv"), sep="\t", keep_default_na=False)
    meta = pd.read_excel(f("ERI2409_sample_sheet.xlsx"), sheet_name="Runs")
    sets, set_desc = {}, {}
    with open(f("tendon_gene_sets_v3.gmt")) as fh:
        for line in fh:
            name, text, *genes = line.rstrip("\n").split("\t")
            sets[name], set_desc[name] = [g for g in genes if g], text

    X = raw.iloc[:, 3:].apply(pd.to_numeric)
    X.columns = [c.split("\\")[-1] for c in X.columns]
    X.index = raw["Genes"]
    info = raw.set_index("Genes")[["N.Sequences", "N.Proteotypic.Sequences"]]
    assert set(X.columns) == set(meta["Run file"])
    is_cont = X.index.str.startswith("Cont_")
    n_cont = int(is_cont.sum())
    X, info = X[~is_cont], info[~is_cont]
    L = np.log2(X)

    # run quality and exclusions (section 3)
    meta = meta.set_index("Run file").loc[X.columns]
    meta["groups"] = L.notna().sum()
    meta["pool"] = meta["Region"] == "Pool"
    latest = meta.groupby("Sample ID")["Injection"].transform("max")
    meta["superseded"] = ~meta["pool"] & (meta["Injection"] < latest)
    study = meta[~meta["pool"] & ~meta["superseded"]]
    median_groups = study["groups"].median()
    failed = study.index[study["groups"] < 0.6 * median_groups]
    failed_pairs = set(study.loc[failed, "Participant"])
    keep = study[~study["Participant"].isin(failed_pairs)]
    meta["failed"] = meta.index.isin(failed)
    meta["kept"] = meta.index.isin(keep.index)

    cv = {}
    for b in sorted(meta["Prep batch"].unique()):
        Z = L[meta.index[meta["pool"] & (meta["Prep batch"] == b)]].dropna()
        Z = 2 ** (Z - Z.median() + Z.median().mean())
        cv[b] = 100 * Z.std(axis=1, ddof=1) / Z.mean(axis=1)

    # normalization and filter (section 4); one constant is added back to keep the scale
    E = L[keep.index]
    complete = E.dropna().index
    centre = E.loc[complete].median()
    E = E - centre + centre.mean()
    E.columns = keep["Sample ID"].to_list()
    people = sorted(keep["Participant"].unique())
    les, nor = E[[p + "_L" for p in people]], E[[p + "_N" for p in people]]
    D = pd.DataFrame(les.to_numpy() - nor.to_numpy(), index=E.index, columns=people)
    pairs = D.notna().sum(axis=1)
    tested = pairs.index[pairs >= MIN_PAIRS]
    blood = E.loc[BLOOD].mean()

    # models (sections 5 and 6)
    pri = limma_paired(E, tested, people)
    adj = limma_paired(E, tested, people, blood)
    first = pd.Series({g: g.split(";")[0] for g in E.index})
    res = pd.DataFrame({"pairs": pairs[tested], "lfc": pri.lfc, "lo": pri.lo, "hi": pri.hi,
                        "t": pri.t, "p": pri.p, "q": pri.q,
                        "adj_lfc": adj.lfc, "adj_p": adj.p, "adj_q": adj.q})
    res["nseq"], res["nprot"] = info["N.Sequences"], info["N.Proteotypic.Sequences"]
    res["sets"] = ["; ".join(k for k, s in sets.items() if first[g] in s) for g in res.index]
    res["da"] = (res.q < ALPHA) & (res.lfc.abs() >= LFC_CUT)
    res["retained"] = res.da & (np.sign(res.lfc) == np.sign(res.adj_lfc)) & (res.adj_q < ALPHA)

    # PRM selection (section 9)
    bloody = set(sets["ERYTHROCYTE"]) | set(sets["BLOOD_PLASMA"])
    res["in_blood_set"] = [first[g] in bloody for g in res.index]
    res = res.sort_values("p")
    ok = res.retained & (res.pairs >= 12) & (res.nprot >= 3) & ~res.in_blood_set
    res["prm_rank"] = ok.cumsum().where(ok)

    # single-region proteins (section 7)
    nl, nn = les.notna().sum(axis=1), nor.notna().sum(axis=1)
    single = pd.DataFrame({"lesion": nl, "normal": nn, "pairs": pairs, "nprot": info["N.Proteotypic.Sequences"]})
    single = single[(pairs < MIN_PAIRS) & (((nl >= 9) & (nn <= 2)) | ((nn >= 9) & (nl <= 2)))]

    gs = camera_pr(pri.t, first, sets).join(camera_pr(adj.t, first, sets)[["T", "p", "q"]].add_prefix("adj_"))
    member = {k: [g for g in tested if first[g] in s] for k, s in sets.items()}
    gs.insert(0, "desc", pd.Series(set_desc))
    gs["mean_lfc"] = pd.Series({k: res.loc[m, "lfc"].mean() for k, m in member.items()})
    gs["mean_adj_lfc"] = pd.Series({k: res.loc[m, "adj_lfc"].mean() for k, m in member.items()})
    return dict(meta=meta, median_groups=median_groups, cv=cv, E=E, D=D, people=people, blood=blood,
                complete=complete, tested=tested, pri=pri, adj=adj, res=res, single=single, gs=gs,
                sets=sets, member=member, first=first, n_cont=n_cont, n_groups=len(X), info=info)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    out = run(sys.argv[1])
    os.makedirs(sys.argv[2], exist_ok=True)
    for key, name in [("meta", "run_qc"), ("res", "proteins"), ("single", "single_region"), ("gs", "gene_sets")]:
        out[key].to_csv(os.path.join(sys.argv[2], name + ".csv"))
