# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## build\_usage.py

[Open the file](output/build_usage.py) · Python code, 50 KB

```
#!/usr/bin/env python3
"""
331 West 36th Street - tenant electric, lease year September 1, 2025 to August 31, 2026

Reads the job folder and writes hourly_clean.csv and tenant_month.xlsx in one run.

    python build_usage.py <folder with the source files> <folder for the results>

Needs Python 3.9+, pandas, numpy, openpyxl, python-docx, xlsxwriter.

Everything that is not read from a file is in the block headed FACTS FROM THE SITE LOG,
with the log entry it comes from. Source files are never altered.

Order of work
  1. Read both gateway exports, the utility download, the schedule, the roll and the read rounds.
  2. "As recorded": the export taken at its word (its channel label, its time stamp, the
     multiplier on schedule rev. 5). kWh = (reading at end of hour - reading at start) x multiplier.
  3. Put the readings right: gateway 2 clock, channels 2 and 3, stray 0.00 / blank readings,
     register rollover, M-06 replacement and its old multiplier.
  4. Place registered kWh in hours where a gateway was not listening (GW1 outage, M-12 comm loss).
  5. Estimate what a Submeter did not register (M-04 phase C, M-06 dead). Rider E-4.
  6. Charge each hour to a tenant or to Owner; take M-11 out of M-10; total by month.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import openpyxl
import docx
import xlsxwriter

NY = "America/New_York"
def ny(s): return pd.Timestamp(s, tz=NY).tz_convert("UTC")
def utc(s): return pd.Timestamp(s, tz="UTC")

START, END = ny("2025-09-01 00:00"), ny("2026-09-01 00:00")
METERS = [f"M-{i:02d}" for i in range(1, 14)]
GW1, GW2 = METERS[:6], METERS[6:]

# ------------------------------------------------------------------ FACTS FROM THE SITE LOG
# 5/14/2026 11:10  GW2 rebooted, clock set "off my phone". The unit keeps UTC, so New York time
#                  went in as UTC: stamps run 4 h slow until the firmware push of 6/23 14:10.
GW2_LAST_GOOD_STAMP = utc("2026-05-14 15:00")      # 11:00 am New York, last reading before the reboot
GW2_LAST_SLOW_STAMP = utc("2026-06-23 14:00")      # last stamp before the firmware push
GW2_SLOW_BY = pd.Timedelta(hours=4)
# 6/23/2026 14:10  Firmware 4.2, "Channel list reloaded". Up to then channels 2 and 3 carried each
#                  other's labels (read rounds 9/30 and 1/14, panel-off of 10/22). Right since.
SWAP = ("M-08", "M-09")
# 10/31/2025 (Friday afternoon) to 11/3/2025 9:20  GW1 unplugged. Meters never lost power.
GW1_OUT = (ny("2025-10-31 15:30"), ny("2025-11-03 09:30"))   # last reading before, first after
# 6/2/2026 9:10    M-12 comm plug half out. Display running normally. Gateway repeated one reading.
M12_OUT = (ny("2026-05-29 19:30"), ny("2026-06-02 09:30"))   # last live reading, first live reading
# 12/3/2025 13:15  Electrician closes M-04 cabinet. 2/19/2026 10:45  phase C lead found out, landed.
M04_BAD = (ny("2025-12-03 13:15"), ny("2026-02-19 10:45"))
M04_AMPS = (122, 118, 121)                         # A, B, C on 2/19 after the repair
M04_MISSING_PER_REGISTERED = 0.5                   # two phases of three register 2/3; the rest is 1/2 of that
# 2/26/2026 13:40  M-06 found dead and replaced. Old CTs 200:5 (x40). New unit starts at 3.18, x80.
M06_LAST_LIVE, M06_SWAPPED = ny("2026-02-05 10:30"), ny("2026-02-26 13:40")
M06_FIRST_NEW = ny("2026-02-26 14:00")
M06_OLD_MULT, M06_NEW_START = 40, 3.18
# Zeros the log explains: 2nd floor main off 12/1 10:00 to 1/20 7:00; LP-8 main off 10/22 9:00-12:30.
TRUE_ZERO = [("M-02", ny("2025-12-01 10:00"), ny("2026-01-20 07:00")),
             ("M-09", ny("2025-10-22 09:00"), ny("2025-10-22 12:30"))]
# ------------------------------------------------------------------ FACTS FROM THE RIDER AND DRAWING
HOLIDAYS = {"2025-09-01": "Labor Day", "2025-11-27": "Thanksgiving Day", "2025-12-25": "Christmas Day",
            "2026-01-01": "New Year's Day", "2026-05-25": "Memorial Day",
            "2026-07-03": "Independence Day, observed (July 4 is a Saturday)"}
NETTED = ("M-10", "M-11")                          # riser E-601 rev. 4: M-11 is fed from LP-9, behind M-10
UNIT_METER = {"Ground": "M-07", "2": "M-02", "3": "M-03", "4": "M-04", "5": "M-05", "6": "M-06", "7": "M-08",
              "8": "M-09", "900": "M-10", "910": "M-11", "10": "M-12", "11, 12": "M-13"}
HOUSE = "Owner: house (M-01)"
VACANT = "Owner: 2nd floor, vacant and before commencement (M-02)"
UNACC = "Unaccounted-for usage"


# ================================================================== 1. READ
def read_folder(src):
    s = {}
    g1 = pd.read_csv(src / "gw1_register_export.csv", comment="#")
    # GW1 stamps New York time. No stamp falls in the repeated hour of 11/2 (it is inside the outage).
    g1.index = pd.to_datetime(g1.pop("timestamp")).dt.tz_localize(NY, ambiguous="raise").dt.tz_convert("UTC")
    g2 = pd.read_csv(src / "gw2_register_export.csv")
    g2["stamp"] = pd.to_datetime(g2.pop("time_utc"), utc=True)
    s["g1"], s["g2"] = g1, g2

    u = pd.read_csv(src / "utility_interval_usage.csv", skiprows=5)
    end = pd.to_datetime(u["Interval End"], format="%m/%d/%Y %H:%M") + pd.Timedelta(hours=5)   # EST all year
    u.index = end.dt.tz_localize("UTC") - pd.Timedelta(minutes=15)
    u = u[(u.index >= START) & (u.index < END)]
    assert len(u) == 8760 * 4 and u.Usage.notna().all()
    s["u30"] = u.Usage.resample("30min").sum()
    s["est30"] = (u.Status == "E").resample("30min").max().astype(bool)

    ws = openpyxl.load_workbook(src / "submeter_schedule.xlsx", data_only=True)["Meters"]
    s["mult"] = {r[0]: r[6] for r in ws.iter_rows(min_row=5, values_only=True) if r[0]}
    ws = openpyxl.load_workbook(src / "commercial_roll.xlsx", data_only=True).active
    roll = []
    for r in ws.iter_rows(min_row=5, values_only=True):
        if r[0] is None: continue
        a = max(ny(str(r[4].date())), START); b = min(ny(str((r[5] + pd.Timedelta(days=1)).date())), END)
        roll.append(dict(unit=str(r[0]), tenant=r[1], meter=UNIT_METER[str(r[0])], start=a, end=b))
    s["roll"] = roll

    tabs = [t for t in docx.Document(str(src / "site_log.docx")).tables if t.rows[0].cells[0].text == "Meter"]
    s["rounds"] = [(d, *[c.text.strip() for c in r.cells])
                   for d, t in zip(("2025-09-30", "2026-01-14", "2026-07-16"), tabs) for r in t.rows[1:]]
    assert len(s["rounds"]) == 39 and sorted(s["mult"]) == METERS
    return s


STAMPS = pd.date_range(START, END, freq="30min")
HALF = STAMPS[:-1]
HOURS = STAMPS[:-1:2]
LOCAL = HOURS.tz_convert(NY)
MONTH = LOCAL.strftime("%Y-%m")
MONTHS = sorted(set(MONTH))
ON_PEAK = ((LOCAL.hour >= 8) & (LOCAL.hour < 22) & (LOCAL.dayofweek < 5)
           & ~LOCAL.strftime("%Y-%m-%d").isin(list(HOLIDAYS)))
def within(idx, a, b): return (idx >= a) & (idx < b)
def hourly(x): return x.iloc[::2].set_axis(HOURS) + x.iloc[1::2].set_axis(HOURS)


# ================================================================== 2-3. READINGS
def face_readings(s):
    """The export at its word: label, stamp, first reading logged where a stamp appears twice."""
    g2 = s["g2"].drop_duplicates("stamp", keep="first").set_index("stamp")
    return pd.concat([s["g1"].reindex(STAMPS), g2.reindex(STAMPS)], axis=1)[METERS]

def true_readings(s, clock=True, swap=True):
    g2 = s["g2"].copy()
    old_labels = g2.stamp <= GW2_LAST_SLOW_STAMP
    if clock:
        second = g2.stamp.duplicated(keep="first")      # 11:30Z-15:00Z on 5/14 is logged twice
        assert second.sum() == 8
        slow = second | ((g2.stamp > GW2_LAST_GOOD_STAMP) & old_labels)
        g2.loc[slow, "stamp"] += GW2_SLOW_BY
        g2 = g2.sort_values("stamp"); old_labels = old_labels.reindex(g2.index)
        assert (g2.stamp.diff().dropna() == pd.Timedelta(minutes=30)).all()     # no hole, no overlap left
    else:
        keep = ~g2.stamp.duplicated(keep="first"); g2 = g2[keep]; old_labels = old_labels[keep]
    if swap:
        a, b = SWAP
        x, y = g2[a].copy(), g2[b].copy()
        g2[a], g2[b] = x.where(~old_labels, y), y.where(~old_labels, x)
    return pd.concat([s["g1"].reindex(STAMPS), g2.set_index("stamp").reindex(STAMPS)], axis=1)[METERS]

def cumulative(R, s, bad=True, rolled=True, old_mult=True):
    """Running kWh on each Submeter. Returns it with the list of stray readings that were bridged."""
    R = R.copy(); bridged = []
    if bad:
        hole = R.isna() | (R == 0)
        for m in METERS:
            for t in R.index[hole[m]]:
                i = R.index.get_loc(t)
                if 0 < i < len(R) - 1 and not hole[m].iloc[i - 1] and not hole[m].iloc[i + 1]:
                    bridged.append((m, t, R[m].iloc[i]))
                    R.iloc[i, R.columns.get_loc(m)] = (R[m].iloc[i - 1] + R[m].iloc[i + 1]) / 2
                else:
                    R.iloc[i, R.columns.get_loc(m)] = np.nan
    C = R * pd.Series(s["mult"], dtype=float)
    k_old = M06_OLD_MULT if old_mult else s["mult"]["M-06"]
    before = R.index < M06_FIRST_NEW
    C.loc[before, "M-06"] = R.loc[before, "M-06"] * k_old
    if rolled:
        last_old = R.loc[M06_LAST_LIVE, "M-06"]
        C.loc[~before, "M-06"] += last_old * k_old - M06_NEW_START * s["mult"]["M-06"]
        for m, size in (("M-03", 10_000), ("M-13", 1_000_000)):
            d = R[m].ffill().diff()
            drop = d.index[d < -0.9 * size]
            assert len(drop) == 1
            C.loc[C.index >= drop[0], m] += size * s["mult"][m]
    return C, bridged


# ================================================================== 4-5. GAPS AND ESTIMATES
SLOT = (HALF.tz_convert(NY).dayofweek * 48 + HALF.tz_convert(NY).hour * 2 + HALF.tz_convert(NY).minute // 30)
IS_HOL = HALF.tz_convert(NY).strftime("%Y-%m-%d").isin(list(HOLIDAYS))

def pattern(kwh30, target, good, weeks=4):
    """Average of the same weekday and half hour over the 4 weeks before and after, good readings only."""
    t = HALF[target]
    use = good & ~IS_HOL & within(HALF, t[0] - pd.Timedelta(weeks=weeks), t[-1] + pd.Timedelta(weeks=weeks))
    avg = kwh30[use].groupby(SLOT[use]).mean()
    return pd.Series(avg.reindex(SLOT[target]).values, t)

def net_sum(D):      # M-11 is inside M-10, so it must not be counted twice
    return D.drop(columns="M-11").sum(axis=1)

def solve(s):
    """Final half-hour kWh: what each Submeter registered, and what it failed to register."""
    C, bridged = cumulative(true_readings(s), s)
    D = C.diff().shift(-1).iloc[:-1]
    U = s["u30"].set_axis(HALF); Uest = s["est30"].set_axis(HALF)
    out1, out12 = within(HALF, *GW1_OUT), within(HALF, *M12_OUT)
    bad04 = within(HALF, M04_BAD[0].floor("30min"), M04_BAD[1].ceil("30min"))
    bad06 = within(HALF, M06_LAST_LIVE, M06_FIRST_NEW)

    # GW1 outage: total per meter from its own readings, spread on its own usual pattern
    for m in GW1:
        tot = C.loc[GW1_OUT[1], m] - C.loc[GW1_OUT[0], m]
        p = pattern(D[m], out1, ~out1)
        D.loc[out1, m] = p * tot / p.sum()

    # Normal unaccounted-for usage: straight line on utility kWh over the hours with every meter good
    h_ok = hourly(pd.Series(~(out1 | out12 | bad04 | bad06 | Uest), HALF).astype(int)) == 2
    Uh, gap = hourly(U), hourly(U - net_sum(D))
    b, a = np.polyfit(Uh[h_ok], gap[h_ok], 1)
    fit = dict(a=a, b=b, sd=(gap - a - b * Uh)[h_ok].std(), n=int(h_ok.sum()))
    normal = a / 2 + b * U

    # M-12 comm loss: total from its own readings, spread on what the utility meter leaves for it
    tot12 = C.loc[M12_OUT[1], "M-12"] - C.loc[M12_OUT[0], "M-12"]
    left = (U - net_sum(D.assign(**{"M-12": 0.0})) - normal)[out12].clip(lower=0)
    fit["m12_balance"], fit["m12_register"] = left.sum(), tot12
    pat12 = pattern(D["M-12"], out12, ~out12)
    fit["m12_pattern"] = pat12 * tot12 / pat12.sum()
    D.loc[out12, "M-12"] = left * tot12 / left.sum()

    # M-04: phase C missing. Part-affected half hours at each end are pro-rated by minutes.
    share = pd.Series(0.0, HALF)
    for t in HALF[bad04]:
        mins = (min(t + pd.Timedelta(minutes=30), M04_BAD[1]) - max(t, M04_BAD[0])).total_seconds() / 60
        share[t] = mins / 30
    k = M04_MISSING_PER_REGISTERED
    lost = share * k / (1 + k)                                    # part of true use that did not register
    E = pd.DataFrame(0.0, HALF, METERS)
    E["M-04"] = D["M-04"] * lost / (1 - lost)

    # M-06 dead: what the utility meter leaves for it; usual pattern where the utility itself estimated
    left = (U - net_sum(D + E) - normal)[bad06]
    below = left[~Uest[bad06] & (left < 0)]; neg = (len(below), -below.sum())
    pat = pattern(D["M-06"], bad06, ~bad06 & ~out1)
    reg = D["M-06"][bad06]
    E.loc[bad06, "M-06"] = np.where(Uest[bad06], (pat - reg).clip(lower=0), left.clip(lower=0))
    fit.update(m06_neg=neg, m06_pattern=(pat - reg).clip(lower=0), m06_balance=left, m06_uest=Uest[bad06])
    return dict(C=C, D=D, E=E, U=U, Uest=Uest, fit=fit, bridged=bridged, h_ok=h_ok, gap=gap, Uh=Uh,
                normal=normal, bad04=bad04, bad06=bad06, out1=out1, out12=out12)


# ================================================================== 6. CHARGE AND TOTAL
def round_running(x):
    """Round the running total, not each hour, so a run of hours still adds to the readings."""
    return x.cumsum().round(3).diff().fillna(x.cumsum().round(3).iloc[0]).round(3)

def accounts(s):
    acc = pd.DataFrame("", HOURS, METERS)
    acc["M-01"] = HOUSE; acc["M-02"] = VACANT
    for r in s["roll"]:
        if r["tenant"] != "(vacant)":
            acc.loc[within(HOURS, r["start"], r["end"]), r["meter"]] = r["tenant"]
    return acc

def charge(clean):
    net = clean.copy(); net["M-10"] = (net["M-10"] - net["M-11"]).round(3)
    return net

def totals(net, est, acc, U, peak):
    """Month x account: kWh, On-Peak, Building Peak Hour, Estimated. Rounded to 0.01 kWh."""
    q = {}
    sel = {"kwh": np.ones(len(HOURS), bool), "on": ON_PEAK, "pk": HOURS.isin(list(peak.values()))}
    for name, src, f in (("kwh", net, "kwh"), ("on", net, "on"), ("pk", net, "pk"), ("est", est, "kwh"),
                         ("est_on", est, "on"), ("est_pk", est, "pk")):
        L = pd.DataFrame({"v": src.values.ravel(), "a": acc.values.ravel(), "m": np.repeat(MONTH, len(METERS)),
                          "k": np.repeat(sel[f], len(METERS))})
        T = L[L.k].pivot_table(index="a", columns="m", values="v", aggfunc="sum", fill_value=0.0)
        q[name] = T.reindex(index=sorted(set(L.a)), columns=MONTHS).fillna(0).round(2)
    for name in ("kwh", "on", "pk"):
        q["U_" + name] = U[sel[name]].groupby(MONTH[sel[name]]).sum().reindex(MONTHS).round(2)
    return q


def main(src, dst):
    s = read_folder(src); dst.mkdir(parents=True, exist_ok=True)
    f = solve(s); acc = accounts(s)

    # ---- hourly: registered + estimated
    reg = hourly(f["D"]).apply(round_running)
    est = hourly(f["E"]).apply(round_running)
    clean = (reg + est).round(3); net = charge(clean)
    assert clean.notna().all().all() and (net > -0.0005).all().all()
    U = hourly(f["U"]).round(2); uest = hourly(f["Uest"].astype(int)) > 0

    # ---- Building Peak Hour: greatest registered hour on the utility meter
    peak, second = {}, {}
    for m in MONTHS:
        top = U[(MONTH == m) & ~uest.values].nlargest(2)
        assert top.iloc[0] > top.iloc[1] and U[MONTH == m].max() == top.iloc[0]
        peak[m], second[m] = top.index[0], top.index[1]

    # ---- as recorded
    face = face_readings(s)
    rs, re_ = face.iloc[:-1:2], face.iloc[2::2].set_axis(HOURS)
    rec = ((re_ - rs) * pd.Series(s["mult"], dtype=float)).round(3)

    # ---- readings used (blank where a reading was bridged, missing or failed)
    tr = true_readings(s).mask(lambda x: x == 0)
    us, ue = tr.iloc[:-1:2].copy(), tr.iloc[2::2].set_axis(HOURS).copy()
    mult_used = pd.DataFrame({m: float(s["mult"][m]) for m in METERS}, HOURS)
    mult_used.loc[HOURS < M06_SWAPPED.floor("h"), "M-06"] = M06_OLD_MULT

    # ---- status, in words
    S = {m: [[] for _ in HOURS] for m in METERS}
    def tag(m, a, b, text):
        for i in np.flatnonzero(within(HOURS, a.floor("h"), b)): S[m][i].append(text)
    swap_end = GW2_LAST_SLOW_STAMP + GW2_SLOW_BY
    for m, o in (SWAP, SWAP[::-1]): tag(m, START, swap_end, f"channel labels crossed: taken from column {o}")
    tag("M-08", swap_end, swap_end + pd.Timedelta(hours=1), "channel labels crossed: start reading from column M-09")
    tag("M-09", swap_end, swap_end + pd.Timedelta(hours=1), "channel labels crossed: start reading from column M-08")
    for m in GW2: tag(m, GW2_LAST_GOOD_STAMP, swap_end + pd.Timedelta(hours=1), "clock 4 h slow: stamps moved 4 h later")
    tag("M-06", START, M06_LAST_LIVE, "multiplier 40 for the old unit, not 80")
    for m, t, v in f["bridged"]:
        if t.minute == 0 and START < t < END:
            what = "blank" if pd.isna(v) else "0.00"
            i = HOURS.get_loc(t)
            for j in (i - 1, i): S[m][j].append(f"one {what} reading bridged between its neighbors")
    for m, size in (("M-03", "10,000"), ("M-13", "1,000,000")):
        drop = tr[m].ffill().diff().idxmin()
        tag(m, (drop - pd.Timedelta(minutes=1)), drop, f"register rolled over: {size} added")
    for m in GW1: tag(m, GW1_OUT[0], GW1_OUT[1], "gateway 1 off: metered total spread on the meter's usual pattern")
    tag("M-12", M12_OUT[0], M12_OUT[1], "M-12 not heard by gateway: metered total spread on the utility balance")
    tag("M-04", M04_BAD[0], M04_BAD[1], "ESTIMATED in part: phase C not registered, half of registered kWh added")
    ub = uest.values
    for i in np.flatnonzero(within(HOURS, M06_LAST_LIVE.floor("h"), M06_FIRST_NEW)):
        S["M-06"][i].append("ESTIMATED: meter dead, " + ("usual pattern for the hour (utility meter also estimated)"
                            if ub[i] else "utility meter less all other use"))
    S["M-06"][HOURS.get_loc(M06_SWAPPED.floor("h"))].append("new unit from 1:40 pm: (3.29 - 3.18) x 80 = 8.8 registered, rest estimated")
    S["M-06"][HOURS.get_loc(M06_LAST_LIVE.floor("h"))].append("registered to 10:30 am, rest estimated")
    for m, a, b in TRUE_ZERO:
        assert (clean[m][within(HOURS, a.ceil("h"), b.floor("h"))] == 0).all()
        for i in np.flatnonzero(within(HOURS, a, b.floor("h"))): S[m][i].append("zero is real: panel off per site log")
    for m in METERS:
        st = pd.Series(["; ".join(x) if x else "as recorded" for x in S[m]], HOURS)
        plain = st.isin(["as recorded", "zero is real: panel off per site log"])
        assert (rec[m][plain] - clean[m][plain]).abs().max() < 0.002, m          # unchanged rows are unchanged
        S[m] = st
        blank = st.str.contains("gateway 1 off|not heard|bridged|ESTIMATED: ")
        us.loc[blank & us[m].isna(), m] = np.nan
        if m == "M-12":
            us.loc[within(HOURS, M12_OUT[0].ceil("h"), M12_OUT[1]), m] = np.nan
            ue.loc[within(HOURS, M12_OUT[0].floor("h"), M12_OUT[1].floor("h")), m] = np.nan
        if m == "M-06":
            us.loc[within(HOURS, M06_LAST_LIVE, M06_FIRST_NEW), m] = np.nan
            ue.loc[within(HOURS, M06_LAST_LIVE.floor("h"), M06_FIRST_NEW.floor("h")), m] = np.nan

    frames = []
    for m in METERS:
        dec = 2 if m in GW1 else 1
        fmt = lambda x: x.map(lambda v: "" if pd.isna(v) else f"{v:.{dec}f}")
        frames.append(pd.DataFrame({
            "meter": m, "hour_start_new_york": LOCAL.strftime("%Y-%m-%d %H:%M"),
            "utc_offset": [f"{o[:3]}:{o[3:]}" for o in LOCAL.strftime("%z")],
            "reading_start_recorded": fmt(rs[m]).values, "reading_end_recorded": fmt(re_[m]).values,
            "multiplier_recorded": s["mult"][m], "kwh_recorded": rec[m].values,
            "kwh_clean": clean[m].values, "kwh_estimated": est[m].values, "status": S[m].values,
            "reading_start_used": fmt(us[m]).values, "reading_end_used": fmt(ue[m]).values,
            "multiplier_used": mult_used[m].astype(int).values,
            "on_peak": np.where(ON_PEAK, "Y", "N"),
            "building_peak_hour": np.where(HOURS.isin(list(peak.values())), "Y", "N"),
            "charged_to": acc[m].values, "kwh_charged": net[m].values}))
    H = pd.concat(frames, ignore_index=True)
    assert len(H) == 13 * 8760 and not H.duplicated(["meter", "hour_start_new_york", "utc_offset"]).any()
    H.to_csv(dst / "hourly_clean.csv", index=False)

    q = totals(net, est, acc, U, peak)
    extra = side_tables(s, f, net, clean, est, acc, U, peak, q, tr)
    write_workbook(dst / "tenant_month.xlsx", s, q, peak, second, U, net, extra)
    print(f"hourly_clean.csv: {len(H):,} rows. tenant_month.xlsx: lease year utility {q['U_kwh'].sum():,.2f} kWh.")
    return dict(s=s, f=f, q=q, peak=peak, extra=extra, net=net, clean=clean, est=est, U=U, acc=acc)


# ================================================================== SIDE TABLES: changes, other choices, checks
def side_tables(s, f, net, clean, est, acc, U, peak, q, tr):
    on = pd.Series(ON_PEAK, HOURS); pk = pd.Series(HOURS.isin(list(peak.values())), HOURS)
    three = lambda X: (X.sum(), X[on.values].sum(), X[pk.values].sum())
    x = {}

    # ---- A. step by step from recorded to clean, per meter
    def hours_of(C): return C.iloc[::2].diff().shift(-1).iloc[:-1].fillna(0)
    face = true_readings(s, clock=False, swap=False)
    steps = [("As recorded (hours with no reading count as nil)", hours_of(cumulative(face, s, False, False, False)[0]))]
    steps.append(("Stray 0.00 and blank readings bridged", hours_of(cumulative(face, s, True, False, False)[0])))
    steps.append(("Register rollover (M-03, M-13); M-06 register restart", hours_of(cumulative(face, s, True, True, False)[0])))
    steps.append(("M-06 old unit at 40, not 80", hours_of(cumulative(face, s)[0])))
    steps.append(("Channels of M-08 and M-09 uncrossed", hours_of(cumulative(true_readings(s, clock=False), s)[0])))
    cur = hours_of(cumulative(true_readings(s), s)[0]); steps.append(("Gateway 2 clock put right", cur.copy()))
    regd = clean - est
    for name, ms in (("Gateway 1 outage: metered kWh placed in hours", GW1), ("M-12 comm loss: metered kWh placed in hours", ["M-12"])):
        cur = cur.copy(); w = f["out1"] if ms == GW1 else f["out12"]
        hh = HOURS.isin(HALF[w].floor("h")); cur.loc[hh, ms] = regd.loc[hh, ms]; steps.append((name, cur))
    for name, m in (("M-04 phase C estimated (Rider E-4)", "M-04"), ("M-06 dead meter estimated (Rider E-4)", "M-06")):
        cur = cur.copy(); cur[m] = clean[m]; steps.append((name, cur))
    assert (cur - clean).abs().max().max() < 0.01
    cur = net.copy(); steps.append(("M-11 taken out of M-10", cur))
    x["steps"] = []
    for i, label in enumerate(("kWh", "On-Peak kWh", "kWh in Building Peak Hours")):
        rows, prev = [], None
        for name, X in steps:
            v = three(X)[i]; rows.append((name, v if prev is None else v - prev)); prev = v
        rows.append(("Charged to tenants and Owner", prev)); x["steps"].append((label, rows))

    # ---- B. what another choice would have done (other choice minus ours)
    alt = []
    def add(topic, ours, other, m_changes):
        """m_changes: {meter: replacement hourly series of charged kWh}"""
        for m, y in m_changes.items():
            d = y - net[m]
            for who in pd.unique(acc[m]):
                w = (acc[m] == who)
                alt.append((topic, ours, other, who, m, d[w].sum(), d[w & on].sum(), d[w & pk].sum()))
    D, E = f["D"], f["E"]
    bad04h = within(HOURS, M04_BAD[0].floor("h"), M04_BAD[1])
    t4 = "M-04, phase C not registered"; o4 = "Add one half of registered kWh, from 12/3 1:15 pm to 2/19 10:45 am"
    r4 = net["M-04"] - est["M-04"]
    ratio = M04_AMPS[2] / (M04_AMPS[0] + M04_AMPS[1])
    add(t4, o4, "No estimate; bill what registered", {"M-04": r4})
    add(t4, o4, f"Use the amps read on 2/19: C is {ratio:.4f} of A+B, not 0.5", {"M-04": r4 + est["M-04"] * ratio / 0.5})
    early = hourly(D["M-04"].where(within(HALF, ny("2025-12-03 08:30"), ny("2025-12-03 13:00")), 0)) * 0.5
    cut = M04_BAD[0].floor("30min")
    early.loc[cut.floor("h")] += D["M-04"][cut] * 0.5 - E["M-04"][cut]
    add(t4, o4, "Start when the cabinet was opened, 8:30 am", {"M-04": net["M-04"] + early})
    t6 = "M-06, dead 2/5 to 2/26"; o6 = "Utility meter less all other use; usual pattern for the 48 hours the utility estimated"
    e6 = hourly(pd.Series(f["fit"]["m06_pattern"], HALF).fillna(0))
    add(t6, o6, "Usual pattern for every hour (4 weeks before and after)", {"M-06": net["M-06"] - est["M-06"] + e6})
    add(t6, o6, "No estimate; bill what registered", {"M-06": net["M-06"] - est["M-06"]})
    ue6 = f["fit"]["m06_uest"]                        # the 48 hours, usual pattern scaled to the utility's two-day total
    scale = f["fit"]["m06_balance"][ue6].sum() / f["fit"]["m06_pattern"][ue6].sum()
    add(t6, o6, "For the 48 hours, scale the usual pattern to what the utility's own two-day estimate leaves",
        {"M-06": net["M-06"] + hourly(f["fit"]["m06_pattern"][ue6].reindex(HALF).fillna(0)) * (scale - 1)})
    amp6 = hourly(pd.Series(E["M-04"], HALF)) * (ratio / 0.5 - 1) * within(HOURS, M06_LAST_LIVE, M04_BAD[1])
    amp6 = amp6.where(est["M-06"] > 0, 0).where(~(hourly(f["Uest"].astype(int)) > 0), 0)
    add(t6, o6, "Same method, with M-04 on the 2/19 amps ratio", {"M-06": net["M-06"] - amp6})
    add("M-06 multiplier before 2/26", "40: the log says the old CTs were 200:5", "80, as schedule rev. 5 now reads",
        {"M-06": net["M-06"] + (net["M-06"] - est["M-06"]).where(HOURS < M06_LAST_LIVE, 0)})
    w = HOURS < GW2_LAST_SLOW_STAMP + GW2_SLOW_BY
    add("M-08 and M-09 labels to 6/23", "Cross them back", "Leave the export's labels",
        {"M-08": net["M-08"].where(~w, net["M-09"]), "M-09": net["M-09"].where(~w, net["M-08"])})
    add("M-11 behind M-10", "Bill Northlight M-10 less M-11", "Bill M-10 in full (Suite 910 billed twice)", {"M-10": clean["M-10"]})
    n1 = within(HALF, *GW1_OUT)
    even = {m: net[m] - hourly(D[m].where(n1, 0)) + hourly(pd.Series(np.where(n1, D[m][n1].sum() / n1.sum(), 0), HALF)) for m in GW1}
    add("Gateway 1 outage 10/31 to 11/3", "Spread each meter's known total on its usual pattern", "Spread it evenly", even)
    n12 = within(HALF, *M12_OUT)
    base12 = net["M-12"] - hourly(D["M-12"].where(n12, 0))
    t12 = "M-12 not heard 5/29 to 6/2"; o12 = "Spread the known total on the utility balance"
    add(t12, o12, "Spread it on M-12's usual pattern", {"M-12": base12 + hourly(f["fit"]["m12_pattern"].reindex(HALF).fillna(0))})
    add(t12, o12, "Spread it evenly", {"M-12": base12 + hourly(pd.Series(np.where(n12, D["M-12"][n12].sum() / n12.sum(), 0), HALF))})
    jump = pd.Series(0.0, HOURS); jump[M12_OUT[1].floor("h")] = D["M-12"][n12].sum()
    add(t12, o12, "Leave it all in the hour it arrived", {"M-12": base12 + jump})
    # clock left alone: an hour keeps its kWh but is read under a stamp 4 h earlier
    shifted = {}
    win = within(HOURS, GW2_LAST_GOOD_STAMP, GW2_LAST_SLOW_STAMP + GW2_SLOW_BY)
    lab = HOURS.where(~win, HOURS - GW2_SLOW_BY)
    for m in GW2: shifted[m] = net[m].groupby(lab).sum().reindex(HOURS).fillna(0)
    add("Gateway 2 clock, 5/14 to 6/23", "Move the stamps 4 h later", "Leave them", shifted)
    x["alt"] = [a for a in alt if max(abs(a[5]), abs(a[6]), abs(a[7])) >= 0.05]
    # month split of the same alternatives at the two month ends that matter
    ms = []
    def msplit(topic, m, y, mon):
        ms.append((topic, acc[m][MONTH == mon].iloc[0], m, mon, net[m][MONTH == mon].sum(), y[MONTH == mon].sum() - net[m][MONTH == mon].sum()))
    for m in GW1: msplit("Gateway 1 outage spread evenly", m, even[m], "2025-10")
    msplit("M-12 spread on its usual pattern", "M-12", base12 + hourly(f["fit"]["m12_pattern"].reindex(HALF).fillna(0)), "2026-05")
    msplit("M-12 spread evenly", "M-12", base12 + hourly(pd.Series(np.where(n12, D["M-12"][n12].sum() / n12.sum(), 0), HALF)), "2026-05")
    msplit("M-12 left in the hour it arrived", "M-12", base12 + jump, "2026-05")
    x["month_split"] = ms
    x["timing"] = [(acc[m][out].iloc[0], m, lab_, net[m][out & (MONTH == mon)].sum(), mon)
                   for m, w_, lab_ in [(m, f["out1"], "Gateway 1 outage") for m in GW1] + [("M-12", f["out12"], "M-12 comm loss")]
                   for out in [HOURS.isin(HALF[w_].floor("h"))]
                   for mon in sorted(set(MONTH[out]))]
    x["timing_tot"] = [(m, (f["C"].loc[b, m] - f["C"].loc[a, m])) for ms_, (a, b) in ((GW1, GW1_OUT), (["M-12"], M12_OUT)) for m in ms_]

    # ---- C. checks
    rr = []
    face_r = true_readings(s, clock=True, swap=False)
    for d, m, serial, t, val in s["rounds"]:
        at = ny(f"{d} {t}"); lo = at.floor("30min"); fr = (at - lo) / pd.Timedelta(minutes=30)
        g = lambda R: R[m][lo] + (R[m][lo + pd.Timedelta(minutes=30)] - R[m][lo]) * fr
        rr.append((d, t, m, serial, float(val), g(face_r), g(tr), g(tr) - float(val), s["mult"][m] if not (m == "M-06" and at < M06_SWAPPED) else 40))
    x["rounds"] = rr
    fit = f["fit"]; c = []
    c.append(("Normal unaccounted-for usage, kWh per hour", "Least squares, hours with every meter good and utility actual",
              f"{fit['a']:.4f} + {fit['b']:.6f} x utility kWh; {fit['n']:,} hours; hourly scatter (standard deviation) {fit['sd']:.2f} kWh"))
    ex = f["gap"] - fit["a"] - fit["b"] * f["Uh"]
    w = within(HOURS, M04_BAD[0].ceil("h"), M06_LAST_LIVE.floor("h"))
    x["m04_ratio"] = ex[w].sum() / regd["M-04"][w].sum()
    c.append(("M-04: missing kWh found by the utility balance", "Excess unaccounted-for usage / M-04 registered kWh, 12/3 2 pm to 2/5 10 am",
              f"{x['m04_ratio']:.4f} over {w.sum():,} hours. We use 0.5. The 2/19 amps give {ratio:.4f}"))
    for lab_, a_, b_ in (("8:30 am to 1 pm", "2025-12-03 08:30", "2025-12-03 13:00"), ("1:30 to 6 pm", "2025-12-03 13:30", "2025-12-03 18:00")):
        w = within(HALF, ny(a_), ny(b_)); e30 = (f["U"] - net_sum(D) - f["normal"])[w]
        c.append((f"M-04: share missing on 12/3, {lab_}", "Excess unaccounted-for usage / M-04 registered kWh", f"{e30.sum() / D['M-04'][w].sum():.3f}"))
    c.append(("M-12: utility balance against its own register", "5/29 7:30 pm to 6/2 9:30 am", f"balance {fit['m12_balance']:.1f} kWh, register {fit['m12_register']:.1f} kWh"))
    # back-test: pretend M-06 was dead for other 3-week periods when it was in fact reading
    err_b, err_p = [], []; d6 = D["M-06"]; good = ~(f["bad06"] | f["out1"])
    for st in pd.date_range("2025-09-04", "2026-08-06", freq="7D"):
        w = within(HALF, ny(f"{st.date()} 10:30"), ny(f"{(st + pd.Timedelta(days=21)).date()} 14:00"))
        if (w & (f["bad04"] | f["bad06"] | f["out1"] | f["out12"])).any(): continue
        err_b.append((f["U"] - net_sum(D.assign(**{"M-06": 0.0})) - f["normal"])[w].sum() - d6[w].sum())
        err_p.append(pattern(d6, w, good & ~w).sum() - d6[w].sum())
    x["bt"] = (len(err_b), np.abs(err_b).max(), np.abs(err_p).max(), np.sqrt(np.mean(np.square(err_b))), np.sqrt(np.mean(np.square(err_p))))
    c.append(("M-06: methods tried on 3-week periods when it was reading", f"{x['bt'][0]} periods, total kWh estimated against registered",
              f"utility balance: typical miss {x['bt'][3]:.0f}, worst {x['bt'][1]:.0f} kWh. Usual pattern: typical miss {x['bt'][4]:.0f}, worst {x['bt'][2]:.0f} kWh"))
    err2 = []
    for st in pd.date_range("2025-09-02", "2026-08-25", freq="7D"):
        w = within(HALF, ny(f"{st.date()} 00:00"), ny(f"{(st + pd.Timedelta(days=2)).date()} 00:00"))
        if (w & (f["bad06"] | f["out1"] | IS_HOL)).any(): continue
        err2.append(pattern(d6, w, good & ~w).sum() - d6[w].sum())
    x["bt2"] = (len(err2), np.sqrt(np.mean(np.square(err2))), np.abs(err2).max())
    c.append(("M-06: usual pattern tried on other Tuesday-Wednesday pairs", f"{len(err2)} pairs",
              f"typical miss {x['bt2'][1]:.0f}, worst {x['bt2'][2]:.0f} kWh in the two days"))
    # back-test of the usual pattern on other weekends, Friday 3:30 pm to Monday 9:30 am: kWh put before Friday midnight
    miss = {m: [] for m in GW1}; spoilt = {"M-04": f["bad04"], "M-06": f["bad06"]}
    for fri in pd.date_range("2025-09-05", "2026-08-21", freq="7D"):
        mon = fri + pd.Timedelta(days=3)
        w = within(HALF, ny(f"{fri.date()} 15:30"), ny(f"{mon.date()} 09:30"))
        for m in GW1:
            g = ~f["out1"] & ~spoilt.get(m, np.zeros(len(HALF), bool))
            if (w & (~g | IS_HOL)).any() or (m == "M-02" and "2025-11-28" <= str(fri.date()) < "2026-02-01"): continue
            p = pattern(D[m], w, g & ~w); p *= D[m][w].sum() / p.sum()
            early_ = p.index < ny(f"{(fri + pd.Timedelta(days=1)).date()}")
            miss[m].append((p - D[m][w])[early_].sum())
    x["bt3"] = {m: np.sqrt(np.mean(np.square(v))) for m, v in miss.items()}
    c.append(("Gateway 1 outage: usual pattern tried on other weekends", f"{len(miss['M-01'])} weekends for M-01; kWh put before Friday midnight against registered",
              "typical miss: " + ", ".join(f"{m} {v:.0f}" for m, v in x["bt3"].items()) + " kWh"))
    sep = q["U_kwh"]["2025-09"] - q["kwh"]["2025-09"].sum()
    c.append(("M-06 old unit: 40 against 80", "September 2025 unaccounted-for usage under each multiplier",
              f"at 40: {sep:,.0f} kWh. At 80: {sep - q['kwh'].loc[acc['M-06'].iloc[0], '2025-09']:,.0f} kWh, more than the utility delivered"))
    ue_ = f["Uest"]; ueh = hourly(ue_.astype(int)) > 0
    pf, bl = fit["m06_pattern"][ue_[f["bad06"]]].sum(), fit["m06_balance"][ue_[f["bad06"]]].sum()
    x["e48"] = (U[ueh].sum(), net[ueh].sum().sum(), pf, bl)
    c.append(("Utility meter estimated by the utility", "2/10 12 am to 2/12 12 am, 192 intervals at 46.79 kWh",
              f"utility {x['e48'][0]:,.2f} kWh, submeters {x['e48'][1]:,.1f} kWh. M-06 by usual pattern {pf:.1f}, by balance {bl:.1f}"))
    bld = net.sum(axis=1)[ueh]; top = (bld + fit["a"]) / (1 - fit["b"])
    x["feb"] = (top.idxmax().tz_convert(NY), top.max())
    c.append(("Busiest hour inside those two days, rebuilt from submeters", "Submeters plus normal unaccounted-for usage",
              f"{top.max():.1f} kWh at {top.idxmax().tz_convert(NY):%b %-d, %-I %p}; the February Building Peak Hour registered {U[peak['2026-02']]:.2f}"))
    c.append(("M-06 half hours where the balance went below zero and was set to zero", "Nights and a weekend, when the 6th floor uses little",
              f"{fit['m06_neg'][0]} half hours, {fit['m06_neg'][1]:.1f} kWh in all"))
    worst = max(rr, key=lambda r: abs(r[7] * r[8]))
    x["worst_round"] = worst
    c.append(("Peter's 39 face readings against the corrected record", "Interpolated to the minute he noted",
              f"largest difference {abs(worst[7] * worst[8]):.2f} kWh ({worst[2]}, {worst[0]})"))
    x["checks"] = c
    return x


# ================================================================== WORKBOOK
def write_workbook(path, s, q, peak, second, U, net, x):
    wb = xlsxwriter.Workbook(str(path), {"nan_inf_to_errors": False})
    wb.set_calc_mode("auto")
    base = {"font_name": "Calibri", "font_size": 10, "valign": "vcenter"}
    F = lambda **k: wb.add_format({**base, **k})
    num, txt, wrap = F(num_format="#,##0.00"), F(), F(text_wrap=True, valign="top")
    head = F(bold=True, bg_color="#1F3864", font_color="white", text_wrap=True, align="center", border=1)
    headl = F(bold=True, bg_color="#1F3864", font_color="white", text_wrap=True, border=1)
    title, sub = F(bold=True, font_size=14), F(italic=True, font_color="#444444")
    bt, bn = F(bold=True, top=1, bg_color="#DCE6F1"), F(bold=True, top=1, bg_color="#DCE6F1", num_format="#,##0.00")
    sec = F(bold=True, font_size=11, font_color="#1F3864")
    plus = F(num_format="+#,##0.0;-#,##0.0;0.0"); plust = F(num_format="+#,##0.0;-#,##0.0;0.0", valign="top"); ind = F(indent=1); indw = F(indent=1, text_wrap=True); wtop = F(text_wrap=True, valign="top")
    plusb = F(num_format="+#,##0.0;-#,##0.0;0.0", bold=True, top=1); numb1 = F(num_format="#,##0.0", bold=True, top=1); n1 = F(num_format="#,##0.0")
    warn = F(num_format="#,##0.00", bg_color="#FFF2CC")

    mname = {m: pd.Timestamp(m + "-01").strftime("%b %Y") for m in MONTHS}
    local = lambda t: t.tz_convert(NY)
    def hr(t):
        t = local(t); e = t + pd.Timedelta(hours=1)
        a = f"{t:%-I}" if f"{t:%p}" == f"{e:%p}" else f"{t:%-I %p}"
        return f"{a} to {e:%-I %p}".lower()
    def day(t): return f"{local(t):%a %b %-d, %Y}"
    tenants = [r for r in s["roll"] if r["tenant"] != "(vacant)"]
    unacc = {k: (q["U_" + k] - q[k].sum()).round(2) for k in ("kwh", "on", "pk")}
    KEYS = ("kwh", "on", "pk", "est")

    # ---- sheet 1: one line per tenant and month
    ws = wb.add_worksheet("Tenant month"); ws.hide_gridlines(2); ws.freeze_panes(4, 4)
    ws.write(0, 0, "331 West 36th Street: electricity by tenant and month, lease year 9/1/2025 to 8/31/2026", title)
    ws.write(1, 0, "Terms are those of Rider E. Estimated kWh is already inside kWh; do not add it again. Times are New York time.", sub)
    cols = ["Tenant or account", "Unit", "Meter", "Month", "kWh", "On-Peak kWh", "kWh in the Building Peak Hour", "Estimated kWh",
            "Building Peak Hour: date", "Building Peak Hour: hour", "Utility meter kWh in that hour"]
    for c, h in enumerate(cols): ws.write(3, c, h, headl if c < 4 else head)
    ws.set_row(3, 44); ws.set_column(0, 0, 50); ws.set_column(1, 2, 12); ws.set_column(3, 3, 11); ws.set_column(4, 7, 14); ws.set_column(8, 8, 19); ws.set_column(9, 9, 15); ws.set_column(10, 10, 14)
    r = 4
    def block(name, unit, meter, months, vals):
        nonlocal r
        a = r
        for m in months:
            for c, v in enumerate((name, unit, meter, mname[m])): ws.write(r, c, v, txt)
            for c, k in enumerate(KEYS): ws.write_number(r, 4 + c, vals[k][m], warn if k == "est" and vals[k][m] > 0 else num)
            ws.write(r, 8, day(peak[m]), ind); ws.write(r, 9, hr(peak[m]), ind); ws.write_number(r, 10, q["U_pk"][m], num); r += 1
        part = "" if len(months) == 12 else f" ({mname[months[0]]} to {mname[months[-1]]})"
        ws.write(r, 0, f"{name}: lease year total{part}", bt)
        for c in (1, 2, 3, 8, 9): ws.write(r, c, "", bt)
        for c, k in enumerate(KEYS):
            L = "EFGH"[c]; ws.write_formula(r, 4 + c, f"=SUM({L}{a+1}:{L}{r})", bn, round(sum(vals[k][m] for m in months), 2))
        ws.write_formula(r, 10, f"=SUM(K{a+1}:K{r})", bn, round(sum(q["U_pk"][m] for m in months), 2)); r += 1
    zero = pd.Series(0.0, MONTHS)
    for t in tenants:
        months = [m for m in MONTHS if t["start"] <= ny(m + "-01") < t["end"]]
        meter = "M-10 less M-11" if t["meter"] == "M-10" else t["meter"]
        block(t["tenant"], t["unit"], meter, months, {k: q[k].loc[t["tenant"]] for k in KEYS})
    block(HOUSE, "House", "M-01", MONTHS, {k: q[k].loc[HOUSE] for k in KEYS})
    block(VACANT, "2", "M-02", ["2025-12", "2026-01"], {k: q[k].loc[VACANT] for k in KEYS})
    block("Owner: all", "", "M-01, M-02", MONTHS, {k: q[k].loc[HOUSE] + q[k].loc[VACANT] for k in KEYS})
    block(UNACC, "", "", MONTHS, {**{k: unacc[k] for k in ("kwh", "on", "pk")}, "est": zero})
    block("Utility meter 9418207", "", "Utility", MONTHS, {**{k: q["U_" + k] for k in ("kwh", "on", "pk")}, "est": zero})
    ws.autofilter(3, 0, r - 1, 10)
    ws.set_landscape(); ws.fit_to_pages(1, 0); ws.repeat_rows(3); ws.set_paper(1)

    # ---- sheet 2: the same figures across, adding to the utility meter
    ws = wb.add_worksheet("Adds to utility meter"); ws.hide_gridlines(2); ws.freeze_panes(0, 1)
    ws.set_column(0, 0, 54); ws.set_column(1, 12, 11.5); ws.set_column(13, 13, 13)
    ws.write(0, 0, "Every month adds up to the utility meter", title)
    ws.write(1, 0, "Same figures as the first sheet, laid across. Owner is shown as two rows.", sub)
    names = [t["tenant"] for t in tenants] + [HOUSE, VACANT]
    r = 3; CL = [xlsxwriter.utility.xl_col_to_name(c) for c in range(14)]

… (the rest is in the original file)
```

