# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ERI2409\_analysis.py

[Open the file](output/ERI2409_analysis.py) · Python code, 8 KB

```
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
```

## ERI2409\_figures.pdf

[Open the file](output/ERI2409_figures.pdf) · PDF, 127 KB

```
--- page 1 of 6 ---
POOL1
PT03_L
PT04_L (1st)
PT02_L
PT01_N
PT06_L
PT02_N
PT04_N
POOL2
PT01_L
PT05_L
PT06_N
PT07_N
PT07_L
PT05_N
PT03_N
POOL3
PT04_L (2nd)
POOL4
PT13_N
PT08_N
PT11_N
PT11_L
PT14_N
PT09_L
PT14_L
POOL5
PT13_L
PT08_L
PT12_N
PT12_L
PT10_N
PT10_L
PT09_N
POOL6
0
200
400
600
800
1000
1200
Protein groups quantified
Batch 1
Batch 2
A
Lesion
Adjacent normal
Pool
Not used in comparisons
Pass threshold (697)
Batch 1
Batch 2
0
5
10
15
20
25
30
CV across three pools (%)
11.6
11.4
B

--- page 2 of 6 ---
−10
0
10
20
PC1 (22% of variance)
−10
−5
0
5
10
PC2 (9% of variance)
A
03
02
01
06
02
04
01
05
06
07
07
05
03
04
13
08
11
11
14
14
13
08
12
12
10
10
−10
0
10
20
PC1
18
19
20
21
22
23
Blood index (mean log2 intensity)
r = 0.97
B
Lesion
Adjacent normal
Batch 1
Batch 2
Same patient

--- page 3 of 6 ---
−2
−1
0
1
2
log2 fold change, lesion vs adjacent normal
0
2
4
6
8
10
12
−log10 P
adjusted P = 0.05
Changed, retained after blood adjustment (36)
Changed, not retained: red cell, plasma or myeloid (35)
Changed, not retained: other (5)
Not called (991)
CLEC3A
HAPLN1 ACAN
THBS4
MMP3
CHAD
PRG4
TNC
COL2A1
THBS1
COL11A1
TNXB
POSTN
TIMP1
FN1
CLEC3B
CHI3L1
FNDC1
HTRA1
S100B SPP1
TIMP3
FGA
COL3A1
HBB
HBA1
C9
PLOD2
FABP4 MATN4
CFD
TPPP3
CRYAB
CA1

--- page 4 of 6 ---
−2
−1
0
1
2
log2 fold change, primary model
−2
−1
0
1
2
log2 fold change, blood-adjusted model
Changed, retained after blood adjustment (36)
Changed, not retained: red cell, plasma or myeloid (35)
Changed, not retained: other (5)
Not called (991)
Same fold change in both models
CLEC3A
THBS4
MMP3
ACAN
HAPLN1
COL2A1
HTRA1
FNDC1
TNC
THBS1
COL5A2
PLOD2
FABP4
MATN4
CFD
TPPP3
CRYAB
HBB
HBA1
CA1
EPB41
SPTA1
C9
FGA
TIMP3
CLEC3B
COL3A1
MNDA

--- page 5 of 6 ---
Blood index
Adjacent normal
Lesion
01
02
03
04
05
06
07
08
10
11
12
13
14
01
02
03
04
05
06
07
08
10
11
12
13
14
Patient
HAPLN1
ACAN
TNC
COL2A1
THBS1
COL11A1
POSTN
TIMP1
FN1
CHI3L1
FNDC1
HTRA1
S100B
CLEC3A
THBS4
MMP3
CHAD
PRG4
TNXB
CLEC3B
−2
−1
0
1
2
log2 intensity relative to
protein mean
20
22
Blood index (log2)

--- page 6 of 6 ---
Figure legends
Figure 1. Run quality.
(A) Protein groups quantified in each of the 35 runs, in acquisition order, after removing contaminants. The
dashed line is the pass threshold, 60% of the median of the 28 study runs (one run per biopsy). Hatched runs
were not used in comparisons: the first injection of PT04_L (spray failure, replaced by the second injection),
PT09_N (below the threshold) and PT09_L (its partner failed). (B) Coefficient of variation (CV) of protein
groups seen in all three pooled digests of a batch. Boxes show median and quartiles, whiskers extend to 1.5
times the interquartile range, outliers are not drawn. Numbers are medians.
Figure 2. Blood content is the largest source of variation between biopsies.
(A) Principal component analysis of the 26 retained biopsies, using the 817 protein groups quantified in all of
them. Numbers are patient numbers and lines join the two biopsies of one patient. (B) The first component
against the blood index, the mean log2 intensity of HBA1, HBB, HBD and CA1. r, Pearson correlation.
Figure 3. Proteins that differ between lesion and adjacent normal tendon.
Each point is one of 1067 protein groups tested in up to 13 patients. Positive values are higher in the lesion.
Dashed lines mark the calling thresholds: adjusted P < 0.05 and a twofold change in either direction. Colors
show whether a changed protein stayed significant after adjustment for blood content. Labels mark the 20
proteins selected for the targeted assay and selected others.
Figure 4. Effect of adjusting for blood content.
Fold change for each tested protein group before (x axis) and after (y axis) adding the blood index to the
model. Points on the dashed line are unchanged by the adjustment. Points near the horizontal zero line have no
remaining difference once blood content is accounted for. Colors as in Figure 3.
Figure 5. The 20 proteins selected for the targeted assay.
Normalized log2 intensity in each biopsy, relative to the mean of that protein across the 26 biopsies. Proteins
higher in the lesion are above the gap and those lower in the lesion below it, each in order of primary P value.
The top strip shows the blood index of each biopsy. Gray, not quantified. The color scale is capped at 2 in
either direction.
```

## ERI2409\_methods\_results.docx

[Open the file](output/ERI2409_methods_results.docx) · Word document, 39 KB

#### Methods

**Samples and mass spectrometry.** Fourteen adults having surgery for chronic patellar tendinopathy each gave two biopsies of the same tendon: one from the lesion and one from normal-appearing tendon at least 10 mm from the lesion edge (adjacent normal). Proteins were extracted in guanidine with bead beating and digested with Lys-C and trypsin, with both biopsies of a patient on the same plate. Peptides (200 ng) were measured on a timsTOF HT in dia-PASEF mode (60 samples per day), in random order within each plate. A pooled digest was run at the start, middle and end of each plate. Data were searched with DIA-NN 2.2.0 (library-free, match-between-runs) against reviewed human UniProt sequences (release 2025_03) and common contaminants, at a 1% false discovery rate for precursors and protein groups. “Protein” below means a DIA-NN gene group.

