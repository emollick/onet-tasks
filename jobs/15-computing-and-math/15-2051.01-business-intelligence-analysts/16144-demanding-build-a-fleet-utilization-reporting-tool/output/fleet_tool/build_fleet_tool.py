"""
Pole Mountain Equipment Rental - fleet utilization tool
=======================================================
Reads the YardBoss pulls in the "pulls" folder, rebuilds the database
(fleet_utilization.sqlite) from scratch and writes the branch workbook
(Fleet_Utilization_YYYY-MM.xlsx).

To run it: double-click RUN_UPDATE.bat.  "READ ME FIRST.txt" has the steps.
Needs Python 3.12 with pandas and openpyxl. Nothing else.

How the file is laid out
  1. Small helpers and settings
  2. Read the pulls and check them
  3. Work out every machine, every day: owned? where? on rent? in the shop?
  4. Rent dollars, tied to the general ledger (4010 + 4015)
  5. Answers: rates, watch list, the old October sheet
  6. Save the database
  7. Run it all. The workbook itself is laid out in fleet_workbook.py
"""
import glob
import os
import re
import sqlite3
import sys
import traceback
import warnings

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
PULLS = os.path.join(HERE, "pulls")
REF = os.path.join(HERE, "reference")
DB = os.path.join(HERE, "fleet_utilization.sqlite")

FIRST_DAY = pd.Timestamp("2024-12-01")      # the pulls start here
DAY = pd.Timedelta(days=1)
NO_MACHINE_EXCEPTIONS = {"price", "too far", "no answer back"}   # turndowns a machine would not have fixed

NOTES = []      # things worth a look; shown on screen and on the Checks sheet
LOG = []        # everything shown on screen, also saved to last_run.txt


class Stop(Exception):
    """A problem Steven can fix. The message is shown in plain English."""


def note(msg):
    NOTES.append(msg)
    say("   NOTE: " + msg)


def say(msg):
    LOG.append(msg)
    print(msg, flush=True)


