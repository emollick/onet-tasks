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
              % ((s, "cock" if sex[s] == "M" else "hen") + T0.z_hets(s) + T1.z_hets(s)) for s in (s1, s2)]
        if good:
            swaps.setdefault(run, []).append((s1, s2))
        else:
            review("%s, tubes %s and %s" % (run, b1, b2), "Exchanging these labels does not make the parents fit. Not done.",
                   "Check TUBE_SWAPS in the settings.")
        swap_rows.append((run, b1, b2, s1, s2, good, tab, zt))
    fixed = []
    for name, g in called:
        g = dict(g)
        for s1, s2 in swaps.get(name, []):
            g[s1], g[s2] = g.get(s2, {}), g.get(s1, {})
        fixed.append((name, g))
    G, source = merge(fixed, {})
    minfo = classify_markers(G, markers, sex)
    T = Tester(G, minfo)
    print("Markers: %d autosomal, Z-linked %s, left out for a null allele %s" % (len(T.auto), ", ".join(T.z), ", ".join(T.null) or "none"))
    for name, x, y, before, after in suspect_swaps(fixed, minfo, sex, book):
        review("%s, tubes of SB %d and SB %d" % (name, x, y),
               "The labels look exchanged: both birds and their chicks fit their parents only if the tubes are swapped.",
               "If the lab or field sheets agree, add the pair to TUBE_SWAPS and run again.")

    # --- sex
    changes = []
    for b in sorted(G):
        h, n = T.z_hets(b)
        if sex[b] == "F" and n >= 2 and h >= 2:
            if any(int(r["Dam"]) == b for _, r in book.iterrows() if r["Dam"].isdigit()):
                review("SB %d" % b, "Recorded as a hen that laid, but DNA shows two Z chromosomes.", "Mislabelled tube? Check.")
                continue
            calls = ", ".join("%s %d/%d" % (m, *G[b][m]) for m in T.z if m in G[b])
            others = [x for x in G if sex[x] == "F" and x != b]
            clean = sum(T.z_hets(x)[0] == 0 for x in others)
            info = nest.get(b)
            sib = ""
            changes.append([b, "Sex", "F", "M", "DNA: two alleles at each Z-linked marker (%s), so two Z chromosomes, a cock. "
                            "%d of the other %d typed hens show one allele at each. Sexed by hand at banding.%s" % (calls, clean, len(others), sib)])
            sex[b] = "M"
        elif sex[b] == "F" and h == 1:
            review("SB %d" % b, "Recorded hen with two alleles at one Z-linked marker.", "Typing error or a cock. Check the bird.")
        elif sex[b] == "M" and n >= 2 and h == 0:
            sired = [c for c, r in book.iterrows() if r["Sire"] == str(b)]
            if not sired:
                review("SB %d" % b, "Recorded cock with one allele at every Z-linked marker. Could be a hen.", "Check the bird.")

    # --- parents
    prows = check_parents(book, T, sex, nest)
    P = {sb: [r["Sire"], r["Dam"]] for sb, r in book.iterrows()}
    used = {r["sb"]: r for r in prows}
    for r in prows:
        sb = r["sb"]
        if r["verdict"] != "Changed":
            continue
        info = nest[sb]
        P[sb] = list(r["use"])
        fit = "SB %s x SB %s misses at %d of %d markers. The next best pen that season misses at %d." % (
            r["use"] + (r["new_miss"], r["new_n"], r["next"]))
        if r["next_any"][0] < MIN_MISS_WRONG:
            fit += " Closest of all birds in the flock: SB %d x SB %d, missing at %d, never penned together that season." % (r["next_any"][1:3] + r["next_any"][:1])
        if r["rec"][0] == "MULT":
            others = [c for c in info["cocks"] if str(c) != r["use"][0]]
            txt = "; ".join("SB %d misses at %d of %d" % (c, *[len(v) if isinstance(v, list) else v for v in
                            T.misses(sb, c, info["dam"], sex[sb])]) for c in others)
            ev = "DNA: %s Other cock in the pen: %s." % (fit, txt)
        else:
            ev = "DNA: recorded parents miss at %d of %d markers. %s" % (r["miss"], r["n"], fit)
        if r["use"][0] != r["rec"][0] and not r["tray"] and info["remark"]:
            ev += " Breeding log %d pen %d: \"%s\"" % (info["season"], info["pen"], info["remark"].rstrip())
        if r["tray"]:
            kids = [c for c in book.index if str(sb) in P[c] and c in G]
            kids_ok = sum(len(T.misses(c, int(P[c][0]), int(P[c][1]), sex[c])[0]) <= MAX_MISS_OK for c in kids if P[c][0].isdigit())
            ev += " Breeding log, %s" % tray_text(info)
            if kids:
                ev += " The sample itself is right: %d of %d typed chicks of this bird fit it." % (kids_ok, len(kids))
            else:
                review("SB %d" % sb, "Parents changed to another pen in the same hatcher tray, and no chicks to confirm the DNA tube is this bird's.",
                       "Compare tube labels before accepting.")
        for k, fld in ((0, "Sire"), (1, "Dam")):
            if r["use"][k] != r["rec"][k]:
                changes.append([sb, fld, r["rec"][k], r["use"][k], ev])
        r["note"] = "See Record changes."

    # --- wild nests
    wild = [sb for sb in book.index if book.at[sb, "Sire"] == "WILD" and sb in G]
    freq = {m: pd.Series([x for b in wild if m in G[b] for x in G[b][m]]).value_counts(normalize=True).to_dict() for m in T.auto}
    nest_birds = {b for w in WILD_NESTS for b in w["birds"] + ([w["dam"]] if w["dam"] else [])}
    for w in WILD_NESTS:
        tag = w["sheet"]
        lods = ["SB %d and %d, %s to 1" % (i, j, "{:,}".format(int(float("%.1g" % 10 ** lod_fullsib(G, T.auto, freq, i, j)))))
                for i, j in itertools.combinations([b for b in w["birds"] if b in G], 2)]
        ev = w["log"] + " DNA favours full brother/sister over unrelated: %s." % "; ".join(lods)
        dam_id = str(w["dam"]) if w["dam"] else "nest %s hen" % tag
        for i in w["birds"]:
            ev2 = ev
            if w["dam"] and i in G and w["dam"] in G:
                bad, n = T.misses(i, None, w["dam"], sex[i])
                ev2 += " SB %d misses as dam of SB %d at %d of %d markers." % (w["dam"], i, len(bad), n)
            for k, fld, val in ((0, "Sire", "nest %s cock" % tag), (1, "Dam", dam_id)):
                if P[i][k] == "WILD":
                    changes.append([i, fld, "WILD", ("SB " + val if val.isdigit() else "Wild, " + val), ev2])
                    P[i][k] = val
        P.setdefault("nest %s cock" % tag, ["WILD", "WILD"])
        if not w["dam"]:
            P.setdefault(dam_id, ["WILD", "WILD"])
    others = sorted(((lod_fullsib(G, T.auto, freq, i, j), i, j) for i, j in itertools.combinations(wild, 2)
                     if not (i in nest_birds and j in nest_birds and any(i in w["birds"] + [w["dam"]] and j in w["birds"] + [w["dam"]] for w in WILD_NESTS))),
                    reverse=True)
    if others[0][0] > 2:
        review("SB %d and SB %d" % others[0][1:], "Two wild birds look like brother and sister by DNA.", "Check the acquisition log.")
    changes.sort(key=lambda c: (c[0], {"Sire": 0, "Dam": 1, "Sex": 2}[c[1]]))

    # --- kinship
    half = {sb: nest[sb]["cocks"] for sb in book.index if P[sb][0] == "MULT" and sb in nest}
    K = kinship(P, half)
    flock, prior = alive_on(book, CENSUS), alive_on(book, PRIOR_CENSUS)
    mk = K.loc[flock, flock].mean(axis=1)
    F = {b: 2 * K.at[b, b] - 1 for b in flock}
    gd, gd0 = gene_diversity(K, flock), gene_diversity(K, prior)
    Praw = {sb: [r["Sire"], r["Dam"]] for sb, r in book.iterrows()}
    Kraw = kinship(Praw, half, "unknown")
    raw, raw0 = gene_diversity(Kraw, flock), gene_diversity(Kraw, prior)
    Pnest = {k: list(v) for k, v in P.items()}
    for w in WILD_NESTS:
        for i in w["birds"]:
            Pnest[i] = ["WILD", "WILD"]
    Kn = kinship(Pnest, half)
    request = round(gd0 - gd, 10) > FOUNDER_TRIGGER
    sens = [("Studbook as exported, wild birds all unrelated, MULT sires unrelated (the 2024 method)", raw0, raw),
            ("Corrected parents, but wild nest mates still treated as unrelated", gene_diversity(Kn, prior), gene_diversity(Kn, flock))]
    open_mult = [b for b in flock if P[b][0] == "MULT"]
    if open_mult:
        for i in range(max(len(half[b]) for b in open_mult)):
            Ki = kinship(P, half, i)
            names = ", ".join("SB %d sired by SB %d" % (b, half[b][i]) for b in open_mult)
            sens.append(("Corrected parents, " + names, gene_diversity(Ki, prior), gene_diversity(Ki, flock)))
    for lab, x, y in sens:
        if (x - y > FOUNDER_TRIGGER) != request:
            review("Founder request", "The answer changes under: %s" % lab, "Settle this before deciding.")
    repro = None
    if PREVIOUS_GENETICS:
        pv = pd.read_excel(path_of(a.inputs, PREVIOUS_GENETICS), sheet_name="Birds").set_index("SB")
        mraw = Kraw.loc[prior, prior].mean(axis=1)
        same = set(pv.index) == set(prior)
        repro = (same, float((pv["Mean kinship"] - mraw.reindex(pv.index)).abs().max()) if same else np.nan, raw0)

    # --- who can breed
    hc = pd.read_excel(path_of(a.inputs, HEALTH_CHECK), sheet_name=0)
    col = [c for c in hc.columns if str(c).startswith("Breeding")][0]
    if str(BREEDING_YEAR) not in str(col):
        review(HEALTH_CHECK, "Its column is headed \"%s\" but the pairs are for %d." % (col, BREEDING_YEAR), "Use the matching health check.")
    health = hc.set_index("SB")
    reason = {}
    for b in flock:
        age = BREEDING_YEAR - hatch_year(book, b)
        why = []
        if not 1 <= age <= MAX_AGE[sex[b]]:
            why.append("Age %d, limit %d" % (age, MAX_AGE[sex[b]]))
        if b not in health.index:
            why.append("No health check")
            review("SB %d" % b, "Alive but not on the fall health check.", "Kept out of the pens.")
        elif str(health.at[b, col]).strip().upper() == "HOLD":
            why.append("HOLD: " + str(health.at[b, "Findings"]))
        if b in DO_NOT_PAIR:
            why.append("Excluded in settings")
        if book.at[b, "Status"] != "Alive":
            why.append("%s %s" % (book.at[b, "Status"], book.at[b, "StatusDate"]))
        if b not in G:
            why_dna = True
        reason[b] = "; ".join(why)
    if set(health.index) - set(flock):
        print("Note: on the health check but not alive at census: SB %s" % sorted(set(health.index) - set(flock)))

    sites = {}
    for s, pens in PENS.items():
        cocks = [b for b in flock if book.at[b, "Site"] == s and sex[b] == "M" and not reason[b]]
        hens = [b for b in flock if book.at[b, "Site"] == s and sex[b] == "F" and not reason[b]]
        nb = {x: {h for h in hens if K.at[x, h] <= MAX_PAIR_KINSHIP + EPS} for x in cocks}
        sites[s] = {"M": cocks, "F": hens, "nb": nb, "n": min(len(pens), len(max_matching(cocks, nb)))}
    print("Choosing pairs ...")
    chosen, proven, nodes = choose_birds(K, flock, sites)
    if not proven:
        review("Pairs", "The search for the best set ran out of time. The set shown is the best found but not proven best.",
               "Usable. Ask for help if you want certainty.")
    pairs = []
    for s, pens in PENS.items():
        pr = match_up(K, mk, [b for b in chosen if b in sites[s]["M"]], [b for b in chosen if b in sites[s]["F"]], sites[s]["nb"])
        pairs += [(s, pens[i], x, h) for i, (x, h) in enumerate(pr)]
    plain = [(x, h) for _, _, x, h in pairs]
    pgd = projected_gd(K, flock, plain)
    # independent check: put the chicks in the pedigree and recompute
    P2, ids = {k: list(v) for k, v in P.items()}, list(flock)
    for i, (x, h) in enumerate(plain):
        for j in range(CHICKS_PER_PAIR):
            P2["chick %d-%d" % (i, j)] = [str(x), str(h)]
            ids.append("chick %d-%d" % (i, j))
    assert abs(gene_diversity(kinship(P2, half), ids) - pgd) < 1e-9, "projected GD check failed"
    # empty pens: least related pair among the birds left over
    extra = []
    for s, pens in PENS.items():
        empty = pens[sites[s]["n"]:]
        if not empty:
            continue
        left = sorted(((K.at[x, h], -projected_gd(K, flock, plain + [(x, h)]), x, h) for x in sites[s]["M"] for h in sites[s]["F"]
                       if x not in chosen and h not in chosen))
        extra.append((s, empty, left))
        review("%s %s" % (s, ", ".join(empty)), "No pair left within the %.4f limit.%s" % (MAX_PAIR_KINSHIP,
               " Least related pair left over: SB %d x SB %d, kinship %s." % (left[0][2], left[0][3], f4(left[0][0])) if left else ""),
               "Leave empty, or the Director approves that pair in writing (P-07 section 4).")
    for b in [x for x in flock if x not in G]:
        review("SB %d (%s)" % (b, book.at[b, "Band"]), "Alive and never typed, so parents%s and sex are not checked by DNA."
               % (" (sire SB %s)" % " or ".join(map(str, half[b])) if b in half else ""), "Send a feather sample with the next run.")

    write_workbook(a.output, locals())
    print("\nFlock on %s: %d birds. GD %.4f" % (nice_date(CENSUS), len(flock), gd))
    print("Flock on %s: %d birds. GD %.4f on the same corrected records (reported then: %s)"
          % (nice_date(PRIOR_CENSUS), len(prior), gd0, PUBLISHED_GD.get(PRIOR_CENSUS, "-")))
    print("Change %+.2f percentage points. Founder request: %s" % (100 * (gd - gd0), "YES" if request else "NO"))
    print("Record changes: %d entries for %d birds" % (len(changes), len({c[0] for c in changes})))
    for s, pen, x, h in pairs:
        print("  %-3s SB %d x SB %d  kinship %s" % (pen, x, h, f4(K.at[x, h])))
    print("Projected GD %.4f (%s, %d branches searched)" % (pgd, "proven best" if proven else "NOT proven best", nodes))
    print("\nNEEDS A PERSON (%d)" % len(REVIEW))
    for r in REVIEW:
        print("  * %s: %s -> %s" % r)