## cleaning\_note.docx

[Open the file](output/cleaning_note.docx) · Word document, 40 KB

#### 331 West 36th Street: how the tenant electric figures were made

Lease year September 1, 2025 to August 31, 2026. Ludlow Load Research LLC, job 2417. Goes with hourly_clean.csv and tenant_month.xlsx.

The utility meter’s total is 1,485,875.85 kWh. Tenants used 1,278,393.83, Owner 176,567.20 (including 783.20 on the 2nd floor between Orsino and Ferrule), and 30,914.82, or 2.1%, is unaccounted for. Two tenants have Estimated kWh under Rider E-4: **Lumen, 16,071.30, and Sable, 5,056.13**. Every other tenant’s kWh is what the meters registered. The gateways are the two boxes that log the meters every half hour.

##### What we changed

| **Meter, tenant, hours**                                       | **What was wrong, and the evidence**                                                                                                                                                                                                                                                                               | **kWh moved**                                                                                                                                                                                                                                                                                                 |
|----------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **M-08 Tessaly, M-09 Osei Brandt.** 9/1/25 to 6/23/26, 2:30 pm | Gateway 2 had the two meters’ names crossed. Peter’s readings off the meters on 9/30 and 1/14 match the other column within 0.2 kWh. When the 8th floor was shut off on 10/22, the “7th floor” column went to zero. Names are right after the 6/23 update.                                                         | **60,205.3 kWh** off Tessaly and on to Osei Brandt (37,625.0 On-Peak).                                                                                                                                                                                                                                        |
| **M-10 Northlight, M-11 Quillfeather.** All year               | The riser drawing shows Suite 910 fed from the studio’s panel, so M-10 counts Quillfeather’s use too. Northlight is M-10 less M-11.                                                                                                                                                                                | **74,758.7 kWh** off Northlight (30,710.5 On-Peak). Quillfeather pays for it, once.                                                                                                                                                                                                                           |
| **M-06 Sable.** 9/1/25 to 2/5/26, 10:30 am                     | The schedule now shows multiplier 80, for the new meter. The old one had 200:5 transformers (log, 2/26), which is 40. At 80 the submeters would add to more than the utility delivered.                                                                                                                            | **35,971.2 kWh** off Sable (29,533.4 On-Peak).                                                                                                                                                                                                                                                                |
| **M-04 Lumen.** 12/3/25, 1:15 pm, to 2/19/26, 10:45 am         | One of three sensor leads came loose while the electrician had the cabinet open, so the meter saw two thirds of the use. Peter found and fixed it. Unaccounted-for usage jumps in the hour the cabinet was closed and drops back when the lead was landed.                                                         | **16,071.3 kWh** added to Lumen, Estimated (11,124.9 On-Peak).                                                                                                                                                                                                                                                |
| **M-06 Sable.** 2/5/26, 10:30 am, to 2/26/26, 1:40 pm          | The meter died; the gateway repeated its last reading, 4505.81. Peter replaced it on 2/26.                                                                                                                                                                                                                         | **5,056.1 kWh** added to Sable, Estimated (4,169.0 On-Peak).                                                                                                                                                                                                                                                  |
| **M-07 to M-13.** 5/14/26, 11 am, to 6/23/26, 2:30 pm          | Gateway 2 keeps universal time. After the battery change its clock was set to New York time, 4 hours slow. Eight half hours appear twice on 5/14 and the same four hours are missing on 6/23. We moved the stamps 4 hours later.                                                                                   | Year’s kWh unchanged. On-Peak: Corbin −2,487; Tessaly +1,796; Osei Brandt +2,682; Northlight +1,622; Quillfeather +28; Marlow +2,193; Varga +2,725. May and June Building Peak Hours together: Corbin +2.6; Tessaly +60.4; Osei Brandt +63.0; Northlight +52.5; Quillfeather +0.5; Marlow +57.3; Varga +95.7. |
| **M-01 to M-06.** 10/31/25, 3:30 pm, to 11/3/25, 9:30 am       | Gateway 1 was unplugged. The meters kept counting, so each total is known but not its hours. We spread each total on that meter’s usual use for the same weekday and half hour.                                                                                                                                    | **3,409.6 kWh** placed in hours, part hours at each end included: Owner 1,292.8; Lumen 897.6; Halyard 488.4; Sable 327.2; Roe 218.4; Orsino 185.2.                                                                                                                                                            |
| **M-12 Marlow.** 5/29/26, 7:30 pm, to 6/2/26, 9:30 am          | The meter’s data plug was half out. It kept counting, and its total came in at once on 6/2. We spread it on what the utility meter left for it.                                                                                                                                                                    | **560.5 kWh** placed in hours. May gains 211.2, June loses it.                                                                                                                                                                                                                                                |
| **Stray readings and rollovers**                               | A single 0.00 or blank fell on the hour at M-01 (10/8, 11 am), M-02 (3/25, 2 am), M-06 (7/21, 7 pm), M-07 (2/24, 10 am), M-13 (12/17, 10 pm). We used the midpoint of the readings on each side. M-03 (8/31/26, 10 am hour) and M-13 (6/21/26, midnight hour) passed their highest number and began again at zero. | 25.0 kWh put back in hours left blank: Varga 12.2, Sable 9.6, Ferrule 3.2. The rest only removes false jumps.                                                                                                                                                                                                 |