def save_log():
    with open(os.path.join(HERE, "last_run.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LOG) + "\n")


# ---------------------------------------------------------------------------
# 1. Helpers
# ---------------------------------------------------------------------------
def pulls(pattern, required=True, what=""):
    files = [f for f in sorted(glob.glob(os.path.join(PULLS, pattern)))
             if not os.path.basename(f).startswith("~$")]
    if not files and required:
        raise Stop(f"I can't find {what or pattern} in the pulls folder. "
                   f"It should be named like {pattern}.")
    return files


def need_columns(df, cols, filename):
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise Stop(f"{os.path.basename(filename)} is missing the column(s) {', '.join(missing)}. "
                   "Ask Amber whether the pull changed.")


def nice(name):
    return re.sub(r"\b(Jv|Llc)\b", lambda m: m.group().upper(), str(name).title())


def month_start(s):
    return s.dt.to_period("M").dt.to_timestamp()


def mname(ts, long=False):
    return pd.Timestamp(ts).strftime("%B %Y" if long else "%b %Y")


def read_settings():
    s = pd.read_csv(os.path.join(REF, "settings.csv"), dtype=str).set_index("SETTING").VALUE
    out = {k: float(s[k]) for k in s.index if k not in ("season_group", "season_months")}
    out["season_group"] = s["season_group"].strip()
    out["season_months"] = [int(x) for x in s["season_months"].split()]
    return out


# ---------------------------------------------------------------------------
# 2. Read the pulls
# ---------------------------------------------------------------------------
CL_COLS = ["CONTRACT", "LINE", "STATUS", "WRITE_BR", "CUST_NO", "CUST_NAME", "UNIT", "BILL_CLASS",
           "DATE_OUT", "OFF_RENT", "DATE_IN", "RATE_DAY", "RATE_WK", "RATE_4WK", "EXCH_FOR", "LAST_CHG"]
IL_COLS = ["INV_NO", "INV_DATE", "BR", "CONTRACT", "LINE", "TYPE", "UNIT", "BILL_FROM", "BILL_THRU", "CYC",
           "RENT", "DMG_WAIVER", "ENV_FEE", "HAUL", "FUEL", "REF_INV"]


def file_month(path):
    m = re.search(r"(\d{4})-(\d{2})(?:-\d{2})?\.\w+$", os.path.basename(path))
    if not m:
        raise Stop(f"I can't tell what month {os.path.basename(path)} is for. The name must end in the "
                   "year and month, like 2026-12.")
    return pd.Timestamp(int(m.group(1)), int(m.group(2)), 1)


def read_csvs(stem, cols, dates, numbers, what):
    files = pulls(f"{stem}_*.csv", what=what)
    hist = [f for f in files if "hist" in os.path.basename(f)]
    if not hist:
        raise Stop(f"The big history file for {what} ({stem}_hist_thru_2026-10.csv) is missing from the "
                   "pulls folder. Every run needs it - put it back.")
    # oldest first, so a later file's version of a line replaces an earlier one
    files = sorted(files, key=lambda f: (file_month(f), "hist" not in f))
    months = [file_month(f) for f in files]
    expect = list(pd.date_range(months[0], months[-1], freq="MS"))
    gaps = [mname(m) for m in expect if m not in months]
    if gaps:
        raise Stop(f"There is no {what} file for {', '.join(gaps)}. Every month since the history file "
                   "has to be in the pulls folder.")
    parts = []
    for f in files:
        d = pd.read_csv(f, dtype=str, keep_default_na=False)
        need_columns(d, cols, f)
        d = d[cols].copy()
        for c in dates:
            raw = d[c].str.strip()
            d[c] = pd.to_datetime(raw, format="%m/%d/%Y", errors="coerce")
            bad = raw[(raw != "") & d[c].isna()]
            if len(bad):
                raise Stop(f"{os.path.basename(f)} has a date I can't read in {c}: '{bad.iloc[0]}'.")
        for c in numbers:
            d[c] = pd.to_numeric(d[c].str.strip().where(d[c].str.strip() != ""))
        d["SOURCE_FILE"] = os.path.basename(f)
        parts.append(d)
        say(f"   {os.path.basename(f)}: {len(d):,} rows")
    return pd.concat(parts, ignore_index=True), months[-1]


def read_all():
    say("Reading the pulls ...")
    cl, cm = read_csvs("YB_contract_lines", CL_COLS, ["DATE_OUT", "OFF_RENT", "DATE_IN", "LAST_CHG"],
                       ["CONTRACT", "LINE", "WRITE_BR", "CUST_NO", "BILL_CLASS", "RATE_DAY", "RATE_WK", "RATE_4WK",
                        "EXCH_FOR"], "contract lines")
    il, im = read_csvs("YB_invoice_lines", IL_COLS, ["INV_DATE", "BILL_FROM", "BILL_THRU"],
                       ["INV_NO", "BR", "CONTRACT", "LINE", "CYC", "RENT", "DMG_WAIVER", "ENV_FEE", "HAUL", "FUEL",
                        "REF_INV"], "invoice lines")
    cl = cl.drop_duplicates(["CONTRACT", "LINE"], keep="last").sort_values(["CONTRACT", "LINE"]).reset_index(drop=True)
    il = il.drop_duplicates([c for c in IL_COLS]).sort_values(["INV_NO", "CONTRACT", "LINE"]).reset_index(drop=True)
    cl["RERENT"] = cl.UNIT.str.startswith("RR").astype(int)

    # fleet master: the newest one is complete, so it is the only one used
    fm = sorted(pulls("YB_fleet_master_*.xlsx", what="the fleet master"))[-1]
    m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(fm))
    if not m:
        raise Stop(f"{os.path.basename(fm)} needs a full date in its name, like YB_fleet_master_2026-12-31.xlsx.")
    asof = pd.Timestamp(m.group(1))
    if not (cm == im == asof.to_period("M").to_timestamp()):
        raise Stop("The pulls don't all run to the same month: contract lines go to "
                   f"{mname(cm)}, invoice lines to {mname(im)}, and the fleet master to {mname(asof)}. "
                   "Get the missing one from Amber and run again.")
    if asof != asof + pd.offsets.MonthEnd(0):
        raise Stop(f"The fleet master is dated {asof:%m/%d/%Y}. This tool needs a month-end pull.")
    say(f"   {os.path.basename(fm)}  (data runs through {asof:%B %d, %Y})")
    act = pd.read_excel(fm, sheet_name="Active")
    dis = pd.read_excel(fm, sheet_name="Disposed")
    need_columns(act, ["UNIT", "CAT_CLASS", "HOME_BR", "IN_SERVICE", "BOOK_COST", "SOURCE", "PRIOR_TAG"], fm)
    need_columns(dis, ["UNIT", "CAT_CLASS", "LAST_BR", "IN_SERVICE", "BOOK_COST", "DISPOSED", "PROCEEDS"], fm)
    fleet = pd.concat([act.rename(columns={"HOME_BR": "BR"}), dis.rename(columns={"LAST_BR": "BR"})],
                      ignore_index=True)
    if fleet.UNIT.duplicated().any():
        raise Stop(f"Unit {fleet.UNIT[fleet.UNIT.duplicated()].iloc[0]} is in the fleet master twice. Ask Amber.")
    for c in ("IN_SERVICE", "DISPOSED"):
        fleet[c] = pd.to_datetime(fleet[c])
    classes = pd.read_excel(fm, sheet_name="Cat-Class")
    branches = pd.read_excel(fm, sheet_name="Branch")

    # Snowy Range machines: what they first cost, and when they were bought new
    sr = pd.read_csv(os.path.join(REF, "snowy_range_schedule.csv"), parse_dates=["DATE_PURCHASED"])
    fleet = fleet.merge(sr[["PRIOR_TAG", "DATE_PURCHASED", "ORIGINAL_INVOICE_COST"]], on="PRIOR_TAG", how="left")
    lost = fleet[(fleet.SOURCE == "A") & fleet.ORIGINAL_INVOICE_COST.isna()]
    if len(lost):
        note(f"{len(lost)} machine(s) that came with an acquisition are not on the Snowy Range schedule "
             f"({', '.join(lost.UNIT.head(5))}). They are in at book cost and the in-service date until somebody "
             "adds their original cost and purchase date to reference\\snowy_range_schedule.csv.")
    fleet["FIRST_COST"] = fleet.ORIGINAL_INVOICE_COST.fillna(fleet.BOOK_COST)
    fleet["BOUGHT_NEW"] = fleet.DATE_PURCHASED.fillna(fleet.IN_SERVICE)
    fleet = fleet.drop(columns=["ORIGINAL_INVOICE_COST", "DATE_PURCHASED"]).sort_values("UNIT").reset_index(drop=True)

    ts = pulls("YB_transfers_and_shop.xlsx", what="transfers and shop")[0]
    xf = pd.read_excel(ts, sheet_name="Transfers")
    shop = pd.read_excel(ts, sheet_name="Shop")
    need_columns(xf, ["UNIT", "FROM_BR", "TO_BR", "RECEIVED"], ts)
    need_columns(shop, ["UNIT", "DOWN", "UP", "REASON"], ts)
    if shop.DOWN.max() < asof.replace(day=1):
        raise Stop(f"YB_transfers_and_shop.xlsx looks like an old copy - nothing in it is dated {mname(asof)}. "
                   "It comes under the same name every month, so save the new one over the old one.")

    # turndown log (typed by hand)
    words = pd.read_csv(os.path.join(REF, "turndown_words.csv"))
    wmap = dict(zip(words.WHAT_THEY_WROTE.str.strip().str.lower(), words.CAT_CLASS))
    td = []
    for f in pulls("turndown_log*.xlsx", required=False):
        d = pd.read_excel(f, keep_default_na=False)
        d.columns = [str(c).strip().lower() for c in d.columns]
        need_columns(d, ["date", "br", "who called", "what they wanted", "days", "why we said no"], f)
        td.append(d[["date", "br", "who called", "what they wanted", "days", "why we said no"]])
    if td:
        td = pd.concat(td, ignore_index=True)
        td.columns = ["DATE", "BR", "WHO", "WANTED", "DAYS", "WHY"]
        td["DATE"] = pd.to_datetime(td.DATE, errors="coerce")
        td["DAYS"] = pd.to_numeric(td.DAYS, errors="coerce").fillna(1)
        td = td[td.DATE.notna()].drop_duplicates()
        td["CAT_CLASS"] = td.WANTED.astype(str).str.strip().str.lower().map(wmap)
        unk = td[td.CAT_CLASS.isna()]
        if len(unk):
            note(f"{len(unk)} turndown(s) use wording I don't know: {', '.join(sorted(set(unk.WANTED.astype(str)))[:6])}. "
                 "They are left out until somebody adds the wording to reference\\turndown_words.csv.")
        td = td.sort_values(["DATE", "BR"]).reset_index(drop=True)
        # same customer, same day, same machine at two counters = one lost rental
        key = pd.DataFrame({"d": td.DATE, "w": td.WHO.astype(str).str.strip().str.upper(), "c": td.CAT_CLASS.fillna(-1)})
        td["REPEAT_CALL"] = key.duplicated().astype(int)
        td["COUNTS"] = ((td.REPEAT_CALL == 0) & td.CAT_CLASS.notna()
                        & ~td.WHY.astype(str).str.strip().str.lower().isin(NO_MACHINE_EXCEPTIONS)).astype(int)
        if td.DATE.max() < asof.replace(day=1):
            note(f"The turndown log stops at {td.DATE.max():%m/%d/%Y}. Ask Noah for the current one - the watch "
                 "list leans on it.")
    else:
        td = pd.DataFrame(columns=["DATE", "BR", "WHO", "WANTED", "DAYS", "WHY", "CAT_CLASS", "REPEAT_CALL", "COUNTS"])
        note("There is no turndown log in the pulls folder, so the watch list can't recommend buying anything.")

    # general ledger
    gl = None
    gf = pulls("GL_revenue_by_branch_*.xlsx", required=False)
    if gf:
        gf = sorted(gf, key=file_month)[-1]
        raw = pd.read_excel(gf, sheet_name=0, header=None)
        top = raw.index[raw[0].astype(str).str.strip() == "Period"][0]
        g = raw.iloc[top + 1:].copy()
        g.columns = [str(c).strip() for c in raw.iloc[top]]
        g = g[pd.to_numeric(g["Br"], errors="coerce").notna()]
        acct = lambda n: next(c for c in g.columns if c.startswith(str(n)))
        gl = pd.DataFrame({"MONTH": pd.to_datetime(g["Period"]), "BR": g["Br"].astype(int)})
        for n in (4010, 4015, 4020, 4030, 4040, 4050, 4060):
            gl[f"A{n}"] = pd.to_numeric(g[acct(n)])
        gl = gl.reset_index(drop=True)
        say(f"   {os.path.basename(gf)}")
        if gl.MONTH.max() < asof.replace(day=1):
            note(f"Judy's GL file stops at {mname(gl.MONTH.max())}, so {mname(asof)} rent has NOT been checked "
                 "against the ledger. Ask Judy for the new file and run again.")
    else:
        note("No GL file in the pulls folder, so rent has not been checked against the ledger.")

    # cross-checks
    known = set(fleet.UNIT)
    stray = cl[(cl.RERENT == 0) & ~cl.UNIT.isin(known)]
    if len(stray):
        note(f"{len(stray)} contract line(s) are on units that aren't in the fleet master "
             f"({', '.join(stray.UNIT.unique()[:5])}). They are left out. Ask Amber.")
        cl = cl[~cl.index.isin(stray.index)].reset_index(drop=True)
    newcls = set(fleet.CAT_CLASS) - set(classes.CAT_CLASS)
    if newcls:
        raise Stop(f"Cat-class {sorted(newcls)} is on a machine but not on the Cat-Class tab of the fleet master. Ask Amber.")
    lines = set(zip(cl.CONTRACT, cl.LINE))
    orphan = [(a, b) for a, b, t in zip(il.CONTRACT, il.LINE, il.RENT) if (a, b) not in lines]
    if orphan:
        note(f"{len(orphan)} invoice line(s) have no contract line ({orphan[0][0]}-{orphan[0][1]}). "
             "Their rent is left out, and the GL check will show it.")
        il = il[[(a, b) in lines for a, b in zip(il.CONTRACT, il.LINE)]].reset_index(drop=True)
    return dict(cl=cl, il=il, fleet=fleet, classes=classes, branches=branches, xf=xf, shop=shop, td=td, gl=gl,
                sr=sr, asof=asof)


# ---------------------------------------------------------------------------
# 3. Every machine, every day
# ---------------------------------------------------------------------------
class Days:
    """Yes/no grids, one row per machine and one column per day."""

    def __init__(self, D):
        fleet, cl, xf, shop, asof = D["fleet"], D["cl"], D["xf"], D["shop"], D["asof"]
        self.days = pd.date_range(FIRST_DAY, asof)
        n, t = len(fleet), len(self.days)
        self.row = {u: i for i, u in enumerate(fleet.UNIT)}
        self.home = np.repeat(fleet.BR.to_numpy(int)[:, None], t, axis=1)
        self.owned = np.zeros((n, t), bool)
        self.rent = np.zeros((n, t), bool)
        self.shop = np.zeros((n, t), bool)
        self.contract = np.zeros((n, t), np.int64)
        self.write = np.zeros((n, t), np.int32)
        self.billclass = np.zeros((n, t), np.int32)

        # in the fleet from the day it goes in service until the day it is sold
        for i, (a, z) in enumerate(zip(fleet.IN_SERVICE, fleet.DISPOSED)):
            self.owned[i, self.ix(a):(self.ix(z) if pd.notna(z) else t)] = True

        # home branch on each day: changes when the receiving branch checks it in
        last = {}
        for r in xf[xf.RECEIVED.notna()].sort_values(["RECEIVED", "XFER_NO"]).itertuples():
            if r.UNIT not in self.row:
                continue
            i = self.row[r.UNIT]
            if r.UNIT not in last:
                self.home[i, :] = r.FROM_BR
            self.home[i, self.ix(r.RECEIVED):] = r.TO_BR
            last[r.UNIT] = r.TO_BR
        odd = [u for u, b in last.items() if fleet.BR[self.row[u]] != b]
        if odd:
            note(f"The last transfer and the fleet master disagree on the home branch of {', '.join(odd[:5])}.")

        # on rent: the day it goes out counts, the day it is called off does not;
        # out and off on the same day is one day
        off = cl.OFF_RENT - DAY
        end = off.where(off >= cl.DATE_OUT, cl.DATE_OUT).where(cl.OFF_RENT.notna(), asof)
        for r, z in zip(cl.itertuples(), end):
            if r.RERENT:
                continue
            i, a, b = self.row[r.UNIT], self.ix(r.DATE_OUT), self.ix(z + DAY)
            self.rent[i, a:b] = True
            self.contract[i, a:b] = r.CONTRACT
            self.write[i, a:b] = r.WRITE_BR
            self.billclass[i, a:b] = r.BILL_CLASS
        bad = int((self.rent & ~self.owned).sum())
        if bad:
            note(f"{bad} rented day(s) fall outside the dates we owned the machine. They are not counted.")
            self.rent &= self.owned

        # in the shop (field service on a customer's site is not the shop)
        for r in shop[~shop.REASON.astype(str).str.startswith("FIELD SVC")].itertuples():
            if r.UNIT in self.row:
                self.shop[self.row[r.UNIT], self.ix(r.DOWN):(self.ix(r.UP) if pd.notna(r.UP) else t)] = True
        self.shop &= self.owned & ~self.rent

        self.waiting = {self.row[u] for u in cl.UNIT[cl.STATUS == "P"] if u in self.row}

    def now(self, i):
        """What the machine is doing on the last day of the data."""
        if self.rent[i, -1]:
            return "On rent"
        return "In shop" if self.shop[i, -1] else "Waiting on pickup" if i in self.waiting else "In the yard"

    def ix(self, d):
        return int(np.clip((pd.Timestamp(d) - FIRST_DAY).days, 0, len(self.days)))

    def span(self, a, b):
        return slice(self.ix(a), self.ix(pd.Timestamp(b) + DAY))


def unit_month(D, G, pieces):
    """One row per machine, month and home branch: the numbers everything else adds up."""
    fleet, asof = D["fleet"], D["asof"]
    n, t = G.owned.shape
    mon = (G.days.year * 100 + G.days.month).to_numpy()
    f = pd.DataFrame({"U": np.repeat(np.arange(n), t), "YM": np.tile(mon, n), "HOME_BR": G.home.ravel(),
                      "DAYS_OWNED": G.owned.ravel(), "DAYS_RENT": G.rent.ravel(), "DAYS_SHOP": G.shop.ravel()})
    f = f[f.DAYS_OWNED].groupby(["U", "YM", "HOME_BR"], as_index=False)[["DAYS_OWNED", "DAYS_RENT", "DAYS_SHOP"]].sum()
    r = pieces.groupby(["U", "YM", "HOME_BR"], as_index=False).AMOUNT.sum().rename(columns={"AMOUNT": "RENT"})
    r = r[r.RENT.abs() > 0.004]
    f = f.merge(r, on=["U", "YM", "HOME_BR"], how="outer").fillna(0)
    f["MONTH"] = pd.to_datetime(f.YM.astype(int).astype(str) + "01", format="%Y%m%d")
    f["UNIT"] = fleet.UNIT.to_numpy()[f.U.astype(int)]
    for c in ("CAT_CLASS", "FIRST_COST", "BOUGHT_NEW"):
        f[c] = fleet[c].to_numpy()[f.U.astype(int)]
    f["COST_DAYS"] = f.FIRST_COST * f.DAYS_OWNED
    f["COST_DAYS_RENT"] = f.FIRST_COST * f.DAYS_RENT
    me = f.MONTH + pd.offsets.MonthEnd(0)
    col = np.array([min(G.ix(x), t - 1) for x in me])
    u = f.U.astype(int).to_numpy()
    there = G.owned[u, col] & (G.home[u, col] == f.HOME_BR.to_numpy())
    f["COST_MONTH_END"] = np.where(there, f.FIRST_COST, 0)
    f["COST_X_AGE"] = f.COST_MONTH_END * (me - f.BOUGHT_NEW).dt.days / 365.25
    keep = ["UNIT", "CAT_CLASS", "HOME_BR", "MONTH", "DAYS_OWNED", "DAYS_RENT", "DAYS_SHOP", "FIRST_COST",
            "COST_DAYS", "COST_DAYS_RENT", "RENT", "COST_MONTH_END", "COST_X_AGE"]
    f = f[keep].sort_values(["UNIT", "MONTH", "HOME_BR"]).reset_index(drop=True)
    for c in ("DAYS_OWNED", "DAYS_RENT", "DAYS_SHOP", "CAT_CLASS", "HOME_BR"):
        f[c] = f[c].astype(int)
    return f


# ---------------------------------------------------------------------------
# 4. Rent dollars
# ---------------------------------------------------------------------------
def rent_pieces(D, G):
    """Rent for a month = what was invoiced that month + the change in unbilled, the way Judy books it.

    Each amount is then spread over the days it covers, and handed to the machine that was actually on the
    job that day (an exchange bills under the first machine's number) and the branch it lived at.
    Returns the pieces, and the GL tie-out."""
    cl, il, asof = D["cl"], D["il"], D["asof"]
    own = cl[cl.RERENT == 0]

    # follow exchanges: original line -> every machine that was on the job, and the real end date
    nxt = {(r.CONTRACT, int(r.EXCH_FOR)): r for r in own[own.EXCH_FOR.notna()].itertuples()}
    jobs, swaps = [], {}
    for r in own[own.EXCH_FOR.isna()].itertuples():
        off, k, chain = r.OFF_RENT, (r.CONTRACT, r.LINE), [(r.DATE_OUT, r.UNIT)]
        while k in nxt:
            x = nxt[k]
            chain.append((x.DATE_OUT, x.UNIT))
            off, k = x.OFF_RENT, (x.CONTRACT, x.LINE)
        if len(chain) > 1:
            swaps[(r.CONTRACT, r.LINE)] = chain
        jobs.append((r.CONTRACT, r.LINE, r.UNIT, r.WRITE_BR, r.BILL_CLASS, r.DATE_OUT, off, r.RATE_4WK))
    jobs = pd.DataFrame(jobs, columns=["CONTRACT", "LINE", "UNIT", "WRITE_BR", "BILL_CLASS", "DATE_OUT", "OFF", "RATE_4WK"])
    D["jobs"] = jobs

    inv = il[il.TYPE.isin(["RN", "CM"])].merge(jobs[["CONTRACT", "LINE", "BILL_CLASS"]], on=["CONTRACT", "LINE"])
    odd = set(il.TYPE) - {"RN", "CM", "RR"}
    if odd:
        note(f"Invoice type(s) I don't know: {', '.join(sorted(odd))}. They are left out.")
    billed = inv[["CONTRACT", "LINE", "UNIT", "BR", "BILL_CLASS", "BILL_FROM", "BILL_THRU", "RENT"]].copy()
    billed.columns = ["CONTRACT", "LINE", "UNIT", "WRITE_BR", "BILL_CLASS", "A", "Z", "AMOUNT"]
    billed["BOOK"] = month_start(inv.INV_DATE)
    billed["KIND"] = "billed"

    rn = il[il.TYPE == "RN"][["CONTRACT", "LINE", "INV_DATE", "BILL_FROM", "BILL_THRU"]]
    final = rn.sort_values("INV_DATE").groupby(["CONTRACT", "LINE"]).tail(1).set_index(["CONTRACT", "LINE"])
    firstf = rn.groupby(["CONTRACT", "LINE"]).BILL_FROM.min()
    jx = jobs.set_index(["CONTRACT", "LINE"])
    jx["FINAL_INV"] = final.INV_DATE
    jx["FINAL_THRU"] = final.BILL_THRU
    jx["FIRST_FROM"] = firstf
    jx = jx.reset_index()

    unb, ties, late_rows = [], [], []
    for me in pd.date_range(FIRST_DAY - DAY, asof, freq=pd.offsets.MonthEnd()):
        seen = rn[rn.INV_DATE <= me].groupby(["CONTRACT", "LINE"]).BILL_THRU.max().rename("SEEN").reset_index()
        j = jx[jx.DATE_OUT <= me].merge(seen, on=["CONTRACT", "LINE"], how="left")
        still_out = j.OFF.isna() | (j.OFF > me)
        # called off by month end, but the paperwork was keyed late: the ledger still had it on rent
        late = ~still_out & (j.FINAL_INV > me) & (j.FINAL_INV > j.FINAL_THRU + DAY)
        j, late = j[still_out | late].copy(), late[still_out | late]
        j["A"] = (j.SEEN + DAY).fillna(j.FIRST_FROM).fillna(j.DATE_OUT)
        stop = (j.OFF - DAY).where(j.OFF - DAY >= j.DATE_OUT, j.DATE_OUT)
        j["Z"] = stop.where(late, me)
        rate = j.RATE_4WK / 28
        j["AMOUNT"] = ((j.Z - j.A).dt.days + 1).clip(lower=0) * rate
        # if a late one had a full 4-week bill due before month end, the ledger counts from the end of that bill
        # even though the invoice wasn't cut until the next month
        led = (me - j.A).dt.days + 1
        missed = np.where(late & ((j.FINAL_THRU - j.A).dt.days + 1 == 28), 28, 0)
        j["LEDGER"] = (led - missed) * rate
        j["MISSED_CYCLE"] = missed * rate
        g = j.groupby("WRITE_BR")[["AMOUNT", "LEDGER"]].sum()
        ties += [(me, int(b), r.AMOUNT, r.LEDGER) for b, r in g.iterrows()]
        if late.any():
            x = j[late]
            late_rows.append(pd.DataFrame({"MONTH_END": me, "CONTRACT": x.CONTRACT, "LINE": x.LINE, "UNIT": x.UNIT,
                                           "WRITE_BR": x.WRITE_BR, "CALLED_OFF": x.OFF, "INVOICED": x.FINAL_INV,
                                           "LEDGER_OVER": x.LEDGER - x.AMOUNT,
                                           "INVOICE_NOT_CUT": x.MISSED_CYCLE}))
        u = j.loc[j.AMOUNT > 0, ["CONTRACT", "LINE", "UNIT", "WRITE_BR", "BILL_CLASS", "A", "Z", "AMOUNT"]]
        if me >= FIRST_DAY:
            unb.append(u.assign(BOOK=me.replace(day=1), KIND="unbilled at month end"))
        if me < asof:
            unb.append(u.assign(BOOK=me + DAY, KIND="less unbilled at prior month end", AMOUNT=-u.AMOUNT))
    P = pd.concat([billed] + unb, ignore_index=True)

    # spread over days -> right machine, right home branch
    n = (P.Z - P.A).dt.days.to_numpy() + 1
    idx = np.repeat(np.arange(len(P)), n)
    step = np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n)
    day = P.A.to_numpy()[idx] + step.astype("timedelta64[D]")
    unit = P.UNIT.map(G.row).to_numpy()[idx]
    if swaps:
        key = list(zip(P.CONTRACT, P.LINE))
        has = np.array([k in swaps for k in key])[idx]
        for q in np.flatnonzero(has):
            for start, u in swaps[key[idx[q]]]:
                if day[q] >= start.to_datetime64():
                    unit[q] = G.row[u]
    col = np.clip(((day - FIRST_DAY.to_datetime64()) / np.timedelta64(1, "D")).astype(int), 0, G.home.shape[1] - 1)
    book = P.BOOK.dt.year * 100 + P.BOOK.dt.month
    E = pd.DataFrame({"U": unit, "YM": book.to_numpy()[idx], "HOME_BR": G.home[unit, col],
                      "WRITE_BR": P.WRITE_BR.to_numpy()[idx], "BILL_CLASS": P.BILL_CLASS.to_numpy()[idx],
                      "CONTRACT": P.CONTRACT.to_numpy()[idx], "LINE": P.LINE.to_numpy()[idx],
                      "KIND": P.KIND.to_numpy()[idx], "AMOUNT": P.AMOUNT.to_numpy()[idx] / n[idx]})
    E = E.groupby(["U", "YM", "HOME_BR", "WRITE_BR", "BILL_CLASS", "CONTRACT", "LINE", "KIND"], as_index=False).AMOUNT.sum()

    # tie to the ledger
    t = pd.DataFrame(ties, columns=["ME", "BR", "OURS", "LEDGER_WAY"])
    t["MONTH"] = month_start(t.ME)
    months = pd.date_range(FIRST_DAY, asof, freq="MS")
    brs = sorted(D["branches"].BR)
    tie = pd.MultiIndex.from_product([months, brs], names=["MONTH", "BR"]).to_frame(index=False)
    bb = billed.groupby(["BOOK", "WRITE_BR"]).AMOUNT.sum()
    tie["BILLED"] = [bb.get((m, b), 0.0) for m, b in zip(tie.MONTH, tie.BR)]
    v = t.set_index(["MONTH", "BR"])
    for c in ("OURS", "LEDGER_WAY"):
        cur = np.array([v[c].get((m, b), 0.0) for m, b in zip(tie.MONTH, tie.BR)])
        pre = np.array([v[c].get((m - pd.DateOffset(months=1), b), 0.0) for m, b in zip(tie.MONTH, tie.BR)])
        tie["UNBILLED_CHANGE_" + c] = cur - pre
    tie["RENT"] = tie.BILLED + tie.UNBILLED_CHANGE_OURS
    tie["LATE_PAPERWORK"] = tie.UNBILLED_CHANGE_LEDGER_WAY - tie.UNBILLED_CHANGE_OURS
    if D["gl"] is not None:
        g = D["gl"].set_index(["MONTH", "BR"])
        tie = tie.join((g.A4010 + g.A4015).rename("LEDGER"), on=["MONTH", "BR"])
        tie["UNEXPLAINED"] = (tie.LEDGER - tie.RENT - tie.LATE_PAPERWORK).round(2) + 0.0
        worst = tie.UNEXPLAINED.abs().max()
        if worst > 1:
            w = tie.loc[tie.UNEXPLAINED.abs().idxmax()]
            note(f"RENT DOES NOT TIE to 4010 + 4015. Worst is branch {int(w.BR)} in {mname(w.MONTH)}, off by "
                 f"${w.UNEXPLAINED:,.2f}. Don't send the workbook until Judy and Amber have looked at it.")
        else:
            say("   Rent ties to 4010 + 4015 for every branch and month in Judy's file.")
    else:
        tie["LEDGER"] = np.nan
        tie["UNEXPLAINED"] = np.nan
    late = pd.concat(late_rows, ignore_index=True) if late_rows else pd.DataFrame(
        columns=["MONTH_END", "CONTRACT", "LINE", "UNIT", "WRITE_BR", "CALLED_OFF", "INVOICED", "LEDGER_OVER",
                 "INVOICE_NOT_CUT"])
    return E, tie, late


