"""Write the workbook from the result files. Totals, averages and counts are live formulas."""
import sys
import openpyxl
from openpyxl.chart import LineChart, Reference
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as CL
from common import *

inp, out, dest = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
S = Sched(inp)
R = lambda f: pd.read_csv(out / f)
wb = openpyxl.Workbook()
wb.remove(wb.active)
HEAD, FILL = Font(name="Calibri", bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F3A4D")
PALE, LATEF = PatternFill("solid", fgColor="E8EEF2"), PatternFill("solid", bgColor="F6CFC7")
THIN = Border(bottom=Side(style="thin", color="C9D3DA"))


def stamp(batch_date, sec):
    """Seconds after 22:30 on the batch date, as a date and time Excel understands."""
    return (pd.Timestamp(batch_date) + pd.Timedelta(hours=22, minutes=30) + pd.Timedelta(seconds=round(float(sec)))).to_pydatetime()


def short(d):
    d = pd.Timestamp(d)
    return f"{d:%b} {d.day}"


def day(d):
    return pd.Timestamp(d).to_pydatetime()


def sheet(name, title, notes, widths):
    ws = wb.create_sheet(name)
    ws["A1"] = title
    ws["A1"].font = Font(name="Calibri", bold=True, size=14)
    for i, n in enumerate(notes):
        ws.cell(2 + i, 1, n).font = Font(name="Calibri", italic=True, color="44525C")
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[CL(i)].width = w
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
    ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    return ws


def header(ws, row, names, freeze=None):
    for i, n in enumerate(names, 1):
        c = ws.cell(row, i, n)
        c.font, c.fill = HEAD, FILL
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 1 else "center")
    ws.row_dimensions[row].height = 64
    if freeze:
        ws.freeze_panes = freeze
        ws.print_title_rows = f"{row}:{row}"


def put(ws, row, vals, fmts=(), bold=False, fill=None):
    for i, v in enumerate(vals, 1):
        if isinstance(v, np.generic):
            v = v.item()
        c = ws.cell(row, i, v)
        c.border = THIN
        if i <= len(fmts) and fmts[i - 1]:
            c.number_format = fmts[i - 1]
        if i > 1 and isinstance(v, str) and (not v.startswith("=") or v.startswith(("=TEXT", '=IF(F', "=IF(E", "=IF(I", "=IF(M")) and ('"yes"' in v or "TEXT" in v)):
            c.alignment = Alignment(horizontal="left", indent=1)
        if bold:
            c.font = Font(name="Calibri", bold=True)
        if fill:
            c.fill = fill


D, T, N0, N1 = "ddd mmm d, yyyy", "hh:mm:ss", "#,##0", "0.0"
PM = '+0.0;-0.0;0.0'
memo = []  # (memo statement, formula, number format, where)

# ================= Finish by night =================
ft, bt, lg = R("finish_times.csv"), R("backtest.csv").set_index("batch_date"), None
ws = F1 = sheet("Finish by night", "P_BUYDESK finish time, every logged night", [
    "From job_run_history.csv, converted from UTC to local time. A morning is late when P_BUYDESK ends after 03:45:00.",
    "Replay = finish time worked out again from job lengths and release times only. It matches the log to the second on every night.",
    "Model = finish time from the fitted job lengths used for the forecast. The three six-slot trial nights are not modelled."],
    [17, 17, 9, 12, 12, 12, 13, 9, 12, 10, 12, 12])
header(ws, 6, ["Batch date (night)", "Morning read", "Month of morning", "Order lines", "Order file arrived", "P_BUYDESK finished",
               "Minutes after 03:45", "Late?", "Replay finish", "Job starts that differ", "Model finish", "Model error, min"], "C7")
for i, r in enumerate(ft.itertuples(), 7):
    m = bt.model_finish_s.get(r.batch_date)
    put(ws, i, [day(r.batch_date), f"=A{i}+1", f'=TEXT(B{i},"yyyy-mm")', r.order_lines, stamp(r.batch_date, r.file_s), stamp(r.batch_date, r.finish_s),
                f"=(F{i}-B{i}-TIME(3,45,0))*1440", f'=IF(ROUND(G{i}*60,0)>0,1,0)', stamp(r.batch_date, r.replay_finish_s), r.starts_wrong,
                stamp(r.batch_date, m) if m is not None else "trial", f'=IF(ISNUMBER(K{i}),(K{i}-F{i})*1440,"")'],
        [D, D, None, N0, T, T, PM, "0", T, "0", T, PM])
e1 = 6 + len(ft)
ws.conditional_formatting.add(f"A7:H{e1}", FormulaRule(formula=["$H7=1"], fill=LATEF))
row1 = {r.batch_date: i for i, r in enumerate(ft.itertuples(), 7)}

# ================= Causes by night =================
ca = R("causes.csv")
K = ["tempdb", "data", "fleet", "boundary", "file", "retry"]
KN = {"tempdb": "tempdb moved to the slow disk tier", "data": "Data files moved to faster disks", "fleet": "Fleet jobs at priority 10",
      "boundary": "Month boundaries ran out at January 1", "file": "Order file late after server patching", "retry": "Failed jobs and retries"}
ws = C1 = sheet("Causes by night", "Minutes of the P_BUYDESK finish time that belong to each cause", [
    "Each night was replayed with every combination of the six causes left in or taken out (64 replays a night), using that night's own job times.",
    "A cause's share is its average effect across all the combinations (the Shapley value), so the shares add up to the whole delay and do not depend on the order of counting.",
    "'If undone alone' is the other useful question: how much earlier the night would have finished had only that cause been absent. Causes overlap, so this column does not add up.",
    "'Calendar order' adds the causes in the order they happened. The total is the same; the split moves because jobs overlap. Minus = earlier."],
    [26, 12, 13, 13] + [13] * 22)
hd = ["Batch date (night)", "Finished", "Finish with none of the causes", "Delay, min"] + [KN[k] for k in K] + ["Check: shares less delay"] + \
     ["If undone alone: " + KN[k] for k in K] + ["Calendar order: " + KN[k] for k in K]