**Left alone.** The zeros on the 2nd floor (12/1/25 to 1/20/26) and on the 8th floor (10/22/25, 9:00 am to 12:30 pm) are real: the panels were off. All 39 of Peter’s readings off the meters agree with the corrected record within 0.6 kWh.

##### How the two estimates were made

**Lumen.** Two of three phases registered, so we added half of what registered. The utility meter supports this: over the 1,532 hours from 12/3 to 2/5 the missing use was 0.499 of what M-04 registered.

**Sable.** For each half hour we took the utility meter, less every other meter (Lumen’s as corrected), less normal unaccounted-for usage (about 0.9 kWh an hour plus 1.6% of the utility reading). Tried on 27 three-week periods when M-06 was working, this missed the true total by 23 kWh at worst. The utility estimated its own meter on 2/10 and 2/11, so for those 48 hours we used Sable’s average for the same weekday and half hour in the four weeks before and after.

##### How we read the rider and the roll

- **Estimated kWh is already inside each tenant’s kWh.** It is shown separately because E-4 requires it. Do not add it again.

- **On-Peak Hours** leave out Friday, July 3, 2026, the day the federal government observed Independence Day.

- **2nd floor.** Orsino to 11/30/25; Owner from 12/1/25 to 1/31/26, including the 773.6 kWh of Ferrule’s build-out from 1/20; Ferrule from 2/1/26.

