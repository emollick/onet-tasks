#!/usr/bin/env python3
"""
Turns the files in the results folder into the Excel workbook and the chart.
    python make_workbook.py            (run hf60_sim.py first; add --stress to that run if you want the What-ifs sheet refreshed)
Needs openpyxl and matplotlib.
"""
import sys
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.formatting.rule import CellIsRule
import hf60_sim as sim

from openpyxl.drawing.image import Image as XImage

cp = sim.load_settings(); F = cp["files"]
res = Path(F["results_folder"]); res = res if res.is_absolute() else sim.HERE / res
opt = pd.read_csv(res / "options.csv"); mon = pd.read_csv(res / "options_by_month.csv"); inp = pd.read_csv(res / "inputs_used.csv")
bt = pd.read_csv(res / "backtest.csv") if (res / "backtest.csv").exists() else None
wi = pd.read_csv(res / "what_ifs.csv") if (res / "what_ifs.csv").exists() else None
data = sim.Data(cp)
members = data.orders.drop_duplicates("cust_id").set_index("cust_id").customer
for k, v in members.items(): inp["note"] = inp.note.fillna("").str.replace(k, v, regex=False)
TARGET = cp["season"].getfloat("target"); BUDGET = cp["budget"].getfloat("limit")
MN = {1: "January", 2: "February", 3: "March", 4: "April", 5: "May", 6: "June", 7: "July", 8: "August", 9: "September", 10: "October", 11: "November", 12: "December"}
months = sorted(mon.month.unique())
lab = lambda ym: f"{MN[int(ym) % 100]} {int(ym) // 100}"
best = opt[opt.in_budget].iloc[0]
units_only = opt[opt.in_budget & (opt.agency == 0) & (opt.saturday == 0) & (opt.van == 0)].sort_values("units").iloc[-1]
nothing = opt[(opt.units == 0) & (opt.agency == 0) & (opt.saturday == 0) & (opt.van == 0)].iloc[0]
M = {(r.option, r.month): r for r in mon.itertuples()}
long = lambda s: s[0].upper() + s[1:]

# ------------------------------------------------------------------ look
NAVY, GREY = "1F3A5F", "F2F4F7"
head = dict(font=Font(name="Calibri", bold=True, color="FFFFFF", size=11), fill=PatternFill("solid", fgColor=NAVY), alignment=Alignment(wrap_text=True, vertical="center", horizontal="center"))
thin = Side(style="thin", color="D5DAE1"); box = Border(bottom=thin)
wrap = Alignment(wrap_text=True, vertical="top")
PCT, USD, ONE, INT = "0%", '"$"#,##0', "0.0", "#,##0"
wb = Workbook()

def sheet(title, heading, notes=(), widths=()):
    ws = wb.active if wb.active.title == "Sheet" else wb.create_sheet()
    ws.title = title; ws.sheet_view.showGridLines = False
    ws["A1"] = heading; ws["A1"].font = Font(name="Calibri", bold=True, size=14, color=NAVY)
    r = 2
    for n in notes: ws.cell(r, 1, n).font = Font(name="Calibri", size=10, color="444444"); r += 1
    for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws, r + 1

def table(ws, r, heads, rows, fmts=None, bold=lambda row: False, height=32):
    for c, h in enumerate(heads, 1):
        x = ws.cell(r, c, h)
        for k, v in head.items(): setattr(x, k, v)
    ws.row_dimensions[r].height = height
    for row in rows:
        r += 1; b = bold(row)
        for c, v in enumerate(row, 1):
            if isinstance(v, float) and v != v: v = None
            if hasattr(v, "item"): v = v.item()
            x = ws.cell(r, c, v); x.border = box; x.font = Font(name="Calibri", size=11, bold=b)
            txt = isinstance(v, str) and not v.startswith("=")
            x.alignment = Alignment(vertical="top", wrap_text=txt and c > 1, horizontal="left" if txt else "right", indent=1 if txt and c > 1 else 0)
            if fmts and fmts[c - 1]: x.number_format = fmts[c - 1]
            if b: x.fill = PatternFill("solid", fgColor="E3ECF7")
    return r