header(ws, 14, hd, "B15")
ws.row_dimensions[14].height = 80
for i, r in enumerate(ca.to_dict("records"), 15):
    put(ws, i, [day(r["batch_date"]), stamp(r["batch_date"], r["finish_s"]), stamp(r["batch_date"], r["without_causes_s"]), f"=(B{i}-C{i})*1440"]
        + [r[k] for k in K] + [f"=ROUND(SUM(E{i}:J{i})-D{i},1)"] + [r[k + "_undone_alone"] for k in K] + [r[k + "_calendar_order"] for k in K],
        [D, T, T, PM] + [PM] * 19)
ce = 14 + len(ca)
header(ws, 7, ["Average"] + hd[1:])
ws.row_dimensions[7].height = 80
groups = [("January 11 to 18: new storage only", "2026-01-11", "2026-01-18"),
          ("January 19 to 30: fleet jobs added", "2026-01-19", "2026-01-30"),
          ("February 1 to 13: boundaries run out", "2026-02-01", "2026-02-13"),
          ("The ten late nights, February 3 to 13", "2026-02-03", "2026-02-13")]
for g, (nm, lo, hi) in enumerate(groups, 8):
    a, b = [15 + int(x) for x in (ca.index[ca.batch_date >= lo][0], ca.index[ca.batch_date <= hi][-1])]
    vals = [nm] + [f"=AVERAGE({c}{a}:{c}{b})-AVERAGE($A{a}:$A{b})-1" if c in "BC" else f"=AVERAGE({c}{a}:{c}{b})" for c in (CL(k) for k in range(2, 24))]
    put(ws, g, vals, [None, T, T, PM] + [PM] * 19, bold=g == 11, fill=PALE if g == 11 else None)
    ws.cell(g, 1).alignment = Alignment(wrap_text=True)
    ws.row_dimensions[g].height = 32
TENROW = 11
memo += [("Average finish on the ten late mornings", f"='Causes by night'!B{TENROW}", "hh:mm", "Causes by night"),
         ("Average finish on the same mornings with none of the causes", f"='Causes by night'!C{TENROW}", "hh:mm", "Causes by night"),
         ("Delay explained, minutes", f"='Causes by night'!D{TENROW}", N1, "Causes by night")]
for i, k in enumerate(K[:5]):
    memo.append((f"Share: {KN[k]}", f"='Causes by night'!{CL(5 + i)}{TENROW}", PM, "Causes by night"))
memo.append(("Share: storage move as a whole (tempdb plus data files)", f"='Causes by night'!E{TENROW}+'Causes by night'!F{TENROW}", PM, "Causes by night"))
for i, k in enumerate(K[:5]):
    memo.append((f"Undone alone, minutes recovered: {KN[k]}", f"='Causes by night'!{CL(12 + i)}{TENROW}", PM, "Causes by night"))
r10 = 15 + int(ca.index[ca.batch_date == "2026-02-10"][0])
memo += [("Calendar order: tempdb", f"='Causes by night'!R{TENROW}", PM, "Causes by night"), ("Calendar order: fleet jobs", f"='Causes by night'!T{TENROW}", PM, "Causes by night")]
memo.append(("Late order file, morning of February 11 alone", f"='Causes by night'!I{r10}", N1, "Causes by night"))

# ================= Change requests, summary =================
q = R("requests_ten_nights.csv")
cases = list(dict.fromkeys(q.case))
ten = sorted(q.batch_date.unique())
fc, ch = R("forecast.csv"), R("chance_late.csv")
WR = sheet("Requests by night", "Each change request replayed on the ten late nights", [
    "P_BUYDESK finish had only that change been in place, from each night's own job times. Average change is against 'as logged'; minus = earlier.",
    "Estimates, not measurements: 60% off data-file waits is the most the quote claims; 35% and 50% of run time are the QA prototype figures;",
    "eight slots stretches the slow-down measured at six slots in December (sheet 'Slot trial') by 8/6. CR-0422 moves nothing because every source closes at 22:30."],
    [50] + [11] * 10 + [12, 13, 10, 14, 16])
header(WR, 6, ["Case"] + [f"Night of {short(d)}" for d in ten] + ["Average finish", "Average change, min", "Late, of 10", "P_DISPATCH missed (05:00)", "P_INVENTORY change, min"], "B7")
for i, c in enumerate(cases, 7):
    z = q[q.case == c].set_index("batch_date")
    b0 = q[q.case == cases[0]].set_index("batch_date")
    put(WR, i, [c] + [(z.buydesk_s[d] - 5400) / 86400 for d in ten] + [f"=AVERAGE(B{i}:K{i})", f"=(L{i}-L$7)*1440", f"=COUNTIF(B{i}:K{i},\">\"&TIME(3,45,0)+0.000001)",
        int((z.dispatch_s > READY_BY["NP060"]).sum()), (z.inventory_s - b0.inventory_s).mean() / 60], [None] + [T] * 10 + [T, PM, "0", "0", PM])
WR.conditional_formatting.add(f"B7:K{6 + len(cases)}", FormulaRule(formula=["B7>TIME(3,45,0)+0.000001"], fill=LATEF))
rw = {c: i for i, c in enumerate(cases, 7)}
find = lambda s: next(i for c, i in rw.items() if c.startswith(s))

# ================= Forecast by night =================
FC = {"nothing": "Do nothing", "plan": "Plan", "plan plus patch move": "Plan, patching moved"}
piv = fc.pivot(index="batch_date", columns="case", values="NP020")
chp = ch.pivot(index="batch_date", columns="case", values="chance_late")
base = fc[fc.case == "plan"].set_index("batch_date")
noth = fc[fc.case == "nothing"].set_index("batch_date")
WF = sheet("Forecast by night", "P_BUYDESK forecast, every night from February 15 to June 29, 2026", [
    "ESTIMATES. Planning's weekly order lines, split across the week as in the last six weeks; job lengths fitted on the logged nights; then the scheduler rules are replayed.",
    "'Chance late' replays each night 1,000 times with the scatter seen in the logs (job times, volumes within planning's record, file arrival, failed jobs). Late = central forecast after 03:45.",
    "Plan: priority change from Fri Feb 20, month boundaries from Sun Feb 22, A_PRICE_WATERFALL from Wed Mar 4, tempdb from Sun Mar 8. 'Patching moved' starts with April 14."],
    [17, 17, 10, 11, 9, 11, 8, 9, 11, 8, 9, 11, 8, 9, 12, 12, 12, 12])