- **Utility times.** The download is in Standard Time all year. From March to November we moved it one hour later to match New York time.

##### What the other choice would have done

| **Our choice**                                      | **The other choice**                                                 | **Effect, kWh**                                                                                                          |
|-----------------------------------------------------|----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| Lumen: half of registered kWh                       | Use the amps Peter read on 2/19 (third phase 0.504 of the other two) | Lumen +133.9; Sable −20.5                                                                                                |
| Lumen: fault starts 1:15 pm on 12/3                 | Start at 8:30 am, when the cabinet was opened                        | Lumen +99.3, against the evidence                                                                                        |
| Sable: from the utility meter                       | Sable’s usual pattern for all three weeks                            | Sable −151.7                                                                                                             |
| Either estimate                                     | Make none                                                            | Lumen −16,071.3; Sable −5,056.1; all to unaccounted-for                                                                  |
| Gateway 1 outage: usual pattern                     | Spread evenly                                                        | Year unchanged. October: Lumen −188.2, others −26 to −62; November the reverse. On-Peak: Lumen −203.7, others −34 to −91 |
| Marlow: utility balance                             | Marlow’s usual pattern                                               | Year unchanged. May −22.2, June +22.2; On-Peak +19.3                                                                     |
| Estimated kWh: only what a meter failed to register | Also count hours we placed for the Gateway 1 outage and M-12         | Labels 2,677.3 more tenant kWh as Estimated. Nobody’s kWh changes                                                        |

##### What we are not sure of

- **Sable, 2/10 and 2/11.** The 592.4 kWh for these two days is the weakest figure here. On other Tuesdays and Wednesdays the method missed by 69 kWh typically and 183 at worst.

- **The February Building Peak Hour** (2/18, 10 to 11 am). In that hour 15.60 of Lumen’s 46.80 kWh and all 33.65 of Sable’s are Estimated. If Lumen’s share is low, Sable’s is high by the same amount.

- **February unaccounted-for usage.** The utility’s estimate is one flat figure for 48 hours, so On-Peak unaccounted-for usage comes out at −196.46. The month’s peak is not in doubt: rebuilt from the submeters, the busiest hour of those two days is about 301 kWh, against 331.02 on 2/18.

- **October and November for the six Gateway 1 meters.** On other weekends our spread misplaced 6 to 23 kWh per meter, typically, at the Friday midnight. The year is not affected.

- **When the Tessaly and Osei Brandt names were first crossed.** They already were on 9/1/25. These records do not go back further.

- **The air conditioner in Suite 910.** The log (3/24) says it is not metered separately. We take it to be on Quillfeather’s panel. If it is on the studio’s, Northlight is paying for it. A look at the panel would settle it.

## hourly\_clean.csv

[Open the file](output/hourly_clean.csv) · CSV table, 14.7 MB