**Run quality and normalization.** Contaminants were removed. A run failed if it had fewer than 60% of the median number of proteins per study run, and a failed run removed both biopsies of that patient. Intensities were log2-transformed and each run was centered on the median of the proteins quantified in every retained run. A protein was tested if both biopsies were quantified in at least nine patients. Missing values were not filled in.

**Comparison of lesion and adjacent normal.** Each protein was compared within patients using a linear model with terms for patient and region and limma-type empirical Bayes moderation, which stabilizes the variance estimate of each protein by borrowing information from all the others. *P* values were adjusted for multiple testing (Benjamini-Hochberg). A protein was called differentially abundant at adjusted *P* \< 0.05 and at least a twofold change in either direction.

**Adjustment for blood.** Lesions are more vascular and bleed more at biopsy, so a sensitivity analysis added the blood content of each biopsy to the model. This “blood index” was the mean log2 intensity of four red cell proteins (HBA1, HBB, HBD and CA1). A differentially abundant protein was “retained” if it changed in the same direction with adjusted *P* \< 0.05 after this adjustment. The unadjusted comparison is the primary result.

**Protein groups and software.** Thirteen predefined gene sets were tested with a competitive test (the cameraPR method, inter-gene correlation 0.01), which asks whether the proteins in a set shift more than all other tested proteins. Analyses were run in Python 3.13.18 (NumPy 2.5.3, pandas 3.0.5, SciPy 1.18.1) with the limma and cameraPR calculations written from their published methods.

**Selection for targeted mass spectrometry.** Proteins were eligible if they were differentially abundant and retained after blood adjustment, quantified in both biopsies of at least 12 patients, represented by at least three peptides unique to the protein, and not in the red cell or plasma gene sets. Eligible proteins were ranked by primary *P* value and the first 20 were selected.

#### Results

**Data quality.** One adjacent normal biopsy (patient 9) was too small for a full injection (about 60 ng) and yielded 445 proteins against a median of 1,162, so this patient was excluded. One lesion run with a spray failure was replaced by its reinjection. The comparison therefore covers 13 patients (8 men and 5 women, median age 38 years, range 26 to 46). Median variation between pooled digests was 11.6% and 11.4% in the two batches (Figure 1). Of 1,262 proteins detected, 1,067 were tested.

**Blood is the largest source of variation.** The blood index was higher in the lesion in 12 of 13 patients, by 3.1-fold on average, and closely followed the main axis of variation between biopsies (r = 0.97, Figure 2). In total 76 proteins differed, 62 higher and 14 lower in the lesion (Figure 3). Of the 62 increases, 36 were red cell, plasma or myeloid (white cell) proteins, and only one of these, fibrinogen alpha chain (FGA), was retained after adjustment (Table 1, Figure 4). More than half of the apparent increases in the lesion therefore follow blood content. In all, 36 of the 76 proteins were retained, 26 higher and 10 lower.

**Table 1.** Differentially abundant proteins by type, and number retained after adjustment for blood.

| **Protein type**                     | **Higher in lesion** | **Retained** | **Lower in lesion** | **Retained** |
|--------------------------------------|----------------------|--------------|---------------------|--------------|
| Red cell proteins                    | 14                   | 0            | 0                   | 0            |
| Plasma proteins                      | 13                   | 1            | 0                   | 0            |
| Myeloid (white cell) proteins        | 9                    | 0            | 0                   | 0            |
| Matrix proteins and their regulators | 23                   | 22           | 8                   | 7            |
| Other                                | 3                    | 3            | 6                   | 3            |
| **Total**                            | **62**               | **26**       | **14**              | **10**       |

**The matrix is remodeled, with several cartilage-associated proteins increased.** Most retained proteins (29 of 36) belong to the extracellular matrix. The lesion had more aggrecan (ACAN, 4.5-fold), its link protein HAPLN1 (3.4-fold), collagens II and XI (COL2A1, 3.3-fold; COL11A1, 2.6-fold), tenascin-C (TNC, 3.5-fold), periostin (POSTN, 3.2-fold), the protease HTRA1 (4.0-fold), fibronectin (FN1, 2.1-fold) and collagen III (COL3A1, 2.1-fold). It had less MMP3 (4.6-fold lower), CLEC3A (3.5-fold), lubricin (PRG4, 3.5-fold), thrombospondin-4 (THBS4, 3.4-fold), chondroadherin (CHAD, 3.0-fold) and tenascin-X (TNXB, 2.9-fold). The shift is not uniformly toward cartilage, since CLEC3A, CHAD and lubricin are also cartilage proteins. Neither chain of collagen I, the main tendon collagen, showed a clear change (COL1A1, 1.2-fold, adjusted *P* = 0.14; COL1A2, 1.1-fold, adjusted *P* = 0.55).

**Proteins seen mostly in one region.** Seven proteins were quantified too rarely in one region to be tested. IBSP, MMP13, TNFAIP6, COL10A1 and CD59 were seen mainly in lesions, and MYOC and ALDH1A1 mainly in adjacent normal tendon. Each was identified from only one or two peptides.

**Groups of proteins.** Before and after blood adjustment, the four matrix sets, the secretory pathway and the ribosome were higher in the lesion, and mitochondrial respiratory chain and striated muscle proteins were lower. The respiratory chain shift was modest but consistent: all 23 proteins tested were lower, by 35% on average. The red cell, plasma and myeloid sets were higher only before adjustment (myeloid, adjusted *P* = 0.07 after adjustment). These data therefore do not show a white cell increase separate from bleeding.

**Interpretation.** Failing the blood adjustment does not prove that a protein comes from blood. Adjustment widened confidence intervals by about 70%, and five proteins that were not retained (PLOD2 higher; FABP4, MATN4, TPPP3 and CFD lower) kept 71 to 88% of their log2 fold change. Because new vessels are part of the lesion, the adjustment may also remove some real biology. Equal amounts of peptide were loaded, so all values are shares of total protein, not amounts per milligram of tissue. The comparison tissue came from the same diseased tendon, not from healthy donors. The 20 top-ranked eligible proteins were selected for confirmation by targeted mass spectrometry (Figure 5).

## ERI2409\_results.xlsx