# ------------------------------------------------------------------ 1 Summary
N = f"{cp['run'].getint('winters'):,}"
ws, r = sheet("Summary", "HF60 pool, December 2026 - February 2027: what each mix does" if months[0] == 202612 else f"HF60 pool, {lab(months[0])} - {lab(months[-1])}: what each mix does",
    [f"Best shot inside ${BUDGET:,.0f}: {best.option}, ${best.cost:,.0f}. Chance of {TARGET:.0%} on time in all three months: about {best.all_months:.0%}. Every mix was run through the same {N} simulated winters.",
     f"'On time' is the agreement's count: delivered within 6 hours of the first request. Callbacks are not new requests and a late unit does not count (Art. 1.6, 1.7)."],
    [60, 12, 13, 13, 13, 18, 18, 20])
pick = [nothing.option, units_only.option] + [o for o in opt[opt.in_budget].option.head(6)] + list(opt[~opt.in_budget].sort_values("cost").option)
rows = []
for o in dict.fromkeys(pick):
    q = opt[opt.option == o].iloc[0]
    rows.append([long(o) + ("" if q.in_budget else "  (over budget)"), q.cost] + [M[o, m].service for m in months] + [q.all_months, q.miss1, q.miss2])
r = table(ws, r, ["Mix", "Cost"] + [f"{MN[m % 100]}: average share on time" for m in months] + [f"Chance all three months reach {TARGET:.0%}", "Chance exactly one month misses", "Chance two or more miss (co-op may end the agreement)"],
          rows, [None, USD, "0.0%", "0.0%", "0.0%", PCT, PCT, PCT], bold=lambda x: x[0] == long(best.option), height=78)
ws.freeze_panes = "B5"; r += 2
for t in ["Sheets",
          "Options by month - every mix inside the budget (and a few above it), month by month",
          "What-ifs - the leading mixes again under busier winters, a slow agency tech, late units and so on",
          "Back-test - the model against winters 2024-25 and 2025-26, and against the bench since the Norvane bulletin",
          "Inputs - every number used, where it came from, and what is an assumption",
          "Past service - last two years counted the way the new agreement counts",
          "Turndowns as read - each line of Madison's log and whether it was taken as a first request or a callback"]:
    ws.cell(r, 1, t).font = Font(name="Calibri", size=11, bold=t == "Sheets"); r += 1

# ------------------------------------------------------------------ 2 Options by month
cU, cA, cS, cV = cp["fleet"].getfloat("new_unit_cost"), cp["agency_tech"].getfloat("cost_each"), cp["saturday_bench"].getfloat("cost_total"), cp["van"].getfloat("extra_cost_total")
ws, r = sheet("Options by month", "Every mix, month by month",
    [f"Sorted by chance of reaching {TARGET:.0%} in all three months; mixes over ${BUDGET:,.0f} are at the bottom. Cost is worked out from the prices in row 5.",
     "Requests are the same for every mix. 'Low' and 'High' are the range 8 winters in 10 fall inside. Dock to shelf is in calendar days and includes drying."],
    [48, 8, 8, 10, 8, 12, 12] + [10.5] * (8 * len(months)) + [12, 12])
for c, v in ((1, "Price each"), (2, cU), (3, cA), (4, cS), (5, cV), (6, "Budget"), (7, BUDGET)):
    x = ws.cell(5, c, v); x.font = Font(name="Calibri", bold=True, color="0000FF" if not isinstance(v, str) else "000000"); x.number_format = USD; x.alignment = Alignment(horizontal="right" if c > 1 else None)
r = 7; c = 8
for m in months:
    ws.merge_cells(start_row=r, start_column=c, end_row=r, end_column=c + 7); x = ws.cell(r, c, lab(m)); x.font = Font(name="Calibri", bold=True, color=NAVY, size=12); x.alignment = Alignment(horizontal="center")
    c += 8
heads = ["Mix", "New units", "Agency techs", "Saturday bench (1 = yes)", "Extra van (1 = yes)", "Cost", "Left in budget"] + ["Requests", "On time", "Turned away", "Share on time", "Low", "High", f"Chance of {TARGET:.0%}", "Dock to shelf, days"] * len(months) + ["Chance all three", "Chance two or more miss"]
rows = []; rr = r + 1
for q in opt.itertuples():
    rr += 1
    row = [long(q.option), q.units, q.agency, q.saturday, q.van, f"=B{rr}*$B$5+C{rr}*$C$5+D{rr}*$D$5+E{rr}*$E$5", f"=$G$5-F{rr}"]
    for m in months:
        x = M[q.option, m]; row += [x.requested, x.ontime, x.turned_away, x.service, x.low, x.high, x.chance, x.dock_to_shelf]
    rows.append(row + [q.all_months, q.miss2])
