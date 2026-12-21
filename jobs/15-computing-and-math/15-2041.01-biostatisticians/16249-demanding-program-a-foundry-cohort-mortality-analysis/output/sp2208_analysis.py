"""
sp2208_analysis.py
Study 2208, Haldane foundry mortality cohort: analysis to SP-2208 version 3.

Reads the study files as supplied, never writes to them, and produces
    2208_results.xlsx       Tables 1 to 4 in the approved layout
    sp2208_analysis.log     counts, checks, decisions, tables, sensitivity runs
in one run:      python3 sp2208_analysis.py
Needs Python 3.10 or later with numpy, pandas, openpyxl and scipy.

Everything that changes at an update is in the SETTINGS block. The program
stops, without writing the workbook, if any of its checks fails.
"""
import dataclasses, datetime, hashlib, os, platform, re, sys
import numpy as np
import pandas as pd
import openpyxl
from openpyxl.styles import Alignment
from scipy.stats import chi2

# =========================================================================
# SETTINGS.  For the 2020 to 2024 update, change the lines marked >>.
# =========================================================================
INPUT_DIR   = "../inputs"            # relative to this file, or absolute
OUTPUT_DIR  = "."

F_PERSONNEL = "personnel.csv"        # >> new file names, if they change
F_WORKHIST  = "workhist.csv"         # >>
F_VITAL     = "vitalstat.csv"        # >>
F_RATES     = "US_rates_1960_2019.xlsx"   # >> must cover the new close
F_JEM       = "JEM_silica_rev5.xlsx"
F_NDI       = "NDI_return_2021.xlsx" # >> return summary and exceptions, cumulative over all searches
F_LAYOUT    = "2208_results_layout.xlsx"
F_RESULTS   = "2208_results.xlsx"
F_LOG       = "sp2208_analysis.log"

# Row counts promised by file_layouts.txt
EXPECTED_ROWS = dict(personnel=3426, workhist=13029, vitalstat=3426)   # >>

WINDOW_START = "1960-01-01"
CLOSE        = "2019-12-31"          # >> last day of follow-up
VITAL_COL    = "VS19"                # >> vital status at CLOSE
NDI_FROM, NDI_TO = "1979-01-01", "2019-12-31"   # >> years searched in the NDI

HIRED_BEFORE = "1985-01-01"          # SP-2208 section 2
MIN_DAYS     = 365
LAG_YEARS    = 15                    # section 5
CUTS         = [0.5, 1.5, 3.0]       # mg/m3-years, lower bounds of categories 2-4

# First day from which a plant's file holds a card for everyone then on the
# roll or hired later (data management memo, 9 April 2013).
PLANT_OBSERVED_FROM = {"L": "1938-03-01",    # every hourly worker since then
                       "C": "1958-08-15",    # fire destroyed cards of earlier leavers
                       "E": "1971-07-01"}    # earlier leavers' cards not handed over

NOT_SEARCHED_CODES = ["R1"]          # NDI exception codes meaning "not searched"
NOT_WORK = ["900", "910"]            # layoff; sick or military leave

# Table 4: the 2014 report
TABLE4_CLOSE, TABLE4_VITAL_COL = "2009-12-31", "VS09"
PUBLISHED_2014 = dict(workers=2943, deaths=1358, pyears=85324,
                      obs=179, exp=95.0, smr=1.88, obs4=46, exp4=21.0, smr4=2.19)
STOP_IF_2014_NOT_REPRODUCED = True   # >> False only if records used in 2014 were corrected since

RUN_SENSITIVITY = True
# =========================================================================
# END OF SETTINGS
# =========================================================================

HERE = os.path.dirname(os.path.abspath(__file__))
IN   = os.path.join(HERE, INPUT_DIR)
OUT  = os.path.join(HERE, OUTPUT_DIR)
CAUSES = ["ALL", "MN", "LUNG", "IHD", "NMRD", "PNEU"]
CANADA = set("AB BC MB NB NL NS NT NU ON PE QC SK YT".split())
US = set("""AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI
MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI
WY""".split())

_log = open(os.path.join(OUT, F_LOG), "w", encoding="utf-8")
def log(*a):
    s = " ".join(str(x) for x in a)
    print(s); _log.write(s + "\n"); _log.flush()
def head(t): log("\n" + "-" * 76 + "\n" + t + "\n" + "-" * 76)
n_checks = 0
def check(ok, text):
    """Write the check to the log; stop the run if it fails."""
    global n_checks
    n_checks += 1
    log(("  PASS  " if ok else "  FAIL  ") + text)
    if not ok:
        log("\n*** RUN STOPPED: a check failed. No workbook has been written. ***")
        _log.close(); sys.exit(1)
def ts(x): return pd.Timestamp(x)
EPOCH = np.datetime64("1900-01-01")
def daynum(s): return ((s - ts("1900-01-01")).dt.days).astype("float64")   # NaN = blank
def dn(x): return (ts(x) - ts("1900-01-01")).days
def show(d): return str(EPOCH + np.timedelta64(int(d), "D"))


# ---- 1. read -------------------------------------------------------------
def path(f): return os.path.join(IN, f)
def read_csv(f, dates):
    d = pd.read_csv(path(f), dtype=str, keep_default_na=False)
    d = d.apply(lambda c: c.str.strip())
    for c in dates:
        d[c] = daynum(pd.to_datetime(d[c].where(d[c] != ""), format="%d%b%Y"))
    return d

