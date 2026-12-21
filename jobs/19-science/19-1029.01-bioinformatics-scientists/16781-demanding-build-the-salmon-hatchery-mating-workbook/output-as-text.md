# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## build\_mating\_workbook.py

[Open the file](output/build_mating_workbook.py) · Python code, 75 KB

```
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

… (the rest is in the original file)
```

## TRH\_2026\_mating\_plan\_memo.docx

[Open the file](output/TRH_2026_mating_plan_memo.docx) · Word document, 39 KB

**To:** Sandra Novak, Public Utility District No. 1 of Tolmick County **From:** Arthur Yang, Shilshole Fishery Genetics  
**Date:** 21 August 2026 **For:** Permit 27418, Condition C.7. Planned matings are on the PLAN tab of the workbook; every fish by disc and PIT tag is on the FISH tab.

**The plan meets every Part C limit but delivers 146,631 green eggs, 28,369 short of the 175,000 goal. No plan with these fish can reach the goal.** The 40 females cleared to spawn hold 174,258 eggs in all, and spawning every one would break the pNOB limit. At exactly pNOB 0.55 the most these fish can give is 149,738 eggs.

#### Decide or do before Tuesday

1.  **Tell your commissioners the goal will not be met.** Plan on about 105,000 yearlings instead of 125,000, at your usual survival. Trapping is closed, and a permit change takes at least 90 days (C.8). Even if all five fish in item 2 clear, the ceiling is 163,257 eggs.

2.  **Today, approve lab re-runs for five fish, and send us a new fin clip from each.** The fish are females 310 and 354, and males 325, 359 and 417. None has usable DNA of its own, so C.2 bars them and they are not in the plan. Re-runs of the saved clips asked for today are due Wednesday 26 August. The new clips matter because the saved half of each clip carries the same vial label and could repeat the same error. Hold these fish in the pond. Those that clear can join the plan from 1 September: run the script again after Day 1, and send the Service the revised plan.

3.  **Approve the leave-out rule.** About one male in twelve is dry. When a natural-origin male fails, pNOB falls, and the LOG tab tells the crew which hatchery female to leave out to recover it. In simulated seasons the rule gave 139,000 eggs on average, and between 133,000 and 146,600 in eight seasons out of ten. Without it, pNOB finished below 0.55 in about three seasons out of four. With it, about 1 season in 150 still fell short.

4.  **Pull 389, 390 and 445 from pond B.** They are not Tolmick fish. C.6 says remove them and do not release them in the basin.

5.  **File this memo and the plan with the Service before the first eggs are taken** (C.7).

#### What the plan delivers

| **Condition**                    | **Limit**             | **Plan**                              |
|----------------------------------|-----------------------|---------------------------------------|
| Green eggs (Operating Plan 4.1)  | Goal 175,000          | **146,631. Not met**                  |
| C.2 Origin from own genotype     | Every fish spawned    | **All 67 fish: 33 females, 34 males** |
| C.3 pNOB, for a run of 612       | 0.55 or more          | **0.5604**                            |
| C.4(a) Lots and males per female | 2 equal lots, 2 males | **66 lots, 2 males on every female**  |
| C.4(b) Lots per male             | 2 or fewer            | **2 or fewer**                        |
| C.4(c) Expected F of progeny     | Under 0.0625          | **Highest 0.0061**                    |
| C.5 Eggs from age-3 males        | 10% or less           | **8.82%**                             |

All 37 natural-origin fish that cleared are used. Seven hatchery females are left out, because no natural-origin male remains for them and any one of them would take pNOB below 0.55. The plan aims for 0.56 rather than 0.55, which costs about 3,100 eggs, so that losing one lot is not a breach. Every female has a named backup who is due to give milt that day. Backups are shared, and all are hatchery fish, so using one in place of a natural-origin male lowers pNOB.

**Why the goal and C.3 conflict.** Even if all five held fish clear, the best pNOB at 175,000 eggs is 0.518.

#### How origin was established

Origin comes from each fish’s genotype at 290 neutral markers, not from its clip. Six run-timing markers were left out of all origin and relatedness work. Of the 90 live fish, **45 are hatchery fish of this program, 37 are natural-origin, 3 are from other programs and 5 are not settled.**

- **Hatchery.** 40 match both parents of a recorded 2021 to 2023 cross, with no more than 2 markers out of line. Five of them (355, 384, 405, 426 and 449) are unclipped and were called natural at the trap. Frozen-milt lots were traced to the male the milt came from.

- **Hatchery, by inference.** Three vials from 2022 reached the lab empty. 337 and 464 match their mother only; their father is taken as 22-M-31. 410, 457 and 458 match no one but are clipped, Tolmick by DNA and full siblings. They are taken as 22-F-04 × 22-M-01, the only cross with neither parent typed.

- **Natural-origin.** Unclipped, Tolmick by DNA, and no parent among the 243 typed broodstock.

- **Other programs.** 389 and 390 are Kessling Hatchery spring Chinook. 445 is Lower Mainstem summer Chinook.

- **Not settled.** Vial 054 (fish 354) holds the DNA of fish 420. Vials 094 and 095 (310 and 325) look switched with each other: sex, clip and parentage all fit if they are exchanged. Vial 067 (359) is a mix of more than one fish. Vial 052 (417) read only 57% of markers.

- **A re-tagged fish.** 397 has the same genotype as 343, which was missing at the sort. It is one fish and is planned as 397.

#### How relatedness was established

Between two hatchery fish, F comes from family records of parents and grandparents (8 lots). In any pair with a natural-origin fish it is estimated from DNA (58 lots). First cousins have an expected F of exactly 0.0625, so they are refused. Of 1,680 possible pairings, 78 are barred.

#### How far to trust these calls

- **Parent matches: high.** The evidence for each pair is at least 10³⁶ to 1 against an unrelated fish.

- **Natural-origin: good, but it is a finding of no match.** It does not prove wild parents. The gap is an unclipped offspring of 22-F-04 × 22-M-01, which would look natural. No natural-origin fish is a sibling of the three known offspring, so this is unlikely. The weakest Tolmick assignment among them (305) still favors Tolmick by more than 10⁸ to 1.

- **Sibling calls from DNA: high. Cousin calls: weak.** We tested the method on the 243 past broodstock against their family records. At the 0.0625 cutoff it caught all 159 full-sibling pairs and 89 of 90 half-sibling pairs, and wrongly flagged 2% of unrelated pairs. It would miss about half of true first cousins. The plan therefore uses pairs with estimates near zero. A true cousin pair would score that low about 1 time in 30; a half-sibling pair, almost never.

- **Family records stop at grandparents.** Older ties, and ties among natural-origin ancestors, count as zero.

- **Egg numbers are estimates from fork length, not counts.** The plan makes no allowance for deaths in the pond after 17 August. Ages for 301, 307 and 408 rest on length (758 mm or longer), because their scales were unreadable. The NOTES tab lists every assumption.

## TRH\_2026\_mating\_workbook.xlsx

[Open the file](output/TRH_2026_mating_workbook.xlsx) · Excel workbook, 114 KB

**Sheet: LOOKUP**

