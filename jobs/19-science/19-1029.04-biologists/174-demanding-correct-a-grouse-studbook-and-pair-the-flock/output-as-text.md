# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## flock\_genetics.py

[Open the file](output/flock_genetics.py) · Python code, 73 KB

```
#!/usr/bin/env python3
"""
FLOCK GENETICS AND PAIRING, KVPGC-P-07 rev 4
============================================
Reads the files exactly as received, checks the studbook parents against DNA, works out F, mean
kinship (MK) and gene diversity (GD), picks the pairs, and writes one Excel workbook.

HOW TO RUN
  1. You need Python 3.9 or later with pandas, numpy and openpyxl.
  2. Put this script next to the "inputs" folder. From that folder type
         python flock_genetics.py
     or, if the folders are elsewhere,
         python flock_genetics.py --inputs path/to/inputs --output path/to/output
  3. It takes less than a minute. It never changes anything in "inputs".
  4. Read the lines it prints. Anything under "NEEDS A PERSON" is something the script would not decide
     by itself. The same list is on the "Open items" sheet of the workbook.

WHAT TO CHANGE FOR RUN 3  (all in the SETTINGS block just below)
  1. Save the lab's run 3 file in "inputs", unopened and unedited.
  2. Add its name to GENOTYPE_FILES, after run 2. The layout of run 1 (one line per marker) and of run 2
     (two columns per marker) are both recognised. Nothing else is needed to bring in the new DNA.
     Run 3 must include at least 3 birds (6 is better) that were typed before. Sizes drift between runs
     and those birds are how the script lines the runs up. Ask the lab for them when samples are sent.
  3. If you also have newer versions of the studbook, breeding log or health check, change those names.
  4. For the next year-end, also change CENSUS, PRIOR_CENSUS, BREEDING_YEAR and PENS, and put the GD
     reported for the previous year-end in PUBLISHED_GD.
  If a bird dies or is injured before pairing, add its SB number to DO_NOT_PAIR and run again.
"""

# ------------------------------------------------------------------------------------------- SETTINGS
STUDBOOK = "studbook_export_2026-01-05.csv"
BREEDING_LOG = "breeding_log_2017-2025.xlsx"
HEALTH_CHECK = "fall_health_check_2025.xlsx"
PREVIOUS_GENETICS = "flock_genetics_yearend_2024.xlsx"     # only used to show we can reproduce it; "" to skip
GENOTYPE_FILES = [
    "genotypes_run1_2022.csv",
    "genotypes_run2_2025.xlsx",
    # "genotypes_run3_2026.xlsx",      <- for run 3: remove the # and put in the real file name
]

CENSUS = "2025-12-31"
PRIOR_CENSUS = "2024-12-31"
PUBLISHED_GD = {"2024-12-31": 0.9567, "2023-12-31": 0.9611}   # as reported at the time
BREEDING_YEAR = 2026
PENS = {"Topeka": ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8"],
        "Red Hills": ["R1", "R2", "R3", "R4"]}
# Birds are only ever paired with birds at the same site. In 2026 Red Hills is closed until 1 June
# (J. Rojas, 8 January 2026).

DO_NOT_PAIR = []                       # SB numbers to keep out of the pens, for example [112, 156]
PAIRS_TO_REPORT = [(148, 116)]         # (cock, hen) pairs somebody has asked about

# From protocol P-07
MAX_PAIR_KINSHIP = 0.0625
CHICKS_PER_PAIR = 5
MAX_AGE = {"M": 5, "F": 4}
FOUNDER_TRIGGER = 0.0100               # 1.0 percentage point

# From the wild acquisition log, field sheets 18-03 and 19-01. Birds from one nest are brother and sister,
# not unrelated founders. "dam" is an SB number when the hen was caught with the eggs.
WILD_NESTS = [
    {"sheet": "18-03", "birds": [27, 28, 29], "dam": None,
     "log": "Acquisition log sheet 18-03: 11 eggs from one nest, hatched in our incubator 14 June 2018."},
    {"sheet": "19-01", "birds": [48, 49], "dam": 47,
     "log": "Acquisition log sheet 19-01: hen SB 47 netted on the nest, her eggs hatched in our incubator 9 June 2019."},
]

# DNA tubes whose labels were exchanged: (genotype file, band on tube 1, band on tube 2). The script prints
# the evidence, and leaves the labels alone if the exchange does not make the parents fit.
TUBE_SWAPS = [("genotypes_run1_2022.csv", "KV-1157", "KV-1158")]

# Parentage test. The gap in the data is wide: true parents miss at 0 or 1 marker, wrong ones at 7 or more.
MAX_MISS_OK = 1                        # up to this many markers may miss (typing error about 0.5% per allele)
MIN_MISS_WRONG = 3                     # this many or more means the recorded parents are wrong
# --------------------------------------------------------------------------------------- END OF SETTINGS

import argparse
import itertools
import os
import re
import sys
import time

import numpy as np
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

EPS = 1e-9
REVIEW = []          # things a person has to look at: (subject, what, suggested action)


def stop(msg):
    sys.exit("\nSTOPPED: " + msg + "\nNothing was written.")


def review(subject, what, action):
    REVIEW.append((subject, what, action))


# =========================================================================================== 1. READING
def path_of(folder, name):
    p = os.path.join(folder, name)
    if not os.path.exists(p):
        stop("cannot find %s. Check the file name in SETTINGS." % p)
    return p


def read_studbook(folder):
    d = pd.read_csv(path_of(folder, STUDBOOK), dtype=str, keep_default_na=False)
    d["SB"] = d["SB"].astype(int)
    d = d.set_index("SB", drop=False).sort_index()
    if d.index.duplicated().any():
        stop("the studbook has repeated SB numbers.")
    return d


def band_index(book):
    """Band -> SB, including bands that have since been replaced."""
    idx = {}
    for sb, r in book.iterrows():
        bands = [r["Band"]] + re.findall(r"old band\s+(KV-\d+)", r["Remarks"])
        for b in bands:
            if b in idx:
                stop("band %s belongs to two birds in the studbook." % b)
            idx[b] = sb
    return idx


def read_genotypes(folder, name):
    """Returns {band: {marker: (size, size)}} as measured. Failed calls are left out."""
    p = path_of(folder, name)
    d = pd.read_csv(p, dtype=str, keep_default_na=False) if p.lower().endswith(".csv") \
        else pd.read_excel(p, sheet_name=0)
    out = {}

    def num(v):
        try:
            v = float(v)
        except (TypeError, ValueError):
            return None
        return v if v > 0 else None            # NaN and 0 both fail this test

    if "Marker" in d.columns:                  # run 1 layout
        for _, r in d.iterrows():
            band = str(r["Sample Name"]).strip()
            if not band.startswith("KV-"):
                continue                       # negative controls
            a, b = num(r["Allele 1"]), num(r["Allele 2"])
            out.setdefault(band, {})
            if a:
                out[band][r["Marker"]] = (a, b or a)
    elif "Sample" in d.columns:                # run 2 layout
        markers = [c[:-2] for c in d.columns if str(c).endswith("_1")]
        for _, r in d.iterrows():
            band = str(r["Sample"]).strip()
            if not band.startswith("KV-"):
                continue
            out.setdefault(band, {})
            for m in markers:
                a, b = num(r[m + "_1"]), num(r[m + "_2"])
                if a:
                    out[band][m] = (a, b or a)
    else:
        stop("the layout of %s is not one this script knows." % name)
    return out


# ====================================================================== 2. ONE SET OF ALLELES FROM ALL RUNS
def combine_runs(folder, bands):
    runs = []
    for name in GENOTYPE_FILES:
        raw = read_genotypes(folder, name)
        unknown = [b for b in raw if b not in bands]
        if unknown:
            review(name, "Bands not in the studbook: %s" % ", ".join(unknown), "Find out which birds these are. Left out.")
        runs.append((name, {bands[b]: g for b, g in raw.items() if b in bands}))
    markers = []
    for _, g in runs:
        for bird in g.values():
            for m in bird:
                if m not in markers:
                    markers.append(m)
    markers.sort()

    # put every later run on the scale of the first, marker by marker, from the birds typed in both
    scale = {sb: {m: v for m, v in g.items()} for sb, g in runs[0][1].items()}
    shifts = []
    aligned = [(runs[0][0], runs[0][1])]
    for name, g in runs[1:]:
        refs = [sb for sb in g if sb in scale]
        if len(refs) < 3:
            stop("%s has only %d birds that were typed before. At least 3 are needed to line it up with the "
                 "earlier runs. Ask the lab to add reference birds." % (name, len(refs)))
        new = {sb: {} for sb in g}
        for m in markers:
            diff = [(x - y, sb) for sb in refs for x, y in zip(scale[sb].get(m, ()), g[sb].get(m, ()))]
            if len(diff) < 4:
                stop("%s: too few reference calls to line up marker %s." % (name, m))
            s = float(np.median([x for x, _ in diff]))
            off = sorted({sb for x, sb in diff if abs(x - s) > 0.8})
            if off:
                review("%s, %s" % (name, m), "Reference birds that do not agree between runs: SB %s"
                       % ", ".join(map(str, off)), "Could be a typing error or a mislabelled tube. Ask the lab.")
            s = float(np.mean([x for x, _ in diff if abs(x - s) <= 0.8]))
            shifts.append({"run": name, "marker": m, "shift": s, "refs": len(refs),
                           "lo": min(x for x, _ in diff), "hi": max(x for x, _ in diff)})
            for sb in g:
                if m in g[sb]:
                    new[sb][m] = tuple(x + s for x in g[sb][m])
        aligned.append((name, new))
        for sb in new:
            scale.setdefault(sb, {})
            for m, v in new[sb].items():
                scale[sb].setdefault(m, v)

    # group sizes into alleles: a new allele starts where there is a gap of more than 0.8 bp
    bins = {}
    for m in markers:
        xs = sorted(x for _, g in aligned for b in g.values() for x in b.get(m, ()))
        groups = [[xs[0]]]
        for x in xs[1:]:
            if x - groups[-1][-1] > 0.8:
                groups.append([x])
            else:
                groups[-1].append(x)
        wide = max(max(q) - min(q) for q in groups)
        if wide > 1.0:
            review(m, "One allele group is %.2f bp wide. The runs may not have lined up." % wide,
                   "Have a geneticist look at this marker before using the result.")
        bins[m] = [(min(q) - 0.01, max(q) + 0.01, int(round(np.mean(q)))) for q in groups]

    def allele(m, x):
        for lo, hi, name in bins[m]:
            if lo <= x <= hi:
                return name

    called = [(name, {sb: {m: tuple(sorted(allele(m, x) for x in v)) for m, v in b.items()} for sb, b in g.items()})
              for name, g in aligned]
    return called, markers, shifts, bins


def merge(called, swaps_by_run):
    """One genotype per bird. swaps_by_run: {run name: [(sb1, sb2)]}"""
    G, source = {}, {}
    for name, g in called:
        g = dict(g)
        for a, b in swaps_by_run.get(name, []):
            g[a], g[b] = g.get(b, {}), g.get(a, {})
        for sb, calls in g.items():
            G.setdefault(sb, {})
            source.setdefault(sb, []).append(name)
            for m, v in calls.items():
                if m in G[sb] and G[sb][m] != v:
                    review("SB %d, %s" % (sb, m), "Two runs give different alleles, %s and %s. The first is used."
                           % (G[sb][m], v), "One marker is a typing error. Several mean a mislabelled tube.")
                G[sb].setdefault(m, v)
    return {sb: g for sb, g in G.items() if g}, source


# ========================================================================================= 3. THE MARKERS
def het(v):
    return v[0] != v[1]


def classify_markers(G, markers, sex):
    """Z-linked: hens show one allele only. Null allele: too few heterozygotes in cocks and hens alike."""
    rows = []
    for m in markers:
        obs = {}
        for s in "MF":
            v = [G[b][m] for b in G if sex[b] == s and m in G[b]]
            obs[s] = (sum(map(het, v)), len(v))
        p = pd.Series([a for b in G if m in G[b] for a in G[b][m]]).value_counts(normalize=True)
        he = 1 - float((p ** 2).sum())
        hm, hf = obs["M"][0] / obs["M"][1], obs["F"][0] / obs["F"][1]
        if hf < 0.10 and hm > 0.5:
            kind = "Z-linked"
        elif hm < 0.75 * he and hf < 0.75 * he:
            kind = "null allele"
        else:
            kind = "autosomal"
        rows.append({"marker": m, "kind": kind, "alleles": len(p), "he": he, "hetM": obs["M"][0], "nM": obs["M"][1],
                     "hetF": obs["F"][0], "nF": obs["F"][1]})
    return rows


# ======================================================================================= 4. PARENTAGE TEST
class Tester:
    def __init__(self, G, mk):
        self.G = G
        self.auto = [r["marker"] for r in mk if r["kind"] == "autosomal"]
        self.z = [r["marker"] for r in mk if r["kind"] == "Z-linked"]
        self.null = [r["marker"] for r in mk if r["kind"] == "null allele"]

    def misses(self, chick, sire, dam, sex):
        """(markers that cannot be explained, markers compared). Untyped parents are passed over."""
        G, bad, n = self.G, [], 0
        gs, gd = G.get(sire, {}), G.get(dam, {})
        for m in self.auto + self.z:
            c = G[chick].get(m)
            if c is None:
                continue
            s, d = gs.get(m), gd.get(m)
            if m in self.z and sex == "F":       # a hen has one Z and it came from her sire
                if s:
                    n += 1
                    if c[0] not in s:
                        bad.append(m)
                continue
            if s is None and d is None:
                continue
            n += 1
            if not any((s is None or x in s) and (d is None or y in d) for x, y in (c, c[::-1])):
                bad.append(m)
        return bad, n

    def z_hets(self, b):
        v = [self.G[b][m] for m in self.z if m in self.G[b]]
        return sum(map(het, v)), len(v)


def alive_on(book, day):
    out = []
    for sb, r in book.iterrows():
        start = r["Acquired"] or r["Hatched"]
        if start <= day and (r["Status"] == "Alive" or r["StatusDate"] > day):
            out.append(sb)
    return out


def hatch_year(book, sb):
    return int(book.at[sb, "Hatched"][:4])


def read_log(folder):
    p = path_of(folder, BREEDING_LOG)
    pens = pd.read_excel(p, sheet_name="Pens", dtype=str, keep_default_na=False)
    hatch = pd.read_excel(p, sheet_name="Hatcher", dtype=str, keep_default_na=False)
    nest = {}
    numbers = lambda s: [int(x) for x in re.findall(r"\d+", s)]
    for _, r in pens.iterrows():
        cocks = numbers(r["Cock SB"]) + [int(x) for x in re.findall(r"SB (\d+) put in", r["Remarks"])]
        trays = [t for _, t in hatch.iterrows() if t["Season"] == r["Season"] and int(r["Pen"]) in numbers(t["Pens in tray"])]
        for sb in numbers(r["Banded SB numbers"]):
            nest[sb] = {"season": int(r["Season"]), "pen": int(r["Pen"]), "cocks": cocks, "listed": numbers(r["Cock SB"]),
                        "dam": int(r["Hen SB"]), "remark": r["Remarks"], "trays": trays}
    return nest


def tray_text(info):
    return "; ".join("hatcher %s tray %s, pens %s: %s" % (t["Hatch date"][:10], t["Tray"], t["Pens in tray"], t["Notes"])
                     for t in info["trays"] if t["Notes"] and t["Notes"] != "Divider used")


def check_parents(book, T, sex, nest):
    """Tests every typed captive bird. Returns one row per bird and the parents to use."""
    P = {sb: [r["Sire"], r["Dam"]] for sb, r in book.iterrows()}
    rows = []
    for sb in book.index:
        rs, rd = P[sb]
        if rs == "WILD" and rd == "WILD":
            continue
        info = nest.get(sb)
        row = {"sb": sb, "rec": (rs, rd), "use": (rs, rd), "n": None, "miss": None, "new_n": None, "new_miss": None,
               "next": None, "note": ""}
        rows.append(row)
        if info and rs.isdigit() and (int(rs) not in info["cocks"] or rd != str(info["dam"])):
            if sb not in T.G:
                review("SB %d" % sb, "Studbook parents %s x %s are not those in the breeding log." % (rs, rd), "Check the log.")
        if sb not in T.G:
            row["verdict"] = "Not typed"
            row["note"] = "No DNA. Sire is one of two cocks." if rs == "MULT" else "No DNA. Studbook parents used."
            continue
        if rs.isdigit() and rd.isdigit():
            bad, n = T.misses(sb, int(rs), int(rd), sex[sb])
            row["n"], row["miss"] = n, len(bad)
            untyped = [x for x in (rs, rd) if int(x) not in T.G]
            if untyped:
                row["note"] = "SB %s not typed, so only the other parent is tested." % " and ".join(untyped)
            if len(bad) <= MAX_MISS_OK:
                row["verdict"] = "Confirmed"
                if bad:
                    row["note"] = (row["note"] + " One miss (%s), taken as typing error." % bad[0]).strip()
                continue
            if len(bad) < MIN_MISS_WRONG:
                row["verdict"] = "Doubtful"
                review("SB %d" % sb, "Recorded parents miss at %d markers (%s). Too many for typing error, too few to reject."
                       % (len(bad), ", ".join(bad)), "Retype the bird. Recorded parents used for now.")
                continue
        # the recorded parents fail, or the sire is MULT: try every typed cock and hen in the flock that season
        year = hatch_year(book, sb)
        here = [b for b, r in book.iterrows() if b in T.G and hatch_year(book, b) < year and
                (r["Acquired"] or r["Hatched"]) < "%d-06-01" % year and (not r["StatusDate"] or r["StatusDate"] >= "%d-03-01" % year)]
        tried = []
        for s in (b for b in here if sex[b] == "M"):
            for d in (b for b in here if sex[b] == "F"):
                bad, n = T.misses(sb, s, d, sex[sb])
                if n >= 8:
                    tried.append((len(bad), s, d, n))
        tried.sort()
        fits = [x for x in tried if x[0] <= MAX_MISS_OK]
        if not tried:
            row["verdict"] = "Unresolved"
            review("SB %d" % sb, "DNA does not fit the recorded parents and there is nobody to compare with.", "Recorded parents kept for now.")
            continue
        # A close relative of the true parent can nearly fit, so the new pair must also have been penned together that
        # season: another cock that was with the same hen, or a pen that shared the hatcher tray.
        penned = {}
        for i in nest.values():
            if info and i["season"] == info["season"]:
                for ck in i["cocks"]:
                    penned[(ck, i["dam"])] = i
        logged = sorted(x for x in tried if (x[1], x[2]) in penned)
        best = logged[0] if logged else tried[0]
        row["new_miss"], row["new_n"] = best[0], best[3]
        row["next"] = logged[1][0] if len(logged) > 1 else None
        rest = [x for x in tried if x[1:3] != best[1:3]]
        row["next_any"] = rest[0] if rest else None
        new = (str(best[1]), str(best[2]))
        clear = bool(logged) and best[0] <= MAX_MISS_OK and (row["next"] is None or row["next"] >= MIN_MISS_WRONG) \
            and not (rest and rest[0][0] <= best[0])
        same_pen = bool(info) and best[2] == info["dam"] and best[1] in info["cocks"]
        pen = penned.get((best[1], best[2]))
        tray_pens = bool(pen) and bool({id_tray(t) for t in pen["trays"]} & {id_tray(t) for t in info["trays"]})
        if clear and (same_pen or tray_pens):
            row["use"], row["verdict"] = new, "Changed"
            row["tray"] = tray_pens and not same_pen
        else:
            row["verdict"] = "Unresolved"
            why = "Best fit among that season's pens is %s x %s, missing at %d of %d. Best in the whole flock is %d x %d, missing at %d." % (
                new + (best[0], best[3]) + tried[0][1:3] + tried[0][:1])
            review("SB %d" % sb, "DNA does not fit the recorded parents %s x %s. %s%s" % (
                rs, rd, why, " The breeding log does not explain a switch, so it may be a mislabelled tube." if fits else ""),
                "Recorded parents kept for now. Check tube labels and pen records.")
    return rows


def id_tray(t):
    return (t["Hatch date"], t["Tray"])


def suspect_swaps(called, markers_info, sex, book):
    """Looks for two tubes of one run that both fit once exchanged, where the bird's own chicks fail too."""
    out = []
    for name, g in called:
        G, _ = merge_quiet(called)
        T = Tester(G, markers_info)
        par = {sb: (int(r["Sire"]), int(r["Dam"])) for sb, r in book.iterrows() if r["Sire"].isdigit() and r["Dam"].isdigit()}
        kids = {}
        for c, (s, d) in par.items():
            kids.setdefault(s, []).append(c)
            kids.setdefault(d, []).append(c)

        def score(T, b):
            own = len(T.misses(b, par[b][0], par[b][1], sex[b])[0]) if b in par else 0
            ch = [len(T.misses(c, par[c][0], par[c][1], sex[c])[0]) for c in kids.get(b, []) if c in T.G]
            return own, ch
        failing = [b for b in g if b in par and b in G and score(T, b)[0] >= MIN_MISS_WRONG]
        for a, b in itertools.combinations(failing, 2):
            before = [score(T, x) for x in (a, b)]
            if not any(c >= MIN_MISS_WRONG for _, ch in before for c in ch):
                continue
            G2 = dict(G)
            G2[a], G2[b] = G[b], G[a]
            T2 = Tester(G2, markers_info)
            after = [score(T2, x) for x in (a, b)]
            # every chick of both must now fit, apart from chicks of a pen already known to be wrong
            if all(o <= MAX_MISS_OK for o, _ in after) and all(c <= MAX_MISS_OK for _, ch in after for c in ch):
                out.append((name, a, b, before, after))
    return out


def merge_quiet(called):
    n = len(REVIEW)
    r = merge(called, {})
    del REVIEW[n:]
    return r


# ==================================================================================== 5. WILD NEST MATES
def lod_fullsib(G, auto, freq, i, j):
    """log10 of how much better 'full brother/sister' explains two birds than 'unrelated'."""
    L, e = 0.0, 0.01
    for m in auto:
        if m not in G[i] or m not in G[j]:
            continue
        a, b, p = G[i][m], G[j][m], freq[m]
        pb = p[b[0]] ** 2 if not het(b) else 2 * p[b[0]] * p[b[1]]
        one = sum(0.5 * p[y] for x in a for y in p if tuple(sorted((x, y))) == b)
        like = 0.25 * pb + 0.5 * one + 0.25 * (a == b)
        L += np.log10(((1 - e) * like + e * pb) / pb)
    return L


# ============================================================================================ 6. KINSHIP
def kinship(P, half_sires=None, mult="half"):
    """P: {id: [sire, dam]} with 'WILD', 'MULT' or an id as text. MULT sires: half_sires gives the candidates and
    each counts for an equal share ('half'), or one is fixed, or 'unknown' treats the sire as unrelated."""
    half_sires = half_sires or {}
    key = {str(k): k for k in P}
    order, done = [], set()

    def add(k):
        stack = [k]
        while stack:
            x = stack[-1]
            if x in done:
                stack.pop()
                continue
            ps = [q for q in P[x] if q in key] + [str(q) for q in (half_sires.get(x, []) if P[x][0] == "MULT" else [])]
            need = [key[q] for q in ps if key[q] not in done]
            if need:
                stack.extend(need)
            else:
                done.add(x)
                order.append(x)
                stack.pop()
    for k in P:
        add(k)
    ix = {str(k): i for i, k in enumerate(order)}
    n = len(order)
    K = np.zeros((n, n))

    def vec(x, p):
        if p == "WILD":
            return np.zeros(n)
        if p == "MULT":
            c = half_sires.get(x, [])
            if mult == "unknown" or not c:
                return np.zeros(n)
            if mult != "half":
                c = [c[mult]]
            return sum(K[ix[str(q)]] for q in c) / len(c)
        return K[ix[p]]
    for i, x in enumerate(order):
        s, d = vec(x, P[x][0]), vec(x, P[x][1])
        row = 0.5 * (s + d)
        K[i, :i] = row[:i]
        K[:i, i] = row[:i]
        f = s[ix[P[x][1]]] if P[x][1] in ix else 0.0
        K[i, i] = 0.5 * (1 + f)
    return pd.DataFrame(K, index=order, columns=order)


def gene_diversity(K, flock):
    return 1 - float(K.loc[flock, flock].to_numpy().mean())


# ============================================================================================ 7. PAIRING
def max_matching(left, nb):
    """Largest set of pairs. nb: {cock: set of allowed hens}. Returns {hen: cock}."""
    got = {}

    def go(a, seen):
        for b in nb[a]:
            if b in seen:
                continue
            seen.add(b)
            if b not in got or go(got[b], seen):
                got[b] = a
                return True
        return False
    for a in left:
        go(a, set())
    return got


def projected_gd(K, flock, pairs):
    """P-07 section 4: add five chicks per pair to the year-end flock, no deaths. Done by building the chicks."""
    n = len(flock)
    k = K.loc[flock, flock].to_numpy()
    cols = {b: i for i, b in enumerate(flock)}
    W = np.zeros((len(pairs), n))
    for q, (s, d) in enumerate(pairs):
        W[q, cols[s]] = W[q, cols[d]] = 0.5
    ck = W @ k                       # chick x flock
    cc = W @ k @ W.T                 # chick x chick, different birds
    c = CHICKS_PER_PAIR
    own = sum(0.5 * (1 + k[cols[s], cols[d]]) for s, d in pairs)      # chick with itself
    total = k.sum() + 2 * c * ck.sum() + c * c * cc.sum() + c * (own - np.trace(cc))
    return 1 - total / (n + c * len(pairs)) ** 2


def choose_birds(K, flock, sites, limit_seconds=600):
    """
    Exact search for the set of birds with the highest projected GD.
    Projected GD depends on WHICH birds breed and not on who is put with whom, so the search is over birds. It is a
    branch and bound: branches are cut only when a lower bound on their total kinship is already worse than the
    best set found. sites: {site: {"M": [...], "F": [...], "nb": {cock: set(hens)}, "n": pens that can be filled}}
    """
    birds, group, target = [], [], []
    for s in sites:
        for x in "MF":
            for b in sites[s][x]:
                birds.append(b)
                group.append(len(target))
            target.append(sites[s]["n"])
    birds, group, target = np.array(birds), np.array(group), np.array(target)
    c = CHICKS_PER_PAIR
    k = K.loc[birds, birds].to_numpy()
    colsum = K.loc[flock, birds].to_numpy().sum(axis=0)
    # total kinship = constant + sum(lin) + x'Qx   (full sibs share 1/4 of each parent's own kinship and so on)
    Q = (c * c / 4) * k
    lin = c * colsum - (c / 4) * np.diag(k)
    shift = max(0.0, np.linalg.eigvalsh(Q)[0] - 1e-9)        # x*x = x for yes/no choices: tightens the bound
    Q = Q - shift * np.eye(len(birds))
    lin = lin + shift
    f = lambda x: float(lin @ x + x @ Q @ x)
    where = {b: i for i, b in enumerate(birds)}

    def feasible(state):
        """Can the birds already in, plus some not yet ruled out, fill every pen?"""
        for s in sites:
            S = sites[s]
            ok = lambda b: state[where[b]] >= 0
            cocks, hens = [b for b in S["M"] if ok(b)], [b for b in S["F"] if ok(b)]
            nb = {a: {h for h in S["nb"][a] if ok(h)} for a in cocks}
            if len(max_matching(cocks, nb)) < S["n"]:
                return False
            inn = [a for a in cocks if state[where[a]] == 1]
            if len(max_matching(inn, nb)) < len(inn):
                return False
            back = {h: {a for a in cocks if h in nb[a]} for h in hens}
            inn = [h for h in hens if state[where[h]] == 1]
            if len(max_matching(inn, back)) < len(inn):
                return False
        return True

    def cheapest(g, state):
        """Best 0/1 choice for a linear cost, respecting what is fixed and the number of birds per group."""
        y = (state == 1).astype(float)
        for t in range(len(target)):
            free = np.where((group == t) & (state == 0))[0]
            want = target[t] - int(y[group == t].sum())
            if want > 0:
                y[free[np.argsort(g[free], kind="stable")[:want]]] = 1
        return y

    def bound(state, x, cut):
        """Frank-Wolfe with pairwise steps. f(x) + min g(y-x) is a true lower bound whatever x is."""
        best = -np.inf
        for _ in range(400):
            g = lin + 2 * Q @ x
            y = cheapest(g, state)
            fx = f(x)
            best = max(best, fx + float(g @ (y - x)))
            if best > cut or fx - best < 1e-5 or (fx < cut - 1e-3 and fx - best < 0.05 * (cut - fx)):
                break
            # pairwise move inside each group: worst used bird -> best unused bird, plus the full step
            d = y - x
            for _ in range(1):
                q = float(d @ Q @ d)
                if q > 0:
                    x = x + min(1.0, max(0.0, -float(g @ d) / (2 * q))) * d
            for t in range(len(target)):
                free = np.where((group == t) & (state == 0))[0]
                for _ in range(4):
                    g = lin + 2 * Q @ x
                    up = free[(x[free] < 1 - 1e-12)]
                    dn = free[(x[free] > 1e-12)]
                    if not len(up) or not len(dn):
                        break
                    i, j = up[np.argmin(g[up])], dn[np.argmax(g[dn])]
                    if g[j] - g[i] < 1e-7:
                        break
                    curv = Q[i, i] + Q[j, j] - 2 * Q[i, j]
                    step = min(1 - x[i], x[j], (g[j] - g[i]) / (2 * curv) if curv > 0 else 1)
                    x[i] += step
                    x[j] -= step
        return best, x

    def swap_search(x):
        """Improve a complete set by exchanging one bird at a time."""
        best = f(x)
        moved = True
        while moved:
            moved = False
            g = lin + 2 * Q @ x
            cand = []
            for j in np.where(x > .5)[0]:
                for i in np.where((x < .5) & (group == group[j]))[0]:
                    cand.append((g[i] - g[j] + Q[i, i] + Q[j, j] - 2 * Q[i, j], i, j))
            for gain, i, j in sorted(cand):
                if gain > -1e-10:
                    break
                z = x.copy()
                z[i], z[j] = 1, 0
                if feasible(np.where(z > .5, 1, -1)):
                    x, best, moved = z, f(z), True
                    break
        return best, x

    state0 = np.zeros(len(birds), int)
    # first answer: start from a few feasible sets
    inc, incx = np.inf, None
    rng = np.random.default_rng(1)
    for trial in range(40):
        z = np.zeros(len(birds))
        for s in sites:
            cocks = list(sites[s]["M"])
            rng.shuffle(cocks)
            m = max_matching(cocks, sites[s]["nb"])
            for h in list(m)[:sites[s]["n"]]:
                z[where[h]] = z[where[m[h]]] = 1
        v, z = swap_search(z)
        if v < inc - 1e-10:
            inc, incx = v, z
    start, nodes, proven = time.time(), 0, True
    x0 = np.zeros(len(birds))
    for t in range(len(target)):
        x0[group == t] = target[t] / max(1, (group == t).sum())
    stack = [(state0, x0)]
    while stack:
        if time.time() - start > limit_seconds:
            proven = False
            break
        state, x = stack.pop()
        nodes += 1
        bad = False
        for t in range(len(target)):                           # a full group closes, a short group fills
            g = group == t
            inn, free = (state[g] == 1).sum(), (state[g] == 0).sum()
            if inn > target[t] or inn + free < target[t]:
                bad = True
            elif inn == target[t]:
                state[g & (state == 0)] = -1
            elif inn + free == target[t]:
                state[g & (state == 0)] = 1
        if bad or not feasible(state):
            continue
        if not (state == 0).any():
            v = f((state == 1).astype(float))
            if v < inc - 1e-10:
                inc, incx = v, (state == 1).astype(float)
            continue
        # make x agree with what is fixed
        x = x.copy()
        x[state == 1], x[state == -1] = 1, 0
        for t in range(len(target)):
            free = (group == t) & (state == 0)
            need = target[t] - (state[group == t] == 1).sum()
            have = x[free].sum()
            if free.any():
                if have > need:
                    x[free] *= need / have
                elif have < need:
                    x[free] += (1 - x[free]) * (need - have) / (free.sum() - have)
        b, x = bound(state, x, inc - 1e-9)
        if b >= inc - 1e-9:
            continue
        free = np.where(state == 0)[0]
        i = free[np.argmin(np.abs(x[free] - 0.5))]
        near = 1 if x[i] >= 0.5 else -1
        for v in (-near, near):                                # the likelier branch is looked at first
            st = state.copy()
            st[i] = v
            stack.append((st, x))
    return [int(b) for b in birds[incx > .5]], proven, nodes


def match_up(K, mk, cocks, hens, nb):
    """Who goes with whom: lowest total kinship first, then partners with similar mean kinship."""
    best = {0: ((0.0, 0.0), [])}
    cocks = sorted(cocks)
    hens = sorted(hens)
    for a in cocks:
        nxt = {}
        for used, (cost, pr) in best.items():
            for j, h in enumerate(hens):
                if used >> j & 1 or h not in nb[a]:
                    continue
                new = (round(cost[0] + K.at[a, h], 10), round(cost[1] + (mk[a] - mk[h]) ** 2, 12))
                u = used | 1 << j
                if u not in nxt or new < nxt[u][0]:
                    nxt[u] = (new, pr + [(a, h)])
        best = nxt
    return list(best.values())[0][1]


# =========================================================================================== 8. WORKBOOK
NAVY, GREY = "1F3A4D", "F2F4F5"
THIN = Side(style="thin", color="C9D1D6")


class Sheet:
    def __init__(self, wb, name, widths, title, lines=()):
        self.ws = wb.create_sheet(name)
        self.n = len(widths)
        for i, w in enumerate(widths, 1):
            self.ws.column_dimensions[get_column_letter(i)].width = w
        self.ws.sheet_view.showGridLines = False
        self.r = 1
        self.ws.cell(1, 1, title).font = Font(name="Calibri", bold=True, size=14, color=NAVY)
        self.r = 2
        self.total = sum(widths)
        for t in lines:
            self.text(t)
        self.r += 1
        ps = self.ws.page_setup
        ps.orientation, ps.fitToWidth, ps.fitToHeight = "landscape", 1, 0
        self.ws.sheet_properties.pageSetUpPr.fitToPage = True

    def text(self, t, bold=False):
        c = self.ws.cell(self.r, 1, t)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        c.font = Font(name="Calibri", bold=bold, color=NAVY if bold else "000000", size=12 if bold else 11)
        self.ws.merge_cells(start_row=self.r, start_column=1, end_row=self.r, end_column=self.n)
        self.ws.row_dimensions[self.r].height = (16 if bold else 15) * max(1, -(-len(t) // max(20, int(self.total * 0.98))))
        self.r += 1

    def table(self, head, rows, fmt=None, freeze=False, flag=None, filt=False):
        fmt = fmt or {}
        top = self.r
        rows = list(rows)
        numeric = [any(isinstance(q[j], (int, float, np.integer, np.floating)) for q in rows if j < len(q)) for j in range(len(head))]
        for j, h in enumerate(head, 1):
            c = self.ws.cell(self.r, j, h)
            c.font = Font(name="Calibri", bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor=NAVY)
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center" if numeric[j - 1] else "left")
        w = [self.ws.column_dimensions[get_column_letter(j)].width for j in range(1, len(head) + 1)]
        self.ws.row_dimensions[self.r].height = 15.5 * max(lines_in(h, w[j]) for j, h in enumerate(head))
        self.r += 1
        for row in rows:
            for j, v in enumerate(row, 1):
                if isinstance(v, (np.integer,)):
                    v = int(v)
                elif isinstance(v, (np.floating,)):
                    v = float(v)
                c = self.ws.cell(self.r, j, v)
                c.font = Font(name="Calibri", size=11)
                c.border = Border(bottom=THIN)
                c.alignment = Alignment(wrap_text=isinstance(v, str), vertical="top",
                                        horizontal="center" if numeric[j - 1] else "left")
                if isinstance(v, float):
                    c.number_format = fmt.get(j, "0.0000")
                if flag and flag(row):
                    c.fill = PatternFill("solid", fgColor="FFF3D6")
            self.ws.row_dimensions[self.r].height = 15 * max(
                [lines_in(v, w[j]) for j, v in enumerate(row) if isinstance(v, str)] + [1])
            self.r += 1
        if freeze:
            self.ws.freeze_panes = self.ws.cell(top + 1, 1)
            self.ws.print_title_rows = "%d:%d" % (top, top)
        if filt:
            self.ws.auto_filter.ref = "A%d:%s%d" % (top, get_column_letter(len(head)), self.r - 1)
        self.r += 1


def lines_in(text, width):
    """Rough number of wrapped lines."""
    width, total = max(4, int(width) - 1), 0
    for para in str(text).split("\n"):
        cur, n = 0, 1
        for word in para.split(" "):
            if cur and cur + 1 + len(word) > width:
                n, cur = n + 1, len(word)
            else:
                cur += len(word) + (1 if cur else 0)
        total += n
    return total


def f4(x):
    """Four decimals, halves rounded up as Excel does."""
    return "%.4f" % (np.floor(x * 1e4 + 0.5 + 1e-7) / 1e4)


def nice_date(d):
    t = pd.Timestamp(d)
    return "%d %s" % (t.day, t.strftime("%B %Y"))


# =============================================================================================== 9. MAIN
def main():
    ap = argparse.ArgumentParser(description="Flock genetics and pairing, protocol P-07.")
    here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--inputs", default=os.path.join(here, "inputs"))
    ap.add_argument("--output", default=os.path.join(here, "output"))
    a = ap.parse_args()
    if not os.path.isdir(a.inputs):
        stop("cannot find the folder %s. Use --inputs to say where it is." % a.inputs)
    print("Reading files ...")
    book = read_studbook(a.inputs)
    bands = band_index(book)
    nest = read_log(a.inputs)
    called, markers, shifts, bins = combine_runs(a.inputs, bands)
    sex = book["Sex"].to_dict()

    # --- markers, judged before any label is touched
    n0 = len(REVIEW)
    G0, _ = merge(called, {})
    del REVIEW[n0:]
    minfo = classify_markers(G0, markers, sex)
    nest_dam = {b: w["dam"] for w in WILD_NESTS for b in w["birds"]}

    # --- tube labels
    swaps, swap_rows = {}, []
    T0 = Tester(G0, minfo)
    for run, b1, b2 in TUBE_SWAPS:
        s1, s2 = bands[b1], bands[b2]
        G1, _ = merge_quiet_swap(called, {run: [(s1, s2)]})
        T1 = Tester(G1, minfo)
        touched = [c for c, r in book.iterrows() if c in G0 and r["Sire"].isdigit() and
                   (c in (s1, s2) or int(r["Sire"]) in (s1, s2) or int(r["Dam"]) in (s1, s2))]
        tab = []
        for c in touched:
            q = (int(book.at[c, "Sire"]), int(book.at[c, "Dam"]))
            (x, n), (y, n2) = T0.misses(c, *q, sex[c]), T1.misses(c, *q, sex[c])
            tab.append((c, "SB %d x SB %d" % q, n, len(x), n2, len(y)))
        good = sum(t[5] <= MAX_MISS_OK for t in tab) > sum(t[3] <= MAX_MISS_OK for t in tab) and tab[0][5] <= MAX_MISS_OK
        zt = ["SB %d (%s): %d of %d Z markers show two alleles as labelled, %d of %d exchanged"

… (the rest is in the original file)
```

