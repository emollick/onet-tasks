# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## call\_parents.py

[Open the file](output/call_parents.py) · Python code, 33 KB

```
#!/usr/bin/env python3
"""
call_parents.py - parental genotype calls for a biparental RIL population
from low-depth ddRAD read counts (specification MB-014, revision 3).

USAGE
-----
    python3 call_parents.py VCF SAMPLE_SHEET MAP TRAIT_LOCI OUTPUT_FOLDER

    python3 call_parents.py GB-26-4471_melon_RIL_ddRAD.vcf.gz \\
        DVR_sample_sheet.xlsx CmDV_2.1_recombination_map.csv \\
        trait_loci.csv output

    --prefix NAME   start of the output file names           (default DVR)
    --error  E      sequencing error per read; by default it is estimated
                    from the data, see "Emissions"

Needs Python 3.9 or later with numpy, scipy, pandas and openpyxl.
A run on one 96-well plate takes well under a minute.

INPUT
-----
VCF            plain or gzipped, with AD (ref,alt) for every sample. Sequence
               names may be chr01, chr1 or 1. GT is never read.
SAMPLE_SHEET   .xlsx. Every worksheet that has the columns "VCF sample",
               "Entry", "Generation" and "Role" is read, so more plates can be
               added as more sheets. Roles used: "Parent A", "Parent B", "RIL"
               and "F1 control". Any number of wells per parent is pooled. RILs
               need one well each and a generation of F2 or later ("F6").
MAP            .csv with chr, pos_bp, cM (anchors; linear interpolation).
TRAIT_LOCI     .csv with locus, trait, chr, pos_bp, favorable_parent (A or B).

OUTPUT
------
<prefix>_genotypes.csv     R/qtl "csv" format
<prefix>_RIL_report.xlsx   sheets Lines, Breakpoints, Trait loci, Markers
A summary of the run, with any warnings, is printed on the screen.

MODEL
-----
Codes: A = homozygous parent A, H = heterozygous, B = homozygous parent B.

1. Markers. A site is informative when FILTER = PASS, each parent has
   MIN_PARENT_READS pooled reads, at most MAX_PARENT_MINOR of a parent's reads
   carry its minor allele, and the parents differ.

2. Emissions. A marker with a reads of the A allele and b reads of the B allele
   has the binomial likelihood
       P(a,b | A) ~ (1-e)^a e^b     P(a,b | H) ~ 0.5^(a+b)
       P(a,b | B) ~ e^a (1-e)^b
   so a marker with no reads says nothing, one read cannot rule out H, and
   more reads count for more. e is the share of minority-allele reads in the
   RILs at PASS sites where both parents are fixed for the SAME allele; nothing
   segregates there, so such reads are errors. It is held between ERROR_RANGE.

3. Transitions. Map distance d (cM) is turned into recombination per meiosis by
   Haldane's function, r = (1 - exp(-d/50)) / 2. For a line of generation Ft,
   the exact two-locus genotype distribution is computed by taking an F1
   through t-1 generations of selfing (16 ordered pairs of haplotypes). The
   transition matrix is P(genotype at marker 2 | genotype at marker 1) from
   that distribution. It contains the extra recombination of repeated selfing
   and, for single-seed descent, the residual heterozygosity (1/2)^(t-1):
   6.25% in F5, 3.125% in F6. The start state has the same proportions.

   The F1 control is decoded as if it were an F2 (A 25%, H 50%, B 25%). With
   F1 transitions the model could return nothing but H, and the control
   would not test anything.

4. Calls. The call is the state on the Viterbi path. Where its posterior
   probability (forward-backward) is below MIN_POSTERIOR the call is a dash.
   Breakpoints are changes of state on the path before dashes are applied.

5. Misplaced contigs. Markers on one contig are linked to each other even when
   the contig is on the wrong chromosome, so comparing a marker with its nearest
   neighbors is not enough. The program works in two steps.
   a. A two-point LOD is computed for every pair of informative markers from
      the read likelihoods (largest over LINK_R_GRID, recombination per
      meiosis). On each chromosome, markers with LOD >= LINK_LOD_PAIR are
      joined into groups; the largest group is the framework.
   b. Each marker, in the framework or not, is tested against the framework.
      The genotypes of every line are predicted by the HMM at the marker's own
      position, without the marker itself, and at each framework marker of the
      other chromosomes. The LOD compares that prediction with no linkage. A
      marker is removed when the LOD at its own position is zero or negative
      (its reads contradict its neighbors), or when it links to another
      chromosome with LOD >= LINK_LOD_OTHER and better than at its own
      position. A thinly covered marker with a small positive LOD is kept.
      Step b is repeated on the kept markers until nothing changes.
   Where the removed marker links best is shown on the Markers sheet. The test
   looks for a wrong chromosome; small errors of order within a chromosome
   are not searched for.

6. Line status, in this order: FAILED, mean depth (reads at informative markers
   / number of informative markers) below MIN_LINE_DEPTH, no calls reported;
   OFF-TYPE, more than MAX_LINE_HET of called markers are H; DUPLICATE, calls
   agree at MIN_DUP_MATCH or more of the markers called in both lines, tested
   among the lines that are neither FAILED nor OFF-TYPE; otherwise PASS.

7. Trait loci. The two retained markers that flank the locus are compared. A
   retained marker exactly at the locus stands for both. A locus outside the
   first or last retained marker gets a dash, with a warning.

PARAMETERS
----------
The settings are the constants below. The first six come from MB-014.
"""
import argparse
import gzip
import os
import re
import sys

import numpy as np
import pandas as pd
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

# --- set by MB-014 ---
MIN_PARENT_READS = 10      # pooled reads needed in each parent
MAX_PARENT_MINOR = 0.05    # largest minor-allele share within a parent
MIN_POSTERIOR = 0.95       # below this the call is a dash
MIN_LINE_DEPTH = 0.20      # reads per informative marker; below = FAILED
MAX_LINE_HET = 0.25        # H share of called markers; above = OFF-TYPE
MIN_DUP_MATCH = 0.98       # agreement of a pair; at or above = DUPLICATE
# --- chosen for this program ---
ERROR_RANGE = (0.001, 0.05)                  # limits for the estimated error
ERROR_DEFAULT = 0.005                        # used if it cannot be estimated
LINK_R_GRID = (0.01, 0.05, 0.10, 0.20)       # recombination tried, per meiosis
LINK_LOD_PAIR = 5.0        # two-point LOD that joins two markers
LINK_LOD_OTHER = 3.0       # LOD that counts as linked to another chromosome
MIN_DUP_MARKERS = 100      # shared calls needed before a pair is compared
MIN_R = 1e-8               # keeps r above zero for markers at one position

STATES = np.array(["A", "H", "B"])


# ---------------------------------------------------------------- reading ---
def chrom_key(name):
    """chr01, Chr1 and 1 all become '1'; other names are kept."""
    s = str(name).strip()
    m = re.fullmatch(r"(?:chr(?:omosome)?)?[_-]?0*(\d+)(?:\.0)?", s, re.I)
    return m.group(1) if m else s


def read_vcf(path):
    """Return the site table, the sample names and reads[site, sample, 2]."""
    opener = gzip.open if str(path).endswith((".gz", ".bgz")) else open
    sites, reads, samples = [], [], None
    with opener(path, "rt") as fh:
        for line in fh:
            if line.startswith("##") or not line.strip():
                continue
            f = line.rstrip("\r\n").split("\t")
            if line.startswith("#CHROM"):
                samples = f[9:]
                continue
            if samples is None:
                sys.exit("ERROR: the VCF has no #CHROM header line.")
            fmt = f[8].split(":")
            biallelic = "," not in f[4] and f[4] not in (".", "*")
            if "AD" not in fmt:
                sys.exit(f"ERROR: no AD field at {f[0]}:{f[1]}.")
            k = fmt.index("AD")
            row = np.zeros((len(samples), 2), dtype=np.int32)
            if biallelic:
                for i, cell in enumerate(f[9:]):
                    part = cell.split(":")
                    if len(part) > k:
                        ad = part[k].split(",")
                        if len(ad) == 2:
                            row[i] = [int(x) if x.isdigit() else 0 for x in ad]
            sid = f[2] if f[2] not in (".", "") else f"{f[0]}_{f[1]}"
            sites.append((sid, f[0], chrom_key(f[0]), int(f[1]), f[6], biallelic))
            reads.append(row)
    if not sites:
        sys.exit("ERROR: the VCF has no sites.")
    table = pd.DataFrame(
        sites, columns=["id", "seq", "chr", "pos", "filter", "biallelic"])
    if table.id.duplicated().any():
        sys.exit("ERROR: marker IDs in the VCF are not unique.")
    return table, samples, np.array(reads)


def read_sheet(path, samples):
    """Return the wells of the sample sheet in sheet order."""
    need = ["VCF sample", "Entry", "Generation", "Role"]
    parts = []
    for _, df in pd.read_excel(path, sheet_name=None).items():
        df.columns = [str(c).strip() for c in df.columns]
        if all(c in df.columns for c in need):
            parts.append(df[need].dropna(subset=["VCF sample"]))
    if not parts:
        sys.exit("ERROR: no worksheet has the columns " + ", ".join(need) + ".")
    wells = pd.concat(parts, ignore_index=True)
    for c in need:
        wells[c] = wells[c].astype(str).str.strip()
    if wells["VCF sample"].duplicated().any():
        sys.exit("ERROR: a VCF sample is listed twice in the sample sheet.")
    missing = sorted(set(wells["VCF sample"]) - set(samples))
    if missing:
        sys.exit("ERROR: not in the VCF: " + ", ".join(missing))
    extra = sorted(set(samples) - set(wells["VCF sample"]))
    if extra:
        warn("in the VCF but not in the sample sheet, ignored: " + ", ".join(extra))
    wells["col"] = wells["VCF sample"].map({s: i for i, s in enumerate(samples)})
    role = wells.Role.str.lower()
    wells["kind"] = np.select(
        [role == "parent a", role == "parent b", role == "ril",
         role.str.startswith("f1")], ["PA", "PB", "RIL", "F1"], "other")
    if (wells.kind == "other").any():
        warn("wells with another role, ignored: "
             + ", ".join(wells.Entry[wells.kind == "other"]))
    for k, name in (("PA", "Parent A"), ("PB", "Parent B"), ("RIL", "RIL")):
        if not (wells.kind == k).any():
            sys.exit(f"ERROR: the sample sheet has no well with role {name}.")
    ril = wells[wells.kind == "RIL"]
    if ril.Entry.duplicated().any():
        sys.exit("ERROR: RIL entries with more than one well: "
                 + ", ".join(ril.Entry[ril.Entry.duplicated()]))
    for e, g in zip(ril.Entry, ril.Generation):
        if not re.fullmatch(r"F([2-9]|[1-9]\d)", g, re.I):
            sys.exit(f"ERROR: generation '{g}' of {e} is not F2 or later.")
    return wells


def add_cm(table, map_path):
    """Interpolate genetic positions between the map anchors."""
    gmap = pd.read_csv(map_path, dtype={"chr": str})
    gmap["chr"] = gmap["chr"].map(chrom_key)
    table["cM"] = np.nan
    for c, rows in table.groupby("chr").groups.items():
        g = gmap[gmap.chr == c].sort_values("pos_bp")
        if g.empty:
            continue
        pos = table.loc[rows, "pos"]
        table.loc[rows, "cM"] = np.interp(pos, g.pos_bp, g.cM)
        if pos.max() > g.pos_bp.max() or pos.min() < g.pos_bp.min():
            warn(f"chromosome {c} has sites outside the map anchors; they get "
                 "the cM of the nearest anchor.")


WARNINGS = []


def warn(text):
    WARNINGS.append(text)


# ------------------------------------------------------------------ model ---
def joint_by_selfing(r, generation):
    """P(genotype at locus 1, genotype at locus 2) in generation Ft.

    r is an array of recombination fractions per meiosis; the result has shape
    (len(r), 3, 3) with states in the order A, H, B.
    """
    r = np.atleast_1d(np.asarray(r, float))
    hap = [(0, 0), (0, 1), (1, 0), (1, 1)]              # 0 = A, 1 = B allele
    gam = np.zeros((len(r), 16, 4))          # gametes made by each plant type
    for i in range(4):
        for j in range(4):
            for first, second in ((hap[i], hap[j]), (hap[j], hap[i])):
                s = 4 * i + j
                gam[:, s, hap.index(first)] += (1 - r) / 2
                gam[:, s, hap.index((first[0], second[1]))] += r / 2
    step = np.einsum("nsi,nsj->nsij", gam, gam).reshape(len(r), 16, 16)
    p = np.zeros((len(r), 16))
    p[:, 4 * 0 + 3] = 1.0                                # F1 plant: AA / BB
    for _ in range(generation - 1):
        p = np.einsum("ns,nst->nt", p, step)
    out = np.zeros((len(r), 3, 3))
    for i in range(4):
        for j in range(4):
            out[:, hap[i][0] + hap[j][0], hap[i][1] + hap[j][1]] += p[:, 4 * i + j]
    return out


def haldane(d_cm):
    return np.maximum(0.5 * (1 - np.exp(-np.asarray(d_cm, float) / 50)), MIN_R)


def transitions(cm, generation):
    """Start probabilities and one transition matrix per interval."""
    h = 0.5 ** (generation - 1)
    start = np.array([(1 - h) / 2, h, (1 - h) / 2])
    if len(cm) < 2:
        return start, np.zeros((0, 3, 3))
    joint = joint_by_selfing(haldane(np.diff(cm)), generation)
    return start, joint / joint.sum(axis=2, keepdims=True)


def log_emissions(a, b, err):
    """Log likelihood of the reads for states A, H, B (last axis)."""
    la, lb, lh = np.log(1 - err), np.log(err), np.log(0.5)
    return np.stack([a * la + b * lb, (a + b) * lh, a * lb + b * la], axis=-1)


def viterbi(log_e, start, trans):
    """Most probable path. log_e has shape (lines, markers, 3)."""
    n, m, _ = log_e.shape
    with np.errstate(divide="ignore"):
        ls, lt = np.log(start), np.log(trans)
    score = ls + log_e[:, 0]
    back = np.zeros((n, m, 3), dtype=np.int8)
    for k in range(1, m):
        cand = score[:, :, None] + lt[k - 1]
        back[:, k] = cand.argmax(axis=1)
        score = cand.max(axis=1) + log_e[:, k]
    path = np.zeros((n, m), dtype=np.int8)
    path[:, -1] = score.argmax(axis=1)
    rows = np.arange(n)
    for k in range(m - 1, 0, -1):
        path[:, k - 1] = back[rows, k, path[:, k]]
    return path


def forward_backward(log_e, start, trans):
    """Return the posterior, and the prediction that leaves the marker out."""
    n, m, _ = log_e.shape
    e = np.exp(log_e - log_e.max(axis=2, keepdims=True))
    pred = np.zeros((n, m, 3))             # state given the markers before it
    beta = np.ones((n, m, 3))              # later markers given the state
    pred[:, 0] = start
    for k in range(1, m):
        f = pred[:, k - 1] * e[:, k - 1]
        f /= f.sum(axis=1, keepdims=True)
        pred[:, k] = f @ trans[k - 1]
    for k in range(m - 2, -1, -1):
        b = (beta[:, k + 1] * e[:, k + 1]) @ trans[k].T
        beta[:, k] = b / b.sum(axis=1, keepdims=True)
    without = pred * beta
    without /= without.sum(axis=2, keepdims=True)
    post = without * e
    post /= post.sum(axis=2, keepdims=True)
    return post, without


def run_hmm(log_e, cm, gens, what):
    """Run over one chromosome, one generation at a time."""
    out = [None, None]
    for g in np.unique(gens):
        rows = np.where(gens == g)[0]
        start, trans = transitions(cm, int(g))
        if what == "call":
            res = (viterbi(log_e[rows], start, trans),
                   forward_backward(log_e[rows], start, trans)[0])
        else:
            res = forward_backward(log_e[rows], start, trans)
        for i, x in enumerate(res):
            if out[i] is None:
                out[i] = np.zeros((len(gens),) + x.shape[1:], dtype=x.dtype)
            out[i][rows] = x
    return out


# ---------------------------------------------------------------- markers ---
def classify_sites(table, reads, wells):
    """Apply the parent rules. Adds 'reason' ('' = informative) and 'a_is_ref'."""
    pa = reads[:, wells.col[wells.kind == "PA"]].sum(axis=1)
    pb = reads[:, wells.col[wells.kind == "PB"]].sum(axis=1)
    na, nb = pa.sum(axis=1), pb.sum(axis=1)
    # 1e-9 keeps exactly 5% on the right side of the limit
    mixed_a = pa.min(axis=1) > MAX_PARENT_MINOR * na + 1e-9
    mixed_b = pb.min(axis=1) > MAX_PARENT_MINOR * nb + 1e-9
    table["a_is_ref"] = pa[:, 0] > pa[:, 1]
    same = table.a_is_ref.values == (pb[:, 0] > pb[:, 1])
    table["reason"] = np.select(
        [table["filter"] != "PASS", ~table.biallelic,
         (na < MIN_PARENT_READS) | (nb < MIN_PARENT_READS),
         mixed_a | mixed_b, same, table.cM.isna()],
        ["FILTER not PASS", "Not biallelic",
         f"Parent depth below {MIN_PARENT_READS} reads",
         f"Minor allele above {MAX_PARENT_MINOR:.0%} in a parent",
         "Parents carry the same allele", "Chromosome not in map"], "")
    table["monomorphic"] = table.reason == "Parents carry the same allele"


def estimate_error(table, reads, wells):
    sites = np.where(table.monomorphic)[0]
    x = reads[np.ix_(sites, wells.col[wells.kind == "RIL"])].sum(axis=1)
    ref = table.a_is_ref.values[sites]
    minor = np.where(ref, x[:, 1], x[:, 0]).sum()
    if x.sum() < 2000:
        warn(f"too few reads to estimate the error; {ERROR_DEFAULT} is used.")
        return ERROR_DEFAULT
    return float(np.clip(minor / x.sum(), *ERROR_RANGE))


def pair_lod(like, gens):
    """Two-point LOD between all markers; like = (lines, markers, 3)."""
    m = like.shape[1]
    best = np.zeros((m, m), dtype=np.float32)
    for r in LINK_R_GRID:
        lod = np.zeros((m, m), dtype=np.float32)
        for g in np.unique(gens):
            joint = joint_by_selfing(r, int(g))[0]
            prior = joint.sum(axis=1)
            for x in like[gens == g]:
                null = x @ prior
                ratio = ((x @ joint) @ x.T) / np.outer(null, null)
                lod += np.log10(ratio).astype(np.float32)
        np.maximum(best, lod, out=best)
    return best


def find_misplaced(mk, log_e, gens):
    """Return a table with keep, LOD at the own position and the best other."""
    n_mk = len(mk)
    like = np.exp(log_e - log_e.max(axis=2, keepdims=True))
    chroms = mk.chr.values
    order = list(dict.fromkeys(chroms))
    # a. framework: the largest linked group of each assembly chromosome
    lod = pair_lod(like, gens)
    frame = np.zeros(n_mk, bool)
    for c in order:
        idx = np.where(chroms == c)[0]
        i, j = np.where(np.triu(lod[np.ix_(idx, idx)] >= LINK_LOD_PAIR, 1))
        _, lab = connected_components(
            coo_matrix((np.ones(len(i)), (i, j)), shape=(len(idx),) * 2),
            directed=False)
        frame[idx[lab == np.bincount(lab).argmax()]] = True
    # b. every marker against the framework
    prior = np.array([transitions([0.0], int(g))[0] for g in gens])
    null = np.log10(np.einsum("nms,ns->nm", like, prior))
    keep = frame
    for _ in range(20):
        own = np.zeros(n_mk)
        other = np.full(n_mk, -np.inf)
        where = np.zeros(n_mk, int)
        for c in order:
            idx = np.where(chroms == c)[0]
            fidx = np.where(keep & (chroms == c))[0]
            # markers outside the framework get no reads, so they are only
            # predicted and do not support each other
            masked = np.where(keep[idx][None, :, None], log_e[:, idx], 0.0)
            post, without = run_hmm(masked, mk.cM.values[idx], gens, "predict")
            own[idx] = (np.log10((without * like[:, idx]).sum(axis=2))
                        - null[:, idx]).sum(axis=0)
            if not len(fidx):
                continue
            at = post[:, np.isin(idx, fidx)]
            rest = np.where(chroms != c)[0]
            s = np.zeros((len(rest), len(fidx)))
            for n in range(len(gens)):
                s += np.log10(like[n, rest] @ at[n].T) - null[n, rest][:, None]
            top = s.argmax(axis=1)
            val = s[np.arange(len(rest)), top]
            better = val > other[rest]
            other[rest[better]] = val[better]
            where[rest[better]] = fidx[top[better]]
        new = (own > 0) & ~((other >= LINK_LOD_OTHER) & (other > own))
        if (new == keep).all():
            break
        keep = new
    return pd.DataFrame({"keep": keep, "own": own, "other": other,
                         "where": where}, index=mk.index)


# ------------------------------------------------------------------ lines ---
def find_duplicates(calls, entries):
    """Return {entry: [(other, agreement, shared markers)]}."""
    one = np.stack([(calls == s) for s in "AHB"]).astype(np.float32)
    agree = sum(x @ x.T for x in one)
    both = (one.sum(axis=0)) @ (one.sum(axis=0)).T
    dup = {}
    for i, j in zip(*np.triu_indices(len(entries), 1)):
        if both[i, j] >= MIN_DUP_MARKERS \
                and agree[i, j] >= MIN_DUP_MATCH * both[i, j] - 1e-6:
            for x, y in ((i, j), (j, i)):
                dup.setdefault(entries[x], []).append(
                    (entries[y], agree[i, j] / both[i, j], int(both[i, j])))
    return dup


def list_breakpoints(entry, path, mk):
    rows = []
    ch, pos, cm = mk.chr.values, mk.pos.values, mk.cM.values
    for k in np.where((path[1:] != path[:-1]) & (ch[1:] == ch[:-1]))[0]:
        rows.append((entry, ch[k], path[k], path[k + 1], pos[k], pos[k + 1],
                     (pos[k + 1] - pos[k]) / 1000, (cm[k] + cm[k + 1]) / 2))
    return rows


def trait_table(traits, mk, lines, calls):
    """Calls at the trait loci and the two flanking markers of each locus."""
    cols, flanks = {}, []
    n_fav = np.zeros(len(lines), int)
    for t in traits.itertuples():
        c = mk.chr.values == t.chr
        left = np.where(c & (mk.pos.values <= t.pos_bp))[0]
        right = np.where(c & (mk.pos.values >= t.pos_bp))[0]
        if len(left) and len(right):
            x, y = calls[:, left[-1]], calls[:, right[0]]
            col = np.where((x == "-") | (y == "-"), "-", np.where(x == y, x, "REC"))
            flanks.append((left[-1], right[0]))
        else:
            warn(f"{t.locus} is not between two retained markers; no calls.")
            col = np.full(len(lines), "-", dtype=object)
            flanks.append(None)
        cols[t.locus] = col
        n_fav += col == t.favorable_parent
    df = pd.DataFrame({"Entry": lines, **cols, "Favorable loci": n_fav})
    return df.sort_values(["Favorable loci", "Entry"], ascending=[False, True],
                          kind="stable"), flanks


# ---------------------------------------------------------------- writing ---
def chrom_cell(c):
    return int(c) if str(c).isdigit() else c


def plain(v):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return None
    return v.item() if isinstance(v, np.generic) else v


def write_sheet(wb, name, df, formats, widths):
    ws = wb.create_sheet(name)
    ws.append(list(df.columns))
    for row in df.itertuples(index=False):
        ws.append([plain(v) for v in row])
    text = {i for i, c in enumerate(df.columns, 1)
            if not pd.api.types.is_numeric_dtype(df[c])}
    for i, c in enumerate(df.columns, 1):
        letter = get_column_letter(i)
        ws.column_dimensions[letter].width = widths.get(c, 13)
        head = ws.cell(1, i)
        head.font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
        head.fill = PatternFill("solid", fgColor="2F5D50")
        head.alignment = Alignment(wrap_text=True, vertical="center",
                                   horizontal="left" if i in text else "right",
                                   indent=1 if i in text else 0)
        for cell in ws[letter][1:]:
            cell.font = Font(name="Arial", size=10)
            cell.alignment = Alignment(horizontal="left" if i in text else "right",
                                       indent=1 if i in text else 0)
            if c in formats:
                cell.number_format = formats[c]
    ws.row_dimensions[1].height = 32
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "1:1"
    return ws


def main():
    ap = argparse.ArgumentParser(
        description="Parental genotype calls for a RIL population (MB-014).",
        epilog="The model and its settings are explained in the program header.")
    ap.add_argument("vcf")
    ap.add_argument("sample_sheet")
    ap.add_argument("map")
    ap.add_argument("trait_loci")
    ap.add_argument("output_folder")
    ap.add_argument("--prefix", default="DVR")
    ap.add_argument("--error", type=float, default=None)
    opt = ap.parse_args()
    if opt.error is not None and not 0 < opt.error < 0.5:
        ap.error("--error must be between 0 and 0.5")

    # read everything
    table, samples, reads = read_vcf(opt.vcf)
    wells = read_sheet(opt.sample_sheet, samples)
    add_cm(table, opt.map)
    traits = pd.read_csv(opt.trait_loci, dtype={"chr": str})
    traits["chr"] = traits["chr"].map(chrom_key)
    traits["favorable_parent"] = traits.favorable_parent.str.strip().str.upper()
    if not traits.favorable_parent.isin(["A", "B"]).all():
        sys.exit("ERROR: favorable_parent must be A or B for every locus.")

    # informative markers in map order, reads counted by parent
    classify_sites(table, reads, wells)
    err = opt.error if opt.error is not None else estimate_error(table, reads, wells)
    mk = table[table.reason == ""].copy()
    if mk.empty:
        sys.exit("ERROR: no informative markers.")
    mk["sort"] = [(0, int(c), "") if c.isdigit() else (1, 0, c) for c in mk.chr]
    mk = mk.sort_values(["sort", "pos"], kind="stable")
    lines = wells[wells.kind.isin(["RIL", "F1"])].reset_index(drop=True)
    sub = reads[mk.index][:, lines.col]
    ref = mk.a_is_ref.values[:, None]
    a = np.where(ref, sub[:, :, 0], sub[:, :, 1]).T
    b = np.where(ref, sub[:, :, 1], sub[:, :, 0]).T
    depth = (a + b).mean(axis=1)
    is_ril = (lines.kind == "RIL").values
    gens = np.array([int(g[1:]) if k else 2               # F1: see the header
                     for g, k in zip(lines.Generation, is_ril)])
    failed = is_ril & (depth < MIN_LINE_DEPTH)
    log_e = log_emissions(a, b, err)

    # misplaced contigs: judged on the RILs that have enough data
    use = is_ril & ~failed
    if not use.any():
        sys.exit("ERROR: every RIL is below the depth limit.")
    link = find_misplaced(mk, log_e[use], gens[use])
    table["link_chr"], table["link_cM"] = None, np.nan
    table["link_lod"], table["own_lod"] = np.nan, np.nan
    for i in link.index[~link.keep]:
        hit = mk.iloc[link.at[i, "where"]]
        linked = link.at[i, "other"] >= LINK_LOD_OTHER
        table.at[i, "reason"] = "Not linked to its neighbors"
        table.at[i, "own_lod"] = link.at[i, "own"]
        if linked:
            table.at[i, "link_chr"] = hit.chr
            table.at[i, "link_cM"] = hit.cM
            table.at[i, "link_lod"] = link.at[i, "other"]
    for c, g in link.groupby(mk.chr):
        if (~g.keep).mean() > 0.10:
            warn(f"{(~g.keep).sum()} of {len(g)} informative markers on "
                 f"chromosome {c} were removed as not linked; check them.")
    keep = link.keep.values
    mk, log_e = mk[keep], log_e[:, keep]

    # final calls
    n_mk = len(mk)
    path = np.empty((len(lines), n_mk), dtype="<U1")
    calls = path.copy()
    for c in dict.fromkeys(mk.chr):
        idx = np.where(mk.chr.values == c)[0]
        vit, post = run_hmm(log_e[:, idx], mk.cM.values[idx], gens, "call")
        p = np.take_along_axis(post, vit[:, :, None].astype(int), axis=2)[:, :, 0]
        path[:, idx] = STATES[vit]
        calls[:, idx] = np.where(p >= MIN_POSTERIOR, STATES[vit], "-")

    # line status
    called = (calls != "-").sum(axis=1)
    share = {s: np.where(called > 0, (calls == s).sum(axis=1)
                         / np.maximum(called, 1), 0) for s in "AHB"}
    status = np.where(failed, "FAILED",
                      np.where(share["H"] > MAX_LINE_HET, "OFF-TYPE", "PASS"))
    status = np.where(is_ril, status, "CONTROL").astype(object)
    good = np.where(status == "PASS")[0]
    entries = lines.Entry.values
    dup = find_duplicates(calls[good], entries[good])
    for i in good:
        if entries[i] in dup:
            status[i] = "DUPLICATE"
    breaks = [list_breakpoints(entries[i], path[i], mk) for i in range(len(lines))]
    pct = {s: np.where(failed, np.nan, 100 * share[s]) for s in "AHB"}
    line_df = pd.DataFrame({
        "Entry": entries, "Generation": lines.Generation, "Mean depth": depth,
        "Status": status,
        "Duplicate of": ["; ".join(x[0] for x in dup.get(e, [])) or None
                         for e in entries],
        "% A": pct["A"], "% H": pct["H"], "% B": pct["B"],
        "% no call": np.where(failed, 100.0, 100 * (1 - called / n_mk)),
        "Breakpoints": [np.nan if f else len(x) for f, x in zip(failed, breaks)]})
    line_df = pd.concat([line_df[is_ril], line_df[~is_ril]])

    # genotype file
    os.makedirs(opt.output_folder, exist_ok=True)
    gfile = os.path.join(opt.output_folder, f"{opt.prefix}_genotypes.csv")
    with open(gfile, "w", newline="") as fh:
        fh.write(",".join(["id", *mk.id]) + "\n")
        fh.write(",".join(["", *mk.chr]) + "\n")
        fh.write(",".join(["", *(f"{x:.2f}" for x in mk.cM)]) + "\n")
        for i in good:
            fh.write(",".join([entries[i], *calls[i]]) + "\n")

    # workbook
    wb = Workbook()
    wb.remove(wb.active)
    ws = write_sheet(
        wb, "Lines", line_df,
        {"Mean depth": "0.00", "% A": "0.0", "% H": "0.0", "% B": "0.0",
         "% no call": "0.0", "Breakpoints": "0"},
        {"Entry": 22, "Duplicate of": 14})
    fills = {"FAILED": "F4C7C3", "OFF-TYPE": "FCE8B2", "DUPLICATE": "D9E2F3",
             "CONTROL": "E7E6E6"}
    for row in ws.iter_rows(min_row=2):
        if row[3].value in fills:
            row[3].fill = PatternFill("solid", fgColor=fills[row[3].value])
    bp_df = pd.DataFrame(
        [r for i in good for r in breaks[i]],
        columns=["Entry", "Chromosome", "State before", "State after",
                 "Last marker before (bp)", "First marker after (bp)",
                 "Interval size (kb)", "Midpoint (cM)"])
    bp_df["Chromosome"] = bp_df.Chromosome.map(chrom_cell)
    write_sheet(wb, "Breakpoints", bp_df,
                {"Last marker before (bp)": "#,##0",
                 "First marker after (bp)": "#,##0",
                 "Interval size (kb)": "#,##0.0", "Midpoint (cM)": "0.00"},
                {"Last marker before (bp)": 17, "First marker after (bp)": 17})
    tr_df, flanks = trait_table(traits, mk, entries[good], calls[good])
    ws = write_sheet(wb, "Trait loci", tr_df, {}, {"Favorable loci": 12})
    green = PatternFill("solid", fgColor="C6E0B4")
    for i, t in enumerate(traits.itertuples()):
        for cell in ws[get_column_letter(i + 2)][1:]:
            cell.alignment = Alignment(horizontal="center")
            if cell.value == t.favorable_parent:
                cell.fill = green
        head = ws.cell(1, i + 2)
        head.alignment = Alignment(horizontal="center", vertical="center")
        text = f"{t.trait}\nchr {t.chr}: {t.pos_bp:,} bp\nFavorable: {t.favorable_parent}"
        if flanks[i]:
            text += f"\nFlanks: {mk.id.iloc[flanks[i][0]]}, {mk.id.iloc[flanks[i][1]]}"
        head.comment = Comment(text, "call_parents.py", width=280, height=110)
    mark_df = pd.DataFrame({
        "ID": table.id, "Chromosome": table.chr.map(chrom_cell),
        "Position (bp)": table.pos, "cM": table.cM,
        "Used": np.where(table.reason == "", "Yes", "No"),
        "Reason not used": table.reason.where(table.reason != "", None),
        "LOD at own position": table.own_lod,
        "Links to chromosome": [None if c is None else chrom_cell(c)
                                for c in table.link_chr],
        "Links near (cM)": table.link_cM, "LOD there": table.link_lod})
    write_sheet(wb, "Markers", mark_df,
                {"Position (bp)": "#,##0", "cM": "0.00",
                 "LOD at own position": "0.0",
                 "Links near (cM)": "0.00", "LOD there": "0.0"},
                {"ID": 15, "Position (bp)": 14, "Reason not used": 34})
    xfile = os.path.join(opt.output_folder, f"{opt.prefix}_RIL_report.xlsx")
    wb.save(xfile)

    # summary
    print(f"Sites in VCF            {len(table)}")
    for reason, n in table.reason[table.reason != ""].value_counts().items():
        print(f"  {reason:<40}{n}")
    print(f"Retained markers        {n_mk}")
    print(f"Sequencing error        {err:.4f} per read")
    print("Markers removed as not linked to their neighbors:")
    for r in table[table.reason == "Not linked to its neighbors"].itertuples():
        to = (f"links to chr {r.link_chr} near {r.link_cM:.1f} cM (LOD "
              f"{r.link_lod:.1f})" if r.link_chr else "no clear linkage elsewhere")
        print(f"  {r.id}  LOD at own position {r.own_lod:.1f}; {to}")
    print("Line status             " + ", ".join(
        f"{n} {s}" for s, n in pd.Series(status).value_counts().items()))
    for i in np.where(np.isin(status, ["FAILED", "OFF-TYPE", "CONTROL"]))[0]:
        print(f"  {entries[i]}: {status[i]}, depth {depth[i]:.2f}"
              + ("" if failed[i] else f", {100 * share['H'][i]:.1f}% H"))
        if status[i] == "CONTROL":
            print(f"    Viterbi state H at {(path[i] == 'H').sum()} of {n_mk} "
                  f"markers; {(calls[i] == '-').sum()} dashes")
            if (path[i] != "H").any():
                warn(f"the F1 control {entries[i]} does not read H throughout.")
    for e, hits in dup.items():
        for o, f, n in hits:
            if e < o:
                print(f"  {e} = {o}: {100 * f:.2f}% of {n} markers agree")
    print(f"Breakpoints             {len(bp_df)} in {len(good)} lines")
    for w in WARNINGS:
        print("WARNING: " + w)
    print(f"Wrote {gfile}\nWrote {xfile}")


if __name__ == "__main__":
    main()
```