| Which males can go on this female? |   |   |   |   |   |
|---|---|---|---|---|---|
| Type in the yellow boxes and press Enter. |   |   |   |   |   |
| Female disc tag |   | 352 | Natural female. 4,104 eggs, so two lots of about 2,052. |   |   |
| Spawn day, 1 to 4 |   | 1 | Tuesday 25 August. Crew lead S. Sorensen. |   |   |
| One male (optional) |   |   | Type a male's tag for a straight yes or no. |   |   |
| GO. 352 is on the plan for this day. Two equal lots, a different male on each. |   |   |   |   |   |
| Plan: 369 and 384.  Backup: 427.  Lots logged: 0 of 2. |   |   |   |   |   |
|   | Male | Answer | Why | Origin | Lots left |
| 1 | 369 | YES: PLANNED | Planned for her | Hatchery | 2 |
| 2 | 384 | YES: PLANNED | Planned for her | Hatchery | 2 |
| 3 | 427 | YES: BACKUP | Her named backup. Use him if a planned male is dry | Hatchery | 2 |
| 4 | 326 | YES: SPARE | Spare hatchery male. Check pNOB in the LOG after you use him | Hatchery | 2 |
| 5 | 459 | YES: SPARE | Spare hatchery male. Check pNOB in the LOG after you use him | Hatchery | 2 |
| 6 | 470 | YES: SPARE | Spare hatchery male. Check pNOB in the LOG after you use him | Hatchery | 2 |
| 7 | 327 | YES: SPARE | Spare hatchery male. Check pNOB in the LOG after you use him | Hatchery | 2 |
| 8 | 363 | YES: SPARE | Spare hatchery male. Check pNOB in the LOG after you use him | Hatchery | 2 |
| 9 | 448 | ONLY IF STUCK | Kept for 388 and 397 on 25 August. Use only if no one else is left | Natural | 2 |
| 10 | 458 | ONLY IF STUCK | Kept for 392 and 442 on 25 August. Use only if no one else is left | Hatchery | 2 |
| 11 | 468 | ONLY IF STUCK | Kept for 305 and 368 on 8 September. Use only if no one else is left | Natural, age 3 | 2 |
| 12 | 443 | ONLY IF STUCK | Kept for 380 and 465 on 25 August. Use only if no one else is left | Natural | 2 |
| 13 | 333 | ONLY IF STUCK | Kept for 319 and 426 on 15 September. Use only if no one else is left | Natural | 2 |
| 14 | 431 | ONLY IF STUCK | Kept for 380 and 388 on 25 August. Use only if no one else is left | Natural | 2 |
| 15 | 398 | ONLY IF STUCK | Kept for 397 and 465 on 25 August. Use only if no one else is left | Natural | 2 |
|   | 301 | NO | Not due to give milt until 1 September | Natural | 2 |
|   | 307 | NO | Not due to give milt until 8 September | Natural | 2 |
|   | 312 | NO | Not due to give milt until 1 September | Hatchery | 2 |
|   | 322 | NO | Not due to give milt until 1 September | Natural | 2 |
|   | 325 | NO | On hold. Vials TR26-094 and TR26-095 look switched: the DNA filed under this male is from a female. Do not use | Not settled | 0 |
|   | 341 | NO | Not due to give milt until 1 September | Natural | 2 |
|   | 346 | NO | Not due to give milt until 1 September | Natural | 2 |
|   | 347 | NO | Not due to give milt until 8 September | Natural | 2 |
|   | 353 | NO | Not due to give milt until 1 September | Hatchery | 2 |
|   | 359 | NO | On hold. Vial TR26-067 holds DNA from more than one fish (77% of markers show two alleles; normal is about 43%). Do not use | Not settled | 0 |
|   | 370 | NO | Not due to give milt until 8 September | Hatchery | 2 |
|   | 374 | NO | Not due to give milt until 1 September | Hatchery, age 3 | 2 |
|   | 375 | NO | Not due to give milt until 8 September | Hatchery | 2 |
|   | 378 | NO | May be related by DNA. F would be 0.0663; must be under 0.0625 | Hatchery | 2 |
|   | 387 | NO | Not due to give milt until 1 September | Hatchery | 2 |
|   | 395 | NO | Not due to give milt until 1 September | Hatchery, age 3 | 2 |
|   | 406 | NO | Not due to give milt until 1 September | Natural | 2 |
|   | 408 | NO | Not due to give milt until 8 September | Natural | 2 |
|   | 417 | NO | On hold. Vial TR26-052 gave too little DNA: only 57% of markers read. Do not use | Not settled | 0 |
|   | 418 | NO | Not due to give milt until 1 September | Natural | 2 |
|   | 420 | NO | Not due to give milt until 8 September | Natural | 2 |
|   | 437 | NO | Not due to give milt until 1 September | Natural, age 3 | 2 |
|   | 438 | NO | Not due to give milt until 1 September | Natural | 2 |
|   | 439 | NO | Not due to give milt until 1 September | Natural, age 3 | 2 |
|   | 445 | NO | Not a Tolmick fish. Lower Mainstem summer Chinook. Do not use | Other program | 0 |
|   | 449 | NO | Not due to give milt until 1 September | Hatchery | 2 |
|   | 456 | NO | Not due to give milt until 1 September | Hatchery | 2 |
|   | 464 | NO | Not due to give milt until 1 September | Hatchery | 2 |
|   | 466 | NO | Not due to give milt until 8 September | Hatchery | 2 |
|   | 472 | NO | Not due to give milt until 1 September | Hatchery, age 3 | 2 |
|   | 479 | NO | Not due to give milt until 1 September | Hatchery | 2 |

**Sheet: PLAN**

| 2026 season plan by spawn day |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Disc tags. Two equal lots from each female: one to male 1, one to male 2. Use the backup if either is dry. F is the expected inbreeding of the progeny; 0.000 means no sign of a family tie. Status updates from the LOG. |   |   |   |   |   |   |   |   |   |   |   |
| Permit 27418, Part C |   |   |   | This plan |   | Limit |   |   |   |   |   |
| Green eggs |   |   |   | 146,631 |   | Goal 175,000. NOT MET |   |   |   |   |   |
| C.3  pNOB |   |   |   | 0.5604 |   | 0.55 or more |   |   |   |   |   |
| C.4(a)  Lots, females |   |   |   | 66 lots, 33 females |   | 2 lots, 2 males each |   |   |   |   |   |
| C.4(b)  Most lots by one male |   |   |   | 2 |   | 2 or fewer |   |   |   |   |   |
| C.4(c)  Highest expected F of any lot |   |   |   | 0.0061 |   | Under 0.0625 |   |   |   |   |   |
| C.5  Eggs from age-3 males |   |   |   | 8.82% |   | 10% or less |   |   |   |   |   |
| Day 1: Tuesday 25 August. Crew lead S. Sorensen. 7 females, 32,802 eggs. |   |   |   |   |   |   |   |   |   |   |   |
| Female | Male 1 | Male 2 | Backup | Eggs | Female origin | Male 1 origin | Male 2 origin | Backup origin | F, lot 1 | F, lot 2 | Status |
| 352 | 369 | 384 | 427 | 4104 | Natural | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 380 | 431 | 443 | 384 | 4372 | Natural | Natural | Natural | Hatchery | 0 | 0 |   |
| 388 | 448 | 431 | 427 | 5078 | Hatchery | Natural | Natural | Hatchery | 0 | 0.0039 |   |
| 392 | 327 | 458 | 427 | 3947 | Natural | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 397 | 398 | 448 | 327 | 5436 | Hatchery | Natural | Natural | Hatchery | 0 | 0 |   |
| 442 | 369 | 458 | 326 | 4395 | Hatchery | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 465 | 398 | 443 | 427 | 5470 | Hatchery | Natural | Natural | Hatchery | 0 | 0 |   |
| Day 2: Tuesday 1 September. Crew lead S. Sorensen. 11 females, 48,253 eggs. |   |   |   |   |   |   |   |   |   |   |   |
| Female | Male 1 | Male 2 | Backup | Eggs | Female origin | Male 1 origin | Male 2 origin | Backup origin | F, lot 1 | F, lot 2 | Status |
| 304 | 378 | 464 | 326 | 3756 | Natural | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 308 | 406 | 346 | 470 | 5593 | Hatchery | Natural | Natural | Hatchery | 0 | 0.0061 |   |
| 316 | 353 | 387 | 363 | 4148 | Natural | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 351 | 378 | 449 | 459 | 3868 | Natural | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 355 | 341 | 322 | 459 | 5683 | Hatchery | Natural | Natural | Hatchery | 0.002 | 0.0028 |   |
| 365 | 387 | 479 | 470 | 4014 | Natural | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 413 | 449 | 464 | 459 | 3992 | Natural | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 416 | 353 | 479 | 363 | 3936 | Natural | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 423 | 346 | 418 | 459 | 4630 | Hatchery | Natural | Natural | Hatchery | 0 | 0 |   |
| 455 | 322 | 341 | 470 | 4305 | Natural | Natural | Natural | Hatchery | 0 | 0.0012 |   |
| 477 | 406 | 418 | 470 | 4328 | Hatchery | Natural | Natural | Hatchery | 0 | 0 |   |
| Day 3: Tuesday 8 September. Crew lead B. Day. 11 females, 47,897 eggs. |   |   |   |   |   |   |   |   |   |   |   |
| Female | Male 1 | Male 2 | Backup | Eggs | Female origin | Male 1 origin | Male 2 origin | Backup origin | F, lot 1 | F, lot 2 | Status |
| 303 | 301 | 347 | 363 | 5011 | Hatchery | Natural | Natural | Hatchery | 0 | 0 |   |
| 305 | 347 | 468 | 427 | 4608 | Natural | Natural | Natural, age 3 | Hatchery | 0 | 0 |   |
| 317 | 301 | 420 | 363 | 4496 | Hatchery | Natural | Natural | Hatchery | 0 | 0 |   |
| 368 | 408 | 468 | 470 | 4160 | Natural | Natural | Natural, age 3 | Hatchery | 0 | 0 |   |
| 376 | 408 | 466 | 363 | 4272 | Natural | Natural | Hatchery | Hatchery | 0 | 0 |   |
| 382 | 439 | 466 | 470 | 4148 | Natural | Natural, age 3 | Hatchery | Hatchery | 0 | 0 |   |
| 410 | 307 | 437 | 427 | 4216 | Hatchery | Natural | Natural, age 3 | Hatchery | 0 | 0 |   |
| 447 | 375 | 456 | 427 | 4182 | Hatchery | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 462 | 375 | 456 | 470 | 4059 | Hatchery | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 469 | 420 | 439 | 470 | 4305 | Natural | Natural | Natural, age 3 | Hatchery | 0 | 0 |   |
| 478 | 307 | 437 | 427 | 4440 | Natural | Natural | Natural, age 3 | Hatchery | 0 | 0 |   |
| Day 4: Tuesday 15 September. Crew lead S. Sorensen. 4 females, 17,679 eggs. |   |   |   |   |   |   |   |   |   |   |   |
| Female | Male 1 | Male 2 | Backup | Eggs | Female origin | Male 1 origin | Male 2 origin | Backup origin | F, lot 1 | F, lot 2 | Status |
| 319 | 333 | 438 | 459 | 4249 | Natural | Natural | Natural | Hatchery | 0 | 0 |   |
| 337 | 312 | 370 | 459 | 4305 | Hatchery | Hatchery | Hatchery | Hatchery | 0 | 0 |   |
| 426 | 333 | 438 | 459 | 5201 | Hatchery | Natural | Natural | Hatchery | 0 | 0 |   |
| 451 | 312 | 370 | 459 | 3924 | Natural | Hatchery | Hatchery | Hatchery | 0 | 0 |   |

**Sheet: LOG**