## flock\_genetics\_yearend\_2025\_pairs\_2026.xlsx

[Open the file](output/flock_genetics_yearend_2025_pairs_2026.xlsx) · Excel workbook, 61 KB

**Sheet: Summary**

| Flock genetics, year-end 2025, and pairs for 2026 |   |   |
|---|---|---|
| Definitions and rules: protocol KVPGC-P-07, revision 4. Parents used are the studbook parents after the DNA check. |   |   |
| Item | Result | Where or why |
| Birds alive on 31 December 2025 | 78 | 76 of them typed |
| Gene diversity, 31 December 2025 | 0.9402 | Sheet Gene diversity |
| Gene diversity, 31 December 2024, same corrected records | 0.9442 | Reported at the time as 0.9567 |
| Drop over the year, percentage points | 0.4 | Request needed if more than 1.0 |
| Founder request under section 5 | No | Both years must be on the same records |
| Pens filled | 11 of 12 | Empty: Red Hills R4 |
| Projected gene diversity with the pairs | 0.9432 | Sheet Pairs 2026 |
| Entries to change in the studbook | 21 | 14 birds. Sheet Record changes |
| Sheets |   |   |
| Sheet |   | What is in it |
| Record changes |   | Old entry, new entry and evidence, one line per entry |
| Flock 2025 |   | Every bird alive at year-end: sex, parents used, F, mean kinship, whether it can breed |
| Gene diversity |   | Both year-ends, the section 5 test, and how far the result depends on the assumptions |
| Pairs 2026 |   | Pairs by pen, kinship, projected gene diversity, empty pens, pairs asked about |
| Open items |   | Things the script leaves to a person |
| Parentage check |   | DNA result for every captive-bred bird |
| Markers and samples |   | How the runs were lined up, marker types, exchanged tubes |
| Kinship matrix |   | Kinship between any two birds in the flock |
| Method |   | Rules and assumptions |