# ---------------------------------------------------------------------------
# 5. Answers
# ---------------------------------------------------------------------------
def kpis(um, a, b, by=None):
    """Time utilization, dollar utilization and fleet age for months a..b."""
    f = um[(um.MONTH >= a) & (um.MONTH <= b)].copy()
    last = f.MONTH == b
    f["AGE_COST"] = f.COST_MONTH_END.where(last, 0)
    f["AGE_NUM"] = f.COST_X_AGE.where(last, 0)
    c = ["DAYS_OWNED", "DAYS_RENT", "DAYS_SHOP", "COST_DAYS", "COST_DAYS_RENT", "RENT", "AGE_COST", "AGE_NUM"]
    s = f.groupby(by)[c].sum() if by else f[c].sum().to_frame().T
    nd = (pd.Timestamp(b) + pd.offsets.MonthEnd(0) - pd.Timestamp(a)).days + 1
    with np.errstate(divide="ignore", invalid="ignore"):
        s["TU"] = s.COST_DAYS_RENT / s.COST_DAYS
        s["TU_COUNT"] = s.DAYS_RENT / s.DAYS_OWNED
        s["DU"] = s.RENT * 365 / s.COST_DAYS
        s["AGE"] = s.AGE_NUM / s.AGE_COST
        s["UNITS"] = s.DAYS_OWNED / nd
        s["AVG_COST"] = s.COST_DAYS / nd
        s["SHOP"] = s.DAYS_SHOP / s.DAYS_OWNED
    return s