header(WF, 6, ["Batch date (night)", "Morning read", "Month of morning", "Order lines (forecast)", "Patch night?", "Do nothing: finish", "Late?", "Chance late",
               "Plan: finish", "Late?", "Chance late", "Plan, patching moved: finish", "Late?", "Chance late", "Plan: P_DISPATCH (05:00)", "Plan: P_INVENTORY (05:30)", "Plan: P_SALES (06:00)", "Plan: P_FINANCE (06:30)"], "C7")
for i, d in enumerate(piv.index, 7):
    v = [day(d), f"=A{i}+1", f'=TEXT(B{i},"yyyy-mm")', round(base.order_lines[d]), "yes" if base.patch_night[d] else ""]
    for c in FC:
        col = CL(len(v) + 1)
        v += [stamp(d, piv[c][d]), f"=IF({col}{i}>B{i}+TIME(3,45,0)+0.000001,1,0)", chp[c][d]]
    v += [stamp(d, base[x][d]) for x in ("NP060", "NP050", "NP030", "NP040")]
    put(WF, i, v, [D, D, None, N0, None] + [T, "0", "0%"] * 3 + [T] * 4)
fe = 6 + len(piv)
for a, b in (("F", "G"), ("I", "J"), ("L", "M")):
    WF.conditional_formatting.add(f"{a}7:{b}{fe}", FormulaRule(formula=[f"${b}7=1"], fill=LATEF))
rowf = {d: i for i, d in enumerate(piv.index, 7)}

# ================= Forecast by month =================
WM = sheet("Forecast by month", "The 95% commitment, month by month", [
    "Month = calendar month of the morning. Logged mornings (to February 14) come from 'Finish by night', the rest from 'Forecast by night'.",
    "With 24 or 26 mornings in a month, one miss keeps the commitment (95.8% or 96.2%) and two break it."],
    [24, 12, 12] + [12] * 12)
header(WM, 5, ["Month", "Mornings", "Already logged late"] + [f"{n}: {x}" for n in FC.values() for x in ("late", "on time", "commitment met?", "expected misses*")])
WM.row_dimensions[5].height = 78
cm = R("chance_by_month.csv").set_index(["case", "month"])
for i, (m, nm) in enumerate([("2025-11", "November 2025"), ("2025-12", "December 2025"), ("2026-01", "January 2026"), ("2026-02", "February 2026"),
                             ("2026-03", "March 2026"), ("2026-04", "April 2026"), ("2026-05", "May 2026"), ("2026-06", "June 2026")], 6):
    v = [nm, f"=COUNTIF('Finish by night'!C$7:C${e1},\"{m}\")+COUNTIF('Forecast by night'!C$7:C${fe},\"{m}\")",
         f"=SUMIF('Finish by night'!C$7:C${e1},\"{m}\",'Finish by night'!H$7:H${e1})"]
    for j, c in enumerate(FC):
        late = "GJM"[j]
        o = len(v) + 1
        v += [f"=C{i}+SUMIF('Forecast by night'!C$7:C${fe},\"{m}\",'Forecast by night'!{late}$7:{late}${fe})", f"=1-{CL(o)}{i}/B{i}",
              f'=IF({CL(o + 1)}{i}>=0.95,"yes","no")', (cm.expected_misses[c, m] + (10 if m == "2026-02" else 0)) if m >= "2026-02" else ""]
    put(WM, i, v, [None, "0", "0"] + ["0", "0.0%", None, N1] * 3)
put(WM, 14, ["February to June", "=SUM(B9:B13)", "=SUM(C9:C13)"] + [x for c in "DHL" for x in (f"=SUM({c}9:{c}13)", f"=1-{c}14/B14", "", f"=SUM({CL(openpyxl.utils.column_index_from_string(c) + 3)}9:{CL(openpyxl.utils.column_index_from_string(c) + 3)}13)")],
    [None, "0", "0"] + ["0", "0.0%", None, N1] * 3, bold=True, fill=PALE)
WM["A15"] = "* Average number of misses over the 1,000 noisy replays (February includes the ten already logged). It shows how far chance alone moves the count; the memo quotes the central forecast."
WM["A15"].font = Font(name="Calibri", italic=True, color="44525C")
WM["A16"] = "November starts with the morning of November 3, the first in the log."
WM["A16"].font = Font(name="Calibri", italic=True, color="44525C")
put(WM, 18, ["Late mornings by name"], bold=True)
fm = fc.assign(m=pd.to_datetime(fc.morning))
for i, (c, n) in enumerate(FC.items(), 19):
    z = fm[(fm.case == c) & fm.late].m
    s = ", ".join(z.map(short)) if len(z) < 40 else "every morning from February 16 to June 30 (116 of 116)"
    WM.cell(i, 1, n)
    WM.cell(i, 2, s)
WM.cell(22, 1, "Logged, February")
WM.cell(22, 2, ", ".join((pd.to_datetime(ft.batch_date[(ft.batch_date >= "2026-02-01") & (ft.finish_s > READY_BY["NP020"])]) + pd.Timedelta(days=1)).map(short)))
for i, (m, nm) in enumerate([("9", "February"), ("10", "March"), ("11", "April"), ("12", "May"), ("13", "June")]):
    memo += [(f"{nm}: mornings / late doing nothing", f"='Forecast by month'!B{m}&\" / \"&'Forecast by month'!D{m}", None, "Forecast by month"),
             (f"{nm}: late with the plan", f"='Forecast by month'!H{m}", "0", "Forecast by month"),
             (f"{nm}: late with the plan and patching moved", f"='Forecast by month'!L{m}", "0", "Forecast by month")]