def read_all():
    head("1. INPUT FILES")
    for f in (F_PERSONNEL, F_WORKHIST, F_VITAL, F_RATES, F_JEM, F_NDI, F_LAYOUT):
        log(f"  {f:28s} sha256 {hashlib.sha256(open(path(f),'rb').read()).hexdigest()[:16]}")
    p = read_csv(F_PERSONNEL, ["DOB", "HIRE", "TERM"])
    w = read_csv(F_WORKHIST, ["START", "END"])
    v = read_csv(F_VITAL, ["DOD", "DLO"])
    for name, d in (("personnel", p), ("workhist", w), ("vitalstat", v)):
        check(len(d) == EXPECTED_ROWS[name], f"{name}: {len(d)} rows, as in the file layouts")
    check(p.STUDYID.is_unique and v.STUDYID.is_unique
          and set(p.STUDYID) == set(v.STUDYID) == set(w.STUDYID),
          "every card has one personnel row, one vital-status row and a work history")
    check(p.PLANT.isin(list(PLANT_OBSERVED_FROM)).all() and p.SEX.isin(["M", "F"]).all()
          and p.RACE.isin(["W", "N", ""]).all(), "plant, sex and race codes are as laid out")
    check(p.ADDR_ST.isin(CANADA | US).all(), "every address is a US state or Canadian province")
    check(p[["DOB", "HIRE", "TERM"]].notna().all().all()
          and ((p.DOB < p.HIRE) & (p.HIRE <= p.TERM)).all(), "birth < hire <= termination on every card")
    for pl, d in PLANT_OBSERVED_FROM.items():
        check((p[p.PLANT == pl].TERM >= dn(d)).all(),
              f"plant {pl}: no card ends before {d}, when its file becomes complete")

    # work history
    w["SEQ"] = w.SEQ.astype(int)
    w = w.merge(p[["STUDYID", "PLANT", "HIRE", "TERM"]], on="STUDYID").sort_values(["STUDYID", "SEQ"])
    last = ~w.STUDYID.duplicated(keep="last")
    check(w.END.notna()[~last].all(), "only the last line of a card has a blank END")
    log(f"        ({w.END.isna().sum()} last lines not closed off: TERM used)")
    w["END"] = w.END.fillna(w.TERM)
    check(((w.START >= w.HIRE) & (w.END <= w.TERM) & (w.START <= w.END)).all(),
          "every work-history line lies between hire and termination")

    # job-exposure matrix -> one value per plant, department and year
    j = pd.read_excel(path(F_JEM), sheet_name="Silica JEM", header=None, dtype=str)
    r0 = j.index[j[0] == "PLANT"][0]
    j.columns = j.loc[r0]; j = j.loc[r0 + 1:].dropna(how="all")
    jem = {}
    for r in j.itertuples():
        for y in range(int(r.YR_FROM), int(r.YR_TO) + 1):
            k = (r.PLANT, r.DEPT, y)
            if k in jem: check(False, f"JEM has two values for {k}")
            jem[k] = float(r.MGM3)
    yr = lambda d: (EPOCH + d.astype(int).to_numpy().astype("timedelta64[D]")).astype("datetime64[Y]").astype(int) + 1970
    y1, y2 = yr(w.START), yr(w.END)
    miss = [1 for pl, dp, a, b in zip(w.PLANT, w.DEPT, y1, y2) if dp not in NOT_WORK
            for y in range(a, b + 1) if (pl, dp, y) not in jem]
    check(not miss, "the JEM has one value for every plant, department and year worked")

    # rates -> array [cause, sex, race, age group, period]
    r = pd.read_excel(path(F_RATES), sheet_name="Rates", dtype={"AGEGRP": str, "PERIOD": str})
    ages = sorted(r.AGEGRP.unique(), key=lambda s: int(re.match(r"\d+", s)[0]))
    pers = sorted(r.PERIOD.unique())
    check(sorted(r.CAUSE.unique()) == sorted(CAUSES)
          and len(r) == len(CAUSES) * 4 * len(ages) * len(pers)
          and not r.duplicated(["CAUSE", "SEX", "RACE", "AGEGRP", "PERIOD"]).any()
          and (r.RATE >= 0).all(), "rates: one value for every cause, sex, race, age group and period")
    R = np.full((len(CAUSES), 2, 3, len(ages), len(pers)), 0.0)       # race index 2 = blank, no rate
    R[r.CAUSE.map(CAUSES.index), r.SEX.map("MF".index), r.RACE.map("WN".index),
      r.AGEGRP.map(ages.index), r.PERIOD.map(pers.index)] = r.RATE
    agelo = [int(re.match(r"\d+", a)[0]) for a in ages]
    perlo = [int(x[:4]) for x in pers]; perhi = int(pers[-1][-4:])
    check(perlo[0] <= ts(WINDOW_START).year and perhi >= ts(CLOSE).year, f"rates cover {perlo[0]} to {perhi}")

    # cause groups, read from the sheet so the definitions are not retyped
    g = pd.read_excel(path(F_RATES), sheet_name="Cause groups", dtype=str)
    revs = []                                   # (first year, {cause: (low, high)})
    for c in g.columns[2:]:
        first = int(re.search(r"\((\d{4})", c)[1])
        d = {}
        for cause, t in zip(g.CAUSE, g[c]):
            d[cause] = None if t.strip() == "all" else tuple((t.strip().split("-") * 2)[:2])
        revs.append((first, d))
    log("  Cause groups as read:")
    for first, d in revs:
        log(f"        from {first}: " + ", ".join(f"{k} {'all' if x is None else '-'.join(x)}" for k, x in d.items()))

    # vital status and the NDI return
    dead = v.DOD.notna()
    for col in {VITAL_COL, TABLE4_VITAL_COL}:
        check(v[col].isin(["A", "D", "U"]).all() and (dead | (v[col] != "D")).all(),
              f"{col}: codes A, D, U only, and every death has a date")
    check(((v[VITAL_COL] == "D") == dead).all(), f"DOD is present exactly when {VITAL_COL} = D")
    t = ((v[TABLE4_VITAL_COL] == "D") == (v.DOD <= dn(TABLE4_CLOSE)))
    check(t.all(), f"{TABLE4_VITAL_COL} = D exactly when death was on or before {TABLE4_CLOSE}")
    check(v[~dead].DLO.notna().all(), "every worker not known dead has a date last observed")
    m = p.merge(v, on="STUDYID")
    check(not ((m.DOD < m.TERM) | (m.DLO < m.TERM) | (m.DLO > m.DOD)).any(),
          "no death or date last observed precedes termination; none is out of order")
    x = pd.read_excel(path(F_NDI), sheet_name="Exceptions", dtype=str)
    check(x.STUDYID.is_unique and set(x.STUDYID) <= set(p.STUDYID), "NDI exceptions all match a card")
    s = pd.read_excel(path(F_NDI), sheet_name="Return summary", header=None)
    s = dict(zip(s[0], s[1]))
    nsent = (~(dead & v.SOURCE.isin(["PAYROLL", "SSA", "STATE"]))).sum()
    check(nsent == int(s["Records sent, number"]) and (v.SOURCE == "NDI").sum() == int(s["Deaths accepted"])
          and len(x) == int(s["Exceptions listed"]),
          f"NDI return agrees with the files: {nsent} sent, {(v.SOURCE=='NDI').sum()} deaths, {len(x)} exceptions")
    m = m.merge(x.rename(columns={"CODE": "NDICODE"}), on="STUDYID", how="left").fillna({"NDICODE": ""})
    check(not ((m.NDICODE != "") & (m.SOURCE == "NDI")).any(), "no NDI exception was also accepted as a death")
    check(ts(NDI_FROM) <= ts(NDI_TO) and ts(NDI_TO) >= ts(CLOSE), f"NDI search runs to the close, {CLOSE}")

    # codes must belong to the revision in force at death (ICD-10 = letter first)
    d = m[(m.UCOD != "") & (m.DOD >= dn(WINDOW_START))]
    icd10 = d.UCOD.str.match(r"[A-Z]\d\d") & ~((d.UCOD.str.match(r"E\d{3}")) & (d.DOD < dn("1999-01-01")))
    check((icd10 == (d.DOD >= dn("1999-01-01"))).all(), "every cause code has the form of the ICD revision in force at death")

    # the same key must mean the same person
    k = m[m.SSNKEY != ""].groupby("SSNKEY")[["DOB", "SEX", "RACE", "ADDR_ST", "DOD", "UCOD", "DLO",
                                           VITAL_COL, TABLE4_VITAL_COL]].nunique(dropna=False)
    check((k == 1).all().all(), "cards sharing a key agree on birth, sex, race, address and vital status")
    b = m[m.SSNKEY == ""]
    j2 = b.merge(m, on=["DOB", "SEX", "RACE"], suffixes=("", "_2"))
    j2 = j2[(j2.STUDYID != j2.STUDYID_2) & ((j2.HIRE > j2.TERM_2) | (j2.HIRE_2 > j2.TERM))]
    samefate = (j2.DOD == j2.DOD_2) | (j2.DOD.isna() & j2.DOD_2.isna() & (j2.DLO == j2.DLO_2))
    log(f"        ({len(b)} cards have no key and cannot be linked; {int(samefate.sum())} of them could be"
        " a second card of someone else on birth date, sex, race, dates worked and vital status)")
    log(f"        (race not recorded on {(p.RACE=='').sum()} cards; {int((m.DOD > dn(CLOSE)).sum())} deaths are"
        f" dated after {CLOSE} and are not counted)")
    return m, w, jem, R, agelo, perlo, revs


