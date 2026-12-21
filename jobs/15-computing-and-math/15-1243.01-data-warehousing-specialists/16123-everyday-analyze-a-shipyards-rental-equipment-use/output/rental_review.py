"""
Customer rental review: rent, use, same-day peaks and long sits, from the standard
customer-account extract. Writes one Excel workbook.

RUN
    python rental_review.py --in inputs --out output/Blakeley_rental_review_Feb-Jul_2026.xlsx \
               --start 2026-02-01 --end 2026-07-31 --calloff 2026-08-14 2026-08-20

NEXT TIME (January, for August through December)
    1. Pull the same extract (request DW-2614) for the new dates and put it in a folder.
    2. Ask Blakeley for their closed days for the new months. Same workbook, same layout.
    3. python rental_review.py --in NEWFOLDER --out NEWFILE.xlsx --start 2026-08-01 --end 2026-12-31 \
               --calloff 2027-01-15 2027-01-21
       --calloff is optional: two dates to compare for calling off the machines still sitting.
       Leave it out and the comparison is left out.
    To see the full length of sits already under way on the first day, pull the extract from a
    month or two earlier and set --start to match. Otherwise those sits are marked "or earlier".

NEEDS  Python 3.10+, pandas, openpyxl, xlsxwriter

The script stops if the files do not match the manifest, if the calendar does not cover the
months asked for, if a job site has no area, or if any rent cannot be placed on a machine.

RULES (Rental Mart data notes, rev 7, plus the customer's own rules)
    On rent      ON_RENT_DT through OFF_RENT_DT, both counted. Days waiting for pickup are out.
    Rent         CHARGE_CD = RENT, credits included, spread evenly over PERIOD_FROM..PERIOD_TO and
                 given to the unit that was on the contract line that day.
    Used         ENGINE_HRS >= 0.5 on a working day.
    No report    A metered unit with no telematics row. Left out of the percent; ends a sit.
    Sat          10+ working days in a row, each one reported and each under 0.5 hours. A run of
                 0.5 hours or more on a Sunday or closed day also ends the sit. Rent is for every
                 calendar day from the first sitting day through the last.
    Site         Grouped by SHIP_TO_NO, so renamed sites stay together.
"""
import argparse
import re
from pathlib import Path

import openpyxl
import pandas as pd
import xlsxwriter
from xlsxwriter.utility import xl_rowcol_to_cell as cell, xl_col_to_name as col

USED_HRS = 0.5          # customer's rule: this many hours or more in a day is use
SIT_DAYS = 10           # customer's rule: this many working days in a row is a sit
DAYS_OFF = {6}          # weekdays not worked (Monday = 0). Blakeley works Monday through Saturday
CYCLE = 28              # billing cycle in days

# Plain names for the screen. A class that is not listed shows its warehouse description.
TYPE_NAMES = {
    "100-1901": "Scissor lift, 19 ft electric",
    "100-2603": "Scissor lift, 26 ft electric",
    "100-3368": "Scissor lift, 33 ft rough terrain",
    "110-4534": "Boom lift, 45 ft articulating",
    "110-6040": "Boom lift, 60 ft straight",
    "110-8040": "Boom lift, 80 ft straight",
    "120-0500": "Forklift, 5,000 lb",
    "120-0842": "Telehandler, 8,000 lb 42 ft",
    "130-0185": "Air compressor, 185 CFM",
    "130-0375": "Air compressor, 375 CFM",
    "140-0400": "Welder, 400 amp engine drive",
    "150-0004": "Light tower, 4 lamp",
    "160-0020": "Vent blower, 20 in",
    "160-2250": "Dehumidifier, 2250",
}
LIFTS = {"SCISSOR LIFTS", "BOOM LIFTS"}


# ---------------------------------------------------------------- read and check

def stop_if(bad, msg):
    if bad:
        raise SystemExit("STOPPED: " + msg)


def read_extract(folder, acct_file):
    f = Path(folder)
    eq = pd.read_csv(f / "dim_equipment.csv", dtype={"UNIT_NO": str})
    site = pd.read_csv(f / "dim_ship_to.csv")
    line = pd.read_csv(f / "fact_rental_line.csv", parse_dates=["ON_RENT_DT", "OFF_RENT_DT", "PICKUP_DT"])
    inv = pd.read_csv(f / "fact_invoice_line.csv", parse_dates=["DOC_DT", "PERIOD_FROM", "PERIOD_TO"])
    tel = pd.read_csv(f / "fact_telematics_day.csv")
    tel["DAY"] = pd.to_datetime(tel.DATE_KEY.astype(str))

    # Row counts and control totals against the manifest
    man = (f / "extract_manifest.txt").read_text()
    num = lambda s: float(s.replace(",", ""))
    for name, df in [("dim_ship_to", site), ("dim_equipment", eq), ("fact_rental_line", line),
                     ("fact_invoice_line", inv), ("fact_telematics_day", tel)]:
        want = num(re.search(name + r"\.csv\s+([\d,]+)", man).group(1))
        stop_if(want != len(df), f"{name}: {len(df)} rows, manifest says {want:.0f}")
    rent_total = inv.loc[inv.CHARGE_CD == "RENT", "AMT"].sum()
    for label, got, pat in [("All charges", inv.AMT.sum(), r"all charges\s+([\d,.]+)"),
                            ("RENT", rent_total, r"RENT only\s+([\d,.]+)"),
                            ("ENGINE_HRS", tel.ENGINE_HRS.sum(), r"ENGINE_HRS\s+([\d,.]+)")]:
        want = num(re.search(pat, man).group(1))
        stop_if(abs(got - want) > 0.05, f"{label}: {got:.2f}, manifest says {want:.2f}")
    stop_if(tel.duplicated(["EQUIP_KEY", "DAY"]).any(), "telematics has two rows for one unit and day")

    # Customer's areas and calendar
    wb = openpyxl.load_workbook(acct_file, data_only=True)
    areas, paper = {}, {}
    for no, says, area, *_ in wb["Areas"].iter_rows(min_row=2, values_only=True):
        if no and re.match(r"\d+-\d+", str(no)):
            areas[no], paper[no] = area, says
    closed, month_days = {}, {}
    for a, b, *_ in wb["Work calendar"].iter_rows(values_only=True):
        if hasattr(a, "year"):
            closed[pd.Timestamp(a)] = b
        elif isinstance(b, (int, float)) and a != "Total":
            month_days[a] = int(b)
    stop_if(set(site.SHIP_TO_NO) - set(areas), f"no area for job sites {set(site.SHIP_TO_NO) - set(areas)}")
    return dict(eq=eq, site=site, line=line, inv=inv, tel=tel, areas=areas, paper=paper, closed=closed,
                month_days=month_days)


# ---------------------------------------------------------------- one row per unit per day on rent