| Log of lots made, and the season so far |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line for each lot, two lines for each female. Enter it before the milt goes on. Season figures use the egg estimate from fork length. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Season figures |   |   |   | So far | If the rest goes to plan | Permit limit or goal | Where it is heading |   | FISH NOT USED<br>Type the disc tag of any male who is dry, watery or dead, and any female who has died or is being left out.<br>Do not enter males here just because they have been spawned. The log covers that. |   |   | IF pNOB SLIPS<br>Hatchery females in the order to leave them out. Each one left out raises the natural-origin share. Only act on this when the red message at left says so, and then type her tag under FISH NOT USED.<br>The last column is the season pNOB if she and everyone above her are left out. |   |   |   |
| Green eggs |   |   |   | 0 | 146631 | Goal 175,000 | Short of the goal by 28,369 |   |   |   |   |   |   |   |   |
| C.3  pNOB, natural-origin share |   |   |   |   | 0.5604 | 0.55 or more | OK |   |   |   |   |   |   |   |   |
| C.5  Eggs from age-3 males |   |   |   |   | 0.0882 | 10% or less | OK |   |   |   |   |   |   |   |   |
| C.4(b)  Most lots by one male |   |   |   | 0 |   | 2 or fewer | OK |   |   |   |   |   |   |   |   |
| C.4(c)  Lots with F too high |   |   |   | 0 |   | None | OK |   |   |   |   |   |   |   |   |
| C.4(a)  Females with only one lot |   |   |   | 0 |   | None | OK |   |   |   |   |   |   |   |   |
| On track. No female needs to be left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Day | Female | Male | Eggs in lot | Check |   |   | Notes | Disc tag | What happened | What to do | Order | Female | Day | Now |
| 1 |   |   |   |   |   |   |   |   |   |   |   | 1 | 337 | 15 September | Keep |
| 2 |   |   |   |   |   |   |   |   |   |   |   | 2 | 462 | 8 September | Keep |
| 3 |   |   |   |   |   |   |   |   |   |   |   | 3 | 447 | 8 September | Keep |
| 4 |   |   |   |   |   |   |   |   |   |   |   | 4 | 442 | 25 August | Keep |
| 5 |   |   |   |   |   |   |   |   |   |   |   | 5 | 426 | 15 September | Keep |
| 6 |   |   |   |   |   |   |   |   |   |   |   | 6 | 410 | 8 September | Keep |
| 7 |   |   |   |   |   |   |   |   |   |   |   | 7 | 317 | 8 September | Keep |
| 8 |   |   |   |   |   |   |   |   |   |   |   | 8 | 303 | 8 September | Keep |
| 9 |   |   |   |   |   |   |   |   |   |   |   | 9 | 477 | 1 September | Keep |
| 10 |   |   |   |   |   |   |   |   |   |   |   | 10 | 423 | 1 September | Keep |
| 11 |   |   |   |   |   |   |   |   |   |   |   | 11 | 308 | 1 September | Keep |
| 12 |   |   |   |   |   |   |   |   |   |   |   | 12 | 355 | 1 September | Keep |
| 13 |   |   |   |   |   |   |   |   |   |   |   | 13 | 388 | 25 August | Keep |
| 14 |   |   |   |   |   |   |   |   |   |   |   | 14 | 397 | 25 August | Keep |
| 15 |   |   |   |   |   |   |   |   |   |   |   | 15 | 465 | 25 August | Keep |
| 16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 31 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 32 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 33 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 34 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 35 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 36 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 37 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 38 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 39 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 40 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 41 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 42 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 43 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 44 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 45 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 46 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 47 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 48 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 49 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (51 more rows and more columns in the original file)

**Sheet: FISH**