memo += [("November 2025 late / mornings", "='Forecast by month'!C6&\" / \"&'Forecast by month'!B6", None, "Forecast by month"),
         ("December 2025 late / mornings", "='Forecast by month'!C7&\" / \"&'Forecast by month'!B7", None, "Forecast by month")]
put(WM, 24, ["Average finish, forecast", "Do nothing", "Plan", "Plan, patching moved"], bold=True, fill=PALE)
for i, (m, nm) in enumerate([("2026-02", "February (from 16th)"), ("2026-03", "March"), ("2026-04", "April"), ("2026-05", "May"), ("2026-06", "June")], 25):
    put(WM, i, [nm] + [f"=AVERAGEIF('Forecast by night'!C$7:C${fe},\"{m}\",'Forecast by night'!{c}$7:{c}${fe})-AVERAGEIF('Forecast by night'!C$7:C${fe},\"{m}\",'Forecast by night'!B$7:B${fe})" for c in "FIL"], [None, T, T, T])
    for c, n in (("B", "doing nothing"), ("C", "plan")):
        if m != "2026-06":
            memo.append((f"Average finish, {nm}, {n}", f"='Forecast by month'!{c}{i}", "hh:mm", "Forecast by month"))
memo += [("Average finish in June, doing nothing", f"=AVERAGEIF('Forecast by night'!C7:C{fe},\"2026-06\",'Forecast by night'!F7:F{fe})-AVERAGEIF('Forecast by night'!C7:C{fe},\"2026-06\",'Forecast by night'!B7:B{fe})", "hh:mm", "Forecast by night"),
         ("Average finish in June, plan", f"=AVERAGEIF('Forecast by night'!C7:C{fe},\"2026-06\",'Forecast by night'!I7:I{fe})-AVERAGEIF('Forecast by night'!C7:C{fe},\"2026-06\",'Forecast by night'!B7:B{fe})", "hh:mm", "Forecast by night"),
         ("Plan: finish on the morning of February 21", f"='Forecast by night'!I{rowf['2026-02-20']}", "hh:mm", "Forecast by night"),
         ("Plan: chance late, February 21", f"='Forecast by night'!K{rowf['2026-02-20']}", "0%", "Forecast by night"),
         ("Plan: finish on the morning of March 11", f"='Forecast by night'!I{rowf['2026-03-10']}", "hh:mm", "Forecast by night"),
         ("Plan: chance late, March 11", f"='Forecast by night'!K{rowf['2026-03-10']}", "0%", "Forecast by night"),
         ("Plan: latest P_DISPATCH to June 30", f"=SUMPRODUCT(MAX('Forecast by night'!O7:O{fe}-'Forecast by night'!B7:B{fe}))", "hh:mm", "Forecast by night")]

# ================= Plan tests =================
p4 = R("forecast_plus4pct.csv")
PT = sheet("Plan tests", "What each piece of the plan is worth, and what breaks it", [
    "ESTIMATES. Same forecast as before, with one piece taken out of or added to the plan. Mornings from February 16 to June 30, patching not moved.",
    "June column: average finish of the 26 June mornings. 'Against plan' is what that piece is worth in June, in minutes (plus = later than the plan)."],
    [58, 10, 10, 10, 10, 10, 10, 13, 13, 13, 70, 15, 15])
header(PT, 5, ["Case", "Feb (from 16th)", "March", "April", "May", "June", "Total late", "June average finish", "Against plan, min", "June latest finish", "Late mornings", "June, expected misses with chance included", "June, chance of meeting 95%"], "B6")
NM = {"nothing": "Do nothing", "plan": "Plan", "plan plus patch move": "Plan, and patching moved from April", "plan without 0418": "Plan without CR-0418 (month boundaries)",
      "plan without 0421": "Plan without CR-0421 (priorities)", "plan without 0423": "Plan without CR-0423 (A_PRICE_WATERFALL)", "plan without 0415": "Plan without CR-0415 (tempdb)",
      "plan plus flash": "Plan plus CR-0412 all-flash from April 12", "plan plus 0419": "Plan plus CR-0419 snapshot rewrite from April 22",
      "plan plus 0416": "Plan plus CR-0416 eight slots from February 20", "flash only": "CR-0412 all-flash from April 12 and nothing else",
      "undo January": "Undo the January changes only (tempdb, boundaries, fleet jobs)"}
row = 6
prow = {}
for c, n in NM.items():
    z = fm[fm.case == c]
    g = z.groupby("month")
    j = z[z.month == "2026-06"].NP020
    w = ", ".join(z[z.late].m.map(short)) if z.late.sum() < 30 else f"{int(z.late.sum())} mornings"
    put(PT, row, [n] + [int(g.get_group(m).late.sum()) for m in ("2026-02", "2026-03", "2026-04", "2026-05", "2026-06")] + [f"=SUM(B{row}:F{row})", (j.mean() - 5400) / 86400, f"=(H{row}-H$7)*1440", (j.max() - 5400) / 86400, w]
        + ([cm.expected_misses[c, "2026-06"], cm.chance_month_meets_95pct[c, "2026-06"]] if (c, "2026-06") in cm.index else ["", ""]),
        [None] + ["0"] * 6 + ["hh:mm", PM, "hh:mm", None, N1, "0%"])
    PT.cell(row, 11).alignment = Alignment(wrap_text=True, vertical="top", indent=1)
    for k in range(1, 14):
        if k != 11:
            PT.cell(row, k).alignment = Alignment(vertical="top")
    prow[c] = row
    row += 1
put(PT, row + 1, ["Order lines 4% above planning's figure every week"], bold=True)
row += 2
for c in p4.case.unique():
    z = p4[p4.case == c].assign(m=lambda x: pd.to_datetime(x.morning))
    mo = z.m.dt.month
    j = z[mo == 6].finish_s
    put(PT, row, [NM[c]] + [int(z.late[mo == k].sum()) for k in (2, 3, 4, 5, 6)] + [f"=SUM(B{row}:F{row})", (j.mean() - 5400) / 86400, "", (j.max() - 5400) / 86400, ", ".join(z[z.late].m.map(short))],
        [None] + ["0"] * 6 + ["hh:mm", PM, "hh:mm"])
    PT.cell(row, 11).alignment = Alignment(wrap_text=True, vertical="top", indent=1)
    for k in range(1, 14):
        if k != 11:
            PT.cell(row, k).alignment = Alignment(vertical="top")
    prow["4% " + c] = row
    row += 1