last = table(ws, r + 1, heads, rows, [None, INT, INT, INT, INT, USD, '"$"#,##0;[Red]-"$"#,##0'] + [INT, INT, INT, "0.0%", PCT, PCT, PCT, ONE] * len(months) + [PCT, PCT], bold=lambda x: x[0] == long(best.option), height=62)
for k in range(len(months)):
    col = L(8 + 8 * k + 3); ws.conditional_formatting.add(f"{col}{r+2}:{col}{last}", CellIsRule(operator="greaterThanOrEqual", formula=[str(TARGET)], font=Font(color="1B7F3B", bold=True)))
ws.freeze_panes = ws.cell(r + 2, 2)

# ------------------------------------------------------------------ 3 What-ifs
if wi is not None:
    cols = list(dict.fromkeys(wi.option)); over_b = set(opt[~opt.in_budget].option); cols = [c for c in cols if c not in over_b] + [c for c in cols if c in over_b]; nb = sum(c not in over_b for c in cols)
    ws, r = sheet("What-ifs", "What if the winter, or the plan, does not go as expected?",
        [f"Chance of {TARGET:.0%} on time in all three months. One thing is changed at a time; the best mix inside the budget in each row is in bold green.",
         "The two 'exact repeat' rows put the actual requests from that winter on this winter's calendar, plus Edgecombe, under today's bench procedure."], [52] + [19] * len(cols))
    def block(r, what, title):
        ws.cell(r, 1, title).font = Font(name="Calibri", bold=True, size=12, color=NAVY)
        p = wi.pivot(index="what_if", columns="option", values=what).reindex(list(dict.fromkeys(wi.what_if)))[cols]
        e = table(ws, r + 1, ["What if"] + [long(x) + (" (OVER BUDGET)" if x in over_b else "") for x in cols], [[i] + list(v) for i, v in zip(p.index, p.values.tolist())], [None] + [PCT] * len(cols), height=62)
        for i, v in enumerate(p.values.tolist()):
            v = v[:nb]; b = max(v) if what == "all_months" else min(v)
            for j, y in enumerate(v):
                if round(y, 3) == round(b, 3) and (what != "all_months" or y > 0.004): ws.cell(r + 2 + i, j + 2).font = Font(name="Calibri", bold=True, color="1B7F3B")
        return e + 2
    r = block(r, "all_months", f"Chance all three months reach {TARGET:.0%}"); block(r, "miss2", "Chance two or more months miss (co-op may end the agreement) - lowest inside the budget in bold")
    ws.freeze_panes = "B5"

# ------------------------------------------------------------------ 4 Back-test
if bt is not None:
    ws, r = sheet("Back-test", "Does the model reproduce what actually happened?",
        ["The model was given the actual first requests and the actual other-equipment jobs for each past winter, that winter's fleet, and the old bench procedure. It was not told who got turned away.",
         "Stays, bench times and van misses were drawn from the same two years of records, so this tests how the model works, not whether next winter's demand is right.",
         f"Low and High are the range 8 runs in 10 fall inside ({cp['run'].getint('backtest_winters'):,} runs)."],
        [16, 18, 9, 10, 11, 11, 9, 9, 11, 10, 10, 9, 9, 12, 12, 12, 12])
    a = bt[bt.model_lo.notna()]; rows = []; rr = r
    for q in a.itertuples():
        rr += 1
        rows.append([q.winter, lab(q.month) if q.month else "Whole winter", q.fleet, q.requested, q.actual_service, q.model_service, q.model_lo, q.model_hi, f"=F{rr}-E{rr}", q.actual_away, q.model_away, q.away_lo, q.away_hi, q.actual_turns, q.model_turns, q.actual_days, q.model_days])
    e = table(ws, r, ["Winter", "Month", "Rentable units", "Units requested", "Share on time: actual", "Share on time: model", "Low", "High", "Model less actual", "Turned away: actual", "Turned away: model", "Low", "High", "Units back on the dock: actual", "Units back on the dock: model", "Dock to shelf, days: actual", "Dock to shelf, days: model"],
              rows, [None, None, INT, INT, "0.0%", "0.0%", "0.0%", "0.0%", '+0.0%;-0.0%', INT, INT, INT, INT, INT, INT, ONE, ONE], bold=lambda x: x[1] == "Whole winter", height=62)
    inside = sum(q.model_lo - 1e-9 <= q.actual_service <= q.model_hi + 1e-9 for q in a[a.month > 0].itertuples()); n = (a.month > 0).sum()
    r = e + 2
    out = [f"{lab(q.month)} (actual {q.actual_service:.1%}, model {q.model_service:.1%})" for q in a[a.month > 0].itertuples() if not q.model_lo - 1e-9 <= q.actual_service <= q.model_hi + 1e-9]
    for t in [f"The actual share on time falls inside the model's 8-in-10 range in {inside} of {n} months." + (f" Outside it: {'; '.join(out)}." if out else ""),
              "A single month can land several points off either way. Read the options as odds, not as a promise for one month."]:
        ws.cell(r, 1, t).font = Font(name="Calibri", size=11); r += 1
    r += 1; ws.cell(r, 1, "The bench since the Norvane bulletin").font = Font(name="Calibri", bold=True, size=12, color=NAVY)
    b = bt[bt.model_lo.isna()]
    table(ws, r + 1, ["Period", "Month", "Rentable units at the start", "Units requested", "Back on the dock: actual", "Back on the dock: model", "Dock to shelf, days: actual", "Dock to shelf, days: model"],
          [[q.winter, lab(q.month), q.fleet, q.requested, q.actual_turns, q.model_turns, q.actual_days, q.model_days] for q in b.itertuples()], [None, None, INT, INT, INT, INT, ONE, ONE], height=62)
    ws.freeze_panes = "C7"