| Every fish on the 17 August sort sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Filter with the arrows. First day is the day a female is projected to be ripe, or the first day a male should give milt. Age is from scales; where the scale was unreadable, from parentage. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Disc tag | PIT tag | Sex | Origin | In the plan? | Where it is used, or why it is not in the plan | If it is not spawned | First day | Eggs | Fork length mm | Age | Origin called at trap | Clip | DNA vial | How the origin was established |
| 301 | 3DD.003D9E7DAC | Male | Natural | Yes | Day 3, 8 September, on 303 and 317 | Return alive above the weir before 22 September | 1 September |   | 781 | Unread | Natural | Unclipped | TR26-004 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^17 times more likely than the next collection); unclipped |
| 303 | 3DD.003D137579 | Female | Hatchery | Yes | Day 3, 8 September, with 301 and 347 | May go under the Surplus Agreement | 8 September | 5011 | 834 | 5 | Hatchery | Clipped | TR26-023 | Program fish. Parents 21-F-10 x 21-M-06: both parents matched (LOD 42, 0 of 271 markers misfit) |
| 304 | 3DD.003DC83729 | Female | Natural | Yes | Day 2, 1 September, with 378 and 464 | Return alive above the weir before 22 September | 1 September | 3756 | 722 | 4 | Natural | Unclipped | TR26-075 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^19 times more likely than the next collection); unclipped |
| 305 | 3DD.003D3A9E68 | Female | Natural | Yes | Day 3, 8 September, with 347 and 468 | Return alive above the weir before 22 September | 8 September | 4608 | 798 | 4 | Natural | Unclipped | TR26-022 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^9 times more likely than the next collection); unclipped |
| 307 | 3DD.003D88E7EF | Male | Natural | Yes | Day 3, 8 September, on 478 and 410 | Return alive above the weir before 22 September | 8 September |   | 861 | Unread | Natural | Unclipped | TR26-027 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^18 times more likely than the next collection); unclipped |
| 308 | 3DD.003D7AC86A | Female | Hatchery | Yes | Day 2, 1 September, with 406 and 346 | May go under the Surplus Agreement | 1 September | 5593 | 886 | 5 | Hatchery | Clipped | TR26-103 | Program fish. Parents 21-F-32 x 21-M-21: both parents matched (LOD 42, 0 of 274 markers misfit) |
| 310 | 3DD.003DA91391 | Female | Not settled | No: on hold | Vials TR26-094 and TR26-095 look switched: the DNA filed under this female is from a male. No usable DNA of its own, so C.2 bars it until a re-run is back | Keep until the lab settles it. If natural and not spawned, return before 22 September | 8 September | 4249 | 766 | 4 | Natural | Unclipped | TR26-094 | Vials TR26-094 and TR26-095 look switched: the DNA filed under this female is from a male |
| 312 | 3DD.003D15EA92 | Male | Hatchery | Yes | Day 4, 15 September, on 451 and 337 | May go under the Surplus Agreement | 1 September |   | 836 | 5 | Hatchery | Clipped | TR26-070 | Program fish. Parents 21-F-30 x 21-M-05: both parents matched (LOD 38, 1 of 286 markers misfit) |
| 316 | 3DD.003D4BE658 | Female | Natural | Yes | Day 2, 1 September, with 353 and 387 | Return alive above the weir before 22 September | 1 September | 4148 | 757 | 4 | Natural | Unclipped | TR26-091 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^14 times more likely than the next collection); unclipped |
| 317 | 3DD.003D94B561 | Female | Hatchery | Yes | Day 3, 8 September, with 301 and 420 | May go under the Surplus Agreement | 8 September | 4496 | 788 | 4 | Hatchery | Clipped | TR26-071 | Program fish. Parents 22-F-05 x 22-M-11: both parents matched (LOD 39, 0 of 283 markers misfit) |
| 319 | 3DD.003D5B7494 | Female | Natural | Yes | Day 4, 15 September, with 333 and 438 | Return alive above the weir before 22 September | 15 September | 4249 | 766 | 4 | Natural | Unclipped | TR26-017 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^10 times more likely than the next collection); unclipped |
| 320 | 3DD.003D3DADB9 | Female | Hatchery | No | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5450; the limit is 0.55 | May go under the Surplus Agreement | 1 September | 4148 | 757 | 4 | Hatchery | Clipped | TR26-078 | Program fish. Parents 22-F-23 x 22-M-41: both parents matched (LOD 45, 0 of 288 markers misfit) |
| 322 | 3DD.003D2D1A34 | Male | Natural | Yes | Day 2, 1 September, on 355 and 455 | Return alive above the weir before 22 September | 1 September |   | 717 | 4 | Natural | Unclipped | TR26-038 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^15 times more likely than the next collection); unclipped |
| 325 | 3DD.003D973671 | Male | Not settled | No: on hold | Vials TR26-094 and TR26-095 look switched: the DNA filed under this male is from a female. No usable DNA of its own, so C.2 bars it until a re-run is back | Keep until the lab settles it. If natural and not spawned, return before 22 September | 25 August |   | 769 | 4 | Hatchery | Clipped | TR26-095 | Vials TR26-094 and TR26-095 look switched: the DNA filed under this male is from a female |
| 326 | 3DD.003D20906A | Male | Hatchery | Backup only | Every lot has a male. Backup for 442 on 25 August; 304 on 1 September | May go under the Surplus Agreement | 25 August |   | 836 | 5 | Hatchery | Clipped | TR26-059 | Program fish. Parents 21-F-15 x 21-M-14: both parents matched (LOD 43, 0 of 284 markers misfit) |
| 327 | 3DD.003DF9EF10 | Male | Hatchery | Yes | Day 1, 25 August, on 392 | May go under the Surplus Agreement | 25 August |   | 768 | 4 | Hatchery | Clipped | TR26-055 | Program fish. Parents 22-F-23 x 22-M-41: both parents matched (LOD 46, 0 of 284 markers misfit) |
| 333 | 3DD.003D1545EB | Male | Natural | Yes | Day 4, 15 September, on 319 and 426 | Return alive above the weir before 22 September | 25 August |   | 748 | 4 | Natural | Unclipped | TR26-020 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^12 times more likely than the next collection); unclipped |
| 337 | 3DD.003D6DB438 | Female | Hatchery | Yes | Day 4, 15 September, with 312 and 370 | May go under the Surplus Agreement | 15 September | 4305 | 771 | 4 | Hatchery | Clipped | TR26-012 | Program fish. Parents 22-F-13 x 22-M-31: one parent matched (LOD 15); the other, 22-M-31, was never genotyped |
| 341 | 3DD.003D9EEE9F | Male | Natural | Yes | Day 2, 1 September, on 355 and 455 | Return alive above the weir before 22 September | 1 September |   | 760 | 4 | Natural | Unclipped | TR26-051 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^14 times more likely than the next collection); unclipped |
| 345 | 3DD.003D02E0A6 | Female | Hatchery | No | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5469; the limit is 0.55 | May go under the Surplus Agreement | 8 September | 3622 | 710 | 4 | Hatchery | Clipped | TR26-068 | Program fish. Parents 22-F-10 x 21-M-14: both parents matched (LOD 42, 2 of 287 markers misfit) |
| 346 | 3DD.003DAED462 | Male | Natural | Yes | Day 2, 1 September, on 308 and 423 | Return alive above the weir before 22 September | 1 September |   | 794 | 4 | Natural | Unclipped | TR26-043 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^17 times more likely than the next collection); unclipped |
| 347 | 3DD.003DFF2389 | Male | Natural | Yes | Day 3, 8 September, on 305 and 303 | Return alive above the weir before 22 September | 8 September |   | 754 | 4 | Natural | Unclipped | TR26-034 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^15 times more likely than the next collection); unclipped |
| 351 | 3DD.003D001F2E | Female | Natural | Yes | Day 2, 1 September, with 378 and 449 | Return alive above the weir before 22 September | 1 September | 3868 | 732 | 4 | Natural | Unclipped | TR26-080 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^20 times more likely than the next collection); unclipped |
| 352 | 3DD.003D554E3E | Female | Natural | Yes | Day 1, 25 August, with 369 and 384 | Return alive above the weir before 22 September | 25 August | 4104 | 753 | 4 | Natural | Unclipped | TR26-093 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^11 times more likely than the next collection); unclipped |
| 353 | 3DD.003D2DA26F | Male | Hatchery | Yes | Day 2, 1 September, on 316 and 416 | May go under the Surplus Agreement | 1 September |   | 739 | 4 | Hatchery | Clipped | TR26-049 | Program fish. Parents 22-F-24 x 22-M-41: both parents matched (LOD 46, 1 of 287 markers misfit) |
| 354 | 3DD.003DA6CF43 | Female | Not settled | No: on hold | Vial TR26-054 holds the DNA of fish 420, not this fish. No usable DNA of its own, so C.2 bars it until a re-run is back | Keep until the lab settles it. If natural and not spawned, return before 22 September | 1 September | 3980 | 742 | 4 | Natural | Unclipped | TR26-054 | Vial TR26-054 holds the DNA of fish 420, not this fish |
| 355 | 3DD.003DE6DF9C | Female | Hatchery | Yes | Day 2, 1 September, with 341 and 322 | May go under the Surplus Agreement | 1 September | 5683 | 894 | 5 | Natural | Unclipped | TR26-066 | Program fish. Parents 21-F-21 x 21-M-18: both parents matched (LOD 48, 0 of 283 markers misfit) |
| 359 | 3DD.003DA10DC9 | Male | Not settled | No: on hold | Vial TR26-067 holds DNA from more than one fish (77% of markers show two alleles; normal is about 43%). No usable DNA of its own, so C.2 bars it until a re-run is back | Keep until the lab settles it. If natural and not spawned, return before 22 September | 1 September |   | 790 | 4 | Natural | Unclipped | TR26-067 | Vial TR26-067 holds DNA from more than one fish (77% of markers show two alleles; normal is about 43%) |
| 363 | 3DD.003DABCB77 | Male | Hatchery | Backup only | Every lot has a male. Backup for 316 and 416 on 1 September; 376, 303 and 317 on 8 September | May go under the Surplus Agreement | 25 August |   | 773 | 4 | Hatchery | Clipped | TR26-008 | Program fish. Parents 22-F-39 x 22-M-22: both parents matched (LOD 48, 1 of 287 markers misfit) |
| 365 | 3DD.003D47D99B | Female | Natural | Yes | Day 2, 1 September, with 387 and 479 | Return alive above the weir before 22 September | 1 September | 4014 | 745 | 4 | Natural | Unclipped | TR26-046 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^18 times more likely than the next collection); unclipped |
| 368 | 3DD.003D6511B7 | Female | Natural | Yes | Day 3, 8 September, with 408 and 468 | Return alive above the weir before 22 September | 8 September | 4160 | 758 | 4 | Natural | Unclipped | TR26-097 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^12 times more likely than the next collection); unclipped |
| 369 | 3DD.003D205051 | Male | Hatchery | Yes | Day 1, 25 August, on 352 and 442 | May go under the Surplus Agreement | 25 August |   | 873 | 5 | Hatchery | Clipped | TR26-048 | Program fish. Parents 21-F-09 x 21-M-17: both parents matched (LOD 47, 0 of 280 markers misfit) |
| 370 | 3DD.003D1B17FE | Male | Hatchery | Yes | Day 4, 15 September, on 451 and 337 | May go under the Surplus Agreement | 8 September |   | 748 | 4 | Hatchery | Clipped | TR26-031 | Program fish. Parents 22-F-24 x 22-M-41: both parents matched (LOD 45, 1 of 287 markers misfit) |
| 371 | 3DD.003D238D5B | Female | Hatchery | No | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5463; the limit is 0.55 | May go under the Surplus Agreement | 8 September | 3768 | 723 | 4 | Hatchery | Clipped | TR26-060 | Program fish. Parents 22-F-17 x 22-M-29: both parents matched (LOD 44, 0 of 275 markers misfit) |
| 373 | 3DD.003DE6E9A0 | Female | Hatchery | No | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5458; the limit is 0.55 | May go under the Surplus Agreement | 25 August | 3924 | 737 | 4 | Hatchery | Clipped | TR26-069 | Program fish. Parents 22-F-34 x 22-M-33: both parents matched (LOD 50, 0 of 287 markers misfit) |
| 374 | 3DD.003D4D55A4 | Male | Hatchery, age 3 | No | Age 3. Age-3 males already take 8.8% of the eggs; the limit is 10% | May go under the Surplus Agreement | 1 September |   | 559 | 3 | Hatchery | Clipped | TR26-063 | Program fish. Parents 23-F-38 x 23-M-29: both parents matched (LOD 45, 0 of 274 markers misfit) |
| 375 | 3DD.003D324A9D | Male | Hatchery | Yes | Day 3, 8 September, on 447 and 462 | May go under the Surplus Agreement | 8 September |   | 723 | 4 | Hatchery | Clipped | TR26-058 | Program fish. Parents 22-F-26 x 22-M-04: both parents matched (LOD 45, 0 of 284 markers misfit) |
| 376 | 3DD.003D202AF5 | Female | Natural | Yes | Day 3, 8 September, with 408 and 466 | Return alive above the weir before 22 September | 8 September | 4272 | 768 | 4 | Natural | Unclipped | TR26-079 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^18 times more likely than the next collection); unclipped |
| 378 | 3DD.003D020A29 | Male | Hatchery | Yes | Day 2, 1 September, on 304 and 351 | May go under the Surplus Agreement | 1 September |   | 862 | 5 | Hatchery | Clipped | TR26-062 | Program fish. Parents 21-F-10 x 21-M-06: both parents matched (LOD 36, 1 of 285 markers misfit) |
| 380 | 3DD.003D33D5E2 | Female | Natural | Yes | Day 1, 25 August, with 431 and 443 | Return alive above the weir before 22 September | 25 August | 4372 | 777 | 4 | Natural | Unclipped | TR26-074 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^19 times more likely than the next collection); unclipped |
| 382 | 3DD.003DE2B658 | Female | Natural | Yes | Day 3, 8 September, with 439 and 466 | Return alive above the weir before 22 September | 8 September | 4148 | 757 | 4 | Natural | Unclipped | TR26-065 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^16 times more likely than the next collection); unclipped |
| 384 | 3DD.003D9E5CFA | Male | Hatchery | Yes | Day 1, 25 August, on 352 | May go under the Surplus Agreement | 25 August |   | 754 | 4 | Natural | Unclipped | TR26-002 | Program fish. Parents 22-F-30 x 22-M-23: both parents matched (LOD 45, 0 of 288 markers misfit) |
| 387 | 3DD.003DEB7438 | Male | Hatchery | Yes | Day 2, 1 September, on 316 and 365 | May go under the Surplus Agreement | 1 September |   | 850 | 5 | Hatchery | Clipped | TR26-076 | Program fish. Parents 21-F-27 x 21-M-34: both parents matched (LOD 45, 0 of 276 markers misfit) |
| 388 | 3DD.003D08270A | Female | Hatchery | Yes | Day 1, 25 August, with 448 and 431 | May go under the Surplus Agreement | 25 August | 5078 | 840 | 5 | Hatchery | Clipped | TR26-085 | Program fish. Parents 21-F-06 x 21-M-33: both parents matched (LOD 44, 1 of 274 markers misfit) |
| 389 | 3DD.003D02FF97 | Female | Other program | No: never | Not a Tolmick fish. Kessling Hatchery spring Chinook (10^11 times more likely than Tolmick); no parents in our records | Remove. Do not release in the Tolmick basin | 1 September | 4395 | 779 | 4 | Hatchery | Clipped | TR26-028 | Kessling Hatchery spring Chinook (10^11 times more likely than Tolmick); no parents in our records |
| 390 | 3DD.003DD5A60B | Female | Other program | No: never | Not a Tolmick fish. Kessling Hatchery spring Chinook (10^16 times more likely than Tolmick); no parents in our records | Remove. Do not release in the Tolmick basin | 1 September | 3992 | 743 | 4 | Hatchery | Clipped | TR26-072 | Kessling Hatchery spring Chinook (10^16 times more likely than Tolmick); no parents in our records |
| 392 | 3DD.003D3E9801 | Female | Natural | Yes | Day 1, 25 August, with 327 and 458 | Return alive above the weir before 22 September | 25 August | 3947 | 739 | 4 | Natural | Unclipped | TR26-081 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^18 times more likely than the next collection); unclipped |
| 395 | 3DD.003DDBF06E | Male | Hatchery, age 3 | No | Age 3. Age-3 males already take 8.8% of the eggs; the limit is 10% | May go under the Surplus Agreement | 1 September |   | 488 | 3 | Hatchery | Clipped | TR26-056 | Program fish. Parents 23-F-23 x 23-M-06: both parents matched (LOD 49, 2 of 287 markers misfit) |
| 397 | 3DD.003DC154A9 | Female | Hatchery | Yes | Day 1, 25 August, with 398 and 448 | May go under the Surplus Agreement | 25 August | 5436 | 872 | 5 | Hatchery | Clipped | TR26-090 | Program fish. Parents 21-F-14 x 21-M-14: both parents matched (LOD 40, 0 of 276 markers misfit) |
| 398 | 3DD.003DE02834 | Male | Natural | Yes | Day 1, 25 August, on 397 and 465 | Return alive above the weir before 22 September | 25 August |   | 892 | 5 | Natural | Unclipped | TR26-087 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^19 times more likely than the next collection); unclipped |
| 405 | 3DD.003D39951E | Female | Hatchery | No | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5446; the limit is 0.55 | May go under the Surplus Agreement | 25 August | 4249 | 766 | 4 | Natural | Unclipped | TR26-088 | Program fish. Parents 22-F-28 x 22-M-32: both parents matched (LOD 48, 0 of 284 markers misfit) |
| 406 | 3DD.003DEE226F | Male | Natural | Yes | Day 2, 1 September, on 308 and 477 | Return alive above the weir before 22 September | 1 September |   | 752 | 4 | Natural | Unclipped | TR26-064 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^11 times more likely than the next collection); unclipped |
| 408 | 3DD.003D87631F | Male | Natural | Yes | Day 3, 8 September, on 368 and 376 | Return alive above the weir before 22 September | 8 September |   | 758 | Unread | Natural | Unclipped | TR26-011 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^18 times more likely than the next collection); unclipped |
| 409 | 3DD.003D8FF1DD | Female | Hatchery | No | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5455; the limit is 0.55 | May go under the Surplus Agreement | 1 September | 3992 | 743 | 4 | Hatchery | Clipped | TR26-041 | Program fish. Parents 22-F-05 x 21-M-14: both parents matched (LOD 46, 0 of 285 markers misfit) |
| 410 | 3DD.003D2844B2 | Female | Hatchery | Yes | Day 3, 8 September, with 307 and 437 | May go under the Surplus Agreement | 8 September | 4216 | 763 | 4 | Hatchery | Clipped | TR26-036 | Program fish. Parents 22-F-04 x 22-M-01: full sibling of 457, 458 by DNA; 22-F-04 x 22-M-01 is the only recorded cross with neither parent genotyped |
| 413 | 3DD.003DBE2A49 | Female | Natural | Yes | Day 2, 1 September, with 449 and 464 | Return alive above the weir before 22 September | 1 September | 3992 | 743 | 4 | Natural | Unclipped | TR26-015 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^17 times more likely than the next collection); unclipped |
| 416 | 3DD.003D2937B0 | Female | Natural | Yes | Day 2, 1 September, with 353 and 479 | Return alive above the weir before 22 September | 1 September | 3936 | 738 | 4 | Natural | Unclipped | TR26-096 | No parent among the program's 243 genotyped broodstock; Tolmick by DNA (10^15 times more likely than the next collection); unclipped |