**Sheet: Record changes**

| Changes to studbook records |   |   |   |   |   |
|---|---|---|---|---|---|
| One line for each entry that changes. Nothing has been changed in the studbook itself. |   |   |   |   |   |
| A miss is a marker where the chick's alleles cannot have come from those parents. True parents miss at 0 or 1. |   |   |   |   |   |
| SB | Band | Entry | Old entry | New entry | Evidence |
| 27 | KV-1050 | Sire | WILD | Wild, nest 18-03 cock | Acquisition log sheet 18-03: 11 eggs from one nest, hatched in our incubator 14 June 2018. DNA favours full brother/sister over unrelated: SB 27 and 28, 10,000 to 1; SB 27 and 29, 8 to 1; SB 28 and 29, 2,000 to 1. |
| 27 | KV-1050 | Dam | WILD | Wild, nest 18-03 hen | Acquisition log sheet 18-03: 11 eggs from one nest, hatched in our incubator 14 June 2018. DNA favours full brother/sister over unrelated: SB 27 and 28, 10,000 to 1; SB 27 and 29, 8 to 1; SB 28 and 29, 2,000 to 1. |
| 28 | KV-1051 | Sire | WILD | Wild, nest 18-03 cock | Acquisition log sheet 18-03: 11 eggs from one nest, hatched in our incubator 14 June 2018. DNA favours full brother/sister over unrelated: SB 27 and 28, 10,000 to 1; SB 27 and 29, 8 to 1; SB 28 and 29, 2,000 to 1. |
| 28 | KV-1051 | Dam | WILD | Wild, nest 18-03 hen | Acquisition log sheet 18-03: 11 eggs from one nest, hatched in our incubator 14 June 2018. DNA favours full brother/sister over unrelated: SB 27 and 28, 10,000 to 1; SB 27 and 29, 8 to 1; SB 28 and 29, 2,000 to 1. |
| 29 | KV-1053 | Sire | WILD | Wild, nest 18-03 cock | Acquisition log sheet 18-03: 11 eggs from one nest, hatched in our incubator 14 June 2018. DNA favours full brother/sister over unrelated: SB 27 and 28, 10,000 to 1; SB 27 and 29, 8 to 1; SB 28 and 29, 2,000 to 1. |
| 29 | KV-1053 | Dam | WILD | Wild, nest 18-03 hen | Acquisition log sheet 18-03: 11 eggs from one nest, hatched in our incubator 14 June 2018. DNA favours full brother/sister over unrelated: SB 27 and 28, 10,000 to 1; SB 27 and 29, 8 to 1; SB 28 and 29, 2,000 to 1. |
| 48 | KV-1080 | Sire | WILD | Wild, nest 19-01 cock | Acquisition log sheet 19-01: hen SB 47 netted on the nest, her eggs hatched in our incubator 9 June 2019. DNA favours full brother/sister over unrelated: SB 48 and 49, 2,000 to 1. SB 47 misses as dam of SB 48 at 0 of 11 markers. |
| 48 | KV-1080 | Dam | WILD | SB 47 | Acquisition log sheet 19-01: hen SB 47 netted on the nest, her eggs hatched in our incubator 9 June 2019. DNA favours full brother/sister over unrelated: SB 48 and 49, 2,000 to 1. SB 47 misses as dam of SB 48 at 0 of 11 markers. |
| 49 | KV-1081 | Sire | WILD | Wild, nest 19-01 cock | Acquisition log sheet 19-01: hen SB 47 netted on the nest, her eggs hatched in our incubator 9 June 2019. DNA favours full brother/sister over unrelated: SB 48 and 49, 2,000 to 1. SB 47 misses as dam of SB 49 at 0 of 13 markers. |
| 49 | KV-1081 | Dam | WILD | SB 47 | Acquisition log sheet 19-01: hen SB 47 netted on the nest, her eggs hatched in our incubator 9 June 2019. DNA favours full brother/sister over unrelated: SB 48 and 49, 2,000 to 1. SB 47 misses as dam of SB 49 at 0 of 13 markers. |
| 116 | KV-1188 | Sire | SB 52 | SB 108 | DNA: recorded parents miss at 7 of 13 markers. SB 108 x SB 75 misses at 0 of 13 markers. The next best pen that season misses at 7. Closest of all birds in the flock: SB 108 x SB 2, missing at 2, never penned together that season. Breeding log 2022 pen 2: "SB 52 found dead 9 May. SB 108 put in that … |
| 117 | KV-1190 | Sire | SB 52 | SB 108 | DNA: recorded parents miss at 11 of 13 markers. SB 108 x SB 75 misses at 0 of 13 markers. The next best pen that season misses at 8. Closest of all birds in the flock: SB 69 x SB 75, missing at 2, never penned together that season. Breeding log 2022 pen 2: "SB 52 found dead 9 May. SB 108 put in … |
| 118 | KV-1191 | Sire | SB 52 | SB 108 | DNA: recorded parents miss at 7 of 13 markers. SB 108 x SB 75 misses at 0 of 13 markers. The next best pen that season misses at 7. Breeding log 2022 pen 2: "SB 52 found dead 9 May. SB 108 put in that evening and stayed to the end. Hen kept laying. Set 5 May and 18 May." |
| 145 | KV-1243 | Sire | SB 112 | SB 93 | DNA: recorded parents miss at 11 of 12 markers. SB 93 x SB 111 misses at 0 of 12 markers. The next best pen that season misses at 8. Breeding log, hatcher 2023-06-05 tray H1, pens 4 and 5: Tray divider down on arrival, reset. Chicks toe-marked after. The sample itself is right: 3 of 3 typed chicks … |
| 145 | KV-1243 | Dam | SB 113 | SB 111 | DNA: recorded parents miss at 11 of 12 markers. SB 93 x SB 111 misses at 0 of 12 markers. The next best pen that season misses at 8. Breeding log, hatcher 2023-06-05 tray H1, pens 4 and 5: Tray divider down on arrival, reset. Chicks toe-marked after. The sample itself is right: 3 of 3 typed chicks … |
| 151 | KV-1255 | Sire | SB 93 | SB 112 | DNA: recorded parents miss at 10 of 13 markers. SB 112 x SB 113 misses at 0 of 13 markers. The next best pen that season misses at 9. Breeding log, hatcher 2023-06-05 tray H1, pens 4 and 5: Tray divider down on arrival, reset. Chicks toe-marked after. The sample itself is right: 3 of 3 typed chicks … |
| 151 | KV-1255 | Dam | SB 111 | SB 113 | DNA: recorded parents miss at 10 of 13 markers. SB 112 x SB 113 misses at 0 of 13 markers. The next best pen that season misses at 9. Breeding log, hatcher 2023-06-05 tray H1, pens 4 and 5: Tray divider down on arrival, reset. Chicks toe-marked after. The sample itself is right: 3 of 3 typed chicks … |
| 174 | KV-1293 | Sire | MULT | SB 139 | DNA: SB 139 x SB 88 misses at 0 of 13 markers. The next best pen that season misses at 8. Closest of all birds in the flock: SB 139 x SB 89, missing at 2, never penned together that season. Other cock in the pen: SB 73 misses at 9 of 13. Breeding log 2024 pen 10: "Two cocks run together, spare cock … |
| 175 | KV-1294 | Sire | MULT | SB 73 | DNA: SB 73 x SB 88 misses at 0 of 13 markers. The next best pen that season misses at 8. Other cock in the pen: SB 139 misses at 8 of 13. Breeding log 2024 pen 10: "Two cocks run together, spare cock and no empty pen. Both displayed." |
| 176 | KV-1297 | Sire | MULT | SB 139 | DNA: SB 139 x SB 88 misses at 0 of 13 markers. The next best pen that season misses at 7. Other cock in the pen: SB 73 misses at 8 of 13. Breeding log 2024 pen 10: "Two cocks run together, spare cock and no empty pen. Both displayed." |
| 206 | KV-1347 | Sex | F | M | DNA: two alleles at each Z-linked marker (TPL12 182/184, TPL34 202/206), so two Z chromosomes, a cock. 94 of the other 94 typed hens show one allele at each. Sexed by hand at banding. |
| Looked at and left as they are |   |   |   |   |   |
| SB | Band | Entry | Old entry | New entry | Evidence |
| 115 | KV-1185 | Sire | SB 52 | No change | Hatched from the same pen. DNA: SB 52 misses at 0 of 13 markers; SB 108 misses at 7 of 13. A hen can stay fertile for some time after her cock is gone. |
| 95, 96 |   | Parents | As recorded | No change | The DNA tubes of these two birds were exchanged in run 1. The birds and their records are right. See Markers and samples. |
| 177 | KV-1298 | Sire | MULT | No change | Not settled by DNA. SB 139 and SB 73 each count as half a sire until it is. |