def build_days(x, start, end):
    cal = pd.DataFrame({"DAY": pd.date_range(start, end)})
    cal["WORK"] = ~cal.DAY.dt.dayofweek.isin(DAYS_OFF) & ~cal.DAY.isin(list(x["closed"]))
    for m, g in cal.groupby(cal.DAY.dt.to_period("M")):
        name = m.strftime("%B")
        stop_if(name not in x["month_days"], f"the work calendar does not cover {name}")
        whole = len(g) == m.days_in_month
        stop_if(whole and g.WORK.sum() != x["month_days"][name],
                f"{name}: {g.WORK.sum()} working days, customer's calendar says {x['month_days'][name]}")

    ln = x["line"].copy()
    ln["DAY"] = [pd.date_range(max(a, start), min(b, end) if pd.notna(b) else end)
                 for a, b in zip(ln.ON_RENT_DT, ln.OFF_RENT_DT)]
    d = ln.explode("DAY").dropna(subset="DAY")
    d["DAY"] = pd.to_datetime(d.DAY)
    stop_if(d.duplicated(["CONTRACT_NO", "LINE_NO", "DAY"]).any(), "two units on one contract line on one day")
    stop_if(d.duplicated(["EQUIP_KEY", "DAY"]).any(), "one unit on two contract lines on one day")

    # Rent by day
    r = x["inv"][x["inv"].CHARGE_CD == "RENT"].copy()
    stop_if(r.PERIOD_FROM.isna().any() or r.PERIOD_TO.isna().any(), "a RENT row has no period")
    r["PER_DAY"] = r.AMT / ((r.PERIOD_TO - r.PERIOD_FROM).dt.days + 1)
    r["DAY"] = [pd.date_range(a, b) for a, b in zip(r.PERIOD_FROM, r.PERIOD_TO)]
    r = r.explode("DAY")
    r["DAY"] = pd.to_datetime(r.DAY)
    recon = {"extract": x["inv"].loc[x["inv"].CHARGE_CD == "RENT", "AMT"].sum(),
             "before": r.loc[r.DAY < start, "PER_DAY"].sum(), "after": r.loc[r.DAY > end, "PER_DAY"].sum()}
    r = r[r.DAY.between(start, end)].groupby(["CONTRACT_NO", "LINE_NO", "DAY"], as_index=False).PER_DAY.sum()
    d = d.merge(r.rename(columns={"PER_DAY": "RENT"}), on=["CONTRACT_NO", "LINE_NO", "DAY"], how="outer", indicator=True)
    stop_if((d._merge == "right_only").any(), "rent was billed for days with no unit on the line")
    stop_if((d._merge == "left_only").any(), "units were on rent on days with no rent billed")
    d = d.drop(columns="_merge")
    recon["in_range"] = d.RENT.sum()
    stop_if(abs(recon["extract"] - recon["before"] - recon["after"] - recon["in_range"]) > 0.01, "rent does not reconcile")

    d = (d.merge(x["eq"], on="EQUIP_KEY", how="left", validate="m:1")
          .merge(x["site"][["SHIP_TO_KEY", "SHIP_TO_NO"]], on="SHIP_TO_KEY", how="left", validate="m:1")
          .merge(x["tel"][["EQUIP_KEY", "DAY", "ENGINE_HRS"]], on=["EQUIP_KEY", "DAY"], how="left", validate="1:1")
          .merge(cal, on="DAY", how="left"))
    d["AREA"] = d.SHIP_TO_NO.map(x["areas"])
    d["JOB_SITE"] = d.SHIP_TO_NO.map(x["paper"])
    d["TYPE"] = d.CAT_CLASS.map(TYPE_NAMES).fillna(d.CLASS_DESC)
    d["METERED"] = d.METERED_FLG == "Y"
    d["REPORTED"] = d.METERED & d.ENGINE_HRS.notna()
    d["SILENT"] = d.METERED & ~d.REPORTED
    d["RAN"] = d.REPORTED & (d.ENGINE_HRS >= USED_HRS)
    d["MONTH"] = d.DAY.dt.to_period("M").dt.to_timestamp()
    return d.sort_values(["EQUIP_KEY", "DAY"]).reset_index(drop=True), cal, recon


# ---------------------------------------------------------------- answers

def machine_months(d):
    key = ["MONTH", "AREA", "CONTRACT_NO", "LINE_NO", "EXCH_SEQ"]
    w = d[d.WORK]
    g = d.groupby(key).agg(
        SHIP_TO_NO=("SHIP_TO_NO", "first"), JOB_SITE=("JOB_SITE", "first"), TYPE=("TYPE", "first"),
        CAT_CLASS=("CAT_CLASS", "first"), UNIT_NO=("UNIT_NO", "first"), MAKE=("MAKE", "first"), MODEL=("MODEL", "first"),
        ON=("ON_RENT_DT", "first"), OFF=("OFF_RENT_DT", "first"), DAYS=("DAY", "size"), RENT=("RENT", "sum"),
        METERED=("METERED", "first"))
    g["WORKDAYS"] = w.groupby(key).size()
    for c in ["REPORTED", "RAN", "SILENT"]:
        g[c] = w.groupby(key)[c].sum()
    g["HOURS"] = d.groupby(key).ENGINE_HRS.sum()
    g[["WORKDAYS", "REPORTED", "RAN", "SILENT"]] = g[["WORKDAYS", "REPORTED", "RAN", "SILENT"]].fillna(0).astype(int)
    g = g.reset_index()
    # A swap is one machine on rent, not two: count the last unit on the line that month
    last = g.groupby(["MONTH", "CONTRACT_NO", "LINE_NO"]).EXCH_SEQ.transform("max")
    g["COUNT"] = (g.EXCH_SEQ == last).astype(int)
    return g.sort_values(["MONTH", "AREA", "CAT_CLASS", "UNIT_NO"]).reset_index(drop=True)


def peaks(d, by):
    """Most on rent, most running, and the most that could have been running if silent units ran."""
    g = d.groupby(by + ["DAY"]).agg(ON=("DAY", "size"), RUN=("RAN", "sum"), SILENT=("SILENT", "sum"))
    g["HIGH"] = g.RUN + g.SILENT
    out = g.groupby(by)[["ON", "RUN", "HIGH"]].max()
    out["DAYS_AT"] = (g.RUN == g.RUN.groupby(level=by).transform("max")).groupby(level=by).sum()
    out["ALL_RAN"] = (g.RUN == g.ON).mul(g.ON == g.ON.groupby(level=by).transform("max")).groupby(level=by).any()
    return out


def find_sits(d, cal, end):
    first_work, sits = cal.loc[cal.WORK, "DAY"].min(), []
    for (_, _, _), g in d[d.METERED].groupby(["CONTRACT_NO", "LINE_NO", "EXCH_SEQ"]):
        rows, run = list(g.itertuples()), []

        def close(how, day=None):
            if len(run) >= SIT_DAYS:
                a, b = run[0].DAY, run[-1].DAY
                span = g[g.DAY.between(a, b)]
                sits.append(dict(UNIT_NO=run[0].UNIT_NO, MAKE=run[0].MAKE, MODEL=run[0].MODEL, TYPE=run[0].TYPE,
                                 CATEGORY=run[0].CATEGORY, AREA=run[0].AREA, JOB_SITE=run[0].JOB_SITE,
                                 CONTRACT=f"{run[0].CONTRACT_NO}-{run[0].LINE_NO}", FIRST=a, LAST=b, N=len(run),
                                 RENT=span.RENT.sum(), HOURS=span.ENGINE_HRS.sum(), HOW=how, HOW_DAY=day,
                                 EARLIER=a == first_work and run[0].ON_RENT_DT < a, ON=run[0].ON_RENT_DT,
                                 DAY_RATE=run[0].RATE_DAY, WEEK_RATE=run[0].RATE_WEEK, CYCLE_RATE=run[0].RATE_4WK))
            run.clear()

        for r in rows:
            if r.RAN:
                close("ran", r.DAY)
            elif r.WORK and r.SILENT:
                close("silent", r.DAY)
            elif r.WORK:
                run.append(r)
        last = rows[-1]
        close("still" if pd.isna(last.OFF_RENT_DT) or last.OFF_RENT_DT > end else "off", last.OFF_RENT_DT)
    s = pd.DataFrame(sits, columns=None if sits else ["UNIT_NO", "TYPE", "CATEGORY", "AREA", "RENT", "HOW", "FIRST", "HOURS", "CYCLE_RATE"])
    s["STILL"] = s.HOW == "still"
    return s.sort_values(["STILL", "RENT"], ascending=[False, False]).reset_index(drop=True)