memo += [("Undoing January only: late mornings in June", f"='Plan tests'!F{prow['undo January']}", "0", "Plan tests"),
         ("June order lines per night against February 1 to 13", f"=AVERAGEIF('Forecast by night'!C7:C{fe},\"2026-06\",'Forecast by night'!D7:D{fe})/AVERAGE('Finish by night'!D{row1['2026-02-01']}:D{row1['2026-02-13']})-1", "0%", "Forecast by night"),
         ("CR-0412: late mornings left, of ten", f"='Requests by night'!N{find('CR-0412')}", "0", "Requests by night"),
         ("CR-0421 as written: P_DISPATCH missed, of ten", f"='Requests by night'!O{find('CR-0421 as written')}", "0", "Requests by night"),
         ("June without CR-0423: expected misses, chance included", f"='Plan tests'!L{prow['plan without 0423']}", N1, "Plan tests"),
         ("June without CR-0423: chance of meeting 95%", f"='Plan tests'!M{prow['plan without 0423']}", "0%", "Plan tests"),
         ("June with the plan: chance of meeting 95%", f"='Plan tests'!M{prow['plan']}", "0%", "Plan tests")]

# ================= Change requests =================
WC = sheet("Change requests", "The eight requests: decision, date and worth to P_BUYDESK", [
    "'Ten late nights' = average change had only this been in place (sheet 'Requests by night'). 'June, with the plan' = what it adds to or takes from the plan's average June finish (sheet 'Plan tests').",
    "Minus = earlier. All are estimates except the CR-0416 six-slot figure in 'Slot trial', which is measured."],
    [10, 30, 12, 24, 34, 14, 14, 78])
header(WC, 5, ["Request", "Change", "Decision", "Date", "Requester's claim", "Ten late nights, min", "June, with the plan, min", "Reason"])
dec = [
    ("CR-0421", "Hold the fleet jobs until P_BUYDESK has finished", "Change", "Friday February 20", "Buy Desk goes first", f"='Requests by night'!M{find('CR-0421 as changed')}", f"=-'Plan tests'!I{prow['plan without 0421']}",
     "As written P_DISPATCH would have missed 05:00 on all ten mornings. Instead set the 25 jobs P_BUYDESK depends on (P_BUYDESK included; sheet 'Job model') to priority 5. Fleet stays at 10, all else at 50."),
    ("CR-0418", "Month boundaries to December 2027", "Approve", "Sunday February 22", "None for the batch", f"='Requests by night'!M{find('CR-0418')}", f"=-'Plan tests'!I{prow['plan without 0418']}",
     "The cause that grows every night. Only the February 22 window is long enough; by March 8 the rebuild needs 5 h 04 min against 4 h 30 min (clocks change at 02:00)."),
    ("CR-0423", "A_PRICE_WATERFALL, changed lines only", "Approve", "Wednesday March 4; March 11 in reserve", "Halves one job. Nice to have", f"='Requests by night'!M{find('CR-0423')}", f"=-'Plan tests'!I{prow['plan without 0423']}",
     "Worth little until the other three are in, then it is the job P_BUYDESK waits for. 34 of the 40 developer hours before the freeze. Condition: repeat the QA timing on February data first."),
    ("CR-0415", "tempdb back to the local NVMe drives", "Approve", "Sunday March 8", "Not measured", f"='Requests by night'!M{find('CR-0415')}", f"=-'Plan tests'!I{prow['plan without 0415']}",
     "45 minutes in the window that the rebuild cannot use. Needs a written exception to the no-local-disk standard: tempdb is rebuilt empty at each restart, so it holds nothing to replicate."),
    ("CR-0412", "All-flash tier, $186,400", "Decline", "Let the quote lapse on February 27", "35 to 45 min off the batch", f"='Requests by night'!M{find('CR-0412')}", f"='Plan tests'!I{prow['plan plus flash']}",
     "Does not include DWTMP01, the one slow volume. Cannot be in before April 12 (five weeks, then the freeze). Figures assume the full 60% the quote will not guarantee."),
    ("CR-0416", "Worker slots 4 to 8", "Decline", "", "Up to half of an hour's queueing", f"='Requests by night'!M{find('CR-0416 at 8')}", f"='Plan tests'!I{prow['plan plus 0416']}",
     "The December trial of six slots slowed every job by more than a third and P_BUYDESK finished 84 minutes later than expected. The server has 12 cores."),
    ("CR-0419", "A_INV_SNAPSHOT, changes only", "Decline", "", "About 80 min out of the batch", f"='Requests by night'!M{find('CR-0419')}", f"='Plan tests'!I{prow['plan plus 0419']}",
     "P_BUYDESK does not wait for this job. 56 hours does not fit the 40 available before the freeze. P_INVENTORY already meets 05:30 every morning to June 30."),
    ("CR-0422", "Start the batch at 21:45", "Decline", "", "45 minutes", f"='Requests by night'!M{find('CR-0422')}", 0,
     "Every source closes its day at 22:30 and the order file lands around 22:40. There is nothing to load at 21:45."),
]
for i, v in enumerate(dec, 6):
    put(WC, i, v, [None] * 5 + [PM, PM])
    for c in (2, 4, 5, 8):
        WC.cell(i, c).alignment = Alignment(wrap_text=True, vertical="top", indent=1)
    for c in (1, 3, 6, 7):
        WC.cell(i, c).alignment = Alignment(vertical="top")
    WC.row_dimensions[i].height = 48
put(WC, 15, ["Added", "Move the monthly restart of OMSAPP01/02 and ERPWEB01 clear of the batch", "Raise as new", "In place for April 14", "", f"=-'Causes by night'!P{TENROW}", "", "Four patch Tuesdays out of four brought the order file about 1 h 50 min late. Not one of the eight requests; it needs its own."], [None] * 5 + [PM])
for c in (2, 4, 8):
    WC.cell(15, c).alignment = Alignment(wrap_text=True, vertical="top", indent=1)