**Sheet: Flock 2025**

| Every bird alive on 31 December 2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F is inbreeding. Mean kinship (MK) is the average kinship with all 78 birds, itself included. Rank 1 is the least related to the flock. Shaded lines have a changed entry of their own. |   |   |   |   |   |   |   |   |   |   |   |   |
| SB | Band | Site | Sex | Hatched | Sire used | Dam used | Basis | F | MK | MK rank | Pen 2026 | Breeding 2026 |
| 38 | KV-1069 | Topeka | M | 2018-06-13 | SB 23 | SB 2 | DNA agrees | 0 | 0.0324 | 2 |   | Age 8, limit 5 |
| 77 | KV-1126 | Red Hills | M | 2020-06-15 | SB 41 | SB 63 | DNA agrees | 0 | 0.0349 | 3 |   | Age 6, limit 5 |
| 78 | KV-1128 | Topeka | F | 2020-06-16 | SB 41 | SB 63 | DNA agrees | 0 | 0.0373 | 5 |   | Age 6, limit 4; HOLD: Cataract left eye. Retired. |
| 84 | KV-2207 | Topeka | M | 2021-06-06 | SB 23 | SB 47 | DNA agrees | 0 | 0.0484 | 17 | T1 | Can breed |
| 85 | KV-1142 | Topeka | M | 2021-06-06 | SB 23 | SB 47 | DNA agrees | 0 | 0.0536 | 30 |   | Can breed |
| 86 | KV-1143 | Red Hills | F | 2021-06-06 | SB 23 | SB 47 | DNA agrees | 0 | 0.0568 | 32 |   | Age 5, limit 4 |
| 88 | KV-1146 | Topeka | F | 2021-06-06 | SB 67 | SB 29 | DNA agrees | 0.125 | 0.0823 | 78 |   | Age 5, limit 4 |
| 90 | KV-1150 | Topeka | F | 2021-06-06 | SB 67 | SB 29 | DNA agrees | 0.125 | 0.0775 | 71 |   | Age 5, limit 4; HOLD: Egg-bound twice in 2025. Retired. |
| 91 | KV-1152 | Topeka | F | 2021-06-06 | SB 67 | SB 29 | DNA agrees | 0.125 | 0.0759 | 67 |   | Age 5, limit 4 |
| 93 | KV-1155 | Topeka | M | 2021-06-06 | SB 25 | SB 28 | DNA agrees | 0 | 0.0632 | 47 |   | Can breed |
| 94 | KV-2311 | Topeka | M | 2021-06-06 | SB 25 | SB 28 | DNA agrees | 0 | 0.0572 | 33 | T2 | Can breed |
| 95 | KV-1157 | Topeka | M | 2021-06-08 | SB 25 | SB 28 | DNA agrees | 0 | 0.066 | 49 |   | Can breed |
| 111 | KV-1181 | Topeka | F | 2021 est | WILD | WILD | Wild caught | 0 | 0.0497 | 19 |   | Age 5, limit 4 |
| 112 | KV-1182 | Topeka | M | 2021 est | WILD | WILD | Wild caught | 0 | 0.0385 | 6 | T3 | Can breed |
| 115 | KV-1185 | Topeka | F | 2022-06-12 | SB 52 | SB 75 | DNA agrees | 0 | 0.0364 | 4 |   | HOLD: Keel abrasion, deep, healing slowly. Recheck March. |
| 116 | KV-1188 | Topeka | F | 2022-06-12 | SB 108 | SB 75 | Corrected by DNA | 0.0312 | 0.0772 | 69 |   | Can breed |
| 117 | KV-1190 | Red Hills | M | 2022-06-12 | SB 108 | SB 75 | Corrected by DNA | 0.0312 | 0.0772 | 69 | R1 | Can breed |
| 118 | KV-1191 | Topeka | F | 2022-06-12 | SB 108 | SB 75 | Corrected by DNA | 0.0312 | 0.0725 | 62 |   | Can breed |
| 119 | KV-1193 | Topeka | F | 2022-06-07 | SB 110 | SB 111 | DNA agrees | 0 | 0.0525 | 22 |   | Can breed |
| 120 | KV-1195 | Topeka | M | 2022-06-07 | SB 110 | SB 111 | DNA agrees | 0 | 0.0453 | 11 |   | HOLD: Aspergillosis, on itraconazole since 22 Sep. |
| 121 | KV-1198 | Topeka | M | 2022-06-07 | SB 110 | SB 111 | DNA agrees | 0 | 0.0469 | 16 |   | Can breed |
| 122 | KV-1201 | Topeka | M | 2022-06-08 | SB 110 | SB 111 | DNA agrees | 0 | 0.0453 | 11 | T4 | Can breed |
| 127 | KV-1210 | Red Hills | F | 2022-06-11 | SB 49 | SB 29 | DNA agrees | 0 | 0.0737 | 63 | R3 | Can breed |
| 131 | KV-1217 | Red Hills | F | 2022-06-15 | SB 69 | SB 86 | DNA agrees | 0.0625 | 0.0753 | 66 |   | Can breed |
| 134 | KV-1221 | Red Hills | F | 2022-06-15 | SB 69 | SB 86 | DNA agrees | 0.0625 | 0.0713 | 61 | R2 | Can breed |
| 135 | KV-1224 | Topeka | F | 2022-06-18 | SB 95 | SB 80 | DNA agrees | 0 | 0.0665 | 50 |   | Can breed |
| 145 | KV-1243 | Topeka | M | 2023-06-04 | SB 93 | SB 111 | Corrected by DNA | 0 | 0.0653 | 48 |   | Can breed |
| 148 | KV-1248 | Topeka | M | 2023-06-05 | SB 108 | SB 119 | DNA agrees | 0 | 0.0765 | 68 |   | Can breed |
| 149 | KV-1251 | Topeka | F | 2023-06-05 | SB 108 | SB 119 | DNA agrees | 0 | 0.0687 | 58 |   | Can breed |
| 151 | KV-1255 | Topeka | F | 2023-06-05 | SB 112 | SB 113 | Corrected by DNA | 0 | 0.0417 | 9 | T1 | Can breed |
| 155 | KV-1265 | Red Hills | F | 2023-06-06 | SB 93 | SB 111 | DNA agrees | 0 | 0.0596 | 36 | R1 | Can breed |
| 156 | KV-1266 | Topeka | F | 2023-06-07 | SB 110 | SB 96 | DNA agrees | 0 | 0.0323 | 1 | T3 | Can breed |
| 161 | KV-1274 | Topeka | M | 2023-06-16 | SB 124 | SB 102 | DNA agrees | 0.0312 | 0.0623 | 44 |   | Can breed |
| 164 | KV-1280 | Red Hills | M | 2023-06-18 | SB 121 | SB 63 | DNA agrees | 0 | 0.0416 | 8 | R2 | Can breed |
| 167 | KV-1284 | Topeka | M | 2024-06-03 | SB 95 | SB 90 | DNA agrees | 0.0938 | 0.0748 | 64 |   | Can breed |
| 169 | KV-1286 | Topeka | M | 2024-06-03 | SB 95 | SB 90 | DNA agrees | 0.0938 | 0.0748 | 64 |   | Can breed |
| 173 | KV-1292 | Topeka | F | 2024-06-04 | SB 85 | SB 78 | DNA agrees | 0.0625 | 0.0487 | 18 | T5 | Can breed |
| 174 | KV-1293 | Topeka | F | 2024-06-04 | SB 139 | SB 88 | Corrected by DNA | 0 | 0.063 | 45 |   | Can breed |
| 175 | KV-1294 | Topeka | M | 2024-06-04 | SB 73 | SB 88 | Corrected by DNA | 0 | 0.0535 | 29 | T5 | Can breed |
| 176 | KV-1297 | Topeka | F | 2024-06-04 | SB 139 | SB 88 | Corrected by DNA | 0 | 0.063 | 45 |   | Can breed |
| 177 | KV-1298 | Topeka | M | 2024-06-04 | SB 139 or SB 73 (half each) | SB 88 | Not typed, pen record | 0 | 0.0576 | 34 |   | Can breed |
| 178 | KV-1301 | Topeka | M | 2024-06-08 | SB 117 | SB 89 | DNA agrees | 0.0938 | 0.0795 | 72 |   | Can breed |
| 179 | KV-1302 | Topeka | F | 2024-06-08 | SB 117 | SB 89 | DNA agrees | 0.0938 | 0.0795 | 72 |   | Can breed |
| 180 | KV-1305 | Topeka | M | 2024-06-08 | SB 117 | SB 89 | DNA agrees | 0.0938 | 0.0795 | 72 |   | Can breed |
| 181 | KV-1308 | Topeka | F | 2024-06-12 | SB 112 | SB 113 | DNA agrees | 0 | 0.0401 | 7 | T4 | Can breed |
| 183 | KV-1311 | Topeka | M | 2024-06-13 | SB 112 | SB 113 | DNA agrees | 0 | 0.0417 | 9 | T6 | Can breed |
| 184 | KV-1312 | Topeka | M | 2024-06-13 | SB 144 | SB 99 | DNA agrees | 0 | 0.0576 | 35 |   | Can breed |
| 185 | KV-1314 | Topeka | F | 2024-06-13 | SB 144 | SB 99 | DNA agrees | 0 | 0.0528 | 24 | T6 | Can breed |
| 187 | KV-1317 | Topeka | F | 2024-06-14 | SB 146 | SB 130 | DNA agrees | 0 | 0.0553 | 31 |   | Can breed |
| 188 | KV-1318 | Topeka | M | 2024-06-18 | SB 110 | SB 111 | DNA agrees | 0 | 0.0453 | 11 | T7 | Can breed |
| 189 | KV-1321 | Topeka | F | 2024-06-18 | SB 110 | SB 111 | DNA agrees | 0 | 0.0453 | 11 | T2 | Can breed |
| 190 | KV-1322 | Topeka | F | 2024-06-18 | SB 110 | SB 111 | DNA agrees | 0 | 0.0453 | 11 | T8 | Can breed |
| 194 | KV-1331 | Topeka | M | 2024-06-21 | SB 148 | SB 86 | DNA agrees | 0.0312 | 0.0698 | 59 |   | Can breed |
| 195 | KV-1332 | Topeka | F | 2024-06-21 | SB 148 | SB 86 | DNA agrees | 0.0312 | 0.0698 | 59 |   | Can breed |
| 200 | KV-1338 | Topeka | M | 2025-06-04 | SB 97 | SB 131 | DNA agrees | 0.0625 | 0.0526 | 23 | T8 | Can breed |
| 201 | KV-1341 | Red Hills | M | 2025-06-08 | SB 193 | SB 143 | DNA agrees | 0.0391 | 0.0616 | 41 | R3 | Can breed |
| 202 | KV-1342 | Topeka | F | 2025-06-08 | SB 193 | SB 143 | DNA agrees | 0.0391 | 0.0616 | 41 |   | Can breed |