# ------------------------------------------------------------------ 5 Inputs
ws, r = sheet("Inputs", "Inputs used and where they came from", ["Averages are shown here; the model draws from the actual records (real stays, real bench times, real order sizes), not from the average."], [15, 48, 14, 22, 44, 90])
r = table(ws, r, ["Group", "Input", "Value", "Unit", "Source", "Note"], inp[["group", "input", "value", "unit", "source", "note"]].values.tolist(), [None, None, "General", None, None, None])
for i, q in enumerate(inp.itertuples()):
    c = ws.cell(r - len(inp) + 1 + i, 3); c.number_format = "0.0%" if q.unit.startswith("share") else ("#,##0" if q.value >= 60 or q.value == int(q.value) else "0.0")
r += 2; ws.cell(r, 1, "From the quote, the agreement, the letter and Jeff's note (change these in settings.ini)").font = Font(name="Calibri", bold=True, size=12, color=NAVY)
B, A, S, V, E = cp["bench"], cp["agency_tech"], cp["saturday_bench"], cp["van"], cp["new_member"]
d = lambda t: f"{pd.Timestamp(t):%b} {pd.Timestamp(t).day}, {pd.Timestamp(t).year}"
doc = [("Agreement", "Target share on time, each month", TARGET, "share", "FB-2026-014, Art. 4.2", "Measured for all members together, by calendar month, months not averaged (Art. 4.3)"),
       ("Costs", "New unit with freight", cU, "dollars", "Norvane Q-88213", f"Lots of {cp['fleet'].getint('lot_size')}; same price for 5 to 30"),
       ("Costs", "Agency bench tech, full season", cA, "dollars", "Jeff's note", "13 weeks x 37.5 h x $64. All or nothing"),
       ("Costs", "Saturday bench, full season", cS, "dollars", "Jeff's note", "13 Saturdays x $852. All or nothing"),
       ("Costs", "Extra van, full season", cV, "dollars", "Jeff's note", "26 runs x $265. All or nothing"),
       ("Calendar", "New units arrive", d(cp["fleet"]["new_unit_delivery"]), "", "Norvane Q-88213, term 2", "Needs the PO at Norvane by October 2. Units then go through incoming inspection on our bench"),
       ("Calendar", "Agency tech", f"{d(A['first_day'])} to {d(A['last_day'])}", "", "Jeff's note", "Monday to Friday, same hours and pace as our two"),
       ("Calendar", "Saturday bench", f"{d(S['first_day'])} to {d(S['last_day'])}", "", "Jeff's note", "Joseph and Ama, 8 to 2. The agency tech does not work Saturdays"),
       ("Calendar", "Extra van", f"{d(V['extra_first_day'])} to {d(V['extra_last_day'])}", "", "Jeff's note", "Tuesdays and Thursdays"),
       ("Calendar", "Bench and van closed", "Dec 25, Jan 1", "", "Jeff's note", "Both are Fridays this winter, so a van day is lost each time. Deliveries still go"),
       ("Bench", "Drying before the shelf", B.getfloat("dry_hours"), "hours", "Norvane TSB-26-04, step 8", "The log shows units go up at 7:30 the next morning, so nothing is turned the same day any more"),
       ("New member", f"{E['name']} units needed on day one", E.getint("starting_units"), "units", "Letter of Sept 3", f"{d(E['start'])}, all requested that morning"),
       ("New member", f"{E['name']} average on rent", E.getint("average_in_use"), "units", "Letter of Sept 3", "They saw 9 to 13 last winter; What-ifs has a run two units higher"),
       ("New member", f"{E['name']} average stay", E.getint("average_days_on_rent"), "days", "Letter of Sept 3", "Spread of stays taken from our other nursing homes. 11 units at 40 days works out to about 8 new starts a month")]