| meter | hour\_start\_new\_york | utc\_offset | reading\_start\_recorded | reading\_end\_recorded | multiplier\_recorded | kwh\_recorded | kwh\_clean | kwh\_estimated | status | reading\_start\_used | reading\_end\_used | multiplier\_used | on\_peak | building\_peak\_hour | charged\_to |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M-01 | 2025-09-01 00:00 | -04:00 | 3132.47 | 3132.68 | 80 | 16.8 | 16.8 | 0.0 | as recorded | 3132.47 | 3132.68 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 01:00 | -04:00 | 3132.68 | 3132.89 | 80 | 16.8 | 16.8 | 0.0 | as recorded | 3132.68 | 3132.89 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 02:00 | -04:00 | 3132.89 | 3133.10 | 80 | 16.8 | 16.8 | 0.0 | as recorded | 3132.89 | 3133.10 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 03:00 | -04:00 | 3133.10 | 3133.31 | 80 | 16.8 | 16.8 | 0.0 | as recorded | 3133.10 | 3133.31 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 04:00 | -04:00 | 3133.31 | 3133.52 | 80 | 16.8 | 16.8 | 0.0 | as recorded | 3133.31 | 3133.52 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 05:00 | -04:00 | 3133.52 | 3133.72 | 80 | 16.0 | 16.0 | 0.0 | as recorded | 3133.52 | 3133.72 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 06:00 | -04:00 | 3133.72 | 3133.91 | 80 | 15.2 | 15.2 | 0.0 | as recorded | 3133.72 | 3133.91 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 07:00 | -04:00 | 3133.91 | 3134.09 | 80 | 14.4 | 14.4 | 0.0 | as recorded | 3133.91 | 3134.09 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 08:00 | -04:00 | 3134.09 | 3134.28 | 80 | 15.2 | 15.2 | 0.0 | as recorded | 3134.09 | 3134.28 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 09:00 | -04:00 | 3134.28 | 3134.50 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3134.28 | 3134.50 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 10:00 | -04:00 | 3134.50 | 3134.72 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3134.50 | 3134.72 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 11:00 | -04:00 | 3134.72 | 3134.95 | 80 | 18.4 | 18.4 | 0.0 | as recorded | 3134.72 | 3134.95 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 12:00 | -04:00 | 3134.95 | 3135.17 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3134.95 | 3135.17 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 13:00 | -04:00 | 3135.17 | 3135.39 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3135.17 | 3135.39 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 14:00 | -04:00 | 3135.39 | 3135.59 | 80 | 16.0 | 16.0 | 0.0 | as recorded | 3135.39 | 3135.59 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 15:00 | -04:00 | 3135.59 | 3135.79 | 80 | 16.0 | 16.0 | 0.0 | as recorded | 3135.59 | 3135.79 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 16:00 | -04:00 | 3135.79 | 3135.98 | 80 | 15.2 | 15.2 | 0.0 | as recorded | 3135.79 | 3135.98 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 17:00 | -04:00 | 3135.98 | 3136.19 | 80 | 16.8 | 16.8 | 0.0 | as recorded | 3135.98 | 3136.19 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 18:00 | -04:00 | 3136.19 | 3136.42 | 80 | 18.4 | 18.4 | 0.0 | as recorded | 3136.19 | 3136.42 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 19:00 | -04:00 | 3136.42 | 3136.69 | 80 | 21.6 | 21.6 | 0.0 | as recorded | 3136.42 | 3136.69 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 20:00 | -04:00 | 3136.69 | 3136.89 | 80 | 16.0 | 16.0 | 0.0 | as recorded | 3136.69 | 3136.89 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 21:00 | -04:00 | 3136.89 | 3137.10 | 80 | 16.8 | 16.8 | 0.0 | as recorded | 3136.89 | 3137.10 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 22:00 | -04:00 | 3137.10 | 3137.32 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3137.10 | 3137.32 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-01 23:00 | -04:00 | 3137.32 | 3137.53 | 80 | 16.8 | 16.8 | 0.0 | as recorded | 3137.32 | 3137.53 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-02 00:00 | -04:00 | 3137.53 | 3137.76 | 80 | 18.4 | 18.4 | 0.0 | as recorded | 3137.53 | 3137.76 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-02 01:00 | -04:00 | 3137.76 | 3137.98 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3137.76 | 3137.98 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-02 02:00 | -04:00 | 3137.98 | 3138.20 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3137.98 | 3138.20 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-02 03:00 | -04:00 | 3138.20 | 3138.42 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3138.20 | 3138.42 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-02 04:00 | -04:00 | 3138.42 | 3138.64 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3138.42 | 3138.64 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-02 05:00 | -04:00 | 3138.64 | 3138.87 | 80 | 18.4 | 18.4 | 0.0 | as recorded | 3138.64 | 3138.87 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-02 06:00 | -04:00 | 3138.87 | 3139.08 | 80 | 16.8 | 16.8 | 0.0 | as recorded | 3138.87 | 3139.08 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-02 07:00 | -04:00 | 3139.08 | 3139.35 | 80 | 21.6 | 21.6 | 0.0 | as recorded | 3139.08 | 3139.35 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-02 08:00 | -04:00 | 3139.35 | 3139.63 | 80 | 22.4 | 22.4 | 0.0 | as recorded | 3139.35 | 3139.63 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 09:00 | -04:00 | 3139.63 | 3139.91 | 80 | 22.4 | 22.4 | 0.0 | as recorded | 3139.63 | 3139.91 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 10:00 | -04:00 | 3139.91 | 3140.21 | 80 | 24.0 | 24.0 | 0.0 | as recorded | 3139.91 | 3140.21 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 11:00 | -04:00 | 3140.21 | 3140.51 | 80 | 24.0 | 24.0 | 0.0 | as recorded | 3140.21 | 3140.51 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 12:00 | -04:00 | 3140.51 | 3140.82 | 80 | 24.8 | 24.8 | 0.0 | as recorded | 3140.51 | 3140.82 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 13:00 | -04:00 | 3140.82 | 3141.12 | 80 | 24.0 | 24.0 | 0.0 | as recorded | 3140.82 | 3141.12 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 14:00 | -04:00 | 3141.12 | 3141.43 | 80 | 24.8 | 24.8 | 0.0 | as recorded | 3141.12 | 3141.43 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 15:00 | -04:00 | 3141.43 | 3141.73 | 80 | 24.0 | 24.0 | 0.0 | as recorded | 3141.43 | 3141.73 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 16:00 | -04:00 | 3141.73 | 3142.02 | 80 | 23.2 | 23.2 | 0.0 | as recorded | 3141.73 | 3142.02 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 17:00 | -04:00 | 3142.02 | 3142.30 | 80 | 22.4 | 22.4 | 0.0 | as recorded | 3142.02 | 3142.30 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 18:00 | -04:00 | 3142.30 | 3142.60 | 80 | 24.0 | 24.0 | 0.0 | as recorded | 3142.30 | 3142.60 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 19:00 | -04:00 | 3142.60 | 3142.96 | 80 | 28.8 | 28.8 | 0.0 | as recorded | 3142.60 | 3142.96 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 20:00 | -04:00 | 3142.96 | 3143.21 | 80 | 20.0 | 20.0 | 0.0 | as recorded | 3142.96 | 3143.21 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 21:00 | -04:00 | 3143.21 | 3143.44 | 80 | 18.4 | 18.4 | 0.0 | as recorded | 3143.21 | 3143.44 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-02 22:00 | -04:00 | 3143.44 | 3143.67 | 80 | 18.4 | 18.4 | 0.0 | as recorded | 3143.44 | 3143.67 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-02 23:00 | -04:00 | 3143.67 | 3143.89 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3143.67 | 3143.89 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-03 00:00 | -04:00 | 3143.89 | 3144.11 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3143.89 | 3144.11 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-03 01:00 | -04:00 | 3144.11 | 3144.34 | 80 | 18.4 | 18.4 | 0.0 | as recorded | 3144.11 | 3144.34 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-03 02:00 | -04:00 | 3144.34 | 3144.56 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3144.34 | 3144.56 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-03 03:00 | -04:00 | 3144.56 | 3144.78 | 80 | 17.6 | 17.6 | 0.0 | as recorded | 3144.56 | 3144.78 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-03 04:00 | -04:00 | 3144.78 | 3144.99 | 80 | 16.8 | 16.8 | 0.0 | as recorded | 3144.78 | 3144.99 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-03 05:00 | -04:00 | 3144.99 | 3145.20 | 80 | 16.8 | 16.8 | 0.0 | as recorded | 3144.99 | 3145.20 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-03 06:00 | -04:00 | 3145.20 | 3145.38 | 80 | 14.4 | 14.4 | 0.0 | as recorded | 3145.20 | 3145.38 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-03 07:00 | -04:00 | 3145.38 | 3145.63 | 80 | 20.0 | 20.0 | 0.0 | as recorded | 3145.38 | 3145.63 | 80 | N | N | Owner: house (M-01) |
| M-01 | 2025-09-03 08:00 | -04:00 | 3145.63 | 3145.88 | 80 | 20.0 | 20.0 | 0.0 | as recorded | 3145.63 | 3145.88 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-03 09:00 | -04:00 | 3145.88 | 3146.15 | 80 | 21.6 | 21.6 | 0.0 | as recorded | 3145.88 | 3146.15 | 80 | Y | N | Owner: house (M-01) |
| M-01 | 2025-09-03 10:00 | -04:00 | 3146.15 | 3146.42 | 80 | 21.6 | 21.6 | 0.0 | as recorded | 3146.15 | 3146.42 | 80 | Y | N | Owner: house (M-01) |

… (113,821 more rows and more columns in the original file)

## tenant\_month.xlsx

[Open the file](output/tenant_month.xlsx) · Excel workbook, 42 KB

**Sheet: Tenant month**

| 331 West 36th Street: electricity by tenant and month, lease year 9/1/2025 to 8/31/2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Terms are those of Rider E. Estimated kWh is already inside kWh; do not add it again. Times are New York time. |   |   |   |   |   |   |   |   |   |   |
| Tenant or account | Unit | Meter | Month | kWh | On-Peak kWh | kWh in the Building Peak Hour | Estimated kWh | Building Peak Hour: date | Building Peak Hour: hour | Utility meter kWh in that hour |
| Corbin Street Bread Co. | Ground | M-07 | Sep 2025 | 15291.2 | 3474.6 | 13.5 | 0 | Thu Sep 11, 2025 | 4 to 5 pm | 378.21 |
| Corbin Street Bread Co. | Ground | M-07 | Oct 2025 | 15100.1 | 3460.8 | 10.8 | 0 | Thu Oct 9, 2025 | 4 to 5 pm | 331.33 |
| Corbin Street Bread Co. | Ground | M-07 | Nov 2025 | 15038.5 | 2898.8 | 8.7 | 0 | Thu Nov 6, 2025 | 5 to 6 pm | 323.48 |
| Corbin Street Bread Co. | Ground | M-07 | Dec 2025 | 14859 | 3313.1 | 8.2 | 0 | Mon Dec 22, 2025 | 4 to 5 pm | 294.87 |
| Corbin Street Bread Co. | Ground | M-07 | Jan 2026 | 15194.2 | 3108.2 | 8 | 0 | Thu Jan 22, 2026 | 5 to 6 pm | 299.42 |
| Corbin Street Bread Co. | Ground | M-07 | Feb 2026 | 13869.1 | 3026.9 | 13.7 | 0 | Wed Feb 18, 2026 | 10 to 11 am | 331.02 |
| Corbin Street Bread Co. | Ground | M-07 | Mar 2026 | 15203.2 | 3297.6 | 8.3 | 0 | Tue Mar 3, 2026 | 4 to 5 pm | 318.77 |
| Corbin Street Bread Co. | Ground | M-07 | Apr 2026 | 14688.2 | 3317.5 | 8.2 | 0 | Thu Apr 23, 2026 | 4 to 5 pm | 324.56 |
| Corbin Street Bread Co. | Ground | M-07 | May 2026 | 16167.5 | 3540.8 | 13.4 | 0 | Wed May 27, 2026 | 4 to 5 pm | 437.88 |
| Corbin Street Bread Co. | Ground | M-07 | Jun 2026 | 16421.8 | 4203.6 | 13.9 | 0 | Wed Jun 17, 2026 | 4 to 5 pm | 436.3 |
| Corbin Street Bread Co. | Ground | M-07 | Jul 2026 | 17061.3 | 4337.1 | 15.1 | 0 | Wed Jul 15, 2026 | 4 to 5 pm | 442.49 |
| Corbin Street Bread Co. | Ground | M-07 | Aug 2026 | 17267.7 | 4091.4 | 15.5 | 0 | Wed Aug 12, 2026 | 4 to 5 pm | 429.86 |
| Corbin Street Bread Co.: lease year total |   |   |   | 186162 | 42070.4 | 137.3 | 0 |   |   | 4348.19 |
| Orsino Trimmings Corp. | 2 | M-02 | Sep 2025 | 4347.2 | 3478 | 22.4 | 0 | Thu Sep 11, 2025 | 4 to 5 pm | 378.21 |
| Orsino Trimmings Corp. | 2 | M-02 | Oct 2025 | 4151.2 | 3317.61 | 18 | 0 | Thu Oct 9, 2025 | 4 to 5 pm | 331.33 |
| Orsino Trimmings Corp. | 2 | M-02 | Nov 2025 | 3663.6 | 2812.72 | 16 | 0 | Thu Nov 6, 2025 | 5 to 6 pm | 323.48 |
| Orsino Trimmings Corp.: lease year total (Sep 2025 to Nov 2025) |   |   |   | 12162 | 9608.33 | 56.4 | 0 |   |   | 1033.02 |
| Ferrule Frame Works LLC | 2 | M-02 | Feb 2026 | 4891.2 | 3730 | 17.2 | 0 | Wed Feb 18, 2026 | 10 to 11 am | 331.02 |
| Ferrule Frame Works LLC | 2 | M-02 | Mar 2026 | 5162.4 | 3970 | 22 | 0 | Tue Mar 3, 2026 | 4 to 5 pm | 318.77 |
| Ferrule Frame Works LLC | 2 | M-02 | Apr 2026 | 5307.6 | 4192.4 | 18.8 | 0 | Thu Apr 23, 2026 | 4 to 5 pm | 324.56 |
| Ferrule Frame Works LLC | 2 | M-02 | May 2026 | 5712.4 | 4385.2 | 30.8 | 0 | Wed May 27, 2026 | 4 to 5 pm | 437.88 |
| Ferrule Frame Works LLC | 2 | M-02 | Jun 2026 | 6036.8 | 4871.2 | 25.2 | 0 | Wed Jun 17, 2026 | 4 to 5 pm | 436.3 |
| Ferrule Frame Works LLC | 2 | M-02 | Jul 2026 | 6003.6 | 4860 | 26.4 | 0 | Wed Jul 15, 2026 | 4 to 5 pm | 442.49 |
| Ferrule Frame Works LLC | 2 | M-02 | Aug 2026 | 5900.8 | 4577.2 | 25.6 | 0 | Wed Aug 12, 2026 | 4 to 5 pm | 429.86 |
| Ferrule Frame Works LLC: lease year total (Feb 2026 to Aug 2026) |   |   |   | 39014.8 | 30586 | 166 | 0 |   |   | 2720.88 |
| Roe Street Patternmakers Inc. | 3 | M-03 | Sep 2025 | 5174.4 | 4204.4 | 24 | 0 | Thu Sep 11, 2025 | 4 to 5 pm | 378.21 |
| Roe Street Patternmakers Inc. | 3 | M-03 | Oct 2025 | 5056.68 | 4122.76 | 18.8 | 0 | Thu Oct 9, 2025 | 4 to 5 pm | 331.33 |
| Roe Street Patternmakers Inc. | 3 | M-03 | Nov 2025 | 4484.52 | 3478.25 | 21.2 | 0 | Thu Nov 6, 2025 | 5 to 6 pm | 323.48 |
| Roe Street Patternmakers Inc. | 3 | M-03 | Dec 2025 | 4917.6 | 3958 | 16.8 | 0 | Mon Dec 22, 2025 | 4 to 5 pm | 294.87 |
| Roe Street Patternmakers Inc. | 3 | M-03 | Jan 2026 | 4887.2 | 3893.2 | 17.6 | 0 | Thu Jan 22, 2026 | 5 to 6 pm | 299.42 |
| Roe Street Patternmakers Inc. | 3 | M-03 | Feb 2026 | 4468.8 | 3588 | 16.8 | 0 | Wed Feb 18, 2026 | 10 to 11 am | 331.02 |
| Roe Street Patternmakers Inc. | 3 | M-03 | Mar 2026 | 4980 | 4001.6 | 16.8 | 0 | Tue Mar 3, 2026 | 4 to 5 pm | 318.77 |
| Roe Street Patternmakers Inc. | 3 | M-03 | Apr 2026 | 4960 | 4031.2 | 18.8 | 0 | Thu Apr 23, 2026 | 4 to 5 pm | 324.56 |
| Roe Street Patternmakers Inc. | 3 | M-03 | May 2026 | 5324 | 4274.8 | 25.6 | 0 | Wed May 27, 2026 | 4 to 5 pm | 437.88 |
| Roe Street Patternmakers Inc. | 3 | M-03 | Jun 2026 | 5798 | 4876.4 | 28 | 0 | Wed Jun 17, 2026 | 4 to 5 pm | 436.3 |
| Roe Street Patternmakers Inc. | 3 | M-03 | Jul 2026 | 5930 | 4962 | 25.6 | 0 | Wed Jul 15, 2026 | 4 to 5 pm | 442.49 |
| Roe Street Patternmakers Inc. | 3 | M-03 | Aug 2026 | 5648.4 | 4654.4 | 26.8 | 0 | Wed Aug 12, 2026 | 4 to 5 pm | 429.86 |
| Roe Street Patternmakers Inc.: lease year total |   |   |   | 61629.6 | 50045 | 256.8 | 0 |   |   | 4348.19 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | Sep 2025 | 16808.4 | 11767.8 | 46.2 | 0 | Thu Sep 11, 2025 | 4 to 5 pm | 378.21 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | Oct 2025 | 17220.2 | 12177.7 | 39.6 | 0 | Thu Oct 9, 2025 | 4 to 5 pm | 331.33 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | Nov 2025 | 15025 | 10036.4 | 43.2 | 0 | Thu Nov 6, 2025 | 5 to 6 pm | 323.48 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | Dec 2025 | 18875.4 | 13174.5 | 41.4 | 5735.4 | Mon Dec 22, 2025 | 4 to 5 pm | 294.87 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | Jan 2026 | 19198.8 | 13181.4 | 49.5 | 6399.6 | Thu Jan 22, 2026 | 5 to 6 pm | 299.42 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | Feb 2026 | 17912.7 | 12485.4 | 46.8 | 3936.3 | Wed Feb 18, 2026 | 10 to 11 am | 331.02 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | Mar 2026 | 19638.6 | 13690.8 | 48 | 0 | Tue Mar 3, 2026 | 4 to 5 pm | 318.77 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | Apr 2026 | 19630.2 | 13864.8 | 46.8 | 0 | Thu Apr 23, 2026 | 4 to 5 pm | 324.56 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | May 2026 | 20349 | 14161.8 | 61.8 | 0 | Wed May 27, 2026 | 4 to 5 pm | 437.88 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | Jun 2026 | 21338.4 | 15415.8 | 54.6 | 0 | Wed Jun 17, 2026 | 4 to 5 pm | 436.3 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | Jul 2026 | 22279.8 | 16050 | 52.2 | 0 | Wed Jul 15, 2026 | 4 to 5 pm | 442.49 |
| Lumen Thread Embroidery Inc. | 4 | M-04 | Aug 2026 | 21314.4 | 15019.8 | 55.2 | 0 | Wed Aug 12, 2026 | 4 to 5 pm | 429.86 |
| Lumen Thread Embroidery Inc.: lease year total |   |   |   | 229591 | 161026 | 585.3 | 16071.3 |   |   | 4348.19 |
| Halyard Dance Studio LLC | 5 | M-05 | Sep 2025 | 5426 | 3397.6 | 28.8 | 0 | Thu Sep 11, 2025 | 4 to 5 pm | 378.21 |
| Halyard Dance Studio LLC | 5 | M-05 | Oct 2025 | 5242.74 | 3226.02 | 22.4 | 0 | Thu Oct 9, 2025 | 4 to 5 pm | 331.33 |
| Halyard Dance Studio LLC | 5 | M-05 | Nov 2025 | 4876.06 | 2642.06 | 20.8 | 0 | Thu Nov 6, 2025 | 5 to 6 pm | 323.48 |
| Halyard Dance Studio LLC | 5 | M-05 | Dec 2025 | 4962.4 | 2969.2 | 22 | 0 | Mon Dec 22, 2025 | 4 to 5 pm | 294.87 |
| Halyard Dance Studio LLC | 5 | M-05 | Jan 2026 | 5062 | 2954.8 | 22 | 0 | Thu Jan 22, 2026 | 5 to 6 pm | 299.42 |
| Halyard Dance Studio LLC | 5 | M-05 | Feb 2026 | 4706.4 | 2811.2 | 2.4 | 0 | Wed Feb 18, 2026 | 10 to 11 am | 331.02 |