# ---- 2. method switches ---------------------------------------------------
@dataclasses.dataclass(frozen=True)
class Method:
    """All True = SP-2208. All False = mort14.sas, the program of the 2014 report."""
    icd_by_revision:   bool = True   # cause groups in all four ICD revisions
    blank_race_white:  bool = True   # expected deaths for workers of unrecorded race
    link_cards:        bool = True   # one worker = all cards with the same key
    enter_at_mindays:  bool = True   # person-time from the 365th day, not from hire
    plant_start:       bool = True   # no person-time before the plant's file is complete
    searched_to_close: bool = True   # searched in NDI, no match: alive to the close
    exposure_by_day:   bool = True   # category on each day, not the final category
    unsearched_exit:   str  = "DLO"  # sensitivity runs only: DLO, TERM or CLOSE
SP2208 = Method()
M2014  = Method(False, False, False, False, False, False, False)


# ---- 3. cohort ------------------------------------------------------------
def segments(m, w, linked):
    """Employment spells. A later line closes off an earlier one; leave is dropped."""
    s = w.merge(m[["STUDYID", "WID_L" if linked else "WID_C"]]
                .rename(columns={"WID_L": "WID", "WID_C": "WID"}), on="STUDYID")
    s = s.sort_values(["WID", "START", "STUDYID", "SEQ"])
    nxt = s.groupby("WID").START.shift(-1)
    s["END"] = np.fmin(s.END, nxt - 1)
    return s[(~s.DEPT.isin(NOT_WORK)) & (s.END >= s.START)]

def date_reached(st, en, n):
    """Day on which the n-th day of employment is completed; inf if never."""
    c = np.cumsum(en - st + 1)
    i = np.searchsorted(c, n)
    return np.inf if i == len(c) else en[i] - (c[i] - n)