… (33 more rows in the original file)

**Sheet: NOTES**

| How to use this workbook, and what it assumes |   |
|---|---|
| On a spawn morning |   |
| 1 | LOOKUP: type the female's disc tag and the spawn day (1 to 4) in the yellow boxes. Males who can go on her are at the top, best first. The rest are below in tag order, each with the reason. |
| 2 | LOG: enter each lot BEFORE the milt goes on the eggs: day, female, male. One line for each lot, so two lines for each female. If it says STOP, do not make that lot. |
| 3 | LOG, 'Fish not used': type the tag of any male who is dry, watery or dead, and any female who dies or is left out. LOOKUP, PLAN and the season figures all adjust. |
| 4 | If projected pNOB falls below the limit, the LOG says which hatchery females to leave out, and in what order. |
| 5 | Only yellow boxes can be typed in. There are no macros and no password. Save the file after every female. |
| Assumptions |   |
| 1 | C.2. A fish is planned only if its own DNA settles its origin. 310, 325, 354, 359 and 417 do not pass, so they are not in the plan and LOOKUP will refuse them. |
| 2 | Natural-origin means: unclipped, Tolmick by DNA, and no parent among the 243 genotyped broodstock spawned here in 2021 to 2023. It is a finding of no match, not direct proof of wild parents. |
| 3 | The adipose clip was not trusted. 355, 384, 405, 426 and 449 are unclipped but both parents are in our hatchery records, so they count as hatchery fish. |
| 4 | 410, 457 and 458 are clipped, Tolmick by DNA and full siblings, but match no parent on file. We take them as 22-F-04 x 22-M-01, the only recorded cross with neither parent genotyped. |
| 5 | 337 and 464 match 22-F-13 and no genotyped male she was crossed with. We take the father as 22-M-31, whose vial was empty. |
| 6 | Fish 397 is the fish first tagged 343: the two vials hold the same genotype, 343 was not seen at the sort, and 397 was netted without tags. Use 397. |
| 7 | Relatedness between two hatchery fish comes from family records: parents and grandparents. Frozen-milt lots were traced to the male the straws came from. Ancestors with no record count as unrelated. |
| 8 | Relatedness in any pair with a natural-origin fish comes from DNA. An estimate of 0.0625 or more is treated as too close. Full and half siblings are nearly always caught; first cousins are missed about half the time, so the plan favors pairs with estimates near zero. |
| 9 | First cousins have an expected F of exactly 0.0625. The permit bars 0.0625 or higher, so cousins are refused. |
| 10 | 301, 307 and 408 have no readable scale. At 758 mm or longer they are counted as older than age 3; the age-3 males are 488 to 559 mm. |
| 11 | The plan aims for pNOB 0.56 and 9% from age-3 males, not the limits themselves (0.55 and 10%), so one small slip is not a breach. |
| 12 | Eggs are estimated from fork length (Operating Plan 4.3) and split exactly in half. They are not counts. Use the same estimate in the LOG so the figures stay comparable. |
| 13 | Each female is spawned on her projected day or not at all. Each male is used on one day only, on or after the day he is due to give milt. |
| 14 | Pond deaths after the sort are not allowed for. About one male in twelve is expected to be dry. |
| 15 | In the season projection, a planned male marked 'not used' is assumed to be replaced by a hatchery male until the new lot is logged. |
| 16 | A female with one lot logged whose day has passed is counted as it stands. The LOG shows her under C.4(a). |

**Sheet: Data** (hidden)

