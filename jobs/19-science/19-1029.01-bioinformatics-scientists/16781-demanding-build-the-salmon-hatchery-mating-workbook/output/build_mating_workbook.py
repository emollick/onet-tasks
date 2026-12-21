#!/usr/bin/env python3
"""
build_mating_workbook.py - spring Chinook mating plan and spawning-shed workbook

WHAT IT DOES
  1. Reads the broodstock log, past spawning records and the lab's files.
  2. Establishes each fish's origin from its own genotype and puts doubtful fish on hold.
  3. Works out the expected inbreeding (F) of every possible mating.
  4. Finds the mating plan with the most eggs that meets every Part C limit.
  5. Writes the Excel workbook (no macros) and prints a summary.

WHAT TO INSTALL (once)
  Python 3.10 or later, then:
      pip install numpy pandas scipy openpyxl xlsxwriter
  Optional: LibreOffice. If it is found, the workbook's formulas are already calculated
  when the file is first opened. Without it, open the file in Excel, click Enable Editing,
  and save it once.

HOW TO RUN
      python build_mating_workbook.py --inputs inputs --out TRH_2026_mating_workbook.xlsx
  It takes one to five minutes. Add --scenarios to also print the most eggs these fish could
  give at the permit limits, and what each fish on hold would add.
  During the season, to re-plan what is left around the lots already made:
      python build_mating_workbook.py --inputs inputs --out NEW.xlsx --made OLD.xlsx
  It keeps the lots and the "not used" fish typed into OLD.xlsx and plans only what is left.
  Do this between spawn days, never part way through one.

WHEN THE LAB SENDS RE-RUNS FOR FISH ON HOLD
  * New genotypes: save them as a csv laid out like the genotype file, put it in the inputs
    folder, and set RERUN_FILE to its name. Keep the ORIGINAL vial number in the Sample column,
    even if the DNA came from a new clip.
  * If the lab confirms two vials were simply switched: fill in VIAL_CORRECTIONS.
  Then run it again (with --made if spawning has started). Fish that pass come off hold.

WHAT TO CHANGE NEXT YEAR: section 1 below, top to bottom.
  * YEAR, FILES, SORT_SHEET, SORT_DATE_TEXT, SPAWN_DAYS, GOAL_EGGS, FECUNDITY, ADOPTED_NOR_RUN.
  * Set RERUN_FILE = None and VIAL_CORRECTIONS = {}. Then run once and read "FISH ON HOLD".
  * The parents file and spawning records must cover every brood year that returns at ages
    3, 4 and 5 (for 2027: 2022, 2023 and 2024). A year left out makes hatchery fish look wild.
  * Read every limit in section 1 against the permit. If it was modified, change it there.
  * The NOTES tab is written by notes() in section 5. Most of it updates itself; read it through.
  The script reads columns by the names in this year's files. If a name changes it stops
  and says which one is missing.
"""
import argparse, datetime as dt, itertools, os, pathlib, shutil, subprocess, sys, tempfile
from functools import lru_cache
import numpy as np
import pandas as pd
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix

# =====================================================================================
# 1. SETTINGS - everything that changes from year to year
# =====================================================================================
YEAR = 2026
FILES = dict(
    log="TRH_2026_broodstock_log.xlsx",
    records="TRH_spawning_records_2021-2023.xlsx",
    genotypes="TR26_broodstock_genotypes.csv",
    parents="TR_parents_BY2021-2023_genotypes.csv",
    manifest="Ots299_panel_manifest.csv",
    baseline="Ots299_baseline_allele_freqs.csv",
)
SORT_SHEET = "Sort 17-Aug"           # the maturity-sort tab in the log
SORT_DATE_TEXT = "17 August"
SPAWN_DAYS = [(dt.date(2026, 8, 25), "S. Sorensen"), (dt.date(2026, 9, 1), "S. Sorensen"),
              (dt.date(2026, 9, 8), "B. Day"), (dt.date(2026, 9, 15), "S. Sorensen")]
GOAL_EGGS = 175_000
FECUNDITY = (11.2, -4330)            # eggs = slope x fork length mm + intercept (AOP 4.3)
ADOPTED_NOR_RUN = 612                # Joint Fishery Committee, 31 July 2026 (AOP 4.2)

# Lab corrections. Leave both empty until the lab has confirmed something in writing.
RERUN_FILE = None                    # e.g. "TR26_reruns.csv"; its rows replace the originals
VIAL_CORRECTIONS = {}                # vial : disc tag it really belongs to, e.g. {"TR26-094": 325, "TR26-095": 310}

# Permit 27418 Part C
PNOB_TABLE = [(250, 499, 0.40), (500, 899, 0.55), (900, 10**9, 0.75)]   # C.3
MAX_LOTS_PER_MALE = 2                # C.4(b)
F_LIMIT = 0.0625                     # C.4(c): not allowed at this value or higher
JACK_LIMIT = 0.10                    # C.5

# Planning choices (ours, not the permit's)
PNOB_MARGIN = 0.010                  # plan this far above C.3, so a small slip is not a breach
JACK_MARGIN = 0.010                  # plan this far under C.5
DROP_FIRST = 3                       # HOR females late in the season, on HOR males only, kept as the ones to drop if pNOB slips
DROP_FIRST_FROM_DAY = 3
MAX_FEMALES_PER_BACKUP = 4           # females on one day that may share a named backup
MAX_DAYS_PER_BACKUP = 2              # days one spare male may be named as backup (once used he is gone)
QUALITY_GAP = 0.10                   # how close to best the second solve must get; smaller is slower
EGG_TOLERANCE = 300                  # eggs given up to get lower F and safer timing

# Genotype rules
HOME, OTHERS = "Tolmick_R_spring", {"Kessling_Hatchery_spring": "Kessling Hatchery spring Chinook",
                                    "Lower_Mainstem_summer": "Lower Mainstem summer Chinook"}
MIN_PCT_GT = 90.0                    # below this the genotype is not used
MAX_IFI, MAX_HET = 5.0, 0.60         # above either one the sample is mixed DNA
DUP_MISMATCH = 0.02                  # two vials closer than this are the same fish
TRIO_LOD, TRIO_MISMATCH, TRIO_GAP = 20.0, 3, 10.0   # parent pair: evidence, misfits, lead over next pair
SINGLE_LOD, SINGLE_MISMATCH = 8.0, 1                # one parent, when the other was never genotyped
FULLSIB_LOD = 5.0
ASSIGN_MARGIN = 2.0                  # log10 units between collections needed to call one
ERR = 0.003                          # genotyping error rate used in the likelihoods
LOG_ROWS, OUT_ROWS = 100, 40
MANAGER = "Sandra Novak"             # who the crew asks about a fish that is not on the plan
RETURN_BY = "22 September"           # C.6: natural-origin fish go back above the weir before this date

# =====================================================================================
# 2. READ THE FILES
# =====================================================================================
def need(df, cols, what):
    miss = [c for c in cols if c not in df.columns]
    if miss: sys.exit(f"STOP: {what} has no column(s) {miss}. Columns found: {list(df.columns)}")
    return df

def read_table(path, sheet, first_col):
    """Read a sheet whose header row starts with first_col, wherever that row is."""
    raw = pd.read_excel(path, sheet_name=sheet, header=None)
    hit = [r for r in range(min(15, len(raw))) if str(raw.iat[r, 0]).strip() == first_col]
    if not hit: sys.exit(f"STOP: sheet '{sheet}' in {os.path.basename(path)} has no header row starting '{first_col}'")
    d = raw.iloc[hit[0] + 1:].copy(); d.columns = [str(c).strip() for c in raw.iloc[hit[0]]]
    return d.dropna(how="all").reset_index(drop=True)

def load(inputs):
    p = {k: os.path.join(inputs, v) for k, v in FILES.items()}
    for v in p.values():
        if not os.path.exists(v): sys.exit(f"STOP: file not found: {v}")
    D = {}
    D["intake"] = need(read_table(p["log"], "Intake", "Date trapped"), ["Fin clip vial", "Disc tag", "PIT tag",
                       "Sex (trap)", "Adipose", "Origin (trap call)", "Fork length mm", "Scale age", "Pond", "Remarks"], "Intake")
    D["sort"] = need(read_table(p["log"], SORT_SHEET, "Disc tag"), ["PIT tag", "Sex (ultrasound)", "Pond",
                     "Female: projected spawn day", "Male: milt from", "Remarks"], SORT_SHEET)
    D["morts"] = need(read_table(p["log"], "Morts", "Date"), ["Disc tag", "Cause"], "Morts")
    for k in ("intake", "sort", "morts"): D[k]["Disc tag"] = D[k]["Disc tag"].astype(int)
    D["adults"] = need(read_table(p["records"], "Adults", "Fish ID"), ["Its dam", "Its sire", "Origin (PBT)"], "Adults")
    tabs = [s for s in pd.ExcelFile(p["records"]).sheet_names if s.startswith("Crosses")]
    D["crosses"] = pd.concat([need(read_table(p["records"], s, "Cross"), ["Female", "Male, lot A", "Male, lot B"], s)
                              for s in tabs], ignore_index=True)
    cryo = read_table(p["records"], "Cryo", "Straw lot") if "Cryo" in pd.ExcelFile(p["records"]).sheet_names else None
    D["straws"] = {} if cryo is None else dict(zip(cryo["Straw lot"], cryo["Source male"]))
    D["g"] = pd.read_csv(p["genotypes"], dtype=str).set_index("Sample")
    D["par"] = pd.read_csv(p["parents"], dtype=str).set_index("Sample")
    if RERUN_FILE:
        rr = pd.read_csv(os.path.join(inputs, RERUN_FILE), dtype=str).set_index("Sample")
        D["g"].loc[rr.index] = rr[D["g"].columns]
    D["man"] = need(pd.read_csv(p["manifest"]), ["Locus", "Allele1", "Allele2", "Marker_class"], "manifest").set_index("Locus")
    D["base"] = need(pd.read_csv(p["baseline"]), ["Locus", "Allele", HOME, *OTHERS], "baseline").set_index("Locus")
    return D

