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
    for k, ttl in (("kwh", "kWh"), ("on", "On-Peak kWh"), ("pk", "kWh in the Building Peak Hour"), ("est", "Estimated kWh (included in kWh above)")):
        ws.write(r, 0, ttl, headl)
        for c, m in enumerate(MONTHS): ws.write(r, 1 + c, mname[m], head)
        ws.write(r, 13, "Lease year", head); r += 1; a = r
        def line(name, vals, ft=txt, fn=num):
            nonlocal r
            ws.write(r, 0, name, ft)
            for c, m in enumerate(MONTHS): ws.write_number(r, 1 + c, vals[m], fn)
            ws.write_formula(r, 13, f"=SUM(B{r+1}:M{r+1})", fn, round(sum(vals), 2)); r += 1
        for n in names: line(n, q[k].loc[n])
        if k != "est":
            line(UNACC, unacc[k])
            tot = q[k].sum() + unacc[k]
        else: tot = q[k].sum()
        ws.write(r, 0, "Total of the rows above", bt)
        for c in range(13): ws.write_formula(r, 1 + c, f"=SUM({CL[c+1]}{a+1}:{CL[c+1]}{r})", bn, round(tot.iloc[c] if c < 12 else tot.sum(), 2))
        r += 1
        if k != "est":
            line("Utility meter 9418207", q["U_" + k])
            ws.write(r, 0, "Difference", txt)
            for c in range(13): ws.write_formula(r, 1 + c, f"=ROUND({CL[c+1]}{r}-{CL[c+1]}{r-1},2)", num, 0.0)
            r += 1
        r += 1
    feb = q["U_kwh"]["2026-02"]
    for t in ("February: the utility estimated its own meter from 2/10 12 am to 2/12 12 am, the same 46.79 kWh in all 192 quarter hours. The flat figure is too low by day and "
              "too high by night, so February On-Peak unaccounted-for usage is below zero. No tenant figure depends on those utility values.",
              "Unaccounted-for usage includes the fire alarm and the meter room lights, which are connected ahead of every submeter (riser E-601).",
              "In the hours estimated or placed from the utility balance (M-06, M-12), unaccounted-for usage is set at its normal level and is not an independent check."):
        ws.merge_range(r, 0, r, 13, t, wrap); ws.set_row(r, 28); r += 1
    ws.set_landscape(); ws.fit_to_pages(1, 0); ws.set_paper(1)

    # ---- sheet 3: Building Peak Hours
    ws = wb.add_worksheet("Building Peak Hours"); ws.hide_gridlines(2)
    ws.write(0, 0, "Building Peak Hour of each Month (Rider E-1(e)), New York time", title)
    hd = ["Month", "Date", "Hour", "Utility meter kWh", "Next highest hour", "Its kWh", "Submeters in the peak hour", "Remarks"]
    for c, h in enumerate(hd): ws.write(2, c, h, head)
    ws.set_row(2, 32); ws.set_column(0, 0, 11); ws.set_column(1, 1, 18); ws.set_column(2, 2, 13); ws.set_column(3, 3, 12); ws.set_column(4, 4, 30); ws.set_column(5, 6, 13); ws.set_column(7, 7, 70)
    for i, m in enumerate(MONTHS):
        t, t2 = peak[m], second[m]; row = 3 + i
        note = ""
        if m == "2026-02":
            note = (f"Lumen {q['est_pk'].loc[[n for n in q['est_pk'].index if n.startswith('Lumen')][0], m]:.2f} and Sable "
                    f"{q['est_pk'].loc[[n for n in q['est_pk'].index if n.startswith('Sable')][0], m]:.2f} of this hour are Estimated. 2/10 and 2/11 were not registered; "
                    f"rebuilt from submeters, their busiest hour is about {x['feb'][1]:.0f}.")
        elif any(abs(q['est_pk'][m]) > 0): 
            n = q['est_pk'][m].idxmax(); note = f"{n.split()[0]}: {q['est_pk'][m].max():.2f} of this hour is Estimated."
        elif m in ("2026-05", "2026-06"): note = "Gateway 2 clock was 4 h slow in this hour; stamps corrected."
        for c, v in enumerate((mname[m], day(t), hr(t))): ws.write(row, c, v, txt)
        ws.write_number(row, 3, U[t], num); ws.write(row, 4, f"{day(t2)}, {hr(t2)}", ind); ws.write_number(row, 5, U[t2], num)
        ws.write_number(row, 6, net.loc[t].sum(), num); ws.write(row, 7, note, indw)
        if m == "2026-02": ws.set_row(row, 40)
    ws.set_landscape(); ws.fit_to_pages(1, 0)

    # ---- sheet 4: changes, recorded to charged
    ws = wb.add_worksheet("Changes by meter"); ws.hide_gridlines(2); ws.freeze_panes(0, 1)
    ws.set_column(0, 0, 54); ws.set_column(1, 13, 12.5); ws.set_column(14, 14, 13)
    ws.write(0, 0, "From the export as recorded to what is charged, lease year, in the order applied", title)
    ws.write(1, 0, "Each line is the change that step made. Plus adds to the meter's tenant, minus takes away.", sub); r = 3
    for label, rows in x["steps"]:
        ws.write(r, 0, label, headl)
        for c, m in enumerate(METERS): ws.write(r, 1 + c, m, head)
        ws.write(r, 14, "All", head); r += 1; a = r
        for j, (n, v) in enumerate(rows):
            last = j == len(rows) - 1
            ws.write(r, 0, n, bt if last else txt)
            for c, m in enumerate(METERS):
                if last: ws.write_formula(r, 1 + c, f"=SUM({CL[c+1]}{a+1}:{CL[c+1]}{r})", numb1, round(v[m], 1))
                else: ws.write_number(r, 1 + c, round(v[m], 3), n1 if j == 0 else plus)
            ws.write_formula(r, 14, f"=SUM(B{r+1}:N{r+1})", numb1 if last else (n1 if j == 0 else plus), round(v.sum(), 1)); r += 1
        r += 1
    ws.write(r, 0, "Estimated kWh (Rider E-4), by month", headl)
    for c, h in enumerate(("Meter", "Month", "kWh", "On-Peak", "Peak Hour")): ws.write(r, 1 + c, h, head)
    r += 1
    for n, mt in [(n, t["meter"]) for t in tenants for n in [t["tenant"]] if q["est"].loc[n].sum() > 0]:
        for m in MONTHS:
            if q["est"].loc[n, m] > 0:
                ws.write(r, 0, n, txt); ws.write(r, 1, mt, txt); ws.write(r, 2, mname[m], txt)
                for c, k in enumerate(("est", "est_on", "est_pk")): ws.write_number(r, 3 + c, q[k].loc[n, m], num)
                r += 1
    r += 1
    ws.write(r, 0, "Registered kWh whose hours we had to place (not Estimated kWh)", headl)
    for c, h in enumerate(("Meter", "Month", "kWh")): ws.write(r, 1 + c, h, head)
    ws.write(r, 4, "Event", headl); r += 1
    for who, m, lab, v, mon in x["timing"]:
        ws.write(r, 0, who, txt); ws.write(r, 1, m, txt); ws.write(r, 2, mname[mon], txt); ws.write_number(r, 3, v, num); ws.write(r, 4, lab + " (includes the part-read hour at each end)", ind); r += 1
    ws.set_landscape(); ws.fit_to_pages(1, 0)

    # ---- sheet 5: other choices
    ws = wb.add_worksheet("Other choices"); ws.hide_gridlines(2); ws.freeze_panes(3, 0)
    ws.write(0, 0, "What another choice would have done: the other choice minus ours, lease year", title)
    hd = ["Question", "What we did", "The other choice", "Tenant or account", "Meter", "kWh", "On-Peak kWh", "kWh in Building Peak Hours"]
    for c, h in enumerate(hd): ws.write(2, c, h, headl if c < 4 else head)
    ws.set_row(2, 32); ws.set_column(0, 0, 30); ws.set_column(1, 2, 44); ws.set_column(3, 3, 40); ws.set_column(4, 4, 8); ws.set_column(5, 7, 13); r = 3
    for a in x["alt"]:
        for c in range(5): ws.write(r, c, a[c], wtop)
        for c in range(5, 8): ws.write_number(r, c, round(a[c], 1), plust)
        ws.set_row(r, 27); r += 1
    r += 1
    for c, h in enumerate(("Effect on a month end", "", "Month", "Tenant or account", "Meter", "kWh, ours", "Other minus ours")): ws.write(r, c, h, headl if c < 4 else head)
    r += 1
    for t, who, m, mon, o, d in x["month_split"]:
        ws.merge_range(r, 0, r, 1, t, txt); ws.write(r, 2, mname[mon] + " (the next month moves the other way)", txt); ws.write(r, 3, who, txt); ws.write(r, 4, m, txt)
        ws.write_number(r, 5, o, n1); ws.write_number(r, 6, round(d, 1), plus); r += 1
    ws.set_landscape(); ws.fit_to_pages(1, 0)

    # ---- sheet 6: checks
    ws = wb.add_worksheet("Checks"); ws.hide_gridlines(2)
    ws.write(0, 0, "Checks behind the method", title)
    for c, h in enumerate(("Check", "Basis", "Result")): ws.merge_range(2, c * 3, 2, c * 3 + 2, h, headl)
    ws.set_column(0, 8, 17); r = 3
    for row in x["checks"]:
        for c in range(3): ws.merge_range(r, c * 3, r, c * 3 + 2, row[c], wrap)
        ws.set_row(r, 30); r += 1
    r += 1; ws.write(r, 0, "Read rounds: the face of each meter against the gateway at the same minute (register units)", sec); r += 1
    for c, h in enumerate(("Date", "Time", "Meter", "Serial no.", "Read off the face", "Gateway column of that name", "Gateway, corrected", "Difference", "Difference, kWh")): ws.write(r, c, h, head)
    ws.set_row(r, 32); r += 1
    for d, t, m, sn, v, g, tr, df, k in x["rounds"]:
        for c, z in enumerate((d, t, m, sn)): ws.write(r, c, z, txt)
        ws.write_number(r, 4, v, num); ws.write_number(r, 5, g, warn if abs(g - v) > 100 else num); ws.write_number(r, 6, tr, num)
        ws.write_number(r, 7, df, num); ws.write_number(r, 8, df * k, num); r += 1
    ws.set_landscape(); ws.fit_to_pages(1, 0)

    # ---- sheet 7: definitions and column guide
    ws = wb.add_worksheet("Definitions"); ws.hide_gridlines(2); ws.set_column(0, 0, 34); ws.set_column(1, 1, 120)
    ws.write(0, 0, "Definitions, and how to read hourly_clean.csv", title); r = 2
    D_ = [("On-Peak Hours", "8 am to 10 pm, Monday to Friday, except: " + "; ".join(f"{pd.Timestamp(k):%b %-d, %Y} {v}" for k, v in HOLIDAYS.items()) + "."),
          ("Building Peak Hour", "The clock hour of the Month with the most kWh registered on the utility meter. The download is in Eastern Standard Time all year; summer hours are moved one hour later."),
          ("Estimated kWh", "Electricity a Submeter failed to register (M-04 phase C, M-06 dead). Included in kWh. Where the Submeter did register and only the gateway missed the hours, the kWh is not Estimated."),
          ("Northlight and Quillfeather", "M-11 is fed from panel LP-9, behind M-10. Northlight is M-10 less M-11. Quillfeather is M-11."),
          ("2nd floor (M-02)", "Orsino to 11/30/2025. Owner 12/1/2025 to 1/31/2026, including Ferrule's build-out from 1/20. Ferrule from 2/1/2026."),
          ("Owner", "Submeter M-01 (house) and M-02 while vacant or before commencement."),
          ("Unaccounted-for usage", "Utility meter less all tenants and Owner. Wiring losses, meter tolerance, the fire alarm and meter room lights."),
          ("Rounding", "Hours to 0.001 kWh. Months to 0.01 kWh, and lease year totals add the rounded months."), (None, None),
          ("hour_start_new_york, utc_offset", "Start of the hour. 1:00 am on 11/2/2025 appears twice, told apart by the offset. 2:00 am on 3/8/2026 does not exist."),
          ("reading_..._recorded, kwh_recorded", "The export at its word: its column, its time stamp, the rev. 5 multiplier. kwh_recorded = (end - start) x multiplier_recorded. Blank where the export has no reading at that stamp. "
           "Stray 0.00 readings and rollovers leave very large plus and minus values here on purpose. Where 5/14/2026 stamps appear twice, the first reading is shown."),
          ("kwh_clean", "What we stand behind for that meter, registered plus estimated. M-10 here still includes M-11."),
          ("kwh_estimated", "The part of kwh_clean that the Submeter did not register."),
          ("status", "How kwh_recorded became kwh_clean. 'as recorded' means no change. More than one step is separated by a semicolon."),
          ("reading_..._used, multiplier_used", "The readings kwh_clean comes from, after the column and the clock are put right. Blank where there was no usable reading."),
          ("charged_to, kwh_charged", "Whose account the hour goes to, and the kWh. Sum kwh_charged by charged_to and month for the tenant figures. For M-10 this is M-10 less M-11.")]
    for a, b in D_:
        if a: ws.write(r, 0, a, F(bold=True, valign="top")); ws.write(r, 1, b, wrap); ws.set_row(r, 15 * (1 + len(b) // 125))
        r += 1
    ws.set_landscape(); ws.fit_to_pages(1, 0)
    wb.close()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: python build_usage.py <source folder> <output folder>")
    main(Path(sys.argv[1]), Path(sys.argv[2]))