| tag | sex | ok | nor | jack | day | eggs | origin | why not | index | on plan | role |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 301 | M | 1 | 1 | 0 | 2 | 0 | Natural |   | 1 | 1 | Day 3, 8 September, on 303 and 317 |
| 303 | F | 1 | 0 | 0 | 3 | 5011 | Hatchery |   | 1 | 1 | Day 3, 8 September, with 301 and 347 |
| 304 | F | 1 | 1 | 0 | 2 | 3756 | Natural |   | 2 | 1 | Day 2, 1 September, with 378 and 464 |
| 305 | F | 1 | 1 | 0 | 3 | 4608 | Natural |   | 3 | 1 | Day 3, 8 September, with 347 and 468 |
| 307 | M | 1 | 1 | 0 | 3 | 0 | Natural |   | 2 | 1 | Day 3, 8 September, on 478 and 410 |
| 308 | F | 1 | 0 | 0 | 2 | 5593 | Hatchery |   | 4 | 1 | Day 2, 1 September, with 406 and 346 |
| 310 | F | 0 | 0 | 0 | 3 | 4249 | Not settled | On hold. Vials TR26-094 and TR26-095 look switched: the DNA filed under this female is from a male | 5 | 0 | Vials TR26-094 and TR26-095 look switched: the DNA filed under this female is from a male. No usable DNA of its own, so C.2 bars it until a re-run is back |
| 312 | M | 1 | 0 | 0 | 2 | 0 | Hatchery |   | 3 | 1 | Day 4, 15 September, on 451 and 337 |
| 316 | F | 1 | 1 | 0 | 2 | 4148 | Natural |   | 6 | 1 | Day 2, 1 September, with 353 and 387 |
| 317 | F | 1 | 0 | 0 | 3 | 4496 | Hatchery |   | 7 | 1 | Day 3, 8 September, with 301 and 420 |
| 319 | F | 1 | 1 | 0 | 4 | 4249 | Natural |   | 8 | 1 | Day 4, 15 September, with 333 and 438 |
| 320 | F | 1 | 0 | 0 | 2 | 4148 | Hatchery |   | 9 | 0 | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5450; the limit is 0.55 |
| 322 | M | 1 | 1 | 0 | 2 | 0 | Natural |   | 4 | 1 | Day 2, 1 September, on 355 and 455 |
| 325 | M | 0 | 0 | 0 | 1 | 0 | Not settled | On hold. Vials TR26-094 and TR26-095 look switched: the DNA filed under this male is from a female | 5 | 0 | Vials TR26-094 and TR26-095 look switched: the DNA filed under this male is from a female. No usable DNA of its own, so C.2 bars it until a re-run is back |
| 326 | M | 1 | 0 | 0 | 1 | 0 | Hatchery |   | 6 | 0 | Every lot has a male. Backup for 442 on 25 August; 304 on 1 September |
| 327 | M | 1 | 0 | 0 | 1 | 0 | Hatchery |   | 7 | 1 | Day 1, 25 August, on 392 |
| 333 | M | 1 | 1 | 0 | 1 | 0 | Natural |   | 8 | 1 | Day 4, 15 September, on 319 and 426 |
| 337 | F | 1 | 0 | 0 | 4 | 4305 | Hatchery |   | 10 | 1 | Day 4, 15 September, with 312 and 370 |
| 341 | M | 1 | 1 | 0 | 2 | 0 | Natural |   | 9 | 1 | Day 2, 1 September, on 355 and 455 |
| 345 | F | 1 | 0 | 0 | 3 | 3622 | Hatchery |   | 11 | 0 | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5469; the limit is 0.55 |
| 346 | M | 1 | 1 | 0 | 2 | 0 | Natural |   | 10 | 1 | Day 2, 1 September, on 308 and 423 |
| 347 | M | 1 | 1 | 0 | 3 | 0 | Natural |   | 11 | 1 | Day 3, 8 September, on 305 and 303 |
| 351 | F | 1 | 1 | 0 | 2 | 3868 | Natural |   | 12 | 1 | Day 2, 1 September, with 378 and 449 |
| 352 | F | 1 | 1 | 0 | 1 | 4104 | Natural |   | 13 | 1 | Day 1, 25 August, with 369 and 384 |
| 353 | M | 1 | 0 | 0 | 2 | 0 | Hatchery |   | 12 | 1 | Day 2, 1 September, on 316 and 416 |
| 354 | F | 0 | 0 | 0 | 2 | 3980 | Not settled | On hold. Vial TR26-054 holds the DNA of fish 420, not this fish | 14 | 0 | Vial TR26-054 holds the DNA of fish 420, not this fish. No usable DNA of its own, so C.2 bars it until a re-run is back |
| 355 | F | 1 | 0 | 0 | 2 | 5683 | Hatchery |   | 15 | 1 | Day 2, 1 September, with 341 and 322 |
| 359 | M | 0 | 0 | 0 | 2 | 0 | Not settled | On hold. Vial TR26-067 holds DNA from more than one fish (77% of markers show two alleles; normal is about 43%) | 13 | 0 | Vial TR26-067 holds DNA from more than one fish (77% of markers show two alleles; normal is about 43%). No usable DNA of its own, so C.2 bars it until a re-run is back |
| 363 | M | 1 | 0 | 0 | 1 | 0 | Hatchery |   | 14 | 0 | Every lot has a male. Backup for 316 and 416 on 1 September; 376, 303 and 317 on 8 September |
| 365 | F | 1 | 1 | 0 | 2 | 4014 | Natural |   | 16 | 1 | Day 2, 1 September, with 387 and 479 |
| 368 | F | 1 | 1 | 0 | 3 | 4160 | Natural |   | 17 | 1 | Day 3, 8 September, with 408 and 468 |
| 369 | M | 1 | 0 | 0 | 1 | 0 | Hatchery |   | 15 | 1 | Day 1, 25 August, on 352 and 442 |
| 370 | M | 1 | 0 | 0 | 3 | 0 | Hatchery |   | 16 | 1 | Day 4, 15 September, on 451 and 337 |
| 371 | F | 1 | 0 | 0 | 3 | 3768 | Hatchery |   | 18 | 0 | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5463; the limit is 0.55 |
| 373 | F | 1 | 0 | 0 | 1 | 3924 | Hatchery |   | 19 | 0 | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5458; the limit is 0.55 |
| 374 | M | 1 | 0 | 1 | 2 | 0 | Hatchery, age 3 |   | 17 | 0 | Age 3. Age-3 males already take 8.8% of the eggs; the limit is 10% |
| 375 | M | 1 | 0 | 0 | 3 | 0 | Hatchery |   | 18 | 1 | Day 3, 8 September, on 447 and 462 |
| 376 | F | 1 | 1 | 0 | 3 | 4272 | Natural |   | 20 | 1 | Day 3, 8 September, with 408 and 466 |
| 378 | M | 1 | 0 | 0 | 2 | 0 | Hatchery |   | 19 | 1 | Day 2, 1 September, on 304 and 351 |
| 380 | F | 1 | 1 | 0 | 1 | 4372 | Natural |   | 21 | 1 | Day 1, 25 August, with 431 and 443 |
| 382 | F | 1 | 1 | 0 | 3 | 4148 | Natural |   | 22 | 1 | Day 3, 8 September, with 439 and 466 |
| 384 | M | 1 | 0 | 0 | 1 | 0 | Hatchery |   | 20 | 1 | Day 1, 25 August, on 352 |
| 387 | M | 1 | 0 | 0 | 2 | 0 | Hatchery |   | 21 | 1 | Day 2, 1 September, on 316 and 365 |
| 388 | F | 1 | 0 | 0 | 1 | 5078 | Hatchery |   | 23 | 1 | Day 1, 25 August, with 448 and 431 |
| 389 | F | 0 | 0 | 0 | 2 | 4395 | Other program | Not a Tolmick fish. Kessling Hatchery spring Chinook | 24 | 0 | Not a Tolmick fish. Kessling Hatchery spring Chinook (10^11 times more likely than Tolmick); no parents in our records |
| 390 | F | 0 | 0 | 0 | 2 | 3992 | Other program | Not a Tolmick fish. Kessling Hatchery spring Chinook | 25 | 0 | Not a Tolmick fish. Kessling Hatchery spring Chinook (10^16 times more likely than Tolmick); no parents in our records |
| 392 | F | 1 | 1 | 0 | 1 | 3947 | Natural |   | 26 | 1 | Day 1, 25 August, with 327 and 458 |
| 395 | M | 1 | 0 | 1 | 2 | 0 | Hatchery, age 3 |   | 22 | 0 | Age 3. Age-3 males already take 8.8% of the eggs; the limit is 10% |
| 397 | F | 1 | 0 | 0 | 1 | 5436 | Hatchery |   | 27 | 1 | Day 1, 25 August, with 398 and 448 |
| 398 | M | 1 | 1 | 0 | 1 | 0 | Natural |   | 23 | 1 | Day 1, 25 August, on 397 and 465 |
| 405 | F | 1 | 0 | 0 | 1 | 4249 | Hatchery |   | 28 | 0 | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5446; the limit is 0.55 |
| 406 | M | 1 | 1 | 0 | 2 | 0 | Natural |   | 24 | 1 | Day 2, 1 September, on 308 and 477 |
| 408 | M | 1 | 1 | 0 | 3 | 0 | Natural |   | 25 | 1 | Day 3, 8 September, on 368 and 376 |
| 409 | F | 1 | 0 | 0 | 2 | 3992 | Hatchery |   | 29 | 0 | No natural-origin male is left for her. On two hatchery males she would take season pNOB to 0.5455; the limit is 0.55 |
| 410 | F | 1 | 0 | 0 | 3 | 4216 | Hatchery |   | 30 | 1 | Day 3, 8 September, with 307 and 437 |
| 413 | F | 1 | 1 | 0 | 2 | 3992 | Natural |   | 31 | 1 | Day 2, 1 September, with 449 and 464 |
| 416 | F | 1 | 1 | 0 | 2 | 3936 | Natural |   | 32 | 1 | Day 2, 1 September, with 353 and 479 |
| 417 | M | 0 | 0 | 0 | 1 | 0 | Not settled | On hold. Vial TR26-052 gave too little DNA: only 57% of markers read | 26 | 0 | Vial TR26-052 gave too little DNA: only 57% of markers read. No usable DNA of its own, so C.2 bars it until a re-run is back |
| 418 | M | 1 | 1 | 0 | 2 | 0 | Natural |   | 27 | 1 | Day 2, 1 September, on 423 and 477 |

… (45 more rows in the original file)

**Sheet: FTable** (hidden)