# =====================================================================================
# 3. GENETICS
# =====================================================================================
class Genetics:
    """Origin of every fish, and expected F of every pairing."""
    def __init__(s, D):
        s.D, man, base = D, D["man"], D["base"]
        s.loci = [l for l in man.index if man.Marker_class[l] == "Neutral"]
        s.sexloc = [l for l in man.index if man.Marker_class[l] == "Sex"][0]
        if any(base.Allele[l] != man.Allele1[l] for l in s.loci): sys.exit("STOP: baseline allele is not Allele1 in the manifest")
        s.G, s.P = s.dosage(D["g"]), s.dosage(D["par"])
        s.freq = {c: base.loc[s.loci, c].astype(float).clip(.005, .995).values for c in (HOME, *OTHERS)}
        s.f = s.freq[HOME].clip(.01, .99)
        it = D["intake"].set_index("Disc tag"); s.it = it
        s.vial_of = {t: v for t, v in it["Fin clip vial"].items()}
        for v, t in VIAL_CORRECTIONS.items(): s.vial_of[t] = v
        s.usex = dict(zip(D["sort"]["Disc tag"], D["sort"]["Sex (ultrasound)"]))
        s.origins(); s.pedigree()

    def dosage(s, d):
        o = np.full((len(d), len(s.loci)), np.nan)
        for j, l in enumerate(s.loci):
            a, c = s.D["man"].Allele1[l], s.D["man"].Allele2[l]
            o[:, j] = d[l].map({a + a: 2, a + c: 1, c + a: 1, c + c: 0}).astype(float)
        return pd.DataFrame(o, index=d.index, columns=s.loci)

    # ---- likelihoods (log10) ----
    def trio(s, o, d, m):
        """Offspring o given dam d and sire m, against an unrelated fish. None = parent not genotyped."""
        f = s.f; n = np.full(len(f), np.nan)
        d, m = (n if d is None else d), (n if m is None else m)
        a, b = np.where(np.isnan(d), f, d / 2), np.where(np.isnan(m), f, m / 2)
        pr = np.where(o == 2, a * b, np.where(o == 1, a * (1 - b) + b * (1 - a), (1 - a) * (1 - b)))
        hw = np.where(o == 2, f**2, np.where(o == 1, 2 * f * (1 - f), (1 - f)**2))
        ok = ~np.isnan(o); lod = np.log10(((1 - 2 * ERR) * pr + 2 * ERR * hw) / hw)[ok].sum()
        with np.errstate(invalid="ignore"):
            lo = (d == 2).astype(int) + (m == 2); hi = np.where(np.isnan(d), 1, d >= 1).astype(int) + np.where(np.isnan(m), 1, m >= 1)
            return lod, int((((o < lo) | (o > hi)) & ok).sum())

    def pair(s, x, y):
        """Kinship estimate (= expected F of progeny) and full-sib LOD for two genotypes."""
        k = ~np.isnan(x) & ~np.isnan(y); x, y, p = x[k].astype(int), y[k].astype(int), s.f[k]; q = 1 - p
        phi = ((x - 2 * p) * (y - 2 * p)).sum() / (4 * p * q).sum()
        hw = np.array([q**2, 2 * p * q, p**2]); j = np.arange(len(x)); p0 = hw[x, j] * hw[y, j]
        t = np.zeros((3, 3, len(x)))
        t[0, 0], t[0, 1], t[1, 0], t[1, 1], t[1, 2], t[2, 1], t[2, 2] = q**3, q*q*p, q*q*p, p*q, p*p*q, p*p*q, p**3
        p1, p2 = t[x, y, j], np.where(x == y, hw[x, j], 0); e = 2 * ERR
        r = lambda k0, k1, k2: np.log10((1 - e) * (k0 * p0 + k1 * p1 + k2 * p2) / p0 + e).sum()
        return phi, r(.25, .5, .25)

    def assign(s, o):
        """log10 likelihood: home collection minus the best other; and which other."""
        L = {c: np.where(o == 2, 2 * np.log10(f), np.where(o == 1, np.log10(2 * f * (1 - f)), np.where(o == 0, 2 * np.log10(1 - f), 0))).sum()
             for c, f in s.freq.items()}
        b = max(OTHERS, key=L.get); return L[HOME] - L[b], b

    # ---- origin ----
    def origins(s):
        g, it, live = s.D["g"], s.it, s.usex
        morts = set(s.D["morts"]["Disc tag"]); s.tags = list(it.index); s.o = {}
        s.retag, hold = {}, {}
        X = {t: s.G.loc[s.vial_of[t]].values for t in s.tags}; s.X = X
        num = lambda v, c: float(g.at[v, c])
        dna = {t: {"XX": "F", "XY": "M"}.get(g.at[s.vial_of[t], s.sexloc]) for t in s.tags}; s.dnasex = dna
        for t in s.tags:
            v = s.vial_of[t]; het = np.nanmean(X[t] == 1) / np.mean(~np.isnan(X[t]))
            if num(v, "IFI") > MAX_IFI or het > MAX_HET:
                hold[t] = f"Vial {v} holds DNA from more than one fish ({het:.0%} of markers show two alleles; normal is about 43%)"
            elif num(v, "Pct_GT") < MIN_PCT_GT:
                hold[t] = f"Vial {v} gave too little DNA: only {num(v,'Pct_GT'):.0f}% of markers read"
        for a, b in itertools.combinations(s.tags, 2):              # same genotype in two vials
            if a in hold or b in hold: continue
            k = ~np.isnan(X[a]) & ~np.isnan(X[b])
            if (X[a] != X[b])[k].mean() > DUP_MISMATCH: continue
            gone = [t for t in (a, b) if t not in live and t not in morts]
            if len(gone) == 1: s.retag[gone[0]] = b if gone[0] == a else a; continue
            bad = [t for t in (a, b) if live.get(t, it["Sex (trap)"][t]) != dna[t]]
            for t in (bad if len(bad) == 1 else (a, b)):
                u = b if t == a else a
                hold[t] = f"Vial {s.vial_of[t]} holds the DNA of fish {u}, not this fish"
        for t in live:
            if t not in hold and dna[t] != live[t]:
                hold[t] = f"DNA in vial {s.vial_of[t]} is from a {'female' if dna[t]=='F' else 'male'}; this fish is not"
        odd = [t for t in live if hold.get(t, "").startswith("DNA in vial")]     # two vials switched?
        for a, b in itertools.combinations(odd, 2):
            if abs(int(s.vial_of[a][-3:]) - int(s.vial_of[b][-3:])) == 1 and dna[a] == live[b] and dna[b] == live[a]:
                for t, u in ((a, b), (b, a)):
                    hold[t] = (f"Vials {min(s.vial_of[a], s.vial_of[b])} and {max(s.vial_of[a], s.vial_of[b])} look switched: the DNA filed under this "
                               f"{'female' if live[t]=='F' else 'male'} is from a {'female' if dna[t]=='F' else 'male'}")
        s.hold = hold
        # recorded crosses, straws traced to the male they came from
        lots = []
        for _, r in s.D["crosses"].iterrows():
            for c in ("Male, lot A", "Male, lot B"): lots.append((r["Female"], s.D["straws"].get(r[c], r[c]), str(r["Cross"])))
        have = set(s.P.index); s.ungeno = {x for a, b, _ in lots for x in (a, b) if x not in have}
        none_typed = [(a, b) for a, b, _ in lots if a not in have and b not in have]
        s.parents, s.how, orphans = {}, {}, []
        for t in s.tags:
            if t in hold: continue
            o = X[t]; full = []; single = []
            for d, m, _ in lots:
                D_, M_ = (s.P.loc[d].values if d in have else None), (s.P.loc[m].values if m in have else None)
                if D_ is None and M_ is None: continue
                l, mm = s.trio(o, D_, M_)
                (full if D_ is not None and M_ is not None else single).append((l, mm, d, m))
            full.sort(key=lambda z: -z[0]); single.sort(key=lambda z: -z[0]); l, mm, d, m = full[0]
            nxt = next((z[0] for z in full[1:] if (z[2], z[3]) != (d, m)), -99)
            if l >= TRIO_LOD and mm <= TRIO_MISMATCH and l - nxt >= TRIO_GAP:
                s.parents[t] = (d, m); s.how[t] = f"both parents matched (LOD {l:.0f}, {mm} of {int((~np.isnan(o)).sum())} markers misfit)"
            elif single and single[0][0] >= SINGLE_LOD and single[0][1] <= SINGLE_MISMATCH:
                l, mm, d, m = single[0]; s.parents[t] = (d, m)
                s.how[t] = f"one parent matched (LOD {l:.0f}); the other, {d if d not in have else m}, was never genotyped"
            else: orphans.append(t)
        home = {t: s.assign(X[t]) for t in s.tags if t not in hold}; s.home = home
        clip = [t for t in orphans if it.Adipose[t] == "AD" and home[t][0] > ASSIGN_MARGIN]
        for t in clip:                                              # clipped, Tolmick, no parent on file
            sibs = [u for u in clip if u != t and s.pair(X[t], X[u])[1] > FULLSIB_LOD]
            if sibs and len(set(none_typed)) == 1:
                s.parents[t] = none_typed[0]
                s.how[t] = f"full sibling of {', '.join(map(str, sibs))} by DNA; {none_typed[0][0]} x {none_typed[0][1]} is the only recorded cross with neither parent genotyped"
        for t in s.tags:
            if t in hold: s.o[t] = ("HOLD", hold[t]); continue
            mg, other = home[t]
            if t in s.parents: s.o[t] = ("HOR", "Program fish. Parents " + " x ".join(s.parents[t]) + ": " + s.how[t])
            elif mg < -ASSIGN_MARGIN: s.o[t] = ("OTHER", f"{OTHERS[other]} (10^{-mg:.0f} times more likely than Tolmick); no parents in our records")
            elif mg <= ASSIGN_MARGIN or it.Adipose[t] == "AD":
                s.o[t] = ("HOLD", "DNA does not settle the origin"); hold[t] = s.o[t][1]
            else: s.o[t] = ("NOR", f"No parent among the program's {len(s.P)} genotyped broodstock; Tolmick by DNA (10^{mg:.0f} times more likely than the next collection); unclipped")

    # ---- relatedness ----
    def pedigree(s):
        ped = {r["Fish ID"]: ((r["Its dam"], r["Its sire"]) if isinstance(r["Its dam"], str) else (None, None)) for _, r in s.D["adults"].iterrows()}
        ped.update(s.parents); s.ped = ped
        @lru_cache(None)
        def gen(x): a, b = ped.get(x, (None, None)); return 0 if a is None else 1 + max(gen(a), gen(b))
        @lru_cache(None)
        def kin(x, y):
            if x is None or y is None: return 0.0
            if x == y: a, b = ped.get(x, (None, None)); return .5 * (1 + kin(a, b))
            if gen(x) < gen(y): x, y = y, x
            a, b = ped.get(x, (None, None)); return 0.0 if a is None else .5 * (kin(a, y) + kin(b, y))
        s.kin = kin

    def mating(s, a, b):
        """(F, rule, plain reason, soft flag) for female a x male b."""
        phi = max(0.0, s.pair(s.X[a], s.X[b])[0])
        if a in s.parents and b in s.parents:
            k = s.kin(a, b); pa, pb = s.parents[a], s.parents[b]
            gap = (set(pa) | set(pb)) & s.ungeno
            if k >= F_LIMIT or not gap or phi < F_LIMIT:
                if pa == pb: w = f"Brother and sister: both from {pa[0]} x {pa[1]}"
                elif pa[0] == pb[0]: w = f"Half brother and sister: same mother, {pa[0]}"
                elif pa[1] == pb[1]: w = f"Half brother and sister: same father, {pa[1]}"
                elif k >= F_LIMIT: w = "Cousins: they share grandparents"
                elif k > 0: w = "Distant cousins: allowed"
                else: w = "No shared grandparents on record"
                return k, "family records", w, (k < F_LIMIT <= phi)
            return phi, "DNA estimate", f"May be related by DNA, and {sorted(gap)[0]} was never genotyped to rule it out", False
        w = ("Brother and sister by DNA" if phi >= .177 else "Half brother and sister by DNA" if phi >= .0884 else
             "May be related by DNA" if phi >= F_LIMIT else "Not closely related by DNA")
        return phi, "DNA estimate", w, False

# =====================================================================================
# 4. THE PLAN
# =====================================================================================
class Fish: pass

def herd(gen):
    """One record per live fish on the sort sheet."""
    out, S = {}, gen.D["sort"].set_index("Disc tag"); days = [d for d, _ in SPAWN_DAYS]
    for t in S.index:
        r, i, f = S.loc[t], gen.it.loc[t], Fish()
        if r["PIT tag"] != i["PIT tag"]: sys.exit(f"STOP: disc {t} has PIT {r['PIT tag']} on the sort sheet but {i['PIT tag']} at intake")
        f.tag, f.pit, f.sex, f.pond, f.len = int(t), r["PIT tag"], r["Sex (ultrasound)"], r["Pond"], int(i["Fork length mm"])
        f.age = None if str(i["Scale age"]) == "R" else int(i["Scale age"])
        f.by = int("20" + gen.parents[t][0][:2]) if t in gen.parents else None
        f.agex = f.age if f.age else (YEAR - f.by if f.by else None)
        f.trap, f.trapsex, f.clip = i["Origin (trap call)"], i["Sex (trap)"], i["Adipose"]
        f.vial = gen.vial_of[t]; f.origin, f.why = gen.o[t]; f.jack = f.sex == "M" and f.agex == 3
        f.day = days.index(pd.Timestamp(r["Female: projected spawn day" if f.sex == "F" else "Male: milt from"]).date()) + 1
        f.eggs = int(round(FECUNDITY[0] * f.len + FECUNDITY[1])) if f.sex == "F" else 0
        f.ok = f.origin in ("NOR", "HOR"); f.nor = f.origin == "NOR"
        out[f.tag] = f
        if f.age and f.by and f.age != YEAR - f.by: print(f"  NOTE: {t} scale age {f.age} but parents spawned {f.by}")
    return out