## DVR\_genotypes.csv

[Open the file](output/DVR_genotypes.csv) · CSV table, 256 KB

| id | S01\_12276 | S01\_172970 | S01\_839065 | S01\_1318040 | S01\_1338685 | S01\_1348483 | S01\_1460905 | S01\_2417732 | S01\_3053097 | S01\_3134016 | S01\_3600011 | S01\_3812261 | S01\_3932538 | S01\_3948748 | S01\_4055254 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
|   | 0.05 | 0.77 | 3.71 | 5.83 | 5.93 | 5.97 | 6.47 | 10.73 | 13.61 | 13.97 | 16.08 | 17.04 | 17.58 | 17.66 | 18.14 |
| DVR-001 | B | B | B | B | B | B | B | A | A | A | A | A | A | A | A |
| DVR-002 | A | A | A | A | A | A | A | - | - | B | B | B | B | B | B |
| DVR-004 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-005 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-006 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-007 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-009 | A | - | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-010 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-011 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-013 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-015 | - | - | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-016 | A | A | A | A | A | A | A | A | A | A | B | B | B | B | B |
| DVR-017 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-018 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-020 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-021 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-022 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-023 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-024 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-025 | - | - | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-026 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-028 | A | A | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-029 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-030 | - | - | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-031 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-032 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-033 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-034 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-035 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-036 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-037 | - | - | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-038 | - | - | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-039 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-040 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-041 | B | B | B | B | B | B | B | - | H | H | H | H | H | H | H |
| DVR-042 | - | - | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-045 | - | - | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-046 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-047 | A | A | A | A | A | A | A | B | B | B | B | B | B | B | B |
| DVR-048 | - | - | - | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-049 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-051 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-052 | - | - | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-054 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-055 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-056 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-057 | B | - | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-058 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-059 | - | - | A | A | A | A | A | - | - | - | B | B | B | B | B |
| DVR-060 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-062 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-063 | A | A | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-064 | - | - | A | A | A | A | A | A | A | A | - | - | B | B | B |
| DVR-065 | - | - | A | A | A | A | A | A | A | A | A | A | A | A | A |
| DVR-066 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-067 | B | B | B | B | B | B | B | B | B | B | B | B | B | B | B |
| DVR-068 | - | - | A | A | A | A | A | A | A | A | A | A | A | A | A |