for c in (1, 3, 6):
    WC.cell(15, c).alignment = Alignment(vertical="top")
WC.row_dimensions[15].height = 48
for i, d in enumerate(dec, 6):
    memo += [(f"{d[0]}: minutes on the ten late nights", f"='Change requests'!F{i}", PM, "Change requests"),
             (f"{d[0]}: minutes in June with the plan", f"='Change requests'!G{i}", PM, "Change requests")]

# ================= Storage proof =================
w = R("wait_per_gb.csv")
WS = sheet("Storage proof", "The same jobs, the same data, before and after the move of January 10", [
    "From perf_by_job_night.csv. Averages per night; six-slot trial nights left out. Before = Nov 2 to Jan 9, after = Jan 11 to Feb 13.",
    "Waiting per GB is the fair test: it does not move with volume or with how much a job asks for. tempdb got 16 times slower; data files got 40% faster."],
    [22] + [12] * 12)
header(WS, 5, ["Job", "tempdb GB, before", "tempdb GB, after", "tempdb wait s, before", "tempdb wait s, after", "s per GB, before", "s per GB, after",
               "Data GB, before", "Data GB, after", "Data wait s, before", "Data wait s, after", "s per GB, before", "s per GB, after"], "B6")
row = 6
for r in w.to_dict("records"):
    tmp, dat = r["temp_gb_after"] > 0.05, r["read_gb_after"] > 0
    has = r["nights_before"] == r["nights_before"]
    v = [r["job_name"]] + ([r["temp_gb_before"] if has else "", r["temp_gb_after"], r["temp_wait_s_before"] if has else "", r["temp_wait_s_after"], f"=IFERROR(D{row}/B{row},\"\")", f"=E{row}/C{row}"] if tmp else [""] * 6)
    v += [r["read_gb_before"] if has else "", r["read_gb_after"], r["read_wait_s_before"] if has else "", r["read_wait_s_after"], f"=IFERROR(J{row}/H{row},\"\")", f"=K{row}/I{row}"]
    put(WS, row, v, [None, N1, N1, N0, N0, "0.00", "0.00", N1, N1, N0, N0, "0.00", "0.00"])
    if r["job_name"] == "M_DEMAND_SIGNAL":
        memo += [("M_DEMAND_SIGNAL: minutes waiting on tempdb, before", f"='Storage proof'!D{row}/60", N1, "Storage proof"),
                 ("M_DEMAND_SIGNAL: minutes waiting on tempdb, after", f"='Storage proof'!E{row}/60", N1, "Storage proof"),
                 ("M_DEMAND_SIGNAL: GB written to tempdb, before", f"='Storage proof'!B{row}", "0", "Storage proof"),
                 ("M_DEMAND_SIGNAL: GB written to tempdb, after", f"='Storage proof'!C{row}", "0", "Storage proof")]
    row += 1
rt = R("rates.csv").set_index(["kind", "era"]).wait_s_per_gb
put(WS, row, ["All jobs, total wait / total GB", "", "", "", "", rt["temp", "old"], rt["temp", "new"], "", "", "", "", rt["read", "old"], rt["read", "new"]], [None] * 5 + ["0.00"] * 8, bold=True, fill=PALE)
memo += [("Wait per GB, tempdb: times slower", f"='Storage proof'!G{row}/'Storage proof'!F{row}", N1, "Storage proof"),
         ("Wait per GB, data files: change", f"='Storage proof'!M{row}/'Storage proof'!L{row}-1", "0%", "Storage proof")]
row += 3
WS.cell(row - 1, 1, "File statistics by week, ms per operation (file_io_weekly.csv; files weighted by number of operations). The storage review's chart has the data files only.").font = Font(name="Calibri", bold=True)
io = R("file_io.csv")
cols = ["data files read_ms", "data files write_ms", "tempdb read_ms", "tempdb write_ms", "log read_ms", "log write_ms"]
header(WS, row, ["Week starting", "Data files, read", "Data files, write", "tempdb, read", "tempdb, write", "Log, read", "Log, write"])
i0 = row + 1
for r in io.to_dict("records"):
    row += 1
    put(WS, row, [day(r["week_starting"])] + [r[c] for c in cols], ["mmm d, yyyy"] + ["0.0"] * 6)
cut = i0 + int((io.week_starting < "2026-01-12").sum())
row += 1
put(WS, row, ["Average before"] + [f"=AVERAGE({c}{i0}:{c}{cut - 1})" for c in "BCDEFG"], [None] + ["0.0"] * 6, bold=True, fill=PALE)
put(WS, row + 1, ["Average after"] + [f"=AVERAGE({c}{cut}:{c}{row - 1})" for c in "BCDEFG"], [None] + ["0.0"] * 6, bold=True, fill=PALE)
memo += [("tempdb average read, ms: before", f"='Storage proof'!D{row}", "0.0", "Storage proof"), ("tempdb average read, ms: after", f"='Storage proof'!D{row + 1}", "0.0", "Storage proof"),
         ("tempdb average write, ms: before", f"='Storage proof'!E{row}", "0.0", "Storage proof"), ("tempdb average write, ms: after", f"='Storage proof'!E{row + 1}", "0.0", "Storage proof")]

# ================= Boundary proof =================
om = R("open_month.csv")
WB_ = sheet("Boundary proof", "What the open-month jobs read each night", [
    "A_ITEM_DAY and A_FILL_RATE read the whole partition that holds the batch date. The last boundary is January 1, 2026, so from February 1 that partition holds January as well.",
    "The row count should drop on the first night of each month. It does on December 1 and January 1. It does not on February 1."],
    [17, 11, 13, 15, 13, 13, 13, 11, 11, 13, 11, 11])
header(WB_, 5, ["Batch date (night)", "Order lines", "Lines, month to date", "Lines in the open partition", "Partition over month", "A_ITEM_DAY rows", "Rows the month alone needs", "A_ITEM_DAY GB read",
                "A_ITEM_DAY minutes", "A_FILL_RATE rows", "A_FILL_RATE GB read", "A_FILL_RATE minutes"], "B6")