def pnob_min():
    for lo, hi, v in PNOB_TABLE:
        if lo <= ADOPTED_NOR_RUN <= hi: return v
    sys.exit("STOP: run size below 250. C.3 is set case by case with the Service; put the agreed value in PNOB_TABLE.")

def optimise(H, K, pmin, jmax, made=(), out=(), floor=None, skip=(), objective="eggs", limit=600, drop=0, gap=1e-3):
    """Choose females, males and days. made = [(day, female, male)] already done. Returns dict or None.
    objective: 'eggs' = most eggs; 'quality' = lowest F etc. with at least `floor` eggs;
    'pnob' = most NOR credit above pmin with at least `floor` eggs."""
    lastday = max([d for d, _, _ in made], default=0); usedf = {f for _, f, _ in made}; usedm = {m for _, _, m in made}
    nd = len(SPAWN_DAYS); gone = set(out) | set(skip)
    start = lambda h: h.day
    F = [h for h in H.values() if h.sex == "F" and h.ok and h.tag not in gone | usedf and h.day > lastday]
    M = [h for h in H.values() if h.sex == "M" and h.ok and h.tag not in gone | usedm]
    T0 = sum(H[f].eggs / 2 for _, f, _ in made)
    N0 = sum(H[f].eggs / 4 * (H[f].nor + H[m].nor) for _, f, m in made); J0 = sum(H[f].eggs / 2 for _, f, m in made if H[m].jack)
    n = 0; X, Y, Z = {}, {}, {}
    for f in F:
        Y[f.tag] = n; n += 1
        for m in M:
            if start(m) <= f.day and K[f.tag, m.tag][0] < F_LIMIT: X[f.tag, m.tag] = n; n += 1
    for m in M:
        for d in range(max(start(m), lastday + 1), nd + 1): Z[m.tag, d] = n; n += 1
    R, C, V, lo, hi = [], [], [], [], []
    def add(c, l, h):
        for k, v in c.items(): R.append(len(lo)); C.append(k); V.append(v)
        lo.append(l); hi.append(h)
    for f in F:
        mates = [m for m in M if (f.tag, m.tag) in X]
        add({**{X[f.tag, m.tag]: 1 for m in mates}, Y[f.tag]: -2}, 0, 0)                          # two lots, two males
    for m in M:
        zs = {Z[m.tag, d]: 1 for d in range(1, nd + 1) if (m.tag, d) in Z}
        add(zs, 0, 1)                                                                              # one spawn day each
        for d in range(1, nd + 1):
            if (m.tag, d) not in Z: continue
            xs = {X[f.tag, m.tag]: 1 for f in F if f.day == d and (f.tag, m.tag) in X}
            add({**xs, Z[m.tag, d]: -MAX_LOTS_PER_MALE}, -9, 0)
            add({**{k: -1 for k in xs}, Z[m.tag, d]: 1}, -9, 0)
    c = {Y[f.tag]: f.eggs * ((.5 if f.nor else 0) - pmin) for f in F}
    for (a, b), k in X.items():
        if H[b].nor: c[k] = H[a].eggs / 4
    credit = dict(c)
    if drop:                                                                                       # keep some females we can drop
        W = {}
        for f in F:
            if f.nor or f.day < DROP_FIRST_FROM_DAY: continue
            W[f.tag] = n; n += 1; add({W[f.tag]: 1, Y[f.tag]: -1}, -1, 0)
            add({**{X[f.tag, m.tag]: 1 for m in M if m.nor and (f.tag, m.tag) in X}, W[f.tag]: 2}, 0, 2)
        add({k: 1 for k in W.values()}, min(drop, len(W)), np.inf)
    if objective != "pnob": add(c, pmin * T0 - N0, np.inf)                                         # C.3
    c = {Y[f.tag]: -jmax * f.eggs for f in F}
    for (a, b), k in X.items():
        if H[b].jack: c[k] = H[a].eggs / 2
    add(c, -np.inf, jmax * T0 - J0)                                                                # C.5
    eggs = {Y[f.tag]: f.eggs for f in F}
    if floor: add(eggs, floor - T0, np.inf)
    cost = np.zeros(n)
    if objective == "eggs":
        for k, v in eggs.items(): cost[k] = -v
    elif objective == "pnob":
        for k, v in credit.items(): cost[k] = -v
    else:
        for (a, b), k in X.items():
            cost[k] += 100 * K[a, b][0] + (5 if K[a, b][3] else 0)
            cost[k] += 0.3 * (H[a].day - start(H[b]))          # do not hold a ripe male longer than needed
            if H[b].nor and H[a].day == nd: cost[k] += 5       # no NOR male on the last day: a loss then could not be made good
        for (a, b), k in X.items():
            if H[b].jack: cost[k] -= 1                         # plan the jacks where C.5 allows; keep older males as spares
        for f in F:
            if not f.nor: cost[Y[f.tag]] += 1.0 * (nd - f.day)                 # keep HOR females late: they are the ones to drop
    if n == 0: return None
    A = coo_matrix((V, (R, C)), shape=(len(lo), n)).tocsr()
    r = milp(cost, constraints=LinearConstraint(A, lo, hi), bounds=Bounds(0, 1), integrality=np.ones(n),
             options=dict(time_limit=limit, mip_rel_gap=gap))
    if r.x is None: return None
    on = lambda D_: [k for k, v in D_.items() if r.x[v] > .5]
    plan = {}
    for a in on(Y):
        ms = sorted([b for x, b in on(X) if x == a], key=lambda b: (not H[b].nor, H[b].jack, K[a, b][0], b))
        plan[a] = dict(day=H[a].day, males=ms, backup=None)
    return dict(plan=plan, gap=r.mip_gap, **tally(H, plan, made))

def tally(H, plan, made=()):
    L = [(a, b) for a, p in plan.items() for b in p["males"]] + [(a, b) for _, a, b in made]
    T = sum(H[a].eggs / 2 for a, _ in L); N = sum(H[a].eggs / 4 * (H[a].nor + H[b].nor) for a, b in L)
    return dict(eggs=T, pnob=N / T if T else 0, jack=sum(H[a].eggs / 2 for a, b in L if H[b].jack) / T if T else 0,
                lots=len(L), females=len({a for a, _ in L}), males=len({b for _, b in L}))

def name_backups(H, K, plan, unusable=()):
    """Give every female a backup who is ready that day, unrelated, and not needed elsewhere."""
    lots = {}
    for a, p in plan.items():
        for m in p["males"]: lots.setdefault(m, []).append(p["day"])
    fem = list(plan); n = 0; B, W, over, rows = {}, {}, {}, []
    spare = [m for m, h in H.items() if h.sex == "M" and h.ok and not h.jack and m not in unusable and len(lots.get(m, [])) < 2]
    for a in fem:
        for m in spare:
            d = plan[a]["day"]
            if H[m].day <= d and m not in plan[a]["males"] and K[a, m][0] < F_LIMIT and not K[a, m][3] and (m not in lots or lots[m] == [d]):
                B[a, m] = n; n += 1
    for m in spare:
        for d in {plan[a]["day"] for a in fem}: W[m, d] = n; n += 1
        over[m] = n; n += 1
    ub = np.ones(n); cost = np.zeros(n)
    for (a, m), k in B.items(): cost[k] = 50 * K[a, m][0]
    for m, k in over.items(): cost[k] = 20; ub[k] = 9                                              # days beyond MAX_DAYS_PER_BACKUP
    A, lo, hi = [], [], []
    def add(c, l, h):
        r = np.zeros(n)
        for k, v in c.items(): r[k] = v
        A.append(r); lo.append(l); hi.append(h)
    for a in fem: add({k: 1 for (x, _), k in B.items() if x == a}, 1, 1)
    for (m, d), w in W.items():
        c = {k: 1 for (a, x), k in B.items() if x == m and plan[a]["day"] == d}
        add({**c, w: -(1 if m in lots else MAX_FEMALES_PER_BACKUP)}, -np.inf, 0)
    for m in spare: add({**{w: 1 for (x, _), w in W.items() if x == m}, over[m]: -1}, -np.inf, MAX_DAYS_PER_BACKUP)
    r = milp(cost, constraints=LinearConstraint(np.array(A), lo, hi), bounds=Bounds(0, ub), integrality=np.ones(n), options=dict(time_limit=60))
    if r.x is None: return False
    for (a, m), k in B.items():
        if r.x[k] > .5: plan[a]["backup"] = m
    return True

def season(H, K, made=(), out=(), limit=600):
    """The plan to file: most eggs inside the limits (with margins), then lowest F and safest timing."""
    skip = [h.tag for h in H.values() if not h.ok]; lo = pnob_min()
    for pm, jm, dr in ((PNOB_MARGIN, JACK_MARGIN, DROP_FIRST), (PNOB_MARGIN / 2, JACK_MARGIN / 2, 1), (0, 0, 0)):
        a = optimise(H, K, lo + pm, JACK_LIMIT - jm, made, out, skip=skip, drop=dr, limit=limit)
        if a is None: continue
        for give in (EGG_TOLERANCE, 1500, 4000):
            q = optimise(H, K, lo + pm, JACK_LIMIT - jm, made, out, floor=a["eggs"] - give, objective="quality", skip=skip, drop=dr, limit=limit, gap=QUALITY_GAP)
            if q: break
        if q is None: q = a
        if not name_backups(H, K, q["plan"], set(out) | {m for _, _, m in made}):
            print("  WARNING: not every female could be given a named backup. Read the PLAN tab.")
        return q
    sys.exit("STOP: no plan meets every limit with these fish. Check the holds, the run size and the lots already made.")

def ceiling(H, K, made=(), out=()):
    return optimise(H, K, pnob_min(), JACK_LIMIT, made, out, gap=1e-5)

def best_pnob_at_goal(H, K):
    """Highest pNOB possible if the egg goal is met, whatever the pNOB limit says."""
    p, best = 0.0, None
    for _ in range(6):
        r = optimise(H, K, p, JACK_LIMIT, floor=GOAL_EGGS, objective="pnob")
        if r is None: return None
        if best and r["pnob"] <= best["pnob"] + 1e-5: break
        best, p = r, r["pnob"]
    return best