| 0 | 0.0342 | 0.0355 | 0.0146 | 9 | 0 | 0 | 0 | 0.0133 | 0 | 0 | 0 | 0.0005 | 9 | 0.0297 | 0.0038 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0682 | 0 | 0.0379 | 0 | 9 | 0.0613 | 0.0169 | 0.0062 | 0 | 0 | 0 | 0.0105 | 0.0258 | 9 | 0.0429 | 0 |
| 0 | 0 | 0.0163 | 0 | 9 | 0.0264 | 0 | 0 | 0 | 0 | 0 | 0.0097 | 0 | 9 | 0 | 0.027 |
| 0.0334 | 0 | 0.0228 | 0.0331 | 9 | 0.0603 | 0.0269 | 0.0062 | 0 | 0.0118 | 0 | 0.0149 | 0 | 9 | 0.0028 | 0.0369 |
| 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| 0 | 0 | 0.0182 | 0 | 9 | 0.0114 | 0 | 0.0251 | 0 | 0 | 0.125 | 0.029 | 0 | 9 | 0 | 0.0227 |
| 0 | 0.0361 | 0 | 0.0625 | 9 | 0 | 0 | 0 | 0.25 | 0 | 0 | 0 | 0.0019 | 9 | 0 | 0 |
| 0.0325 | 0.0077 | 0.0682 | 0.0113 | 9 | 0 | 0.0549 | 0 | 0.0209 | 0.0053 | 0.0546 | 0.0153 | 0.017 | 9 | 0.0173 | 0.0118 |
| 0.0077 | 0 | 0.1329 | 0.0211 | 9 | 0.0073 | 0.035 | 0 | 0 | 0.0037 | 0.0749 | 0.0491 | 0.0037 | 9 | 0.002 | 0 |
| 0 | 0.263 | 0 | 0.0061 | 9 | 0 | 0.0141 | 0 | 0.0059 | 0 | 0 | 0.0387 | 0 | 9 | 0.0275 | 0 |
| 0 | 0.0287 | 0 | 0.0173 | 9 | 0.0272 | 0.0117 | 0.0598 | 0.03 | 0.0059 | 0 | 0 | 0.0069 | 9 | 0.0166 | 0.2128 |
| 0 | 0.0359 | 0 | 0.0625 | 9 | 0 | 0 | 0.0749 | 0.125 | 0.085 | 0 | 0 | 0.0351 | 9 | 0 | 0 |
| 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| 0 | 0.044 | 0 | 0 | 9 | 0 | 0 | 0.058 | 0 | 0.0633 | 0 | 0.0149 | 0.0065 | 9 | 0 | 0.0325 |
| 0 | 0.0056 | 0 | 0 | 9 | 0 | 0 | 0.0366 | 0 | 0 | 0 | 0.0274 | 0 | 9 | 0 | 0 |
| 0 | 0.0342 | 0 | 0.0625 | 9 | 0 | 0 | 0.0596 | 0.125 | 0 | 0 | 0 | 0.0315 | 9 | 0 | 0.0081 |
| 0 | 0 | 0 | 0 | 9 | 0.0065 | 0 | 0.0012 | 0 | 0 | 0 | 0 | 0.0023 | 9 | 0 | 0.0591 |
| 0 | 0 | 0.003 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0.0018 |
| 0.25 | 0 | 0.0064 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0.0312 | 0 | 0.0663 | 9 | 0 | 0.0222 |
| 0 | 0.0181 | 0.0163 | 0 | 9 | 0.019 | 0 | 0.0253 | 0 | 0 | 0 | 0.0133 | 0 | 9 | 0 | 0 |
| 0 | 0.0028 | 0.0342 | 0 | 9 | 0 | 0 | 0.0322 | 0 | 0 | 0.0625 | 0.0736 | 0 | 9 | 0 | 0 |
| 0 | 0 | 0.0749 | 0 | 9 | 0.0184 | 0 | 0.0162 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0.0005 |
| 0 | 0.0419 | 0 | 0.0125 | 9 | 0 | 0.0106 | 0 | 0.044 | 0 | 0.0653 | 0.0376 | 0.0282 | 9 | 0 | 0 |
| 0.0078 | 0 | 0 | 0 | 9 | 0 | 0.0067 | 0.0156 | 0 | 0.0192 | 0 | 0.008 | 0.0204 | 9 | 0 | 0 |
| 0.0194 | 0.0002 | 0.0084 | 0.0054 | 9 | 0 | 0.0094 | 0.1209 | 0.004 | 0.036 | 0.0016 | 0 | 0 | 9 | 0.0419 | 0 |
| 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| 0 | 0 | 0.0561 | 0.055 | 9 | 0.0089 | 0 | 0 | 0.0142 | 0 | 0.0523 | 0 | 0.0193 | 9 | 0 | 0.0432 |
| 0.0503 | 0.0241 | 0.0598 | 0.0286 | 9 | 0.0304 | 0 | 0.0582 | 0.007 | 0.0144 | 0.0442 | 0.0428 | 0.0046 | 9 | 0 | 0 |
| 0 | 0 | 0 | 0 | 9 | 0.0007 | 0.125 | 0.0162 | 0 | 0 | 0.125 | 0.0434 | 0 | 9 | 0 | 0.0222 |
| 0 | 0 | 0 | 0.0529 | 9 | 0.0796 | 0.0032 | 0.04 | 0.0079 | 0 | 0 | 0 | 0.0185 | 9 | 0 | 0.244 |
| 0.0047 | 0 | 0.0147 | 0 | 9 | 0.0144 | 0 | 0 | 0.029 | 0.0035 | 0.0034 | 0.0567 | 0 | 9 | 0.0043 | 0.0035 |
| 0 | 0.0102 | 0 | 0.0521 | 9 | 0.0505 | 0 | 0 | 0 | 0.0145 | 0 | 0.0734 | 0 | 9 | 0.0334 | 0 |
| 0.0067 | 0.0071 | 0 | 0.014 | 9 | 0.0042 | 0.0135 | 0 | 0.0169 | 0 | 0 | 0.0763 | 0 | 9 | 0.0317 | 0.0287 |
| 0.0255 | 0 | 0 | 0.0104 | 9 | 0 | 0.0122 | 0 | 0 | 0.0147 | 0.0404 | 0.0532 | 0.0036 | 9 | 0.0488 | 0 |
| 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| 0.0016 | 0.0221 | 0.0554 | 0.0249 | 9 | 0 | 0 | 0 | 0.0107 | 0 | 0.0465 | 0 | 0 | 9 | 0 | 0 |
| 0 | 0.002 | 0.02 | 0 | 9 | 0 | 0 | 0.0307 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 |
| 0 | 0 | 0 | 0 | 9 | 0.0121 | 0 | 0.0659 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 |
| 0 | 0.053 | 0 | 0 | 9 | 0 | 0 | 0.0513 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0.0047 |
| 0 | 0.0229 | 0.0656 | 0 | 9 | 0.0196 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0.0019 |
| 0 | 0 | 0.0367 | 0 | 9 | 0 | 0 | 0.013 | 0 | 0.25 | 0 | 0.0016 | 0 | 9 | 0 | 0.0555 |
| 0 | 0.0112 | 0 | 0.0625 | 9 | 0 | 0 | 0.0204 | 0.125 | 0 | 0 | 0 | 0.0096 | 9 | 0 | 0.0048 |
| 0.0162 | 0 | 0 | 0 | 9 | 0.0186 | 0 | 0 | 0 | 0.0349 | 0.0259 | 0.0108 | 0 | 9 | 0.0534 | 0 |
| 0 | 0.0294 | 0.0308 | 0 | 9 | 0.0653 | 0 | 0.0432 | 0 | 0 | 0 | 0.0177 | 0 | 9 | 0 | 0 |
| 0 | 0 | 0 | 0 | 9 | 0.0084 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 |
| 0 | 0.0357 | 0.0025 | 0 | 9 | 0.0023 | 0 | 0.044 | 0 | 0 | 0.125 | 0.0752 | 0 | 9 | 0 | 0 |

… (more columns in the original file)

**Sheet: Why** (hidden)

| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| May be related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | Half brother and sister: same father, 21-M-14 | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | Cousins: they share grandparents | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Brother and sister: both from 22-F-23 x 22-M-41 | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| Not closely related by DNA | Not closely related by DNA | May be related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | May be related by DNA |
| Not closely related by DNA | Not closely related by DNA | Half brother and sister by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | May be related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| Not closely related by DNA | Brother and sister by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Brother and sister by DNA | Not closely related by DNA | Not closely related by DNA |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | Cousins: they share grandparents | Not closely related by DNA | No shared grandparents on record | May be related by DNA | Half brother and sister: same father, 22-M-41 | May be related by DNA, and 22-M-31 was never genotyped to rule it out | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | \~No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | May be related by DNA, and 22-M-31 was never genotyped to rule it out | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | Cousins: they share grandparents | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Half brother and sister: same father, 22-M-41 | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| Brother and sister: both from 21-F-10 x 21-M-06 | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | Distant cousins: allowed | Not closely related by DNA | May be related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | Cousins: they share grandparents | May be related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | May be related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | May be related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Half brother and sister by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| \~No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Half brother and sister: same mother, 22-F-05 | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | Half brother and sister: same father, 21-M-14 | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | May be related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Brother and sister by DNA | Not closely related by DNA | Not closely related by DNA |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | May be related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | May be related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | May be related by DNA |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | May be related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | May be related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | Brother and sister: both from 22-F-17 x 22-M-29 |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Brother and sister: both from 22-F-13 x 22-M-31 | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | Cousins: they share grandparents | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Half brother and sister: same father, 22-M-41 | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA | Not closely related by DNA |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | May be related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |
| No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | No shared grandparents on record | No shared grandparents on record | Half brother and sister: same father, 21-M-14 | May be related by DNA | Not closely related by DNA | No shared grandparents on record | Not closely related by DNA | Not closely related by DNA | No shared grandparents on record |

… (more columns in the original file)

**Sheet: Calc** (hidden)