… (30 more rows and more columns in the original file)

## DVR\_RIL\_report.xlsx

[Open the file](output/DVR_RIL_report.xlsx) · Excel workbook, 248 KB

**Sheet: Lines**

| Entry | Generation | Mean depth | Status | Duplicate of | % A | % H | % B | % no call | Breakpoints |
|---|---|---|---|---|---|---|---|---|---|
| DVR-001 | F6 | 2.0266 | PASS |   | 50.3067 | 3.2209 | 46.4724 | 2.7591 | 21 |
| DVR-002 | F6 | 3.1205 | PASS |   | 45.8652 | 2.3737 | 51.7611 | 2.61 | 27 |
| DVR-004 | F6 | 1.0443 | PASS |   | 51.1485 | 0 | 48.8515 | 2.61 | 12 |
| DVR-005 | F6 | 2.7827 | PASS |   | 53.5061 | 4.497 | 41.997 | 2.1626 | 27 |
| DVR-006 | F6 | 2.595 | PASS |   | 30.6809 | 2.9839 | 66.3351 | 2.5354 | 25 |
| DVR-007 | F6 | 1.4294 | PASS |   | 49.0076 | 0.9924 | 50 | 2.3117 | 18 |
| DVR-009 | F6 | 2.4516 | PASS |   | 44.4276 | 0.6823 | 54.8901 | 1.6406 | 24 |
| DVR-010 | F6 | 1.2602 | PASS |   | 35.1121 | 0.0773 | 64.8105 | 3.5794 | 18 |
| DVR-011 | F6 | 1.9453 | PASS |   | 40.678 | 2.8505 | 56.4715 | 3.2066 | 22 |
| DVR-012 | F6 | 0.048 | FAILED |   |   |   |   | 100 |   |
| DVR-013 | F5 | 1.1848 | PASS |   | 57.3984 | 4.7154 | 37.8862 | 8.2774 | 27 |
| DVR-015 | F5 | 1.5565 | PASS |   | 57.0433 | 3.2508 | 39.7059 | 3.654 | 21 |
| DVR-016 | F6 | 2.1146 | PASS |   | 53.5769 | 3.4247 | 42.9985 | 2.0134 | 21 |
| DVR-017 | F6 | 1.3548 | PASS |   | 52.9734 | 0.313 | 46.7136 | 4.698 | 22 |
| DVR-018 | F6 | 1.9076 | PASS |   | 44.8598 | 4.5171 | 50.6231 | 4.2506 | 23 |
| DVR-020 | F6 | 1.2498 | PASS |   | 18.793 | 2.521 | 78.686 | 2.3863 | 11 |
| DVR-021 | F6 | 1.9845 | PASS |   | 46.5438 | 2.2273 | 51.2289 | 2.9083 | 22 |
| DVR-022 | F6 | 1.7265 | PASS |   | 48.4895 | 1.7041 | 49.8064 | 3.7286 | 21 |
| DVR-023 | F6 | 1.9172 | PASS |   | 66.2287 | 3.2457 | 30.5255 | 3.5048 | 26 |
| DVR-024 | F6 | 1.3585 | PASS |   | 43.6335 | 0.3882 | 55.9783 | 3.9523 | 22 |
| DVR-025 | F6 | 0.9941 | PASS |   | 54.9564 | 1.4274 | 43.6162 | 5.9657 | 18 |
| DVR-026 | F6 | 1.7472 | PASS |   | 40.8397 | 4.5802 | 54.5802 | 2.3117 | 20 |
| DVR-028 | F6 | 2.8248 | PASS |   | 32.4962 | 0.9893 | 66.5145 | 2.0134 | 24 |
| DVR-029 | F6 | 1.4198 | PASS |   | 69.8748 | 0.3912 | 29.734 | 4.698 | 22 |
| DVR-030 | F6 | 1.1715 | PASS |   | 38.5681 | 1.1547 | 60.2771 | 3.132 | 11 |
| DVR-031 | F6 | 1.422 | PASS |   | 45.5939 | 0.8429 | 53.5632 | 2.6846 | 17 |
| DVR-032 | F6 | 1.9808 | PASS |   | 39.8596 | 3.5881 | 56.5523 | 4.3997 | 24 |
| DVR-033 | F6 | 1.7177 | PASS |   | 59.6911 | 1.5444 | 38.7645 | 3.4303 | 21 |
| DVR-034 | F6 | 1.9409 | PASS |   | 50.9491 | 0.3797 | 48.6712 | 1.7897 | 22 |
| DVR-035 | F6 | 3.102 | PASS |   | 51.341 | 3.0651 | 45.5939 | 2.6846 | 28 |
| DVR-036 | F6 | 3.459 | PASS |   | 72.9811 | 1.3585 | 25.6604 | 1.1931 | 23 |
| DVR-037 | F6 | 0.8522 | DUPLICATE | DVR-038 | 58.5875 | 2.2472 | 39.1653 | 7.0843 | 21 |
| DVR-038 | F6 | 1.255 | DUPLICATE | DVR-037 | 57.4016 | 3.5433 | 39.0551 | 5.2946 | 20 |
| DVR-039 | F5 | 1.5388 | PASS |   | 36.8006 | 1.3396 | 61.8597 | 5.3691 | 25 |
| DVR-040 | F6 | 1.7317 | PASS |   | 45.7944 | 5.0623 | 49.1433 | 4.2506 | 22 |
| DVR-041 | F6 | 2.4782 | PASS |   | 39.3354 | 1.7002 | 58.9645 | 3.5048 | 24 |
| DVR-042 | F6 | 1.0606 | PASS |   | 54.6887 | 0.5516 | 44.7597 | 5.3691 | 17 |
| DVR-045 | F6 | 1.8374 | PASS |   | 52.8771 | 2.0218 | 45.1011 | 4.1014 | 28 |
| DVR-046 | F6 | 1.5713 | PASS |   | 45.8779 | 0.229 | 53.8931 | 2.3117 | 22 |
| DVR-047 | F6 | 2.1367 | PASS |   | 41.7047 | 2.8158 | 55.4795 | 2.0134 | 18 |
| DVR-048 | F5 | 2.0096 | PASS |   | 38.6997 | 8.5139 | 52.7864 | 3.654 | 23 |
| DVR-049 | F6 | 3.0163 | PASS |   | 67.8975 | 0 | 32.1025 | 1.044 | 22 |
| DVR-050 | F6 | 0.1109 | FAILED |   |   |   |   | 100 |   |
| DVR-051 | F6 | 1.7443 | PASS |   | 61.8125 | 3.718 | 34.4694 | 3.7286 | 21 |
| DVR-052 | F6 | 1.8426 | PASS |   | 41.8658 | 5.2429 | 52.8913 | 3.2811 | 25 |
| DVR-054 | F6 | 2.8803 | PASS |   | 44.0755 | 0.6038 | 55.3208 | 1.1931 | 18 |
| DVR-055 | F6 | 1.4812 | PASS |   | 48.3155 | 2.6034 | 49.0812 | 2.61 | 14 |
| DVR-056 | F6 | 2.3991 | PASS |   | 47.032 | 0.3044 | 52.6636 | 2.0134 | 27 |
| DVR-057 | F6 | 2.1005 | PASS |   | 71.0807 | 2.0548 | 26.8645 | 2.0134 | 19 |
| DVR-058 | F6 | 2.5676 | PASS |   | 43.8168 | 4.1985 | 51.9847 | 2.3117 | 24 |
| DVR-059 | F6 | 1.2395 | PASS |   | 45.8009 | 0 | 54.1991 | 4.1014 | 21 |
| DVR-060 | F5 | 1.9557 | PASS |   | 42.535 | 4.8989 | 52.5661 | 4.1014 | 23 |
| DVR-061 | F6 | 2.439 | OFF-TYPE |   | 11.0143 | 41.9176 | 47.0681 | 5.8911 | 16 |
| DVR-062 | F6 | 1.527 | PASS |   | 47.4178 | 1.7997 | 50.7825 | 4.698 | 31 |
| DVR-063 | F6 | 2.3474 | PASS |   | 26.4844 | 4.2188 | 69.2969 | 4.5488 | 22 |
| DVR-064 | F6 | 1.6016 | PASS |   | 34.2357 | 3.2643 | 62.5 | 6.3386 | 28 |
| DVR-065 | F6 | 2.1693 | PASS |   | 59.5583 | 0.7616 | 39.6801 | 2.088 | 25 |
| DVR-066 | F6 | 1.1552 | PASS |   | 52.1671 | 1.7336 | 46.0993 | 5.3691 | 22 |
| DVR-067 | F6 | 3.1146 | PASS |   | 42.1805 | 0.6015 | 57.218 | 0.8203 | 23 |