for i, r in enumerate(om.itertuples(), 6):
    put(WB_, i, [day(r.batch_date), r.order_lines, r.lines_month_to_date, r.lines_in_open_partition, f"=D{i}/C{i}", r.item_day_rows, f"=ROUND(F{i}*C{i}/D{i},0)", r.item_day_gb, r.item_day_s / 60, r.fill_rate_rows, r.fill_rate_gb, r.fill_rate_s / 60],
        [D, N0, N0, N0, "0.0", N0, N0, N1, N1, N0, N1, N1])
oe = 5 + len(om)
WB_.conditional_formatting.add(f"A6:L{oe}", FormulaRule(formula=["$E6>1"], fill=LATEF))
row = oe + 3
WB_.cell(row - 1, 1, "Rows in the last partition (partition_inventory.csv) against 20 events and 12 scans per order line loaded since January 1").font = Font(name="Calibri", bold=True)
header(WB_, row, ["Table", "Last boundary", "Rows in last partition", "Expected, January", "Expected, Feb 1 to 13", "Difference"])
for r in R("partition_check.csv").itertuples():
    row += 1
    put(WB_, row, [r.table, r.last_boundary, r.rows_in_last_partition, r.rows_expected_jan, r.rows_expected_feb, f"=C{row}-D{row}-E{row}"], [None, None] + [N0] * 4)
    memo.append((f"{r.table}: rows in last partition less rows loaded since January 1", f"='Boundary proof'!F{row}", "0", "Boundary proof"))
memo += [("A_ITEM_DAY rows on the night of February 13", f"='Boundary proof'!F{oe}", N0, "Boundary proof"), ("Rows February alone needs", f"='Boundary proof'!G{oe}", N0, "Boundary proof"),
         ("A_ITEM_DAY minutes, night of February 13", f"='Boundary proof'!I{oe}", N0, "Boundary proof")]

# ================= Path ledger =================
pl = R("path_ledger.csv")
PATH = ["NX010", "NF010", "NA010", "NM010", "NM020", "NP010", "NP020"]
WP = sheet("Buy Desk path", "From order file to Buy Desk, minute by minute, straight from the log", [
    "No model. For each night: when the order file arrived, then for each job on the order path how long it waited to start and how long it ran. The pieces add up to the finish time.",
    "Waits are for a free slot or for another job that must finish first. Runs include any failed first attempt."],
    [17, 12] + [11] * 17)
header(WP, 5, ["Batch date (night)", "Order file arrived"] + [f"{k} {S.name[j]}" for j in PATH for k in ("Wait before", "Run")] + ["Finish, added up", "Finish, logged", "tempdb wait on path", "Data wait on path"], "C6")
WP.row_dimensions[5].height = 64
for i, r in enumerate(pl.to_dict("records"), 6):
    put(WP, i, [day(r["batch_date"]), stamp(r["batch_date"], r["file_s"])] + [r[f"{k}_{j}"] / 60 for j in PATH for k in ("wait_before", "run")] + [f"=B{i}+SUM(C{i}:P{i})/1440", f"='Finish by night'!F{row1[r['batch_date']]}", r["tempdb_wait_on_path"] / 60, r["read_wait_on_path"] / 60],
        [D, T] + [N1] * 14 + [T, T, N1, N1])

# ================= Slot trial, windows, model =================
tr = R("slot_trial.csv")
WT = sheet("Slot trial", "The six-slot trial of December 15 to 17 (CHG-25-1236)", [
    "Finish is measured. 'Expected on four slots' is the model's finish for that night's order lines and file arrival. Factors compare job times with the same jobs on four slots.",
    "Processor time rose because jobs shared 12 cores. 6 slots / 1.37 = 4.4 jobs' worth of work, so the server was already full at four. The eight-slot estimate stretches this by 8/6."], [22, 16, 18, 14, 16, 16])
header(WT, 5, ["Batch date (night)", "Finished, six slots", "Expected on four slots", "Minutes later", "Processor time, times", "Data read wait, times"])
for i, r in enumerate(tr.itertuples(), 6):
    put(WT, i, [day(r.batch_date), stamp(r.batch_date, r.finish_6_slots_s), stamp(r.batch_date, r.expected_4_slots_s), f"=(B{i}-C{i})*1440", r.cpu_factor, r.read_factor], [D, T, T, N1, "0.00", "0.00"])
put(WT, 9, ["Average", "", "", "=AVERAGE(D6:D8)", "=AVERAGE(E6:E8)", "=AVERAGE(F6:F8)"], [None, None, None, N1, "0.00", "0.00"], bold=True, fill=PALE)
memo.append(("Six-slot trial: minutes later than expected", "='Slot trial'!D9", N0, "Slot trial"))

wi = R("windows.csv")
WW = sheet("Windows", "Which Sunday window can hold the CR-0418 rebuild", [
    "QA rebuild: 205 minutes at the February 13 row counts, growing in line with rows. Rows since January 1 = order lines x 32 (20 events + 12 scans). Forecast lines after February 13. ESTIMATE.",
    "Usable time runs from 00:00 to 05:30 by the clock. On March 8 the clocks go from 02:00 to 03:00, so that window is an hour shorter than it looks."], [18, 18, 18, 18, 16, 14, 12])
header(WW, 5, ["Window (Sunday)", "Order lines since Jan 1", "Rows to rebuild", "Rebuild, minutes", "Usable, minutes", "Spare, minutes", "Fits?"])
for i, r in enumerate(wi.itertuples(), 6):
    put(WW, i, [day(r.window), r.order_lines_since_1_jan, f"=B{i}*32", f"=205*B{i}/4683332", r.usable_min, f"=E{i}-D{i}", f'=IF(F{i}>=0,"yes","no")'], ["mmm d, yyyy", N0, N0, N0, N0, "+0;-0", None])
memo += [("Rebuild on February 22, hours:minutes", "=ROUND(Windows!D6,0)/1440", "h:mm", "Windows"), ("Rebuild on March 8, hours:minutes", "=ROUND(Windows!D7,0)/1440", "h:mm", "Windows"), ("Usable on March 8, hours:minutes", "=Windows!E7/1440", "h:mm", "Windows")]