def cohort(m, w, meth, close):
    """One row per worker with dates of entry and exit. Returns (workers, spells)."""
    vs = VITAL_COL if close == dn(CLOSE) else TABLE4_VITAL_COL
    seg = segments(m, w, meth.link_cards)
    m = m.assign(WID=m.WID_L if meth.link_cards else m.WID_C,
                 UNS=m.NDICODE.isin(NOT_SEARCHED_CODES) | m.ADDR_ST.isin(CANADA))
    c = m.sort_values(["WID", "HIRE"]).groupby("WID").agg(
        SEX=("SEX", "first"), RACE=("RACE", "first"), DOB=("DOB", "first"), HIRE=("HIRE", "min"),
        TERM=("TERM", "max"), DOD=("DOD", "first"), UCOD=("UCOD", "first"), SOURCE=("SOURCE", "first"),
        DLO=("DLO", "max"), VS=(vs, "first"), UNS=("UNS", "any"), CARDS=("STUDYID", "size"))
    c["DAYS"] = (seg.END - seg.START + 1).groupby(seg.WID).sum().reindex(c.index).fillna(0)
    c["LATE"]  = c.HIRE >= dn(HIRED_BEFORE)
    c["SHORT"] = ~c.LATE & (c.DAYS < MIN_DAYS)
    c["COHORT"] = ~c.LATE & ~c.SHORT
    seg = seg[seg.WID.isin(c.index[c.COHORT])]

    # entry
    obs = {k: dn(d) for k, d in PLANT_OBSERVED_FROM.items()} if meth.plant_start else {k: -1 for k in PLANT_OBSERVED_FROM}
    need = MIN_DAYS if meth.enter_at_mindays else 1
    entry = {}
    for wid, g in seg.groupby("WID"):
        st, en, pl = g.START.to_numpy(), g.END.to_numpy(), g.PLANT.map(obs).to_numpy()
        # membership can be seen only from cards that had survived by that date
        entry[wid] = min(max(T, date_reached(st[pl <= T], en[pl <= T], need)) for T in np.unique(pl))
    e = pd.Series(entry, dtype=float).reindex(c.index)
    c["ENTRY"] = np.maximum(e, dn(WINDOW_START))

    # exit
    known_to = {"DLO": np.fmax(c.DLO, c.TERM), "TERM": c.TERM,
                "CLOSE": pd.Series(float(close), c.index)}[meth.unsearched_exit]
    if meth.searched_to_close:
        last = known_to.where(c.UNS, close).clip(upper=close)
    else:                                         # 2014: unknown status leaves at DLO
        last = c.DLO.where(c.VS == "U", close).clip(upper=close)
    c["DIED"] = c.DOD.notna() & (c.DOD <= last)
    c["EXIT"] = c.DOD.where(c.DIED, last)
    c["IN"] = c.COHORT & (c.EXIT >= c.ENTRY)
    c["LOST"] = c.IN & ~c.DIED & (c.EXIT < close)
    return c, seg


# ---- 4. cause of death ----------------------------------------------------
def cause_flags(c, revs, by_rev):
    """Array [worker, cause]; blank code counts in ALL only."""
    c3 = c.UCOD.str[:3]; out = np.zeros((len(c), len(CAUSES)), bool); out[:, 0] = True
    num = c3.str.fullmatch(r"\d{3}")
    if by_rev:
        start = [dn(f"{f}-01-01") for f, _ in revs]
        for i, (f, d) in enumerate(revs):
            lo = start[i] if i else -1
            hi = start[i + 1] if i + 1 < len(revs) else np.inf
            inrev = (c.DOD >= lo) & (c.DOD < hi)
            for k, cause in enumerate(CAUSES):
                if d[cause] is not None:
                    a, b = d[cause]
                    ok = num if a[0].isdigit() else ~num & (c3 != "")
                    out[:, k] |= (inrev & ok & (c3 >= a) & (c3 <= b)).to_numpy()
    else:                                        # mort14.sas step 3: ICD-9 and ICD-10 codes only
        C, J = c3.str[:1] == "C", c3.str[:1] == "J"
        rng = lambda a, b: (c3 >= a) & (c3 <= b)
        out[:, 1] = rng("140", "208") | C
        out[:, 2] = c3.isin(["162", "C34"])
        out[:, 3] = rng("410", "414") | rng("I20", "I25")
        out[:, 4] = rng("460", "519") | J
        out[:, 5] = rng("500", "505") | rng("J60", "J65")
    return out & c.DIED.to_numpy()[:, None]


# ---- 5. person-days, observed and expected --------------------------------
class Calendar:
    """Look-up by day number (days since 1 Jan 1900)."""
    def __init__(s, perlo):
        s.n = dn(f"{ts(CLOSE).year + 1}-12-31") + 1
        d = EPOCH + np.arange(s.n).astype("timedelta64[D]")
        s.year = d.astype("datetime64[Y]").astype(int) + 1970
        doy = (d - d.astype("datetime64[M]")).astype(int)               # day of month - 1
        mon = d.astype("datetime64[M]").astype(int)
        back = (mon - 12 * LAG_YEARS).astype("datetime64[M]")
        length = ((back + np.timedelta64(1, "M")).astype("datetime64[D]") - back.astype("datetime64[D]")).astype(int)
        s.lag = (back.astype("datetime64[D]") - EPOCH).astype(int) + np.minimum(doy, length - 1)
        s.per = np.clip(np.searchsorted(perlo, s.year, "right") - 1, 0, None)

def birthdays(dob, ages):
    b = pd.Timestamp("1900-01-01") + pd.Timedelta(days=int(dob))
    return np.array([(b + pd.DateOffset(years=a) - ts("1900-01-01")).days for a in ages])