[Open the file](output/ERI2409_results.xlsx) · Excel workbook, 193 KB

**Sheet: Run QC**

| Run QC and inclusion |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pass threshold: 696.9 protein groups, 60% of the median (1161.5) of the 28 study runs (one per biopsy, pools not counted). 11 contaminant groups were removed before counting. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Included in comparisons: 26 runs from 13 patients. PT09 is left out because PT09\_N failed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Median CV across the three pools: batch 1, 11.6% (1107 protein groups); batch 2, 11.4% (1162 protein groups). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run file | Sample | Patient | Region | Status | Reason | Batch | Run order | Acquired | Injection | On column (ng) | Visual blood (0-3) | Precursors | Protein groups | % of study-run median | QC result |
| 20251202\_ERI2409\_B1\_01\_POOL1\_S1-A1\_1\_4392.d | POOL1 |   | Pool | Pool | Technical precision only | 1 | 1 | 2025-12-02 | 1 | 200 |   | 9787 | 1147 | 0.9875 | n/a |
| 20251202\_ERI2409\_B1\_02\_PT03\_L\_S1-A2\_1\_4393.d | PT03\_L | PT03 | Lesion | Included |   | 1 | 2 | 2025-12-02 | 1 | 200 | 2 | 10081 | 1147 | 0.9875 | Pass |
| 20251202\_ERI2409\_B1\_03\_PT04\_L\_S1-A3\_1\_4394.d | PT04\_L | PT04 | Lesion | Excluded | Spray dropout, replaced by the reinjection | 1 | 3 | 2025-12-02 | 1 | 200 | 1 | 577 | 260 | 0.2238 | Replaced |
| 20251202\_ERI2409\_B1\_04\_PT02\_L\_S1-B1\_1\_4395.d | PT02\_L | PT02 | Lesion | Included |   | 1 | 4 | 2025-12-02 | 1 | 200 | 1 | 10214 | 1184 | 1.0194 | Pass |
| 20251202\_ERI2409\_B1\_05\_PT01\_N\_S1-B2\_1\_4396.d | PT01\_N | PT01 | Adjacent normal | Included |   | 1 | 5 | 2025-12-02 | 1 | 200 | 1 | 10435 | 1160 | 0.9987 | Pass |
| 20251202\_ERI2409\_B1\_06\_PT06\_L\_S1-B3\_1\_4397.d | PT06\_L | PT06 | Lesion | Included |   | 1 | 6 | 2025-12-02 | 1 | 200 | 0 | 10371 | 1173 | 1.0099 | Pass |
| 20251202\_ERI2409\_B1\_07\_PT02\_N\_S1-C1\_1\_4398.d | PT02\_N | PT02 | Adjacent normal | Included |   | 1 | 7 | 2025-12-02 | 1 | 200 | 0 | 8047 | 1028 | 0.8851 | Pass |
| 20251202\_ERI2409\_B1\_08\_PT04\_N\_S1-C2\_1\_4399.d | PT04\_N | PT04 | Adjacent normal | Included |   | 1 | 8 | 2025-12-02 | 1 | 200 | 0 | 10328 | 1198 | 1.0314 | Pass |
| 20251202\_ERI2409\_B1\_09\_POOL2\_S1-C3\_1\_4400.d | POOL2 |   | Pool | Pool | Technical precision only | 1 | 9 | 2025-12-02 | 1 | 200 |   | 11048 | 1207 | 1.0392 | n/a |
| 20251202\_ERI2409\_B1\_10\_PT01\_L\_S1-D1\_1\_4401.d | PT01\_L | PT01 | Lesion | Included |   | 1 | 10 | 2025-12-02 | 1 | 200 | 3 | 10618 | 1186 | 1.0211 | Pass |
| 20251202\_ERI2409\_B1\_11\_PT05\_L\_S1-D2\_1\_4402.d | PT05\_L | PT05 | Lesion | Included |   | 1 | 11 | 2025-12-02 | 1 | 200 | 2 | 11285 | 1231 | 1.0598 | Pass |
| 20251202\_ERI2409\_B1\_12\_PT06\_N\_S1-D3\_1\_4403.d | PT06\_N | PT06 | Adjacent normal | Included |   | 1 | 12 | 2025-12-02 | 1 | 200 | 0 | 10152 | 1165 | 1.003 | Pass |
| 20251202\_ERI2409\_B1\_13\_PT07\_N\_S1-E1\_1\_4404.d | PT07\_N | PT07 | Adjacent normal | Included |   | 1 | 13 | 2025-12-02 | 1 | 200 | 0 | 10603 | 1176 | 1.0125 | Pass |
| 20251202\_ERI2409\_B1\_14\_PT07\_L\_S1-E2\_1\_4405.d | PT07\_L | PT07 | Lesion | Included |   | 1 | 14 | 2025-12-02 | 1 | 200 | 1 | 10100 | 1158 | 0.997 | Pass |
| 20251202\_ERI2409\_B1\_15\_PT05\_N\_S1-E3\_1\_4406.d | PT05\_N | PT05 | Adjacent normal | Included |   | 1 | 15 | 2025-12-02 | 1 | 200 | 1 | 10964 | 1206 | 1.0383 | Pass |
| 20251202\_ERI2409\_B1\_16\_PT03\_N\_S1-F1\_1\_4407.d | PT03\_N | PT03 | Adjacent normal | Included |   | 1 | 16 | 2025-12-02 | 1 | 200 | 0 | 10119 | 1162 | 1.0004 | Pass |
| 20251202\_ERI2409\_B1\_17\_POOL3\_S1-F2\_1\_4408.d | POOL3 |   | Pool | Pool | Technical precision only | 1 | 17 | 2025-12-02 | 1 | 200 |   | 11355 | 1211 | 1.0426 | n/a |
| 20251204\_ERI2409\_B1\_18\_PT04\_L\_R2\_S1-F3\_1\_4409.d | PT04\_L | PT04 | Lesion | Included | Reinjection | 1 | 18 | 2025-12-04 | 2 | 200 | 1 | 10156 | 1177 | 1.0133 | Pass |
| 20251209\_ERI2409\_B2\_01\_POOL4\_S2-A1\_1\_4432.d | POOL4 |   | Pool | Pool | Technical precision only | 2 | 1 | 2025-12-09 | 1 | 200 |   | 11231 | 1216 | 1.0469 | n/a |
| 20251209\_ERI2409\_B2\_02\_PT13\_N\_S2-A2\_1\_4433.d | PT13\_N | PT13 | Adjacent normal | Included |   | 2 | 2 | 2025-12-09 | 1 | 200 | 0 | 9057 | 1110 | 0.9557 | Pass |
| 20251209\_ERI2409\_B2\_03\_PT08\_N\_S2-A3\_1\_4434.d | PT08\_N | PT08 | Adjacent normal | Included |   | 2 | 3 | 2025-12-09 | 1 | 200 | 1 | 9984 | 1167 | 1.0047 | Pass |
| 20251209\_ERI2409\_B2\_04\_PT11\_N\_S2-B1\_1\_4435.d | PT11\_N | PT11 | Adjacent normal | Included |   | 2 | 4 | 2025-12-09 | 1 | 200 | 2 | 10186 | 1159 | 0.9978 | Pass |
| 20251209\_ERI2409\_B2\_05\_PT11\_L\_S2-B2\_1\_4436.d | PT11\_L | PT11 | Lesion | Included |   | 2 | 5 | 2025-12-09 | 1 | 200 | 3 | 10165 | 1157 | 0.9961 | Pass |
| 20251209\_ERI2409\_B2\_06\_PT14\_N\_S2-B3\_1\_4437.d | PT14\_N | PT14 | Adjacent normal | Included |   | 2 | 6 | 2025-12-09 | 1 | 200 | 1 | 8694 | 1079 | 0.929 | Pass |
| 20251209\_ERI2409\_B2\_07\_PT09\_L\_S2-C1\_1\_4438.d | PT09\_L | PT09 | Lesion | Excluded | Run passed, but its pair (PT09\_N) failed | 2 | 7 | 2025-12-09 | 1 | 200 | 1 | 9448 | 1141 | 0.9824 | Pass |
| 20251209\_ERI2409\_B2\_08\_PT14\_L\_S2-C2\_1\_4439.d | PT14\_L | PT14 | Lesion | Included |   | 2 | 8 | 2025-12-09 | 1 | 200 | 3 | 10820 | 1185 | 1.0202 | Pass |
| 20251209\_ERI2409\_B2\_09\_POOL5\_S2-C3\_1\_4440.d | POOL5 |   | Pool | Pool | Technical precision only | 2 | 9 | 2025-12-09 | 1 | 200 |   | 11677 | 1222 | 1.0521 | n/a |
| 20251209\_ERI2409\_B2\_10\_PT13\_L\_S2-D1\_1\_4441.d | PT13\_L | PT13 | Lesion | Included |   | 2 | 10 | 2025-12-09 | 1 | 200 | 1 | 9627 | 1149 | 0.9892 | Pass |
| 20251209\_ERI2409\_B2\_11\_PT08\_L\_S2-D2\_1\_4442.d | PT08\_L | PT08 | Lesion | Included |   | 2 | 11 | 2025-12-09 | 1 | 200 | 3 | 10393 | 1166 | 1.0039 | Pass |
| 20251209\_ERI2409\_B2\_12\_PT12\_N\_S2-D3\_1\_4443.d | PT12\_N | PT12 | Adjacent normal | Included |   | 2 | 12 | 2025-12-09 | 1 | 200 | 1 | 10484 | 1161 | 0.9996 | Pass |
| 20251209\_ERI2409\_B2\_13\_PT12\_L\_S2-E1\_1\_4444.d | PT12\_L | PT12 | Lesion | Included |   | 2 | 13 | 2025-12-09 | 1 | 200 | 2 | 9765 | 1138 | 0.9798 | Pass |
| 20251209\_ERI2409\_B2\_14\_PT10\_N\_S2-E2\_1\_4445.d | PT10\_N | PT10 | Adjacent normal | Included |   | 2 | 14 | 2025-12-09 | 1 | 200 | 1 | 9204 | 1095 | 0.9427 | Pass |
| 20251209\_ERI2409\_B2\_15\_PT10\_L\_S2-E3\_1\_4446.d | PT10\_L | PT10 | Lesion | Included |   | 2 | 15 | 2025-12-09 | 1 | 200 | 1 | 9995 | 1165 | 1.003 | Pass |
| 20251209\_ERI2409\_B2\_16\_PT09\_N\_S2-F1\_1\_4447.d | PT09\_N | PT09 | Adjacent normal | Excluded | Below 697 protein groups (60% of the median) | 2 | 16 | 2025-12-09 | 1 | 60 | 0 | 1655 | 445 | 0.3831 | Fail |
| 20251209\_ERI2409\_B2\_17\_POOL6\_S2-F2\_1\_4448.d | POOL6 |   | Pool | Pool | Technical precision only | 2 | 17 | 2025-12-09 | 1 | 200 |   | 10818 | 1208 | 1.04 | n/a |