… (21 more rows in the original file)

**Sheet: Gene diversity**

| Flock gene diversity and the section 5 test |   |   |   |   |
|---|---|---|---|---|
| GD is 1 minus the average of all the birds' mean kinships. The test compares this year-end with the last one. Both have to be worked out from the same records, or the corrections look like a loss. |   |   |   |   |
| Result |   |   |   |   |
| Records used | GD, end of 2024 | GD, end of 2025 | Drop, % points | Request? |
| Corrected records, both years | 0.9442 | 0.9402 | 0.4 | No |
| Does the answer depend on the assumptions? |   |   |   |   |
| Records used | GD, end of 2024 | GD, end of 2025 | Drop, % points | Request? |
| Studbook as exported, wild birds all unrelated, MULT sires unrelated (the 2024 method) | 0.9567 | 0.9558 | 0.09 | No |
| Corrected parents, but wild nest mates still treated as unrelated | 0.9539 | 0.9519 | 0.2 | No |
| Corrected parents, SB 177 sired by SB 139 | 0.9441 | 0.9401 | 0.4 | No |
| Corrected parents, SB 177 sired by SB 73 | 0.9444 | 0.9404 | 0.4 | No |
| Not a valid comparison |   |   |   |   |
| Records used | GD, end of 2024 | GD, end of 2025 | Drop, % points | Why not |
| Last year's reported figure against this year's corrected figure | 0.9567 | 0.9402 | 1.65 | Mixed records |
| The reported 0.9567 treated all wild birds as unrelated and used parents that DNA now shows to be wrong. On corrected records that year-end is 0.9442. The correction accounts for 1.25 of the 1.65 points. The flock lost 0.40. |   |   |   |   |
| Year-ends on corrected records |   |   |   |   |
| Year-end | Birds | GD corrected | GD as reported |   |
| 31 December 2023 | 61 | 0.9509 | 0.9611 |   |
| 31 December 2024 | 74 | 0.9442 | 0.9567 |   |
| 31 December 2025 | 78 | 0.9402 |   |   |
| Check on this script: run the 2024 way (studbook parents, no DNA) it finds the same birds in the flock and GD 0.9567; the largest difference in any bird's mean kinship from the 2024 workbook is 0.00005, which is rounding. |   |   |   |   |