… (33 more rows in the original file)

**Sheet: Breakpoints**

| Entry | Chromosome | State before | State after | Last marker before (bp) | First marker after (bp) | Interval size (kb) | Midpoint (cM) |
|---|---|---|---|---|---|---|---|
| DVR-001 | 1 | B | A | 1460905 | 2417732 | 956.827 | 8.5984 |
| DVR-001 | 2 | B | A | 320467 | 664005 | 343.538 | 1.9405 |
| DVR-001 | 2 | A | B | 22642459 | 23385670 | 743.211 | 73.1977 |
| DVR-001 | 2 | B | A | 24030483 | 24212644 | 182.161 | 80.6722 |
| DVR-001 | 3 | B | A | 25290122 | 25507563 | 217.441 | 62.8111 |
| DVR-001 | 4 | B | A | 9975156 | 10196374 | 221.218 | 48.8588 |
| DVR-001 | 4 | A | B | 25098022 | 25286686 | 188.664 | 72.1307 |
| DVR-001 | 4 | B | H | 27454885 | 27626302 | 171.417 | 82.7183 |
| DVR-001 | 4 | H | A | 30566223 | 31409312 | 843.089 | 97.4367 |
| DVR-001 | 5 | B | H | 25559730 | 26264272 | 704.542 | 87.9388 |
| DVR-001 | 5 | H | A | 27217385 | 27862291 | 644.906 | 94.2273 |
| DVR-001 | 6 | B | H | 31630532 | 32083389 | 452.857 | 77.43 |
| DVR-001 | 6 | H | B | 32550596 | 32809109 | 258.513 | 81.3496 |
| DVR-001 | 7 | A | H | 645770 | 894528 | 248.758 | 4.81 |
| DVR-001 | 7 | H | A | 4929222 | 5300338 | 371.116 | 28.5519 |
| DVR-001 | 7 | A | B | 14002977 | 16783554 | 2780.58 | 51.91 |
| DVR-001 | 8 | B | A | 11556729 | 12069359 | 512.63 | 31.6464 |
| DVR-001 | 8 | A | B | 31287713 | 32207571 | 919.858 | 88.092 |
| DVR-001 | 10 | A | B | 18178965 | 18700913 | 521.948 | 46.9806 |
| DVR-001 | 10 | B | A | 21743703 | 22083668 | 339.965 | 65.1391 |
| DVR-001 | 11 | B | A | 6776383 | 7243769 | 467.386 | 25.3448 |
| DVR-002 | 1 | A | B | 1460905 | 2417732 | 956.827 | 8.5984 |
| DVR-002 | 2 | B | A | 664005 | 1324783 | 660.778 | 3.9202 |
| DVR-002 | 3 | B | A | 4757431 | 5274365 | 516.934 | 21.0881 |
| DVR-002 | 4 | A | B | 13809 | 687170 | 673.361 | 1.9846 |
| DVR-002 | 4 | B | H | 4525586 | 4615992 | 90.406 | 25.6165 |
| DVR-002 | 4 | H | A | 5837712 | 6029011 | 191.299 | 32.2576 |
| DVR-002 | 4 | A | B | 7103870 | 9268891 | 2165.02 | 42.346 |
| DVR-002 | 4 | B | A | 11476985 | 12301517 | 824.532 | 52.147 |
| DVR-002 | 4 | A | B | 31524099 | 32500471 | 976.372 | 101.362 |
| DVR-002 | 5 | A | B | 651678 | 805469 | 153.791 | 4.3671 |
| DVR-002 | 6 | A | B | 10672529 | 11518929 | 846.4 | 41.1554 |
| DVR-002 | 7 | B | A | 20484556 | 21532272 | 1047.72 | 59.4463 |
| DVR-002 | 8 | A | B | 897846 | 1152509 | 254.663 | 4.3724 |
| DVR-002 | 8 | B | H | 5394085 | 5636486 | 242.401 | 22.3175 |
| DVR-002 | 8 | H | A | 9097460 | 10658683 | 1561.22 | 29.4006 |
| DVR-002 | 8 | A | B | 24600321 | 24995434 | 395.113 | 54.6359 |
| DVR-002 | 9 | B | A | 11487568 | 12792365 | 1304.8 | 27.2899 |
| DVR-002 | 9 | A | H | 17091973 | 17214906 | 122.933 | 44.3245 |
| DVR-002 | 9 | H | A | 18396743 | 19523670 | 1126.93 | 51.9824 |
| DVR-002 | 10 | A | B | 18874699 | 19506246 | 631.547 | 49.8547 |
| DVR-002 | 10 | B | H | 22083668 | 22444867 | 361.199 | 66.8369 |
| DVR-002 | 10 | H | A | 23429268 | 23641418 | 212.15 | 73.2188 |
| DVR-002 | 10 | A | H | 25410367 | 25731105 | 320.738 | 83.7858 |
| DVR-002 | 11 | B | A | 19878012 | 20774950 | 896.938 | 39.9415 |
| DVR-002 | 11 | A | B | 29649449 | 29825430 | 175.981 | 74.6586 |
| DVR-002 | 11 | B | A | 30939982 | 31639359 | 699.377 | 83.4878 |
| DVR-002 | 12 | B | A | 20476172 | 20826325 | 350.153 | 56.7341 |
| DVR-004 | 2 | A | B | 15522476 | 16540186 | 1017.71 | 36.1184 |
| DVR-004 | 2 | B | A | 21233562 | 21473027 | 239.465 | 61.254 |
| DVR-004 | 2 | A | B | 22642459 | 23385670 | 743.211 | 73.1977 |
| DVR-004 | 3 | A | B | 5274365 | 6073394 | 799.029 | 23.4815 |
| DVR-004 | 4 | B | A | 20374879 | 21460941 | 1086.06 | 60.2881 |
| DVR-004 | 4 | A | B | 25572359 | 26236294 | 663.935 | 74.9995 |
| DVR-004 | 6 | B | A | 2886824 | 3681864 | 795.04 | 14.3189 |
| DVR-004 | 6 | A | B | 8448952 | 9047622 | 598.67 | 35.5704 |
| DVR-004 | 6 | B | A | 34865110 | 35452774 | 587.664 | 93.2395 |
| DVR-004 | 6 | A | B | 36490970 | 37134258 | 643.288 | 101.594 |
| DVR-004 | 10 | A | B | 6746600 | 7185384 | 438.784 | 26.5751 |