def simulate(H, K, plan, n=3000, fail=1/12, drop=True, seed=1):
    """Play the season n times with about one male in twelve dry. Crew uses the named backup, then any
    spare; with drop=True it drops HOR females (drop order) whenever projected pNOB falls below C.3."""
    lo, res = pnob_min(), []; order = drop_order(H, plan)
    for i in range(n):
        rng = np.random.default_rng([seed, i]); dry = {m for m in H if H[m].sex == "M" and rng.random() < fail}
        L, done, dropped, killed, seen = [], set(), set(), set(), set()
        for d in range(1, len(SPAWN_DAYS) + 1):
            today = [f for f, p in plan.items() if p["day"] == d]
            seen |= {m for f in today for m in plan[f]["males"]} & dry
            while drop:
                rest = [(f, m) for f, p in plan.items() if f not in done | dropped for m in p["males"]]
                T = sum(H[f].eggs / 2 for f, _ in L + rest)
                N = sum(H[f].eggs / 4 * (H[f].nor + (H[m].nor and m not in seen)) for f, m in L + rest)
                nxt = [f for f in order if f not in done | dropped and plan[f]["day"] >= d]
                if N / T >= lo or not nxt: break
                dropped.add(nxt[0])
            go = sorted((f for f in today if f not in dropped), key=lambda f: not H[f].nor)
            use = {}
            for f in go:
                for m in plan[f]["males"]:
                    if m not in dry: use[m] = use.get(m, 0) + 1
            later = {m for f, p in plan.items() if p["day"] > d and f not in dropped for m in p["males"]}
            for f in go:
                ms = [m for m in plan[f]["males"] if m not in dry]
                while len(ms) < 2:
                    c = [m for m, h in H.items() if h.sex == "M" and h.ok and not h.jack and m not in seen | killed | later and m not in ms
                         and h.day <= d and use.get(m, 0) < MAX_LOTS_PER_MALE and K[f, m][0] < F_LIMIT]
                    if not c: break
                    m = min(c, key=lambda m: (m != plan[f]["backup"], not H[m].nor, K[f, m][0]))
                    if m in dry: seen.add(m); continue
                    ms.append(m); use[m] = use.get(m, 0) + 1
                L += [(f, m) for m in ms]; done.add(f)
            killed |= set(use)
        T = sum(H[f].eggs / 2 for f, _ in L); N = sum(H[f].eggs / 4 * (H[f].nor + H[m].nor) for f, m in L)
        res.append((T, N / T < lo, sum(H[f].eggs / 2 for f, m in L if H[m].jack) / T > JACK_LIMIT))
    r = np.array(res, float)
    return dict(mean=r[:, 0].mean(), p10=np.percentile(r[:, 0], 10), p90=np.percentile(r[:, 0], 90), miss_pnob=r[:, 1].mean(), miss_jack=r[:, 2].mean())

def drop_order(H, plan):
    """HOR females on the plan, first to drop first: those on HOR males only, latest day first."""
    return sorted((f for f in plan if not H[f].nor), key=lambda f: (sum(H[m].nor for m in plan[f]["males"]), -plan[f]["day"], H[f].eggs))

# =====================================================================================
# 5. THE WORKBOOK
# =====================================================================================
WORD = {"NOR": "Natural", "HOR": "Hatchery", "OTHER": "Other program", "HOLD": "Not settled"}
datetext = lambda d: f"{SPAWN_DAYS[d-1][0].day} {SPAWN_DAYS[d-1][0]:%B}"
word = lambda h: WORD[h.origin] + (", age 3" if h.jack else "")
listing = lambda x: ", ".join(map(str, x[:-1])) + " and " + str(x[-1]) if len(x) > 1 else str(x[0]) if x else "none"

def plain_fish(gen, H, plan, t_):
    """For each live fish: (in plan?, reason or role, what happens to it if not spawned)."""
    out = {}; T, N, J = t_["eggs"], t_["pnob"] * t_["eggs"], t_["jack"]
    males, back = {}, {}
    for a, p in plan.items():
        for m in p["males"]: males.setdefault(m, []).append(a)
        if p["backup"]: back.setdefault(p["backup"], []).append(a)
    spare_nor = [m for m, h in H.items() if h.sex == "M" and h.nor and h.ok and m not in males]
    for t, h in H.items():
        after = {"NOR": f"Return alive above the weir before {RETURN_BY}", "HOR": "May go under the Surplus Agreement",
                 "OTHER": "Remove. Do not release in the Tolmick basin",
                 "HOLD": f"Keep until the lab settles it. If natural and not spawned, return before {RETURN_BY}"}[h.origin]
        if t in plan: r = ("Yes", f"Day {plan[t]['day']}, {datetext(plan[t]['day'])}, with {listing(plan[t]['males'])}")
        elif t in males: r = ("Yes", f"Day {plan[males[t][0]]['day']}, {datetext(plan[males[t][0]]['day'])}, on {listing(males[t])}")
        elif h.origin == "HOLD": r = ("No: on hold", h.why + ". No usable DNA of its own, so C.2 bars it until a re-run is back")
        elif h.origin == "OTHER": r = ("No: never", f"Not a Tolmick fish. {h.why}")
        elif t in back:
            r = ("Backup only", "Every lot has a male. Backup for " + "; ".join(f"{listing([a for a in back[t] if plan[a]['day']==d])} on {datetext(d)}" for d in sorted({plan[a]['day'] for a in back[t]})))
        elif h.sex == "F" and h.nor: r = ("No", "The plan could not give her two males inside every limit")
        elif h.sex == "F":
            x = "" if spare_nor else "No natural-origin male is left for her. "
            r = ("No", f"{x}On two hatchery males she would take season pNOB to {N/(T+h.eggs):.4f}; the limit is {pnob_min():.2f}")
        elif h.jack: r = ("No", f"Age 3. Age-3 males already take {J:.1%} of the eggs; the limit is {JACK_LIMIT:.0%}")
        else: r = ("No", "Every lot has a male. Spare: LOOKUP will offer him")
        out[t] = (*r, after)
    return out

def notes(gen, H, plan, t_, made):
    """Text of the NOTES tab: how to use it, then every assumption."""
    it = gen.it; live = list(H); un = sorted(t for t in live if H[t].origin == "HOR" and H[t].clip == "UM")
    hold = sorted(gen.hold[t] and t for t in gen.hold if t in H); oth = sorted(t for t in live if H[t].origin == "OTHER")
    sib = sorted(t for t in live if t in gen.how and "sibling" in gen.how[t]); one = sorted(t for t in live if t in gen.how and gen.how[t].startswith("one parent"))
    noage = sorted(t for t in live if H[t].sex == "M" and H[t].nor and H[t].age is None)
    jl = [h.len for h in H.values() if h.jack]
    ys = sorted({"20" + str(x)[:2] for x in gen.P.index}); yrs = f"{ys[0]} to {ys[-1]}"
    use = ["LOOKUP: type the female's disc tag and the spawn day (1 to 4) in the yellow boxes. Males who can go on her are at the top, best first. The rest are below in tag order, each with the reason.",
           "LOG: enter each lot BEFORE the milt goes on the eggs: day, female, male. One line for each lot, so two lines for each female. If it says STOP, do not make that lot.",
           "LOG, 'Fish not used': type the tag of any male who is dry, watery or dead, and any female who dies or is left out. LOOKUP, PLAN and the season figures all adjust.",
           "If projected pNOB falls below the limit, the LOG says which hatchery females to leave out, and in what order.",
           "Only yellow boxes can be typed in. There are no macros and no password. Save the file after every female."]
    asm = [f"C.2. A fish is planned only if its own DNA settles its origin. {listing(hold)} do not pass, so they are not in the plan and LOOKUP will refuse them." if hold else "C.2. Every live fish has usable DNA of its own.",
           f"Natural-origin means: unclipped, Tolmick by DNA, and no parent among the {len(gen.P)} genotyped broodstock spawned here in {yrs}. It is a finding of no match, not direct proof of wild parents.",
           f"The adipose clip was not trusted. {listing(un)} are unclipped but both parents are in our hatchery records, so they count as hatchery fish." if un else "No unclipped fish matched hatchery parents."]
    if sib:
        ms = gen.parents[sib[0]]
        asm.append(f"{listing(sib)} are clipped, Tolmick by DNA and full siblings, but match no parent on file. We take them as {ms[0]} x {ms[1]}, the only recorded cross with neither parent genotyped.")
    if one: asm.append(f"{listing(one)} match {gen.parents[one[0]][0]} and no genotyped male she was crossed with. We take the father as {gen.parents[one[0]][1]}, whose vial was empty.")
    for a, b in gen.retag.items(): asm.append(f"Fish {b} is the fish first tagged {a}: the two vials hold the same genotype, {a} was not seen at the sort, and {b} was netted without tags. Use {b}.")
    asm += ["Relatedness between two hatchery fish comes from family records: parents and grandparents. Frozen-milt lots were traced to the male the straws came from. Ancestors with no record count as unrelated.",
            f"Relatedness in any pair with a natural-origin fish comes from DNA. An estimate of {F_LIMIT} or more is treated as too close. Full and half siblings are nearly always caught; first cousins are missed about half the time, so the plan favors pairs with estimates near zero.",
            "First cousins have an expected F of exactly 0.0625. The permit bars 0.0625 or higher, so cousins are refused."]
    if noage: asm.append(f"{listing(noage)} have no readable scale. At {min(H[t].len for t in noage)} mm or longer they are counted as older than age 3; the age-3 males are {min(jl)} to {max(jl)} mm.")
    asm += [f"The plan aims for pNOB {pnob_min()+PNOB_MARGIN:.2f} and {JACK_LIMIT-JACK_MARGIN:.0%} from age-3 males, not the limits themselves ({pnob_min():.2f} and {JACK_LIMIT:.0%}), so one small slip is not a breach.",
            "Eggs are estimated from fork length (Operating Plan 4.3) and split exactly in half. They are not counts. Use the same estimate in the LOG so the figures stay comparable.",
            "Each female is spawned on her projected day or not at all. Each male is used on one day only, on or after the day he is due to give milt.",
            "Pond deaths after the sort are not allowed for. About one male in twelve is expected to be dry.",
            "In the season projection, a planned male marked 'not used' is assumed to be replaced by a hatchery male until the new lot is logged.",
            "A female with one lot logged whose day has passed is counted as it stands. The LOG shows her under C.4(a)."]
    return use, asm