def rates(D, E, um, W):
    """Like-for-like change in contract rates, and in what a day on rent brings in."""
    cl, jobs = D["cl"], D["jobs"]
    a, b, la, lb = W
    end = lambda m: pd.Timestamp(m) + pd.offsets.MonthEnd(0)
    new = cl[(cl.RERENT == 0) & cl.EXCH_FOR.isna() & cl.RATE_4WK.notna()]
    ty = new[(new.DATE_OUT >= a) & (new.DATE_OUT <= end(b))]
    ly = new[(new.DATE_OUT >= la) & (new.DATE_OUT <= end(lb))]
    ym = lambda m: pd.Timestamp(m).year * 100 + pd.Timestamp(m).month
    w = E[(E.YM >= ym(la)) & (E.YM <= ym(lb))].groupby("BILL_CLASS").AMOUNT.sum()     # last year's rent by class
    jan = ty[ty.DATE_OUT >= pd.Timestamp(pd.Timestamp(b).year, 1, 1)]
    out = pd.DataFrame({"LAST_YEAR_RENT": w})
    big = D["bigjobs"]
    nobig = ty[~ty.CONTRACT.isin(big.CONTRACT)] if len(big) else ty
    for name, x in (("LY", ly), ("TY", ty), ("TY_NO_BIG_JOB", nobig), ("THIS_CALENDAR_YEAR", jan)):
        g = x.groupby("BILL_CLASS")
        out["RATE_4WK_" + name] = g.RATE_4WK.mean()
        if name in ("LY", "TY"):
            out["RATE_DAY_" + name], out["RATE_WK_" + name] = g.RATE_DAY.mean(), g.RATE_WK.mean()
            out["NEW_RENTALS_" + name] = g.size()
    out = out.join(D["classes"].set_index("CAT_CLASS"), how="left")

    def idx(num, den):
        ok = out[num].notna() & out[den].notna()
        return float(((out[num] / out[den])[ok] * out.LAST_YEAR_RENT[ok]).sum() / out.LAST_YEAR_RENT[ok].sum() - 1)
    r = {"all": idx("RATE_4WK_TY", "RATE_4WK_LY"), "nobig": idx("RATE_4WK_TY_NO_BIG_JOB", "RATE_4WK_LY"),
         "jan": idx("RATE_4WK_THIS_CALENDAR_YEAR", "RATE_4WK_LY"), "day": idx("RATE_DAY_TY", "RATE_DAY_LY"),
         "wk": idx("RATE_WK_TY", "RATE_WK_LY")}
    r["groups"] = {}
    for grp, x in out.groupby("GROUP"):
        ch = (x.RATE_4WK_TY / x.RATE_4WK_LY * x.LAST_YEAR_RENT).sum() / x.LAST_YEAR_RENT.sum() - 1
        r["groups"][grp] = float(ch)
    out["CHANGE"] = out.RATE_4WK_TY / out.RATE_4WK_LY - 1

    # what a day on rent actually brought in, same class mix both years
    p, q = kpis(um, a, b, "CAT_CLASS"), kpis(um, la, lb, "CAT_CLASS")
    per, perl = p.RENT / p.DAYS_RENT, q.RENT / q.DAYS_RENT
    ok = per.notna() & perl.notna()
    r["per_day"] = float((per / perl * q.RENT)[ok].sum() / q.RENT[ok].sum() - 1)

    if len(big):
        out_rent = E[E.CONTRACT.isin(big.CONTRACT) & (E.YM >= ym(a)) & (E.YM <= ym(b))].groupby("BILL_CLASS").AMOUNT.sum()
        sp = D["G"].span(a, end(b))
        hit = np.isin(D["G"].contract[:, sp], big.CONTRACT).sum(axis=1)
        out_days = pd.Series(hit).groupby(D["fleet"].CAT_CLASS.to_numpy()).sum()
        per2 = (p.RENT - out_rent.reindex(p.index).fillna(0)) / (p.DAYS_RENT - out_days.reindex(p.index).fillna(0))
        r["per_day_nobig"] = float((per2 / perl * q.RENT)[ok].sum() / q.RENT[ok].sum() - 1)
    else:
        r["per_day_nobig"] = r["per_day"]

    # share of rented days on rentals that ran 4 weeks or longer
    G, j = D["G"], jobs.copy()
    j["END"] = (j.OFF - DAY).where(j.OFF - DAY >= j.DATE_OUT, j.DATE_OUT).where(j.OFF.notna(), D["asof"])
    long = (j.END - j.DATE_OUT).dt.days + 1 >= 28
    for k, (s, e) in {"ty": (a, end(b)), "ly": (la, end(lb))}.items():
        d = ((j.END.clip(upper=e) - j.DATE_OUT.clip(lower=s)).dt.days + 1).clip(lower=0)
        r["long_" + k] = float(d[long].sum() / d.sum())
        r["count_" + k] = int(((j.DATE_OUT >= s) & (j.DATE_OUT <= e)).sum())
    return r, out.reset_index()