… (153 more rows in the original file)

**Sheet: Adds to utility meter**

| Every month adds up to the utility meter |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same figures as the first sheet, laid across. Owner is shown as two rows. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| kWh | Sep 2025 | Oct 2025 | Nov 2025 | Dec 2025 | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 | Jun 2026 | Jul 2026 | Aug 2026 | Lease year |
| Corbin Street Bread Co. | 15291.2 | 15100.1 | 15038.5 | 14859 | 15194.2 | 13869.1 | 15203.2 | 14688.2 | 16167.5 | 16421.8 | 17061.3 | 17267.7 | 186162 |
| Orsino Trimmings Corp. | 4347.2 | 4151.2 | 3663.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12162 |
| Ferrule Frame Works LLC | 0 | 0 | 0 | 0 | 0 | 4891.2 | 5162.4 | 5307.6 | 5712.4 | 6036.8 | 6003.6 | 5900.8 | 39014.8 |
| Roe Street Patternmakers Inc. | 5174.4 | 5056.68 | 4484.52 | 4917.6 | 4887.2 | 4468.8 | 4980 | 4960 | 5324 | 5798 | 5930 | 5648.4 | 61629.6 |
| Lumen Thread Embroidery Inc. | 16808.4 | 17220.2 | 15025 | 18875.4 | 19198.8 | 17912.7 | 19638.6 | 19630.2 | 20349 | 21338.4 | 22279.8 | 21314.4 | 229591 |
| Halyard Dance Studio LLC | 5426 | 5242.74 | 4876.06 | 4962.4 | 5062 | 4706.4 | 5040.4 | 5042.4 | 6087.6 | 6398.4 | 6680 | 7020.8 | 66545.2 |
| Sable Letterpress &amp; Bindery LLC | 7312.8 | 7286.62 | 6574.98 | 7020 | 6778.4 | 6515.33 | 7292.8 | 7176.8 | 7395.2 | 7798.4 | 8235.2 | 7891.2 | 87277.7 |
| Tessaly Showroom Group Inc. | 6879.4 | 6179.5 | 5477.9 | 6060.2 | 5928 | 5993.7 | 6151.2 | 6107.2 | 6687.7 | 7414 | 7783.6 | 7331.3 | 77993.7 |
| Osei Brandt Architects PLLC | 12668 | 13080.1 | 11855.5 | 11135.1 | 12046.8 | 11381.6 | 12740.8 | 12433.2 | 13222.3 | 14154.2 | 14453.5 | 14095.6 | 153267 |
| Northlight Stages LLC | 6190.7 | 6471.9 | 6328.5 | 5153.5 | 6074.6 | 5830.7 | 6335.7 | 6874 | 7376.5 | 7450.4 | 9017.2 | 7721.5 | 80825.2 |
| Quillfeather Post LLC | 6229 | 6260.4 | 5960.8 | 6112.6 | 6107.9 | 5495.7 | 6125.3 | 6003.1 | 6563 | 6476.4 | 6724 | 6700.5 | 74758.7 |
| Marlow Knit Studio Inc. | 6995.5 | 6719.3 | 5899.6 | 6513.2 | 6325 | 5953.7 | 6558.3 | 6630.2 | 7254.59 | 7651.41 | 7682.3 | 7795.2 | 81978.3 |
| Varga Accessories Ltd. | 10628.6 | 10732.9 | 9096.8 | 10005.7 | 9811.3 | 9120 | 9953.9 | 9955.7 | 11200.2 | 11862.4 | 12680 | 12141.7 | 127189 |
| Owner: house (M-01) | 13929.6 | 14301.9 | 14054.1 | 15368.8 | 16152 | 14288.8 | 14993.6 | 14138.4 | 14510.4 | 14449.6 | 14812.8 | 14784 | 175784 |
| Owner: 2nd floor, vacant and before commencement (M-02) | 0 | 0 | 0 | 9.6 | 773.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 783.2 |
| Unaccounted-for usage | 2533.03 | 2522.43 | 2381.87 | 2430.07 | 2468.17 | 2315.21 | 2564.89 | 2539.89 | 2701.43 | 2760.96 | 2886.48 | 2810.39 | 30914.8 |
| Total of the rows above | 120414 | 120326 | 110718 | 113423 | 116808 | 112743 | 122741 | 121487 | 130552 | 136011 | 142230 | 138423 | 1,485,875.85 |
| Utility meter 9418207 | 120414 | 120326 | 110718 | 113423 | 116808 | 112743 | 122741 | 121487 | 130552 | 136011 | 142230 | 138423 | 1,485,875.85 |
| Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| On-Peak kWh | Sep 2025 | Oct 2025 | Nov 2025 | Dec 2025 | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 | Jun 2026 | Jul 2026 | Aug 2026 | Lease year |
| Corbin Street Bread Co. | 3474.6 | 3460.8 | 2898.8 | 3313.1 | 3108.2 | 3026.9 | 3297.6 | 3317.5 | 3540.8 | 4203.6 | 4337.1 | 4091.4 | 42070.4 |
| Orsino Trimmings Corp. | 3478 | 3317.61 | 2812.72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9608.33 |
| Ferrule Frame Works LLC | 0 | 0 | 0 | 0 | 0 | 3730 | 3970 | 4192.4 | 4385.2 | 4871.2 | 4860 | 4577.2 | 30586 |
| Roe Street Patternmakers Inc. | 4204.4 | 4122.76 | 3478.25 | 3958 | 3893.2 | 3588 | 4001.6 | 4031.2 | 4274.8 | 4876.4 | 4962 | 4654.4 | 50045 |
| Lumen Thread Embroidery Inc. | 11767.8 | 12177.7 | 10036.4 | 13174.5 | 13181.4 | 12485.4 | 13690.8 | 13864.8 | 14161.8 | 15415.8 | 16050 | 15019.8 | 161026 |
| Halyard Dance Studio LLC | 3397.6 | 3226.02 | 2642.06 | 2969.2 | 2954.8 | 2811.2 | 3052 | 3111.6 | 3531.6 | 4078.4 | 4309.6 | 3993.6 | 40077.7 |
| Sable Letterpress &amp; Bindery LLC | 6054.4 | 6109.44 | 5235.1 | 5794.4 | 5514.8 | 5357.44 | 6027.2 | 5959.2 | 6073.6 | 6614.4 | 6965.6 | 6601.6 | 72307.2 |
| Tessaly Showroom Group Inc. | 5346.2 | 4671.2 | 3850 | 4468.2 | 4306.7 | 4597.5 | 4562.7 | 4610.7 | 5034.9 | 5954.9 | 6186.9 | 5739.5 | 59329.4 |
| Osei Brandt Architects PLLC | 8912.7 | 9284 | 7658.6 | 7259.5 | 7992 | 7895.1 | 8781.6 | 8825.2 | 9082 | 10458.3 | 10581.9 | 10074.3 | 106805 |
| Northlight Stages LLC | 4206.4 | 4604.1 | 4279.1 | 3635.1 | 3732.8 | 3947.8 | 3906.1 | 4251.3 | 4901.3 | 5588 | 6502.4 | 4602.2 | 54156.6 |
| Quillfeather Post LLC | 2570 | 2742 | 2209 | 2530 | 2421.1 | 2289.7 | 2540.4 | 2590.6 | 2516.3 | 2805.2 | 2821.2 | 2675 | 30710.5 |
| Marlow Knit Studio Inc. | 5478.8 | 5253.4 | 4316.8 | 5012.8 | 4701.7 | 4572.5 | 5048.6 | 5124.4 | 5598.16 | 6192.71 | 6155.1 | 6187 | 63642 |
| Varga Accessories Ltd. | 8029.6 | 8167.1 | 6382 | 7390.85 | 7067.2 | 6771.9 | 7321.2 | 7515.4 | 8421.6 | 9388.3 | 10017.5 | 9378.2 | 95850.9 |
| Owner: house (M-01) | 6660.8 | 7067.2 | 5887.79 | 7111.2 | 7093.6 | 6572.8 | 6988 | 6789.6 | 6517.6 | 7207.2 | 7192 | 6886.4 | 81974.2 |
| Owner: 2nd floor, vacant and before commencement (M-02) | 0 | 0 | 0 | 4.4 | 636 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 640.4 |
| Unaccounted-for usage | 1443.16 | 1457.19 | 1225.04 | 1337.3 | 1316.08 | -196.46 | 1430.21 | 1461.59 | 1493.2 | 1673.66 | 1725.68 | 1600.06 | 15966.7 |
| Total of the rows above | 75024.5 | 75660.5 | 62911.7 | 67958.6 | 67919.6 | 67449.8 | 74618 | 75645.5 | 79532.9 | 89328.1 | 92667 | 86080.7 | 914797 |
| Utility meter 9418207 | 75024.5 | 75660.5 | 62911.7 | 67958.6 | 67919.6 | 67449.8 | 74618 | 75645.5 | 79532.9 | 89328.1 | 92667 | 86080.7 | 914797 |
| Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| kWh in the Building Peak Hour | Sep 2025 | Oct 2025 | Nov 2025 | Dec 2025 | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 | Jun 2026 | Jul 2026 | Aug 2026 | Lease year |
| Corbin Street Bread Co. | 13.5 | 10.8 | 8.7 | 8.2 | 8 | 13.7 | 8.3 | 8.2 | 13.4 | 13.9 | 15.1 | 15.5 | 137.3 |
| Orsino Trimmings Corp. | 22.4 | 18 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 56.4 |
| Ferrule Frame Works LLC | 0 | 0 | 0 | 0 | 0 | 17.2 | 22 | 18.8 | 30.8 | 25.2 | 26.4 | 25.6 | 166 |
| Roe Street Patternmakers Inc. | 24 | 18.8 | 21.2 | 16.8 | 17.6 | 16.8 | 16.8 | 18.8 | 25.6 | 28 | 25.6 | 26.8 | 256.8 |
| Lumen Thread Embroidery Inc. | 46.2 | 39.6 | 43.2 | 41.4 | 49.5 | 46.8 | 48 | 46.8 | 61.8 | 54.6 | 52.2 | 55.2 | 585.3 |
| Halyard Dance Studio LLC | 28.8 | 22.4 | 20.8 | 22 | 22 | 2.4 | 19.2 | 22 | 34.8 | 36 | 36 | 34 | 300.4 |
| Sable Letterpress &amp; Bindery LLC | 34.8 | 34 | 26.4 | 29.2 | 26.4 | 33.65 | 29.6 | 27.2 | 29.6 | 28 | 48 | 24.8 | 371.65 |
| Tessaly Showroom Group Inc. | 30.4 | 24.7 | 23.2 | 19.6 | 23.2 | 28.4 | 21.6 | 24.1 | 35.2 | 32.5 | 38.8 | 39.7 | 341.4 |
| Osei Brandt Architects PLLC | 41.7 | 39.6 | 34.7 | 32.7 | 33.8 | 34.9 | 32.1 | 36.3 | 47.2 | 45.9 | 43.8 | 43.5 | 466.2 |
| Northlight Stages LLC | 25 | 26.5 | 34.5 | 33.8 | 27.1 | 47.3 | 29.2 | 27.4 | 30.5 | 41.7 | 29.4 | 34.2 | 386.6 |
| Quillfeather Post LLC | 9.1 | 8.9 | 8.7 | 8.3 | 8.4 | 7.9 | 8.3 | 8.7 | 9.5 | 9.6 | 9.9 | 9.5 | 106.8 |
| Marlow Knit Studio Inc. | 29.1 | 19.4 | 23 | 18.9 | 19.3 | 17.7 | 19.7 | 21.6 | 31.2 | 32.2 | 30.2 | 34.4 | 296.7 |
| Varga Accessories Ltd. | 42.9 | 42 | 34 | 34.2 | 34.9 | 35 | 33.3 | 35.5 | 53 | 55.4 | 54.7 | 51.4 | 506.3 |
| Owner: house (M-01) | 24 | 20.8 | 23.2 | 23.2 | 24.8 | 23.2 | 24.8 | 23.2 | 27.2 | 24.8 | 24.8 | 27.2 | 291.2 |
| Owner: 2nd floor, vacant and before commencement (M-02) | 0 | 0 | 0 | 0 | 0.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.4 |
| Unaccounted-for usage | 6.31 | 5.83 | 5.88 | 6.57 | 4.02 | 6.07 | 5.87 | 5.96 | 8.08 | 8.5 | 7.59 | 8.06 | 78.74 |
| Total of the rows above | 378.21 | 331.33 | 323.48 | 294.87 | 299.42 | 331.02 | 318.77 | 324.56 | 437.88 | 436.3 | 442.49 | 429.86 | 4348.19 |