… (more columns in the original file)

**Sheet: Proteins**

| All 1,067 tested protein groups, lesion minus adjacent normal |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sorted by primary P value. Positive log2 fold change means higher in the lesion. A log2 fold change of 1 is a doubling and -1 is a halving. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Differentially abundant" needs adjusted P &lt; 0.05 and at least a twofold change: 76 protein groups, 62 higher and 14 lower. 36 are retained after blood adjustment. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blood-adjusted columns are the sensitivity analysis. HBA1, HBB, HBD and CA1 define the blood index, so their adjusted change is near zero by construction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene group | Pairs | Log2 fold change | 95% CI low | 95% CI high | t | P | Adjusted P | Blood-adjusted log2 fold change | Blood-adjusted P | Blood-adjusted adjusted P | Differentially abundant | Retained after blood adjustment | PRM status | Proteotypic peptides | All peptides |
| CLEC3A | 13 | -1.7941 | -2.0123 | -1.5758 | -17.2085 | 0 | 0 | -1.9252 | 0 | 0 | Lower | Yes | Panel 1 | 5 | 5 |
| HAPLN1 | 13 | 1.7736 | 1.5307 | 2.0166 | 15.2826 | 0 | 0 | 1.7007 | 0 | 0 | Higher | Yes | Panel 2 | 13 | 13 |
| ACAN | 13 | 2.1582 | 1.8613 | 2.4551 | 15.2161 | 0 | 0 | 2.1051 | 0 | 0 | Higher | Yes | Panel 3 | 24 | 24 |
| THBS4 | 13 | -1.7807 | -2.0345 | -1.5269 | -14.6872 | 0 | 0 | -1.8214 | 0 | 0 | Lower | Yes | Panel 4 | 25 | 27 |
| MMP3 | 13 | -2.2147 | -2.5619 | -1.8675 | -13.3537 | 0 | 0 | -1.6604 | 0 | 0.0002 | Lower | Yes | Panel 5 | 8 | 9 |
| CHAD | 13 | -1.5608 | -1.8075 | -1.3141 | -13.2445 | 0 | 0 | -1.5386 | 0 | 0.0001 | Lower | Yes | Panel 6 | 13 | 13 |
| PRG4 | 13 | -1.8085 | -2.1077 | -1.5094 | -12.654 | 0 | 0 | -1.5785 | 0 | 0.0003 | Lower | Yes | Panel 7 | 17 | 17 |
| TNC | 13 | 1.8043 | 1.4675 | 2.1411 | 11.213 | 0 | 0 | 1.5135 | 0 | 0.0011 | Higher | Yes | Panel 8 | 61 | 61 |
| COL2A1 | 13 | 1.7369 | 1.4048 | 2.0691 | 10.9455 | 0 | 0 | 2.1239 | 0 | 0 | Higher | Yes | Panel 9 | 6 | 9 |
| THBS1 | 13 | 1.6066 | 1.2914 | 1.9219 | 10.6684 | 0 | 0 | 1.3491 | 0 | 0.0017 | Higher | Yes | Panel 10 | 33 | 34 |
| COL11A1 | 13 | 1.3677 | 1.0989 | 1.6366 | 10.6498 | 0 | 0 | 1.4359 | 0 | 0.0003 | Higher | Yes | Panel 11 | 8 | 11 |
| TNXB | 13 | -1.5455 | -1.8501 | -1.2408 | -10.6189 | 0 | 0 | -1.2627 | 0 | 0.002 | Lower | Yes | Panel 12 | 92 | 94 |
| POSTN | 13 | 1.6823 | 1.334 | 2.0306 | 10.1101 | 0 | 0 | 1.8833 | 0 | 0.0002 | Higher | Yes | Panel 13 | 22 | 22 |
| TIMP1 | 12 | 1.4477 | 1.1429 | 1.7526 | 9.9781 | 0 | 0 | 1.2504 | 0 | 0.0022 | Higher | Yes | Panel 14 | 4 | 4 |
| FN1 | 13 | 1.096 | 0.853 | 1.339 | 9.4404 | 0 | 0 | 1.2644 | 0 | 0.0003 | Higher | Yes | Panel 15 | 57 | 59 |
| CLEC3B | 13 | -1.2388 | -1.5163 | -0.9614 | -9.3457 | 0 | 0 | -0.932 | 0.0003 | 0.011 | Lower | Yes | Panel 16 | 10 | 10 |
| FGA | 13 | 1.2622 | 0.976 | 1.5484 | 9.2311 | 0 | 0 | 0.7961 | 0.0008 | 0.0203 | Higher | Yes | Not eligible: in a blood gene set | 36 | 36 |
| CHI3L1 | 13 | 1.2198 | 0.9375 | 1.5022 | 9.0435 | 0 | 0 | 1.1831 | 0.0001 | 0.003 | Higher | Yes | Panel 17 | 13 | 14 |
| FNDC1 | 13 | 1.7397 | 1.3317 | 2.1478 | 8.9236 | 0 | 0 | 2.1951 | 0 | 0.0001 | Higher | Yes | Panel 18 | 15 | 15 |
| LOXL3 | 13 | 0.9616 | 0.7334 | 1.1898 | 8.82 | 0 | 0 | 0.9515 | 0.0001 | 0.0035 | No |   |   | 3 | 3 |
| TIMP3 | 13 | 1.3747 | 1.0465 | 1.703 | 8.766 | 0 | 0 | 0.9549 | 0.0009 | 0.0235 | Higher | Yes | Not eligible: fewer than 3 proteotypic peptides | 2 | 3 |
| SPP1 | 13 | 1.4092 | 1.0684 | 1.75 | 8.6556 | 0 | 0 | 1.4169 | 0.0001 | 0.003 | Higher | Yes | Not eligible: fewer than 3 proteotypic peptides | 2 | 2 |
| HTRA1 | 13 | 1.9994 | 1.5104 | 2.4884 | 8.5584 | 0 | 0 | 2.2331 | 0 | 0.0011 | Higher | Yes | Panel 19 | 12 | 12 |
| S100B | 13 | 1.0821 | 0.8137 | 1.3505 | 8.4393 | 0 | 0 | 0.9974 | 0.0003 | 0.0084 | Higher | Yes | Panel 20 | 3 | 3 |
| COL3A1 | 13 | 1.0844 | 0.7988 | 1.3699 | 7.9485 | 0 | 0 | 1.3531 | 0 | 0.0006 | Higher | Yes | Reserve 21 | 62 | 64 |
| COL21A1 | 13 | -1.2923 | -1.6374 | -0.9471 | -7.8376 | 0 | 0 | -1.3128 | 0.0002 | 0.0063 | Lower | Yes | Reserve 22 | 5 | 5 |
| COL14A1 | 13 | -1.0531 | -1.3374 | -0.7687 | -7.752 | 0 | 0 | -0.8818 | 0.0012 | 0.0284 | Lower | Yes | Reserve 23 | 61 | 61 |
| MATN3 | 13 | 1.3158 | 0.9597 | 1.6719 | 7.7343 | 0 | 0 | 1.5377 | 0 | 0.0017 | Higher | Yes | Reserve 24 | 4 | 4 |
| C9 | 13 | 1.5137 | 1.1002 | 1.9271 | 7.6631 | 0 | 0 | 0.7283 | 0.0107 | 0.1409 | Higher | No | Not eligible: not retained after blood adjustment | 12 | 12 |
| COL12A1 | 13 | 1.1749 | 0.8532 | 1.4967 | 7.6444 | 0 | 0 | 1.3944 | 0 | 0.0017 | Higher | Yes | Reserve 25 | 103 | 103 |
| VCAN | 13 | 1.2632 | 0.9122 | 1.6143 | 7.5323 | 0 | 0 | 1.3303 | 0.0002 | 0.0063 | Higher | Yes | Reserve 26 | 12 | 12 |
| C1QC | 13 | 1.0499 | 0.7534 | 1.3463 | 7.413 | 0 | 0 | 0.743 | 0.0044 | 0.0846 | Higher | No | Not eligible: not retained after blood adjustment | 4 | 5 |
| CILP2 | 13 | 1.497 | 1.0709 | 1.9231 | 7.3538 | 0 | 0 | 1.4042 | 0.0007 | 0.0198 | Higher | Yes | Reserve 27 | 12 | 12 |
| TF | 13 | 1.2045 | 0.8594 | 1.5496 | 7.306 | 0 | 0 | 0.74 | 0.0086 | 0.1261 | Higher | No | Not eligible: not retained after blood adjustment | 43 | 44 |
| AZU1 | 13 | 1.3804 | 0.9779 | 1.7829 | 7.1787 | 0 | 0 | 0.6777 | 0.0192 | 0.1939 | Higher | No | Not eligible: not retained after blood adjustment | 2 | 2 |
| SFRP4 | 12 | 1.1661 | 0.8324 | 1.4998 | 7.3414 | 0 | 0 | 1.4032 | 0.0001 | 0.0035 | Higher | Yes | Reserve 28 | 4 | 4 |
| S100A8 | 13 | 1.4323 | 1.0118 | 1.8527 | 7.1307 | 0 | 0 | 0.4657 | 0.0414 | 0.2645 | Higher | No | Not eligible: not retained after blood adjustment | 7 | 7 |
| MNDA | 13 | 1.6263 | 1.1436 | 2.1091 | 7.0517 | 0 | 0 | 0.588 | 0.0395 | 0.26 | Higher | No | Not eligible: not retained after blood adjustment | 3 | 3 |
| LOXL2 | 12 | 1.4902 | 1.0478 | 1.9325 | 7.0787 | 0 | 0 | 1.5195 | 0.0004 | 0.0112 | Higher | Yes | Reserve 29 | 5 | 6 |
| SMOC2 | 13 | 1.068 | 0.745 | 1.391 | 6.922 | 0 | 0 | 1.2222 | 0.0002 | 0.0063 | Higher | Yes | Reserve 30 | 6 | 6 |
| IGKC | 13 | 0.9679 | 0.6748 | 1.2611 | 6.911 | 0 | 0 | 0.4857 | 0.027 | 0.2245 | No |   |   | 2 | 2 |
| MPO | 13 | 1.1052 | 0.7702 | 1.4403 | 6.9054 | 0 | 0 | 0.4484 | 0.0427 | 0.2683 | Higher | No | Not eligible: not retained after blood adjustment | 21 | 21 |
| TPPP3 | 11 | -1.158 | -1.5051 | -0.8109 | -7.0403 | 0 | 0 | -0.8224 | 0.0041 | 0.0808 | Lower | No | Not eligible: not retained after blood adjustment | 4 | 5 |
| UQCRB | 13 | -0.8251 | -1.0833 | -0.5669 | -6.6893 | 0 | 0.0001 | -0.8639 | 0.0007 | 0.0203 | No |   |   | 7 | 8 |
| CTSK | 13 | 1.1148 | 0.7651 | 1.4644 | 6.6741 | 0 | 0.0001 | 1.136 | 0.0008 | 0.0221 | Higher | Yes | Reserve 31 | 7 | 7 |
| P4HA2 | 13 | 0.9805 | 0.6711 | 1.29 | 6.6323 | 0 | 0.0001 | 1.3944 | 0 | 0.0006 | No |   |   | 4 | 4 |
| APOA1 | 13 | 1.2548 | 0.8503 | 1.6593 | 6.4938 | 0 | 0.0001 | 0.3244 | 0.1306 | 0.4539 | Higher | No | Not eligible: not retained after blood adjustment | 25 | 25 |
| SERPINH1 | 13 | 0.9454 | 0.6404 | 1.2505 | 6.4884 | 0 | 0.0001 | 0.7267 | 0.0079 | 0.1193 | No |   |   | 2 | 2 |
| MATN4 | 13 | -1.2739 | -1.6862 | -0.8617 | -6.4682 | 0 | 0.0001 | -1.0292 | 0.0057 | 0.0948 | Lower | No | Not eligible: not retained after blood adjustment | 6 | 6 |
| P4HA1 | 13 | 0.9191 | 0.6212 | 1.217 | 6.4581 | 0 | 0.0001 | 1.0011 | 0.0006 | 0.019 | No |   |   | 3 | 3 |
| SPTA1 | 13 | 1.6501 | 1.114 | 2.1862 | 6.4426 | 0 | 0.0001 | 0.4226 | 0.1334 | 0.4578 | Higher | No | Not eligible: not retained after blood adjustment | 52 | 52 |
| FABP4 | 12 | -1.5922 | -2.1027 | -1.0818 | -6.5541 | 0 | 0.0001 | -1.4039 | 0.0024 | 0.0555 | Lower | No | Not eligible: not retained after blood adjustment | 4 | 4 |
| F9 | 13 | 1.1005 | 0.7344 | 1.4666 | 6.2915 | 0 | 0.0001 | 0.4129 | 0.0906 | 0.374 | Higher | No | Not eligible: not retained after blood adjustment | 5 | 5 |
| C5 | 13 | 1.0705 | 0.7129 | 1.4281 | 6.2666 | 0 | 0.0001 | 0.4625 | 0.0692 | 0.331 | Higher | No | Not eligible: not retained after blood adjustment | 24 | 24 |
| SPARC | 13 | 0.8834 | 0.5865 | 1.1802 | 6.2285 | 0 | 0.0001 | 1.2834 | 0 | 0.0008 | No |   |   | 4 | 5 |