… (1,875 more rows in the original file)

**Sheet: Trait loci**

| Entry | QPm-5.1 | QFw-9.1 | QAg-2.1 | QSsc-3.2 | QNet-6.1 | QFf-11.1 | Favorable loci |
|---|---|---|---|---|---|---|---|
| DVR-045 | A | B | B | A | A | A | 5 |
| DVR-002 | B | B | A | A | A | B | 4 |
| DVR-006 | B | B | A | A | B | A | 4 |
| DVR-022 | A | A | B | A | A | A | 4 |
| DVR-025 | A | B | B | A | B | A | 4 |
| DVR-030 | B | B | B | A | B | B | 4 |
| DVR-033 | B | B | A | A | B | A | 4 |
| DVR-035 | B | A | B | B | A | A | 4 |
| DVR-039 | A | B | B | A | B | A | 4 |
| DVR-042 | B | B | A | A | A | B | 4 |
| DVR-051 | A | A | B | A | A | A | 4 |
| DVR-055 | B | B | A | B | A | A | 4 |
| DVR-056 | B | B | B | B | B | A | 4 |
| DVR-062 | B | - | B | B | A | A | 4 |
| DVR-063 | B | B | B | B | A | B | 4 |
| DVR-066 | - | B | B | A | A | B | 4 |
| DVR-067 | B | A | B | A | A | B | 4 |
| DVR-073 | B | B | A | A | A | - | 4 |
| DVR-087 | B | B | A | A | B | A | 4 |
| DVR-092 | A | B | B | A | B | A | 4 |
| DVR-098 | A | B | H | A | A | A | 4 |
| DVR-103 | B | B | A | A | B | A | 4 |
| DVR-004 | A | B | A | B | A | A | 3 |
| DVR-007 | A | A | B | B | A | A | 3 |
| DVR-009 | A | B | A | A | B | A | 3 |
| DVR-011 | B | A | B | A | B | - | 3 |
| DVR-016 | B | A | A | A | B | A | 3 |
| DVR-018 | B | A | B | H | A | B | 3 |
| DVR-026 | - | B | B | A | B | REC | 3 |
| DVR-028 | B | A | B | A | B | - | 3 |
| DVR-031 | B | A | B | B | A | B | 3 |
| DVR-032 | B | A | A | A | A | B | 3 |
| DVR-036 | A | A | B | B | A | A | 3 |
| DVR-040 | H | A | B | A | B | A | 3 |
| DVR-041 | A | B | B | B | A | B | 3 |
| DVR-057 | B | A | A | A | B | A | 3 |
| DVR-064 | B | A | B | B | A | B | 3 |
| DVR-065 | A | B | A | B | A | A | 3 |
| DVR-068 | B | A | B | A | B | B | 3 |
| DVR-071 | B | A | B | A | B | B | 3 |
| DVR-072 | B | B | A | B | A | B | 3 |
| DVR-077 | A | B | B | B | A | B | 3 |
| DVR-078 | B | A | A | A | B | A | 3 |
| DVR-080 | B | H | A | A | B | A | 3 |
| DVR-082 | B | A | B | B | A | - | 3 |
| DVR-084 | A | B | A | A | A | B | 3 |
| DVR-085 | B | B | A | B | REC | A | 3 |
| DVR-086 | A | B | B | B | A | REC | 3 |
| DVR-090 | A | A | B | A | B | A | 3 |
| DVR-091 | B | A | A | A | B | A | 3 |
| DVR-096 | - | B | A | A | B | A | 3 |
| DVR-101 | B | - | B | A | B | B | 3 |
| DVR-104 | A | A | B | B | A | A | 3 |
| DVR-001 | B | A | A | B | B | A | 2 |
| DVR-013 | B | A | A | A | B | B | 2 |
| DVR-015 | A | A | B | B | A | B | 2 |
| DVR-020 | A | A | B | A | B | B | 2 |
| DVR-023 | A | A | A | A | H | A | 2 |
| DVR-029 | A | A | A | A | A | B | 2 |