**Sheet: Pairs 2026**

| Pairs for 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Set chosen for the highest projected gene diversity with as many pens filled as the 0.0625 kinship limit allows. Pen numbers within a site can be exchanged freely. |   |   |   |   |   |   |   |   |   |
| Site | Pen | Cock SB | Cock band | Hen SB | Hen band | Kinship of pair | Cock MK | Hen MK | Note |
| Topeka | T1 | 84 | KV-2207 | 151 | KV-1255 | 0 | 0.0484 | 0.0417 |   |
| Topeka | T2 | 94 | KV-2311 | 189 | KV-1321 | 0 | 0.0572 | 0.0453 |   |
| Topeka | T3 | 112 | KV-1182 | 156 | KV-1266 | 0 | 0.0385 | 0.0323 |   |
| Topeka | T4 | 122 | KV-1201 | 181 | KV-1308 | 0 | 0.0453 | 0.0401 |   |
| Topeka | T5 | 175 | KV-1294 | 173 | KV-1292 | 0 | 0.0535 | 0.0487 |   |
| Topeka | T6 | 183 | KV-1311 | 185 | KV-1314 | 0 | 0.0417 | 0.0528 |   |
| Topeka | T7 | 188 | KV-1318 | 224 | KV-1373 | 0 | 0.0453 | 0.0535 |   |
| Topeka | T8 | 200 | KV-1338 | 190 | KV-1322 | 0 | 0.0526 | 0.0453 |   |
| Red Hills | R1 | 117 | KV-1190 | 155 | KV-1265 | 0.0312 | 0.0772 | 0.0596 |   |
| Red Hills | R2 | 164 | KV-1280 | 134 | KV-1221 | 0 | 0.0416 | 0.0713 |   |
| Red Hills | R3 | 201 | KV-1341 | 127 | KV-1210 | 0.0625 | 0.0616 | 0.0737 |   |
| Red Hills | R4 | Empty |   | Empty |   |   |   |   | No pair left within the limit. See below. |
| Whole set |   |   |   |   |   | Value |   |   |   |
| Pairs |   |   |   |   |   | 11 |   |   |   |
| Year-end flock |   |   |   |   |   | 78 |   |   |   |
| Chicks added, 5 per pair |   |   |   |   |   | 55 |   |   |   |
| GD at year-end |   |   |   |   |   | 0.9402 |   |   |   |
| Projected GD |   |   |   |   |   | 0.9432 |   |   |   |
| Kinship of a pair is the F of its chicks. Projected GD depends on which birds breed and not on who is put with whom. Among the ways to pair the best birds, the one used has the lowest total kinship, then the closest match in mean kinship. The search shows no other set of birds does better. |   |   |   |   |   |   |   |   |   |
| Red Hills: why R4 stands empty |   |   |   |   |   |   |   |   |   |
| Cocks that can breed are listed down the side and hens across the top. Shaded kinships are within the limit. Out by age or HOLD: SB 77 (Age 6, limit 5); SB 86 (Age 5, limit 4). |   |   |   |   |   |   |   |   |   |
| Cock |   | Hen 127 | Hen 131 | Hen 134 | Hen 155 |   |   |   |   |
| SB 117 |   | 0.1094 | 0.1016 | 0.1016 | 0.0312 |   |   |   |   |
| SB 164 |   | 0 | 0 | 0 | 0.0938 |   |   |   |   |
| SB 201 |   | 0.0625 | 0.1758 | 0.1133 | 0.0664 |   |   |   |   |
| SB 215 |   | 0.25 | 0.0781 | 0.0781 | 0.0156 |   |   |   |   |
| SB 222 |   | 0.0938 | 0.0938 | 0.0938 | 0.0508 |   |   |   |   |
| If the Director approves a pair above the limit for R4 (birds not already in a pen, least related first): |   |   |   |   |   |   |   |   |   |
| Site | Pen | Cock SB | Cock band | Hen SB | Hen band | Kinship of pair | Projected GD |   | Note |
| Red Hills | R4 | 215 | KV-1361 | 131 | KV-1217 | 0.0781 | 0.9421 |   | 0.0156 over the limit. Other pens stay as above. |
| Red Hills | R4 | 222 | KV-1370 | 131 | KV-1217 | 0.0938 | 0.9418 |   | 0.0313 over the limit. Other pens stay as above. |
| Pair asked about: SB 148 x SB 116 |   |   |   |   |   |   |   |   |   |
| Kinship 0.1406. Limit 0.0625. Not allowed without written approval. SB 108 is a parent of both, so they are half brother and sister. With the studbook as exported their kinship comes out as 0.0000. Their chicks so far (SB 220, 221, 222, 223) have F 0.1406. |   |   |   |   |   |   |   |   |   |

**Sheet: Open items**

| Things the script leaves to a person |   |   |
|---|---|---|
| Subject | What | Suggested action |
| Red Hills R4 | No pair left within the 0.0625 limit. Least related pair left over: SB 215 x SB 131, kinship 0.0781. | Leave empty, or the Director approves that pair in writing (P-07 section 4). |
| SB 177 (KV-1298) | Alive and never typed, so parents (sire SB 139 or 73) and sex are not checked by DNA. | Send a feather sample with the next run. |
| SB 211 (KV-1356) | Alive and never typed, so parents and sex are not checked by DNA. | Send a feather sample with the next run. |

**Sheet: Parentage check**

| DNA check of every captive-bred bird |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Compared is the number of markers with enough data. Misses are markers the parents cannot explain. For changed birds every typed cock and hen in the flock that season was tried; next best is the number of misses of the second-best pen that season. |   |   |   |   |   |   |   |   |   |   |   |   |
| Results: confirmed 166, not typed 24, changed 8. |   |   |   |   |   |   |   |   |   |   |   |   |
| SB | Band | Sex | Recorded sire | Recorded dam | Compared | Misses | Result | Sire used | Dam used | Misses | Next best | Note |
| 11 | KV-1022 | F | SB 1 | SB 4 | 12 | 0 | Confirmed | SB 1 | SB 4 | 0 |   |   |
| 12 | KV-1023 | M | SB 1 | SB 4 | 13 | 0 | Confirmed | SB 1 | SB 4 | 0 |   |   |
| 13 | KV-1024 | M | SB 1 | SB 4 | 13 | 0 | Confirmed | SB 1 | SB 4 | 0 |   |   |
| 14 | KV-1027 | M | SB 9 | SB 2 | 13 | 0 | Confirmed | SB 9 | SB 2 | 0 |   | SB 9 not typed, so only the other parent is tested. |
| 15 | KV-1028 | M | SB 9 | SB 2 | 13 | 0 | Confirmed | SB 9 | SB 2 | 0 |   | SB 9 not typed, so only the other parent is tested. |
| 16 | KV-1029 | M | SB 7 | SB 8 | 13 | 0 | Confirmed | SB 7 | SB 8 | 0 |   |   |
| 17 | KV-1032 | M | SB 7 | SB 8 | 13 | 0 | Confirmed | SB 7 | SB 8 | 0 |   |   |
| 18 | KV-1033 | M | SB 3 | SB 5 |   |   | Not typed | SB 3 | SB 5 |   |   | No DNA. Studbook parents used. |
| 19 | KV-1034 | F | SB 3 | SB 5 |   |   | Not typed | SB 3 | SB 5 |   |   | No DNA. Studbook parents used. |
| 20 | KV-1036 | F | SB 3 | SB 5 |   |   | Not typed | SB 3 | SB 5 |   |   | No DNA. Studbook parents used. |
| 21 | KV-1038 | M | SB 3 | SB 5 | 13 | 0 | Confirmed | SB 3 | SB 5 | 0 |   |   |
| 22 | KV-1040 | M | SB 3 | SB 5 | 13 | 0 | Confirmed | SB 3 | SB 5 | 0 |   |   |
| 23 | KV-1042 | M | SB 6 | SB 10 | 13 | 0 | Confirmed | SB 6 | SB 10 | 0 |   |   |
| 24 | KV-1044 | F | SB 6 | SB 10 | 13 | 0 | Confirmed | SB 6 | SB 10 | 0 |   |   |
| 32 | KV-1060 | M | SB 14 | SB 26 | 12 | 0 | Confirmed | SB 14 | SB 26 | 0 |   |   |
| 33 | KV-1061 | M | SB 14 | SB 26 | 13 | 0 | Confirmed | SB 14 | SB 26 | 0 |   |   |
| 34 | KV-1063 | M | SB 14 | SB 26 | 13 | 0 | Confirmed | SB 14 | SB 26 | 0 |   |   |
| 35 | KV-1064 | M | SB 9 | SB 11 | 12 | 0 | Confirmed | SB 9 | SB 11 | 0 |   | SB 9 not typed, so only the other parent is tested. |
| 36 | KV-1065 | F | SB 9 | SB 11 |   |   | Not typed | SB 9 | SB 11 |   |   | No DNA. Studbook parents used. |
| 37 | KV-1066 | M | SB 23 | SB 2 |   |   | Not typed | SB 23 | SB 2 |   |   | No DNA. Studbook parents used. |
| 38 | KV-1069 | M | SB 23 | SB 2 | 13 | 0 | Confirmed | SB 23 | SB 2 | 0 |   |   |
| 39 | KV-1070 | F | SB 23 | SB 2 | 13 | 0 | Confirmed | SB 23 | SB 2 | 0 |   |   |
| 40 | KV-1071 | F | SB 23 | SB 2 | 13 | 0 | Confirmed | SB 23 | SB 2 | 0 |   |   |
| 41 | KV-1072 | M | SB 23 | SB 2 | 13 | 0 | Confirmed | SB 23 | SB 2 | 0 |   |   |
| 42 | KV-1073 | F | SB 17 | SB 24 |   |   | Not typed | SB 17 | SB 24 |   |   | No DNA. Studbook parents used. |
| 43 | KV-1074 | F | SB 17 | SB 24 | 12 | 0 | Confirmed | SB 17 | SB 24 | 0 |   |   |
| 44 | KV-1075 | F | SB 17 | SB 24 | 13 | 0 | Confirmed | SB 17 | SB 24 | 0 |   |   |
| 45 | KV-1076 | F | SB 25 | SB 8 | 13 | 0 | Confirmed | SB 25 | SB 8 | 0 |   |   |
| 46 | KV-1077 | M | SB 25 | SB 8 | 13 | 0 | Confirmed | SB 25 | SB 8 | 0 |   |   |
| 52 | KV-1085 | M | SB 50 | SB 19 | 13 | 0 | Confirmed | SB 50 | SB 19 | 0 |   | SB 19 not typed, so only the other parent is tested. |
| 53 | KV-1086 | F | SB 50 | SB 19 | 12 | 0 | Confirmed | SB 50 | SB 19 | 0 |   | SB 19 not typed, so only the other parent is tested. |
| 54 | KV-1087 | M | SB 27 | SB 28 | 13 | 0 | Confirmed | SB 27 | SB 28 | 0 |   |   |
| 55 | KV-1090 | F | SB 27 | SB 28 | 13 | 0 | Confirmed | SB 27 | SB 28 | 0 |   |   |
| 56 | KV-1091 | F | SB 27 | SB 28 | 13 | 0 | Confirmed | SB 27 | SB 28 | 0 |   |   |
| 57 | KV-1092 | M | SB 22 | SB 11 | 13 | 0 | Confirmed | SB 22 | SB 11 | 0 |   |   |
| 58 | KV-1093 | F | SB 22 | SB 11 | 13 | 0 | Confirmed | SB 22 | SB 11 | 0 |   |   |
| 59 | KV-1096 | F | SB 16 | SB 30 | 13 | 0 | Confirmed | SB 16 | SB 30 | 0 |   |   |
| 60 | KV-1097 | F | SB 16 | SB 30 | 13 | 0 | Confirmed | SB 16 | SB 30 | 0 |   |   |
| 61 | KV-1099 | M | SB 16 | SB 30 | 13 | 0 | Confirmed | SB 16 | SB 30 | 0 |   |   |
| 62 | KV-1100 | M | SB 25 | SB 51 | 13 | 0 | Confirmed | SB 25 | SB 51 | 0 |   |   |
| 63 | KV-1101 | F | SB 25 | SB 51 | 13 | 0 | Confirmed | SB 25 | SB 51 | 0 |   |   |
| 64 | KV-1102 | M | SB 46 | SB 26 | 13 | 0 | Confirmed | SB 46 | SB 26 | 0 |   |   |
| 65 | KV-1104 | M | SB 46 | SB 26 | 13 | 0 | Confirmed | SB 46 | SB 26 | 0 |   |   |
| 66 | KV-1107 | F | SB 27 | SB 26 |   |   | Not typed | SB 27 | SB 26 |   |   | No DNA. Studbook parents used. |
| 67 | KV-1108 | M | SB 27 | SB 26 | 13 | 0 | Confirmed | SB 27 | SB 26 | 0 |   |   |
| 68 | KV-1109 | F | SB 49 | SB 29 | 13 | 0 | Confirmed | SB 49 | SB 29 | 0 |   |   |
| 69 | KV-1110 | M | SB 49 | SB 29 | 13 | 0 | Confirmed | SB 49 | SB 29 | 0 |   |   |
| 70 | KV-1113 | F | SB 49 | SB 29 |   |   | Not typed | SB 49 | SB 29 |   |   | No DNA. Studbook parents used. |
| 71 | KV-1116 | M | SB 57 | SB 53 | 13 | 0 | Confirmed | SB 57 | SB 53 | 0 |   |   |
| 72 | KV-1117 | M | SB 57 | SB 53 |   |   | Not typed | SB 57 | SB 53 |   |   | No DNA. Studbook parents used. |
| 73 | KV-1118 | M | SB 57 | SB 53 | 13 | 0 | Confirmed | SB 57 | SB 53 | 0 |   |   |
| 74 | KV-1121 | F | SB 57 | SB 53 | 13 | 0 | Confirmed | SB 57 | SB 53 | 0 |   |   |
| 75 | KV-1122 | F | SB 54 | SB 2 | 13 | 0 | Confirmed | SB 54 | SB 2 | 0 |   |   |
| 76 | KV-1123 | M | SB 41 | SB 63 | 13 | 0 | Confirmed | SB 41 | SB 63 | 0 |   |   |
| 77 | KV-1126 | M | SB 41 | SB 63 | 13 | 0 | Confirmed | SB 41 | SB 63 | 0 |   |   |
| 78 | KV-1128 | F | SB 41 | SB 63 | 13 | 0 | Confirmed | SB 41 | SB 63 | 0 |   |   |