def big_jobs(D, G, S, a, b):
    """Single contracts big enough to swing a whole cat-class."""
    fl, sp = D["fleet"], G.span(a, pd.Timestamp(b) + pd.offsets.MonthEnd(0))
    rows = []
    cc = fl.CAT_CLASS.to_numpy()
    for c in sorted(set(cc)):
        con = G.contract[cc == c][:, sp]
        tot = (con > 0).sum()
        if not tot:
            continue
        ids, n = np.unique(con[con > 0], return_counts=True)
        for k, m in zip(ids, n):
            units = int((con == k).any(axis=1).sum())
            if m / tot >= S["big_job_share"] and units >= S["big_job_units"]:
                x = D["cl"][D["cl"].CONTRACT == k]
                rows.append((c, int(k), x.CUST_NAME.iloc[0], int(x.WRITE_BR.iloc[0]), units, m / tot,
                             float(x.RATE_4WK.mean()), x.DATE_OUT.min()))
    return pd.DataFrame(rows, columns=["CAT_CLASS", "CONTRACT", "CUSTOMER", "BR", "UNITS", "SHARE", "RATE_4WK", "FIRST_OUT"])


def watch_list(D, G, um, S, W):
    fl, td, cl, asof = D["fleet"], D["td"], D["cl"], D["asof"]
    a, b, la, lb = W
    bn = dict(zip(D["branches"].BR, D["branches"].NAME))
    end = asof
    year = G.span(a, end)
    half_start = pd.Timestamp(b) - pd.DateOffset(months=5)
    half = G.span(half_start, end)
    season = np.isin(G.days.month, S["season_months"])
    inyear = np.zeros(len(G.days), bool)
    inyear[year] = True
    cc = fl.CAT_CLASS.to_numpy()
    cost = fl.FIRST_COST.to_numpy(float)
    K, KL = kpis(um, a, b, "CAT_CLASS"), kpis(um, la, lb, "CAT_CLASS")
    tdy = td[(td.DATE >= a) & (td.DATE <= end)]
    live = G.owned[:, -1]
    age_now = ((asof - fl.BOUGHT_NEW).dt.days / 365.25).to_numpy()

    # what our own sales have brought, as a share of first cost, by age
    s = fl[fl.DISPOSED.notna() & (fl.PROCEEDS > 0)]
    sage = (s.DISPOSED - s.BOUGHT_NEW).dt.days / 365.25
    slope, icept = np.polyfit(sage, s.PROCEEDS / s.FIRST_COST, 1) if len(s) > 10 else (0.0, 0.2)
    floor = float((s.PROCEEDS / s.FIRST_COST).min()) if len(s) else 0.1
    bring = lambda i: max(icept + slope * age_now[i], floor) * cost[i]

    rows, acts = [], []
    for c, desc, grp in D["classes"][["CAT_CLASS", "DESCRIPTION", "GROUP"]].itertuples(index=False):
        m = cc == c
        if not m.any() or c not in K.index:
            continue
        seasonal = grp == S["season_group"]
        cols = inyear & season if seasonal else inyear
        w = cost[m][:, None]
        own, rent, con = G.owned[m], G.rent[m], G.contract[m]
        big = D["bigjobs"][D["bigjobs"].CAT_CLASS == c]
        aside = np.isin(con, big.CONTRACT) if len(big) else np.zeros_like(rent)
        judge = float((w * (rent & ~aside))[:, cols].sum() / (w * (own & ~aside))[:, cols].sum())
        raw = float(K.TU[c])
        n_now = int((own[:, -1]).sum())
        ndays = int(cols.sum())
        on_avg = float(rent[:, cols].sum() / ndays)
        peak = int(rent[:, year].sum(axis=0).max())

        t = tdy[tdy.CAT_CLASS == c]
        calls, lost = int(t.COUNTS.sum()), float(t.DAYS[t.COUNTS == 1].sum())
        other = int(((t.COUNTS == 0) & (t.REPEAT_CALL == 0)).sum())
        # turndowns on a day our own records show one at that branch, not on rent and not in the shop
        sitting = own & ~rent & ~G.shop[m]
        had_one = sum(bool((sitting[:, G.ix(x.DATE)] & (G.home[m][:, G.ix(x.DATE)] == x.BR)).any())
                      for x in t[t.COUNTS == 1].itertuples())
        rr = cl[(cl.RERENT == 1) & (cl.BILL_CLASS == c) & (cl.DATE_OUT >= a)]
        # sent out in place of something smaller, at the smaller machine's price
        up = G.rent[m][:, year] & (G.billclass[m][:, year] != c)
        up_units = float(up.sum() / (year.stop - year.start))

        # branches, where the machine lives
        B = []
        for br in sorted(bn):
            h = G.home[m] == br
            def tu(sl):
                o = (w * (own & h & ~aside))[:, sl].sum()
                return float((w * (rent & h & ~aside))[:, sl].sum() / o) if o else np.nan
            now = int((own[:, -1] & h[:, -1]).sum())
            B.append((br, now, tu(year), tu(half)))
        B = pd.DataFrame(B, columns=["BR", "NOW", "TU12", "TU6"])
        big_enough = B[B.NOW >= S["move_min_units"]]
        rank = B[(B.NOW >= 2) & B.TU6.notna()].sort_values("TU6")
        spread = ""
        if not seasonal and len(rank) >= 2:
            lo, hi = rank.iloc[0], rank.iloc[-1]
            spread = (f"{bn[hi.BR]} {hi.TU6:.0%} ({int(hi.NOW)}), {bn[lo.BR]} {lo.TU6:.0%} ({int(lo.NOW)})")

        call, how, why, qty = "LEAVE ALONE", "", "", 0
        rent_unit = K.RENT[c] / K.UNITS[c]
        recent = fl[(fl.SOURCE == "N") & (fl.CAT_CLASS == c)].sort_values("IN_SERVICE").tail(5)
        price = float(recent.FIRST_COST.mean()) if len(recent) else np.nan

        give = big_enough[(big_enough.TU12 < S["sell_under"]) & (big_enough.TU6 < S["sell_under"])]
        take = big_enough[(big_enough.TU12 > S["buy_over"]) & (big_enough.TU6 > S["buy_over"])]
        season_txt = f"{mname('2000-%02d-01' % S['season_months'][0])[:3]}-{mname('2000-%02d-01' % S['season_months'][-1])[:3]}"

        if judge > S["buy_over"] and calls >= S["buy_min_turnaways"]:
            # as many as the turned-away days would fill, but never so many that the class would drop
            # under the buy line if only half of those rentals are real
            unit_years = lost / ndays
            n1 = int(unit_years / S["fill_target"])
            n2 = int((on_avg + unit_years / 2) / S["buy_over"] - n_now)
            qty = max(1, min(n1, n2))
            call = "BUY"
            half_tu = (on_avg + unit_years / 2) / (n_now + qty)
            pos = int((K.DU > K.DU[c]).sum()) + 1
            rank_txt = {1: ", the most of anything we own", 2: ", second best we own", 3: ", third best we own"}.get(pos, "")
            had_txt = (f" One thing to ask the counters first: on {had_one} of those {calls} our records show one sitting "
                       "in that same yard.") if had_one >= 0.25 * calls else ""
            how = f"Buy {qty}"
            if seasonal:
                why = (f"The 12-month {raw:.0%} looks like a sell, but these only work {season_txt}. In season they ran "
                       f"{judge:.0%}, and we turned away {calls} rentals ({lost:,.0f} days) for want of one. They bring in "
                       f"{K.DU[c]:.0%} of cost a year even sitting all summer. {qty} more would still run about "
                       f"{half_tu:.0%} in season if only half those rentals came through. Any that can't be here by "
                       "early January are better bought for next fall.")
            else:
                why = (f"{judge:.0%} on rent all year, and we turned away {calls} rentals ({lost:,.0f} days) for want of one. "
                       f"They bring in {K.DU[c]:.0%} of cost a year{rank_txt}. {qty} more would still run about "
                       f"{half_tu:.0%} if only half those rentals came through.")
                if up_units >= 0.5:
                    why += had_txt
                    had_txt = ""
                    small = cl[(cl.UNIT.isin(fl.UNIT[m])) & (cl.BILL_CLASS != c) & (cl.DATE_OUT >= a)]
                    sname = D["classes"].set_index("CAT_CLASS").DESCRIPTION.get(small.BILL_CLASS.mode().iloc[0], "")
                    why += (f" Also quit filling {sname} orders with them at the smaller machine's rate - "
                            f"that ties up about {up_units:.1f} machines.")
            why += had_txt
            acts.append(dict(CALL="BUY", CAT_CLASS=c, DESCRIPTION=desc, QTY=qty, UNIT_COST=price, TOTAL=price * qty))
        elif len(give) and len(take):
            g0, t0 = give.sort_values("TU6").iloc[0], take.sort_values("TU6").iloc[-1]
            hg, ht = G.home[m] == g0.BR, G.home[m] == t0.BR
            nd = year.stop - year.start
            # work for the taker: its own machines + the giver's machines already on its contracts + turndowns there
            busy = (rent & ht)[:, year].sum() / nd + (rent & hg & (G.write[m] == t0.BR))[:, year].sum() / nd
            tb = t[(t.COUNTS == 1) & (t.BR == t0.BR)]
            busy += tb.DAYS.sum() / nd
            qty = int(np.clip(int(busy / S["fill_target"] - t0.NOW), 1, max(int(g0.NOW) - 1, 1)))
            call, how = "MOVE", f"Move {qty}: {bn[g0.BR]} to {bn[t0.BR]}"
            ids = np.flatnonzero(m)
            cand = [i for i in ids if live[i] and G.home[i, -1] == g0.BR]
            use = {i: G.rent[i, year].sum() / max(G.owned[i, year].sum(), 1) for i in cand}
            pick = sorted(cand, key=lambda i: use[i])[:qty]
            left = int(g0.NOW) - qty
            left_tu = (rent & hg)[:, year].sum() / nd / left if left else 0
            idle_elsewhere = None
            if len(tb):
                idle = (own & ~rent & ~G.shop[m] & hg)
                idle_elsewhere = min(int(idle[:, G.ix(d)].sum()) for d in tb.DATE)
            why = (f"{bn[g0.BR]}'s {int(g0.NOW)} ran {g0.TU12:.0%} while {bn[t0.BR]}'s {int(t0.NOW)} ran {t0.TU12:.0%}"
                   f" and {bn[t0.BR]} turned away {len(tb)} rentals. ")
            if idle_elsewhere:
                why += f"On every one of those days {bn[g0.BR]} had at least {idle_elsewhere} sitting. "
            why += (f"We own enough; they're in the wrong yard. Company-wide it's {raw:.0%}, so don't buy. "
                    f"{bn[g0.BR]} would still only be near {left_tu:.0%} on the {left} it keeps - "
                    f"if that hasn't come up by spring, sell or move a couple more.")
            for i in pick:
                acts.append(dict(CALL="MOVE", CAT_CLASS=c, DESCRIPTION=desc, UNIT=fl.UNIT[i], I=i,
                                 NOTE=f"{bn[g0.BR]} to {bn[t0.BR]}"))
        elif judge < S["sell_under"] and calls < S["buy_min_turnaways"]:
            keep = peak + 1
            qty = max(0, n_now - keep)
            if qty:
                call, how = "SELL", f"Sell {qty}, keep {keep}"
                # oldest first, but leave one at every branch that has one
                ids = [i for i in np.flatnonzero(m) if live[i]]
                left = {br: sum(G.home[i, -1] == br for i in ids) for br in bn}
                pick = []
                for i in sorted(ids, key=lambda i: -age_now[i]):
                    if len(pick) < qty and left[G.home[i, -1]] > 1:
                        pick.append(i)
                        left[G.home[i, -1]] -= 1
                none = "nobody was turned away for one" if calls == 0 else f"only {calls} turned away"
                why = (f"{judge:.0%} on rent ({KL.TU[c]:.0%} the year before) and {none}. The most we had out on any one "
                       f"day was {peak} of {n_now}. They earn {K.DU[c]:.0%} of cost a year. {keep} covers the busiest day "
                       f"with one spare, as long as branches share.")
                for i in pick:
                    acts.append(dict(CALL="SELL", CAT_CLASS=c, DESCRIPTION=desc, UNIT=fl.UNIT[i], I=i,
                                     LIKELY=round(bring(i), -2), NOTE="Oldest first, one left at each branch"))
            else:
                why = (f"{judge:.0%} on rent, under the sell line, but all {n_now} have been needed at once "
                       f"(most out on one day: {peak}).")
        if call == "LEAVE ALONE" and not why:
            if len(big) and raw > S["buy_over"] >= judge:
                x = big.iloc[0]
                others = D["cl"][(D["cl"].BILL_CLASS == c) & (D["cl"].RERENT == 0) & (D["cl"].CONTRACT != x.CONTRACT)
                                 & (D["cl"].DATE_OUT >= a)].RATE_4WK.mean()
                extra = "" if not other else f" All {other} turndowns were over price or no reply, not for want of a machine."
                if calls:
                    extra = f" {calls} turned away."
                why = (f"The {raw:.0%} says buy. Don't. {int(x.UNITS)} of our {n_now} are on one job ({nice(x.CUSTOMER)}, {bn[x.BR]}) at "
                       f"${x.RATE_4WK:,.0f} for 4 weeks against about ${others:,.0f} for everybody else. Take that job out and it's "
                       f"{judge:.0%}.{extra} When the job ends those {int(x.UNITS)} come home, so find out the end "
                       "date and plan to sell some.")
            else:
                bits = []
                if judge > S["buy_over"]:
                    bits.append(f"{judge:.0%} is over the buy line, but only {calls} turned away for want of one, so we're covering it.")
                elif judge > S["buy_over"] - 0.05:
                    bits.append(f"{judge:.0%}: close to the buy line but not over it, with {'nobody' if not calls else calls} turned away for want of one. Look again next quarter.")
                elif judge < S["sell_under"] + 0.10:
                    bits.append(f"{judge:.0%}: low, but over the sell line. Don't replace the next one that goes.")
                else:
                    bits.append(f"{judge:.0%}: between the lines, and {'nobody' if not calls else 'only ' + str(calls)} turned away for want of one.")
                d = raw - KL.TU[c]
                if abs(d) >= 0.05:
                    bits.append(f"{'Up' if d > 0 else 'Down'} from {KL.TU[c]:.0%} the year before.")
                if len(rr) >= 5:
                    idle = G.owned[m] & ~G.rent[m] & ~G.shop[m]
                    avg = np.mean([idle[:, G.ix(x)].sum() for x in rr.DATE_OUT])
                    if avg >= 5:
                        bits.append(f"We re-rented {len(rr)} from other outfits while about {avg:.0f} of our own sat idle somewhere - check the other yards first.")
                    else:
                        bits.append(f"{len(rr)} re-rented from other outfits at busy times.")
                if not seasonal and len(big_enough) >= 2:
                    lo, hi = big_enough.sort_values("TU6").iloc[0], big_enough.sort_values("TU6").iloc[-1]
                    if hi.TU6 > S["buy_over"] and lo.TU6 < 0.5:
                        bits.append(f"Next one to watch for a move: last 6 months {bn[hi.BR]} ran {hi.TU6:.0%} and {bn[lo.BR]} {lo.TU6:.0%}.")
                why = " ".join(bits)
        rows.append(dict(CAT_CLASS=c, DESCRIPTION=desc, GROUP=grp, CALL=call, WHAT=how, TU=raw, TU_JUDGED=judge,
                         JUDGED_ON=("busy season" if seasonal else "without big job" if len(big) else ""),
                         TU_LY=float(KL.TU[c]) if c in KL.index else np.nan, DU=float(K.DU[c]), UNITS_NOW=n_now,
                         AGE=float(K.AGE[c]), MOST_OUT=peak, TURNED_AWAY=calls, TURNED_AWAY_DAYS=lost, HAD_ONE=had_one,
                         RERENTS=len(rr), SPREAD=spread, WHY=why, QTY=qty))
    order = {"BUY": 0, "SELL": 1, "MOVE": 2, "LEAVE ALONE": 3}
    wl = pd.DataFrame(rows)
    wl = wl.sort_values(["CALL", "CAT_CLASS"], key=lambda s: s.map(order) if s.name == "CALL" else s).reset_index(drop=True)

    act = pd.DataFrame(acts)
    if "UNIT" in act:
        u = act[act.UNIT.notna()].copy()
        u["I"] = u.I.astype(int)
        u["MAKE_MODEL"] = [f"{fl.MAKE[i]} {fl.MODEL[i]}" for i in u.I]
        u["MODEL_YR"] = [int(fl.MODEL_YR[i]) for i in u.I]
        u["HOME"] = [bn[G.home[i, -1]] for i in u.I]
        u["AGE"] = [age_now[i] for i in u.I]
        u["FIRST_COST"] = [cost[i] for i in u.I]
        u["METER"] = [fl.METER[i] for i in u.I]
        u["TU"] = [G.rent[i, year].sum() / max(G.owned[i, year].sum(), 1) for i in u.I]
        u["NOW"] = [G.now(i) for i in u.I]
        u = u.drop(columns=["I"] + [c for c in ("QTY", "UNIT_COST", "TOTAL") if c in u])
    else:
        u = pd.DataFrame(columns=["CALL", "CAT_CLASS", "DESCRIPTION", "UNIT", "LIKELY", "NOTE", "MAKE_MODEL", "MODEL_YR",
                                  "HOME", "AGE", "FIRST_COST", "METER", "TU", "NOW"])
    if "LIKELY" not in u:
        u["LIKELY"] = np.nan
    buys = act[act.CALL == "BUY"][["CAT_CLASS", "DESCRIPTION", "QTY", "UNIT_COST", "TOTAL"]] if len(act) and (act.CALL == "BUY").any() \
        else pd.DataFrame(columns=["CAT_CLASS", "DESCRIPTION", "QTY", "UNIT_COST", "TOTAL"])
    return wl, u.reset_index(drop=True), buys.reset_index(drop=True)