… (28 more rows in the original file)

**Sheet: Markers**

| ID | Chromosome | Position (bp) | cM | Used | Reason not used | LOD at own position | Links to chromosome | Links near (cM) | LOD there |
|---|---|---|---|---|---|---|---|---|---|
| S01\_12276 | 1 | 12276 | 0.0543 | Yes |   |   |   |   |   |
| S01\_172970 | 1 | 172970 | 0.7656 | Yes |   |   |   |   |   |
| S01\_839065 | 1 | 839065 | 3.7137 | Yes |   |   |   |   |   |
| S01\_1247061 | 1 | 1247061 | 5.5196 | No | FILTER not PASS |   |   |   |   |
| S01\_1318040 | 1 | 1318040 | 5.8337 | Yes |   |   |   |   |   |
| S01\_1338685 | 1 | 1338685 | 5.9251 | Yes |   |   |   |   |   |
| S01\_1348483 | 1 | 1348483 | 5.9685 | Yes |   |   |   |   |   |
| S01\_1460905 | 1 | 1460905 | 6.4661 | Yes |   |   |   |   |   |
| S01\_1733205 | 1 | 1733205 | 7.6713 | No | Parent depth below 10 reads |   |   |   |   |
| S01\_1801323 | 1 | 1801323 | 7.9728 | No | Minor allele above 5% in a parent |   |   |   |   |
| S01\_2417732 | 1 | 2417732 | 10.7308 | Yes |   |   |   |   |   |
| S01\_2505460 | 1 | 2505460 | 11.1277 | No | Parent depth below 10 reads |   |   |   |   |
| S01\_3053097 | 1 | 3053097 | 13.6053 | Yes |   |   |   |   |   |
| S01\_3134016 | 1 | 3134016 | 13.9714 | Yes |   |   |   |   |   |
| S01\_3600011 | 1 | 3600011 | 16.0796 | Yes |   |   |   |   |   |
| S01\_3812261 | 1 | 3812261 | 17.0399 | Yes |   |   |   |   |   |
| S01\_3932538 | 1 | 3932538 | 17.584 | Yes |   |   |   |   |   |
| S01\_3948748 | 1 | 3948748 | 17.6574 | Yes |   |   |   |   |   |
| S01\_3968124 | 1 | 3968124 | 17.745 | No | Parents carry the same allele |   |   |   |   |
| S01\_4055254 | 1 | 4055254 | 18.1392 | Yes |   |   |   |   |   |
| S01\_4167935 | 1 | 4167935 | 18.649 | Yes |   |   |   |   |   |
| S01\_4331225 | 1 | 4331225 | 19.3878 | Yes |   |   |   |   |   |
| S01\_4376529 | 1 | 4376529 | 19.5927 | Yes |   |   |   |   |   |
| S01\_4522524 | 1 | 4522524 | 20.2533 | Yes |   |   |   |   |   |
| S01\_4528003 | 1 | 4528003 | 20.278 | Yes |   |   |   |   |   |
| S01\_4710137 | 1 | 4710137 | 21.1021 | No | Parents carry the same allele |   |   |   |   |
| S01\_4967400 | 1 | 4967400 | 22.266 | No | Parents carry the same allele |   |   |   |   |
| S01\_5066618 | 1 | 5066618 | 22.7148 | Yes |   |   |   |   |   |
| S01\_5231276 | 1 | 5231276 | 23.4598 | No | Parents carry the same allele |   |   |   |   |
| S01\_5275503 | 1 | 5275503 | 23.6599 | No | Minor allele above 5% in a parent |   |   |   |   |
| S01\_5289357 | 1 | 5289357 | 23.7226 | Yes |   |   |   |   |   |
| S01\_5416698 | 1 | 5416698 | 24.2987 | No | Parent depth below 10 reads |   |   |   |   |
| S01\_5496852 | 1 | 5496852 | 24.6613 | Yes |   |   |   |   |   |
| S01\_5712887 | 1 | 5712887 | 25.6387 | No | Parents carry the same allele |   |   |   |   |
| S01\_5737097 | 1 | 5737097 | 25.7482 | Yes |   |   |   |   |   |
| S01\_5876792 | 1 | 5876792 | 26.3802 | Yes |   |   |   |   |   |
| S01\_5924490 | 1 | 5924490 | 26.596 | Yes |   |   |   |   |   |
| S01\_6151934 | 1 | 6151934 | 27.3913 | Yes |   |   |   |   |   |
| S01\_6243539 | 1 | 6243539 | 27.6855 | No | Minor allele above 5% in a parent |   |   |   |   |
| S01\_6252772 | 1 | 6252772 | 27.7151 | Yes |   |   |   |   |   |
| S01\_6395101 | 1 | 6395101 | 28.1721 | No | Parent depth below 10 reads |   |   |   |   |
| S01\_6532183 | 1 | 6532183 | 28.6122 | No | Minor allele above 5% in a parent |   |   |   |   |
| S01\_6632601 | 1 | 6632601 | 28.9347 | Yes |   |   |   |   |   |
| S01\_6910272 | 1 | 6910272 | 29.8262 | No | Parent depth below 10 reads |   |   |   |   |
| S01\_6981608 | 1 | 6981608 | 30.0552 | No | FILTER not PASS |   |   |   |   |
| S01\_7298271 | 1 | 7298271 | 31.072 | Yes |   |   |   |   |   |
| S01\_7329313 | 1 | 7329313 | 31.1717 | Yes |   |   |   |   |   |
| S01\_7340726 | 1 | 7340726 | 31.2083 | Yes |   |   |   |   |   |
| S01\_7489032 | 1 | 7489032 | 31.6845 | Yes |   |   |   |   |   |
| S01\_7519594 | 1 | 7519594 | 31.7826 | Yes |   |   |   |   |   |
| S01\_7598150 | 1 | 7598150 | 32.0348 | Yes |   |   |   |   |   |
| S01\_7750950 | 1 | 7750950 | 32.5254 | Yes |   |   |   |   |   |
| S01\_8164709 | 1 | 8164709 | 33.8539 | No | Minor allele above 5% in a parent |   |   |   |   |
| S01\_8353026 | 1 | 8353026 | 34.4586 | Yes |   |   |   |   |   |
| S01\_9266152 | 1 | 9266152 | 36.6038 | No | Minor allele above 5% in a parent |   |   |   |   |
| S01\_9383366 | 1 | 9383366 | 36.806 | Yes |   |   |   |   |   |
| S01\_9423518 | 1 | 9423518 | 36.8753 | Yes |   |   |   |   |   |
| S01\_9504528 | 1 | 9504528 | 37.0151 | Yes |   |   |   |   |   |
| S01\_9511890 | 1 | 9511890 | 37.0278 | Yes |   |   |   |   |   |

… (2,035 more rows in the original file)