… (22 more rows in the original file)

**Sheet: Building Peak Hours**

| Building Peak Hour of each Month (Rider E-1(e)), New York time |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Month | Date | Hour | Utility meter kWh | Next highest hour | Its kWh | Submeters in the peak hour | Remarks |
| Sep 2025 | Thu Sep 11, 2025 | 4 to 5 pm | 378.21 | Thu Sep 11, 2025, 5 to 6 pm | 377.47 | 371.9 |   |
| Oct 2025 | Thu Oct 9, 2025 | 4 to 5 pm | 331.33 | Tue Oct 14, 2025, 4 to 5 pm | 329.08 | 325.5 |   |
| Nov 2025 | Thu Nov 6, 2025 | 5 to 6 pm | 323.48 | Thu Nov 6, 2025, 4 to 5 pm | 321.85 | 317.6 |   |
| Dec 2025 | Mon Dec 22, 2025 | 4 to 5 pm | 294.87 | Mon Dec 22, 2025, 5 to 6 pm | 293.15 | 288.3 | Lumen: 13.80 of this hour is Estimated. |
| Jan 2026 | Thu Jan 22, 2026 | 5 to 6 pm | 299.42 | Mon Jan 19, 2026, 4 to 5 pm | 293.93 | 295.4 | Lumen: 16.50 of this hour is Estimated. |
| Feb 2026 | Wed Feb 18, 2026 | 10 to 11 am | 331.02 | Wed Feb 18, 2026, 11 am to 12 pm | 324.99 | 324.947 | Lumen 15.60 and Sable 33.65 of this hour are Estimated. 2/10 and 2/11 were not registered; rebuilt from submeters, their busiest hour is about 301. |
| Mar 2026 | Tue Mar 3, 2026 | 4 to 5 pm | 318.77 | Tue Mar 3, 2026, 2 to 3 pm | 318.02 | 312.9 |   |
| Apr 2026 | Thu Apr 23, 2026 | 4 to 5 pm | 324.56 | Fri Apr 10, 2026, 4 to 5 pm | 321.52 | 318.6 |   |
| May 2026 | Wed May 27, 2026 | 4 to 5 pm | 437.88 | Tue May 19, 2026, 4 to 5 pm | 425.83 | 429.8 | Gateway 2 clock was 4 h slow in this hour; stamps corrected. |
| Jun 2026 | Wed Jun 17, 2026 | 4 to 5 pm | 436.3 | Mon Jun 22, 2026, 4 to 5 pm | 420.14 | 427.8 | Gateway 2 clock was 4 h slow in this hour; stamps corrected. |
| Jul 2026 | Wed Jul 15, 2026 | 4 to 5 pm | 442.49 | Wed Jul 1, 2026, 4 to 5 pm | 438.15 | 434.9 |   |
| Aug 2026 | Wed Aug 12, 2026 | 4 to 5 pm | 429.86 | Mon Aug 10, 2026, 2 to 3 pm | 425.32 | 421.8 |   |

**Sheet: Changes by meter**