def write_book(path, gen, H, K, plan, made=(), outlist=(), cache=None):
    import xlsxwriter
    cache = cache or {}; wb = xlsxwriter.Workbook(path); base = dict(font_name="Calibri", font_size=11, valign="vcenter"); made_f = {a for _, a, _ in made}
    wb.set_properties({"title": f"{YEAR} spring Chinook mating workbook", "author": ""})
    fm = {}
    def X(**k):
        key = tuple(sorted(k.items()))
        if key not in fm: fm[key] = wb.add_format({**base, **k})
        return fm[key]
    names = ["LOOKUP", "PLAN", "LOG", "FISH", "NOTES", "Data", "FTable", "Why", "Calc", "PlanCalc", "LogCalc"]
    S = {n: wb.add_worksheet(n) for n in names}; L, P, G, FI, NO, DA, FT, WH, CA, PC, LC = (S[n] for n in names)
    for n in names[5:]: S[n].hide()
    def f(ws, cell, formula, fmt=None): ws.write_formula(cell, "=" + formula, fmt, cache.get((ws.name, cell), ""))
    def mf(ws, rng, formula, fmt): ws.merge_range(rng, "", fmt); f(ws, rng.split(":")[0], formula, fmt)
    NAVY, PALE, YEL = "#1F3A5F", "#E8EEF5", "#FFF2A8"
    title, head = X(bold=True, font_size=18, font_color=NAVY), X(bold=True, bg_color=NAVY, font_color="white", border=1, text_wrap=True)
    cell, wrap, cen = X(border=1, border_color="#BFBFBF", indent=1), X(border=1, border_color="#BFBFBF", text_wrap=True, align="left"), X(border=1, border_color="#BFBFBF", align="center")
    inp = X(bg_color=YEL, border=1, locked=False, align="center"); inpt = X(bg_color=YEL, border=1, locked=False)
    RED, GRN, AMB = X(bg_color="#F8C9C4", font_color="#8B1A10"), X(bg_color="#CDE8CF", font_color="#14532D"), X(bg_color="#FFE3A6", font_color="#6B4300")
    nd = len(SPAWN_DAYS); lim, floor_ = pnob_min(), F_LIMIT
    # ---------- Data: one row per tag the crew might type ----------
    fem, mal = sorted(t for t in H if H[t].sex == "F"), sorted(t for t in H if H[t].sex == "M")
    t_ = tally(H, plan); role = plain_fish(gen, H, plan, t_); rows = []
    for t in sorted(H):
        h = H[t]; idx = (fem if h.sex == "F" else mal).index(t) + 1
        rows.append([t, h.sex, int(h.ok), int(h.nor), int(h.jack), h.day, h.eggs, word(h), "" if h.ok else ("On hold. " if h.origin == "HOLD" else "Not a Tolmick fish. ") + h.why.split(" (10^")[0], idx,
                     int(role[t][0] == "Yes"), role[t][1]])
    mo = gen.D["morts"].set_index("Disc tag")
    for t in gen.tags:
        if t in H: continue
        why = f"This fish now wears tag {gen.retag[t]}. Type {gen.retag[t]}" if t in gen.retag else (f"Died {pd.Timestamp(mo['Date'][t]).day} {pd.Timestamp(mo['Date'][t]):%B}" if t in mo.index else f"Not seen at the {SORT_DATE_TEXT} sort")
        rows.append([int(t), "", 0, 0, 0, 0, 0, "", why, 0, 0, ""])
    for j, n in enumerate(["tag", "sex", "ok", "nor", "jack", "day", "eggs", "origin", "why not", "index", "on plan", "role"]): DA.write(0, j, n)
    for i, r in enumerate(rows):
        for j, v in enumerate(r): DA.write(i + 1, j, v)
    dn = len(rows) + 1; D_ = lambda c: f"Data!${c}$2:${c}${dn}"
    get = lambda c, r: f"INDEX({D_(c)},{r})"
    FM, WM = f"FTable!$A$1:${xl(len(fem)-1)}${len(mal)}", f"Why!$A$1:${xl(len(fem)-1)}${len(mal)}"
    for i, m in enumerate(mal):
        for j, a in enumerate(fem):
            if H[a].ok and H[m].ok: k = K[a, m]; FT.write(i, j, float(k[0])); WH.write(i, j, ("~" if k[3] else "") + k[2])
            else: FT.write(i, j, 9)
    r0, r1 = 13, 12 + LOG_ROWS; LB, LF, LM = (f"LOG!${c}${r0}:${c}${r1}" for c in "BCD"); LO = f"LOG!$K${r0}:$K${r0+OUT_ROWS-1}"
    # ---------- PlanCalc: what is still to be made ----------
    pl = sorted(plan, key=lambda a: (plan[a]["day"], a)); prow = {a: i + 2 for i, a in enumerate(pl)}; pe = len(pl) + 1
    for j, n in enumerate("tag day eggs nor m1 m2 backup logged out pend L1 L2 use1 use2 n1 n2 j1 j2 T N J".split()): PC.write(0, j, n)
    f(PC, "W1", f"MAX({LB})")
    for a in pl:
        r, p, h = prow[a], plan[a], H[a]; ms = (list(p["males"]) + [0, 0])[:2]
        for j, v in enumerate([a, p["day"], h.eggs, int(h.nor), *ms, p["backup"] or 0]): PC.write(r - 1, j, v)
        f(PC, f"H{r}", f"COUNTIF({LF},A{r})"); f(PC, f"I{r}", f"COUNTIF({LO},A{r})")
        f(PC, f"J{r}", f"IF(OR(I{r}>0,H{r}>=2,B{r}<$W$1),0,2-H{r})")
        for c, u, nn, jj, mc, m in (("K", "M", "O", "Q", "E", ms[0]), ("L", "N", "P", "R", "F", ms[1])):
            f(PC, f"{c}{r}", f"IF(COUNTIFS({LF},A{r},{LM},{mc}{r})>0,1,0)")
            f(PC, f"{u}{r}", f"IF(OR(COUNTIF({LO},{mc}{r})>0,COUNTIF({LM},{mc}{r})-COUNTIFS({LM},{mc}{r},{LB},B{r})>0,AND({c}{r}=0,COUNTIF({LM},{mc}{r})>={MAX_LOTS_PER_MALE})),0,1)")
            f(PC, f"{nn}{r}", f"(1-{c}{r})*{u}{r}*{int(m > 0 and H[m].nor)}"); f(PC, f"{jj}{r}", f"(1-{c}{r})*{u}{r}*{int(m > 0 and H[m].jack)}")
        f(PC, f"S{r}", f"J{r}*C{r}/2")
        f(PC, f"T{r}", f"C{r}/4*(J{r}*D{r}+IF(J{r}=2,O{r}+P{r},IF(J{r}=1,IF(K{r}+L{r}=1,O{r}+P{r},IF(M{r}*N{r}=0,MAX(O{r},P{r}),MIN(O{r},P{r}))),0)))")
        f(PC, f"U{r}", f"C{r}/2*IF(J{r}=2,Q{r}+R{r},IF(J{r}=1,MAX(Q{r},R{r}),0))")
    PR = lambda c: f"PlanCalc!${c}$2:${c}${pe}"
    # ---------- LogCalc: each logged lot ----------
    for i in range(LOG_ROWS):
        r, g = i + 1, r0 + i
        f(LC, f"A{r}", f"IF(ISNUMBER(LOG!C{g}),IFERROR(MATCH(LOG!C{g},{D_('A')},0),0),0)"); f(LC, f"B{r}", f"IF(ISNUMBER(LOG!D{g}),IFERROR(MATCH(LOG!D{g},{D_('A')},0),0),0)")
        f(LC, f"C{r}", f'IF(AND(ISNUMBER(LOG!B{g}),A{r}>0,B{r}>0),IF(AND({get("B",f"A{r}")}="F",{get("B",f"B{r}")}="M"),1,0),0)')
        f(LC, f"D{r}", f"IF(C{r}=1,{get('G',f'A{r}')}/2,0)"); f(LC, f"E{r}", f"IF(C{r}=1,D{r}/2*({get('D',f'A{r}')}+{get('D',f'B{r}')}),0)")
        f(LC, f"F{r}", f"IF(C{r}=1,D{r}*{get('E',f'B{r}')},0)"); f(LC, f"G{r}", f"IF(C{r}=1,INDEX({FM},{get('J',f'B{r}')},{get('J',f'A{r}')}),0)")
        f(LC, f"H{r}", f"IF(C{r}=1,IF(COUNTIF({LF},LOG!C{g})=1,1,0),0)")
    LR = lambda c: f"LogCalc!${c}$1:${c}${LOG_ROWS}"
    f(LC, "K1", f"SUM({LR('D')})"); f(LC, "K2", f"SUM({LR('E')})"); f(LC, "K3", f"SUM({LR('F')})")
    f(LC, "L1", f"K1+SUM({PR('S')})"); f(LC, "L2", f"K2+SUM({PR('T')})"); f(LC, "L3", f"K3+SUM({PR('U')})")
    # ---------- Calc: the lookup engine ----------
    for d in range(1, nd + 1):
        CA.write_datetime(f"D{d}", dt.datetime.combine(SPAWN_DAYS[d-1][0], dt.time()), X(num_format="d mmm yyyy")); CA.write(f"E{d}", datetext(d)); CA.write(f"F{d}", f"{SPAWN_DAYS[d-1][0]:%A} {datetext(d)}. Crew lead {SPAWN_DAYS[d-1][1]}.")
    dtxt = lambda x: f"INDEX(Calc!$E$1:$E${nd},{x})"
    f(CA, "B1", 'IF(ISNUMBER(LOOKUP!C3),LOOKUP!C3,0)')
    f(CA, "B2", f"IF(ISNUMBER(LOOKUP!C4),IF(AND(LOOKUP!C4>=1,LOOKUP!C4<={nd},LOOKUP!C4=INT(LOOKUP!C4)),LOOKUP!C4,IFERROR(MATCH(LOOKUP!C4,$D$1:$D${nd},0),0)),0)")
    f(CA, "B3", f"IFERROR(MATCH(B1,{D_('A')},0),0)"); g3 = lambda c, z: f"IF(B3=0,{z},{get(c,'B3')})"
    f(CA, "B4", g3("B", '""')); f(CA, "B5", f'IF(B4="F",{g3("C","0")},0)'); f(CA, "B6", f'IF(B4="F",{g3("J","0")},0)'); f(CA, "B7", g3("F", "0")); f(CA, "B8", g3("G", "0"))
    f(CA, "B9", f"IFERROR(MATCH(B1,{PR('A')},0),0)")
    for c, q in (("B10", "E"), ("B11", "F"), ("B12", "G")): f(CA, c, f"IF(B9=0,0,INDEX({PR(q)},B9))")
    f(CA, "B13", f"IF(B1=0,0,COUNTIF({LF},B1))"); f(CA, "B14", f"IF(B1=0,0,COUNTIF({LO},B1))"); f(CA, "B15", "IF(B9>0,1,0)")
    f(CA, "B19", "IF(AND(B5=1,B2>0,B14=0,B13<2),1,0)")
    mates = {}
    for a in pl:
        for m in plan[a]["males"]: mates.setdefault(m, []).append(a)
    m0 = 25; m1 = m0 + len(mal) - 1; jl = JACK_LIMIT
    for i, m in enumerate(mal):
        r, h = m0 + i, H[m]; ps = (mates.get(m, []) + [0, 0])[:2]
        for j, v in enumerate([m, int(h.ok), int(h.nor), int(h.jack), h.day, "" if h.ok else rows[sorted(H).index(m)][8] + ". Do not use", *ps, plan[ps[0]]["day"] if ps[0] else 0, word(h)]): CA.write(r - 1, j, v)
        f(CA, f"K{r}", f"COUNTIF({LM},A{r})"); f(CA, f"L{r}", f"K{r}-COUNTIFS({LM},A{r},{LB},$B$2)"); f(CA, f"M{r}", f"IF($B$1=0,0,COUNTIFS({LF},$B$1,{LM},A{r}))"); f(CA, f"N{r}", f"COUNTIF({LO},A{r})")
        f(CA, f"O{r}", f"IF($B$6>0,INDEX({FM},{i+1},$B$6),9)")
        pend = [f"IF(AND({a}<>$B$1,PlanCalc!$J${prow[a]}>0,COUNTIFS({LF},{a},{LM},A{r})=0),1,0)" if a else "0" for a in ps]
        f(CA, f"X{r}", pend[0]); f(CA, f"Y{r}", pend[1]); f(CA, f"P{r}", f"X{r}+Y{r}"); f(CA, f"Q{r}", f"IF(OR(B{r}=0,N{r}>0,L{r}>0),0,MAX(0,{MAX_LOTS_PER_MALE}-K{r}))")
        f(CA, f"R{r}", f"IF(OR(A{r}=$B$10,A{r}=$B$11),1,0)"); f(CA, f"W{r}", f'IF($B$6>0,INDEX({WM},{i+1},$B$6)&"","")')
        f(CA, f"S{r}", f"IF(B{r}=0,90,IF($B$19=0,95,IF(N{r}>0,89,IF(O{r}>={floor_},84,IF(M{r}>0,88,IF(L{r}>0,87,IF(K{r}>={MAX_LOTS_PER_MALE},86,IF(E{r}>$B$2,85,"
                       f"IF(R{r}=1,1,IF(AND(P{r}>0,OR(I{r}<>$B$2,K{r}+P{r}>={MAX_LOTS_PER_MALE})),60,IF(AND(D{r}=1,(LogCalc!$L$3+$B$8/2)/MAX(1,LogCalc!$L$1)>{jl}),83,"
                       f'IF(A{r}=$B$12,2,IF(LEFT(W{r},1)="~",50,IF(D{r}=1,40,IF(C{r}=1,10,20)))))))))))))))')
        f(CA, f"T{r}", f'IF(S{r}>=80,"NO",IF($B$15=0,"ASK FIRST",IF(S{r}=1,"YES: PLANNED",IF(S{r}=2,"YES: BACKUP",IF(S{r}>=50,"ONLY IF STUCK","YES: SPARE")))))')
        who = f'IF(X{r}*Y{r}=1,G{r}&" and "&H{r},IF(X{r}=1,G{r},H{r}))&" on "&{dtxt(f"MAX(1,I{r})")}'
        no2 = f'IF(S{r}=90,F{r},IF(S{r}=95,IF($B$5=0,"This female must not be spawned",IF($B$2=0,"Type the spawn day",IF($B$14>0,"She is marked not used","She already has two lots"))),IF(S{r}=89,"Marked not used in the LOG",IF(S{r}=84,SUBSTITUTE(W{r},"~","")&". F would be "&TEXT(O{r},"0.0000")&"; must be under {floor_}",' \
              f'IF(S{r}=88,"Already on her. Her two lots need different males",IF(S{r}=87,"Used on an earlier day. A male is killed when his milt is taken",IF(S{r}=86,"Has made his two lots",IF(S{r}=85,"Not due to give milt until "&{dtxt(f"E{r}")},"Age 3. Would take age-3 males over {jl:.0%} of the eggs"))))))))'
        yes = f'IF(S{r}=1,"Planned for her",IF(S{r}=2,"Her named backup. Use him if a planned male is dry",IF(S{r}=60,"Kept for "&{who}&". Use only if no one else is left",IF(S{r}=50,"Family records allow him, but DNA hints at a tie. Pick another if you can",' \
              f'IF(S{r}=40,"Spare age-3 male. Not planned",IF(S{r}=10,"Spare natural-origin male. Not planned","Spare hatchery male. Check pNOB in the LOG after you use him"))))))'
        f(CA, f"U{r}", f"IF(S{r}>=80,{no2},{yes})"); f(CA, f"V{r}", f"IF(S{r}>=80,1000000+A{r},S{r}*1000+O{r}*1000+{i/1000})")
    CR = lambda c: f"Calc!${c}${m0}:${c}${m1}"
    # ---------- LOOKUP ----------
    L.set_column("A:A", 6); L.set_column("B:B", 17); L.set_column("C:C", 21); L.set_column("D:D", 84); L.set_column("E:E", 17); L.set_column("F:F", 10)
    big = X(font_size=14, bold=True, align="right", indent=1); bin_ = X(font_size=22, bold=True, bg_color=YEL, border=2, locked=False, align="center"); side = X(font_size=14)
    L.write("A1", "Which males can go on this female?", title); first = pl[0] if not made else next((a for a in pl if a not in made_f), pl[0])
    for r, txt, v in ((3, "Female disc tag", first), (4, f"Spawn day, 1 to {nd}", plan[first]["day"]), (5, "One male (optional)", "")):
        L.merge_range(f"A{r}:B{r}", txt, big); L.write(f"C{r}", v, bin_); L.set_row(r - 1, 42 if r == 5 else 30)
    L.write("A2", "Type in the yellow boxes and press Enter.", X(italic=True, font_color="#555555"))
    f(L, "D3", f'IF(Calc!B4="F","  "&{get("H","Calc!B3")}&" female. "&TEXT(Calc!B8,"#,##0")&" eggs, so two lots of about "&TEXT(Calc!B8/2,"#,##0")&".","")', side)
    f(L, "D4", f'IF(Calc!B2=0,"  Type a number from 1 to {nd}.","  "&INDEX(Calc!$F$1:$F${nd},Calc!B2))', side)
    mi = f"MATCH(C5,{CR('A')},0)"
    f(L, "D5", f'IF(C5="","  Type a male\'s tag for a straight yes or no.",IFERROR("  "&INDEX({CR("T")},{mi})&". "&INDEX({CR("U")},{mi})&".","  No live male "&C5&" on the sort sheet. Read the disc again."))', X(font_size=14, text_wrap=True))
    ban = (f'IF(C3="","Type a female\'s disc tag.",IF(Calc!B3=0,"STOP. There is no fish "&C3&" in the {YEAR} log. Read the disc again.",IF(Calc!B4="","STOP. "&C3&": "&{get("I","Calc!B3")}&".",IF(Calc!B4="M",C3&" is a male. Type a female\'s tag here.",'
           f'IF(Calc!B5=0,"STOP. Do not spawn "&C3&". "&{get("I","Calc!B3")}&".",IF(Calc!B2=0,"Type the spawn day.",IF(Calc!B14>0,"STOP. "&C3&" is marked not used in the LOG.",IF(Calc!B13>=2,"DONE. "&C3&" already has two lots in the LOG.",'
           f'IF(Calc!B7<>Calc!B2,"CHECK THE DAY. "&C3&" is projected for day "&Calc!B7&", "&{dtxt("MAX(1,Calc!B7)")}&". Not this day.",IF(Calc!B15=0,"ASK {MANAGER.upper()} FIRST. "&C3&" is not on the plan. "&{get("L","Calc!B3")}&".",'
           f'IF(Calc!B13=1,"ONE MORE LOT. "&C3&" has one lot in the LOG. Use a different male.","GO. "&C3&" is on the plan for this day. Two equal lots, a different male on each.")))))))))))')
    mf(L, "A6:F6", ban, X(font_size=16, bold=True, text_wrap=True, border=2, bg_color=PALE)); L.set_row(5, 48)
    mf(L, "A7:F7", 'IF(Calc!B15=1,"Plan: "&Calc!B10&" and "&Calc!B11&IF(Calc!B12>0,".  Backup: "&Calc!B12,"")&".  Lots logged: "&Calc!B13&" of 2.","")', X(font_size=14, bold=True)); L.set_row(6, 24)
    for j, n in enumerate(["", "Male", "Answer", "Why", "Origin", "Lots left"]): L.write(7, j, n, X(bold=True, font_size=13, bg_color=NAVY, font_color="white", border=1))
    b13, b14, w12 = X(font_size=13, border=1, border_color="#BFBFBF", align="center"), X(font_size=15, bold=True, border=1, border_color="#BFBFBF", align="center"), X(font_size=12, border=1, border_color="#BFBFBF", text_wrap=True)
    for i in range(len(mal)):
        r = 9 + i; k = f"MATCH(SMALL({CR('V')},{i+1}),{CR('V')},0)"; L.set_row(r - 1, 32 if i >= 8 else 24)
        f(L, f"A{r}", f'IF(INDEX({CR("S")},{k})<80,{i+1},"")', b13); f(L, f"B{r}", f"INDEX({CR('A')},{k})", b14)
        for c, q, z in (("C", "T", X(font_size=13, bold=True, border=1, border_color="#BFBFBF")), ("D", "U", w12), ("E", "J", b13), ("F", "Q", b13)): f(L, f"{c}{r}", f"INDEX({CR(q)},{k})", z)
    a1, a2 = 9, 8 + len(mal)
    for rng, c in ((f"B{a1}:C{a2}", f"$C{a1}"), ):
        L.conditional_format(rng, {"type": "formula", "criteria": f'=LEFT({c},3)="YES"', "format": GRN}); L.conditional_format(rng, {"type": "formula", "criteria": f'={c}="NO"', "format": RED}); L.conditional_format(rng, {"type": "formula", "criteria": f'=OR({c}="ASK FIRST",{c}="ONLY IF STUCK")', "format": AMB})
    for w_, z in (("STOP", RED), ("GO.", GRN), ("DONE", GRN), ("ONE M", GRN), ("CHECK", AMB), ("ASK", AMB)): L.conditional_format("A6:F6", {"type": "formula", "criteria": f'=LEFT($A$6,{len(w_)})="{w_}"', "format": z})
    for w_, z in (("  YES", GRN), ("  NO", RED), ("  ASK", AMB), ("  ONLY", AMB)): L.conditional_format("D5", {"type": "formula", "criteria": f'=LEFT($D$5,{len(w_)})="{w_}"', "format": z})
    L.freeze_panes(8, 0); L.set_zoom(90)
    # ---------- PLAN ----------
    P.set_column("A:D", 11); P.set_column("E:E", 9); P.set_column("F:I", 15); P.set_column("J:K", 9); P.set_column("L:L", 30)
    P.write("A1", f"{YEAR} season plan by spawn day", title); P.write("A2", "Disc tags. Two equal lots from each female: one to male 1, one to male 2. Use the backup if either is dry. F is the expected inbreeding of the progeny; 0.000 means no sign of a family tie. Status updates from the LOG.", X(italic=True, font_color="#555555"))
    for a, b in (("A4:D4", "Permit 27418, Part C"), ("E4:F4", "This plan"), ("G4:H4", "Limit")): P.merge_range(a, b, head)
    mxF = max(K[a, m][0] for a in pl for m in plan[a]["males"]); mxL = max(len(v) for v in mates.values())
    for i, (a, b, c) in enumerate([("Green eggs", f"{t_['eggs']:,.0f}", f"Goal {GOAL_EGGS:,}. NOT MET" if t_["eggs"] < GOAL_EGGS else f"Goal {GOAL_EGGS:,}"), ("C.3  pNOB", f"{t_['pnob']:.4f}", f"{lim:.2f} or more"),
                                   ("C.4(a)  Lots, females", f"{t_['lots']} lots, {t_['females']} females", "2 lots, 2 males each"), ("C.4(b)  Most lots by one male", f"{mxL}", f"{MAX_LOTS_PER_MALE} or fewer"),
                                   ("C.4(c)  Highest expected F of any lot", f"{mxF:.4f}", f"Under {F_LIMIT}"), ("C.5  Eggs from age-3 males", f"{t_['jack']:.2%}", f"{JACK_LIMIT:.0%} or less")]):
        r = 5 + i; P.merge_range(f"A{r}:D{r}", a, cell); P.merge_range(f"E{r}:F{r}", b, X(border=1, border_color="#BFBFBF", bold=True)); P.merge_range(f"G{r}:H{r}", c, cell)
    r = 12; breaks = []; tag = X(border=1, border_color="#BFBFBF", align="center", bold=True, font_size=14); plan_rows = {}
    for d in range(1, nd + 1):
        fs = [a for a in pl if plan[a]["day"] == d]
        if d == 3: breaks.append(r - 1)
        P.merge_range(f"A{r}:L{r}", f"Day {d}: {SPAWN_DAYS[d-1][0]:%A} {datetext(d)}. Crew lead {SPAWN_DAYS[d-1][1]}. {len(fs)} females, {sum(H[a].eggs for a in fs):,} eggs.", X(bold=True, font_size=13, bg_color=PALE, border=1)); P.set_row(r - 1, 22); r += 1
        for j, n in enumerate(["Female", "Male 1", "Male 2", "Backup", "Eggs", "Female origin", "Male 1 origin", "Male 2 origin", "Backup origin", "F, lot 1", "F, lot 2", "Status"]): P.write(r - 1, j, n, head)
        r += 1
        for a in fs:
            p = plan[a]; ms = p["males"]; q = prow[a]; b = p["backup"]
            for j, v in enumerate([a, *ms, *([""] * (2 - len(ms))), b or ""]): P.write(r - 1, j, v, tag)
            P.write(r - 1, 4, H[a].eggs, X(border=1, border_color="#BFBFBF", num_format="#,##0"))
            for j, v in enumerate([word(H[a]), *[word(H[m]) for m in ms], *([""] * (2 - len(ms))), word(H[b]) if b else ""]): P.write(r - 1, 5 + j, v, cell)
            for j, m in enumerate(ms): P.write(r - 1, 9 + j, float(K[a, m][0]), X(border=1, border_color="#BFBFBF", num_format="0.000"))
            bad = f"OR(COUNTIF({LO},{b})>0,COUNTIF({LM},{b})-COUNTIFS({LM},{b},{LB},{p['day']})>0)" if b else "FALSE"
            f(P, f"L{r}", f'IF(PlanCalc!H{q}>=2,"DONE",IF(PlanCalc!I{q}>0,"Left out",IF(PlanCalc!H{q}=1,IF(PlanCalc!J{q}=0,"ONE LOT ONLY","1 of 2 lots made"),IF(PlanCalc!J{q}=0,"Day passed, not spawned",IF(COUNTIFS(LOG!$P${r0}:$P${r0+59},{a},LOG!$R${r0}:$R${r0+59},"LEAVE OUT")>0,"LEAVE OUT: see LOG",IF(PlanCalc!M{q}*PlanCalc!N{q}=0,"A male is gone: see LOOKUP",IF({bad},"Backup is gone: see LOOKUP","")))))))', cell)
            P.set_row(r - 1, 21); r += 1
        r += 1
    P.conditional_format(f"L12:L{r}", {"type": "text", "criteria": "begins with", "value": "DONE", "format": GRN})
    for w_ in ("LEAVE", "A male", "Backup is", "ONE", "1 of", "Day"): P.conditional_format(f"L12:L{r}", {"type": "text", "criteria": "begins with", "value": w_, "format": AMB})
    P.freeze_panes(2, 0)
    # ---------- LOG ----------
    for c, w_ in zip("ABCDEFGHIJKLMNOPQRST", (5, 8, 11, 11, 13, 17, 19, 22, 26, 2, 11, 22, 34, 2, 7, 9, 14, 13, 20, 4)): G.set_column(f"{c}:{c}", w_)
    G.write("A1", "Log of lots made, and the season so far", title); G.write("A2", "One line for each lot, two lines for each female. Enter it before the milt goes on. Season figures use the egg estimate from fork length.", X(italic=True, font_color="#555555"))
    G.merge_range("A3:D3", "Season figures", head)
    for c, n in (("E3", "So far"), ("F3", "If the rest goes to plan"), ("G3", "Permit limit or goal")): G.write(c, n, head)
    G.merge_range("H3:I3", "Where it is heading", head)
    num, p4, pc = X(border=1, border_color="#BFBFBF", num_format="#,##0", bold=True, align="center"), X(border=1, border_color="#BFBFBF", num_format="0.0000", bold=True, align="center"), X(border=1, border_color="#BFBFBF", num_format="0.0%", bold=True, align="center")
    K1, K2, K3, L1, L2, L3 = (f"LogCalc!${a}${b}" for a in "KL" for b in (1, 2, 3))
    live = [("Green eggs", K1, L1, f"Goal {GOAL_EGGS:,}", num, f'IF(F4>={GOAL_EGGS},"Goal met","Short of the goal by "&TEXT({GOAL_EGGS}-F4,"#,##0"))'),
            ("C.3  pNOB, natural-origin share", f'IF({K1}=0,"",{K2}/{K1})', f"IF({L1}=0,0,{L2}/{L1})", f"{lim:.2f} or more", p4, f'IF(F5>={lim},"OK","BELOW THE LIMIT")'),
            ("C.5  Eggs from age-3 males", f'IF({K1}=0,"",{K3}/{K1})', f"IF({L1}=0,0,{L3}/{L1})", f"{jl:.0%} or less", pc, f'IF(F6<={jl},"OK","OVER THE LIMIT")'),
            ("C.4(b)  Most lots by one male", f"MAX({CR('K')})", None, f"{MAX_LOTS_PER_MALE} or fewer", num, f'IF(E7<={MAX_LOTS_PER_MALE},"OK","OVER THE LIMIT")'),
            ("C.4(c)  Lots with F too high", f'COUNTIF({LR("G")},">={floor_}")', None, f"None", num, 'IF(E8=0,"OK","BREACH: see the STOP lines below")'),
            ("C.4(a)  Females with only one lot", f"SUM({LR('H')})", None, "None", num, 'IF(E9=0,"OK","Make her second lot, with another male")')]
    for i, (n, a, b, c, z, st) in enumerate(live):
        r = 4 + i; G.merge_range(f"A{r}:D{r}", n, cell); f(G, f"E{r}", a, z)
        f(G, f"F{r}", b, z) if b else G.write(f"F{r}", "", cell)
        G.write(f"G{r}", c, cen); mf(G, f"H{r}:I{r}", st, X(border=1, border_color="#BFBFBF", bold=True))
    G.conditional_format("H4:I9", {"type": "formula", "criteria": '=OR(LEFT($H4,2)="OK",LEFT($H4,4)="Goal")', "format": GRN}); G.conditional_format("H4:I9", {"type": "formula", "criteria": '=OR(LEFT($H4,5)="BELOW",LEFT($H4,4)="OVER",LEFT($H4,6)="BREACH")', "format": RED}); G.conditional_format("H4:I9", {"type": "formula", "criteria": '=OR(LEFT($H4,5)="Short",LEFT($H4,4)="Make")', "format": AMB})
    od = drop_order(H, {a: p for a, p in plan.items() if a not in made_f}); nk = max(1, len(od)); e0, e1 = r0, r0 + nk - 1
    f(LC, "N1", f"IF(OR({L1}=0,F_OK),0,IFERROR(MATCH(TRUE,INDEX(LOG!$S${e0}:$S${e1}>={lim},0),0),999))".replace("F_OK", f"{L2}/MAX(1,{L1})>={lim}"))
    msg = (f'IF(LogCalc!N1=0,IF(F6>{jl},"Age-3 males are heading over the limit. Swap one for an older male.","On track. No female needs to be left out."),IF(LogCalc!N1=999,"pNOB is heading below {lim:.2f} and leaving females out will not fix it. Stop and call {MANAGER}.",'
           f'"pNOB is heading below {lim:.2f}. Leave out, in this order: "&INDEX(LogCalc!$P$1:$P${nk},LogCalc!N1)&". That brings it to "&TEXT(INDEX($S${e0}:$S${e1},LogCalc!N1),"0.0000")&". Look again before each one\'s day: a spare natural-origin male may have fixed it."))')
    mf(G, "A10:I10", msg, X(bold=True, font_size=12, text_wrap=True, border=1, bg_color=PALE)); G.set_row(9, 36)
    G.conditional_format("A10:I10", {"type": "formula", "criteria": '=LEFT($A$10,8)<>"On track"', "format": RED})
    for c, n in zip("ABCDE", ("Line", "Day", "Female", "Male", "Eggs in lot")): G.write(f"{c}12", n, head)
    G.merge_range("F12:H12", "Check", head); G.write("I12", "Notes", head); G.set_row(11, 30)
    for i in range(LOG_ROWS):
        r, c = r0 + i, i + 1; mv = made[i] if i < len(made) else ("", "", "")
        G.write(f"A{r}", c, cen)
        for col, v in zip("BCD", mv): G.write(f"{col}{r}", v, inp)
        f(G, f"E{r}", f'IF(LogCalc!C{c}=1,LogCalc!D{c},"")', X(border=1, border_color="#BFBFBF", num_format="#,##0", align="center")); A_, B_ = f"LogCalc!A{c}", f"LogCalc!B{c}"
        chk = (f'IF(COUNTA(B{r}:D{r})=0,"",IF(COUNTA(B{r}:D{r})<3,"Fill in day, female and male",IF({A_}=0,"STOP: no fish "&C{r}&" in the log",IF({B_}=0,"STOP: no fish "&D{r}&" in the log",'
               f'IF({get("C",A_)}=0,"STOP: "&C{r}&". "&{get("I",A_)},IF({get("C",B_)}=0,"STOP: "&D{r}&". "&{get("I",B_)},IF({get("B",A_)}<>"F","STOP: "&C{r}&" is not a female",IF({get("B",B_)}<>"M","STOP: "&D{r}&" is not a male",'
               f'IF(COUNTIFS({LF},C{r},{LM},D{r})>1,"STOP: same male twice on this female",IF(COUNTIF({LF},C{r})>2,"STOP: "&C{r}&" has more than two lots",IF(COUNTIF({LM},D{r})>{MAX_LOTS_PER_MALE},"STOP: "&D{r}&" is over {MAX_LOTS_PER_MALE} lots",IF(COUNTIFS({LM},D{r},{LB},"<>"&B{r})>0,"STOP: "&D{r}&" was used on another day",'
               f'IF(LogCalc!G{c}>={floor_},"STOP: "&SUBSTITUTE(INDEX({WM},{get("J",B_)},{get("J",A_)}),"~",""),IF(COUNTIF({LO},C{r})+COUNTIF({LO},D{r})>0,"CHECK: marked as not used, at right",IF({get("F",B_)}>B{r},"CHECK: "&D{r}&" not due to give milt until day "&{get("F",B_)},'
               f'IF({get("F",A_)}<>B{r},"CHECK: "&C{r}&" is projected for day "&{get("F",A_)},IF({get("K",A_)}=0,"CHECK: "&C{r}&" is not on the plan",IF(COUNTIFS({PR("A")},C{r},{PR("E")},D{r})+COUNTIFS({PR("A")},C{r},{PR("F")},D{r})>0,"OK: as planned","OK: not the planned male"))))))))))))))))))')
        mf(G, f"F{r}:H{r}", chk, X(border=1, border_color="#BFBFBF", text_wrap=True)); G.write(f"I{r}", "", inpt)
    for w_, z in (("STOP", RED), ("CHECK", AMB), ("Fill", AMB), ("OK", GRN)): G.conditional_format(f"F{r0}:H{r1}", {"type": "formula", "criteria": f'=LEFT($F{r0},{len(w_)})="{w_}"', "format": z})
    G.merge_range("K3:M10", "FISH NOT USED\n\nType the disc tag of any male who is dry, watery or dead, and any female who has died or is being left out.\n\nDo not enter males here just because they have been spawned. The log covers that.", X(text_wrap=True, border=1, bg_color=PALE, valign="top"))
    for c, n in zip("KLM", ("Disc tag", "What happened", "What to do")): G.write(f"{c}12", n, head)
    for i in range(OUT_ROWS):
        r = r0 + i; mi = f"IFERROR(MATCH(K{r},{D_('A')},0),0)"; G.write(f"K{r}", outlist[i][0] if i < len(outlist) else "", inp); G.write(f"L{r}", outlist[i][1] if i < len(outlist) else "", inpt)
        f(G, f"M{r}", f'IF(K{r}="","",IF({mi}=0,"No such tag. Read it again",IF({get("B",f"MAX(1,{mi})")}="F","Counted as not spawned",IF({get("K",f"MAX(1,{mi})")}=0,"Spare: plan not affected","Was planned: "&{get("L",f"MAX(1,{mi})")}))))', wrap)
    G.merge_range("O3:S10", "IF pNOB SLIPS\n\nHatchery females in the order to leave them out. Each one left out raises the natural-origin share. Only act on this when the red message at left says so, and then type her tag under FISH NOT USED.\n\nThe last column is the season pNOB if she and everyone above her are left out.", X(text_wrap=True, border=1, bg_color=PALE, valign="top"))
    for c, n in zip("OPQRS", ("Order", "Female", "Day", "Now", "pNOB if left out")): G.write(f"{c}12", n, head)
    for i, a in enumerate(od):
        r, q, c = r0 + i, prow[a], i + 1
        G.write(f"O{r}", c, cen); G.write(f"P{r}", a, cen); G.write(f"Q{r}", datetext(plan[a]["day"]), cen)
        on = f"PlanCalc!J{q}=2"; up = f"Q{c-1}" if i else "0"; un = f"R{c-1}" if i else "0"; ut = f"P{c-1}" if i else '""'
        f(LC, f"Q{c}", f"{up}+IF({on},PlanCalc!S{q},0)"); f(LC, f"R{c}", f"{un}+IF({on},PlanCalc!T{q},0)"); f(LC, f"P{c}", f'{ut}&IF({on},IF({ut}="","",", ")&{a},"")')
        f(G, f"R{r}", f'IF(NOT({on}),"Made or out",IF(LogCalc!$N$1>={c},"LEAVE OUT","Keep"))', cen); f(G, f"S{r}", f"IF({L1}-LogCalc!Q{c}<=0,0,({L2}-LogCalc!R{c})/({L1}-LogCalc!Q{c}))", p4)
    G.conditional_format(f"P{e0}:R{e1}", {"type": "formula", "criteria": f'=$R{e0}="LEAVE OUT"', "format": RED})
    G.data_validation(f"B{r0}:B{r1}", {"validate": "list", "source": [str(d) for d in range(1, nd + 1)], "error_title": "Spawn day", "error_message": f"Type the day as a number, 1 to {nd}."})
    for rng in (f"C{r0}:D{r1}", f"K{r0}:K{r0+OUT_ROWS-1}"): G.data_validation(rng, {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": 99999, "error_title": "Disc tag", "error_message": "Type the number on the disc tag, digits only."})
    L.data_validation("C3", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": 99999, "error_title": "Disc tag", "error_message": "Type the number on the disc tag, digits only."}); L.data_validation("C5", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": 99999, "error_title": "Disc tag", "error_message": "Type the number on the disc tag, digits only."})
    G.freeze_panes(12, 0); G.set_zoom(90)
    # ---------- FISH ----------
    cols = [("Disc tag", 10), ("PIT tag", 19), ("Sex", 8), ("Origin", 16), ("In the plan?", 14), ("Where it is used, or why it is not in the plan", 62), ("If it is not spawned", 42), ("First day", 12), ("Eggs", 9), ("Fork length mm", 10), ("Age", 7), ("Origin called at trap", 12), ("Clip", 9), ("DNA vial", 11), ("How the origin was established", 78)]
    FI.write("A1", f"Every fish on the {SORT_DATE_TEXT} sort sheet", title); FI.write("A2", "Filter with the arrows. First day is the day a female is projected to be ripe, or the first day a male should give milt. Age is from scales; where the scale was unreadable, from parentage.", X(italic=True, font_color="#555555"))
    for j, (n, w_) in enumerate(cols): FI.set_column(j, j, w_); FI.write(3, j, n, head)
    for i, t in enumerate(sorted(H)):
        h = H[t]; r = role[t]
        vals = [t, h.pit, {"F": "Female", "M": "Male"}[h.sex], word(h) if h.origin != "HOLD" else WORD["HOLD"], r[0], r[1], r[2], datetext(h.day), h.eggs or "", h.len, h.agex or "Unread", {"NOR": "Natural", "HOR": "Hatchery"}.get(h.trap, h.trap), {"AD": "Clipped", "UM": "Unclipped"}.get(h.clip, h.clip), h.vial, h.why]
        for j, v in enumerate(vals): FI.write(4 + i, j, v, tag if j == 0 else X(border=1, border_color="#BFBFBF", num_format="#,##0") if j == 8 else wrap)
        FI.set_row(4 + i, 46 if len(str(r[1])) > 115 else 32)
    e = 4 + len(H); FI.autofilter(3, 0, e - 1, len(cols) - 1); FI.freeze_panes(4, 1)
    for w_, z in (("Yes", GRN), ("No", RED), ("Backup", AMB)): FI.conditional_format(f"E5:E{e}", {"type": "text", "criteria": "begins with", "value": w_, "format": z})
    # ---------- NOTES ----------
    NO.set_column("A:A", 5); NO.set_column("B:B", 125); NO.write("A1", "How to use this workbook, and what it assumes", title); r = 3
    for hd, items in zip(("On a spawn morning", "Assumptions"), notes(gen, H, plan, t_, made)):
        NO.write(f"A{r}", hd, X(bold=True, font_size=14, font_color=NAVY)); r += 1
        for i, x in enumerate(items): NO.write(f"A{r}", i + 1, X(valign="top", align="center")); NO.write(f"B{r}", x, X(text_wrap=True, valign="top")); NO.set_row(r - 1, 16 * (1 + len(x) // 128) + 3); r += 1
        r += 1
    for n in names[:5]:
        ws = S[n]; ws.protect("", {"select_locked_cells": True, "select_unlocked_cells": True, "format_columns": True, "format_rows": True, "autofilter": True, "sort": True}); ws.hide_gridlines(2)
        ws.set_landscape(); ws.set_paper(1); ws.fit_to_pages(1, 0); ws.set_margins(.4, .4, .5, .5); ws.set_footer(f"&L{n}&RPage &P of &N")
    P.set_h_pagebreaks(breaks); L.repeat_rows(7); G.repeat_rows(11); FI.repeat_rows(3); G.print_area(f"A1:I{r1}"); NO.set_portrait(); FI.set_paper(5)
    for n, c in zip(names[:5], (NAVY, "#2E7D32", "#B8860B", "#777777", "#777777")): S[n].set_tab_color(c)
    L.activate(); L.set_selection("C3"); wb.close()

def xl(i):
    s = ""; i += 1
    while i: i, r = divmod(i - 1, 26); s = chr(65 + r) + s
    return s

def calculated(path):
    """Let LibreOffice calculate the workbook once, and return every value. {} if it is not installed."""
    win = r"C:\Program Files\LibreOffice\program\soffice.exe"
    exe = shutil.which("soffice") or shutil.which("libreoffice") or (win if os.path.exists(win) else None)
    if not exe: return {}
    import openpyxl
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([exe, "-env:UserInstallation=" + pathlib.Path(d, "p").absolute().as_uri(), "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", d + "/o", path], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
        q = os.path.join(d, "o", os.path.basename(path))
        if not os.path.exists(q): return {}
        return {(ws.title, c.coordinate): c.value for ws in openpyxl.load_workbook(q, data_only=True) for row in ws.iter_rows() for c in row if c.value is not None}

def read_made(path):
    """Lots and unused fish typed into an earlier copy of the workbook."""
    import openpyxl
    ws = openpyxl.load_workbook(path, data_only=True)["LOG"]; lots, out = [], []
    for r in range(13, 13 + LOG_ROWS):
        v = [ws[f"{c}{r}"].value for c in "BCD"]
        if all(x not in (None, "") for x in v): lots.append(tuple(int(x) for x in v))
        elif any(x not in (None, "") for x in v): sys.exit(f"STOP: LOG line {r-12} in {path} is half filled in")
    for r in range(13, 13 + OUT_ROWS):
        if ws[f"K{r}"].value not in (None, ""): out.append((int(ws[f"K{r}"].value), ws[f"L{r}"].value or ""))
    return lots, out

# =====================================================================================
# 6. RUN
# =====================================================================================
def scenarios(H, K):
    """What the fish on hand could do. Held fish are tried as if they came back natural-origin and unrelated."""
    import copy
    say = lambda n, c: print(f"  {n}: " + ("not possible" if c is None else f"{c['eggs']:,.0f} eggs, pNOB {c['pnob']:.4f}, age-3 {c['jack']:.2%}, {c['females']} females"))
    print("SCENARIOS (right at the permit limits, no safety margin)")
    F = [h for h in H.values() if h.sex == "F" and h.ok]; print(f"  Every usable female spawned: {len(F)} females, {sum(h.eggs for h in F):,} eggs")
    say("Most eggs, fish usable today", ceiling(H, K)); held = [t for t in H if H[t].origin == "HOLD"]
    def clear(ts):
        H2, K2 = copy.deepcopy(H), dict(K)
        for t in ts: H2[t].ok = True; H2[t].nor = H2[t].clip == "UM"; H2[t].origin = "NOR" if H2[t].nor else "HOR"
        for a in H2:
            for b in H2:
                if H2[a].sex == "F" and H2[b].sex == "M" and H2[a].ok and H2[b].ok and (a, b) not in K2: K2[a, b] = (0.0, "", "", False)
        return H2, K2
    for t in held: say(f"Most eggs if {t} also clears", ceiling(*clear([t])))
    if held:
        c = clear(held); say("Most eggs if every held fish clears", ceiling(*c)); say(f"Highest pNOB at {GOAL_EGGS:,} eggs, every held fish clear", best_pnob_at_goal(*c))
    say(f"Highest pNOB at {GOAL_EGGS:,} eggs, fish usable today", best_pnob_at_goal(H, K))

def main():
    ap = argparse.ArgumentParser(description="Build the spring Chinook mating workbook.")
    ap.add_argument("--inputs", default="inputs", help="folder holding the source files"); ap.add_argument("--out", default=f"TRH_{YEAR}_mating_workbook.xlsx")
    ap.add_argument("--made", help="an earlier workbook whose LOG should be kept and planned around"); ap.add_argument("--scenarios", action="store_true", help="also print what the fish could do under other assumptions (several minutes)")
    a = ap.parse_args()
    D = load(a.inputs); gen = Genetics(D); H = herd(gen)
    K = {(x, y): gen.mating(x, y) for x in H for y in H if H[x].sex == "F" and H[y].sex == "M" and H[x].ok and H[y].ok}
    made, outs = read_made(a.made) if a.made else ([], [])
    for _, x, y in made:
        if (x, y) not in K: sys.exit(f"STOP: the log in {a.made} has lot {x} x {y}, which is not a usable female and male. Correct it first.")
    print("FISH ON HOLD (no usable DNA of their own)"); [print(f"  {t}: {w}") for t, w in gen.hold.items() if t in H]
    print("NOT PROGRAM FISH"); [print(f"  {t}: {h.why}") for t, h in H.items() if h.origin == "OTHER"]
    print("Live fish by origin:", {(s, o): sum(h.sex == s and h.origin == o for h in H.values()) for s in "FM" for o in WORD})
    print("Finding the plan. Allow a few minutes."); q = season(H, K, made, [t for t, _ in outs]); plan = q["plan"]
    for d, x, y in made:
        if x not in plan: plan[x] = dict(day=d, males=[], backup=None)
        plan[x]["males"].append(y)
    t = tally(H, plan); print(f"PLAN: {t['eggs']:,.0f} eggs (goal {GOAL_EGGS:,}), pNOB {t['pnob']:.4f} (limit {pnob_min()}), age-3 {t['jack']:.2%}, {t['females']} females, {t['males']} males, {t['lots']} lots")
    if not made:
        m = simulate(H, K, plan); print(f"With one male in twelve dry: average {m['mean']:,.0f} eggs, 8 seasons in 10 between {m['p10']:,.0f} and {m['p90']:,.0f}; pNOB missed in {m['miss_pnob']:.1%}, age-3 limit in {m['miss_jack']:.1%}")
        m = simulate(H, K, plan, drop=False); print(f"  Same, if no female is ever left out: average {m['mean']:,.0f} eggs; pNOB missed in {m['miss_pnob']:.1%}")
    if a.scenarios: scenarios(H, K)
    write_book(a.out, gen, H, K, plan, made, outs); cache = calculated(a.out)
    if cache: write_book(a.out, gen, H, K, plan, made, outs, cache)
    else: print("LibreOffice not found: open the workbook in Excel and save it once before it goes to the shed.")
    print("Wrote", a.out)

if __name__ == "__main__": main()