def past_moves(D, G):
    """How machines did after the largest batch of moves between two branches."""
    xf = D["xf"]
    x = xf[xf.REASON.astype(str).str.contains("R HOWELL") & xf.UNIT.isin(G.row)]
    if not len(x):
        return None
    res = []
    for r in x.itertuples():
        i, s, e = G.row[r.UNIT], G.ix(r.SHIPPED), G.ix(r.RECEIVED)
        L = slice(max(0, s - 365), s)
        A = slice(e, len(G.days))
        prev = slice(max(0, e - 365), max(0, len(G.days) - 365))
        res.append([G.rent[i, L].sum(), G.owned[i, L].sum(), G.rent[i, A].sum(), G.owned[i, A].sum(),
                    G.rent[i, prev].sum(), G.owned[i, prev].sum()])
    t = np.array(res).sum(axis=0)
    bn = dict(zip(D["branches"].BR, D["branches"].NAME))
    return dict(n=len(x), frm=bn[x.FROM_BR.mode()[0]], to=bn[x.TO_BR.mode()[0]], before=t[0] / t[1], after=t[2] / t[3],
                same_season=t[4] / t[5], first=x.RECEIVED.min(), last=x.RECEIVED.max())


def october_bridge(D, G, um, late):
    """Walk Noah's October 2026 sheet to the real number, one change at a time."""
    f = pulls("Oct 2026 utilization*.xlsx", required=False)
    if not f:
        note("Noah's old October sheet isn't in the pulls folder, so the October comparison is skipped.")
        return None
    a, z = pd.Timestamp("2026-10-01"), pd.Timestamp("2026-10-31")
    d, g = pd.read_excel(f[0], sheet_name="data"), pd.read_excel(f[0], sheet_name="fleet")
    top = pd.read_excel(f[0], sheet_name=0, header=None)
    nd = 31
    d["START"] = d.OUT.clip(lower=a)
    d["OLD"] = (d.IN.fillna(z).clip(upper=z) - d.START).dt.days + 1
    d = d.merge(D["cl"][["CONTRACT", "LINE", "OFF_RENT", "DATE_OUT", "RERENT"]], on=["CONTRACT", "LINE"], how="left")
    lt = late[late.MONTH_END == z][["CONTRACT", "LINE"]].assign(LATE=1)
    d = d.merge(lt, on=["CONTRACT", "LINE"], how="left")
    last = (d.OFF_RENT - DAY).where(d.OFF_RENT - DAY >= d.DATE_OUT, d.DATE_OUT).where(d.OFF_RENT.notna(), z).clip(upper=z)
    d["REAL"] = ((last - d.START).dt.days + 1).clip(lower=0)
    units, shop = g.groupby("BR").size(), g[g.SHOP == "Y"].groupby("BR").size()
    avail = (len(g) - int((g.SHOP == "Y").sum())) * nd
    n0 = d.OLD.sum()
    n1 = d.OLD[d.RERENT == 0].sum()
    own = d[d.RERENT == 0]
    n2 = own.OLD.where(own.LATE == 1, own.REAL).sum()
    n3 = own.REAL.sum()
    sp = G.span(a, z)
    n_real, d_real = int(G.rent[:, sp].sum()), int(G.owned[:, sp].sum())
    if n3 != n_real:
        note(f"October walk: {n3} rented days from the old sheet's lines against {n_real} in the database.")
    k = kpis(um, a, a)
    kb = kpis(um, a, a, "HOME_BR")
    steps = [("The old sheet", n0, avail, n0 / avail, ""),
             ("Take out re-rents", n1, avail, n1 / avail,
              f"{int(d.RERENT.sum())} machines we rented in from other outfits were counted as ours out on rent."),
             ("Stop the clock at call-off", n2, avail, n2 / avail,
              "It counted the call-off day and every day until we hauled the machine home. Rent stops when the customer calls."),
             ("Late call-off paperwork", n3, avail, n3 / avail,
              f"{int((own.LATE == 1).sum())} rentals had ended in October but weren't keyed until November, so the board still showed them out."),
             ("Put shop machines back in the fleet", n_real, d_real, n_real / d_real,
              f"It left {int((g.SHOP == 'Y').sum())} machines in the shop out of the count. The rental companies count everything they own."),
             ("Weight by what machines cost", np.nan, np.nan, float(k.TU.iloc[0]),
              "The public companies count dollars of fleet on rent, not machines. Our dearer iron was busier than our cheap iron.")]
    br = pd.DataFrame({"BR": units.index})
    br["OLD_TU"] = [d.OLD[d.BR == b].sum() / ((units[b] - shop.get(b, 0)) * nd) for b in br.BR]
    br["REAL_TU"] = [float(kb.TU[b]) for b in br.BR]
    # for the branches the biggest change is whose day it is
    br["OLD_DAYS_BY_WRITER"] = [int(own.REAL[own.BR == b].sum()) for b in br.BR]
    br["REAL_DAYS_BY_HOME"] = [int(kb.DAYS_RENT[b]) for b in br.BR]
    cost = g.COST.sum()
    vals = pd.to_numeric(top[6], errors="coerce")
    inv = float(vals[top[0].astype(str).str.match(r"^\d\d ")].sum())
    return dict(steps=pd.DataFrame(steps, columns=["STEP", "RENT_DAYS", "FLEET_DAYS", "TU", "WHY"]), branches=br,
                old=n0 / avail, real=float(k.TU.iloc[0]), count=float(k.TU_COUNT.iloc[0]), old_roi=inv * 12 / cost,
                real_du=float(k.DU.iloc[0]), late_pts=(n2 - n3) / d_real, late_n=int((own.LATE == 1).sum()))