… (142 more rows in the original file)

**Sheet: Markers and samples**

| Markers, runs and sample labels |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Hens have one Z chromosome, so at a Z-linked marker a hen shows one allele and it came from her sire. A null allele does not amplify, so a bird can look as if it has only one allele and true parents can look wrong. Such a marker is left out. |   |   |   |   |   |   |   |
| Marker | Type | Alleles | Expected two-allele share | Cocks with two alleles | Hens with two alleles | Shift added to later runs, bp | Use |
| TPL04 | autosomal | 6 | 0.7623 | 83 of 104 | 75 of 95 | -2.04 | Used |
| TPL07 | autosomal | 7 | 0.8061 | 79 of 103 | 80 of 95 | +0.80 | Used |
| TPL11 | autosomal | 7 | 0.83 | 88 of 104 | 83 of 94 | -0.09 | Used |
| TPL12 | Z-linked | 6 | 0.7957 | 88 of 103 | 1 of 95 | -2.11 | Used. A hen is compared with her sire only. The "hen" with two alleles is SB 206, a cock |
| TPL15 | autosomal | 7 | 0.7982 | 82 of 104 | 74 of 95 | -4.04 | Used |
| TPL18 | autosomal | 6 | 0.7964 | 86 of 102 | 78 of 95 | +2.12 | Used |
| TPL22 | autosomal | 9 | 0.8342 | 91 of 104 | 81 of 93 | -0.03 | Used |
| TPL26 | null allele | 7 | 0.7992 | 53 of 102 | 38 of 89 | -1.08 | Left out. Too few birds with two alleles, in cocks and hens alike: sign of a null allele |
| TPL29 | autosomal | 9 | 0.8332 | 86 of 102 | 75 of 95 | +0.06 | Used |
| TPL31 | autosomal | 8 | 0.7794 | 87 of 104 | 79 of 95 | +4.06 | Used |
| TPL34 | Z-linked | 7 | 0.8386 | 86 of 103 | 1 of 95 | -1.90 | Used. A hen is compared with her sire only. The "hen" with two alleles is SB 206, a cock |
| TPL38 | autosomal | 8 | 0.8297 | 88 of 104 | 85 of 95 | +1.17 | Used |
| TPL41 | autosomal | 7 | 0.7833 | 81 of 104 | 81 of 95 | -0.08 | Used |
| TPL45 | autosomal | 8 | 0.8096 | 90 of 103 | 72 of 94 | +2.02 | Used |
| Shifts put genotypes\_run2\_2025.xlsx on the size scale of genotypes\_run1\_2022.csv. They come from the 6 birds typed more than once, whose genotypes then agree at every marker. |   |   |   |   |   |   |   |
| Tubes KV-1157 (SB 95) and KV-1158 (SB 96) in genotypes\_run1\_2022.csv: labels exchanged |   |   |   |   |   |   |   |
| With the labels exchanged, both birds and all their typed chicks fit the recorded parents. SB 95 (cock): 0 of 2 Z markers show two alleles as labelled, 2 of 2 exchanged. SB 96 (hen): 2 of 2 Z markers show two alleles as labelled, 0 of 2 exchanged. |   |   |   |   |   |   |   |
| SB | Recorded pair | Compared | Misses as labelled | Misses exchanged |   |   |   |
| 95 | SB 25 x SB 28 | 13 | 9 | 0 |   |   |   |
| 96 | SB 81 x SB 44 | 13 | 10 | 0 |   |   |   |
| 125 | SB 32 x SB 96 | 13 | 11 | 0 |   |   |   |
| 126 | SB 32 x SB 96 | 12 | 10 | 0 |   |   |   |
| 135 | SB 95 x SB 80 | 13 | 11 | 0 |   |   |   |
| 136 | SB 95 x SB 80 | 13 | 9 | 0 |   |   |   |
| 156 | SB 110 x SB 96 | 13 | 8 | 0 |   |   |   |
| 157 | SB 110 x SB 96 | 13 | 9 | 0 |   |   |   |
| 167 | SB 95 x SB 90 | 13 | 10 | 0 |   |   |   |
| 169 | SB 95 x SB 90 | 13 | 10 | 0 |   |   |   |
| Wild birds |   |   |   |   |   |   |   |
| Wild birds other than nest mates are taken as unrelated, as in 2024. Nothing in the DNA says otherwise: the pair most like brother and sister (SB 2 and SB 110) is only 3 to 1 for it, out of 294 pairs looked at. This panel cannot rule out half brothers and sisters. |   |   |   |   |   |   |   |

**Sheet: Kinship matrix**