r = table(ws, r + 1, ["Group", "Input", "Value", "Unit", "Source", "Note"], doc, [None] * 6)
for i, q in enumerate(doc): ws.cell(r - len(doc) + 1 + i, 3).number_format = PCT if q[3] == "share" else USD if q[3] == "dollars" else "General"
r += 2; ws.cell(r, 1, "Assumptions - judgment calls, please correct any that are wrong").font = Font(name="Calibri", bold=True, size=12, color=NAVY)
T_ = sum(M[best.option, m].units_back for m in months)
ass = [("Requests", "This winter looks like the average of the last two", f"The whole winter can still land above or below that, typically by {cp['season'].getfloat('winter_swing'):.0%}. Two winters is thin evidence; see What-ifs for 10% and 20% busier."),
       ("Requests", "A turned-down request is a miss", "We say no when the shelf is empty and nothing comes off drying until the next morning, so it cannot be made good inside 6 hours."),
       ("Requests", "Turndown lines with no callback note are first requests", "One Inwood line (Dec 30, 2024, 9:25am) could be a callback. It is counted as new."),
       ("Bench", "Nobody starts a new job after 3:05 pm", "Never happened in two years of scans. Jobs already started are finished."),
       ("Bench", "Saturday: last job starts at 12:35 pm", "Same 85 minutes before quitting time as on a weekday. Units turned on Saturday go up Sunday at 7:30, as Friday's go up Saturday now."),
       ("Bench", "The rack is worked oldest first, whatever it is", "Jeff's note, and the log bears it out."),
       ("Bench", "New units are inspected but not dried", "As in May 2026."),
       ("Fleet", "No more units scrapped or lost before December", "What-ifs has a run with three fewer."),
       ("Costs", "Not included: seal kits and port brushes", f"The bulletin gives no price after the first free pack. One of each a turn, roughly the same count for any mix that fixes the bench. {T_:.0f} turns over the season on the best mix, so the ${BUDGET - best.cost:,.0f} left in the budget covers about ${(BUDGET - best.cost) / T_:.0f} a turn."),
       ("Costs", "Not worked out: the 8% credit", "Rental charges were not in the folder, so the dollar cost of a missed month is not shown.")]
hr = r + 1
for c, h in ((1, "Group"), (2, "Assumption"), (3, "Why, and what it affects")):
    x = ws.cell(hr, c, h)
    for k, v in head.items(): setattr(x, k, v)
ws.merge_cells(start_row=hr, start_column=3, end_row=hr, end_column=6)
for i, (g, t, n_) in enumerate(ass, hr + 1):
    for c, v in ((1, g), (2, t), (3, n_)): x = ws.cell(i, c, v); x.alignment = wrap; x.font = Font(name="Calibri", size=11)
    ws.merge_cells(start_row=i, start_column=3, end_row=i, end_column=6); ws.row_dimensions[i].height = 31

# ------------------------------------------------------------------ 6 Past service
ws, r = sheet("Past service", "The last two years, counted the way the new agreement counts",
    ["First requests only. A callback for the same patient is not a new request, and a unit sent on a callback is late, not on time.", "'Short in the log' is the raw total in Madison's log, which counts the same patient again on each callback."], [18, 14, 14, 14, 14, 16, 18, 16])