|   | 352 |   | 2026-08-25 | 25 August | Tuesday 25 August. Crew lead S. Sorensen. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 1 |   | 2026-09-01 | 1 September | Tuesday 1 September. Crew lead S. Sorensen. |   |   |   |   |   |   |   |   |   |   |
|   | 24 |   | 2026-09-08 | 8 September | Tuesday 8 September. Crew lead B. Day. |   |   |   |   |   |   |   |   |   |   |
|   | F |   | 2026-09-15 | 15 September | Tuesday 15 September. Crew lead S. Sorensen. |   |   |   |   |   |   |   |   |   |   |
|   | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 4104 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 369 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 384 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 427 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 301 | 1 | 1 | 0 | 2 |   | 303 | 317 | 3 | Natural | 0 | 0 | 0 | 0 | 0.0005 | 2 |
| 307 | 1 | 1 | 0 | 3 |   | 410 | 478 | 3 | Natural | 0 | 0 | 0 | 0 | 0.0258 | 2 |
| 312 | 1 | 0 | 0 | 2 |   | 337 | 451 | 4 | Hatchery | 0 | 0 | 0 | 0 | 0 | 2 |
| 322 | 1 | 1 | 0 | 2 |   | 355 | 455 | 2 | Natural | 0 | 0 | 0 | 0 | 0 | 2 |
| 325 | 0 | 0 | 0 | 1 | On hold. Vials TR26-094 and TR26-095 look switched: the DNA filed under this male is from a female. Do not use | 0 | 0 | 0 | Not settled | 0 | 0 | 0 | 0 | 9 | 0 |
| 326 | 1 | 0 | 0 | 1 |   | 0 | 0 | 0 | Hatchery | 0 | 0 | 0 | 0 | 0 | 0 |
| 327 | 1 | 0 | 0 | 1 |   | 392 | 0 | 1 | Hatchery | 0 | 0 | 0 | 0 | 0.0019 | 1 |
| 333 | 1 | 1 | 0 | 1 |   | 319 | 426 | 4 | Natural | 0 | 0 | 0 | 0 | 0.017 | 2 |
| 341 | 1 | 1 | 0 | 2 |   | 355 | 455 | 2 | Natural | 0 | 0 | 0 | 0 | 0.0037 | 2 |
| 346 | 1 | 1 | 0 | 2 |   | 308 | 423 | 2 | Natural | 0 | 0 | 0 | 0 | 0 | 2 |
| 347 | 1 | 1 | 0 | 3 |   | 303 | 305 | 3 | Natural | 0 | 0 | 0 | 0 | 0.0069 | 2 |
| 353 | 1 | 0 | 0 | 2 |   | 316 | 416 | 2 | Hatchery | 0 | 0 | 0 | 0 | 0.0351 | 2 |
| 359 | 0 | 0 | 0 | 2 | On hold. Vial TR26-067 holds DNA from more than one fish (77% of markers show two alleles; normal is about 43%). Do not use | 0 | 0 | 0 | Not settled | 0 | 0 | 0 | 0 | 9 | 0 |
| 363 | 1 | 0 | 0 | 1 |   | 0 | 0 | 0 | Hatchery | 0 | 0 | 0 | 0 | 0.0065 | 0 |
| 369 | 1 | 0 | 0 | 1 |   | 352 | 442 | 1 | Hatchery | 0 | 0 | 0 | 0 | 0 | 1 |
| 370 | 1 | 0 | 0 | 3 |   | 337 | 451 | 4 | Hatchery | 0 | 0 | 0 | 0 | 0.0315 | 2 |
| 374 | 1 | 0 | 1 | 2 |   | 0 | 0 | 0 | Hatchery, age 3 | 0 | 0 | 0 | 0 | 0.0023 | 0 |
| 375 | 1 | 0 | 0 | 3 |   | 447 | 462 | 3 | Hatchery | 0 | 0 | 0 | 0 | 0 | 2 |
| 378 | 1 | 0 | 0 | 2 |   | 304 | 351 | 2 | Hatchery | 0 | 0 | 0 | 0 | 0.0663 | 2 |
| 384 | 1 | 0 | 0 | 1 |   | 352 | 0 | 1 | Hatchery | 0 | 0 | 0 | 0 | 0 | 0 |
| 387 | 1 | 0 | 0 | 2 |   | 316 | 365 | 2 | Hatchery | 0 | 0 | 0 | 0 | 0 | 2 |
| 395 | 1 | 0 | 1 | 2 |   | 0 | 0 | 0 | Hatchery, age 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 398 | 1 | 1 | 0 | 1 |   | 397 | 465 | 1 | Natural | 0 | 0 | 0 | 0 | 0.0282 | 2 |
| 406 | 1 | 1 | 0 | 2 |   | 308 | 477 | 2 | Natural | 0 | 0 | 0 | 0 | 0.0204 | 2 |
| 408 | 1 | 1 | 0 | 3 |   | 368 | 376 | 3 | Natural | 0 | 0 | 0 | 0 | 0 | 2 |
| 417 | 0 | 0 | 0 | 1 | On hold. Vial TR26-052 gave too little DNA: only 57% of markers read. Do not use | 0 | 0 | 0 | Not settled | 0 | 0 | 0 | 0 | 9 | 0 |
| 418 | 1 | 1 | 0 | 2 |   | 423 | 477 | 2 | Natural | 0 | 0 | 0 | 0 | 0.0193 | 2 |
| 420 | 1 | 1 | 0 | 3 |   | 317 | 469 | 3 | Natural | 0 | 0 | 0 | 0 | 0.0046 | 2 |
| 427 | 1 | 0 | 0 | 1 |   | 0 | 0 | 0 | Hatchery | 0 | 0 | 0 | 0 | 0 | 0 |
| 431 | 1 | 1 | 0 | 1 |   | 380 | 388 | 1 | Natural | 0 | 0 | 0 | 0 | 0.0185 | 2 |
| 437 | 1 | 1 | 1 | 2 |   | 410 | 478 | 3 | Natural, age 3 | 0 | 0 | 0 | 0 | 0 | 2 |
| 438 | 1 | 1 | 0 | 2 |   | 319 | 426 | 4 | Natural | 0 | 0 | 0 | 0 | 0 | 2 |
| 439 | 1 | 1 | 1 | 2 |   | 382 | 469 | 3 | Natural, age 3 | 0 | 0 | 0 | 0 | 0 | 2 |
| 443 | 1 | 1 | 0 | 1 |   | 380 | 465 | 1 | Natural | 0 | 0 | 0 | 0 | 0.0036 | 2 |
| 445 | 0 | 0 | 0 | 3 | Not a Tolmick fish. Lower Mainstem summer Chinook. Do not use | 0 | 0 | 0 | Other program | 0 | 0 | 0 | 0 | 9 | 0 |
| 448 | 1 | 1 | 0 | 1 |   | 388 | 397 | 1 | Natural | 0 | 0 | 0 | 0 | 0 | 2 |
| 449 | 1 | 0 | 0 | 2 |   | 351 | 413 | 2 | Hatchery | 0 | 0 | 0 | 0 | 0 | 2 |
| 456 | 1 | 0 | 0 | 2 |   | 447 | 462 | 3 | Hatchery | 0 | 0 | 0 | 0 | 0 | 2 |
| 458 | 1 | 0 | 0 | 1 |   | 392 | 442 | 1 | Hatchery | 0 | 0 | 0 | 0 | 0 | 2 |
| 459 | 1 | 0 | 0 | 1 |   | 0 | 0 | 0 | Hatchery | 0 | 0 | 0 | 0 | 0 | 0 |
| 464 | 1 | 0 | 0 | 2 |   | 304 | 413 | 2 | Hatchery | 0 | 0 | 0 | 0 | 0 | 2 |
| 466 | 1 | 0 | 0 | 3 |   | 376 | 382 | 3 | Hatchery | 0 | 0 | 0 | 0 | 0.0096 | 2 |
| 468 | 1 | 1 | 1 | 1 |   | 305 | 368 | 3 | Natural, age 3 | 0 | 0 | 0 | 0 | 0 | 2 |
| 470 | 1 | 0 | 0 | 1 |   | 0 | 0 | 0 | Hatchery | 0 | 0 | 0 | 0 | 0 | 0 |

… (2 more rows and more columns in the original file)

**Sheet: PlanCalc** (hidden)

| tag | day | eggs | nor | m1 | m2 | backup | logged | out | pend | L1 | L2 | use1 | use2 | n1 | n2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 352 | 1 | 4104 | 1 | 369 | 384 | 427 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 380 | 1 | 4372 | 1 | 431 | 443 | 384 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 388 | 1 | 5078 | 0 | 448 | 431 | 427 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 392 | 1 | 3947 | 1 | 327 | 458 | 427 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 397 | 1 | 5436 | 0 | 398 | 448 | 327 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 442 | 1 | 4395 | 0 | 369 | 458 | 326 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 465 | 1 | 5470 | 0 | 398 | 443 | 427 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 304 | 2 | 3756 | 1 | 378 | 464 | 326 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 308 | 2 | 5593 | 0 | 406 | 346 | 470 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 316 | 2 | 4148 | 1 | 353 | 387 | 363 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 351 | 2 | 3868 | 1 | 378 | 449 | 459 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 355 | 2 | 5683 | 0 | 341 | 322 | 459 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 365 | 2 | 4014 | 1 | 387 | 479 | 470 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 413 | 2 | 3992 | 1 | 449 | 464 | 459 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 416 | 2 | 3936 | 1 | 353 | 479 | 363 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 423 | 2 | 4630 | 0 | 346 | 418 | 459 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 455 | 2 | 4305 | 1 | 322 | 341 | 470 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 477 | 2 | 4328 | 0 | 406 | 418 | 470 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 303 | 3 | 5011 | 0 | 301 | 347 | 363 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 305 | 3 | 4608 | 1 | 347 | 468 | 427 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 317 | 3 | 4496 | 0 | 301 | 420 | 363 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 368 | 3 | 4160 | 1 | 408 | 468 | 470 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 376 | 3 | 4272 | 1 | 408 | 466 | 363 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 0 |
| 382 | 3 | 4148 | 1 | 439 | 466 | 470 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 0 |
| 410 | 3 | 4216 | 0 | 307 | 437 | 427 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 447 | 3 | 4182 | 0 | 375 | 456 | 427 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 462 | 3 | 4059 | 0 | 375 | 456 | 470 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 469 | 3 | 4305 | 1 | 420 | 439 | 470 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 478 | 3 | 4440 | 1 | 307 | 437 | 427 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 319 | 4 | 4249 | 1 | 333 | 438 | 459 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 337 | 4 | 4305 | 0 | 312 | 370 | 459 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |
| 426 | 4 | 5201 | 0 | 333 | 438 | 459 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 1 | 1 |
| 451 | 4 | 3924 | 1 | 312 | 370 | 459 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 |

… (more columns in the original file)

**Sheet: LogCalc** (hidden)

| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 146631 | 0 | 337 | 4305 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 82169.5 |   | 337, 462 | 8364 | 0 |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12938.5 |   | 337, 462, 447 | 12546 | 0 |

… (the rest is in the original file)