def run(D, meth, close):
    m, w, jem, R, agelo, perlo, revs = D
    c, seg = cohort(m, w, meth, dn(close))
    cal = Calendar(perlo); nA, nP, nC = len(agelo), len(perlo), len(CUTS) + 1
    a = c[c.IN].copy()
    flags = cause_flags(a, revs, meth.icd_by_revision)
    if meth.blank_race_white: race = a.RACE.replace("", "W")
    else:                     race = a.RACE
    sx, rc = a.SEX.map("MF".index).to_numpy(), race.map({"W": 0, "N": 1, "": 2}).to_numpy()
    days = np.zeros((2, 3, nA, nP, nC))                                  # person-days
    obs  = np.zeros((len(CAUSES), 2, 3, nA, nP, nC))
    groups = {k: g for k, g in seg.groupby("WID")}
    for i, (wid, r) in enumerate(a.iterrows()):
        g = groups[wid]; d0, d1 = int(g.START.min()), int(g.END.max())
        # cumulative exposure at the end of each day from first to last day worked
        dose = np.zeros(d1 - d0 + 1)
        for pl, dp, s, e in zip(g.PLANT, g.DEPT, g.START.astype(int), g.END.astype(int)):
            ys = cal.year[s:e + 1]; val = np.array([jem[pl, dp, y] for y in range(ys[0], ys[-1] + 1)])
            dose[s - d0:e + 1 - d0] = val[ys - ys[0]]
        cum = np.concatenate([[0.0], np.cumsum(dose) / 365.25])
        t = np.arange(int(r.ENTRY), int(r.EXIT) + 1)
        lagged = cum[np.clip(cal.lag[t] - d0 + 1, 0, len(cum) - 1)]
        if not meth.exposure_by_day: lagged = np.full(len(t), lagged[-1])
        cat = np.searchsorted(CUTS, lagged, "right")
        age = np.clip(np.searchsorted(birthdays(r.DOB, agelo), t, "right") - 1, 0, None)
        cell = (age * nP + cal.per[t]) * nC + cat
        days[sx[i], rc[i]] += np.bincount(cell, minlength=nA * nP * nC).reshape(nA, nP, nC)
        if r.DIED: obs[:, sx[i], rc[i], age[-1], cal.per[t[-1]], cat[-1]] += flags[i]
    py = days / 365.25
    ex = py[None] * R[..., None] / 1e5
    return dict(c=c, a=a, flags=flags, py=py, obs=obs, exp=ex, close=close, meth=meth,
                O=obs.sum((1, 2, 3, 4, 5)), E=ex.sum((1, 2, 3, 4, 5)),
                Oc=obs[2].sum((0, 1, 2, 3)), Ec=ex[2].sum((0, 1, 2, 3)), PYc=py.sum((0, 1, 2, 3)))


# ---- 6. estimates ---------------------------------------------------------
def byar(o, e):
    """95 percent limits for observed/expected by Byar's approximation, as in 2014."""
    lo = 0.0 if o == 0 else o * (1 - 1 / (9 * o) - 1.96 / (3 * o ** .5)) ** 3 / e
    return lo, (o + 1) * (1 - 1 / (9 * (o + 1)) + 1.96 / (3 * (o + 1) ** .5)) ** 3 / e
def exact(o, e):
    return (0.0 if o == 0 else chi2.ppf(.025, 2 * o) / 2 / e), chi2.ppf(.975, 2 * o + 2) / 2 / e

def poisson(res, agelo=None, perlo=None, quiet=False):
    """Rate ratios by silica category, adjusted for sex, race, age and period."""
    py, ob = res["py"], res["obs"][2]
    ix = np.argwhere(py > 0); y = ob[tuple(ix.T)]; n = py[tuple(ix.T)]
    names = ["sex", "race", "age", "period"]
    # a level without a lung cancer death has rate zero and carries no information
    keep = np.ones(len(y), bool)
    for k in range(4):
        for lv in np.unique(ix[:, k]):
            if y[ix[:, k] == lv].sum() == 0:
                keep &= ix[:, k] != lv
                if not quiet: log(f"  Poisson: {names[k]} {[None, None, agelo, perlo][k][lv] if k > 1 else lv}+ has no lung cancer deaths; its"
                                  f" {n[ix[:, k] == lv].sum():,.0f} person-years do not enter the model")
    ix, y, n = ix[keep], y[keep], n[keep]
    X = [np.ones(len(y))]
    for k in (4, 0, 1, 2, 3):                                   # category first, lowest = reference
        for lv in np.unique(ix[:, k])[1:]: X.append((ix[:, k] == lv).astype(float))
    X = np.column_stack(X); b = np.zeros(X.shape[1]); b[0] = np.log(y.sum() / n.sum())
    for it in range(50):
        mu = n * np.exp(X @ b); I = X.T @ (mu[:, None] * X)
        step = np.linalg.solve(I, X.T @ (y - mu)); b += step
        if abs(step).max() < 1e-10: break
    mu = n * np.exp(X @ b); V = np.linalg.inv(X.T @ (mu[:, None] * X)); se = np.sqrt(np.diag(V))
    if not quiet:
        check(abs(step).max() < 1e-10 and abs(X.T @ (y - mu)).max() < 1e-6, f"Poisson model converged in {it+1} steps; fitted = observed on every margin")
        log(f"  Poisson: {len(y)} cells, {X.shape[1]} parameters, {y.sum():.0f} deaths, deviance "
            f"{2*np.sum(np.where(y>0, y*np.log(np.where(y>0,y,1)/mu),0)-(y-mu)):.1f}, Pearson X2 {np.sum((y-mu)**2/mu):.1f}")
    q = 1.959964
    return [(np.exp(b[k]), np.exp(b[k] - q * se[k]), np.exp(b[k] + q * se[k])) for k in range(1, len(CUTS) + 1)]


# ---- 7. totals that must agree ---------------------------------------------
def check_run(res, name, full=False):
    c, a = res["c"], res["a"]
    pd_direct = (a.EXIT - a.ENTRY + 1).sum()
    ok = (abs(res["py"].sum() * 365.25 - pd_direct) < .5 and res["O"][0] == a.DIED.sum()
          and res["Oc"].sum() == res["O"][2] and np.isclose(res["Ec"].sum(), res["E"][2])
          and (res["flags"].sum(0) == res["O"]).all())
    if not full:
        check(ok, f"{name}: person-days, deaths and expected deaths add to the same totals by worker and by table")
        return
    check(abs(res["py"].sum() * 365.25 - pd_direct) < .5, f"{name}: person-days in the table = sum of (exit - entry + 1), {pd_direct:,.0f}")
    check(res["O"][0] == a.DIED.sum(), f"{name}: deaths in the table = deaths by worker, {a.DIED.sum()}")
    check(ok, f"{name}: silica categories add to the cohort totals for lung cancer")
    check(len(c) == c.LATE.sum() + c.SHORT.sum() + (c.COHORT & ~c.IN).sum() + len(a), f"{name}: workers on file = excluded + no person-time + contributing")
    alive = (~a.DIED & ~a.LOST).sum()
    check(len(a) == a.DIED.sum() + alive + a.LOST.sum(), f"{name}: contributing = deaths + alive at close + lost")
    check(not (a.DIED & ((a.DOD < a.ENTRY) | (a.DOD > dn(res["close"])))).any(), f"{name}: every death counted lies between entry and close")
    f = res["flags"]
    check((f[:, 2] <= f[:, 1]).all() and (f[:, 5] <= f[:, 4]).all() and (f[:, 1:2].sum(1) + f[:, 3] + f[:, 4] <= 1).all(),
          f"{name}: lung within cancer, pneumoconiosis within respiratory, groups otherwise exclusive")
    check(res["py"][:, 2].sum() == 0, f"{name}: no person-time without a reference rate")
    check((a.ENTRY - a.HIRE + 1 >= MIN_DAYS).all(), f"{name}: no person-time before the {MIN_DAYS}th day of employment")