def cycle_start(on, day):
    return on + pd.Timedelta(days=(day - on).days // CYCLE * CYCLE)


def rerate(days, day_rate, week_rate, cycle_rate):
    """Short last bill: whole weeks plus days, never more than the next rate up."""
    w, q = divmod(days, 7)
    return min(cycle_rate, w * week_rate + min(q * day_rate, week_rate))


def check_rerate(x):
    """Does rerate() reproduce every short bill in the extract? The call-off comparison rests on it."""
    i = x["inv"][(x["inv"].CHARGE_CD == "RENT") & (x["inv"].DOC_TYPE == "INV")]
    i = i.merge(x["line"].drop_duplicates(["CONTRACT_NO", "LINE_NO"])[["CONTRACT_NO", "LINE_NO", "RATE_DAY", "RATE_WEEK", "RATE_4WK"]])
    n = (i.PERIOD_TO - i.PERIOD_FROM).dt.days + 1
    i, n = i[n < CYCLE], n[n < CYCLE]
    ok = [abs(rerate(k, a, b, c) - amt) < 0.01 for k, a, b, c, amt in zip(n, i.RATE_DAY, i.RATE_WEEK, i.RATE_4WK, i.AMT)]
    return sum(ok), len(ok)


def rent_after(s, end, last_day):
    """Rent billed from the cycle open at `end` through a last day on rent of `last_day`."""
    c, total = cycle_start(s.ON, end), 0
    while c + pd.Timedelta(days=CYCLE) <= last_day:
        total, c = total + s.CYCLE_RATE, c + pd.Timedelta(days=CYCLE)
    return total + rerate((last_day - c).days + 1, s.DAY_RATE, s.WEEK_RATE, s.CYCLE_RATE)


def silent_spells(d, tel):
    out = []
    for k, g in d[d.SILENT].groupby("EQUIP_KEY"):
        spell = (g.DAY.diff().dt.days != 1).cumsum()
        for _, q in g.groupby(spell):
            t = tel[tel.EQUIP_KEY == k].set_index("DAY").sort_index()
            a, b = q.DAY.min(), q.DAY.max()
            before, after = t[t.index < a], t[t.index > b]
            moved = None
            if len(before) and len(after) and (after.index[0] - b).days == 1:
                moved = round(after.HOUR_METER.iloc[0] - after.ENGINE_HRS.iloc[0] - before.HOUR_METER.iloc[-1], 1)
            f = q.iloc[0]
            out.append(dict(UNIT_NO=f.UNIT_NO, TYPE=f.TYPE, AREA=f.AREA, JOB_SITE=f.JOB_SITE, FIRST=a, LAST=b,
                            WORKDAYS=int(q.WORK.sum()), MOVED=moved, CYCLE_RATE=f.RATE_4WK,
                            STILL=b == d.DAY.max() and (pd.isna(f.OFF_RENT_DT) or f.OFF_RENT_DT > b)))
    cols = ["UNIT_NO", "TYPE", "AREA", "JOB_SITE", "FIRST", "LAST", "WORKDAYS", "MOVED", "CYCLE_RATE", "STILL"]
    return pd.DataFrame(out, columns=cols).sort_values("FIRST").reset_index(drop=True)


# ---------------------------------------------------------------- words

def dt(t, year=False):
    return f"{t:%b} {t.day}" + (f", {t.year}" if year else "")


def money(v):
    return f"${v:,.0f}"


def listing(a):
    a = list(a)
    return a[0] if len(a) == 1 else " and ".join(a) if len(a) == 2 else ", ".join(a[:-1]) + " and " + a[-1]


def count(n, one, many=None):
    words = "zero one two three four five six seven eight nine".split()
    return f"{words[n] if n < 10 else n} {one if n == 1 else one + 's' if many is None else many}"


def cap(s):
    return s[0].upper() + s[1:]


def short(t):
    """'Scissor lift, 19 ft electric' -> '19 ft electric scissor lift'"""
    a, _, b = t.partition(", ")
    return f"{b} {a.lower()}" if b else t


# ---------------------------------------------------------------- workbook

def write_book(path, x, d, cal, recon, start, end, calloff):
    mm, sits, quiet = machine_months(d), find_sits(d, cal, end), silent_spells(d, x["tel"])
    months = sorted(mm.MONTH.unique())
    nm = len(months)
    areas = list(dict.fromkeys(x["areas"].values()))
    areas = [a for a in areas if a in set(mm.AREA)]
    types = list(d.drop_duplicates("CAT_CLASS").sort_values("CAT_CLASS").TYPE)
    metered = [t for t in types if d.loc[d.TYPE == t, "METERED"].any()]
    unmetered = [t for t in types if t not in metered]
    pa, py, pm = peaks(d, ["AREA", "TYPE"]), peaks(d, ["TYPE"]), peaks(d, ["TYPE", "MONTH"])
    still = sits[sits.STILL]
    last = d[d.DAY == end]
    period = f"{start:%B} through {end:%B %Y}" if start.year == end.year else f"{start:%B %Y} through {end:%B %Y}"

    wb = xlsxwriter.Workbook(str(path))
    wb.set_properties({"title": f"Rental review, {period}", "author": "", "company": ""})
    NAVY, PALE, LINE, AMBER = "#1F3A5F", "#EAF0F7", "#BFC8D2", "#FCE4C4"
    base = {"font_name": "Calibri", "font_size": 11, "valign": "vcenter"}
    cache = {}

    def F(**k):
        key = tuple(sorted(k.items()))
        if key not in cache:
            cache[key] = wb.add_format({**base, **k})
        return cache[key]

    head = dict(bold=True, bg_color=NAVY, font_color="white", text_wrap=True, border=1, border_color=LINE)
    body = dict(border=1, border_color=LINE)
    tot = dict(body, bold=True, bg_color=PALE)
    USD, USDC, PCT, DATE = "$#,##0", "$#,##0.00", "0%", "mmm d, yyyy"

    S = {n: wb.add_worksheet(n) for n in ["Answers", "Rent", "Used", "Most at once", "Sitting", "Machine by month", "Notes"]}
    for n, ws in S.items():
        ws.hide_gridlines(2)
        ws.set_landscape()
        ws.set_paper(1)
        ws.set_margins(0.4, 0.4, 0.5, 0.5)
        ws.fit_to_pages(1, 0 if n == "Machine by month" else 1)
        if n in ("Rent", "Used"):
            ws.set_portrait()
        ws.set_footer("&L&8&A&R&8Page &P of &N")

    def title(ws, t, *subs):
        ws.set_row(0, 28)
        ws.write(0, 0, t, F(bold=True, font_size=18, font_color=NAVY))
        for i, s in enumerate(subs, 1):
            ws.write(i, 0, s, F(font_color="#444444"))

    # ------------------------------------------------ Machine by month (the detail the formulas read)
    ws = S["Machine by month"]
    title(ws, "Machine by month", "One row per machine per month. The Rent and Used pages add up from here. Use the arrows to filter.")
    cols = [("Month", "MONTH", 10, "mmm yyyy"), ("Area", "AREA", 14, None), ("Job site no.", "SHIP_TO_NO", 13, None),
            ("Job site", "JOB_SITE", 34, None), ("Type", "TYPE", 31, None), ("Class", "CAT_CLASS", 10, None),
            ("Unit no.", "UNIT_NO", 10, None), ("Make", "MAKE", 13, None), ("Model", "MODEL", 14, None),
            ("Contract", "CONTRACT_NO", 10, None), ("Line", "LINE_NO", 6, "0"), ("On rent from", "ON", 13, DATE),
            ("Called off or swapped", "OFF", 13, DATE), ("Machine count (a swap counts once)", "COUNT", 14, "0"),
            ("Days on rent", "DAYS", 9, "0"), ("Rent", "RENT", 11, USDC), ("Meter", "METERED", 8, None),
            ("Working days on rent", "WORKDAYS", 11, "0"), ("Working days reported", "REPORTED", 11, "0"),
            ("Working days used", "RAN", 11, "0"), ("Working days with no report", "SILENT", 12, "0"),
            ("Hours run, all days", "HOURS", 10, "#,##0.0")]
    L = {}
    for j, (h, f, w, nf) in enumerate(cols):
        ws.set_column(j, j, w, None)
        ws.write(3, j, h, F(**head))
        L[f] = col(j)
        for i, v in enumerate(mm[f], 4):
            fm = F(**body, **({"num_format": nf} if nf else {}), **({"align": "center"} if f in ("MONTH", "METERED", "LINE_NO", "COUNT") else {}))
            noread = f in ("REPORTED", "RAN", "SILENT", "HOURS") and not mm.METERED[i - 4]
            if f == "METERED":
                ws.write(i, j, "Yes" if v else "No", fm)
            elif noread or pd.isna(v):
                ws.write_blank(i, j, None, fm)
            elif isinstance(v, pd.Timestamp):
                ws.write_datetime(i, j, v.to_pydatetime(), fm)
            elif isinstance(v, str):
                ws.write_string(i, j, v, fm)
            else:
                ws.write_number(i, j, float(v), fm)
    n0, n1 = 5, 4 + len(mm)
    ws.set_row(3, 48)
    ws.autofilter(3, 0, n1 - 1, len(cols) - 1)
    ws.freeze_panes(4, 7)
    ws.repeat_rows(3)
    ws.ignore_errors({"number_stored_as_text": f"A1:V{n1}"})
    rng = lambda f: f"'Machine by month'!${L[f]}${n0}:${L[f]}${n1}"

    def pull(field, month=None, area=None, type_=None):
        """SUMIFS text plus its value. month/area/type_ are (cell reference, value) pairs."""
        q, parts = mm, [rng(field)]
        for f, p in [("MONTH", month), ("AREA", area), ("TYPE", type_)]:
            if p:
                parts += [rng(f), p[0]]
                q = q[q[f] == p[1]]
        return f"SUMIFS({','.join(parts)})" if len(parts) > 1 else f"SUM({parts[0]})", q[field].sum()

    def blocks():
        yield "Whole yard, by area", [(a, None) for a in areas]
        yield "Whole yard, by type", [(None, t) for t in types]
        for a in areas:
            have = set(mm.loc[mm.AREA == a, "TYPE"])
            yield a, [(a, t) for t in types if t in have]

    # ------------------------------------------------ Rent
    ws = S["Rent"]
    title(ws, "What you had on rent and the rent you paid",
          "Rent only, before tax, less down-time credits. No delivery, pickup, fuel, damage waiver or environmental fees.",
          "Machines on rent = machines on rent at any time in the month. A machine and its swapped replacement count once.")
    ws.set_column(0, 0, 15); ws.set_column(1, 1, 32); ws.set_column(2, 1 + nm, 7.5)
    ws.set_column(2 + nm, 2 + nm, 2); ws.set_column(3 + nm, 2 + 2 * nm, 11); ws.set_column(3 + 2 * nm, 3 + 2 * nm, 12)
    c0, r0 = 2, 3 + nm
    ws.merge_range(3, c0, 3, c0 + nm - 1, "Machines on rent", F(**{**head, "align": "center"}))
    ws.merge_range(3, r0, 3, r0 + nm, "Rent paid", F(**{**head, "align": "center"}))
    ws.write(3, 0, "", F(**head)); ws.write(3, 1, "", F(**head))
    ws.write(4, 0, "Area", F(**head)); ws.write(4, 1, "Type", F(**head))
    for j, m in enumerate(months):
        for b in (c0, r0):
            ws.write_datetime(4, b + j, pd.Timestamp(m).to_pydatetime(), F(**{**head, "align": "center", "num_format": "mmm"}))
    ws.write(4, r0 + nm, "Total", F(**{**head, "align": "center"}))
    ws.freeze_panes(5, 2); ws.repeat_rows(3, 4)
    i, rent_row = 5, {}
    for name, rows in blocks():
        ws.write(i, 0, name, F(bold=True, font_size=13, font_color=NAVY)); ws.set_row(i, 24); i += 1
        top = i
        for a, t in rows:
            ws.write(i, 0, a or "All areas", F(**body)); ws.write(i, 1, t or "All types", F(**body))
            ka = (f"$A{i+1}", a) if a else None
            kt = (f"$B{i+1}", t) if t else None
            for j, m in enumerate(months):
                f, v = pull("COUNT", (f"{col(c0+j)}$5", m), ka, kt)
                ws.write_formula(i, c0 + j, "=" + f, F(**body, num_format='0;-0;"–"', align="center"), v)
                f, v = pull("RENT", (f"{col(r0+j)}$5", m), ka, kt)
                ws.write_formula(i, r0 + j, "=" + f, F(**body, num_format='$#,##0;-$#,##0;"–"', align="right"), v)
            f, v = pull("RENT", None, ka, kt)
            ws.write_formula(i, r0 + nm, f"=SUM({cell(i, r0)}:{cell(i, r0+nm-1)})", F(**body, bold=True, num_format=USD), v)
            rent_row[(a, t)] = i
            i += 1
        ws.write(i, 0, "Total", F(**tot)); ws.write(i, 1, "", F(**tot))
        q = mm if name.startswith("Whole") else mm[mm.AREA == name]
        for j in list(range(c0, c0 + nm)) + list(range(r0, r0 + nm + 1)):
            f = "COUNT" if j < r0 else "RENT"
            k = j - c0 if j < r0 else j - r0
            v = q[f].sum() if k == nm else q.loc[q.MONTH == months[k], f].sum()
            ws.write_formula(i, j, f"=SUM({cell(top, j)}:{cell(i-1, j)})",
                             F(**tot, num_format="0", align="center") if f == "COUNT" else F(**tot, num_format=USD), v)
        rent_row[(name, "total")] = i
        i += 2
    ws.print_area(0, 0, i - 2, r0 + nm)

    # ------------------------------------------------ Used
    ws = S["Used"]
    title(ws, "How much of it got used",
          f"Used = ran half an hour or more that day. Percent = working days used, out of working days the machine was on rent and reported. "
          f"{cal.WORK.sum()} working days in all.",
          "Sundays and closed days are left out. So are days a machine's meter did not report. Shaded = used less than half the time.")
    ws.set_column(0, 0, 15); ws.set_column(1, 1, 32); ws.set_column(2, 1 + nm, 9); ws.set_column(2 + nm, 2 + nm, 10)
    ws.set_column(3 + nm, 5 + nm, 12)
    ws.write(3, 0, "Area", F(**head)); ws.write(3, 1, "Type", F(**head))
    for j, m in enumerate(months):
        ws.write_datetime(3, 2 + j, pd.Timestamp(m).to_pydatetime(), F(**{**head, "align": "center", "num_format": "mmm"}))
    for j, h in enumerate(["All months", "Days used", "Days reported", "Days with no report"]):
        ws.write(3, 2 + nm + j, h, F(**{**head, "align": "center"}))
    ws.set_row(3, 34); ws.freeze_panes(4, 2); ws.repeat_rows(3)
    i, used_row = 4, {}
    for name, rows in blocks():
        ws.write(i, 0, name, F(bold=True, font_size=13, font_color=NAVY)); ws.set_row(i, 24); i += 1
        whole = name.startswith("Whole")
        for a, t in rows + [(None if whole else name, "total")]:
            st = tot if t == "total" else body
            ws.write(i, 0, ("Total" if t == "total" else a or "All areas"), F(**st))
            ws.write(i, 1, "" if t == "total" else t or "All types", F(**st))
            ka = ((f'"{a}"' if t == "total" else f"$A{i+1}"), a) if a else None
            kt = (f"$B{i+1}", t) if t and t != "total" else None
            if t in unmetered:
                ws.merge_range(i, 2, i, 5 + nm, "not metered", F(**body, italic=True, font_color="#666666", align="center"))
                i += 1
                continue
            for j in range(nm + 1):
                km = (f"{col(2+j)}$4", months[j]) if j < nm else None
                fu, vu = pull("RAN", km, ka, kt); fr, vr = pull("REPORTED", km, ka, kt)
                fm = F(**st, num_format=PCT, align="center", **({} if j < nm or t == "total" else {"bold": True}))
                ws.write_formula(i, 2 + j, f'=IFERROR({fu}/{fr},"–")' if j < nm else
                                 f'=IFERROR({cell(i, 3+nm)}/{cell(i, 4+nm)},"–")', fm, vu / vr if vr else "–")
            for j, f in enumerate(["RAN", "REPORTED", "SILENT"]):
                fx, v = pull(f, None, ka, kt)
                ws.write_formula(i, 3 + nm + j, "=" + fx, F(**st, num_format="#,##0", align="center"), v)
            used_row[(a, t)] = i
            i += 1
        i += 1
    ws.conditional_format(4, 2, i, 2 + nm, {"type": "formula", "criteria": "=AND(ISNUMBER(C5),ROUND(C5,2)<0.5)",
                                             "format": wb.add_format({"bg_color": AMBER})})
    ws.print_area(0, 0, i - 2, 5 + nm)

    # ------------------------------------------------ Most at once
    ws = S["Most at once"]
    title(ws, "The most of each type on rent at once, and the most running on the same day",
          "On rent = most on rent on any one day. Running = most that ran half an hour or more on the same day, any day of the week.",
          "The whole-yard Running number is how many you would have needed if the areas shared. Areas peaked on different days, so do not add across.")
    ws.set_column(0, 0, 32); ws.set_column(1, 2 * len(areas), 8.5)
    wy = 1 + 2 * len(areas)
    ws.set_column(wy, wy + 3, 11)
    ws.write(4, 0, "", F(**head)); ws.write(5, 0, "Type", F(**head))
    ctr = {**head, "align": "center"}
    for k, a in enumerate(areas):
        ws.merge_range(4, 1 + 2 * k, 4, 2 + 2 * k, a, F(**ctr))
        ws.write(5, 1 + 2 * k, "On rent", F(**ctr)); ws.write(5, 2 + 2 * k, "Running", F(**ctr))
    ws.merge_range(4, wy, 4, wy + 3, "Whole yard", F(**ctr))
    for k, h in enumerate(["On rent", "Running (needed if shared)", "Fewer if shared", "Days it got that high"]):
        ws.write(5, wy + k, h, F(**ctr))
    ws.set_row(5, 48)
    i, stars = 6, []
    for t in types:
        ws.write(i, 0, t, F(**body))
        m = t in metered
        num, nomet = F(**body, align="center", num_format="0"), F(**body, align="center", italic=True, font_color="#666666")
        for k, a in enumerate(areas):
            if (a, t) in pa.index:
                p = pa.loc[(a, t)]
                ws.write(i, 1 + 2 * k, p.ON, num)
                if m and p.HIGH > p.RUN:
                    ws.write(i, 2 + 2 * k, f"{p.RUN} to {p.HIGH}", num); stars.append(t)
                else:
                    ws.write(i, 2 + 2 * k, p.RUN if m else "no meter", num if m else nomet)
            else:
                ws.write(i, 1 + 2 * k, "–", num); ws.write(i, 2 + 2 * k, "–", num)
        p = py.loc[t]
        b = F(**tot, align="center", num_format="0")
        ws.write(i, wy, p.ON, b)
        if not m:
            for k in (1, 2, 3):
                ws.write(i, wy + k, "no meter", F(**{**tot, "bold": False}, align="center", italic=True, font_color="#666666"))
        elif p.HIGH > p.RUN:
            stars.append(t)
            ws.write(i, wy + 1, f"{p.RUN} to {p.HIGH}", b)
            lo = p.ON - p.HIGH
            ws.write(i, wy + 2, f"{lo} to {p.ON - p.RUN}", b)
            ws.write(i, wy + 3, p.DAYS_AT, b)
        else:
            ws.write(i, wy + 1, p.RUN, b)
            ws.write_formula(i, wy + 2, f"={cell(i, wy)}-{cell(i, wy+1)}", b, p.ON - p.RUN)
            ws.write(i, wy + 3, p.DAYS_AT, b)
        i += 1
    if stars:
        ws.write(i, 0, f"A range means a machine's meter was not reporting on a day that could have been the peak. The higher number counts it as running.",
                 F(italic=True, font_color="#444444"))
    i += 2
    ws.write(i, 0, "Whole yard, month by month", F(bold=True, font_size=13, font_color=NAVY)); i += 1
    ws.write(i, 0, "", F(**head)); ws.write(i + 1, 0, "Type", F(**head))
    for k, m in enumerate(months):
        ws.merge_range(i, 1 + 2 * k, i, 2 + 2 * k, f"{pd.Timestamp(m):%B}", F(**ctr))
        ws.write(i + 1, 1 + 2 * k, "On rent", F(**ctr)); ws.write(i + 1, 2 + 2 * k, "Running", F(**ctr))
    i += 2
    for t in types:
        ws.write(i, 0, t, F(**body))
        for k, m in enumerate(months):
            have = (t, m) in pm.index
            p = pm.loc[(t, m)] if have else None
            ws.write(i, 1 + 2 * k, p.ON if have else "–", num)
            v = "–" if not have else "no meter" if t not in metered else f"{p.RUN} to {p.HIGH}" if p.HIGH > p.RUN else p.RUN
            ws.write(i, 2 + 2 * k, v, nomet if v == "no meter" else num)
        i += 1
    ws.freeze_panes(0, 1)
    ws.print_area(0, 0, i, max(wy + 3, 2 * nm))

    # ------------------------------------------------ Sitting
    ws = S["Sitting"]
    ws.set_column(0, 0, 10); ws.set_column(1, 1, 31); ws.set_column(2, 2, 21); ws.set_column(3, 3, 14)
    ws.set_column(4, 4, 34); ws.set_column(5, 5, 12); ws.set_column(6, 7, 13); ws.set_column(8, 8, 10)
    ws.set_column(9, 9, 12); ws.set_column(10, 10, 10); ws.set_column(11, 11, 32)
    title(ws, f"Every time a machine sat {SIT_DAYS} or more working days in a row",
          f"Sat = reported in and ran less than half an hour, every working day. Rent covers every calendar day from the first sitting day through the last.",
          f"Shaded = still on rent and still sitting on {end:%B} {end.day}. Those are first, then the rest, highest rent first.")
    H = ["Unit no.", "Type", "Make and model", "Area", "Job site", "Contract and line", "First day sitting", "Last day sitting",
         "Working days", "Rent while it sat", "Hours on meter while it sat", "What happened next"]
    for j, h in enumerate(H):
        ws.write(4, j, h, F(**head))
    ws.set_row(4, 48)
    i = 5
    for s in sits.itertuples():
        st = dict(body, bg_color=AMBER) if s.STILL else body
        nxt = {"still": f"STILL SITTING on {end:%B} {end.day}", "ran": "Ran again", "off": "Called off",
               "silent": "Stopped reporting"}[s.HOW] + (f" {dt(s.HOW_DAY)}" if s.HOW != "still" else "")
        if s.EARLIER:
            nxt += "; may have started sitting earlier"
        for j, v in enumerate([s.UNIT_NO, s.TYPE, f"{s.MAKE} {s.MODEL}", s.AREA, s.JOB_SITE, s.CONTRACT]):
            ws.write_string(i, j, v, F(**st))
        ws.write_datetime(i, 6, s.FIRST.to_pydatetime(), F(**st, num_format=DATE, align="center"))
        ws.write_datetime(i, 7, s.LAST.to_pydatetime(), F(**st, num_format=DATE, align="center"))
        ws.write(i, 8, s.N, F(**st, align="center")); ws.write(i, 9, s.RENT, F(**st, num_format=USD))
        ws.write(i, 10, s.HOURS, F(**st, num_format="0.0", align="center"))
        ws.write(i, 11, nxt, F(**st, bold=bool(s.STILL)))
        i += 1
    for j in range(12):
        ws.write(i, j, "", F(**tot))
    ws.write(i, 0, "Total", F(**tot))
    if len(sits):
        ws.write_formula(i, 9, f"=SUM(J6:J{i})", F(**tot, num_format=USD), sits.RENT.sum())
    ws.freeze_panes(5, 1); ws.repeat_rows(4)
    ok, nshort = check_rerate(x)
    saving = None
    if calloff and len(still) and ok == nshort:
        d1, d2 = calloff
        i += 3
        ws.write(i, 0, f"Calling off the {len(still)} still sitting: {dt(d1)} or {dt(d2)}", F(bold=True, font_size=13, font_color=NAVY)); i += 1
        ws.write(i, 0, "You are billed every 28 days in advance, and the last bill is cut back to the days used. The two rent columns add up, for each machine, the 28-day bill "
                       f"it was on at {dt(end)} and any bill since.", F(font_color="#444444")); i += 1
        ws.write(i, 0, f"It assumes each one is still on rent, and the cut-back works as it did on all {nshort} short bills in this extract. Your account manager should confirm it.",
                 F(font_color="#444444")); i += 2
        H = ["Unit no.", "Type", "Make and model", "Area", "Job site", "Contract and line", "28-day rent", "Next 28-day bill starts",
             f"Rent if last day is {dt(d1)}", f"Rent if last day is {dt(d2)}", "Extra for waiting"]
        for j, h in enumerate(H):
            ws.write(i, j, h, F(**head))
        ws.set_row(i, 48)
        i += 1; top = i
        for s in still.itertuples():
            a, b = rent_after(s, end, d1), rent_after(s, end, d2)
            nxt = cycle_start(s.ON, d1) + pd.Timedelta(days=CYCLE)
            for j, v in enumerate([s.UNIT_NO, s.TYPE, f"{s.MAKE} {s.MODEL}", s.AREA, s.JOB_SITE, s.CONTRACT]):
                ws.write_string(i, j, v, F(**body))
            ws.write(i, 6, s.CYCLE_RATE, F(**body, num_format=USD))
            ws.write_datetime(i, 7, nxt.to_pydatetime(), F(**body, num_format=DATE, align="center"))
            ws.write(i, 8, a, F(**body, num_format=USD)); ws.write(i, 9, b, F(**body, num_format=USD))
            ws.write_formula(i, 10, f"={cell(i, 9)}-{cell(i, 8)}", F(**body, num_format=USD), b - a)
            i += 1
        A = sum(rent_after(s, end, d1) for s in still.itertuples()); B = sum(rent_after(s, end, d2) for s in still.itertuples())
        saving = B - A
        for j in range(11):
            ws.write(i, j, "", F(**tot))
        ws.write(i, 0, "Total", F(**tot))
        for j, v in [(6, still.CYCLE_RATE.sum()), (8, A), (9, B), (10, B - A)]:
            ws.write_formula(i, j, f"=SUM({cell(top, j)}:{cell(i-1, j)})", F(**tot, num_format=USD), v)
    ws.ignore_errors({"number_stored_as_text": "A1:A200"})
    ws.print_area(0, 0, i, 11)

    # ------------------------------------------------ Notes
    ws = S["Notes"]
    ws.set_column(0, 0, 33); ws.set_column(1, 1, 33); ws.set_column(2, 2, 16); ws.set_column(3, 4, 15); ws.set_column(5, 5, 14); ws.set_column(6, 6, 56)
    title(ws, "How this was counted, and what we could not see")
    wrap = F(text_wrap=True, valign="top"); i = 2

    def sec(t):
        nonlocal i
        ws.write(i, 0, t, F(bold=True, font_size=13, font_color=NAVY)); ws.set_row(i, 24); i += 1

    sec("How it was counted")
    nonwork_runs = int((~d.WORK & d.RAN).sum())
    for t, s, h in [
        ("Rent", "Rent billed for the period, less down-time credits. Each bill is spread evenly over the days it covers, so bills that cross the first or last day are split and Sundays carry a share. "
                 "We took billed rent as paid; payments were not checked.", 32),
        ("On rent", "First day through the day you called it off or it was swapped, both counted. Days waiting for our truck are not on rent and not counted.", 18),
        ("Areas", "From your list. " + "; ".join(f"{a} = {listing(dict.fromkeys(x['paper'][n] for n in x['areas'] if x['areas'][n] == a))}" for a in areas) + ".", 32),
        ("Working days", f"From your calendar: Monday through Saturday less {len([c for c in x['closed'] if start <= c <= end])} closed days. "
                         f"Machines ran half an hour or more {nonwork_runs} times on Sundays and closed days. Those are not in the percent used.", 18),
        ("Sitting", "A day with no report ends a sitting stretch, because the machine may have run. So does a half hour or more on a Sunday or closed day.", 18),
        ("Dollars", "Shown to the nearest dollar, so a column can look $1 off its total.", 18)]:
        ws.write(i, 0, t, F(bold=True, valign="top"))
        ws.merge_range(i, 1, i, 6, s, wrap); ws.set_row(i, h); i += 1
    i += 1
    sec("Machines whose meter stopped reporting for a while")
    if len(quiet):
        for j, h in enumerate(["Unit no.", "Type", "Area", "First day silent", "Last day silent", "Working days left out", "What the hour meter says"]):
            ws.write(i, j, h, F(**head))
        ws.set_row(i, 34); i += 1
        for q in quiet.itertuples():
            say = ("Still silent at the end. No reading since, so we cannot tell." if q.STILL else
                   "No reading right after, so we cannot tell." if pd.isna(q.MOVED) else
                   f"Ran about {q.MOVED:.1f} hours while silent. It was working." if q.MOVED >= USED_HRS else "Did not run while silent.")
            st = dict(body, bg_color=AMBER) if q.STILL else body
            ws.write_string(i, 0, q.UNIT_NO, F(**st)); ws.write(i, 1, q.TYPE, F(**st)); ws.write(i, 2, q.AREA, F(**st))
            ws.write_datetime(i, 3, q.FIRST.to_pydatetime(), F(**st, num_format=DATE, align="center"))
            ws.write_datetime(i, 4, q.LAST.to_pydatetime(), F(**st, num_format=DATE, align="center"))
            ws.write(i, 5, q.WORKDAYS, F(**st, align="center")); ws.write(i, 6, say, F(**st, text_wrap=True)); i += 1
        ws.ignore_errors({"number_stored_as_text": "A1:A100"})
    else:
        ws.write(i, 0, "None."); i += 1
    i += 1
    if unmetered:
        sec("Machines with no meter")
        um = d[~d.METERED]
        ws.merge_range(i, 0, i, 6, f"{listing(unmetered)}: {um.UNIT_NO.nunique()} machines, {money(um.RENT.sum())} rent. They are in the rent, but our data cannot show whether they ran.", wrap)
        i += 2
    sec("Rent check against the invoices")
    top = i
    for t, v in [("Rent on every invoice in the extract", recon["extract"]), (f"Less days before {dt(start, True)}", -recon["before"]),
                 (f"Less days after {dt(end, True)}", -recon["after"])]:
        ws.write(i, 0, t, F(**body)); ws.write(i, 1, v, F(**body, num_format='$#,##0.00;-$#,##0.00')); i += 1
    ws.write(i, 0, "Rent in this workbook", F(**tot))
    ws.write_formula(i, 1, f"=SUM(B{top+1}:B{i})", F(**tot, num_format=USDC), recon["in_range"]); i += 1
    ws.write(i, 0, "Total on the Rent page", F(**body))
    ws.write_formula(i, 1, f"=Rent!{cell(rent_row[('Whole yard, by area', 'total')], r0+nm)}", F(**body, num_format=USDC), recon["in_range"]); i += 1
    ws.print_area(0, 0, i, 6)

    # ------------------------------------------------ Answers (front page)
    ws = S["Answers"]
    ws.set_column(0, 0, 34); ws.set_column(1, 1, 35); ws.set_column(2, 6, 17)
    big = 12
    ws.set_row(0, 30)
    ws.write(0, 0, f"Rental review, {period}", F(bold=True, font_size=20, font_color=NAVY))
    ws.write(1, 0, "Rent only, before tax. Used = ran half an hour or more on a working day.", F(font_color="#444444"))
    i = 3

    def q_head(t):
        nonlocal i
        ws.merge_range(i, 0, i, 6, t, F(bold=True, font_size=14, font_color="white", bg_color=NAVY, indent=1)); ws.set_row(i, 24); i += 1

    def say(t, lines=1, **fmt):
        nonlocal i
        ws.merge_range(i, 0, i, 6, t, F(font_size=big, text_wrap=True, **fmt)); ws.set_row(i, 17 * lines + 3); i += 1

    def heads(hs):
        nonlocal i
        for j, h in enumerate(hs):
            ws.write(i, j, h, F(**{**head, "bg_color": PALE, "font_color": NAVY, "align": "left" if j == 0 or h in ("Type", "Job site") else "center"}))
        ws.set_row(i, 32); i += 1

    rent, sat = d.RENT.sum(), sits.RENT.sum()
    q_head(f"Are you paying for machines that sit? Some: {money(sat)}, or {sat/rent:.0%} of the rent.")
    nl = int(sits.CATEGORY.isin(LIFTS).sum())
    say(f"{len(sits)} times, a machine sat {SIT_DAYS} or more working days in a row. Lifts were {nl} of the {len(sits)} and {money(sits[sits.CATEGORY.isin(LIFTS)].RENT.sum())} of that rent. "
        + (f"{cap(count(len(still), 'machine'))} {'was' if len(still) == 1 else 'were'} still on rent and still sitting on {end:%B} {end.day}. Keeping {'it' if len(still) == 1 else 'them'} costs "
           f"{money(still.CYCLE_RATE.sum())} every 28 days:" if len(still) else f"None were still sitting on {end:%B} {end.day}."), 2)
    if len(still):
        heads(["Unit no. and type", "Job site", "Area", "Sitting since", "Working days", "Rent while it sat", "28-day rent"])
        top = i
        for s in still.itertuples():
            ws.write(i, 0, f"{s.UNIT_NO}  {short(s.TYPE)}", F(**body)); ws.write(i, 1, s.JOB_SITE, F(**body)); ws.write(i, 2, s.AREA, F(**body, align="center"))
            ws.write(i, 3, dt(s.FIRST) + (" or earlier" if s.EARLIER else ""), F(**body, align="center"))
            ws.write(i, 4, s.N, F(**body, align="center"))
            ws.write_formula(i, 5, f"=Sitting!J{6 + s.Index}", F(**body, num_format=USD), s.RENT)
            ws.write(i, 6, s.CYCLE_RATE, F(**body, num_format=USD)); i += 1
        for j in range(5):
            ws.write(i, j, "Total" if j == 0 else "", F(**tot))
        for j, v in [(5, still.RENT.sum()), (6, still.CYCLE_RATE.sum())]:
            ws.write_formula(i, j, f"=SUM({cell(top, j)}:{cell(i-1, j)})", F(**tot, num_format=USD), v)
        i += 1
        if saving and saving > 0:
            say(f"Call off the ones you do not need by {calloff[0]:%A}, {dt(calloff[0])}. If all {count(len(still), '', '').strip()} are still sitting, waiting until {calloff[1]:%A}, {dt(calloff[1])}, would add about {money(saving)} (see the Sitting page).", bold=True)
    i += 1
    gap = py.loc[metered].copy(); gap["D"] = gap.ON - gap.RUN
    gap = gap[gap.D > 0].sort_values("D", ascending=False)
    if len(gap):
        t0 = gap.index[0]
        rest = [t for t in metered if t not in gap.index]
        n_on, n_sit = int((last.TYPE == t0).sum()), int((still.TYPE == t0).sum())
        r_end = int(pm.loc[(t0, months[-1])].RUN) if (t0, months[-1]) in pm.index else 0
        q_head(f"If the areas shared, how many would you need? {cap(short(t0))}s: {gap.RUN.iloc[0]} instead of {gap.ON.iloc[0]}. Little changes for other types.")
        own = pa[pa.index.get_level_values("TYPE").isin(metered)]
        say(("Alone, no area could have done with fewer: for each type, it had a day when every one it had was running. "
             if (own.RUN == own.ON).all() and own.ALL_RAN.all() else "")
            + ("Sharing cuts only these types" if len(rest) else "Sharing cuts these types") + ", with no spares counted:")
        heads(["Type", "Most running on the same day, whole yard (needed if shared)", "Most on rent at once", "Fewer if shared",
               f"On rent {dt(end)}", f"Most running in {end:%B}", f"Of those on rent {dt(end)}, sitting"])
        ws.set_row(i - 1, 48)
        for t, p in gap.iterrows():
            rg = p.HIGH > p.RUN
            pe = pm.loc[(t, months[-1])] if (t, months[-1]) in pm.index else None
            v = [t, f"{p.RUN} to {p.HIGH}" if rg else p.RUN, p.ON, f"{p.ON-p.HIGH} to {p.D}" if rg else p.D, int((last.TYPE == t).sum()),
                 pe.RUN if pe is not None else 0, int((still.TYPE == t).sum())]
            for j, z in enumerate(v):
                ws.write(i, j, z, F(**body) if j == 0 else F(**body, align="center", bold=j == 1))
            i += 1
        ranged = gap[gap.HIGH > gap.RUN]
        say(f"{cap(short(t0))}s: {n_on} were on rent on {end:%B} {end.day}, and no more than {r_end} ran on any one day in {end:%B}."
            + (f" Calling off the {count(n_sit, '', '').strip() if n_sit > 1 else 'one'} still sitting leaves {n_on - n_sit}." if n_sit else ""), bold=True)
        if len(ranged):
            say("The range is there because one machine's meter was not reporting on the busiest day. Plan on the higher number.")
    else:
        q_head("If the areas shared, how many would you need? As many as you had.")
        say("Every type had as many running on one day as you ever had on rent.")
    i += 1
    W = d[d.WORK & d.REPORTED]
    use_all = W.RAN.mean()
    q_head(f"What did you pay, and how much got used? {money(rent)} in rent. Machines ran {use_all:.0%} of working days.")
    mt = mm.groupby("MONTH").RENT.sum(); ut = W.groupby("TYPE").RAN.mean().sort_values()
    ma = mm.pivot_table(index="AREA", columns="MONTH", values="RENT", aggfunc="sum", fill_value=0)
    mv = (ma[months[-1]] - ma[months[0]]); up, dn = mv.idxmax(), mv.idxmin()
    mo = lambda m: f"{pd.Timestamp(m):%B}"
    au = W.pivot_table(index="AREA", columns="MONTH", values="RAN", aggfunc="mean")
    low = au[months[-1]].idxmin(); hi = au.loc[low].idxmax()
    trend = (f"{low} used its machines {au.loc[low, hi]:.0%} of working days in {mo(hi)} but only {au.loc[low, months[-1]]:.0%} in {mo(months[-1])}. "
             if au.loc[low, hi] - au.loc[low, months[-1]] >= 0.2 else "")
    say(trend + f"Rent went from {money(mt.iloc[0])} in {mo(months[0])} to {money(mt.iloc[-1])} in {mo(months[-1])}. {up} went from {money(ma.loc[up].iloc[0])} to {money(ma.loc[up].iloc[-1])}"
        + (f", and {dn} from {money(ma.loc[dn].iloc[0])} to {money(ma.loc[dn].iloc[-1])}. " if dn != up else ". ")
        + f"Least used: {listing(f'{short(t)}s ({ut[t]:.0%})' for t in ut.index[:3])}. Most used: {listing(f'{short(t)}s ({ut[t]:.0%})' for t in ut.index[::-1][:2])}.", 3 if trend else 2)
    heads(["Area", "Rent paid", "Working days used", f"Rent while sitting {SIT_DAYS}+ days", f"Still sitting {dt(end)}", f"Machines on rent {dt(end)}", f"Working days used, {end:%B}"])
    for a in areas + [None]:
        st = body if a else tot
        ws.write(i, 0, a or "Whole yard", F(**st))
        rr = rent_row[(a, None)] if a else rent_row[("Whole yard, by area", "total")]
        ur = used_row[(a, None)] if a else used_row[(None, "total")]
        q = W[W.AREA == a] if a else W
        sa = sits[sits.AREA == a] if a else sits
        ws.write_formula(i, 1, f"=Rent!{cell(rr, r0+nm)}", F(**st, num_format=USD, align="center"), mm.loc[mm.AREA == a, "RENT"].sum() if a else rent)
        ws.write_formula(i, 2, f"=Used!{cell(ur, 2+nm)}", F(**st, num_format=PCT, align="center"), q.RAN.mean())
        ws.write(i, 3, sa.RENT.sum(), F(**st, num_format=USD, align="center"))
        ws.write(i, 4, int(sa.STILL.sum()), F(**st, align="center"))
        ws.write(i, 5, int((last.AREA == a).sum()) if a else len(last), F(**st, align="center"))
        ws.write_formula(i, 6, f"=Used!{cell(ur, 1+nm)}", F(**st, num_format=PCT, align="center"), q[q.MONTH == months[-1]].RAN.mean()); i += 1
    i += 1
    qs = quiet[quiet.STILL]
    if len(qs) or unmetered:
        q_head("What we cannot tell you")
        for q in qs.itertuples():
            say(f"Unit {q.UNIT_NO}, the {short(q.TYPE)} at {q.JOB_SITE}, has not reported since {dt(q.FIRST - pd.Timedelta(days=1))}. It is still on rent at {money(q.CYCLE_RATE)} every 28 days. Someone should go look at it.")
        if unmetered:
            um = d[~d.METERED]
            say(f"{listing(short(t).capitalize() + 's' if k == 0 else short(t) + 's' for k, t in enumerate(unmetered))} have no meters, so we cannot say how much they ran. They were {money(um.RENT.sum())} of the rent.")
    ws.print_area(0, 0, i - 1, 6)
    ws.set_zoom(90)
    ws.activate()
    wb.close()
    return mm, sits, quiet, py, saving


def main():
    p = argparse.ArgumentParser(description="Build the customer rental review workbook.")
    p.add_argument("--in", dest="folder", default="inputs")
    p.add_argument("--areas", help="customer's areas and calendar workbook (default: the .xlsx in the input folder)")
    p.add_argument("--out", default="output/Blakeley_rental_review_Feb-Jul_2026.xlsx")
    p.add_argument("--start", default="2026-02-01")
    p.add_argument("--end", default="2026-07-31")
    p.add_argument("--calloff", nargs=2, metavar=("DATE1", "DATE2"), help="two last-day-on-rent dates to compare")
    a = p.parse_args()
    start, end = pd.Timestamp(a.start), pd.Timestamp(a.end)
    if a.areas is None:
        found = [f for f in Path(a.folder).glob("*.xlsx") if not f.name.startswith("~")]
        stop_if(len(found) != 1, "put one areas and calendar workbook in the input folder, or name it with --areas")
        a.areas = found[0]
    x = read_extract(a.folder, a.areas)
    d, cal, recon = build_days(x, start, end)
    off = [pd.Timestamp(t) for t in a.calloff] if a.calloff else None
    mm, sits, quiet, py, saving = write_book(a.out, x, d, cal, recon, start, end, off)
    print(f"Manifest totals match. Rent {recon['extract']:,.2f} - {recon['before']:,.2f} before - {recon['after']:,.2f} after = {recon['in_range']:,.2f}")
    w = d[d.WORK & d.REPORTED]
    print(f"Used {w.RAN.sum():,} of {len(w):,} working days reported ({w.RAN.mean():.1%}); {int((d.WORK & d.SILENT).sum())} working days with no report")
    print(f"Sits: {len(sits)}, rent {sits.RENT.sum():,.2f}; still sitting {int(sits.STILL.sum())}, rent {sits[sits.STILL].RENT.sum():,.2f}")
    print(f"Wrote {a.out}")


if __name__ == "__main__":
    main()