| From the export as recorded to what is charged, lease year, in the order applied |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line is the change that step made. Plus adds to the meter's tenant, minus takes away. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| kWh | M-01 | M-02 | M-03 | M-04 | M-05 | M-06 | M-07 | M-08 | M-09 | M-10 | M-11 | M-12 | M-13 | All |
| As recorded (hours with no reading count as nil) | 174491 | 51771.6 | -338589 | 212622 | 66056.8 | -242682 | 186145 | 138170 | 93022.1 | 155545 | 74749.3 | 81950.6 | -872869 | -219616 |
| Stray 0.00 and blank readings bridged | 0 | 3.2 | 0 | 0 | 0 | 9.6 | 0 | 0 | 0 | 0 | 0 | 0 | 12.2 | 25 |
| Register rollover (M-03, M-13); M-06 register restart | 0 | 0 | 400000 | 0 | 0 | 360210 | 0 | 0 | 0 | 0 | 0 | 0 | 1000000 | 1,760,210.40 |
| M-06 old unit at 40, not 80 | 0 | 0 | 0 | 0 | 0 | -35644 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -35644 |
| Channels of M-08 and M-09 uncrossed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -60205.3 | 60205.3 | 0 | 0 | 0 | 0 | 0 |
| Gateway 2 clock put right | 0 | 0 | 0 | 0 | 0 | 0 | 16.9 | 29.5 | 39.3 | 39 | 9.4 | 27.7 | 45.7 | 207.5 |
| Gateway 1 outage: metered kWh placed in hours | 1292.8 | 185.2 | 218.4 | 897.6 | 488.4 | 327.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3409.6 |
| M-12 comm loss: metered kWh placed in hours | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| M-04 phase C estimated (Rider E-4) | 0 | 0 | 0 | 16071.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16071.3 |
| M-06 dead meter estimated (Rider E-4) | 0 | 0 | 0 | 0 | 0 | 5056.13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5056.1 |
| M-11 taken out of M-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -74758.7 | 0 | 0 | 0 | -74758.7 |
| Charged to tenants and Owner | 175784 | 51960 | 61629.6 | 229591 | 66545.2 | 87277.7 | 186162 | 77993.7 | 153267 | 80825.2 | 74758.7 | 81978.3 | 127189 | 1,454,961.00 |
| On-Peak kWh | M-01 | M-02 | M-03 | M-04 | M-05 | M-06 | M-07 | M-08 | M-09 | M-10 | M-11 | M-12 | M-13 | All |
| As recorded (hours with no reading count as nil) | 81766.4 | 40760.8 | -350048 | 149557 | 39955.2 | -262860 | 44553.2 | 94276.4 | 67362.8 | 83207.9 | 30681.6 | 61248.3 | 93107.2 | 173568 |
| Stray 0.00 and blank readings bridged | 0 | 0 | 0 | 0 | 0 | 9.6 | 0 | 0 | 0 | 0 | 0 | 0 | 6.05 | 15.6 |
| Register rollover (M-03, M-13); M-06 register restart | 0 | 0 | 400000 | 0 | 0 | 360210 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 760210 |
| M-06 old unit at 40, not 80 | 0 | 0 | 0 | 0 | 0 | -29377.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -29377.6 |
| Channels of M-08 and M-09 uncrossed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -36754.6 | 36754.6 | 0 | 0 | 0 | 0 | 0 |
| Gateway 2 clock put right | 0 | 0 | 0 | 0 | 0 | 0 | -2482.8 | 1807.6 | 2687.8 | 1659.2 | 28.9 | 2649.2 | 2737.6 | 9087.5 |
| Gateway 1 outage: metered kWh placed in hours | 207.798 | 73.932 | 93.408 | 344.71 | 122.474 | 155.75 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 998.1 |
| M-12 comm loss: metered kWh placed in hours | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -255.527 | 0 | -255.5 |
| M-04 phase C estimated (Rider E-4) | 0 | 0 | 0 | 11124.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11124.9 |
| M-06 dead meter estimated (Rider E-4) | 0 | 0 | 0 | 0 | 0 | 4169.03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4169 |
| M-11 taken out of M-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -30710.5 | 0 | 0 | 0 | -30710.5 |
| Charged to tenants and Owner | 81974.2 | 40834.7 | 50045 | 161026 | 40077.7 | 72307.2 | 42070.4 | 59329.4 | 106805 | 54156.6 | 30710.5 | 63642 | 95850.8 | 898830 |
| kWh in Building Peak Hours | M-01 | M-02 | M-03 | M-04 | M-05 | M-06 | M-07 | M-08 | M-09 | M-10 | M-11 | M-12 | M-13 | All |
| As recorded (hours with no reading count as nil) | 291.2 | 222.8 | 256.8 | 539.4 | 300.4 | 488.8 | 134.7 | 394.4 | 289.8 | 440.4 | 106.3 | 239.4 | 410.6 | 4115 |
| Stray 0.00 and blank readings bridged | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Register rollover (M-03, M-13); M-06 register restart | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| M-06 old unit at 40, not 80 | 0 | 0 | 0 | 0 | 0 | -150.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -150.8 |
| Channels of M-08 and M-09 uncrossed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -113.4 | 113.4 | 0 | 0 | 0 | 0 | 0 |
| Gateway 2 clock put right | 0 | 0 | 0 | 0 | 0 | 0 | 2.6 | 60.4 | 63 | 53 | 0.5 | 57.3 | 95.7 | 332.5 |
| Gateway 1 outage: metered kWh placed in hours | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| M-12 comm loss: metered kWh placed in hours | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| M-04 phase C estimated (Rider E-4) | 0 | 0 | 0 | 45.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 45.9 |
| M-06 dead meter estimated (Rider E-4) | 0 | 0 | 0 | 0 | 0 | 33.647 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33.6 |
| M-11 taken out of M-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -106.8 | 0 | 0 | 0 | -106.8 |
| Charged to tenants and Owner | 291.2 | 222.8 | 256.8 | 585.3 | 300.4 | 371.6 | 137.3 | 341.4 | 466.2 | 386.6 | 106.8 | 296.7 | 506.3 | 4269.4 |
| Estimated kWh (Rider E-4), by month | Meter | Month | kWh | On-Peak | Peak Hour |   |   |   |   |   |   |   |   |   |
| Lumen Thread Embroidery Inc. | M-04 | Dec 2025 | 5735.4 | 3970.5 | 13.8 |   |   |   |   |   |   |   |   |   |
| Lumen Thread Embroidery Inc. | M-04 | Jan 2026 | 6399.6 | 4393.8 | 16.5 |   |   |   |   |   |   |   |   |   |
| Lumen Thread Embroidery Inc. | M-04 | Feb 2026 | 3936.3 | 2760.6 | 15.6 |   |   |   |   |   |   |   |   |   |
| Sable Letterpress &amp; Bindery LLC | M-06 | Feb 2026 | 5056.13 | 4169.04 | 33.65 |   |   |   |   |   |   |   |   |   |
| Registered kWh whose hours we had to place (not Estimated kWh) | Meter | Month | kWh | Event |   |   |   |   |   |   |   |   |   |   |
| Owner: house (M-01) | M-01 | Oct 2025 | 197.889 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Owner: house (M-01) | M-01 | Nov 2025 | 1094.91 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Orsino Trimmings Corp. | M-02 | Oct 2025 | 62.805 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Orsino Trimmings Corp. | M-02 | Nov 2025 | 122.395 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Roe Street Patternmakers Inc. | M-03 | Oct 2025 | 80.679 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Roe Street Patternmakers Inc. | M-03 | Nov 2025 | 137.721 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Lumen Thread Embroidery Inc. | M-04 | Oct 2025 | 316.391 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Lumen Thread Embroidery Inc. | M-04 | Nov 2025 | 581.209 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Halyard Dance Studio LLC | M-05 | Oct 2025 | 125.143 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Halyard Dance Studio LLC | M-05 | Nov 2025 | 363.257 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Sable Letterpress &amp; Bindery LLC | M-06 | Oct 2025 | 109.015 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Sable Letterpress &amp; Bindery LLC | M-06 | Nov 2025 | 218.185 | Gateway 1 outage (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |
| Marlow Knit Studio Inc. | M-12 | May 2026 | 215.891 | M-12 comm loss (includes the part-read hour at each end) |   |   |   |   |   |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Other choices**

| What another choice would have done: the other choice minus ours, lease year |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Question | What we did | The other choice | Tenant or account | Meter | kWh | On-Peak kWh | kWh in Building Peak Hours |
| M-04, phase C not registered | Add one half of registered kWh, from 12/3 1:15 pm to 2/19 10:45 am | No estimate; bill what registered | Lumen Thread Embroidery Inc. | M-04 | -16071.3 | -11124.9 | -45.9 |
| M-04, phase C not registered | Add one half of registered kWh, from 12/3 1:15 pm to 2/19 10:45 am | Use the amps read on 2/19: C is 0.5042 of A+B, not 0.5 | Lumen Thread Embroidery Inc. | M-04 | 133.9 | 92.7 | 0.4 |
| M-04, phase C not registered | Add one half of registered kWh, from 12/3 1:15 pm to 2/19 10:45 am | Start when the cabinet was opened, 8:30 am | Lumen Thread Embroidery Inc. | M-04 | 99.3 | 99.3 | 0 |
| M-06, dead 2/5 to 2/26 | Utility meter less all other use; usual pattern for the 48 hours the utility estimated | Usual pattern for every hour (4 weeks before and after) | Sable Letterpress &amp; Bindery LLC | M-06 | -151.7 | -101.6 | -6 |
| M-06, dead 2/5 to 2/26 | Utility meter less all other use; usual pattern for the 48 hours the utility estimated | No estimate; bill what registered | Sable Letterpress &amp; Bindery LLC | M-06 | -5056.1 | -4169 | -33.6 |
| M-06, dead 2/5 to 2/26 | Utility meter less all other use; usual pattern for the 48 hours the utility estimated | For the 48 hours, scale the usual pattern to what the utility's own two-day estimate leaves | Sable Letterpress &amp; Bindery LLC | M-06 | -26.6 | -24 | 0 |
| M-06, dead 2/5 to 2/26 | Utility meter less all other use; usual pattern for the 48 hours the utility estimated | Same method, with M-04 on the 2/19 amps ratio | Sable Letterpress &amp; Bindery LLC | M-06 | -20.5 | -13.9 | -0.1 |
| M-06 multiplier before 2/26 | 40: the log says the old CTs were 200:5 | 80, as schedule rev. 5 now reads | Sable Letterpress &amp; Bindery LLC | M-06 | 35971.2 | 29533.4 | 150.8 |
| M-08 and M-09 labels to 6/23 | Cross them back | Leave the export's labels | Tessaly Showroom Group Inc. | M-08 | 60205.3 | 37625 | 116 |
| M-08 and M-09 labels to 6/23 | Cross them back | Leave the export's labels | Osei Brandt Architects PLLC | M-09 | -60205.3 | -37625 | -116 |
| M-11 behind M-10 | Bill Northlight M-10 less M-11 | Bill M-10 in full (Suite 910 billed twice) | Northlight Stages LLC | M-10 | 74758.7 | 30710.5 | 106.8 |
| Gateway 1 outage 10/31 to 11/3 | Spread each meter's known total on its usual pattern | Spread it evenly | Owner: house (M-01) | M-01 | 0 | -33.7 | 0 |
| Gateway 1 outage 10/31 to 11/3 | Spread each meter's known total on its usual pattern | Spread it evenly | Orsino Trimmings Corp. | M-02 | 0 | -37.7 | 0 |
| Gateway 1 outage 10/31 to 11/3 | Spread each meter's known total on its usual pattern | Spread it evenly | Roe Street Patternmakers Inc. | M-03 | 0 | -52.2 | 0 |
| Gateway 1 outage 10/31 to 11/3 | Spread each meter's known total on its usual pattern | Spread it evenly | Lumen Thread Embroidery Inc. | M-04 | 0 | -203.7 | 0 |
| Gateway 1 outage 10/31 to 11/3 | Spread each meter's known total on its usual pattern | Spread it evenly | Halyard Dance Studio LLC | M-05 | 0 | -62 | 0 |
| Gateway 1 outage 10/31 to 11/3 | Spread each meter's known total on its usual pattern | Spread it evenly | Sable Letterpress &amp; Bindery LLC | M-06 | 0 | -91.3 | 0 |
| M-12 not heard 5/29 to 6/2 | Spread the known total on the utility balance | Spread it on M-12's usual pattern | Marlow Knit Studio Inc. | M-12 | 0 | 19.3 | 0 |
| M-12 not heard 5/29 to 6/2 | Spread the known total on the utility balance | Spread it evenly | Marlow Knit Studio Inc. | M-12 | 0 | -175 | 0 |
| M-12 not heard 5/29 to 6/2 | Spread the known total on the utility balance | Leave it all in the hour it arrived | Marlow Knit Studio Inc. | M-12 | 0 | 255.5 | 0 |
| Gateway 2 clock, 5/14 to 6/23 | Move the stamps 4 h later | Leave them | Corbin Street Bread Co. | M-07 | 0 | 2487.2 | -2.6 |
| Gateway 2 clock, 5/14 to 6/23 | Move the stamps 4 h later | Leave them | Tessaly Showroom Group Inc. | M-08 | 0 | -1796.2 | -60.4 |
| Gateway 2 clock, 5/14 to 6/23 | Move the stamps 4 h later | Leave them | Osei Brandt Architects PLLC | M-09 | 0 | -2682.2 | -63 |
| Gateway 2 clock, 5/14 to 6/23 | Move the stamps 4 h later | Leave them | Northlight Stages LLC | M-10 | 0 | -1621.6 | -52.5 |
| Gateway 2 clock, 5/14 to 6/23 | Move the stamps 4 h later | Leave them | Quillfeather Post LLC | M-11 | 0 | -28.1 | -0.5 |
| Gateway 2 clock, 5/14 to 6/23 | Move the stamps 4 h later | Leave them | Marlow Knit Studio Inc. | M-12 | 0 | -2192.8 | -57.3 |
| Gateway 2 clock, 5/14 to 6/23 | Move the stamps 4 h later | Leave them | Varga Accessories Ltd. | M-13 | 0 | -2724.7 | -95.7 |
| Effect on a month end |   | Month | Tenant or account | Meter | kWh, ours | Other minus ours |   |
| Gateway 1 outage spread evenly |   | Oct 2025 (the next month moves the other way) | Owner: house (M-01) | M-01 | 14301.9 | -26.3 |   |
| Gateway 1 outage spread evenly |   | Oct 2025 (the next month moves the other way) | Orsino Trimmings Corp. | M-02 | 4151.2 | -32.9 |   |
| Gateway 1 outage spread evenly |   | Oct 2025 (the next month moves the other way) | Roe Street Patternmakers Inc. | M-03 | 5056.68 | -46.8 |   |
| Gateway 1 outage spread evenly |   | Oct 2025 (the next month moves the other way) | Lumen Thread Embroidery Inc. | M-04 | 17220.2 | -188.2 |   |
| Gateway 1 outage spread evenly |   | Oct 2025 (the next month moves the other way) | Halyard Dance Studio LLC | M-05 | 5242.74 | -61.9 |   |
| Gateway 1 outage spread evenly |   | Oct 2025 (the next month moves the other way) | Sable Letterpress &amp; Bindery LLC | M-06 | 7286.61 | -59.2 |   |
| M-12 spread on its usual pattern |   | May 2026 (the next month moves the other way) | Marlow Knit Studio Inc. | M-12 | 7254.59 | -22.2 |   |
| M-12 spread evenly |   | May 2026 (the next month moves the other way) | Marlow Knit Studio Inc. | M-12 | 7254.59 | 121.2 |   |
| M-12 left in the hour it arrived |   | May 2026 (the next month moves the other way) | Marlow Knit Studio Inc. | M-12 | 7254.59 | -211.2 |   |

**Sheet: Checks**

| Checks behind the method |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Check |   |   | Basis |   |   | Result |   |   |
| Normal unaccounted-for usage, kWh per hour |   |   | Least squares, hours with every meter good and utility actual |   |   | 0.8668 + 0.015727 x utility kWh; 6,564 hours; hourly scatter (standard deviation) 0.70 kWh |   |   |
| M-04: missing kWh found by the utility balance |   |   | Excess unaccounted-for usage / M-04 registered kWh, 12/3 2 pm to 2/5 10 am |   |   | 0.4993 over 1,532 hours. We use 0.5. The 2/19 amps give 0.5042 |   |   |
| M-04: share missing on 12/3, 8:30 am to 1 pm |   |   | Excess unaccounted-for usage / M-04 registered kWh |   |   | 0.007 |   |   |
| M-04: share missing on 12/3, 1:30 to 6 pm |   |   | Excess unaccounted-for usage / M-04 registered kWh |   |   | 0.500 |   |   |
| M-12: utility balance against its own register |   |   | 5/29 7:30 pm to 6/2 9:30 am |   |   | balance 545.6 kWh, register 544.5 kWh |   |   |
| M-06: methods tried on 3-week periods when it was reading |   |   | 27 periods, total kWh estimated against registered |   |   | utility balance: typical miss 9, worst 23 kWh. Usual pattern: typical miss 204, worst 474 kWh |   |   |
| M-06: usual pattern tried on other Tuesday-Wednesday pairs |   |   | 49 pairs |   |   | typical miss 69, worst 183 kWh in the two days |   |   |
| Gateway 1 outage: usual pattern tried on other weekends |   |   | 48 weekends for M-01; kWh put before Friday midnight against registered |   |   | typical miss: M-01 9, M-02 6, M-03 6, M-04 23, M-05 14, M-06 9 kWh |   |   |
| M-06 old unit: 40 against 80 |   |   | September 2025 unaccounted-for usage under each multiplier |   |   | at 40: 2,533 kWh. At 80: -4,780 kWh, more than the utility delivered |   |   |
| Utility meter estimated by the utility |   |   | 2/10 12 am to 2/12 12 am, 192 intervals at 46.79 kWh |   |   | utility 8,983.68 kWh, submeters 8,827.4 kWh. M-06 by usual pattern 592.4, by balance 565.9 |   |   |
| Busiest hour inside those two days, rebuilt from submeters |   |   | Submeters plus normal unaccounted-for usage |   |   | 300.6 kWh at Feb 11, 4 PM; the February Building Peak Hour registered 331.02 |   |   |
| M-06 half hours where the balance went below zero and was set to zero |   |   | Nights and a weekend, when the 6th floor uses little |   |   | 11 half hours, 2.3 kWh in all |   |   |
| Peter's 39 face readings against the corrected record |   |   | Interpolated to the minute he noted |   |   | largest difference 0.53 kWh (M-10, 2025-09-30) |   |   |
| Read rounds: the face of each meter against the gateway at the same minute (register units) |   |   |   |   |   |   |   |   |
| Date | Time | Meter | Serial no. | Read off the face | Gateway column of that name | Gateway, corrected | Difference | Difference, kWh |
| 2025-09-30 | 10:05 | M-01 | TR4-118204 | 3302.8 | 3302.8 | 3302.8 | 0.0017 | 0.1333 |
| 2025-09-30 | 10:09 | M-02 | TR4-118211 | 8322.52 | 8322.52 | 8322.52 | 0.004 | 0.16 |
| 2025-09-30 | 10:13 | M-03 | TR4-118207 | 8589 | 8589.01 | 8589.01 | 0.0053 | 0.2133 |
| 2025-09-30 | 10:17 | M-04 | TR4-118219 | 2563.67 | 2563.67 | 2563.67 | 0.0013 | 0.08 |
| 2025-09-30 | 10:21 | M-05 | TR4-118203 | 2015.09 | 2015.08 | 2015.08 | -0.006 | -0.24 |
| 2025-09-30 | 10:25 | M-06 | TR4-118215 | 3785.55 | 3785.55 | 3785.55 | 0.0033 | 0.1333 |
| 2025-09-30 | 10:38 | M-07 | PX2-70431 | 303051 | 303051 | 303051 | 0.02 | 0.02 |
| 2025-09-30 | 10:42 | M-08 | PX2-70436 | 358104 | 306211 | 358104 | 0.12 | 0.12 |
| 2025-09-30 | 10:46 | M-09 | PX2-70439 | 306213 | 358106 | 306213 | -0.04 | -0.04 |
| 2025-09-30 | 10:50 | M-10 | PX2-70440 | 210514 | 210514 | 210514 | 0.5333 | 0.5333 |
| 2025-09-30 | 10:54 | M-11 | PX2-70458 | 66706.8 | 66706.8 | 66706.8 | 0.04 | 0.04 |
| 2025-09-30 | 10:58 | M-12 | PX2-70442 | 348788 | 348788 | 348788 | 0.0067 | 0.0067 |
| 2025-09-30 | 11:02 | M-13 | PX2-70447 | 911811 | 911811 | 911811 | -0.0067 | -0.0067 |
| 2026-01-14 | 13:20 | M-01 | TR4-118204 | 3940.54 | 3940.54 | 3940.54 | 0 | 0 |
| 2026-01-14 | 13:24 | M-02 | TR4-118211 | 8521.49 | 8521.49 | 8521.49 | 0 | 0 |
| 2026-01-14 | 13:28 | M-03 | TR4-118207 | 9004.25 | 9004.26 | 9004.26 | 0.0053 | 0.2133 |
| 2026-01-14 | 13:32 | M-04 | TR4-118219 | 3415.55 | 3415.55 | 3415.55 | -0.0047 | -0.28 |
| 2026-01-14 | 13:36 | M-05 | TR4-118203 | 2448.17 | 2448.17 | 2448.17 | 0.004 | 0.16 |
| 2026-01-14 | 13:40 | M-06 | TR4-118215 | 4379.42 | 4379.42 | 4379.42 | -0.0033 | -0.1333 |
| 2026-01-14 | 13:53 | M-07 | PX2-70431 | 354956 | 354956 | 354956 | 0.0533 | 0.0533 |
| 2026-01-14 | 13:57 | M-08 | PX2-70436 | 378443 | 347532 | 378443 | 0.02 | 0.02 |
| 2026-01-14 | 14:01 | M-09 | PX2-70439 | 347534 | 378444 | 347534 | 0.0433 | 0.0433 |
| 2026-01-14 | 14:05 | M-10 | PX2-70440 | 252264 | 252264 | 252264 | 0.2 | 0.2 |
| 2026-01-14 | 14:09 | M-11 | PX2-70458 | 87824.2 | 87824.2 | 87824.2 | 0.03 | 0.03 |
| 2026-01-14 | 14:13 | M-12 | PX2-70442 | 370740 | 370740 | 370740 | -0.03 | -0.03 |
| 2026-01-14 | 14:17 | M-13 | PX2-70447 | 946058 | 946058 | 946058 | -0.09 | -0.09 |
| 2026-07-16 | 09:40 | M-01 | TR4-118204 | 5050.87 | 5050.87 | 5050.87 | 0 | 0 |
| 2026-07-16 | 09:44 | M-02 | TR4-118211 | 9287.66 | 9287.66 | 9287.66 | -0.0047 | -0.1867 |
| 2026-07-16 | 09:48 | M-03 | TR4-118207 | 9787.12 | 9787.12 | 9787.12 | -0 | -0 |
| 2026-07-16 | 09:52 | M-04 | TR4-118219 | 5299.21 | 5299.21 | 5299.21 | -0.0027 | -0.16 |
| 2026-07-16 | 09:56 | M-05 | TR4-118203 | 3287.05 | 3287.05 | 3287.05 | -0.0027 | -0.1067 |
| 2026-07-16 | 10:00 | M-06 | TR4-126650 | 429.79 | 429.79 | 429.79 | 0 | 0 |
| 2026-07-16 | 10:13 | M-07 | PX2-70431 | 448370 | 448370 | 448370 | 0.0533 | 0.0533 |
| 2026-07-16 | 10:17 | M-08 | PX2-70436 | 418001 | 418001 | 418001 | 0.26 | 0.26 |
| 2026-07-16 | 10:21 | M-09 | PX2-70439 | 425653 | 425653 | 425653 | 0.07 | 0.07 |
| 2026-07-16 | 10:25 | M-10 | PX2-70440 | 331455 | 331455 | 331455 | 0.0167 | 0.0167 |
| 2026-07-16 | 10:29 | M-11 | PX2-70458 | 125291 | 125291 | 125291 | -0.0533 | -0.0533 |
| 2026-07-16 | 10:33 | M-12 | PX2-70442 | 412179 | 412178 | 412178 | -0.11 | -0.11 |
| 2026-07-16 | 10:37 | M-13 | PX2-70447 | 9734.2 | 9734.27 | 9734.27 | 0.0667 | 0.0667 |

**Sheet: Definitions**

| Definitions, and how to read hourly\_clean.csv |   |
|---|---|
| On-Peak Hours | 8 am to 10 pm, Monday to Friday, except: Sep 1, 2025 Labor Day; Nov 27, 2025 Thanksgiving Day; Dec 25, 2025 Christmas Day; Jan 1, 2026 New Year's Day; May 25, 2026 Memorial Day; Jul 3, 2026 Independence Day, observed (July 4 is a Saturday). |
| Building Peak Hour | The clock hour of the Month with the most kWh registered on the utility meter. The download is in Eastern Standard Time all year; summer hours are moved one hour later. |
| Estimated kWh | Electricity a Submeter failed to register (M-04 phase C, M-06 dead). Included in kWh. Where the Submeter did register and only the gateway missed the hours, the kWh is not Estimated. |
| Northlight and Quillfeather | M-11 is fed from panel LP-9, behind M-10. Northlight is M-10 less M-11. Quillfeather is M-11. |
| 2nd floor (M-02) | Orsino to 11/30/2025. Owner 12/1/2025 to 1/31/2026, including Ferrule's build-out from 1/20. Ferrule from 2/1/2026. |
| Owner | Submeter M-01 (house) and M-02 while vacant or before commencement. |
| Unaccounted-for usage | Utility meter less all tenants and Owner. Wiring losses, meter tolerance, the fire alarm and meter room lights. |
| Rounding | Hours to 0.001 kWh. Months to 0.01 kWh, and lease year totals add the rounded months. |
| hour\_start\_new\_york, utc\_offset | Start of the hour. 1:00 am on 11/2/2025 appears twice, told apart by the offset. 2:00 am on 3/8/2026 does not exist. |
| reading\_...\_recorded, kwh\_recorded | The export at its word: its column, its time stamp, the rev. 5 multiplier. kwh\_recorded = (end - start) x multiplier\_recorded. Blank where the export has no reading at that stamp. Stray 0.00 readings and rollovers leave very large plus and minus values here on purpose. Where 5/14/2026 stamps appear … |
| kwh\_clean | What we stand behind for that meter, registered plus estimated. M-10 here still includes M-11. |
| kwh\_estimated | The part of kwh\_clean that the Submeter did not register. |
| status | How kwh\_recorded became kwh\_clean. 'as recorded' means no change. More than one step is separated by a semicolon. |
| reading\_...\_used, multiplier\_used | The readings kwh\_clean comes from, after the column and the clock are put right. Blank where there was no usable reading. |
| charged\_to, kwh\_charged | Whose account the hour goes to, and the kWh. Sum kwh\_charged by charged\_to and month for the tenant figures. For M-10 this is M-10 less M-11. |