# ---- 8. workbook ------------------------------------------------------------
def r_exp(e): return (round(e, 2), "0.00") if e < 10 else (round(e, 1), "#,##0.0")
def put(ws, cell, val, fmt=None, center=False):
    c = ws[cell]; c.value = val
    if fmt: c.number_format = fmt
    if center: c.alignment = Alignment(horizontal="right")
def footnotes(ws, row, lines, lastcol):
    for t in lines:
        ws.merge_cells(f"A{row}:{lastcol}{row}"); c = ws[f"A{row}"]; c.value = t
        c.alignment = Alignment(wrap_text=True, vertical="top")
        width = sum(ws.column_dimensions[chr(k)].width for k in range(65, ord(lastcol) + 1))
        ws.row_dimensions[row].height = 15 * (1 + int(len(t) / (width * 1.12)))
        row += 1

def write_workbook(m, main, rr, t4, notes4):
    wb = openpyxl.load_workbook(path(F_LAYOUT))
    y0, y1 = ts(WINDOW_START).year, ts(CLOSE).year
    long = lambda d: f"{ts(d).day} {ts(d):%B %Y}"
    c, a = main["c"], main["a"]
    ws = wb["T1 Cohort"]; ws["A1"] = f"Table 1. Cohort and follow-up, {long(WINDOW_START)} to {long(CLOSE)}"
    alive = ~a.DIED & ~a.LOST
    vals = [len(m), len(c), c.LATE.sum(), c.SHORT.sum(), (c.COHORT & ~c.IN).sum(), len(a), a.DIED.sum(),
            (a.DIED & (a.UCOD == "")).sum(), alive.sum(), a.LOST.sum(), round(main["py"].sum())]
    for i, x in enumerate(vals): put(ws, f"B{5+i}", int(x), "#,##0")
    conf, late = (a.VS == "A") & alive, alive & a.DOD.notna()
    footnotes(ws, 17, [
        f"Workers on file: cards with the same Social Security key are one worker ({len(m)-len(c)} second cards).",
        f"Alive at close: {conf.sum():,} confirmed by the pension roll or Social Security, {late.sum()} known to have died after the "
        f"close, and {(alive & ~conf & ~late).sum():,} searched in the National Death Index without a match.",
        "Lost to follow-up: death could not have been found (not searched in the National Death Index, or last address in Canada); "
        "person-time ends on the date last observed alive."], "B")
    ws = wb["T2 SMR by cause"]; ws["A1"] = f"Table 2. SMRs by cause of death, {y0} to {y1}"
    for i in range(len(CAUSES)):
        o, e = main["O"][i], main["E"][i]; lo, hi = byar(o, e); ev, ef = r_exp(e)
        for col, v, f in zip("BCDEF", (int(o), ev, round(o/e, 2), round(lo, 2), round(hi, 2)), ("#,##0", ef, "0.00", "0.00", "0.00")):
            put(ws, f"{col}{5+i}", v, f)
    footnotes(ws, 12, [f"Limits by Byar's approximation. Deaths of unknown cause ({vals[7]}) are counted under all causes only, so the "
                       "cause-specific SMRs are slightly low.", "Pneumoconioses are part of non-malignant respiratory disease."], "F")
    ws = wb["T3 Lung by silica"]; ws["A1"] = f"Table 3. Lung cancer by cumulative respirable silica, lagged {LAG_YEARS} years, {y0} to {y1}"
    for i in range(len(CUTS) + 1):
        o, e = main["Oc"][i], main["Ec"][i]; lo, hi = byar(o, e); ev, ef = r_exp(e)
        for col, v, f in zip("BCDEFG", (round(main["PYc"][i]), int(o), ev, round(o/e, 2), round(lo, 2), round(hi, 2)),
                             ("#,##0", "#,##0", ef, "0.00", "0.00", "0.00")): put(ws, f"{col}{5+i}", v, f)
        if i:
            for col, v in zip("HIJ", rr[i-1]): put(ws, f"{col}{5+i}", round(v, 2), "0.00")
    ws["H5"].alignment = Alignment(horizontal="right")
    footnotes(ws, 10, ["SMR limits by Byar's approximation. Rate ratios are adjusted for sex, race, attained age and calendar period (five-year groups); Wald limits.",
                       "Exposure is cumulated day by day. A worker moves up a category on the day the lagged total reaches it."], "J")
    ws = wb["T4 Change since 2014"]
    ws["A1"] = f"Table 4. Lung cancer SMR, 2014 report to SP-2208, follow-up to {long(TABLE4_CLOSE)}"
    rows = t4[:-1]; assert len(rows) <= 9
    for i, (label, o, e, o4, e4) in list(enumerate(rows)) + [(9, t4[-1])]:
        r = 6 + i
        if i < 9: put(ws, f"A{r}", label)
        for col, v, f in zip("BCDEFG", (int(o), *r_exp(e)[:1], round(o/e, 2), int(o4), *r_exp(e4)[:1], round(o4/e4, 2)),
                             ("#,##0", r_exp(e)[1], "0.00", "#,##0", r_exp(e4)[1], "0.00")): put(ws, f"{col}{r}", v, f)
    for r in range(5, 16):
        for col in "ABCDEFG": ws[f"{col}{r}"].alignment = Alignment(vertical="center", horizontal="left" if col == "A" else "right")
        ws.row_dimensions[r].height = 18
    for col, f in zip("CDFG", ("0.0", "0.00", "0.0", "0.00")): ws[f"{col}5"].number_format = f
    footnotes(ws, 17, [
        "Each line keeps every change above it. The size of a step depends on the order in which the changes are made.",
        *notes4,
        "The SP-2208 line is a separate run of the full method and equals the last change."], "G")
    wb.save(os.path.join(OUT, F_RESULTS))