| Kinship between every two birds alive on 31 December 2025. The diagonal is (1 + F) / 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shaded: above the 0.0625 limit for a pair. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SB | 38 | 77 | 78 | 84 | 85 | 86 | 88 | 90 | 91 | 93 | 94 | 95 | 111 | 112 | 115 |
| 38 | 0.5 | 0.125 | 0.125 | 0.125 | 0.125 | 0.125 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0625 |
| 77 | 0.125 | 0.5 | 0.25 | 0.0625 | 0.0625 | 0.0625 | 0 | 0 | 0 | 0.0625 | 0.0625 | 0.0625 | 0 | 0 | 0.0312 |
| 78 | 0.125 | 0.25 | 0.5 | 0.0625 | 0.0625 | 0.0625 | 0 | 0 | 0 | 0.0625 | 0.0625 | 0.0625 | 0 | 0 | 0.0312 |
| 84 | 0.125 | 0.0625 | 0.0625 | 0.5 | 0.25 | 0.25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 85 | 0.125 | 0.0625 | 0.0625 | 0.25 | 0.5 | 0.25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 86 | 0.125 | 0.0625 | 0.0625 | 0.25 | 0.25 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 88 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5625 | 0.3125 | 0.3125 | 0.0938 | 0.0938 | 0.0938 | 0 | 0 | 0.0547 |
| 90 | 0 | 0 | 0 | 0 | 0 | 0 | 0.3125 | 0.5625 | 0.3125 | 0.0938 | 0.0938 | 0.0938 | 0 | 0 | 0.0547 |
| 91 | 0 | 0 | 0 | 0 | 0 | 0 | 0.3125 | 0.3125 | 0.5625 | 0.0938 | 0.0938 | 0.0938 | 0 | 0 | 0.0547 |
| 93 | 0 | 0.0625 | 0.0625 | 0 | 0 | 0 | 0.0938 | 0.0938 | 0.0938 | 0.5 | 0.25 | 0.25 | 0 | 0 | 0.0469 |
| 94 | 0 | 0.0625 | 0.0625 | 0 | 0 | 0 | 0.0938 | 0.0938 | 0.0938 | 0.25 | 0.5 | 0.25 | 0 | 0 | 0.0469 |
| 95 | 0 | 0.0625 | 0.0625 | 0 | 0 | 0 | 0.0938 | 0.0938 | 0.0938 | 0.25 | 0.25 | 0.5 | 0 | 0 | 0.0469 |
| 111 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5 | 0 | 0 |
| 112 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5 | 0 |
| 115 | 0.0625 | 0.0312 | 0.0312 | 0 | 0 | 0 | 0.0547 | 0.0547 | 0.0547 | 0.0469 | 0.0469 | 0.0469 | 0 | 0 | 0.5 |
| 116 | 0.0625 | 0.0312 | 0.0312 | 0.0312 | 0.0312 | 0.0312 | 0.0938 | 0.0938 | 0.0938 | 0.0625 | 0.0625 | 0.0625 | 0 | 0 | 0.1328 |
| 117 | 0.0625 | 0.0312 | 0.0312 | 0.0312 | 0.0312 | 0.0312 | 0.0938 | 0.0938 | 0.0938 | 0.0625 | 0.0625 | 0.0625 | 0 | 0 | 0.1328 |
| 118 | 0.0625 | 0.0312 | 0.0312 | 0.0312 | 0.0312 | 0.0312 | 0.0938 | 0.0938 | 0.0938 | 0.0625 | 0.0625 | 0.0625 | 0 | 0 | 0.1328 |
| 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.25 | 0 | 0 |
| 120 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.25 | 0 | 0 |
| 121 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.25 | 0 | 0 |
| 122 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.25 | 0 | 0 |
| 127 | 0 | 0 | 0 | 0.0625 | 0.0625 | 0.0625 | 0.1562 | 0.1562 | 0.1562 | 0.0625 | 0.0625 | 0.0625 | 0 | 0 | 0.0312 |
| 131 | 0.0625 | 0.0312 | 0.0312 | 0.1562 | 0.1562 | 0.2812 | 0.0781 | 0.0781 | 0.0781 | 0.0312 | 0.0312 | 0.0312 | 0 | 0 | 0.0156 |
| 134 | 0.0625 | 0.0312 | 0.0312 | 0.1562 | 0.1562 | 0.2812 | 0.0781 | 0.0781 | 0.0781 | 0.0312 | 0.0312 | 0.0312 | 0 | 0 | 0.0156 |
| 135 | 0 | 0.0312 | 0.0312 | 0.0312 | 0.0312 | 0.0312 | 0.0469 | 0.0469 | 0.0469 | 0.125 | 0.125 | 0.25 | 0 | 0 | 0.0234 |
| 145 | 0 | 0.0312 | 0.0312 | 0 | 0 | 0 | 0.0469 | 0.0469 | 0.0469 | 0.25 | 0.125 | 0.125 | 0.25 | 0 | 0.0234 |
| 148 | 0 | 0 | 0 | 0.0312 | 0.0312 | 0.0312 | 0.0391 | 0.0391 | 0.0391 | 0.0156 | 0.0156 | 0.0156 | 0.125 | 0 | 0.0078 |
| 149 | 0 | 0 | 0 | 0.0312 | 0.0312 | 0.0312 | 0.0391 | 0.0391 | 0.0391 | 0.0156 | 0.0156 | 0.0156 | 0.125 | 0 | 0.0078 |
| 151 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.25 | 0 |
| 155 | 0 | 0.0312 | 0.0312 | 0 | 0 | 0 | 0.0469 | 0.0469 | 0.0469 | 0.25 | 0.125 | 0.125 | 0.25 | 0 | 0.0234 |
| 156 | 0.0156 | 0.0078 | 0.0078 | 0.0469 | 0.0469 | 0.0469 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 161 | 0.0312 | 0.0156 | 0.0156 | 0.0938 | 0.1562 | 0.0938 | 0.0547 | 0.0547 | 0.0547 | 0.0469 | 0.0469 | 0.0469 | 0 | 0 | 0.0312 |
| 164 | 0 | 0.125 | 0.125 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0625 | 0.0625 | 0.0625 | 0.125 | 0 | 0 |
| 167 | 0 | 0.0312 | 0.0312 | 0 | 0 | 0 | 0.2031 | 0.3281 | 0.2031 | 0.1719 | 0.1719 | 0.2969 | 0 | 0 | 0.0508 |
| 169 | 0 | 0.0312 | 0.0312 | 0 | 0 | 0 | 0.2031 | 0.3281 | 0.2031 | 0.1719 | 0.1719 | 0.2969 | 0 | 0 | 0.0508 |
| 173 | 0.125 | 0.1562 | 0.2812 | 0.1562 | 0.2812 | 0.1562 | 0 | 0 | 0 | 0.0312 | 0.0312 | 0.0312 | 0 | 0 | 0.0156 |
| 174 | 0 | 0 | 0 | 0 | 0 | 0 | 0.2812 | 0.1562 | 0.1562 | 0.0469 | 0.0469 | 0.0469 | 0 | 0.125 | 0.0273 |
| 175 | 0 | 0 | 0 | 0 | 0 | 0 | 0.2812 | 0.1562 | 0.1562 | 0.0469 | 0.0469 | 0.0469 | 0 | 0 | 0.0664 |
| 176 | 0 | 0 | 0 | 0 | 0 | 0 | 0.2812 | 0.1562 | 0.1562 | 0.0469 | 0.0469 | 0.0469 | 0 | 0.125 | 0.0273 |
| 177 | 0 | 0 | 0 | 0 | 0 | 0 | 0.2812 | 0.1562 | 0.1562 | 0.0469 | 0.0469 | 0.0469 | 0 | 0.0625 | 0.0469 |
| 178 | 0.0312 | 0.0156 | 0.0156 | 0.0156 | 0.0156 | 0.0156 | 0.2031 | 0.2031 | 0.2031 | 0.0781 | 0.0781 | 0.0781 | 0 | 0 | 0.0938 |
| 179 | 0.0312 | 0.0156 | 0.0156 | 0.0156 | 0.0156 | 0.0156 | 0.2031 | 0.2031 | 0.2031 | 0.0781 | 0.0781 | 0.0781 | 0 | 0 | 0.0938 |
| 180 | 0.0312 | 0.0156 | 0.0156 | 0.0156 | 0.0156 | 0.0156 | 0.2031 | 0.2031 | 0.2031 | 0.0781 | 0.0781 | 0.0781 | 0 | 0 | 0.0938 |
| 181 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.25 | 0 |
| 183 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.25 | 0 |
| 184 | 0.0469 | 0.0859 | 0.0859 | 0.0625 | 0.0625 | 0.0625 | 0.0781 | 0.0781 | 0.0781 | 0.0625 | 0.0625 | 0.0625 | 0 | 0 | 0.0312 |
| 185 | 0.0469 | 0.0859 | 0.0859 | 0.0625 | 0.0625 | 0.0625 | 0.0781 | 0.0781 | 0.0781 | 0.0625 | 0.0625 | 0.0625 | 0 | 0 | 0.0312 |
| 187 | 0 | 0 | 0 | 0.0312 | 0.0312 | 0.0312 | 0.0781 | 0.0781 | 0.0781 | 0.0312 | 0.0312 | 0.0312 | 0 | 0.125 | 0.0156 |
| 188 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.25 | 0 | 0 |
| 189 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.25 | 0 | 0 |
| 190 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.25 | 0 | 0 |
| 194 | 0.0625 | 0.0312 | 0.0312 | 0.1406 | 0.1406 | 0.2656 | 0.0195 | 0.0195 | 0.0195 | 0.0078 | 0.0078 | 0.0078 | 0.0625 | 0 | 0.0039 |
| 195 | 0.0625 | 0.0312 | 0.0312 | 0.1406 | 0.1406 | 0.2656 | 0.0195 | 0.0195 | 0.0195 | 0.0078 | 0.0078 | 0.0078 | 0.0625 | 0 | 0.0039 |
| 200 | 0.0469 | 0.0234 | 0.0234 | 0.125 | 0.125 | 0.1875 | 0.0391 | 0.0391 | 0.0391 | 0.0156 | 0.0156 | 0.0156 | 0 | 0 | 0.0078 |
| 201 | 0.0625 | 0.0391 | 0.0391 | 0.1016 | 0.1016 | 0.1328 | 0.0469 | 0.0469 | 0.0469 | 0.0703 | 0.0391 | 0.0391 | 0.0625 | 0 | 0.0176 |
| 202 | 0.0625 | 0.0391 | 0.0391 | 0.1016 | 0.1016 | 0.1328 | 0.0469 | 0.0469 | 0.0469 | 0.0703 | 0.0391 | 0.0391 | 0.0625 | 0 | 0.0176 |

… (21 more rows and more columns in the original file)

**Sheet: Method**

| Rules and assumptions |   |
|---|---|
| Point | What was done |
| Source files | studbook\_export\_2026-01-05.csv, breeding\_log\_2017-2025.xlsx, fall\_health\_check\_2025.xlsx, flock\_genetics\_yearend\_2024.xlsx, genotypes\_run1\_2022.csv, genotypes\_run2\_2025.xlsx. Read as received and not altered. |
| Flock | Every studbook bird alive on 31 December at either site (P-07 section 1). Birds that died or were released by then are out. |
| Bands | DNA samples carry the band worn on the day, so replaced bands are traced to the SB number through the studbook remarks. |
| Parentage | Recorded parents stand if they miss at 1 marker or fewer. At 3 or more they are rejected and all typed birds in the flock that season are tried. A new parent is accepted only if it misses at 1 or fewer, the next best pen that season misses at 3 or more, no other pair in the flock fits as well, and … |
| Birds without DNA | Studbook parents used. |
| Sire one of two, no DNA | Each candidate counts as half a sire. P-07 does not cover this. The Gene diversity sheet shows the result with either. |
| Wild birds | Unrelated to each other and not inbred, except nest mates: sheet 18-03, SB 27, 28, 29; sheet 19-01, SB 48, 49 with dam SB 47. One cock is assumed per nest, and the DNA fits that. |
| Can breed | Cocks aged 1 to 5 and hens 1 to 4 in 2026, not on HOLD. |
| Sites | Birds are paired only within their site. Red Hills is closed to bird movements until 1 June 2026 at the earliest. |
| Pairs | As many pens as the limit of 0.0625 allows, then the highest projected GD: year-end flock plus 5 chicks per pair, no deaths (P-07 section 4). |
| Pair exactly at the limit | Allowed. P-07 says 0.0625 or less. |

## note\_to\_Carolyn\_Patterson.docx

[Open the file](output/note_to_Carolyn_Patterson.docx) · Word document, 38 KB

**To:** Carolyn Patterson **Copy:** Betty Ross, Charles Porter **For:** Friday 23 January 2026

We do not have to file a founder request. Eleven of the twelve pens can be filled. SB 148 and 116 should not go back together. Carolyn, there are two decisions for you at the end.

##### Betty: the founder request

**No.** Gene diversity at the end of 2025 is **0.9402**. Section 5 calls for a request if it falls by more than 1.0 percentage point in a year. On the same corrected records the end of 2024 was 0.9442, so it fell by **0.40** of a point.

Please do not set 0.9402 against Susan’s 0.9567. That gap is 1.65 points, but 1.25 of it is correction, not loss. Her arithmetic was right for the records she had. They counted chicks from the same wild nest as unrelated, and some parents were wrong. The board should see 0.9567 restated as 0.9442. On the uncorrected records the answer is also no (a fall of 0.09 of a point).

##### Charles: 148 with 116

**No.** They are half brother and sister. SB 52 was found dead on 9 May 2022 and SB 108 went into his pen. DNA shows 108, not 52, is the father of 116, and 108 is also the father of 148. Their kinship is 0.1406 and the limit is 0.0625. The studbook showed them as unrelated last year. They hatched well, but those chicks are inbred, and neither bird is in this year’s best set.

##### Pairs for 2026

| **Pen** | **Cock** | **Hen** | **Kinship** |     | **Pen** | **Cock** | **Hen** | **Kinship** |
|---------|----------|---------|-------------|-----|---------|----------|---------|-------------|
| T1      | SB 84    | SB 151  | 0.0000      |     | T7      | SB 188   | SB 224  | 0.0000      |
| T2      | SB 94    | SB 189  | 0.0000      |     | T8      | SB 200   | SB 190  | 0.0000      |
| T3      | SB 112   | SB 156  | 0.0000      |     | R1      | SB 117   | SB 155  | 0.0313      |
| T4      | SB 122   | SB 181  | 0.0000      |     | R2      | SB 164   | SB 134  | 0.0000      |
| T5      | SB 175   | SB 173  | 0.0000      |     | R3      | SB 201   | SB 127  | 0.0625      |
| T6      | SB 183   | SB 185  | 0.0000      |     | R4      | Empty    |         |             |

Projected gene diversity with all eleven pairs is **0.9432**, up from 0.9402. No other set that fills eleven pens does better. Red Hills uses only the birds already there, since the gate is shut until June.

##### Carolyn: what you have to decide

**1. Accept the record changes?** There are 21 entries for 14 birds, each with its evidence in the workbook. All the figures here assume yes.

- SB 116, 117 and 118: the father is 108, not 52. SB 115 stays with 52.

- SB 145 and 151: their parents were exchanged. They shared the hatcher tray whose divider was down on 5 June 2023.

- SB 174 and 176 are by 139, and 175 is by 73. This settles pen 10 of 2024, except for 177, who has no DNA yet.

- SB 206 is a cock, not a hen.

- SB 27, 28 and 29 came from one wild nest. SB 48 and 49 are chicks of SB 47. They are no longer counted as unrelated.

**2. Leave R4 empty?** I recommend yes. Every remaining pair at Red Hills is over the limit. The closest is SB 215 with 131, at 0.0781, which needs your written approval. It would add about five birds for fall release but lower projected gene diversity to 0.9421. The two old birds there, SB 77 and 86, are past the P-07 age limits. Jennifer needs your answer before the first week of March.

##### Still open

SB 177 and 211 are the only living birds without DNA. Neither is in a pair. Please send their feathers with run 3, and ask the lab to retype about six earlier birds so the runs can be lined up. The run 1 tubes for SB 95 and 96 were exchanged. I allowed for that, and the lab should be told.