… (1,012 more rows and more columns in the original file)

**Sheet: Single region**

| 7 proteins seen mostly in one region (not tested) |   |   |   |   |   |
|---|---|---|---|---|---|
| Quantified in at least 9 of 13 biopsies of one region and at most 2 of 13 of the other, and in fewer than 9 complete pairs. |   |   |   |   |   |
| Counts only, and each protein rests on 1 or 2 peptides. "Not quantified" can mean below the detection limit, not absent. |   |   |   |   |   |
| Gene group | Seen mostly in | Lesion biopsies (of 13) | Adjacent normal biopsies (of 13) | Complete pairs | Proteotypic peptides |
| IBSP | Lesion | 12 | 1 | 1 | 2 |
| MMP13 | Lesion | 11 | 1 | 1 | 2 |
| TNFAIP6 | Lesion | 11 | 1 | 1 | 2 |
| COL10A1 | Lesion | 10 | 1 | 0 | 1 |
| CD59 | Lesion | 9 | 2 | 1 | 1 |
| ALDH1A1 | Adjacent normal | 2 | 9 | 2 | 1 |
| MYOC | Adjacent normal | 1 | 10 | 0 | 1 |

**Sheet: Gene sets**

| Gene sets, primary and blood-adjusted models |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Competitive test on the moderated t statistics (cameraPR method, inter-gene correlation 0.01). Adjusted across the 13 sets within each model. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The test asks whether a set shifts more than the other tested proteins, so a set can be significant while most of its members change by less than twofold. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene set | Description | Genes in set | Protein groups tested | Primary: mean log2 fold change | Primary: set t | Primary: P | Primary: adjusted P | Primary: lesion | Blood-adjusted: mean log2 fold change | Blood-adjusted: set t | Blood-adjusted: P | Blood-adjusted: adjusted P | Blood-adjusted: lesion |
| COLLAGENS | Matrisome: fibrillar, FACIT, network and beaded collagens | 28 | 23 | 0.2579 | 2.5819 | 0.01 | 0.0144 | Higher | 0.3475 | 3.4957 | 0.0005 | 0.0013 | Higher |
| PROTEOGLYCANS | Matrisome: SLRPs, hyalectans, link proteins | 23 | 18 | 0.2867 | 2.3448 | 0.0192 | 0.0227 | Higher | 0.2973 | 2.4996 | 0.0126 | 0.0204 | Higher |
| ECM\_GLYCOPROTEINS | Matrisome: structural ECM glycoproteins | 66 | 60 | 0.1868 | 2.377 | 0.0176 | 0.0227 | Higher | 0.2402 | 3.1294 | 0.0018 | 0.0039 | Higher |
| ECM\_REGULATORS | Matrisome: proteases, inhibitors, crosslinking enzymes | 49 | 39 | 0.2608 | 2.6148 | 0.0091 | 0.0144 | Higher | 0.2504 | 2.6286 | 0.0087 | 0.0162 | Higher |
| SECRETORY\_PATHWAY | ER folding, translocon, glycosylation, COPI/COPII | 57 | 52 | 0.2494 | 3.3275 | 0.0009 | 0.0024 | Higher | 0.3611 | 4.6361 | 0 | 0 | Higher |
| CYTOSOLIC\_RIBOSOME | Large and small subunit proteins | 70 | 67 | 0.2087 | 2.8928 | 0.0039 | 0.0072 | Higher | 0.2655 | 3.8422 | 0.0001 | 0.0004 | Higher |
| PROTEASOME | 20S core, 19S and 11S regulators | 38 | 24 | -0.0565 | -0.4826 | 0.6295 | 0.6295 | No clear change | -0.0594 | -0.3544 | 0.7231 | 0.8546 | No clear change |
| GLYCOLYSIS\_PPP | Glycolysis, glycogen and pentose phosphate | 30 | 27 | -0.1802 | -1.9621 | 0.05 | 0.0542 | No clear change | -0.095 | -0.9319 | 0.3516 | 0.4571 | No clear change |
| OXPHOS | Respiratory chain complexes I-V | 34 | 23 | -0.6137 | -6.2049 | 0 | 0 | Lower | -0.5536 | -5.4172 | 0 | 0 | Lower |
| STRIATED\_MUSCLE | Sarcomere and muscle-restricted proteins | 36 | 33 | -0.3819 | -2.9065 | 0.0037 | 0.0072 | Lower | -0.5505 | -4.2099 | 0 | 0.0001 | Lower |
| MYELOID | Neutrophil and macrophage markers | 24 | 19 | 0.8424 | 5.6549 | 0 | 0 | Higher | 0.2213 | 1.9926 | 0.0466 | 0.0672 | No clear change |
| ERYTHROCYTE | Red cell cytosol and membrane | 15 | 15 | 1.3656 | 5.9592 | 0 | 0 | Higher | -0.0228 | -0.0517 | 0.9588 | 0.9588 | No clear change |
| BLOOD\_PLASMA | Liver-derived and circulating plasma proteins, immunoglobulins | 71 | 68 | 0.7905 | 9.3838 | 0 | 0 | Higher | 0.0005 | 0.1955 | 0.845 | 0.9155 | No clear change |