# ---- 9. main ----------------------------------------------------------------
def fmt(o, e): lo, hi = byar(o, e); return f"O {o:5.0f}  E {e:8.2f}  SMR {o/e:5.2f} ({lo:.2f} to {hi:.2f})"

def main():
    log("sp2208_analysis.py   Study 2208   SP-2208 version 3")
    log(f"Run {datetime.datetime.now():%d %b %Y %H:%M:%S}   Python {platform.python_version()}, numpy {np.__version__}, pandas {pd.__version__}, openpyxl {openpyxl.__version__}")
    log(f"Window {WINDOW_START} to {CLOSE}; Table 4 closes {TABLE4_CLOSE}")
    D = read_all(); m = D[0]
    m["WID_C"] = m.STUDYID
    m["WID_L"] = m.STUDYID.where(m.SSNKEY == "", m.SSNKEY)
    D = (m,) + D[1:]

    head(f"2. MAIN ANALYSIS, {WINDOW_START} to {CLOSE}")
    res = run(D, SP2208, CLOSE); c, a = res["c"], res["a"]
    check_run(res, "main", full=True)
    rr = poisson(res, D[4], D[5])
    log(f"\n  Workers {len(c)} (cards {len(m)}); hired late {c.LATE.sum()}; under {MIN_DAYS} days {c.SHORT.sum()}; "
        f"no person-time {(c.COHORT & ~c.IN).sum()}; contributing {len(a)}")
    log(f"  Deaths {a.DIED.sum()}, cause unknown {(a.DIED & (a.UCOD=='')).sum()}; alive at close {(~a.DIED & ~a.LOST).sum()}; "
        f"lost {a.LOST.sum()}; person-years {res['py'].sum():,.1f}")
    log("  Cohort members without person-time: " + ", ".join(f"{k} {v}" for k, v in {
        "died before entry": (c.COHORT & ~c.IN & c.DIED).sum(), "last observed before entry": (c.COHORT & ~c.IN & ~c.DIED).sum()}.items()))
    for i, k in enumerate(CAUSES): log(f"  {k:5s} {fmt(res['O'][i], res['E'][i])}   exact limits {exact(res['O'][i], res['E'][i])[0]:.2f} to {exact(res['O'][i], res['E'][i])[1]:.2f}")
    for i in range(len(CUTS) + 1):
        log(f"  silica category {i+1}: PY {res['PYc'][i]:9.1f}  {fmt(res['Oc'][i], res['Ec'][i])}"
            + (f"  RR {rr[i-1][0]:.2f} ({rr[i-1][1]:.2f} to {rr[i-1][2]:.2f})" if i else "  RR 1.00"))

    head("3. EVIDENCE FOR THE ENTRY AND EXIT RULES")
    un = m.NDICODE.isin(NOT_SEARCHED_CODES) | m.ADDR_ST.isin(CANADA)
    for nm, q in ((f"NDI codes {NOT_SEARCHED_CODES}", m.NDICODE.isin(NOT_SEARCHED_CODES)), ("address in Canada", m.ADDR_ST.isin(CANADA)), ("all other cards", ~un)):
        log(f"  {nm:22s} cards {q.sum():5d}; deaths by source " + str(m[q & m.DOD.notna()].SOURCE.value_counts().sort_index().to_dict()))
    two = m.groupby("WID_L").PLANT.agg(set)
    e71 = c[c.COHORT & (c.ENTRY == dn(PLANT_OBSERVED_FROM["E"]))]
    log(f"  Workers entering on {PLANT_OBSERVED_FROM['E']} because that is when Ecorse's file begins: {len(e71)}")
    log(f"  Ecorse workers admitted earlier on a Livernois or Conant card: "
        f"{sum('E' in two[k] for k in c.index[c.IN & (c.ENTRY < dn(PLANT_OBSERVED_FROM['E']))])}")

    head(f"4. TABLE 4: FROM THE 2014 REPORT TO SP-2208, follow-up to {TABLE4_CLOSE}")
    steps = [("2014 method re-run on the files now supplied", {}),
             ("Lung cancer counted in every ICD revision (adds 163, C33)", dict(icd_by_revision=True)),
             ("Unrecorded race given expected deaths, as white", dict(blank_race_white=True)),
             ("Cards of one worker joined, within and across plants", dict(link_cards=True)),
             ("Person-time from the 365th day worked, not from hire", dict(enter_at_mindays=True)),
             ("Ecorse person-time from 1 July 1971, not before", dict(plant_start=True)),
             ("NDI search found no match: alive to close, not lost", dict(searched_to_close=True)),
             ("Silica category day by day, not the final category", dict(exposure_by_day=True))]
    meth, t4, runs = M2014, [], []
    for label, ch in steps:
        meth = dataclasses.replace(meth, **ch); r = run(D, meth, TABLE4_CLOSE); runs.append(r)
        check_run(r, label)
        t4.append((label, r["O"][2], r["E"][2], r["Oc"][-1], r["Ec"][-1]))
        log(f"        all: {fmt(r['O'][2], r['E'][2])}   top: {fmt(r['Oc'][-1], r['Ec'][-1])}   workers {len(r['a'])}, deaths {r['a'].DIED.sum()}, PY {r['py'].sum():,.0f}")
    f = run(D, SP2208, TABLE4_CLOSE); check_run(f, "SP-2208 to 2009", full=True)
    t4.append(("SP-2208", f["O"][2], f["E"][2], f["Oc"][-1], f["Ec"][-1]))
    check(t4[-1][1:] == t4[-2][1:], "the last change gives the full SP-2208 method")
    r, P = runs[0], PUBLISHED_2014
    got = dict(workers=len(r["a"]), deaths=int(r["a"].DIED.sum()), pyears=round(r["py"].sum()), obs=int(r["O"][2]), exp=float(round(r["E"][2], 1)),
               smr=float(round(r["O"][2] / r["E"][2], 2)), obs4=int(r["Oc"][-1]), exp4=float(round(r["Ec"][-1], 1)), smr4=float(round(r["Oc"][-1] / r["Ec"][-1], 2)))
    log(f"        published {P}\n        re-run    {got}")
    if STOP_IF_2014_NOT_REPRODUCED: check(got == P, "the 2014 method reproduces the published figures")
    else: log("  NOTE  2014 figures " + ("reproduced" if got == P else "NOT reproduced; first line of Table 4 shows the effect of changed records"))
    log("\n  The re-run by cause and category, for comparison with Tables 3 and 4 of the report:")
    for i, k in enumerate(CAUSES): log(f"  {k:5s} {fmt(r['O'][i], r['E'][i])}")
    for i in range(len(CUTS) + 1): log(f"  category {i+1}: PY {r['PYc'][i]:8.0f}  {fmt(r['Oc'][i], r['Ec'][i])}")
    log("\n  SP-2208 to 2009, by category:")
    for i in range(len(CUTS) + 1): log(f"  category {i+1}: PY {f['PYc'][i]:8.0f}  {fmt(f['Oc'][i], f['Ec'][i])}")
    log("\n  Person-time the 2014 method counted in which no death could have been seen:")
    log_blind(D, runs)

    x, y = runs[5]["c"], runs[6]["c"]; mv = y.IN & (y.EXIT > x.EXIT)
    ad = runs[6]["py"].sum() - runs[5]["py"].sum()
    log(f"\n  Exit rule: {mv.sum()} workers of unknown status at {TABLE4_CLOSE} were searched without a match (or died later);"
        f"\n    carrying them to the close adds {ad:,.0f} person-years and {runs[6]['E'][2]-runs[5]['E'][2]:.1f} expected lung cancer deaths, and no observed deaths."
        f"\n    Workers still leaving at the date last observed (not searched, or Canada): {runs[6]['a'].LOST.sum()}")
    notes4 = [
        f"NDI line: {mv.sum()} workers of unknown status were searched in the National Death Index without a match. The 2014 report stopped counting them "
        f"when they were last seen. Counting them to the close adds {ad:,.0f} person-years and {runs[6]['E'][2]-runs[5]['E'][2]:.1f} expected lung cancer deaths; no observed death is added or lost.",
        f"Silica line: the 2014 report put all of a worker's person-years in the category reached at the end. Counted day by day, the top category keeps its "
        f"{runs[7]['Oc'][-1]:.0f} deaths but its person-years fall from {runs[6]['PYc'][-1]:,.0f} to {runs[7]['PYc'][-1]:,.0f}. The figures for all workers are not affected."]
    log(f"  Silica: person-years in the top category fall from {runs[6]['PYc'][-1]:,.0f} (final category) to {runs[7]['PYc'][-1]:,.0f} (day by day)")
    for k, n in ((6, "before"), (7, "after")):
        log(f"    SMR by category {n}: " + "  ".join(f"{o/e:.2f}" for o, e in zip(runs[k]["Oc"], runs[k]["Ec"])))
    log("\n  Each change made alone to the 2014 method (order does not matter here):")
    for label, ch in steps[1:]:
        q = run(D, dataclasses.replace(M2014, **ch), TABLE4_CLOSE)
        log(f"    {label:60s} all {q['O'][2]/q['E'][2]:.2f}   top {q['Oc'][-1]/q['Ec'][-1]:.2f}")

    if RUN_SENSITIVITY:
        head("5. SENSITIVITY OF THE MAIN RESULTS (not in the tables)")
        for nm, mt in (("as specified", SP2208),
                       ("not searched / Canada: leave at last day employed", dataclasses.replace(SP2208, unsearched_exit="TERM")),
                       ("not searched / Canada: carried to the close", dataclasses.replace(SP2208, unsearched_exit="CLOSE")),
                       ("Ecorse counted from hire as in 2014", dataclasses.replace(SP2208, plant_start=False))):
            q = run(D, mt, CLOSE); z = poisson(q, quiet=True)
            log(f"  {nm:50s} all causes {q['O'][0]/q['E'][0]:.3f}  lung {q['O'][2]/q['E'][2]:.3f}  top category {q['Oc'][-1]/q['Ec'][-1]:.3f}  RR top {z[-1][0]:.2f}  PY {q['py'].sum():,.0f}")

    write_workbook(m, res, rr, t4, notes4)
    head("6. END")
    back = openpyxl.load_workbook(os.path.join(OUT, F_RESULTS))
    check(back["T2 SMR by cause"]["B7"].value == int(res["O"][2]) and back["T4 Change since 2014"]["D15"].value == round(f["O"][2] / f["E"][2], 2)
          and back["T1 Cohort"]["B15"].value == round(res["py"].sum()), "the saved workbook holds the figures in this log")
    log(f"\n  All {n_checks} checks passed. Written: {F_RESULTS}, {F_LOG}")
    _log.close()


def log_blind(D, runs):
    """All-cause and lung cancer expectation in the stretches that steps 4 and 5 remove."""
    for nm, i, j in (("first 365 days of employment", 4, 3), ("Ecorse before its file begins", 5, 4)):
        x, y = runs[j], runs[i]
        log(f"    {nm:32s} PY {x['py'].sum()-y['py'].sum():8,.0f}  all-cause expected {x['E'][0]-y['E'][0]:6.1f}, observed {x['O'][0]-y['O'][0]:.0f};"
            f"  lung expected {x['E'][2]-y['E'][2]:.1f}, observed {x['O'][2]-y['O'][2]:.0f}")


if __name__ == "__main__":
    main()