nd = data.need.assign(M=data.need.ts.dt.to_period("M")).groupby("M")[["n", "ontime", "short"]].sum()
late = data.orders[data.orders.callback].groupby(data.orders.requested.dt.to_period("M")).units_shipped.sum(); rawsh = data.turndowns.groupby(data.turndowns.ts.dt.to_period("M")).Short.sum()
t4 = r; rows = []
for i, (p, q) in enumerate(nd.iterrows(), r + 1): rows.append([p.strftime("%B %Y"), int(q.n), int(q.ontime), int(q.short), f"=C{i}/B{i}", int(late.get(p, 0)), int(rawsh.get(p, 0)), 0.95 if p.month in (12, 1, 2) else 0.90])
e = table(ws, r, ["Month", "Units requested", "On time", "Turned away", "Share on time", "Sent late on a callback", "Short in the log", "Target under the new agreement"], rows, [None, INT, INT, INT, "0.0%", INT, INT, PCT], height=48)
ws.conditional_formatting.add(f"E{r+1}:E{e}", CellIsRule(operator="lessThan", formula=[f"H{r+1}"], font=Font(color="C0392B", bold=True))); ws.freeze_panes = ws.cell(r + 1, 2)

# ------------------------------------------------------------------ 7 Turndowns as read
ws, r = sheet("Turndowns as read", "Madison's log, line by line, as the model read it", ["If a line is marked wrong, fix the note in the log and run the model again."], [14, 10, 20, 10, 9, 9, 44, 18])
T = data.turndowns
e = table(ws, r, ["Date", "Time", "Who", "Asked for", "Sent", "Short", "Notes", "Taken as"], [[q.ts.to_pydatetime(), f"{q.ts:%I:%M %p}".lstrip("0"), q.Who, q._4, q.Sent, q.Short, q.Notes if isinstance(q.Notes, str) else "", "Callback" if q.callback else "First request"] for q in T.itertuples()], ["yyyy-mm-dd"] + [None] * 7)
ws.freeze_panes = ws.cell(r + 1, 1); ws.auto_filter.ref = f"A{r}:H{e}"

# ------------------------------------------------------------------ the chart
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib import font_manager
have = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams["font.family"] = [f for f in ("Calibri", "Carlito", "DejaVu Sans") if f in have][:1]
fig, ax = plt.subplots(figsize=(6.9, 3.05), dpi=220); series = list(dict.fromkeys([nothing.option, units_only.option, best.option]))
names = {nothing.option: "Do nothing", units_only.option: f"{units_only.option} (${units_only.cost:,.0f})", best.option: f"{best.option} (${best.cost:,.0f})"}; col = ["#B8C0CC", "#D9822B", "#1F5FA8"]
w = 0.27
for k, o in enumerate(series):
    xs = [i + (k - 1) * w for i in range(len(months))]; q = [M[o, m] for m in months]; ys = [100 * z.service for z in q]
    ax.bar(xs, ys, w * 0.94, color=col[k], label=names[o])
    ax.vlines(xs, [100 * z.low for z in q], [100 * z.high for z in q], color="#222222", lw=1.3, zorder=4)
    for x, y in zip(xs, ys): ax.text(x, 14, f"{y:.0f}%", ha="center", va="center", fontsize=12, color="white" if k else "#333333", fontweight="bold")
ax.axhline(100 * TARGET, color="#C0392B", lw=1.5, ls="--", zorder=3, xmax=0.895)
ax.text(len(months) - 0.5, 100 * TARGET, f"{TARGET:.0%}\nrequired", color="#C0392B", fontsize=10, va="center", ha="left", linespacing=1.0)
ax.set_xticks(range(len(months)), [MN[m % 100] for m in months], fontsize=11); ax.set_ylim(0, 104); ax.set_xlim(-0.5, len(months) - 0.15); ax.set_yticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"], fontsize=9, color="#555555")
for s_ in ("top", "right", "left"): ax.spines[s_].set_visible(False)
ax.tick_params(length=0); ax.set_ylabel("Requests delivered on time", fontsize=9.5, color="#555555")
ax.legend(loc="upper center", bbox_to_anchor=(0.46, -0.1), ncol=3, frameon=False, fontsize=9.5, handlelength=1.1, columnspacing=1.3)
fig.tight_layout(pad=0.4); fig.savefig(res / "chart.png"); print("Chart:", res / "chart.png")

pic = XImage(str(res / "chart.png")); pic.width, pic.height = 720, 318
sm = wb["Summary"]; sm.add_image(pic, f"A{sm.max_row + 4}")
sm.cell(sm.max_row + 2, 1, "Average share on time by month. The thin line is the range 8 winters in 10 fall inside.").font = Font(name="Calibri", bold=True, size=11, color=NAVY)
sm.page_setup.fitToHeight = 1
target = Path(sys.argv[1]) if len(sys.argv) > 1 else res / "HF60_winter_results.xlsx"
wb.save(target); print("Workbook:", target)