**Sheet: PRM list**

| PRM panel: 20 proteins, then 13 reserves in rank order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Panel is rows 1 to 20 (13 higher and 7 lower in the lesion). If one fails assay design, take the next reserve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fold change is the size of the difference in the direction shown: "Lower, 3.5" means 3.5 times lower in the lesion. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The gene-level matrix gives peptide counts, not sequences. Peptides have to be chosen from the DIA-NN precursor-level report. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Left out despite passing the blood adjustment: TIMP3 and SPP1 (2 proteotypic peptides each) and FGA (plasma protein). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rank | Status | Gene | Protein | Direction in lesion | Fold change (times) | Log2 fold change | Proteotypic peptides | All peptides | Pairs quantified (of 13) | 95% CI low (log2) | 95% CI high (log2) | P | Adjusted P | Blood-adjusted log2 fold change | Blood-adjusted adjusted P |
| 1 | Panel | CLEC3A | C-type lectin domain family 3 member A | Lower | 3.4679 | -1.7941 | 5 | 5 | 13 | -2.0123 | -1.5758 | 0 | 0 | -1.9252 | 0 |
| 2 | Panel | HAPLN1 | Hyaluronan and proteoglycan link protein 1 | Higher | 3.4191 | 1.7736 | 13 | 13 | 13 | 1.5307 | 2.0166 | 0 | 0 | 1.7007 | 0 |
| 3 | Panel | ACAN | Aggrecan | Higher | 4.4635 | 2.1582 | 24 | 24 | 13 | 1.8613 | 2.4551 | 0 | 0 | 2.1051 | 0 |
| 4 | Panel | THBS4 | Thrombospondin-4 | Lower | 3.436 | -1.7807 | 25 | 27 | 13 | -2.0345 | -1.5269 | 0 | 0 | -1.8214 | 0 |
| 5 | Panel | MMP3 | Stromelysin-1 | Lower | 4.6419 | -2.2147 | 8 | 9 | 13 | -2.5619 | -1.8675 | 0 | 0 | -1.6604 | 0.0002 |
| 6 | Panel | CHAD | Chondroadherin | Lower | 2.9502 | -1.5608 | 13 | 13 | 13 | -1.8075 | -1.3141 | 0 | 0 | -1.5386 | 0.0001 |
| 7 | Panel | PRG4 | Proteoglycan 4 (lubricin) | Lower | 3.5029 | -1.8085 | 17 | 17 | 13 | -2.1077 | -1.5094 | 0 | 0 | -1.5785 | 0.0003 |
| 8 | Panel | TNC | Tenascin-C | Higher | 3.4926 | 1.8043 | 61 | 61 | 13 | 1.4675 | 2.1411 | 0 | 0 | 1.5135 | 0.0011 |
| 9 | Panel | COL2A1 | Collagen alpha-1(II) | Higher | 3.3333 | 1.7369 | 6 | 9 | 13 | 1.4048 | 2.0691 | 0 | 0 | 2.1239 | 0 |
| 10 | Panel | THBS1 | Thrombospondin-1 | Higher | 3.0454 | 1.6066 | 33 | 34 | 13 | 1.2914 | 1.9219 | 0 | 0 | 1.3491 | 0.0017 |
| 11 | Panel | COL11A1 | Collagen alpha-1(XI) | Higher | 2.5806 | 1.3677 | 8 | 11 | 13 | 1.0989 | 1.6366 | 0 | 0 | 1.4359 | 0.0003 |
| 12 | Panel | TNXB | Tenascin-X | Lower | 2.919 | -1.5455 | 92 | 94 | 13 | -1.8501 | -1.2408 | 0 | 0 | -1.2627 | 0.002 |
| 13 | Panel | POSTN | Periostin | Higher | 3.2094 | 1.6823 | 22 | 22 | 13 | 1.334 | 2.0306 | 0 | 0 | 1.8833 | 0.0002 |
| 14 | Panel | TIMP1 | Metalloproteinase inhibitor 1 | Higher | 2.7278 | 1.4477 | 4 | 4 | 12 | 1.1429 | 1.7526 | 0 | 0 | 1.2504 | 0.0022 |
| 15 | Panel | FN1 | Fibronectin | Higher | 2.1376 | 1.096 | 57 | 59 | 13 | 0.853 | 1.339 | 0 | 0 | 1.2644 | 0.0003 |
| 16 | Panel | CLEC3B | Tetranectin | Lower | 2.3601 | -1.2388 | 10 | 10 | 13 | -1.5163 | -0.9614 | 0 | 0 | -0.932 | 0.011 |
| 17 | Panel | CHI3L1 | Chitinase-3-like protein 1 | Higher | 2.3292 | 1.2198 | 13 | 14 | 13 | 0.9375 | 1.5022 | 0 | 0 | 1.1831 | 0.003 |
| 18 | Panel | FNDC1 | Fibronectin type III domain-containing protein 1 | Higher | 3.3398 | 1.7397 | 15 | 15 | 13 | 1.3317 | 2.1478 | 0 | 0 | 2.1951 | 0.0001 |
| 19 | Panel | HTRA1 | Serine protease HTRA1 | Higher | 3.9983 | 1.9994 | 12 | 12 | 13 | 1.5104 | 2.4884 | 0 | 0 | 2.2331 | 0.0011 |
| 20 | Panel | S100B | Protein S100-B | Higher | 2.1172 | 1.0821 | 3 | 3 | 13 | 0.8137 | 1.3505 | 0 | 0 | 0.9974 | 0.0084 |
| 21 | Reserve | COL3A1 | Collagen alpha-1(III) | Higher | 2.1204 | 1.0844 | 62 | 64 | 13 | 0.7988 | 1.3699 | 0 | 0 | 1.3531 | 0.0006 |
| 22 | Reserve | COL21A1 | Collagen alpha-1(XXI) | Lower | 2.4491 | -1.2923 | 5 | 5 | 13 | -1.6374 | -0.9471 | 0 | 0 | -1.3128 | 0.0063 |
| 23 | Reserve | COL14A1 | Collagen alpha-1(XIV) | Lower | 2.075 | -1.0531 | 61 | 61 | 13 | -1.3374 | -0.7687 | 0 | 0 | -0.8818 | 0.0284 |
| 24 | Reserve | MATN3 | Matrilin-3 | Higher | 2.4893 | 1.3158 | 4 | 4 | 13 | 0.9597 | 1.6719 | 0 | 0 | 1.5377 | 0.0017 |
| 25 | Reserve | COL12A1 | Collagen alpha-1(XII) | Higher | 2.2578 | 1.1749 | 103 | 103 | 13 | 0.8532 | 1.4967 | 0 | 0 | 1.3944 | 0.0017 |
| 26 | Reserve | VCAN | Versican | Higher | 2.4003 | 1.2632 | 12 | 12 | 13 | 0.9122 | 1.6143 | 0 | 0 | 1.3303 | 0.0063 |
| 27 | Reserve | CILP2 | Cartilage intermediate layer protein 2 | Higher | 2.8225 | 1.497 | 12 | 12 | 13 | 1.0709 | 1.9231 | 0 | 0 | 1.4042 | 0.0198 |
| 28 | Reserve | SFRP4 | Secreted frizzled-related protein 4 | Higher | 2.244 | 1.1661 | 4 | 4 | 12 | 0.8324 | 1.4998 | 0 | 0 | 1.4032 | 0.0035 |
| 29 | Reserve | LOXL2 | Lysyl oxidase homolog 2 | Higher | 2.8092 | 1.4902 | 5 | 6 | 12 | 1.0478 | 1.9325 | 0 | 0 | 1.5195 | 0.0112 |
| 30 | Reserve | SMOC2 | SPARC-related modular calcium-binding protein 2 | Higher | 2.0965 | 1.068 | 6 | 6 | 13 | 0.745 | 1.391 | 0 | 0 | 1.2222 | 0.0063 |
| 31 | Reserve | CTSK | Cathepsin K | Higher | 2.1656 | 1.1148 | 7 | 7 | 13 | 0.7651 | 1.4644 | 0 | 0.0001 | 1.136 | 0.0221 |
| 32 | Reserve | CRYAB | Alpha-crystallin B chain | Lower | 2.2559 | -1.1737 | 6 | 7 | 13 | -1.649 | -0.6984 | 0.0001 | 0.0007 | -1.45 | 0.0284 |
| 33 | Reserve | COL5A2 | Collagen alpha-2(V) | Higher | 2.0742 | 1.0525 | 15 | 17 | 13 | 0.5911 | 1.514 | 0.0001 | 0.0014 | 1.7515 | 0.0017 |

… (more columns in the original file)