# ---------------------------------------------------------------------------
# 6. Save the database
# ---------------------------------------------------------------------------
def run_history(um, asof):
    """Remember each month-end run's company numbers, so we can say what moved since the last one."""
    g = um.groupby(um.MONTH.dt.strftime("%Y-%m-%d"))[["COST_DAYS_RENT", "COST_DAYS", "RENT"]].sum()
    now = pd.DataFrame({"DATA_THROUGH": f"{asof:%Y-%m-%d}", "MONTH": g.index, "TIME_UTILIZATION": g.COST_DAYS_RENT / g.COST_DAYS,
                        "RENT": g.RENT}).reset_index(drop=True)
    old = pd.DataFrame(columns=now.columns)
    if os.path.exists(DB):
        try:
            con = sqlite3.connect(DB)
            old = pd.read_sql("select * from run_history", con)
            con.close()
        except Exception:
            pass
    old = old[old.DATA_THROUGH < f"{asof:%Y-%m-%d}"]
    msgs = []
    if len(old):
        was = old[old.DATA_THROUGH == old.DATA_THROUGH.max()].set_index("MONTH").TIME_UTILIZATION
        new = now.set_index("MONTH").TIME_UTILIZATION
        for m in was.index.intersection(new.index):
            if abs(new[m] - was[m]) >= 0.0005:
                msgs.append(f"{mname(m)} time utilization was {was[m]:.1%} last time and is {new[m]:.1%} now. Call-offs and "
                            "corrections keyed since then do that. It's normal for the month just before.")
    return (pd.concat([old, now], ignore_index=True) if len(old) else now), msgs