def merge_quiet_swap(called, sw):
    n = len(REVIEW)
    r = merge(called, sw)
    del REVIEW[n:]
    return r


def show(p):
    return ("SB " + p) if p.isdigit() else p


def write_workbook(folder, v):
    book, P, K, G, mk, F, sex = v["book"], v["P"], v["K"], v["G"], v["mk"], v["F"], v["sex"]
    flock, pairs, sites, reason = v["flock"], v["pairs"], v["sites"], v["reason"]
    wb = Workbook()
    wb.remove(wb.active)
    cy, py = CENSUS[:4], PRIOR_CENSUS[:4]
    npens = sum(map(len, PENS.values()))
    drop = v["gd0"] - v["gd"]

    s = Sheet(wb, "Summary", [58, 18, 62], "Flock genetics, year-end %s, and pairs for %d" % (cy, BREEDING_YEAR),
              ["Definitions and rules: protocol KVPGC-P-07, revision 4. Parents used are the studbook parents after the DNA check."])
    emp = ["%s %s" % (x[0], ", ".join(x[1])) for x in v["extra"]]
    rows = [("Birds alive on %s" % nice_date(CENSUS), len(flock), "%d of them typed" % sum(b in G for b in flock)),
            ("Gene diversity, %s" % nice_date(CENSUS), v["gd"], "Sheet Gene diversity"),
            ("Gene diversity, %s, same corrected records" % nice_date(PRIOR_CENSUS), v["gd0"],
             "Reported at the time as %.4f" % PUBLISHED_GD[PRIOR_CENSUS] if PRIOR_CENSUS in PUBLISHED_GD else ""),
            ("Drop over the year, percentage points", round(100 * drop, 2), "Request needed if more than %.1f" % (100 * FOUNDER_TRIGGER)),
            ("Founder request under section 5", "Yes" if v["request"] else "No", "Both years must be on the same records"),
            ("Pens filled", "%d of %d" % (len(pairs), npens), ("Empty: " + "; ".join(emp)) if emp else ""),
            ("Projected gene diversity with the pairs", v["pgd"], "Sheet Pairs %d" % BREEDING_YEAR),
            ("Entries to change in the studbook", len(v["changes"]), "%d birds. Sheet Record changes" % len({c[0] for c in v["changes"]}))]
    s.table(["Item", "Result", "Where or why"], rows, {2: "0.0000"})
    s.ws["B%d" % (s.r - 6)].number_format = "0.00"
    s.text("Sheets", True)
    s.table(["Sheet", "", "What is in it"], [
        ("Record changes", "", "Old entry, new entry and evidence, one line per entry"),
        ("Flock %s" % cy, "", "Every bird alive at year-end: sex, parents used, F, mean kinship, whether it can breed"),
        ("Gene diversity", "", "Both year-ends, the section 5 test, and how far the result depends on the assumptions"),
        ("Pairs %d" % BREEDING_YEAR, "", "Pairs by pen, kinship, projected gene diversity, empty pens, pairs asked about"),
        ("Open items", "", "Things the script leaves to a person"),
        ("Parentage check", "", "DNA result for every captive-bred bird"),
        ("Markers and samples", "", "How the runs were lined up, marker types, exchanged tubes"),
        ("Kinship matrix", "", "Kinship between any two birds in the flock"),
        ("Method", "", "Rules and assumptions")])

    # ---------------------------------------------------------------- changes
    s = Sheet(wb, "Record changes", [8, 11, 8, 18, 24, 104], "Changes to studbook records",
              ["One line for each entry that changes. Nothing has been changed in the studbook itself.",
               "A miss is a marker where the chick's alleles cannot have come from those parents. True parents miss at 0 or 1."])
    s.table(["SB", "Band", "Entry", "Old entry", "New entry", "Evidence"],
            [(c[0], book.at[c[0], "Band"], c[1], show(c[2]), show(c[3]), c[4]) for c in v["changes"]], freeze=True)
    looked = [r for r in v["prows"] if r["verdict"] == "Confirmed" and r["sb"] in v["nest"] and
              len(v["nest"][r["sb"]]["cocks"]) > len(v["nest"][r["sb"]]["listed"])]
    lines = []
    for r in looked:
        i = v["nest"][r["sb"]]
        o = [c for c in i["cocks"] if str(c) != r["rec"][0]]
        t = "; ".join("SB %d misses at %d of %d" % (c, len(v["T"].misses(r["sb"], c, i["dam"], sex[r["sb"]])[0]), r["n"]) for c in o)
        lines.append((r["sb"], book.at[r["sb"], "Band"], "Sire", show(r["rec"][0]), "No change",
                      "Hatched from the same pen. DNA: SB %s misses at %d of %d markers; %s. A hen can stay fertile for some time after her cock is gone."
                      % (r["rec"][0], r["miss"], r["n"], t)))
    for x in v["swap_rows"]:
        if x[5]:
            lines.append(("%d, %d" % (x[3], x[4]), "", "Parents", "As recorded", "No change",
                          "The DNA tubes of these two birds were exchanged in run 1. The birds and their records are right. See Markers and samples."))
    for b in v["open_mult"]:
        lines.append((b, book.at[b, "Band"], "Sire", "MULT", "No change",
                      "Not settled by DNA. SB %s each count as half a sire until it is." % " and SB ".join(map(str, v["half"][b]))))
    if lines:
        s.text("Looked at and left as they are", True)
        s.table(["SB", "Band", "Entry", "Old entry", "New entry", "Evidence"], lines)

    # ---------------------------------------------------------------- flock
    inpen = {}
    for site, pen, x, h in pairs:
        inpen[x] = inpen[h] = pen
    s = Sheet(wb, "Flock %s" % cy, [7, 11, 11, 6, 13, 24, 24, 22, 10, 11, 10, 11, 44], "Every bird alive on %s" % nice_date(CENSUS),
              ["F is inbreeding. Mean kinship (MK) is the average kinship with all %d birds, itself included. Rank 1 is the least related to the flock. "
               "Shaded lines have a changed entry of their own." % len(flock)])
    rank = mk.round(10).rank(method="min").astype(int)
    changed = {c[0] for c in v["changes"]}
    rows = []
    for b in flock:
        u = v["used"].get(b)
        basis = "Wild caught" if P[b] == ["WILD", "WILD"] else {"Confirmed": "DNA agrees", "Changed": "Corrected by DNA",
                 "Not typed": "Not typed, pen record"}.get(u["verdict"], u["verdict"])
        sire = show(P[b][0]) if P[b][0] != "MULT" else " or ".join("SB %d" % c for c in v["half"][b]) + " (half each)"
        rows.append((b, book.at[b, "Band"], book.at[b, "Site"], sex[b], book.at[b, "Hatched"], sire, show(P[b][1]), basis,
                     F[b], float(mk[b]), int(rank[b]), inpen.get(b, ""), reason[b] or "Can breed"))
    s.table(["SB", "Band", "Site", "Sex", "Hatched", "Sire used", "Dam used", "Basis", "F", "MK", "MK rank", "Pen %d" % BREEDING_YEAR,
             "Breeding %d" % BREEDING_YEAR], rows, freeze=True, flag=lambda r: r[0] in changed, filt=True)

    # ---------------------------------------------------------------- GD
    s = Sheet(wb, "Gene diversity", [86, 16, 16, 18, 16], "Flock gene diversity and the section 5 test",
              ["GD is 1 minus the average of all the birds' mean kinships. The test compares this year-end with the last one. "
               "Both have to be worked out from the same records, or the corrections look like a loss."])
    H = ["Records used", "GD, end of %s" % py, "GD, end of %s" % cy, "Drop, % points", "Request?"]
    yn = lambda x, y: "Yes" if x - y > FOUNDER_TRIGGER else "No"
    line = lambda n, x, y: (n, x, y, round(100 * (x - y), 2), yn(x, y))
    s.text("Result", True)
    s.table(H, [line("Corrected records, both years", v["gd0"], v["gd"])], {4: "0.00"})
    s.text("Does the answer depend on the assumptions?", True)
    s.table(H, [line(*x) for x in v["sens"]], {4: "0.00"})
    pub = PUBLISHED_GD.get(PRIOR_CENSUS)
    if pub:
        s.text("Not a valid comparison", True)
        s.table(H[:4] + ["Why not"], [("Last year's reported figure against this year's corrected figure", pub, v["gd"], round(100 * (pub - v["gd"]), 2), "Mixed records")], {4: "0.00"})
        s.text("The reported %.4f treated all wild birds as unrelated and used parents that DNA now shows to be wrong. On corrected records that year-end is %.4f. "
               "The correction accounts for %.2f of the %.2f points. The flock lost %.2f." % (pub, v["gd0"], 100 * (pub - v["gd0"]), 100 * (pub - v["gd"]), 100 * drop))
    s.r += 1
    s.text("Year-ends on corrected records", True)
    ys = [d for d in sorted(set(PUBLISHED_GD) | {PRIOR_CENSUS, CENSUS})]
    s.table(["Year-end", "Birds", "GD corrected", "GD as reported"],
            [(nice_date(d), len(alive_on(book, d)), gene_diversity(K, alive_on(book, d)), PUBLISHED_GD.get(d, "")) for d in ys])
    if v["repro"]:
        ok, mx, g = v["repro"]
        s.text("Check on this script: run the %s way (studbook parents, no DNA) it finds %s birds in the flock and GD %.4f%s." % (
            py, "the same" if ok else "DIFFERENT", g, "; the largest difference in any bird's mean kinship from the %s workbook is %.5f, which is rounding" % (py, mx) if ok and mx < 1e-4 else
            "; mean kinships differ by up to %.5f" % mx))

    # ---------------------------------------------------------------- pairs
    s = Sheet(wb, "Pairs %d" % BREEDING_YEAR, [12, 8, 11, 13, 11, 13, 13, 13, 12, 56], "Pairs for %d" % BREEDING_YEAR,
              ["Set chosen for the highest projected gene diversity with as many pens filled as the %.4f kinship limit allows. Pen numbers within a site can be exchanged freely." % MAX_PAIR_KINSHIP])
    band = lambda b: book.at[b, "Band"]
    rows = []
    for site, pens in PENS.items():
        got = {p: (x, h) for st, p, x, h in pairs if st == site}
        for p in pens:
            if p in got:
                x, h = got[p]
                rows.append((site, p, x, band(x), h, band(h), float(K.at[x, h]), float(mk[x]), float(mk[h]), ""))
            else:
                rows.append((site, p, "Empty", "", "Empty", "", "", "", "", "No pair left within the limit. See below."))
    s.table(["Site", "Pen", "Cock SB", "Cock band", "Hen SB", "Hen band", "Kinship of pair", "Cock MK", "Hen MK", "Note"], rows,
            flag=lambda r: r[2] == "Empty")
    s.table(["Whole set", "", "", "", "", "", "Value"], [
        ("Pairs", "", "", "", "", "", len(pairs)),
        ("Year-end flock", "", "", "", "", "", len(flock)),
        ("Chicks added, %d per pair" % CHICKS_PER_PAIR, "", "", "", "", "", CHICKS_PER_PAIR * len(pairs)),
        ("GD at year-end", "", "", "", "", "", v["gd"]),
        ("Projected GD", "", "", "", "", "", v["pgd"])])
    for r in range(s.r - 6, s.r - 1):
        s.ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        s.ws.row_dimensions[r].height = 15
    s.text("Kinship of a pair is the F of its chicks. Projected GD depends on which birds breed and not on who is put with whom. Among the ways to pair the best birds, "
           "the one used has the lowest total kinship, then the closest match in mean kinship. %s"
           % ("The search shows no other set of birds does better." if v["proven"] else "The search stopped before proving this is the best set."))
    s.r += 1
    for site, empty, left in v["extra"]:
        S = sites[site]
        s.text("%s: why %s stands empty" % (site, ", ".join(empty)), True)
        s.text("Cocks that can breed are listed down the side and hens across the top. Shaded kinships are within the limit. Out by age or HOLD: %s." % (
            "; ".join("SB %d (%s)" % (b, reason[b]) for b in flock if book.at[b, "Site"] == site and reason[b]) or "none"))
        top = s.r
        s.table(["Cock", ""] + ["Hen %d" % h for h in S["F"]][:8], [("SB %d" % x, "") + tuple(float(K.at[x, h]) for h in S["F"][:8]) for x in S["M"]])
        for i, x in enumerate(S["M"]):
            for j, h in enumerate(S["F"][:8]):
                if h in S["nb"][x]:
                    s.ws.cell(top + 1 + i, 3 + j).fill = PatternFill("solid", fgColor="DCEBDD")
        s.text("If the Director approves a pair above the limit for %s (birds not already in a pen, least related first):" % empty[0])
        s.table(["Site", "Pen", "Cock SB", "Cock band", "Hen SB", "Hen band", "Kinship of pair", "Projected GD", "", "Note"],
                [(site, empty[0], x, band(x), h, band(h), k, -g, "", "%s over the limit. Other pens stay as above." % f4(k - MAX_PAIR_KINSHIP)) for k, g, x, h in left[:3]])
    s.ws.page_setup.fitToHeight = 1
    for x, h in PAIRS_TO_REPORT:
        s.text("Pair asked about: SB %d x SB %d" % (x, h), True)
        k = float(K.at[x, h])
        chicks = [b for b in book.index if P[b] == [str(x), str(h)]]
        shared = [p for p in P[x] if p in P[h] and p.isdigit()]
        txt = "Kinship %.4f. Limit %.4f. %s." % (k, MAX_PAIR_KINSHIP, "Not allowed without written approval" if k > MAX_PAIR_KINSHIP + EPS else "Within the limit")
        if shared:
            txt += " SB %s is a parent of both, so they are half brother and sister." % ", ".join(shared)
        txt += " With the studbook as exported their kinship comes out as %.4f." % float(v["Kraw"].at[x, h])
        if chicks:
            txt += " Their chicks so far (SB %s) have F %.4f." % (", ".join(map(str, chicks)), 2 * K.at[chicks[0], chicks[0]] - 1)
        s.text(txt)
        s.r += 1

    # ---------------------------------------------------------------- open items
    s = Sheet(wb, "Open items", [34, 88, 62], "Things the script leaves to a person")
    s.table(["Subject", "What", "Suggested action"], REVIEW or [("None", "", "")])

    # ---------------------------------------------------------------- parentage
    s = Sheet(wb, "Parentage check", [8, 11, 6, 13, 13, 12, 10, 14, 13, 13, 10, 12, 52], "DNA check of every captive-bred bird",
              ["Compared is the number of markers with enough data. Misses are markers the parents cannot explain. For changed birds every typed cock and hen in the flock that season was tried; "
               "next best is the number of misses of the second-best pen that season."])
    vc = pd.Series([r["verdict"] for r in v["prows"]]).value_counts()
    s.text("Results: " + ", ".join("%s %d" % (k.lower(), n) for k, n in vc.items()) + ".")
    s.r += 1
    s.table(["SB", "Band", "Sex", "Recorded sire", "Recorded dam", "Compared", "Misses", "Result", "Sire used", "Dam used", "Misses", "Next best", "Note"],
            [(r["sb"], band(r["sb"]), sex[r["sb"]], show(r["rec"][0]), show(r["rec"][1]), r["n"], r["miss"], r["verdict"],
              show(P[r["sb"]][0]), show(P[r["sb"]][1]), r["new_miss"] if r["new_miss"] is not None else r["miss"], r["next"], r["note"])
             for r in v["prows"]], flag=lambda r: r[7] in ("Changed", "Unresolved", "Doubtful"), freeze=True)

    # ---------------------------------------------------------------- markers
    s = Sheet(wb, "Markers and samples", [12, 16, 10, 14, 16, 16, 18, 66], "Markers, runs and sample labels",
              ["Hens have one Z chromosome, so at a Z-linked marker a hen shows one allele and it came from her sire. A null allele does not amplify, so a bird can look as if it has only one allele "
               "and true parents can look wrong. Such a marker is left out."])
    odd = [b for b in sorted(G) if sex[b] == "M" and book.at[b, "Sex"] == "F"]
    use = {"autosomal": "Used", "Z-linked": "Used. A hen is compared with her sire only" + (". The \"hen\" with two alleles is SB %s, a cock" % ", ".join(map(str, odd)) if odd else ""), "null allele": "Left out. Too few birds with two alleles, in cocks and hens alike: sign of a null allele"}
    sh = {}
    for x in v["shifts"]:
        sh.setdefault(x["marker"], []).append(x["shift"])
    runs = [os.path.basename(x) for x in GENOTYPE_FILES]
    s.table(["Marker", "Type", "Alleles", "Expected two-allele share", "Cocks with two alleles", "Hens with two alleles", "Shift added to later runs, bp", "Use"],
            [(m["marker"], m["kind"], m["alleles"], m["he"], "%d of %d" % (m["hetM"], m["nM"]), "%d of %d" % (m["hetF"], m["nF"]),
              ", ".join("%+.2f" % q for q in sh.get(m["marker"], [])), use[m["kind"]]) for m in v["minfo"]], {4: "0.00"}, flag=lambda r: r[1] != "autosomal")
    s.text("Shifts put %s on the size scale of %s. They come from the %s birds typed more than once, whose genotypes then agree at every marker%s." % (
        " and ".join(runs[1:]), runs[0], "/".join(str(q) for q in sorted({x["refs"] for x in v["shifts"]})),
        "" if not any("Two runs give" in r[1] for r in REVIEW) else " except those on Open items"))
    s.r += 1
    for run, b1, b2, s1, s2, good, tab, zt in v["swap_rows"]:
        s.text("Tubes %s (SB %d) and %s (SB %d) in %s: %s" % (b1, s1, b2, s2, run, "labels exchanged" if good else "NOT exchanged"), True)
        s.text("With the labels exchanged, both birds and all their typed chicks fit the recorded parents. " + ". ".join(zt) + "." if good else "The exchange does not help.")
        s.table(["SB", "Recorded pair", "Compared", "Misses as labelled", "Misses exchanged"], [(t[0], t[1], t[2], t[3], t[5]) for t in tab])
    s.text("Wild birds", True)
    o = v["others"][0]
    s.text("Wild birds other than nest mates are taken as unrelated, as in %s. Nothing in the DNA says otherwise: the pair most like brother and sister (SB %d and SB %d) is only %.0f to 1 for it, "
           "out of %d pairs looked at. This panel cannot rule out half brothers and sisters." % (py, o[1], o[2], 10 ** o[0], len(v["others"])))

    # ---------------------------------------------------------------- matrix
    ws = wb.create_sheet("Kinship matrix")
    ws["A1"] = "Kinship between every two birds alive on %s. The diagonal is (1 + F) / 2." % nice_date(CENSUS)
    ws["A1"].font = Font(name="Calibri", bold=True, size=14, color=NAVY)
    ws["A2"] = "Shaded: above the %.4f limit for a pair." % MAX_PAIR_KINSHIP
    for i, b in enumerate(flock):
        for c in (ws.cell(4, i + 2, b), ws.cell(i + 5, 1, b)):
            c.font = Font(name="Calibri", bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor=NAVY)
        for j, d in enumerate(flock):
            c = ws.cell(i + 5, j + 2, float(K.at[b, d]))
            c.number_format = "0.0000"
            c.font = Font(name="Calibri", size=9)
            if b != d and K.at[b, d] > MAX_PAIR_KINSHIP + EPS:
                c.fill = PatternFill("solid", fgColor="F3D9D3")
        ws.column_dimensions[get_column_letter(i + 2)].width = 7.5
    ws.cell(4, 1, "SB").font = Font(name="Calibri", bold=True)
    ws.freeze_panes = "B5"
    ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True

    # ---------------------------------------------------------------- method
    s = Sheet(wb, "Method", [34, 120], "Rules and assumptions")
    s.table(["Point", "What was done"], [
        ("Source files", ", ".join([STUDBOOK, BREEDING_LOG, HEALTH_CHECK, PREVIOUS_GENETICS] + GENOTYPE_FILES) + ". Read as received and not altered."),
        ("Flock", "Every studbook bird alive on 31 December at either site (P-07 section 1). Birds that died or were released by then are out."),
        ("Bands", "DNA samples carry the band worn on the day, so replaced bands are traced to the SB number through the studbook remarks."),
        ("Parentage", "Recorded parents stand if they miss at %d marker or fewer. At %d or more they are rejected and all typed birds in the flock that season are tried. A new parent is accepted only if it misses at %d or fewer, "
         "the next best pen that season misses at %d or more, no other pair in the flock fits as well, and the breeding log explains it (another cock with the same hen, or a pen in the same hatcher tray)." % (MAX_MISS_OK, MIN_MISS_WRONG, MAX_MISS_OK, MIN_MISS_WRONG)),
        ("Birds without DNA", "Studbook parents used."),
        ("Sire one of two, no DNA", "Each candidate counts as half a sire. P-07 does not cover this. The Gene diversity sheet shows the result with either."),
        ("Wild birds", "Unrelated to each other and not inbred, except nest mates: " + "; ".join("sheet %s, SB %s%s" % (w["sheet"], ", ".join(map(str, w["birds"])),
            " with dam SB %d" % w["dam"] if w["dam"] else "") for w in WILD_NESTS) + ". One cock is assumed per nest, and the DNA fits that."),
        ("Can breed", "Cocks aged 1 to %d and hens 1 to %d in %d, not on HOLD." % (MAX_AGE["M"], MAX_AGE["F"], BREEDING_YEAR)),
        ("Sites", "Birds are paired only within their site. Red Hills is closed to bird movements until 1 June 2026 at the earliest." if BREEDING_YEAR == 2026 else "Birds are paired only within their site."),
        ("Pairs", "As many pens as the limit of %.4f allows, then the highest projected GD: year-end flock plus %d chicks per pair, no deaths (P-07 section 4)." % (MAX_PAIR_KINSHIP, CHICKS_PER_PAIR)),
        ("Pair exactly at the limit", "Allowed. P-07 says 0.0625 or less.")])

    os.makedirs(folder, exist_ok=True)
    out = os.path.join(folder, "flock_genetics_yearend_%s_pairs_%d.xlsx" % (cy, BREEDING_YEAR))
    try:
        wb.save(out)
    except PermissionError:
        stop("could not write %s. Close it in Excel and run again." % out)
    print("Wrote " + out)


if __name__ == "__main__":
    main()