memo.append(("A_ITEM_DAY expected minutes, night of February 22, boundaries in place", R("next_check.csv").item_day_min[0], N0, "03_forecast.py"))
jm, sp = R("job_model.csv"), R("weekday_split.csv")
WJ = sheet("Job model", "Job lengths and weekday split used in the forecast", [
    "Processor seconds = a x (order lines / 125,000)^b, or a + b x rows for the two open-month jobs. Waits = GB x seconds per GB ('Storage proof'). Other time = a fixed share of the rest.",
    "Jobs marked yes are the ones P_BUYDESK depends on. These are the 25 that move to priority 5 under CR-0421 as changed."], [11, 24, 12, 12, 11, 13, 13, 15, 15, 12, 12])
header(WJ, 5, ["Job", "Name", "P_BUYDESK depends on it?", "Priority now", "Priority in the plan", "a", "b", "Data GB per line (or row)", "tempdb GB per line", "Other share", "Scatter (sd)"], "C6")
for i, r in enumerate(jm.itertuples(), 6):
    put(WJ, i, [r.job_id, r.job_name, "yes" if r.on_buydesk_path else "", S.prio[r.job_id], 5 if r.on_buydesk_path else S.prio[r.job_id], r.cpu_a, r.cpu_b, r.read_gb_per_unit, r.tempdb_gb_per_line, r.other_share, r.cpu_residual_sd],
        [None, None, None, "0", "0", "0.0", "0.00000", "0.0000000", "0.0000000", "0.000", "0.000"])
row = 8 + len(jm)
header(WJ, row, ["Night", "Share of the week's lines"])
for r in sp.itertuples():
    row += 1
    put(WJ, row, [r.night, r.share], [None, "0.0%"])
memo += [("Nights replayed / job starts that differ from the log", f"=COUNT('Finish by night'!A7:A{e1})&\" / \"&SUM('Finish by night'!J7:J{e1})", None, "Finish by night"),
         ("Job starts replayed", int(ft.jobs.sum()), N0, "01_validate.py"),
         ("Back-test: average miss of the model since January 19, minutes", f"=SUMPRODUCT(ABS('Finish by night'!L{row1['2026-01-19']}:L{e1}))/{len(ft[ft.batch_date >= '2026-01-19'])}", N1, "Finish by night")]

# ================= Memo figures and Read me =================
MF = sheet("Memo figures", "Every figure in the memo and where it comes from", ["Each value is a live link to the sheet named. Minutes: plus = later, minus = earlier."], [70, 20, 24])
header(MF, 4, ["Figure", "Value", "Sheet"], "A5")
for i, (a, f, fmt, s) in enumerate(memo, 5):
    put(MF, i, [a, f, s], [None, fmt])
    MF.cell(i, 2).alignment = Alignment(horizontal="right")

RM = sheet("Read me", "P_BUYDESK late finishes: night-by-night figures", [], [26, 118])
lines = [("Purpose", "Supports the memo of February 18, 2026 to Margaret Fields. Built by the scripts in the scripts folder from the files supplied; nothing was typed in by hand except decisions, dates and reasons."),
         ("", ""), ("Sheet", "What it holds"),
         ("Memo figures", "Each number in the memo, linked to its source sheet"), ("Change requests", "Decision, date, claim and estimated worth of the eight requests"),
         ("Finish by night", "90 logged nights: order file, finish, late or not, replay and model check"), ("Causes by night", "30 nights since the storage move, delay split by cause"),
         ("Buy Desk path", "Order path job by job from the log, no model"), ("Storage proof", "Waits per GB before and after, and weekly file statistics"),
         ("Boundary proof", "Rows read by the open-month jobs each night, and the partition count"), ("Slot trial", "December trial of six slots"),
         ("Requests by night", "Each request replayed on the ten late nights"), ("Forecast by month", "The 95% commitment each month, three cases"),
         ("Forecast by night", "116 nights, February 15 to June 29, three cases"), ("Plan tests", "The plan with one piece removed or added, and volumes 4% higher"),
         ("Windows", "Rebuild time against each maintenance window"), ("Job model", "Job lengths, priorities and weekday split behind the forecast"),
         ("", ""), ("Measured and estimated", "Finish times, waits, rows, the six-slot trial and the replay check are measured. Causes are worked out from measured job times. Forecasts, request savings and window lengths are estimates."),
         ("Dates", "Batch date = the evening the run starts. The commitment is counted by the morning it is read, one day later. The log ends with the night of February 13, so the mornings of February 16 to 18 are forecasts here."),
         ("Assumption: volumes", "Planning's weekly order lines of February 12, split Sunday to Friday as in the six weeks from January 4. Scans and line events follow at 12 and 20 per order line, exact in the log."),
         ("Assumption: rewrites", "QA prototype ratios (35% and 50% of run time) hold on current data. Not checked here; CR-0423 should be re-timed on February data before release."),
         ("Assumption: tempdb", "Back on the local drives, tempdb waits return to the seconds per GB logged before January 10."),
         ("Assumption: patch nights", "The order file keeps arriving at about 00:32 on the second Tuesday of each month, as on all four so far."),
         ("Assumption: releases", "A Wednesday release or Friday setting is in force for that night's batch; a Sunday window change for Sunday night's.")]
for i, (a, b) in enumerate(lines, 3):
    RM.cell(i, 1, a).font = Font(name="Calibri", bold=True)
    RM.cell(i, 2, b).alignment = Alignment(wrap_text=True, vertical="top")
    RM.cell(i, 1).alignment = Alignment(vertical="top", wrap_text=True)
    if a == "Sheet":
        for c in (1, 2):
            RM.cell(i, c).font, RM.cell(i, c).fill = HEAD, FILL

order = [x[0] for x in lines if x[0] in wb.sheetnames]
wb._sheets = [wb["Read me"]] + [wb[n] for n in order]
wb.properties.creator = ""
wb.save(dest)
print("wrote", dest)