def save_db(tables):
    tmp = DB + ".new"
    if os.path.exists(tmp):
        os.remove(tmp)
    con = sqlite3.connect(tmp)
    for name, df in tables.items():
        d = df.copy()
        for c in d.columns:
            if pd.api.types.is_datetime64_any_dtype(d[c]):
                d[c] = d[c].dt.strftime("%Y-%m-%d")
        d.to_sql(name, con, index=False)
    cur = con.cursor()
    cur.execute("create unique index ix_cl on contract_lines(CONTRACT, LINE)")
    cur.execute("create index ix_il on invoice_lines(CONTRACT, LINE)")
    cur.execute("create unique index ix_fleet on fleet(UNIT)")
    cur.execute("create index ix_um on unit_month(UNIT, MONTH)")
    cur.execute("""create view branch_month as select MONTH, HOME_BR, sum(COST_DAYS_RENT)*1.0/nullif(sum(COST_DAYS),0) as TIME_UTILIZATION,
        sum(RENT)*365.0/nullif(sum(COST_DAYS),0) as DOLLAR_UTILIZATION, sum(COST_X_AGE)/nullif(sum(COST_MONTH_END),0) as FLEET_AGE_YEARS,
        sum(DAYS_RENT) as DAYS_RENT, sum(DAYS_OWNED) as DAYS_OWNED, sum(RENT) as RENT from unit_month group by MONTH, HOME_BR""")
    cur.execute("""create view class_month as select MONTH, CAT_CLASS, sum(COST_DAYS_RENT)*1.0/nullif(sum(COST_DAYS),0) as TIME_UTILIZATION,
        sum(RENT)*365.0/nullif(sum(COST_DAYS),0) as DOLLAR_UTILIZATION, sum(COST_X_AGE)/nullif(sum(COST_MONTH_END),0) as FLEET_AGE_YEARS,
        sum(DAYS_RENT) as DAYS_RENT, sum(DAYS_OWNED) as DAYS_OWNED, sum(RENT) as RENT from unit_month group by MONTH, CAT_CLASS""")
    con.commit()
    con.close()
    return tmp


def swap_in(tmp, final):
    try:
        os.replace(tmp, final)
    except PermissionError:
        raise Stop(f"{os.path.basename(final)} is open in another program. Close it and run again.")


# ---------------------------------------------------------------------------
def main():
    S = read_settings()
    D = read_all()
    asof = D["asof"]
    b = asof.replace(day=1)
    a = b - pd.DateOffset(months=11)
    W = (a, b, a - pd.DateOffset(years=1), b - pd.DateOffset(years=1))
    say("Working out every machine for every day ...")
    G = Days(D)
    D["G"] = G
    say("Working out rent and tying it to the ledger ...")
    E, tie, late = rent_pieces(D, G)
    um = unit_month(D, G, E)
    gap = um.RENT.sum() - tie.RENT.sum()
    if abs(gap) > 1:
        note(f"Rent by machine and rent by branch differ by ${gap:,.2f}.")
    say("Working out rates and the watch list ...")
    D["bigjobs"] = big_jobs(D, G, S, a, b)
    rt, rate_tbl = rates(D, E, um, W)
    wl, act, buys = watch_list(D, G, um, S, W)
    octo = october_bridge(D, G, um, late)
    moves = past_moves(D, G)

    history, restated = run_history(um, asof)
    for x in restated:
        note(x)

    say("Saving the database ...")
    sm = E.assign(UNIT=D["fleet"].UNIT.to_numpy()[E.U], MONTH=pd.to_datetime(E.YM.astype(str) + "01", format="%Y%m%d"))
    tables = {"contract_lines": D["cl"], "invoice_lines": D["il"], "fleet": D["fleet"], "cat_class": D["classes"],
              "branch": D["branches"], "transfers": D["xf"], "shop": D["shop"], "turndowns": D["td"],
              "snowy_range_schedule": D["sr"], "unit_month": um,
              "rent_detail": sm[["MONTH", "UNIT", "HOME_BR", "WRITE_BR", "BILL_CLASS", "CONTRACT", "LINE", "KIND", "AMOUNT"]],
              "gl_tie_out": tie, "late_call_offs": late, "rate_change": rate_tbl, "watch_list": wl,
              "units_to_act_on": act, "machines_to_buy": buys, "big_jobs": D["bigjobs"],
              "run_history": history, "run_notes": pd.DataFrame({"DATA_THROUGH": f"{asof:%Y-%m-%d}", "NOTE": NOTES or ["Nothing to report"]})}
    if D["gl"] is not None:
        tables["gl_revenue"] = D["gl"]
    if octo:
        tables["october_2026_walk"] = octo["steps"]
        tables["october_2026_branches"] = octo["branches"]
    db_new = save_db(tables)

    say("Writing the workbook ...")
    import fleet_workbook
    out = os.path.join(HERE, f"Fleet_Utilization_{asof:%Y-%m}.xlsx")
    fleet_workbook.write(out + ".new", D=D, G=G, um=um, W=W, S=S, kpis=kpis, rt=rt, rate_tbl=rate_tbl, wl=wl, act=act,
                         buys=buys, octo=octo, moves=moves, tie=tie, late=late, notes=NOTES)
    swap_in(out + ".new", out)      # nothing old is replaced until both new files are ready
    swap_in(db_new, DB)

    t, l = kpis(um, W[0], W[1]).iloc[0], kpis(um, W[2], W[3]).iloc[0]
    say("")
    say("=" * 70)
    say(f"DONE. Data through {asof:%B %d, %Y}. Last 12 months, company:")
    say(f"   Time utilization   {t.TU:6.1%}   (year before {l.TU:.1%})")
    say(f"   Dollar utilization {t.DU:6.1%}   (year before {l.DU:.1%})")
    say(f"   Fleet age          {t.AGE:5.1f} years")
    say(f"Workbook: {os.path.basename(out)}")
    if NOTES:
        say(f"{len(NOTES)} thing(s) to look at before you send it:")
        for x in NOTES:
            say("  - " + x)
    else:
        say("Nothing to chase. Rent ties to the ledger.")
    say("Next: open the workbook in Excel, look at the Checks sheet, press Save, close it, then send it.")
    say("=" * 70)
    save_log()


if __name__ == "__main__":
    sys.path.insert(0, HERE)
    try:
        main()
    except Stop as e:
        say("\n" + "=" * 70 + "\nSTOPPED. Last month's files are still there, untouched.\n\n" + str(e) + "\n" + "=" * 70)
        save_log()
        sys.exit(1)
    except Exception:
        say(traceback.format_exc())
        say("STOPPED on something nobody planned for. Last month's files are still there. Send Amber last_run.txt.")
        save_log()
        sys.exit(2)
