# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## code/build\_workbook.py

[Open the file](output/code/build_workbook.py) · Python code, 53 KB

```
"""Writes the Excel model from the plan files, results.json, scenarios.json and sample.pkl. python build_workbook.py <inputs> <work folder> <xlsx>"""
import sys, json, pickle, numpy as np, pandas as pd, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from openpyxl.chart import LineChart, Reference
import liquidity as lq, price_model as pm

INP, WK, XL = sys.argv[1:4]
res = json.load(open(WK + "/results.json")); scn = json.load(open(WK + "/scenarios.json")); g, M = pickle.load(open(WK + "/sample.pkl", "rb"))
smile = pd.read_csv(WK + "/smile_fit.csv")
tab, k = lq.load_plan(INP); nW = len(k); wk = [x.to_pydatetime() for x in pd.DatetimeIndex(k.wk)]; N = len(M["w"])
st_ = res["structures"]; sens = res["sens"]; det = res["detail"]; nc, prem, K0 = res["calls"]["contracts"], res["calls"]["premium"], res["calls"]["strike"]

wb = openpyxl.Workbook()
F0 = "Calibri"; NAVY, BLUE, GREY = "1F3864", "0000FF", "595959"
thin = Side(style="thin", color="BFBFBF")
fills = dict(head=PatternFill("solid", fgColor=NAVY), inp=PatternFill("solid", fgColor="FFF2CC"), sub=PatternFill("solid", fgColor="D9E2F3"), key=PatternFill("solid", fgColor="E2EFDA"))


def sheet(name, title, note=None, color=None):
    ws = wb.create_sheet(name); ws.sheet_view.showGridLines = False
    ws["A1"] = title; ws["A1"].font = Font(name=F0, size=14, bold=True, color=NAVY)
    if note: ws["A2"] = note; ws["A2"].font = Font(name=F0, size=10, italic=True, color=GREY)
    if color: ws.sheet_properties.tabColor = color
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    return ws


def put(ws, a, v, fmt=None, b=False, inp=False, wrap=False, col=None, al=None, fill=None):
    c = ws[a]; c.value = v
    c.font = Font(name=F0, size=11, bold=b, color=BLUE if inp else (col or "000000"))
    if fmt: c.number_format = fmt
    if inp: c.fill = fills["inp"]
    if fill: c.fill = fills[fill]
    if wrap or al: c.alignment = Alignment(wrap_text=wrap, vertical="top" if wrap else None, horizontal=al)
    return c


def header(ws, row, labels, c0=1, h=None):
    for i, t in enumerate(labels):
        c = ws.cell(row, c0 + i, t); c.font = Font(name=F0, size=10, bold=True, color="FFFFFF"); c.fill = fills["head"]
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 0 else "center")
    if h: ws.row_dimensions[row].height = h


def name(n, ref): wb.defined_names[n] = DefinedName(n, attr_text=ref)


def widths(ws, w):
    for c, x in w.items(): ws.column_dimensions[c].width = x


MON, PCT, K, P4 = '#,##0;[Red](#,##0);"-"', '0.0%', '#,##0', '$0.0000'
ans = sheet("Answer", "What to ask Tallgrass for", None, "1F3864"); wb.remove(wb["Sheet"])

# ------------------------------------------------------------------ Inputs
ws = sheet("Inputs", "Inputs: pick a package, or change the yellow cells", "Money in $ thousands, grain in thousand bushels. Everything live in this workbook reads column C. Column C follows the package number in C4.", "BF9000")
put(ws, "A4", "Package in use (1 to 5)", b=True); put(ws, "C4", 1, inp=True, al="center"); name("Package", "Inputs!$C$4")
dv = DataValidation(type="list", formula1='"1,2,3,4,5"', allow_blank=False); ws.add_data_validation(dv); dv.add("C4")
put(ws, "D4", "=INDEX(E6:I6,1,Package)", b=True)
header(ws, 6, ["The request and our own steps", "Unit", "In use", "Note", "Recommended", "Renewal only", "Kevin: Option A", "All bank, nothing of ours", "Your own"], h=32)
header(ws, 5, ["", "", "", "", "1", "2", "3", "4", "5"])
rows = [("Commitment", "$000", "Commitment", [155000, 130000, 165000, 155000, 155000], K, "Bank ceiling: Commitment plus Option C cannot pass 165,000"),
        ("Option B in place (1 = yes)", "1/0", "OptB_on", [1, 0, 0, 1, 1], "0", "Forward contract value in the Borrowing Base"),
        ("Option C: hedge margin facility", "$000", "OptC_size", [10000, 0, 0, 10000, 10000], K, "Bank offers 10,000"),
        ("New-crop wheat sold forward by October 30", "000 bu", "Presale_bu", [2500, 0, 0, 0, 2500], K, "Corliss and Twin Forks, July and August shipment"),
        ("Limit on new-crop wheat purchase contracts", "000 bu", "Wheat_limit", [8000, 11000, 11000, 11000, 8000], K, "Position plan v4 runs to 11,000"),
        ("Stop line: no new wheat contracts while Excess Availability is under", "$000", "Stop_line", [25000, 0, 0, 0, 25000], K, "Read from last week's figure here; nightly in the Python run. 0 = no stop"),
        ("July 2027 wheat calls bought", "contracts", "Calls_n", [nc, 0, 0, 0, nc], K, "5,000 bushels each; $400,000 policy ceiling on premium"),
        ("   strike", "$/bu", "Calls_strike", [K0] * 5, "0.00", "Listed strike"),
        ("   premium", "$/bu", "Calls_prem", [prem] * 5, "0.00000", "October 16 settlement")]
r = 7
for lab, u, nm, vals, fmt, note in rows:
    put(ws, f"A{r}", lab); put(ws, f"B{r}", u, col=GREY); put(ws, f"C{r}", f"=INDEX(E{r}:I{r},1,Package)", fmt, b=True, fill="key"); put(ws, f"D{r}", note, col=GREY); ws[f"D{r}"].alignment = Alignment(indent=1)
    for j, v in enumerate(vals): put(ws, f"{'EFGHI'[j]}{r}", v, fmt, inp=True)
    name(nm, f"Inputs!$C${r}"); r += 1
put(ws, f"A{r}", "Total bank hold, against the 165,000 ceiling"); put(ws, f"C{r}", "=Commitment+OptC_size", K, b=True); put(ws, f"D{r}", '=IF(C%d>165000,"OVER the bank ceiling","Within the ceiling")' % r); r += 1
put(ws, f"A{r}", "Premium to be paid, against the 400 policy ceiling"); put(ws, f"C{r}", "=Calls_n*5*Calls_prem", "#,##0.0", b=True); put(ws, f"D{r}", '=IF(C%d>400,"OVER: needs the full Board","Within policy 2.4")' % r); r += 2


def block(title, items):
    global r
    header(ws, r, [title, "Unit", "In use", "Source or note"]); r += 1
    for lab, u, nm, v, fmt, note in items:
        put(ws, f"A{r}", lab); put(ws, f"B{r}", u, col=GREY); put(ws, f"C{r}", v, fmt, inp=True); put(ws, f"D{r}", note, col=GREY); ws[f"D{r}"].alignment = Alignment(indent=1); name(nm, f"Inputs!$C${r}"); r += 1
    r += 1


block("Bank rules", [("Minimum Excess Availability", "$000", "Min_EA", 5000, K, "Credit agreement 6.04(b)"), ("Advance on inventory", "%", "Adv_inv", .85, "0%", "Schedule 1"), ("Advance on receivables", "%", "Adv_rec", .80, "0%", "Schedule 1"),
      ("Advance on hedge account", "%", "Adv_hedge", .90, "0%", "Schedule 1"), ("Letters of credit", "$000", "LC_face", 3500, K, "Cash plan note 7"), ("Option B: share of net gain counted", "%", "B_share", .60, "0%", "Indicative terms"),
      ("Option B: ceiling", "$000", "B_cap", 12000, K, "Indicative terms"), ("Hedge account still counts in the base under Option C (1 = yes)", "1/0", "C_in_base", 1, "0", "Our reading. To be confirmed with Tallgrass"),
      ("Bank uses last night's hedge balance, before this morning's wire (1 = yes)", "1/0", "Timing_on", 1, "0", "As the agreement is written. 0 = the posting change we ask for")])
block("Margin and prices", [("Wheat margin", "$000/contract", "Rate_W", 1.815, "0.000", "Pershing Road, with add-on"), ("Corn margin", "$000/contract", "Rate_C", 1.155, "0.000", "Pershing Road, with add-on"), ("Soybean margin", "$000/contract", "Rate_S", 2.310, "0.000", "Pershing Road, with add-on"),
      ("Size of price moves, against what options priced on October 16", "x", "Price_scale", 1.0, "0.00", "1.10 = every move 10% bigger"), ("Share of refused wheat that still comes in on a basis contract", "%", "Basis_share", 1 / 3, "0%", "Homer: about one in three")])
block("Costs", [("Term SOFR, assumed", "%", "SOFR", .036, "0.00%", "Not in the folder. 3.6% is the rate at which October 16 put and call prices agree"), ("Applicable Margin", "%", "Margin_now", .0175, "0.000%", "Agreement"), ("Option B: added to the margin on all Loans", "%", "B_add", .00125, "0.000%", "Indicative terms"),
      ("Option C margin", "%", "C_margin", .0275, "0.000%", "Indicative terms"), ("Unused fee, Commitment", "%", "Unused", .003, "0.00%", "Renewal terms (0.25% today)"), ("Unused fee, Option C", "%", "Unused_C", .005, "0.00%", "Indicative terms"),
      ("Upfront fee on the increase, Option A", "%", "Up_A", .0015, "0.00%", "Indicative terms"), ("Upfront fee, Option C", "%", "Up_C", .0025, "0.00%", "Indicative terms"), ("Amendment fee, Option B", "$000", "B_fee", 40, K, "Indicative terms"),
      ("Days in the term, December 1 to August 31", "days", "Days", 274, "0", "Actual over 360"), ("Option C balance, average", "$000", "C_avg", round(det["Recommended"]["c_draw"], -2), K, "Average in the simulation, drawn first for every margin wire"),
      ("Basis given up on forward sales", "$/bu", "Presale_cost", .045, "0.000", "Homer: 4 to 5 cents"), ("Margin on a wheat contract", "$/bu", "HTA_margin", .11, "0.00", "Homer"),
      ("Wheat refused under the stop line, beyond the limit, average", "000 bu", "Stop_cut", round(det["Recommended"]["avg_turned_away"] - 3000, 0), K, "Average in the simulation, recommended package")])
widths(ws, {"A": 62, "B": 14, "C": 14, "D": 58, "E": 15, "F": 13, "G": 15, "H": 15, "I": 12}); ws.freeze_panes = "D7"

# ------------------------------------------------------------------ Plan
ws = sheet("Plan", "The two plans side by side, and Excess Availability if prices do not move", "Yellow columns are copied from position plan v4 and the cash plan. Change them here to run a new plan (then rerun the Python for the full result).", "7F7F7F")
H = ["Week ending", "Inventory: wheat $000", "Inventory: corn $000", "Inventory: milo $000", "Inventory: soybeans $000", "Receivables $000", "Hedge account $000", "Producer payables $000", "Working capital in grain $000",
     "Inventory total $000", "Loan $000", "Usage with letters of credit $000", "Borrowing Base $000", "Room under Commitment $000", "Room under Borrowing Base $000", "Excess Availability $000",
     "Wheat owned 000 bu", "Wheat old-crop contracts", "Wheat new-crop written in week", "Wheat new-crop delivered in week", "Wheat new-crop open", "Wheat sales open",
     "Corn owned", "Milo owned", "Corn old-crop contracts", "Corn new-crop written", "Corn new-crop delivered", "Corn new-crop open", "Corn sales open",
     "Soybeans owned", "Soybean old-crop contracts", "Soybean new-crop written", "Soybean new-crop delivered", "Soybean new-crop open", "Soybean sales open", "Wheat hedge month $/bu", "Corn hedge month $/bu", "Soybean hedge month $/bu",
     "Futures short, wheat", "Futures short, corn", "Futures short, soybeans", "Margin requirement check $000"]
header(ws, 4, H, h=62); f0 = lq.hedge_month(pd.DatetimeIndex(k.wk)); P0 = 5; P1 = P0 + nW - 1
for i in range(nW):
    r = P0 + i; w, c, s = tab["W"].iloc[i], tab["C"].iloc[i], tab["S"].iloc[i]
    vals = {1: wk[i], 2: k.iW[i], 3: k.iC[i], 4: k.iM[i], 5: k.iS[i], 6: k.rec[i], 7: k.hed[i], 8: k.pay[i], 9: k.wc[i], 17: w.own, 18: w.old, 19: w.wr, 20: w.dl, 22: w.sal, 23: c.own, 24: c.milo, 25: c.old, 26: c.wr, 27: c.dl, 29: c.sal, 30: s.own, 31: s.old, 32: s.wr, 33: s.dl, 35: s.sal,
            36: float(f0["W"][i]), 37: float(f0["C"][i]), 38: float(f0["S"][i])}
    for c_, v in vals.items():
        x = ws.cell(r, c_, v if isinstance(v, (type(wk[0]),)) else float(v)); x.font = Font(name=F0, size=10, color=BLUE); x.number_format = "mmm d, yyyy" if c_ == 1 else ("0.0000" if c_ > 35 else MON)
        if c_ > 1: x.fill = fills["inp"]
    fm = {10: f"=SUM(B{r}:E{r})", 11: f"=J{r}+F{r}+G{r}-H{r}-I{r}", 12: f"=K{r}+LC_face", 13: f"=Adv_inv*J{r}+Adv_rec*F{r}+Adv_hedge*G{r}-H{r}", 14: f"=Commitment-L{r}", 15: f"=M{r}-L{r}", 16: f"=MIN(N{r},O{r})",
          21: 2140. if i == 0 else f"=U{r-1}+S{r}-T{r}", 28: 460. if i == 0 else f"=AB{r-1}+Z{r}-AA{r}", 34: 120. if i == 0 else f"=AH{r-1}+AF{r}-AG{r}",
          39: f"=ROUND((Q{r}+R{r}+U{r}-V{r})/5,0)", 40: f"=ROUND((W{r}+X{r}+Y{r}+AB{r}-AC{r})/5,0)", 41: f"=ROUND((AD{r}+AE{r}+AH{r}-AI{r})/5,0)", 42: f"=AM{r}*Rate_W+AN{r}*Rate_C+AO{r}*Rate_S-G{r}"}
    for c_, v in fm.items():
        x = ws.cell(r, c_, v); x.font = Font(name=F0, size=10, bold=c_ == 16); x.number_format = MON
for c_ in range(1, 43): ws.column_dimensions[L(c_)].width = 12.5
ws.freeze_panes = "B5"; q = P1 + 2
put(ws, f"A{q}", "Lowest in the new term", b=True); put(ws, f"P{q}", f"=MIN(P{P0+7}:P{P1})", MON, b=True); put(ws, f"N{q}", f"=MIN(N{P0+7}:N{P1})", MON); put(ws, f"O{q}", f"=MIN(O{P0+7}:O{P1})", MON)
put(ws, f"A{q+1}", "Average loan and usage in the new term"); put(ws, f"K{q+1}", f"=AVERAGE(K{P0+7}:K{P1})", MON); put(ws, f"L{q+1}", f"=AVERAGE(L{P0+7}:L{P1})", MON)
name("Avg_loan", f"Plan!$K${q+1}"); name("Avg_usage", f"Plan!$L${q+1}")
put(ws, f"A{q+2}", "October 16: the hedge account and working capital are shown without the $318 thousand of excess that was swept the next day. Commitment is the package in use on the Inputs sheet.", col=GREY)

# ------------------------------------------------------------------ Cost
ws = sheet("Cost", "What it costs, December 1, 2026 to August 31, 2027", "$ thousands. Over and above a plain renewal at $130 million. Prices flat for average balances.", "548235")
header(ws, 4, ["", "Recommended", "Renewal only", "Kevin: Option A", "All bank, nothing of ours", "Your own"], h=32)
c_lines = [("Option A: upfront fee on the increase", "=Up_A*MAX(0,Inputs!{c}7-130000)"), ("Option A: unused fee on the increase", "=Unused*MAX(0,Inputs!{c}7-130000)*Days/360"), ("Option B: amendment fee", "=B_fee*Inputs!{c}8"),
           ("Option B: higher margin on all Loans", "=B_add*Inputs!{c}8*(Avg_loan-IF(Inputs!{c}9>0,C_avg*Inputs!{c}9/10000,0))*Days/360"), ("Option C: upfront fee", "=Up_C*Inputs!{c}9"), ("Option C: unused fee", "=Unused_C*(Inputs!{c}9-IF(Inputs!{c}9>0,C_avg*Inputs!{c}9/10000,0))*Days/360"),
           ("Option C: extra margin on what is drawn", "=(C_margin-Margin_now)*IF(Inputs!{c}9>0,C_avg*Inputs!{c}9/10000,0)*Days/360"), ("Option C: unused fee on the Commitment it frees up", "=Unused*IF(Inputs!{c}9>0,C_avg*Inputs!{c}9/10000,0)*Days/360")]
own = [("Forward sales: basis given up", "=Inputs!{c}10*Presale_cost"), ("Wheat limit: margin lost on bushels refused", "=MAX(0,11000-Inputs!{c}11)*HTA_margin*(1-Basis_share)"), ("Stop line: margin lost on bushels refused", "=IF(Inputs!{c}12>0,Stop_cut,0)*HTA_margin*(1-Basis_share)"), ("Calls: premium paid up front", "=Inputs!{c}13*5*Inputs!{c}15")]
r = 5; a0 = r
for lab, f in c_lines:
    put(ws, f"A{r}", lab)
    for c, i in zip("BCDEF", "EFGHI"): put(ws, f"{c}{r}", f.format(c=i), '#,##0.0;(#,##0.0);"-"')
    r += 1
put(ws, f"A{r}", "Paid to the bank, over a plain renewal", b=True, fill="sub"); bk = r
for c in "BCDEF": put(ws, f"{c}{r}", f"=SUM({c}{a0}:{c}{r-1})", '#,##0;(#,##0);"-"', b=True, fill="sub")
r += 1; a1 = r
for lab, f in own:
    put(ws, f"A{r}", lab)
    for c, i in zip("BCDEF", "EFGHI"): put(ws, f"{c}{r}", f.format(c=i), '#,##0.0;(#,##0.0);"-"')
    r += 1
put(ws, f"A{r}", "Our own steps", b=True, fill="sub"); ow = r
for c in "BCDEF": put(ws, f"{c}{r}", f"=SUM({c}{a1}:{c}{r-1})", '#,##0;(#,##0);"-"', b=True, fill="sub")
r += 1; put(ws, f"A{r}", "Total over a plain renewal", b=True, fill="key"); tt = r
for c in "BCDEF": put(ws, f"{c}{r}", f"={c}{bk}+{c}{ow}", '#,##0;(#,##0);"-"', b=True, fill="key")
COST = dict(bank=bk, own=ow, tot=tt); r += 2
put(ws, f"A{r}", "The renewal itself", b=True); r += 1
for lab, f in [("Unused fee on $130 million at 0.30%", "=Unused*(130000-Avg_usage)*Days/360"), ("   the same at today's 0.25%", "=0.0025*(130000-Avg_usage)*Days/360"), ("Interest on Loans at SOFR + 1.75%, flat prices", "=(SOFR+Margin_now)*Avg_loan*Days/360"), ("Letter of credit fees at 1.50%", "=0.015*LC_face*Days/360")]:
    put(ws, f"A{r}", lab); put(ws, f"C{r}", f, "#,##0"); r += 1
r += 1
for t in ["The calls are the only large item that can come back. If wheat stays under $8.00 they expire worth nothing.", "Grain lost under the limit does not include storage or handling lost beyond Homer's 11 cents, which is after handling.", "Interest on money borrowed for margin calls in a rally is extra: about $13 thousand a month for each $3 million."]:
    put(ws, f"A{r}", t, col=GREY); r += 1
widths(ws, {"A": 58, "B": 15, "C": 15, "D": 15, "E": 18, "F": 12})

# ------------------------------------------------------------------ Kevin
ws = sheet("Kevin check", "Kevin's $152 million: the sum is right, the test is incomplete", "The same price move he used, tested every week against both limits. $ thousands.", "7F7F7F")
hv = dict(zip("WCS", res["hist_vol"])); put(ws, "A4", "One-year volatility, last three years"); put(ws, "A5", "Years, October 16 to August 31"); put(ws, "A6", "1-in-100 move (2.326 x volatility x square root of time)")
header(ws, 3, ["", "Wheat", "Corn and milo", "Soybeans"])
for c, gg in zip("BCD", "WCS"): put(ws, f"{c}4", hv[gg], "0.0%", inp=True); put(ws, f"{c}5", "=319/365", "0.000"); put(ws, f"{c}6", f"=2.326*{c}4*SQRT({c}5)", "0.0%", b=True)
put(ws, "A7", "I inferred this method: it gives $152.2 million in the week of November 20, against the \"around $152 million\" in his note.", col=GREY)
header(ws, 9, ["Week ending", "Planned loan", "Margin paid on this move", "Loan after the move", "Usage plus $5,000 minimum", "Over / (under) $165 million", "Room under Borrowing Base before the move", "Lost on grain not yet owned", "Lost to the 15% and 20% haircuts", "Excess Availability under the Borrowing Base"], h=62)
for i in range(nW):
    r = 10 + i; p = P0 + i
    f = [f"=Plan!A{p}", f"=Plan!K{p}", f"=Plan!AM{p}*5*Plan!AJ{p}*$B$6+Plan!AN{p}*5*Plan!AK{p}*$C$6+Plan!AO{p}*5*Plan!AL{p}*$D$6", f"=B{r}+C{r}", f"=D{r}+LC_face+Min_EA", f"=E{r}-165000", f"=Plan!O{p}",
         f"=(Plan!R{p}+Plan!U{p}-Plan!V{p})*Plan!AJ{p}*$B$6+(Plan!Y{p}+Plan!AB{p}-Plan!AC{p})*Plan!AK{p}*$C$6+(Plan!AE{p}+Plan!AH{p}-Plan!AI{p})*Plan!AL{p}*$D$6",
         f"=(1-Adv_inv)*(Plan!Q{p}*Plan!AJ{p}*$B$6+(Plan!W{p}+Plan!X{p})*Plan!AK{p}*$C$6+Plan!AD{p}*Plan!AL{p}*$D$6)", f"=G{r}-H{r}-I{r}"]
    for j, v in enumerate(f): put(ws, f"{L(j+1)}{r}", v, "mmm d, yyyy" if j == 0 else MON, b=j in (3, 9))
e = 9 + nW; q = e + 2
put(ws, f"A{q}", "Highest loan", b=True); put(ws, f"D{q}", f"=MAX(D10:D{e})", MON, b=True, fill="key"); put(ws, f"E{q}", f"=MAX(E10:E{e})", MON, b=True, fill="key"); put(ws, f"I{q}", "Lowest", b=True); put(ws, f"J{q}", f"=MIN(J10:J{e})", MON, b=True, fill="key")
put(ws, f"A{q+1}", f'="Weeks in the new term when the Borrowing Base leaves less than the $5 million minimum: "&COUNTIF(J17:J{e},"<5000")&" of "&ROWS(J17:J{e})&". A larger Commitment does not change column J."', b=True)
put(ws, f"A{q+2}", "Here every contract is taken as open before the move. The simulation is kinder: contracts written part way up lose less.", col=GREY)
widths(ws, {L(c): 15 for c in range(1, 11)}); ws.column_dimensions["A"].width = 50; ws.freeze_panes = "B10"; KQ = q
ws.conditional_formatting.add(f"J10:J{e}", CellIsRule(operator="lessThan", formula=["5000"], fill=PatternFill("solid", bgColor="F8CBAD")))

# ------------------------------------------------------------------ Scenarios + Path
ws = sheet("Scenarios", "Price paths for the Path sheet", "Index, October 16 = 1.00. Columns for path 5 are yours to change.", "7F7F7F")
ids = [pd.DatetimeIndex(scn["dates"]).searchsorted(x, side="right") - 1 for x in pd.DatetimeIndex(k.wk)]; snm = [x for x in scn if x != "dates"]
lab = ["1 Spring wheat spike", "2 Dry spring, all grains", "3 Winter rally, full bins", "4 Prices flat", "5 Your own path"]; h = ["Week ending"]
for x in lab: h += [x + ": wheat", "corn", "soybeans", "margin rate factor", "extra wheat written, 000 bu"]
header(ws, 4, h, h=48)
for i in range(nW):
    r = 5 + i; put(ws, f"A{r}", wk[i], "mmm d, yyyy")
    for j in range(5):
        for m in range(5):

… (the rest is in the original file)
```

## code/liquidity.py

[Open the file](output/code/liquidity.py) · Python code, 14 KB

```
"""
Daily Excess Availability under the credit agreement, for every price path. $ thousands, thousand bushels.

Loan today = planned loan + everything a price change does to it:
   grain bought and receivables booked at the new price, the change in the margin requirement, and the cash paid to
   Pershing Road on futures sold against grain we have contracted but do not own yet (less what our own
   fixed-price sales bring back).
Borrowing Base today = 85% inventory + 80% receivables + 90% hedge account - producer payables. Forward contracts: nil.
Excess Availability = lesser of (Commitment, Borrowing Base) - loans - letters of credit.
"""
import numpy as np, pandas as pd, openpyxl
from dataclasses import dataclass, replace
from price_model import days, ASOF, b76, DISC

RATE = {"W": 1.815, "C": 1.155, "S": 2.310}     # Pershing Road requirement, $ thousand per contract
DECK = {"W": {"Dec": 5.625, "Mar": 5.7975, "May": 5.91, "Jul": 6.0225, "Sep": 6.145},
        "C": {"Dec": 4.3825, "Mar": 4.5275, "May": 4.615, "Jul": 4.67, "Sep": 4.6025},
        "S": {"Nov": 10.425, "Jan": 10.5775, "Mar": 10.685, "May": 10.8, "Jul": 10.8875}}
NEW0 = {"W": 6.0225, "C": 4.6575, "S": 10.735}   # new-crop month: Jul, Dec, Nov 2027
NEWAVG = {"W": 5.9375, "C": 4.6275, "S": 10.685} # average futures price of new-crop contracts already on the books (listing)
TERM = (pd.Timestamp("2026-12-01"), pd.Timestamp("2027-08-31"))


def _sheet(path, sheet, ncol, a=5, b=51):
    ws = openpyxl.load_workbook(path)[sheet]
    return [[ws.cell(r, c).value for c in range(1, ncol + 1)] for r in range(a, b + 1)]


def load_plan(folder):
    P, C = folder + "FY27_position_plan_v4.xlsx", folder + "FY27_seasonal_cash_plan.xlsx"
    cols = {"W": ["wk", "own", "old", "wr", "dl", "new", "sal", "_", "__", "dp"],
            "C": ["wk", "own", "milo", "old", "wr", "dl", "new", "sal", "_", "__", "dp"],
            "S": ["wk", "own", "old", "wr", "dl", "new", "sal", "_", "__", "dp"]}
    tab = {}
    for g, s in (("W", "Wheat"), ("C", "Corn & milo"), ("S", "Soybeans")):
        t = pd.DataFrame(_sheet(P, s, len(cols[g])), columns=cols[g]).drop(columns=["_", "__"])
        t[["wr", "dl"]] = t[["wr", "dl"]].fillna(0).astype(float)
        new = [float(t.new.iloc[0])]
        for i in range(1, len(t)):
            new.append(new[-1] + t.wr[i] - t.dl[i])
        t["new"] = new
        tab[g] = t
    k = pd.DataFrame(_sheet(C, "Weekly", 12), columns=["wk", "iW", "iC", "iM", "iS", "inv", "rec", "hed", "pay", "wc", "loan", "lc"])
    k["inv"] = k.iW + k.iC + k.iM + k.iS
    k.loc[0, "hed"] -= 318                     # Oct 16 excess swept next day
    k.loc[0, "wc"] -= 318
    k["loan"] = k.inv + k.rec + k.hed - k.pay - k.wc
    k["wk"] = pd.to_datetime(k.wk)
    return tab, k


def hedge_month(d):
    """$/bu of the month the owned grain is hedged in, by day, October 16 prices."""
    st = pd.to_datetime(["2026-10-16", "2026-10-23", "2026-11-20", "2026-12-18", "2027-02-19", "2027-04-23", "2027-06-18"])
    ix = np.searchsorted(st.values, d.values, side="right") - 1
    hm = {"W": ["Dec", "Dec", "Mar", "Mar", "May", "Jul", "Sep"], "C": ["Dec", "Dec", "Mar", "Mar", "May", "Jul", "Sep"],
          "S": ["Nov", "Jan", "Jan", "Mar", "May", "Jul", "Jul"]}
    return {g: np.array([DECK[g][hm[g][i]] for i in ix]) for g in "WCS"}


@dataclass(frozen=True)
class Policy:
    name: str = "Renewal only"
    commitment: float = 130000.
    optB: bool = False
    lost_share: float = 2 / 3
    optC: float = 0.
    presale: float = 0.                 # new-crop wheat sold at fixed price by Oct 30, thousand bu, Jul-Aug shipment
    wheat_cap: float = 11000.           # total new-crop wheat contracts written
    stop_at: float = 0.                 # stop writing new-crop wheat while last night's Excess Availability is below this
    surge: float = 0.                   # extra new-crop wheat written over plan (scenario)
    surge_days: tuple = (0, 0)
    calls: tuple = ()                   # (strike $/bu, contracts, premium $/bu, implied-vol curve)
    displace: float = 1.0               # share of July-August normal-run sales replaced by the presale as it ships
    timing: bool = True                 # bank posts the hedge account at last night's close, before this morning's wire
    margin_moves: bool = True
    minexc: float = 5000.
    b_share: float = .60
    b_cap: float = 12000.
    c_in_base: bool = True              # hedge account still counts in the Borrowing Base when Option C is in place


class Book:
    def __init__(self, folder, d):
        self.tab, self.k = load_plan(folder)
        self.d = d
        wk = self.k.wk.values.astype("datetime64[D]").astype(float); self.x = d.values.astype("datetime64[D]").astype(float)
        self.wkx = wk
        ip = lambda v: np.interp(self.x, wk, np.asarray(v, float))[:, None].astype(np.float32)
        self.ip = ip
        k = self.k
        self.inv = {g: ip(k[c]) for g, c in (("W", "iW"), ("C", "iC"), ("M", "iM"), ("S", "iS"))}
        self.rec, self.hed, self.pay, self.loan, self.lc = (ip(k[c]) for c in ("rec", "hed", "pay", "loan", "lc"))
        self.q = {g: {c: ip(self.tab[g][c]) for c in ("own", "old", "new", "sal")} for g in "WCS"}
        self.q["C"]["milo"] = ip(self.tab["C"].milo)
        self.f0 = {g: v[:, None].astype(np.float32) for g, v in hedge_month(d).items()}
        self.term = (d >= TERM[0]) & (d <= TERM[1])
        # last business day of each month
        s = pd.Series(range(len(d)), index=d); self.me = s.groupby(d.to_period("M")).last().values[:-1]

    def writes(self, pol):
        """New-crop contracts written per business day, by grain."""
        n = len(self.d); out = {}
        for g in "WCS":
            t = self.tab[g]; w = np.zeros(n)
            for i in range(1, len(t)):
                m = (self.x > self.wkx[i - 1]) & (self.x <= self.wkx[i])
                if m.any(): w[m] = t.wr[i] / m.sum()
            out[g] = w
        w = out["W"]; start = self.tab["W"].new[0]
        if pol.surge: w[pol.surge_days[0]:pol.surge_days[1]] += pol.surge / (pol.surge_days[1] - pol.surge_days[0])
        cum = np.minimum(start + np.cumsum(w), pol.wheat_cap + (pol.surge if pol.wheat_cap >= 11000 else 0))   # a limit, once set, holds in a surge
        out["W"] = np.diff(np.r_[start, cum])
        return out

    def delivered_share(self, g):
        t = self.tab[g]; c = np.cumsum(t.dl.values)
        tot = {"W": 11000.}.get(g, None)
        return np.interp(self.x, self.wkx, c / tot) if tot else np.interp(self.x, self.wkx, c / 6450.) if g == "C" else np.zeros(len(self.x))


def trailing(R, n=20):
    """Average index over the last n business days (before Oct 16 = 1)."""
    c = np.cumsum(np.vstack([np.ones((n, R.shape[1]), np.float32), R]), axis=0, dtype=np.float64)
    return ((c[n:] - c[:-n]) / n).astype(np.float32)


def option_value(F, K, days_left, curve):
    """Long call, $/bu. Uses the October 16 vol curve by standardised distance from the money; no vol bonus."""
    T = np.maximum(days_left, 0)[:, None] / 365.
    zc, ivc = curve
    with np.errstate(all="ignore"):
        z = np.log(K / F) / np.sqrt(np.maximum(T, 1e-6))
        v = np.interp(z, zc, ivc)
        val = np.where(T > 0, b76(F, K, np.maximum(T, 1e-6), v, DISC, 1), np.maximum(F - K, 0))
    return np.maximum(val, np.maximum(F - K, 0)).astype(np.float32)


def evaluate(book, R, pol, full=False, _mask=None):
    b, d = book, book.d
    n, N = R["W"].shape
    if pol.stop_at and _mask is None:
        # the stop depends on Excess Availability, which depends (a little) on the stop: three passes settle it
        for _ in range(3):
            ea0 = evaluate(book, R, pol, True, _mask if _mask is not None else np.ones((n, N), bool))["ea"]
            _mask = np.vstack([np.ones((1, N), bool), ea0[:-1] >= pol.stop_at])
        return evaluate(book, R, pol, full, _mask)
    new = {"W": R["W"], "C": R["Cn"], "S": R["Sn"]}
    wr = b.writes(pol)
    dInv = b.inv["W"] * 0
    base_inv = b.inv["W"] + b.inv["C"] + b.inv["M"] + b.inv["S"]
    # wheat turned away (or taken on) changes what we own after harvest: two bushels in three leave, one comes in on a basis contract
    W_ = {g: wr[g][:, None] for g in "WCS"}
    if _mask is not None:
        W_["W"] = W_["W"] * _mask
    cut = b.tab["W"].wr.sum() - W_["W"].sum(0, keepdims=True)
    dOwn = (-np.where(cut > 0, cut * pol.lost_share, cut) * b.delivered_share("W")[:, None]).astype(np.float32)
    base_inv = base_inv + dOwn * (b.f0["W"] - .22)
    for g in "WCS":
        q = b.q[g]["own"] + (b.q["C"]["milo"] if g == "C" else 0) + (dOwn if g == "W" else 0)
        dInv = dInv + q * b.f0[g] * (R[g] - 1)
    invr = 1 + dInv / base_inv
    dRec = b.rec * (invr - 1)
    net_contracts = {}
    Gnew = np.zeros((n, N), np.float32); Gsale = np.zeros((n, N), np.float32); Gold = np.zeros((n, N), np.float32); booked = 0.
    elig = np.zeros((n, N), np.float32)        # unrealized gain on purchase contracts by day, for Option B month ends
    for g in "WCS":
        tr = trailing(R[g])
        o = b.q[g]["old"] * b.f0[g] * (R[g] - tr); s = b.q[g]["sal"] * b.f0[g] * (R[g] - tr)
        Gold += o; Gsale += s
        w = W_[g]; start = b.tab[g].new[0]
        left = (1 - b.delivered_share(g))[:, None]
        cw = start + np.cumsum(w, 0)
        cost = start + np.cumsum(w * new[g], 0)                  # bushels x index when written
        gain = (NEW0[g] * (cw * new[g] - cost) * left).astype(np.float32)
        bk = start * (NEW0[g] - NEWAVG[g]) * left                # gain already booked at Oct 16 (in planned working capital)
        Gnew += gain
        elig += (o + (gain + bk) * b.elig180(g)).astype(np.float32)
        net_contracts[g] = (b.q[g]["own"] + (b.q["C"]["milo"] if g == "C" else dOwn if g == "W" else 0) + b.q[g]["old"] + cw * left - b.q[g]["sal"]) / 5
    # presale of new-crop wheat: hedged long, so it takes futures off
    ps = 0.
    if pol.presale:
        i0, i1 = np.searchsorted(d, pd.Timestamp("2026-10-20")), np.searchsorted(d, pd.Timestamp("2026-10-31"))
        sold = np.zeros(n); sold[i0:i1] = pol.presale / (i1 - i0)
        ship = np.clip((b.x - np.datetime64("2027-06-30").astype("datetime64[D]").astype(float)) / 62, 0, 1)[:, None]
        # normal-run sales in July-August shrink by the presold share; counted from June 11 when they start to build
        extra = np.maximum(b.q["W"]["sal"] - 684., 0) * (b.x[:, None] > np.datetime64("2027-06-04").astype("datetime64[D]").astype(float))
        left = pol.presale * (1 - ship); netadd = np.maximum(left - extra * min(1., pol.displace * pol.presale / 2500.), 0)
        frac = np.cumsum(sold)[:, None] / pol.presale
        avg = np.cumsum(sold[:, None] * R["W"], 0) / np.maximum(np.cumsum(sold), 1e-9)[:, None]
        ps = (netadd * frac * NEW0["W"] * (R["W"] - avg)).astype(np.float32)
        Gsale = Gsale + ps
        net_contracts["W"] = net_contracts["W"] - netadd * frac / 5
    # margin requirement
    req = np.zeros((n, N), np.float32)
    for g in "WCS":
        mult = 1.0
        if pol.margin_moves:
            mult = np.clip(R[g] * R["v" + g], 1.0, 3.0)
        req += (np.maximum(net_contracts[g], 0) * RATE[g] * mult).astype(np.float32)
    opt = 0.; prem = 0.
    if pol.calls:
        K, nc, p0, curve = pol.calls
        left = (pd.Timestamp("2027-06-25") - d).days.values
        j = np.searchsorted(d, pd.Timestamp("2026-10-26"))
        opt = nc * 5 * option_value(NEW0["W"] * R["W"], K, left, curve); opt[:j] = 0
        prem = np.zeros((n, 1), np.float32); prem[j:] = nc * 5 * p0
    dfw = Gnew + Gold - Gsale                                    # cash sent to Pershing for grain not yet owned, net
    # C draw: deposits plus settlements on open hedges
    c = np.minimum(pol.optC, np.maximum(req + np.maximum(dfw, 0), 0)) if pol.optC else 0.
    loan = b.loan + dOwn * (b.f0["W"] - .22) + dInv + dRec + (req - b.hed) + dfw - opt + prem - c
    bb = .85 * (base_inv + dInv) + .8 * (b.rec + dRec) + (.9 if (pol.c_in_base or not pol.optC) else 0.) * req - b.pay
    B = 0.
    if pol.optB:
        B = np.zeros((n, N), np.float32)
        # net of unrealized losses on our own fixed-price sales
        v = np.clip(pol.b_share * (elig - Gsale), 0, pol.b_cap)
        me = b.me
        for a, e in zip(me, np.r_[me[1:], n - 1]):
            B[a + 1:e + 1] = v[a]
        bb = bb + B
    tim = 0.
    if pol.timing:
        # settled position at last night's close; today's base still carries last night's account balance
        dreq = np.diff(req, axis=0, prepend=req[:1])
        pnl = -sum((np.vstack([net_contracts[g][:1], net_contracts[g][:-1]]) * 5 * b.f0[g] *
                   np.diff(R[g], axis=0, prepend=R[g][:1])) for g in "WCS")
        if pol.calls:
            pnl = pnl + np.diff(opt, axis=0, prepend=opt[:1]); pnl[j] = 0
        tim = (.9 * (pnl - dreq)).astype(np.float32)
    use = loan + b.lc
    ea_c = pol.commitment - use
    ea_b = bb + tim - use
    ea = np.minimum(ea_c, ea_b)
    if not full:
        return ea[b.term].min(0)
    return dict(ea=ea, ea_c=ea_c, ea_b=ea_b, loan=loan, bb=bb, B=B, C=c, req=req, dfw=dfw, dInv=dInv, dRec=dRec, opt=opt, tim=tim, use=use, cut=cut, Gsale=Gsale, Gnew=Gnew)


def _elig180(self, g):
    """Share of open new-crop contracts whose delivery falls within 180 days of each day (used at month ends)."""
    if not hasattr(self, "_e"):
        self._e = {}
    if g in self._e: return self._e[g]
    lim = self.x + 180
    if g == "W":
        t = self.tab["W"]; cum = np.r_[np.cumsum(t.dl.values) / 11000.]
        s = np.interp(lim, self.wkx, cum); done = np.interp(self.x, self.wkx, cum)
    else:
        mix = {"C": [124, 192, 144], "S": [66, 54, 0]}[g]           # delivery months in the contract listing, Sep / Oct / Nov 2027
        e = np.array(["2027-08-31", "2027-09-30", "2027-10-31", "2027-11-30"], "datetime64[D]").astype(float)
        s = np.interp(lim, e, np.r_[0, np.cumsum(mix) / np.sum(mix)]); done = 0
    out = np.where(done < 1, (s - done) / np.maximum(1 - done, 1e-9), 0)
    self._e[g] = np.clip(out, 0, 1)[:, None]
    return self._e[g]


Book.elig180 = _elig180
```

## code/make\_sample.py

[Open the file](output/code/make_sample.py) · Python code, 8 KB

```
"""Draws the 500 weighted paths stored in the workbook. python make_sample.py <inputs> <output folder>
Paths are ranked by how low Excess Availability gets, then picked more heavily from the bad end. The weights put that right.
For each week the workbook keeps the worst day of that week, so one bad day still counts."""
import sys, numpy as np, pandas as pd, pickle
from dataclasses import replace
import liquidity as lq
from run_all import BANK, REC, book, d, chunks, T, C8
import liquidity

GR = [(0, .01, 110), (.01, .03, 100), (.03, .08, 80), (.08, .2, 70), (.2, .5, 110), (.5, 1., 30)]        # from, to, paths kept
PLANP = replace(BANK)                                   # plan volumes, no levers


def build(npaths=20000):
    R = next(chunks("replay"))
    rank = lq.evaluate(book, R, replace(BANK, presale=2500, wheat_cap=8000)).argsort()
    pick, w = [], []
    for a, b, m in GR:
        s = rank[int(a * npaths):int(b * npaths)]
        s = s[((np.arange(m) + .5) * len(s) / m).astype(int)]
        pick.append(s); w.append(np.full(m, (b - a) / m))
    pick = np.concatenate(pick); w = np.concatenate(w)
    r = {k: v[:, pick] for k, v in R.items()}
    z = lq.evaluate(book, r, PLANP, True); zs = lq.evaluate(book, r, replace(BANK, presale=2500, wheat_cap=8000), True)
    wk = book.k.wk.values; D = d.values; out = {}
    nW = len(wk); n = len(d)
    g = {k: np.zeros((len(pick), nW), np.float32) for k in ("W", "WA", "dInv", "Fo", "Req", "Tm", "dW", "mW")}
    pos = np.searchsorted(D, wk, side="right")               # exclusive end of week
    newW = None
    # forward cash that does not depend on the wheat programme: corn and soybean new crop, all old crop, all planned sales
    tr = {k: liquidity.trailing(r[k]) for k in "WCS"}
    Fo = np.zeros_like(r["W"]); Elo = np.zeros_like(Fo)
    wr = book.writes(BANK)
    for c in "WCS":
        o = (book.q[c]["old"] - book.q[c]["sal"]) * book.f0[c] * (r[c] - tr[c]); Fo += o; Elo += o
        if c != "W":
            nm = c + "n"; st = book.tab[c].new[0]; wq = wr[c][:, None]; left = (1 - book.delivered_share(c))[:, None]
            gain = lq.NEW0[c] * ((st + np.cumsum(wq, 0)) * r[nm] - st - np.cumsum(wq * r[nm], 0)) * left
            Fo += gain.astype(np.float32); Elo += ((gain + st * (lq.NEW0[c] - lq.NEWAVG[c]) * left) * book.elig180(c)).astype(np.float32)
    P = np.arange(len(pick))
    for i in range(nW):
        a = 0 if i == 0 else pos[i - 1]; e = min(pos[i], n)
        rows = np.arange(a, e)
        if i == nW - 1: rows = np.arange(a, n)
        if i == 7: rows = rows[d[rows] >= pd.Timestamp("2026-12-01")]
        j = rows[zs["ea"][rows].argmin(0)]
        g["W"][:, i] = r["W"][j, P]; g["WA"][:, i] = r["W"][rows].mean(0); g["dInv"][:, i] = z["dInv"][j, P]; g["Fo"][:, i] = Fo[j, P]
        g["Req"][:, i] = z["req"][j, P]; g["Tm"][:, i] = z["tim"][j, P]; g["dW"][:, i] = r["W"][j, P] - r["W"][np.maximum(j - 1, 0), P]
        g["mW"][:, i] = np.clip(r["W"][j, P] * r["vW"][j, P], 1, 3)
    me = book.me; g["Elo"] = Elo[me].T.astype(np.float32); g["Wme"] = r["W"][me].T
    meta = dict(me=[pd.Timestamp(x) for x in D[me]], elig=book.elig180("W")[me, 0], wkme=[int(np.searchsorted(wk, x)) for x in D[me]],
                left=(1 - book.delivered_share("W"))[me], w=w, pick=pick)
    return g, meta, r


def mirror(g, M, commitment=130000., B=False, C=0., presale=0., cap=11000., stop=0., calls=0, strike=8.0, prem=.19875, timing=True, scale=1.0, cin=True):
    """The workbook's sums, in numpy. Used to check the workbook against itself and against the full run."""
    k = book.k; tw = book.tab["W"]; nW = len(k); N = len(M["w"]); wk = pd.DatetimeIndex(k.wk); f0 = lq.hedge_month(wk)["W"]
    ship = np.clip((wk - pd.Timestamp("2027-06-30")).days / 62, 0, 1); deliv = np.cumsum(tw.dl.values) / 11000
    extra = np.where(wk > pd.Timestamp("2027-06-04"), np.maximum(tw.sal.values - 684, 0), 0)
    na = np.where(wk >= pd.Timestamp("2026-10-30"), np.maximum(presale * (1 - ship) - extra * min(1, presale / 2500), 0), 0)
    sc = lambda x: 1 + (x - 1) * scale
    W, WA = sc(g["W"]), sc(g["WA"]); Wr = np.zeros((N, nW)); Cost = np.zeros((N, nW)); EA = np.zeros((N, nW)); plan = 2140 + np.cumsum(tw.wr.values)
    Wr[:, 0] = Cost[:, 0] = 2140; Bm = np.zeros((N, len(M["me"]))); opt = np.zeros((N, nW))
    inv0 = k.inv.values; z1, i1 = C8[3]; co = np.polyfit(z1, i1, 3)
    from scipy.stats import norm
    for i in range(nW):
        if i:
            Wr[:, i] = np.minimum(np.maximum(cap, 2140), Wr[:, i - 1] + tw.wr[i] * (EA[:, i - 1] >= stop)); Cost[:, i] = Cost[:, i - 1] + (Wr[:, i] - Wr[:, i - 1]) * WA[:, i]
        left = 1 - deliv[i]; Fw = 6.0225 * (Wr[:, i] * W[:, i] - Cost[:, i]) * left - na[i] * 6.0225 * (W[:, i] - WA[:, 2])
        dO = (Wr[:, i] - plan[i]) * 2 / 3 * deliv[i]; dOv = dO * (f0[i] * W[:, i] - .22)
        dbu = (Wr[:, i] - plan[i]) * left - na[i] + dO
        dreq = dbu / 5 * 1.815 * g["mW"][:, i]; Req = k.hed[i] + (g["Req"][:, i] - k.hed[i]) * scale + dreq
        v = 0; dl = 0
        T = max((pd.Timestamp("2027-06-25") - wk[i]).days, 0) / 365
        if calls and T > 0 and i >= 2:
            F = 6.0225 * W[:, i]; s = np.sqrt(T); zz = np.clip(np.log(strike / F) / s, z1.min(), z1.max()); iv = np.polyval(co, zz)
            d1 = np.log(F / strike) / (iv * s) + .5 * iv * s; v = calls * 5 * np.exp(-.036 * T) * (F * norm.cdf(d1) - strike * norm.cdf(d1 - iv * s)); dl = norm.cdf(d1)
        pr = calls * 5 * prem if i >= 2 else 0
        dInv = g["dInv"][:, i] * scale; Fo = g["Fo"][:, i] * scale
        cd = np.minimum(C, np.maximum(Req + np.maximum(Fw + Fo, 0), 0)) if C else 0
        use = k.loan[i] + 3500 + (dInv + dOv) + k.rec[i] * dInv / inv0[i] + Req - k.hed[i] + Fw + Fo - v + pr - cd
        Bv = 0
        if B:
            m = [j for j, x in enumerate(M["wkme"]) if M["me"][j] <= wk[i] - pd.Timedelta(days=4)]
            if m: Bv = Bm[:, m[-1]]
        bb = .85 * (inv0[i] + dInv + dOv) + .8 * k.rec[i] * (1 + dInv / inv0[i]) + (.9 if cin or not C else 0) * Req - k.pay[i] + Bv
        tim = (g["Tm"][:, i] * scale - .9 * (dbu * f0[i] - calls * 5 * dl * 6.0225) * g["dW"][:, i] * scale) if timing else 0
        EA[:, i] = np.minimum(commitment, bb + tim) - use
        for j, x in enumerate(M["wkme"]):
            if x == i:
                wm = sc(g["Wme"][:, j]); el = g["Elo"][:, j] * scale + (6.0225 * (Wr[:, i] * wm - Cost[:, i]) + 2140 * (6.0225 - 5.9375)) * M["left"][j] * M["elig"][j] - na[i] * 6.0225 * (wm - WA[:, 2])
                Bm[:, j] = np.clip(.6 * el, 0, 12000)
    low = EA[:, 7:].min(1)
    return float((M["w"] * (low < 5000)).sum()), EA, low, dict(Wr=Wr, B=Bm)


if __name__ == "__main__":
    g, M, r = build(); pickle.dump((g, M), open(sys.argv[2] + "/sample.pkl", "wb"))
    full = next(chunks("replay"))
    for nm, kw, pol in [("renewal", {}, BANK.__class__()), ("A165", dict(commitment=165000.), BANK.__class__(commitment=165000)), ("bank", dict(commitment=155000., B=True, C=10000.), BANK),
                        ("bank+presale", dict(commitment=155000., B=True, C=10000., presale=2500.), replace(BANK, presale=2500)),
                        ("+cap8", dict(commitment=155000., B=True, C=10000., presale=2500., cap=8000.), replace(BANK, presale=2500, wheat_cap=8000)),
                        ("+cap6", dict(commitment=155000., B=True, C=10000., presale=2500., cap=6000.), replace(BANK, presale=2500, wheat_cap=6000)),
                        ("+stop", dict(commitment=155000., B=True, C=10000., presale=2500., cap=8000., stop=25000.), replace(BANK, presale=2500, wheat_cap=8000, stop_at=25000)),
                        ("rec", dict(commitment=155000., B=True, C=10000., presale=2500., cap=8000., stop=25000., calls=C8[1]), REC),
                        ("rec settled", dict(commitment=155000., B=True, C=10000., presale=2500., cap=8000., stop=25000., calls=C8[1], timing=False), replace(REC, timing=False)),
                        ("C only", dict(C=10000.), BANK.__class__(optC=10000))]:
        p, EA, low, _ = mirror(g, M, **kw); m = lq.evaluate(book, r, pol); f = (lq.evaluate(book, full, pol) < 5000).mean()
        print(f"{nm:14s} workbook sums {100*p:5.2f}%  same 500 paths daily {100*(M['w']*(m<5000)).sum():5.2f}%  20,000 paths {100*f:5.2f}%  | median gap in low point {np.median(low-m):7.0f}", flush=True)
```

## code/price\_model.py

[Open the file](output/code/price_model.py) · Python code, 11 KB

```
"""
Price model for the seasonal line work.

One price index per grain (1.00 = October 16, 2026 settlement), moved daily.
  - The size of the daily moves is taken from the October 16 option settlements (what the market charges
    for protection), not from the last three years, which were quiet.
  - Volatility itself moves about, and tends to rise when prices rise. That gives the fat upper tail that the
    October 16 call prices show.
  - The link between grains is the correlation of daily moves in futures_nearby_history.csv.
Futures carry no expected drift.
"""
import numpy as np, pandas as pd
from scipy.stats import norm
from scipy.optimize import brentq, least_squares

ASOF = pd.Timestamp("2026-10-16")
END = pd.Timestamp("2027-08-31")
HOLIDAYS = pd.to_datetime(["2026-11-26", "2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26",
                           "2027-05-31", "2027-06-18", "2027-07-05"])
DISC = 0.036                      # rate at which Oct 16 put and call settlements agree; also used as Term SOFR
PRE = {"W": "KE", "C": "ZC", "S": "ZS"}
# old-crop/nearby chain used for the index, and the separate new-crop month where it behaves differently
CHAIN = {"W": ["KEZ26", "KEH27", "KEK27", "KEN27"], "C": ["ZCZ26", "ZCH27", "ZCK27", "ZCN27"],
         "S": ["ZSF27", "ZSH27", "ZSK27", "ZSN27"]}
NEWCROP = {"C": "ZCZ27", "S": "ZSX27"}       # new-crop wheat is KEN27, already on the wheat chain
DT = 1 / 252


def days(end=END):
    d = pd.bdate_range(ASOF, end)
    return d[~d.isin(HOLIDAYS)]


def b76(F, K, T, v, r, cp):
    d1 = (np.log(F / K) + .5 * v * v * T) / (v * T ** .5)
    d2 = d1 - v * T ** .5
    return np.exp(-r * T) * cp * (F * norm.cdf(cp * d1) - K * norm.cdf(cp * d2))


def implied_vol(px, F, K, T, r, cp):
    try:
        return brentq(lambda v: b76(F, K, T, v, r, cp) - px, .02, 3)
    except ValueError:
        return np.nan


def load_market(folder):
    s = pd.read_csv(folder + "settlements_20261016.csv")
    fut = s[s.type == "FUT"].set_index("contract").settle_cents
    o = s[s.type != "FUT"].copy()
    o["F"] = o.contract.map(fut)
    o["exp"] = pd.to_datetime(o.option_expiration)
    o["T"] = (o.exp - ASOF).dt.days / 365
    o["m"] = np.log(o.strike_cents / o.F)
    o = o[((o.type == "CALL") & (o.m >= 0)) | ((o.type == "PUT") & (o.m < 0))].copy()   # out-of-the-money side only
    o["iv"] = [implied_vol(p, F, K, T, DISC, 1 if t == "CALL" else -1)
               for p, F, K, T, t in zip(o.settle_cents, o.F, o.strike_cents, o["T"], o.type)]
    return fut, o


def history(folder):
    h = pd.read_csv(folder + "futures_nearby_history.csv", parse_dates=["date"]).set_index("date")
    r = np.log(h).diff().dropna()
    r.columns = ["W", "C", "S"]
    return r


def grain_path(W, Z, sched, kappa, eta, rho, scale=1.0):
    """Daily index for one grain. W, Z: (days, paths) standard normals. sched: base annual vol by day.
    Vol multiplier is exp(y), y mean-reverting; rho links price and vol shocks."""
    n, N = W.shape
    x = np.zeros((n + 1, N), np.float32); sig = np.empty((n + 1, N), np.float32)
    y = np.zeros(N); sd = np.sqrt(DT)
    for t in range(n):
        v = sched[t] * np.exp(y)
        sig[t] = v
        v = v * scale
        x[t + 1] = x[t] - .5 * v * v * DT + v * sd * W[t]
        y += -kappa * y * DT + eta * sd * (rho * W[t] + np.sqrt(1 - rho ** 2) * Z[t])
    sig[n] = sched[n - 1] * np.exp(y)
    return x, sig


def schedule(buckets, idx, n):
    out = np.empty(n); a = 0
    for v, b in zip(buckets, idx):
        out[a:b] = v; a = b
    out[a:] = buckets[-1]
    return out


def calibrate(folder, N=30000, seed=11, verbose=True):
    """Fit, grain by grain, the base vol in each period between expiries and three smile parameters."""
    fut, o = load_market(folder)
    rng = np.random.default_rng(seed)
    allday = days(pd.Timestamp("2027-11-26"))
    res, fit = {}, []
    for g in "WCS":
        n = len(allday) - 1
        ex = [np.searchsorted(allday, o[o.contract == c].exp.iloc[0], side="right") - 1 for c in CHAIN[g]]
        m = ex[-1]
        w = rng.standard_normal((n, N // 2)); z = rng.standard_normal((n, N // 2))
        W = np.hstack([w, -w]); Z = np.hstack([z, -z])
        tgt = []
        for c, e in zip(CHAIN[g], ex):
            q = o[o.contract == c]; lo, hi = np.log(.8), np.log(1.75)
            sdv = q.iloc[(q.m.abs()).argmin()].iv * q["T"].iloc[0] ** .5
            ms = np.array([-1.0, -.5, 0, .5, 1.0, 1.5, 2.0]) * sdv
            qs = q.sort_values("m"); ms = ms[(ms > qs.m.min()) & (ms < qs.m.max())]
            tgt.append((c, e, q["T"].iloc[0], ms, np.interp(ms, qs.m, qs.iv)))

        def model_iv(x_e, T, ms):
            S = np.exp(x_e.astype(float)); S /= S.mean(); out = []
            for mm in ms:
                K = np.exp(mm); cp = 1 if mm >= 0 else -1
                p = np.maximum(cp * (S - K), 0).mean() * np.exp(-DISC * T)
                out.append(implied_vol(p, 1, K, T, DISC, cp))
            return np.nan_to_num(np.array(out), nan=1.0)

        def resid(p):
            x, _ = grain_path(W[:m], Z[:m], schedule(np.exp(p[:4]), ex, m), np.exp(p[4]), np.exp(p[5]), np.tanh(p[6]))
            r = [(model_iv(x[e], T, ms) - iv) for c, e, T, ms, iv in tgt]
            return np.concatenate(r) * 100
        atm = [iv[np.argmin(abs(ms))] for _, _, _, ms, iv in tgt]
        p0 = np.r_[np.log(np.array(atm) * .97), np.log(2.0), np.log(1.2), np.arctanh(.5)]
        s = least_squares(resid, p0, diff_step=.02, max_nfev=12)
        p = s.x
        res[g] = dict(vols=np.exp(p[:4]), ends=ex, kappa=float(np.exp(p[4])), eta=float(np.exp(p[5])), rho=float(np.tanh(p[6])))
        x, _ = grain_path(W[:m], Z[:m], schedule(np.exp(p[:4]), ex, m), res[g]["kappa"], res[g]["eta"], res[g]["rho"])
        for c, e, T, ms, iv in tgt:
            for mm, a, b in zip(ms, iv, model_iv(x[e], T, ms)):
                fit.append((g, c, float(np.exp(mm)), a, b))
        if g in NEWCROP:                      # new-crop month: same shocks, damped so its own options reprice
            c = NEWCROP[g]; q = o[o.contract == c].sort_values("m"); T = q["T"].iloc[0]
            e = np.searchsorted(allday, q.exp.iloc[0], side="right") - 1
            ms = np.array([-.5, 0, .5, 1, 1.5, 2]) * np.interp(0, q.m, q.iv) * T ** .5
            iv = np.interp(ms, q.m, q.iv)
            f = lambda k: np.sum((model_iv(grain_path(W[:e], Z[:e], schedule(res[g]["vols"], ex, e), res[g]["kappa"],
                                  res[g]["eta"], res[g]["rho"], k)[0][e], T, ms) - iv)[1:4])
            k = brentq(f, .4, 1.3, xtol=.005); res[g]["newcrop_scale"] = float(k)
            b = model_iv(grain_path(W[:e], Z[:e], schedule(res[g]["vols"], ex, e), res[g]["kappa"], res[g]["eta"],
                         res[g]["rho"], k)[0][e], T, ms)
            fit += [(g, c, float(np.exp(mm)), a, bb) for mm, a, bb in zip(ms, iv, b)]
        if verbose:
            print(g, res[g], "rms vol pts", round(float(np.sqrt(np.mean(s.fun ** 2))), 2))
    return res, pd.DataFrame(fit, columns=["grain", "contract", "strike_to_futures", "market_iv", "model_iv"])


def simulate(par, corr, N, seed, volmult=1.0):
    """Returns dict of (days, paths) float32 arrays: index W, C, S, Cn, Sn (new crop) and vol ratios."""
    d = days(); n = len(d) - 1
    rng = np.random.default_rng(seed); L = np.linalg.cholesky(corr)
    h = N // 2
    e1 = rng.standard_normal((n, h, 3)) @ L.T; e2 = rng.standard_normal((n, h, 3)) @ L.T
    out = {}
    for i, g in enumerate("WCS"):
        W = np.hstack([e1[:, :, i], -e1[:, :, i]]); Z = np.hstack([e2[:, :, i], -e2[:, :, i]])
        q = par[g]; sc = schedule(q["vols"], q["ends"], n) * volmult
        x, sig = grain_path(W, Z, sc, q["kappa"], q["eta"], q["rho"])
        out[g] = np.exp(x); out["v" + g] = smooth(sig / sig[0])
        if g in NEWCROP:
            x2, _ = grain_path(W, Z, sc, q["kappa"], q["eta"], q["rho"], q["newcrop_scale"])
            out[g + "n"] = np.exp(x2)
    return d, out


# ---------------------------------------------------------------- central case: real days, replayed at the option market's size
def market_vols(folder):
    """At-the-money volatility for each expiry and the size of move it implies for each period between expiries."""
    fut, o = load_market(folder); alld = days(pd.Timestamp("2027-11-26")); out, rows = {}, []
    for g in "WCS":
        ends, tv = [], []
        for c in CHAIN[g]:
            q = o[o.contract == c].sort_values("m"); iv = float(np.interp(0, q.m, q.iv))
            e = int(np.searchsorted(alld, q.exp.iloc[0], side="right") - 1)
            ends.append(e); tv.append(iv ** 2 * e / 252); rows.append((g, c, q.exp.iloc[0], fut[c], iv))
        v = np.sqrt(np.diff(np.r_[0, tv]) / (np.diff(np.r_[0, ends]) / 252))
        out[g] = dict(vols=v, ends=ends)
        if g in NEWCROP:
            q = o[o.contract == NEWCROP[g]].sort_values("m"); iv = float(np.interp(0, q.m, q.iv))
            e = int(np.searchsorted(alld, q.exp.iloc[0], side="right") - 1)
            full = np.sum(schedule(v, ends, e) ** 2) / 252
            out[g]["newcrop_scale"] = float(np.sqrt(iv ** 2 * e / 252 / full)); rows.append((g, NEWCROP[g], q.exp.iloc[0], fut[NEWCROP[g]], iv))
    return out, pd.DataFrame(rows, columns=["grain", "contract", "expiry", "settle", "atm_vol"])


def _margin_vol(r, sc):
    """Volatility the exchange would see: half what options price for that date, half the last 20 days' realized. Ratio to today."""
    c = np.cumsum(np.vstack([np.repeat((sc[:1, None] / np.sqrt(252)) ** 2, 21, 0) * np.ones((1, r.shape[1])), r.astype(float) ** 2]), 0)
    rv2 = (c[20:] - c[:-20]) / 20 * 252                            # day 0 .. n
    s = np.r_[sc, sc[-1]][:, None]
    return (np.sqrt(.5 * s ** 2 + .5 * rv2[:len(s)]) / sc[0]).astype(np.float32)


def simulate_replay(mv, hist, N, seed, volmult=1.0, block=10, history_only=False, corr_one=False, corr=None):
    """Blocks of 10 consecutive real days (all three grains together) drawn from the three-year history, rescaled."""
    d = days(); n = len(d) - 1; rng = np.random.default_rng(seed)
    h = hist[["W", "C", "S"]].values; h = h - h.mean(0); sd = h.std(0); z = h / sd
    if corr is not None:                                            # re-mix to a different correlation, keeping the real days
        L0 = np.linalg.cholesky(np.corrcoef(z.T)); z = z @ np.linalg.inv(L0).T @ np.linalg.cholesky(corr).T
    nb = -(-n // block); st = rng.integers(0, len(z) - block + 1, (nb, N))
    out = {}
    idx = (st[:, None, :] + np.arange(block)[None, :, None]).reshape(nb * block, N)[:n]
    for i, g in enumerate("WCS"):
        sc = schedule(mv[g]["vols"], mv[g]["ends"], n) if not history_only else np.full(n, sd[i] * 252 ** .5)
        sc = sc * volmult
        for nm, k in ((g, 1.0),) + (((g + "n", mv[g]["newcrop_scale"] if not history_only else 1.0),) if g in NEWCROP else ()):
            r = (sc[:, None] * k / 252 ** .5 * z[idx, i]).astype(np.float32)
            lr = np.vstack([np.zeros((1, N), np.float32), np.cumsum(r, 0)])
            adj = np.log(np.exp(lr.astype(float)).mean(1, keepdims=True))       # no drift
            out[nm] = np.exp(lr - adj).astype(np.float32)
            if nm == g: out["v" + g] = _margin_vol(r, sc)
    return d, out


def smooth(v, n=20):
    c = np.cumsum(np.vstack([np.ones((n, v.shape[1])), v]), 0); return ((c[n:] - c[:-n]) / n).astype(np.float32)
```

## code/README.txt

[Open the file](output/code/README.txt) · text, 1 KB

```
Seasonal line model: how to rerun it

Needs Python 3 with numpy, pandas, scipy and openpyxl. Put the eight input files in one folder. Keep the trailing slash on the inputs folder.

  python run_all.py        inputs/ work 100000     full simulation, about 25 minutes; writes results.json and smile_fit.csv
  python scenarios.py      inputs/ work            the three severe scenarios
  python make_sample.py    inputs/ work            the 500 paths held in the workbook, and a check against the full run
  python build_workbook.py inputs/ work model.xlsx writes the workbook (open and save it once in Excel so the results are stored)

price_model.py   how prices move: fits to the October 16 options, draws the paths
liquidity.py     the credit agreement: loans, Borrowing Base, Options A, B and C, our own steps, Excess Availability by day
run_all.py       the list of packages (STRUCT) and the what-if runs. Add a line to STRUCT to test another package.

The results folder holds the output of the run used in the memo.
The seeds are fixed, so the same inputs give the same numbers.
A new plan: change the two plan files, rerun all four. A few constants are typed in liquidity.py (price deck, margin rates,
average price of new-crop contracts already written) and need updating with a new settlement date. An optional last argument to build_workbook.py (live.json)
fills in the workbook column of the comparison on the Checks sheet; leave it off and that column is blank.
```

## code/results/live.json

[Open the file](output/code/results/live.json) · JSON data, 1 KB

```
{"Recommended": 0.00816363636363636, "Renewal only": 0.339090909090909, "Kevin: Option A": 0.337376623376623, "All bank, nothing of ours": 0.0913571428571429}
```

## code/results/results.json

[Open the file](output/code/results/results.json) · JSON data, 71 KB

```
{
 "structures": {
  "Renewal only, $130M": {
   "p": 0.37006,
   "p_settled": 0.26828,
   "worst1pct": -47479.125,
   "n": 100000
  },
  "Kevin: Option A to $165M": {
   "p": 0.3528,
   "p_settled": 0.24057,
   "worst1pct": -37397.16796875,
   "n": 100000
  },
  "B only": {
   "p": 0.29879,
   "p_settled": 0.19235,
   "worst1pct": -44867.25,
   "n": 100000
  },
  "C only": {
   "p": 0.17564,
   "p_settled": 0.12059,
   "worst1pct": -37479.125,
   "n": 100000
  },
  "A to $165M + B": {
   "p": 0.27496,
   "p_settled": 0.14878,
   "worst1pct": -27390.56640625,
   "n": 100000
  },
  "A to $155M + C": {
   "p": 0.16219,
   "p_settled": 0.09908,
   "worst1pct": -28327.0390625,
   "n": 100000
  },
  "B + C": {
   "p": 0.11484,
   "p_settled": 0.08088,
   "worst1pct": -34867.25,
   "n": 100000
  },
  "A to $155M + B + C (all the bank offers)": {
   "p": 0.09134,
   "p_settled": 0.04529,
   "worst1pct": -19428.1171875,
   "n": 100000
  },
  "Own steps only (no bank change)": {
   "p": 0.12714,
   "p_settled": 0.07177,
   "worst1pct": -8548.7568359375,
   "n": 100000
  },
  "All bank + 2.5M presale": {
   "p": 0.0462,
   "p_settled": 0.02239,
   "worst1pct": -10815.775390625,
   "n": 100000
  },
  "All bank + presale + 8.0M limit": {
   "p": 0.02411,
   "p_settled": 0.00982,
   "worst1pct": -648.137451171875,
   "n": 100000
  },
  "All bank + presale + limit + stop": {
   "p": 0.01837,
   "p_settled": 0.00688,
   "worst1pct": 1917.19140625,
   "n": 100000
  },
  "Recommended": {
   "p": 0.00643,
   "p_settled": 0.0029,
   "worst1pct": 6593.029296875,
   "n": 100000
  },
  "Recommended, plan volume 11.0M": {
   "p": 0.01182,
   "p_settled": 0.00507,
   "worst1pct": 4319.66162109375,
   "n": 100000
  },
  "Recommended without A": {
   "p": 0.02123,
   "p_settled": 0.01917,
   "worst1pct": -1818.219482421875,
   "n": 100000
  },
  "Recommended, A to $145M": {
   "p": 0.00882,
   "p_settled": 0.0059,
   "worst1pct": 5535.1767578125,
   "n": 100000
  },
  "Recommended without B": {
   "p": 0.02868,
   "p_settled": 0.01103,
   "worst1pct": 124.33515930175781,
   "n": 100000
  },
  "Recommended without C (A to $165M)": {
   "p": 0.03794,
   "p_settled": 0.00681,
   "worst1pct": 1455.34521484375,
   "n": 100000
  },
  "Recommended without presale": {
   "p": 0.03414,
   "p_settled": 0.01155,
   "worst1pct": -1170.6522216796875,
   "n": 100000
  },
  "Recommended without limit or stop": {
   "p": 0.02628,
   "p_settled": 0.01375,
   "worst1pct": -2800.20751953125,
   "n": 100000
  },
  "No calls, no stop, limit 6.0M": {
   "p": 0.00928,
   "p_settled": 0.00382,
   "worst1pct": 5383.708984375,
   "n": 100000
  },
  "Cheaper: no calls, limit 6.0M and stop": {
   "p": 0.0086,
   "p_settled": 0.0034,
   "worst1pct": 5749.72412109375,
   "n": 100000
  }
 },
 "detail": {
  "Renewal only, $130M": {
   "first": {
    "2026-12": 0.022825,
    "2027-01": 0.03705,
    "2027-02": 0.014125,
    "2027-03": 0.0461,
    "2027-04": 0.0986,
    "2027-05": 0.086825,
    "2027-06": 0.047375,
    "2027-07": 0.00785,
    "2027-08": 0.00715
   },
   "commit": 0.06425,
   "base": 0.30365,
   "worst_day": 0.123325,
   "worst_day_date": "2027-06-11",
   "avg_turned_away": 0.0,
   "peak_loan": [
    93181.2578125,
    124355.40390625,
    170053.7875000002
   ],
   "wheat_at_breach": [
    1.105176329612732,
    1.2692468166351318,
    1.4353287816047668
   ],
   "pre_dec": 0.0078,
   "c_draw": 0.0,
   "ea_pct": [
    [
     40391.265625,
     35220.53515625,
     34928.9765625,
     34418.86328125,
     33874.28515625,
     33377.94140625,
     31980.296875,
     31981.19921875,
     31427.98046875,
     30994.4375,
     30293.71875,
     29754.157421875,
     29366.213046875,
     28745.23015625,
     28353.018203125,
     28052.933046875,
     26738.06484375,
     26503.79265625,
     26130.6278125,
     25622.18765625,
     25164.10546875,
     22798.67734375,
     21039.447109375,
     18298.768828125,
     15573.074375000002,
     11757.196953125,
     11268.92640625,
     10711.423359375,
     9941.465625,
     9579.344843750001,
     9563.432734375,
     8748.610234375,
     8926.14625,
     7765.149765625,
     6893.240703125,
     7523.3346875,
     6736.547734375,
     6744.13421875,
     6287.513671875,
     5860.03359375,
     6042.248984375,
     5960.50828125,
     5530.5746875,
     5654.837890625,
     4947.244375,
     4989.941562500001,
     5044.97921875,
     4568.403671875,
     3715.774765625001,
     4840.4918750000015,
     4193.4153125,
     4095.20859375,
     3364.8505468750004,
     -564.134609375,
     -2037.8212499999997,
     -3930.02203125,
     -5723.789218749999,
     -8089.43046875,
     -8410.17734375,
     -8107.558125,
     -8669.08921875,
     -9495.4859375,
     -9674.3359375,
     -7244.527812499997,
     -7495.80515625,
     -7167.324375,
     -6697.548906249999,
     -4952.530624999999,
     -4485.9262499999995,
     -4202.8796875,
     -3421.677343749999,
     -2920.729531249999,
     -604.4118749999998,
     133.98289062500024,
     697.1685156250002,
     1755.4603906250004,
     3003.5279687500015,
     943.5911718750001,
     571.8520312500001,
     -334.5776562499991,
     -1673.1440624999984,
     -2425.152187499999,
     345.174609375,
     1309.6010937500002,
     1040.7989843750001,
     543.8720312500001,
     734.0867968750001,
     790.9282031250001,
     1101.589921875,
     554.3746875,
     237.0106250000007,
     1860.623984375,
     2405.8809375000005,
     2080.6103125,
     1533.2131250000002,
     2000.7828906250002,
     2259.921250000001,
     2074.355546875,
     1917.969296875,
     2270.19828125,
     2454.61125,
     2341.851796875,
     1013.5622656250004,
     1028.001171875,
     462.48820312500027,
     234.10820312500007,
     161.5688281250002,
     -178.66765624999988,
     -663.7900781249999,
     -854.3022656249998,
     -1975.0559374999993,
     -2243.4931249999995,
     -3483.638671875,
     -3839.9870312499993,
     -4392.65734375,
     -5018.212187499999,
     -6267.481640625,
     -5533.776718749999,
     -5708.859921875,
     -6296.05328125,
     -7358.560234375,
     -7413.023671875,
     -7489.54296875,
     -8391.7178125,
     -8285.3353125,
     -8948.59,
     -9418.23265625,
     -9629.417734375,
     -9805.681874999998,
     -11877.954375,
     -11263.838515624999,
     -11725.4946875,
     -12006.283515625,
     -12277.864609375,
     -12430.456171875,
     -13567.550078125,
     -13628.4753125,
     -14364.992734375,
     -15097.186875,
     -15751.752812499999,
     -16493.3921875,
     -16789.336171875,
     -15808.624375,
     -16791.87859375,
     -17688.020859375,
     -17119.382890625,
     -16822.642890625,
     -17417.87390625,
     -17906.465859375,
     -18473.54703125,
     -18660.02671875,
     -18635.853359375,
     -19065.537734375,
     -19360.474140625,
     -19442.159609374998,
     -19839.281328125,
     -20761.8443359375,
     -21066.027109375,
     -21012.918203125,
     -21753.660078124998,
     -21332.443359375,
     -21806.7565625,
     -22166.7525,
     -22331.3610546875,
     -21895.54578125,
     -22733.825546875,
     -21390.656484375,
     -21717.86125,
     -18369.6796875,
     -18265.085703125,
     -17591.879453125,
     -17647.75109375,
     -16522.343046874998,
     -12745.7225,
     -12865.568515625,
     -12367.936249999999,
     -11922.113359375,
     -11339.878984374998,
     -9939.756953125,
     -11683.477499999999,
     -12845.289218749998,
     -14239.30140625,
     -21469.4721875,
     -25693.695625,
     -28630.7546875,
     -31251.476875,
     -35409.54171875,
     -32209.482031249998,
     -31545.001874999998,
     -30669.950625,
     -30345.559687499997,
     -29163.497499999998,
     -28199.29578125,
     -27856.7821875,
     -28130.828124999996,
     -27928.87828125,
     -27256.769375,
     -24961.704843749998,
     -24962.6853125,
     -24750.06140625,
     -24247.13375,
     -23400.56921875,
     -22592.40875,
     -21526.4621875,
     -21864.102968749998,
     -21056.19515625,
     -20390.224531249998,
     -20453.6196875,
     -20442.26390625,
     -21668.1925,
     -20920.2921875,
     -21033.247812499998,
     -17203.92609375,
     -15875.253437499998,
     -14512.904999999997,
     -13402.358125,
     -12055.513593749998,
     -11216.438437499999,
     -11514.337265625
    ],
    [
     40391.265625,
     36627.29296875,
     36355.63671875,
     36026.83203125,
     35398.1640625,
     35282.0078125,
     34070.796875,
     33621.21484375,
     33244.953125,
     32941.7265625,
     32467.06640625,
     31809.64921875,
     31549.057421875,
     31063.81015625,
     30689.02421875,
     30370.906640625,
     29527.499609375,
     29159.416796875,
     28867.34453125,
     28522.11796875,
     28141.046875,
     26751.84140625,
     26346.006640625,
     25394.740234375,
     24116.25859375,
     21587.30546875,
     21286.877734375,
     21068.321484375,
     20766.0390625,
     20685.720703125,
     20519.350000000002,
     20306.41953125,
     20297.118359375,
     20034.365234375,
     19769.214453125,
     20286.852734375,
     19971.2,
     19886.412890625,
     19822.187890625002,
     19671.463671875,
     20151.088671875,
     20124.78671875,
     19984.348046875,
     19938.5125,
     19744.475390625,
     20013.622265625,
     19624.133984375,
     19570.135546875,
     19615.334375,
     19930.291406250002,
     19777.7578125,
     19766.559375,
     19471.777734375,
     16248.771875,
     14726.166015625,
     13119.94375,
     11126.347265625001,
     9507.856640625,
     9484.940234375,
     9143.078125,
     8734.572265625,
     8472.983203125,
     8366.800000000001,
     11115.540234375001,
     11568.11484375,
     11877.678515625,
     12149.434375,
     13689.403515625001,
     14337.69296875,
     14586.69609375,
     15151.084765625,
     15374.82265625,
     18009.019921875002,
     18495.11484375,
     19075.516015625002,
     19195.521875,
     19572.093359375,
     17114.187109375,
     16072.9328125,
     14867.50625,
     13955.353125,
     12950.9109375,
     13680.21015625,
     13540.170703125,
     13604.003125,
     12698.550390625,
     12678.518359375,
     12074.219140625,
     11980.795703125,
     11523.85703125,
     11288.57265625,
     11765.491796875,
     11559.112890625,
     11361.290625,
     11314.360546875001,
     11425.192578125,
     11431.223828125001,
     11356.196875,
     11355.304296875,
     11200.75390625,
     10887.831640625,
     10583.71640625,
     10333.826171875,
     10007.1375,
     9620.866015625,
     9216.85390625,
     9288.87890625,
     9061.681640625,
     8933.999609375,
     8655.303125,
     7731.499609375,
     6917.122265625,
     6284.3875,
     6038.32421875,
     5145.7890625,
     5124.941796875,
     4864.499609375,
     4589.690234375001,
     4587.6578125000015,
     4656.626562500001,
     3870.9789062500004,
     3753.040625,
     3087.506640625001,
     2804.9613281250004,
     2624.0468750000005,
     2763.1640625,
     2425.3953125000003,
     2278.130859375001,
     2102.969921875,
     1048.2371093750014,
     1229.5503906250003,
     1221.086718750001,
     915.5828125000008,
     895.8023437500001,
     509.5578125000004,
     250.83476562500132,
     -537.0429687499997,
     -768.82734375,
     -1283.5070312499995,
     -1745.9390624999999,
     -1503.6890624999996,
     -2001.5605468749986,
     -1937.8710937499998,
     -2139.9210937499993,
     -2548.680078124998,
     -2345.36015625,
     -2631.805468749999,
     -3108.2958984375,
     -3098.745703125,
     -3371.6619140625,
     -2990.7656249999995,
     -3191.236328125,
     -3707.5193359375,
     -4089.0714843749997,
     -4233.3765625,
     -3949.812890625,
     -4122.401953125,
     -4258.7892578125,
     -4883.351757812499,
     -4683.180468749999,
     -5089.441015625,
     -4808.669140625,
     -5162.126953125,
     -5311.712109374999,
     -4874.231640624999,
     -5143.3654296875,
     -5181.765625,

… (the rest is in the original file)
```

## code/results/scenarios.json

[Open the file](output/code/results/scenarios.json) · JSON data, 99 KB

```
{
 "1. Spring wheat spike": {
  "text": "Wheat up 60% in three weeks from February 22, corn up 20%, soybeans up 15%. Prices stay there until June. Exchange raises margins again on top of price. Members write 1.7 million bushels over plan while it happens, as in spring 2022.",
  "rows": {
   "Renewal only, $130M": {
    "low": -9034.5078125,
    "date": "2027-04-16",
    "first": "2027-03-09",
    "days": 79,
    "loan": 122406.84375,
    "side": "Borrowing Base",
    "fwd": 27064.78515625,
    "B": 0.0,
    "turned": -1700.0,
    "calls": 0.0
   },
   "Kevin: Option A to $165M": {
    "low": -9034.5078125,
    "date": "2027-04-16",
    "first": "2027-03-09",
    "days": 78,
    "loan": 122406.84375,
    "side": "Borrowing Base",
    "fwd": 27064.78515625,
    "B": 0.0,
    "turned": -1700.0,
    "calls": 0.0
   },
   "All the bank offers, nothing on our side": {
    "low": 4854.96875,
    "date": "2027-03-15",
    "first": "2027-03-15",
    "days": 1,
    "loan": 112406.84375,
    "side": "Borrowing Base",
    "fwd": 23980.6640625,
    "B": 2272.92578125,
    "turned": -1700.0,
    "calls": 0.0
   },
   "Recommended": {
    "low": 16763.90625,
    "date": "2027-03-31",
    "first": null,
    "days": 0,
    "loan": 90704.4765625,
    "side": "Borrowing Base",
    "fwd": 16870.6484375,
    "B": 1066.673828125,
    "turned": 3790.066666666665,
    "calls": 3366.228271484375
   }
  },
  "path": {
   "Renewal only, $130M": [
    40391.265625,
    39541.0703125,
    39405.734375,
    39173.890625,
    38942.05078125,
    38710.203125,
    37810.171875,
    37636.49609375,
    37367.265625,
    37098.0546875,
    36828.82421875,
    36082.9765625,
    35942.265625,
    35718.32421875,
    35494.40625,
    35270.4765625,
    34565.2265625,
    34428.0078125,
    34215.671875,
    34003.34375,
    33791.0,
    32614.6328125,
    32383.90625,
    32036.6328125,
    31689.3359375,
    31342.0703125,
    31462.2109375,
    31404.8828125,
    31399.40625,
    31416.1796875,
    31345.921875,
    31313.6015625,
    31297.3828125,
    31281.1640625,
    31264.9453125,
    31398.578125,
    31379.0859375,
    31403.4140625,
    31427.765625,
    31452.1171875,
    31510.234375,
    31502.8984375,
    31517.6171875,
    31532.328125,
    31547.0625,
    31656.5390625,
    31669.7578125,
    31700.8828125,
    31732.015625,
    31819.8125,
    31802.9765625,
    31811.75,
    31820.5390625,
    31954.2109375,
    31918.1640625,
    31937.1328125,
    31956.125,
    31975.078125,
    31956.390625,
    31917.390625,
    31904.1796875,
    31890.9921875,
    31877.78125,
    32250.125,
    32200.09375,
    32259.0546875,
    32318.015625,
    32507.4140625,
    32498.546875,
    32543.125,
    32587.6953125,
    32632.2421875,
    33000.09375,
    33003.9765625,
    33091.7109375,
    33179.4453125,
    33267.1875,
    30426.7578125,
    29423.03125,
    28465.328125,
    27507.640625,
    26549.9375,
    26864.5078125,
    26792.25,
    26836.703125,
    26881.171875,
    26514.765625,
    22318.7265625,
    20739.5078125,
    19071.1640625,
    17309.8125,
    15879.71875,
    14072.7265625,
    12215.90625,
    10249.25,
    8168.0625,
    6221.0234375,
    3801.09375,
    1320.7890625,
    -1305.1171875,
    -4082.8984375,
    -7417.9609375,
    -3286.375,
    -3653.859375,
    -4016.140625,
    -4373.171875,
    -4441.8671875,
    -4690.0703125,
    -4853.2265625,
    -5001.375,
    -6043.0625,
    -6749.453125,
    -7272.3125,
    -7779.515625,
    -8270.8671875,
    -8116.03125,
    -8213.953125,
    -8213.34375,
    -8195.8515625,
    -8161.34375,
    -8437.5703125,
    -8664.03125,
    -8787.578125,
    -8911.0546875,
    -9034.5078125,
    -8800.046875,
    -8810.0390625,
    -8751.09375,
    -8692.09375,
    -8682.6796875,
    -8334.1640625,
    -8337.6953125,
    -8252.53125,
    -8167.3359375,
    -8082.1171875,
    -8248.6953125,
    -8496.4296875,
    -8584.9296875,
    -8673.4375,
    -8761.9453125,
    -8415.3671875,
    -8415.140625,
    -8331.3671875,
    -8247.5859375,
    -8163.7890625,
    -7906.2734375,
    -7926.5546875,
    -7869.40625,
    -7812.265625,
    -7755.1171875,
    -7508.8125,
    -7521.7890625,
    -7465.328125,
    -7408.8671875,
    -7352.3984375,
    -6780.9140625,
    -6803.6015625,
    -6696.8046875,
    -6590.01953125,
    -6353.83203125,
    -6397.4765625,
    -6356.10546875,
    -6314.71484375,
    -6273.33984375,
    -5398.984375,
    -5136.8828125,
    -4849.8671875,
    -4562.2734375,
    -2293.984375,
    -1011.5625,
    -102.8515625,
    781.9765625,
    1643.03125,
    3736.8125,
    4316.0546875,
    5080.078125,
    5819.1328125,
    6533.4921875,
    8367.0859375,
    8738.3515625,
    9279.921875,
    9804.7890625,
    9870.828125,
    9263.640625,
    7527.7890625,
    5804.28125,
    4093.15625,
    6211.28125,
    7325.1640625,
    8429.59375,
    9524.640625,
    10610.328125,
    12480.5703125,
    13498.4609375,
    13781.890625,
    14019.1328125,
    14255.984375,
    14839.875,
    15016.6484375,
    15277.125,
    15537.078125,
    15796.4453125,
    16195.5234375,
    16378.2734375,
    16603.7734375,
    16828.8515625,
    17053.5703125,
    17458.28125,
    17617.53125,
    17831.3671875,
    18044.828125,
    18257.9453125,
    19108.6015625,
    19293.1484375,
    19613.1796875,
    19931.96875,
    20249.59375,
    20503.9609375,
    20653.0859375
   ],
   "Kevin: Option A to $165M": [
    40391.265625,
    39541.0703125,
    39405.734375,
    39173.890625,
    38942.05078125,
    38710.203125,
    37810.171875,
    37636.49609375,
    37367.265625,
    37098.0546875,
    36828.82421875,
    36082.9765625,
    35942.265625,
    35718.32421875,
    35494.40625,
    35270.4765625,
    34565.2265625,
    34428.0078125,
    34215.671875,
    34003.34375,
    33791.0,
    32614.6328125,
    32383.90625,
    32036.6328125,
    31689.3359375,
    31342.0703125,
    31462.2109375,
    31404.8828125,
    31399.40625,
    31416.1796875,
    31345.921875,
    31313.6015625,
    31297.3828125,
    31281.1640625,
    31264.9453125,
    31398.578125,
    31379.0859375,
    31403.4140625,
    31427.765625,
    31452.1171875,
    31510.234375,
    31502.8984375,
    31517.6171875,
    31532.328125,
    31547.0625,
    31656.5390625,
    31669.7578125,
    31700.8828125,
    31732.015625,
    31819.8125,
    31802.9765625,
    31811.75,
    31820.5390625,
    31954.2109375,
    31918.1640625,
    31937.1328125,
    31956.125,
    31975.078125,
    31956.390625,
    31917.390625,
    31904.1796875,
    31890.9921875,
    31877.78125,
    32250.125,
    32200.09375,
    32259.0546875,
    32318.015625,
    32507.4140625,
    32498.546875,
    32543.125,
    32587.6953125,
    32632.2421875,
    33000.09375,
    33003.9765625,
    33091.7109375,
    33179.4453125,
    33267.1875,
    30426.7578125,
    29423.03125,
    28465.328125,
    27507.640625,
    26549.9375,
    26864.5078125,
    26792.25,
    26836.703125,
    26881.171875,
    26514.765625,
    22318.7265625,
    20739.5078125,
    19071.1640625,
    17309.8125,
    15879.71875,
    14072.7265625,
    12215.90625,
    10249.25,
    8168.0625,
    6221.0234375,
    3801.09375,
    1320.7890625,
    -1305.1171875,
    -4082.8984375,
    -7417.9609375,
    -3286.375,
    -3653.859375,
    -4016.140625,
    -4373.171875,
    -4441.8671875,
    -4690.0703125,
    -4853.2265625,
    -5001.375,
    -6043.0625,
    -6749.453125,
    -7272.3125,
    -7779.515625,
    -8270.8671875,
    -8116.03125,
    -8213.953125,
    -8213.34375,
    -8195.8515625,
    -8161.34375,
    -8437.5703125,
    -8664.03125,
    -8787.578125,
    -8911.0546875,
    -9034.5078125,
    -8800.046875,
    -8810.0390625,
    -8751.09375,
    -8692.09375,
    -8682.6796875,
    -8334.1640625,
    -8337.6953125,
    -8252.53125,
    -8167.3359375,
    -8082.1171875,
    -8248.6953125,
    -8496.4296875,
    -8584.9296875,
    -8673.4375,
    -8761.9453125,
    -8415.3671875,
    -8415.140625,
    -8331.3671875,
    -8247.5859375,
    -8163.7890625,
    -7906.2734375,
    -7926.5546875,
    -7869.40625,
    -7812.265625,
    -7755.1171875,
    -7508.8125,
    -7521.7890625,
    -7465.328125,
    -7408.8671875,
    -7352.3984375,
    -6780.9140625,
    -6803.6015625,
    -6696.8046875,
    -6590.01953125,
    -6353.83203125,
    -6397.4765625,
    -6356.10546875,
    -6314.71484375,
    -6273.33984375,
    -5398.984375,
    -5136.8828125,
    -4849.8671875,
    -4562.2734375,
    -2293.984375,
    -1011.5625,
    -102.8515625,
    781.9765625,
    1643.03125,
    3736.8125,
    4316.0546875,
    5080.078125,
    5819.1328125,
    6533.4921875,
    8367.0859375,
    8738.3515625,
    9279.921875,
    9804.7890625,
    9870.828125,
    10189.5234375,
    10391.3984375,
    10587.953125,
    10779.234375,
    11816.375,
    11977.3359375,
    12314.25,
    12644.9375,
    12969.34375,
    13348.859375,
    13544.2421875,
    13781.890625,
    14019.1328125,
    14255.984375,
    14839.875,
    15016.6484375,
    15277.125,
    15537.078125,
    15796.4453125,
    16195.5234375,
    16378.2734375,
    16603.7734375,
    16828.8515625,
    17053.5703125,
    17458.28125,
    17617.53125,
    17831.3671875,
    18044.828125,
    18257.9453125,
    19108.6015625,
    19293.1484375,
    19613.1796875,
    19931.96875,
    20249.59375,
    20503.9609375,
    20653.0859375
   ],
   "All the bank offers, nothing on our side": [
    46322.125,
    45646.9140625,
    45579.3203125,
    45415.22265625,
    45251.125,
    45087.0234375,
    44360.54296875,
    44254.24609375,
    44052.390625,
    43850.5546875,
    43648.703125,
    43055.6640625,
    42975.3046875,
    42811.71875,
    42648.15234375,
    42484.5703125,
    41918.64453125,
    41837.27734375,
    41680.796875,
    41524.3203125,
    41367.83203125,
    40399.9921875,
    40248.296875,
    39980.0625,
    39711.8046875,
    39443.5703125,
    39494.953125,
    39426.515625,
    39409.9296875,
    39386.765625,
    39303.6953125,
    39276.4375,
    39265.2734375,
    39254.1171875,
    39242.9609375,
    39317.40625,
    39287.4609375,
    39301.328125,
    39315.2265625,
    39329.1171875,
    39364.359375,
    39358.6640625,
    39375.0234375,
    39391.3828125,
    39407.7578125,
    39504.8984375,
    39525.6640625,
    39564.34375,
    39603.0234375,
    39670.4921875,
    39661.7890625,
    39678.6875,
    39695.609375,
    39827.1171875,
    39792.9453125,
    39813.7890625,
    39834.65625,
    39855.484375,
    39821.59375,
    39796.03125,
    39796.2578125,
    39796.5,
    39796.7265625,
    40042.453125,
    39986.8984375,
    40040.3359375,
    40093.7734375,
    40221.921875,
    40211.140625,
    40253.8046875,
    40296.4609375,
    40339.1015625,
    40646.953125,
    40631.984375,
    40700.875,
    40769.7578125,
    40838.65234375,
    37949.25,
    36947.703125,
    35992.171875,
    35036.6640625,
    34081.140625,
    34257.6171875,
    34176.9609375,
    34213.015625,
    34249.08984375,
    33813.1484375,
    31020.9609375,
    30848.6484375,
    29180.3046875,
    27418.953125,
    28152.640625,
    26345.65625,
    24488.828125,
    22522.171875,
    20440.984375,
    18493.953125,
    16074.015625,
    13593.71875,
    10967.8046875,
    8190.03125,
    4854.96875,
    8986.5546875,
    8619.0703125,
    8256.78125,
    7899.7578125,
    7831.0625,
    7582.8515625,
    7419.703125,
    7271.546875,
    6229.859375,
    5523.46875,
    5000.6171875,
    14220.484375,
    13729.1328125,
    13883.96875,
    13786.046875,
    13786.65625,
    13804.1484375,
    13838.65625,
    13562.4296875,
    13335.96875,
    13212.421875,
    13088.9453125,
    12965.4921875,
    13199.953125,
    13189.9609375,
    13248.90625,
    13307.90625,
    13317.3203125,
    13665.8359375,
    13662.3046875,
    13747.46875,
    13832.6640625,
    13917.8828125,
    13751.3046875,
    13503.5703125,
    13415.0703125,
    13326.5625,
    13238.0546875,

… (the rest is in the original file)
```

## code/results/smile\_fit.csv

[Open the file](output/code/results/smile_fit.csv) · CSV table, 6 KB

| grain | contract | strike\_to\_futures | market\_iv | model\_iv |
|---|---|---|---|---|
| W | KEZ26 | 0.9159005629390533 | 0.2653049948493951 | 0.2667733092047816 |
| W | KEZ26 | 0.95702693950539 | 0.27353025157931177 | 0.2722433251389819 |
| W | KEZ26 | 1.0 | 0.2850326437682608 | 0.28467510317268907 |
| W | KEZ26 | 1.0449026654535132 | 0.30141541262742433 | 0.3025263232980438 |
| W | KEZ26 | 1.0918215802718563 | 0.32206635444589987 | 0.3232142526979384 |
| W | KEZ26 | 1.1408472794257296 | 0.346030270073002 | 0.34669069557002363 |
| W | KEZ26 | 1.1920743631473336 | 0.3735683372537063 | 0.3710604573129091 |
| W | KEH27 | 0.8382946059042802 | 0.2792671612721955 | 0.28007431719399306 |
| W | KEH27 | 0.9155842975413461 | 0.2876123631515444 | 0.28381559237162035 |
| W | KEH27 | 1.0 | 0.30015875090921645 | 0.29728609187118904 |
| W | KEH27 | 1.092198722373613 | 0.3176703269608547 | 0.3182765079874876 |
| W | KEH27 | 1.1928980491545522 | 0.3390872743900824 | 0.34291610482261936 |
| W | KEH27 | 1.3028817252085771 | 0.36467860239256383 | 0.36813195880664534 |
| W | KEH27 | 1.4230057556767366 | 0.39662618413608663 | 0.39421004407793037 |
| W | KEK27 | 0.798696004438179 | 0.2899278258327031 | 0.29213913424351695 |
| W | KEK27 | 0.8936979380294995 | 0.2989526940020547 | 0.29653728309252286 |
| W | KEK27 | 1.0 | 0.312665944475686 | 0.31033144709844407 |
| W | KEK27 | 1.1189462987963072 | 0.3301894003630116 | 0.3314075343241544 |
| W | KEK27 | 1.252040819589955 | 0.3525302873030519 | 0.3555387291937776 |
| W | KEK27 | 1.4009664410220752 | 0.3796831399620086 | 0.3812730107361008 |
| W | KEK27 | 1.5676062139194862 | 0.4109405012828952 | 0.4078433006075826 |
| W | KEN27 | 0.7625651646151945 | 0.3018295309105292 | 0.30429254598967453 |
| W | KEN27 | 0.8732497721815875 | 0.3116217101699096 | 0.31008311769063956 |
| W | KEN27 | 1.0 | 0.3266290532575412 | 0.3247230278414371 |
| W | KEN27 | 1.145147736485244 | 0.3441129416013679 | 0.3454893439017443 |
| W | KEN27 | 1.311363338377278 | 0.36799990206668853 | 0.3705938560763229 |
| W | KEN27 | 1.501704758652473 | 0.39640778552703965 | 0.3977073511387863 |
| W | KEN27 | 1.7196738052399991 | 0.4292801695815233 | 0.4252513727355688 |
| C | ZCZ26 | 0.9296735799116429 | 0.2192837958786893 | 0.22161470396186903 |
| C | ZCZ26 | 0.9641958203143399 | 0.22528053100778786 | 0.22430610599160172 |
| C | ZCZ26 | 1.0 | 0.23457436561952597 | 0.23407814425377604 |
| C | ZCZ26 | 1.0371337221457644 | 0.24777880929295926 | 0.2490582893778659 |
| C | ZCZ26 | 1.0756463576119275 | 0.2651903686362855 | 0.2665523395341907 |
| C | ZCZ26 | 1.1155891105825924 | 0.2884054898772967 | 0.286255621631526 |
| C | ZCZ26 | 1.1570150866438067 | 0.3077281838998821 | 0.3067604089813221 |
| C | ZCH27 | 0.8610296850855604 | 0.23807780298127926 | 0.23750348369300542 |
| C | ZCH27 | 0.9279168524633877 | 0.2440379788852335 | 0.24018307548911702 |
| C | ZCH27 | 1.0 | 0.25578577024595367 | 0.2523277252361856 |
| C | ZCH27 | 1.0776827658052006 | 0.270415521238993 | 0.2707060793099976 |
| C | ZCH27 | 1.161400143713547 | 0.2881553026547113 | 0.2916859836167157 |
| C | ZCH27 | 1.2516209190837728 | 0.3109692057824337 | 0.31363702173664065 |
| C | ZCH27 | 1.3488502938178477 | 0.3351957666595763 | 0.3355962826085265 |
| C | ZCK27 | 0.8217792002244078 | 0.25352330699785264 | 0.2543560702484405 |
| C | ZCK27 | 0.9065203804793402 | 0.26083738770177584 | 0.25792721740403973 |
| C | ZCK27 | 1.0 | 0.27324048185421723 | 0.2703759530377674 |
| C | ZCK27 | 1.103119159297037 | 0.28760240645357227 | 0.28860508617581077 |
| C | ZCK27 | 1.2168718796082019 | 0.30734041001370116 | 0.3113097756247902 |
| C | ZCK27 | 1.3423546848056052 | 0.3317473530557358 | 0.3343683509573623 |
| C | ZCK27 | 1.4807771713811984 | 0.35880780771009896 | 0.3566513332084403 |
| C | ZCN27 | 0.7810100147126633 | 0.2735861308921468 | 0.27798368208574 |
| C | ZCN27 | 0.8837477098768988 | 0.2830133129376918 | 0.28234457807589103 |
| C | ZCN27 | 1.0 | 0.2966898218576072 | 0.29514315765445415 |
| C | ZCN27 | 1.131544657851837 | 0.3125580614685021 | 0.3139976868929916 |
| C | ZCN27 | 1.280393312713031 | 0.3337171606721305 | 0.3370795180796147 |
| C | ZCN27 | 1.4488222129496469 | 0.35997684182843365 | 0.3605719800080175 |
| C | ZCN27 | 1.6394070352402494 | 0.39095102001999543 | 0.3837237406646138 |
| C | ZCZ27 | 0.87324039463135 | 0.24472956217654993 | 0.24659199181202493 |
| C | ZCZ27 | 1.0 | 0.2570366037990453 | 0.25658158483339244 |
| C | ZCZ27 | 1.1451600339928885 | 0.27091929971113565 | 0.2715621073266044 |

… (37 more rows in the original file)

## code/run\_all.py

[Open the file](output/code/run_all.py) · Python code, 7 KB

```
"""
Runs everything and writes results.json plus the path sample used by the workbook.
    python run_all.py <inputs folder> <output folder> [paths]
Takes about 25 minutes at 100,000 paths on one core. Fixed seeds, so a rerun gives the same numbers.
"""
import sys, json, numpy as np, pandas as pd
from dataclasses import replace
import price_model as pm, liquidity as lq
from liquidity import Policy

INP, OUT = sys.argv[1], sys.argv[2]
NP = int(sys.argv[3]) if len(sys.argv) > 3 else 100000
CH = 20000
hist = pm.history(INP); mv, voltab = pm.market_vols(INP); fut, opts = pm.load_market(INP)
d = pm.days(); book = lq.Book(INP, d); T = book.term
q = opts[opts.contract == "KEN27"].sort_values("m"); tt = q["T"].iloc[0]; CURVE = ((q.m / np.sqrt(tt)).values, q.iv.values)


def call(K, budget):
    s = pd.read_csv(INP + "settlements_20261016.csv")
    p = s[(s.contract == "KEN27") & (s.type == "CALL") & (s.strike_cents == K)].settle_cents.iloc[0] / 100
    return (K / 100, int(budget / (5 * p)), p, CURVE)


C8 = call(800, 398)                                          # leaves a little of the $400,000 for commissions
BASE = Policy("Renewal only, $130M")
BANK = Policy("A to $155M + B + C", commitment=155000, optB=True, optC=10000)
REC = replace(BANK, name="Recommended", presale=2500, wheat_cap=8000, stop_at=25000, calls=C8)
STRUCT = {
    "Renewal only, $130M": BASE,
    "Kevin: Option A to $165M": Policy(commitment=165000),
    "B only": Policy(optB=True),
    "C only": Policy(optC=10000),
    "A to $165M + B": Policy(commitment=165000, optB=True),
    "A to $155M + C": Policy(commitment=155000, optC=10000),
    "B + C": Policy(optB=True, optC=10000),
    "A to $155M + B + C (all the bank offers)": BANK,
    "Own steps only (no bank change)": Policy(presale=2500, wheat_cap=8000, stop_at=25000, calls=C8),
    "All bank + 2.5M presale": replace(BANK, presale=2500),
    "All bank + presale + 8.0M limit": replace(BANK, presale=2500, wheat_cap=8000),
    "All bank + presale + limit + stop": replace(BANK, presale=2500, wheat_cap=8000, stop_at=25000),
    "Recommended": REC,
    "Recommended, plan volume 11.0M": replace(REC, wheat_cap=11000),
    "Recommended without A": replace(REC, commitment=130000),
    "Recommended, A to $145M": replace(REC, commitment=145000),
    "Recommended without B": replace(REC, optB=False),
    "Recommended without C (A to $165M)": replace(REC, optC=0., commitment=165000),
    "Recommended without presale": replace(REC, presale=0.),
    "Recommended without limit or stop": replace(REC, wheat_cap=11000, stop_at=0.),
    "No calls, no stop, limit 6.0M": replace(BANK, presale=2500, wheat_cap=6000),
    "Cheaper: no calls, limit 6.0M and stop": replace(REC, calls=(), wheat_cap=6000),
}


def chunks(kind, n=NP, **kw):
    for i in range(-(-n // CH)):
        yield pm.simulate_replay(mv, hist, CH, 1000 + i, **kw)[1] if kind == "replay" else pm.simulate(kw["par"], kw["corr"], CH, 1000 + i)[1]


def prob(pols, kind="replay", n=NP, **kw):
    acc = {k: [0, 0, []] for k in pols}; N = 0
    for R in chunks(kind, n, **kw):
        N += CH
        for k, p in pols.items():
            for j, tm in enumerate((True, False)):
                m = lq.evaluate(book, R, replace(p, timing=tm)); acc[k][j] += int((m < p.minexc).sum())
                if tm: acc[k][2].append(m)
    return {k: dict(p=v[0] / N, p_settled=v[1] / N, worst1pct=float(np.percentile(np.concatenate(v[2]), 1)), n=N) for k, v in acc.items()}


res = {}
if __name__ == "__main__":
    def save(): json.dump(res, open(OUT + "/results.json", "w"), indent=1, default=float)
    res["structures"] = prob(STRUCT); save(); print("structures done", flush=True)
    for k, v in res["structures"].items(): print(f"{k:45s} {100*v['p']:6.2f} {100*v['p_settled']:6.2f}", flush=True)
    # detail for four structures: where and when
    det = {}
    for nm in ("Renewal only, $130M", "Kevin: Option A to $165M", "Recommended"):
        acc = dict(first={}, com=0, base=0, N=0, day=np.zeros(T.sum()), cut=[], peak=[], wh=[], pre=0, cdraw=[], pct=[], under=0)
        for i, R in enumerate(chunks("replay", 40000)):
            z = lq.evaluate(book, R, STRUCT[nm], True); ea = z["ea"][T]; br = ea < 5000; h = br.any(0); fi = br.argmax(0)[h]; J = np.flatnonzero(h)
            for m in pd.Series(d[T][fi]).dt.strftime("%Y-%m"): acc["first"][m] = acc["first"].get(m, 0) + 1
            s = (z["ea_c"][T] < z["ea_b"][T])[fi, J]; acc["com"] += int(s.sum()); acc["base"] += int((~s).sum()); acc["N"] += CH
            acc["day"] += br.sum(1); acc["cut"].append(z["cut"].mean()); acc["peak"].append(z["loan"][T].max(0)); acc["wh"].append(R["W"][T][fi, J])
            acc["pre"] += int((z["ea"][1:31] < 5000).any(0).sum()); acc["under"] += int((z["ea"][:168] < 25000).any(0).sum()); acc["cdraw"].append(np.mean(z["C"]) if STRUCT[nm].optC else 0.)
            if i == 0: acc["pct"] = np.percentile(z["ea"], [1, 5, 50, 95], axis=1).tolist()
        N = acc["N"]; wh = np.concatenate(acc["wh"]); pk = np.concatenate(acc["peak"])
        det[nm] = dict(first={k: v / N for k, v in sorted(acc["first"].items())}, commit=acc["com"] / N, base=acc["base"] / N,
                       worst_day=float(acc["day"].max() / N), worst_day_date=str(d[T][acc["day"].argmax()].date()), avg_turned_away=float(np.mean(acc["cut"])),
                       peak_loan=np.percentile(pk, [50, 90, 99]).tolist(), wheat_at_breach=np.percentile(wh, [10, 50, 90]).tolist(), pre_dec=acc["pre"] / N, under25_by_mid_june=acc["under"] / N,
                       c_draw=float(np.mean(acc["cdraw"])), ea_pct=acc["pct"])
    det["dates"] = [str(x.date()) for x in d]; res["detail"] = det; save(); print("detail done", flush=True)
    # sensitivities
    S = {"Renewal only, $130M": BASE, "Kevin: Option A to $165M": STRUCT["Kevin: Option A to $165M"], "Recommended": REC}
    n = min(NP, 40000); sens = {}
    sens["Central case"] = {k: res["structures"][k] for k in S}
    sens["Price moves 10% bigger"] = prob(S, n=n, volmult=1.1)
    sens["Price moves 10% smaller"] = prob(S, n=n, volmult=.9)
    sens["Price moves the size of the last three years"] = prob(S, n=n, history_only=True)
    c1 = np.array([[1, .85, .7], [.85, 1, .8], [.7, .8, 1.]])
    sens["Grains move together more (0.85 / 0.70 / 0.80)"] = prob(S, n=n, corr=c1)
    par, fit = pm.calibrate(INP, verbose=False); fit.to_csv(OUT + "/smile_fit.csv", index=False)
    res["smile_par"] = {g: {k: np.asarray(v).tolist() for k, v in x.items()} for g, x in par.items()}
    sens["Extreme moves as dear as the option market prices them"] = prob(S, "sv", n=n, par=par, corr=hist.corr().values)
    sens["Margin rates never change"] = prob({k: replace(p, margin_moves=False) for k, p in S.items()}, n=n)
    sens["Hedge account dropped from the Borrowing Base under C"] = prob({"Recommended": replace(REC, c_in_base=False)}, n=n)
    sens["Stop rule not followed"] = prob({"Recommended": replace(REC, stop_at=0.)}, n=n)
    sens["Presale only half filled (1.25M)"] = prob({"Recommended": replace(REC, presale=1250)}, n=n)
    res["sens"] = sens; save(); print("sens done", flush=True)
    for k, v in sens.items(): print(k, {a: round(100 * b["p"], 2) for a, b in v.items()}, flush=True)
    res["vols"] = voltab.assign(expiry=voltab.expiry.astype(str)).to_dict("list"); res["period_vols"] = {g: {k: np.asarray(v).tolist() for k, v in x.items()} for g, x in mv.items()}
    res["corr"] = hist.corr().values.tolist(); res["hist_vol"] = (hist.std() * 252 ** .5).tolist(); res["kurt"] = hist.kurt().tolist()
    res["calls"] = dict(strike=C8[0], contracts=C8[1], premium=C8[2]); save()
```

## code/scenarios.py

[Open the file](output/code/scenarios.py) · Python code, 5 KB

```
"""Three severe price paths, set by hand, run through the same daily calculation. python scenarios.py <inputs> <output folder>"""
import sys, json, numpy as np, pandas as pd
from dataclasses import replace
import liquidity as lq, price_model as pm
from run_all import STRUCT, BASE, REC, BANK, book, d

n = len(d); i = lambda s: int(np.searchsorted(d, pd.Timestamp(s)))


def path(pts):
    """Straight line in logs between dated index points."""
    x = [i(a) for a, _ in pts]; y = np.log([b for _, b in pts]); return np.exp(np.interp(np.arange(n), x, y))[:, None].astype(np.float32)


def make(W, C, S, margin):
    R = {"W": path(W), "C": path(C), "S": path(S)}
    R["Cn"] = R["C"] ** .80; R["Sn"] = R["S"] ** .90
    m = np.interp(np.arange(n), [i(a) for a, _ in margin], [b for _, b in margin])[:, None].astype(np.float32)
    for g in "WCS": R["v" + g] = m           # exchange rate = today's x price x this factor
    return R


SC = {
 "1. Spring wheat spike": dict(
    text="Wheat up 60% in three weeks from February 22, corn up 20%, soybeans up 15%. Prices stay there until June. Exchange raises margins again on top of price. Members write 1.7 million bushels over plan while it happens, as in spring 2022.",
    R=make([("2026-10-16", 1), ("2027-02-22", 1), ("2027-03-15", 1.6), ("2027-06-18", 1.6), ("2027-08-31", 1.35)],
           [("2026-10-16", 1), ("2027-02-22", 1), ("2027-03-15", 1.2), ("2027-06-18", 1.2), ("2027-08-31", 1.1)],
           [("2026-10-16", 1), ("2027-02-22", 1), ("2027-03-15", 1.15), ("2027-06-18", 1.15), ("2027-08-31", 1.05)],
           [("2026-10-16", 1), ("2027-02-22", 1), ("2027-03-15", 1.6), ("2027-05-01", 1.3), ("2027-08-31", 1.2)]),
    surge=1700., sd=("2027-02-23", "2027-03-16")),
 "2. Dry spring, all grains": dict(
    text="A drought builds from April 12 to June 11: wheat up 50%, corn up 40%, soybeans up 25%. New-crop contracts are near their largest when prices peak.",
    R=make([("2026-10-16", 1), ("2027-04-12", 1), ("2027-06-11", 1.5), ("2027-07-16", 1.45), ("2027-08-31", 1.3)],
           [("2026-10-16", 1), ("2027-04-12", 1), ("2027-06-11", 1.4), ("2027-07-16", 1.5), ("2027-08-31", 1.35)],
           [("2026-10-16", 1), ("2027-04-12", 1), ("2027-06-11", 1.25), ("2027-07-16", 1.3), ("2027-08-31", 1.2)],
           [("2026-10-16", 1), ("2027-04-12", 1), ("2027-06-11", 1.4), ("2027-08-31", 1.3)]), surge=0., sd=None),
 "3. Winter rally with full bins": dict(
    text="All three grains rise 40% between November 20 and January 8, when we own the most grain and have just paid the deferred contracts. Prices hold to March, then ease.",
    R=make([("2026-10-16", 1), ("2026-11-20", 1), ("2027-01-08", 1.4), ("2027-03-12", 1.4), ("2027-05-28", 1.2), ("2027-08-31", 1.1)],
           [("2026-10-16", 1), ("2026-11-20", 1), ("2027-01-08", 1.4), ("2027-03-12", 1.4), ("2027-05-28", 1.2), ("2027-08-31", 1.1)],
           [("2026-10-16", 1), ("2026-11-20", 1), ("2027-01-08", 1.4), ("2027-03-12", 1.4), ("2027-05-28", 1.2), ("2027-08-31", 1.1)],
           [("2026-10-16", 1), ("2026-11-20", 1), ("2027-01-08", 1.3), ("2027-08-31", 1.1)]), surge=0., sd=None)}


def run():
    out = {}
    T = book.term; dt = d[T]
    for nm, s in SC.items():
        out[nm] = dict(text=s["text"], rows={}, path={})
        # with the stop rule on, the extra bushels are refused once Excess Availability is under the line
        for lab, p in {"Renewal only, $130M": BASE, "Kevin: Option A to $165M": STRUCT["Kevin: Option A to $165M"], "All the bank offers, nothing on our side": BANK, "Recommended": REC}.items():
            if s["surge"]: p = replace(p, surge=s["surge"], surge_days=(i(s["sd"][0]), i(s["sd"][1])))
            z = lq.evaluate(book, s["R"], p, True); ea = z["ea"][T][:, 0]; k = ea.argmin(); br = ea < 5000
            out[nm]["rows"][lab] = dict(low=float(ea[k]), date=str(dt[k].date()), first=str(dt[br.argmax()].date()) if br.any() else None, days=int(br.sum()),
                                        loan=float(z["loan"][T][:, 0].max()), side="Commitment" if z["ea_c"][T][k, 0] < z["ea_b"][T][k, 0] else "Borrowing Base",
                                        fwd=float(z["dfw"][T][k, 0]), B=float(np.ravel(z["B"])[-n:][T][k]) if p.optB else 0., turned=float(np.ravel(z["cut"])[0]),
                                        calls=float(z["opt"][T][k, 0]) if p.calls else 0.)
            out[nm]["path"][lab] = [float(v) for v in z["ea"][:, 0]]
        out[nm]["W"] = s["R"]["W"][:, 0].tolist(); out[nm]["C"] = s["R"]["C"][:, 0].tolist(); out[nm]["S"] = s["R"]["S"][:, 0].tolist(); out[nm]["m"] = s["R"]["vW"][:, 0].tolist()
    out["dates"] = [str(x.date()) for x in d]
    return out


if __name__ == "__main__":
    o = run(); json.dump(o, open(sys.argv[2] + "/scenarios.json", "w"), indent=1)
    for k, v in o.items():
        if k != "dates":
            print(k); print(pd.DataFrame(v["rows"]).T.to_string())
```

## Finance\_Committee\_Memo\_Seasonal\_Line.docx

[Open the file](output/Finance_Committee_Memo_Seasonal_Line.docx) · Word document, 95 KB

**Memo to the Finance Committee**

**To:** Folake Park (chair), Jack Grant and the producer directors

**From:** Carmen Reyes

**Date:** October 21, 2026, for the meeting on October 22

**Subject:** What to ask Tallgrass for, and what we have to do ourselves

##### The decision

I recommend that we ask Tallgrass for a **\$155 million commitment**, credit for the gain in our **forward contracts** (the bank’s Option B), and a separate **\$10 million hedge margin facility** (Option C). I also recommend that we hold new-crop wheat to a size we can afford to margin.

Our policy allows no more than a 1 in 100 chance of running short before next August 31. With both halves in place I put the chance at about 0.6 in 100. The bank’s half alone leaves it at 9 in 100, and our half alone at 13. The extra cost over a plain renewal is about \$290,000 to the bank and up to \$740,000 on our side.

“Running short” means that on any one business day we have less than \$5 million of room left to borrow. That is an immediate default. The bank could stop lending just as the next margin call comes due.

##### Why a bigger line does not fix it

We sell futures against every bushel we own or have under contract. When prices rise we pay the loss in cash by 10:00 the next morning. What the bank will lend against that depends on where the bushel is:

| **When wheat goes up \$1.00**                    | **We pay** | **Bank lends against it** | **We have to find** |
|--------------------------------------------------|------------|---------------------------|---------------------|
| A bushel in our bin                              | \$1.00     | \$0.85                    | \$0.15              |
| A bushel on contract for June, not yet delivered | \$1.00     | nothing                   | \$1.00              |

The plan has 10.8 million bushels of new-crop wheat on contract by June 11. It has about \$22 million of room at its tightest in spring, or \$17 million above the minimum. A rise of about \$1.85 in wheat by early June (30 percent) would use that up, even before corn and beans. What runs out is the value the bank lends against, not the size of the line.

Kevin’s \$152 million peak loan is right for what it measures. The loan peaks in late November and is nearly as high in early January, and in those weeks the size of the line does matter. That is why \$25 million of his increase is in my request. But he tested the loan against the line only. In the spring Option A adds nothing, and the gray line shows the room running out.

**Room left to borrow in a bad year (the worst 1 in 20 at each date)**

(picture)

##### What each choice buys

|                                                 | **Chance of running short** | **Cost over a plain renewal** |
|-------------------------------------------------|-----------------------------|-------------------------------|
| Renew at \$130 million                          | 37 in 100                   | none                          |
| Option A to \$165 million                       | 35 in 100                   | \$132,000                     |
| Everything the bank offers, nothing on our side | 9 in 100                    | \$287,000                     |
| Our own steps, nothing new from the bank        | 13 in 100                   | \$736,000                     |
| **Recommended: both**                           | **0.6 in 100**              | **\$1,023,000**               |

The cost falls to about \$625,000 if Tallgrass agrees to one small change, explained in step 4. The bank will not go above \$165 million in all, so the request takes everything on offer.

##### Our own steps

1.  **Sell 2.5 million bushels of new-crop wheat forward now.** Corliss and Twin Forks will sign in the next two weeks. Each bushel sold takes a bushel of futures off. Homer expects 4 to 5 cents better basis by waiting until May, so this costs about \$112,000. Without it the chance is 3.4 in 100. The motion keeps normal summer sales outside Homer’s 2.5 million authority.

2.  **Limit new-crop wheat contracts to 8.0 million bushels.** Last year we had 6.4 million; the plan is 11.0 million. At Homer’s 11 cents, with one refused bushel in three coming back on a basis contract, we give up about \$220,000. The limit can rise by one bushel for every further bushel you approve for forward sale.

3.  **Stop new wheat contracts on any day our room is under \$25 million.** They start again when it recovers. Expect to use this: room touches that line before harvest in about half the price paths I ran. Members can still sell on a basis contract on those days. The rule has to be set now, because the phones ring hardest on the worst day.

4.  **Buy \$8.00 July wheat calls, up to the \$400,000 our policy allows.** They pay us if wheat runs past \$8.00, when we need it most. Most likely they expire worth nothing. **We can skip them** if Tallgrass agrees to count a margin wire in our hedge account the morning we send it, not a day later. Then the chance is 0.7 in 100 without the calls.

A cheaper way to get under 1 in 100 is no calls and a limit of 6.0 million bushels. It saves about \$250,000 but holds us below last year’s volume. I would not choose it. Sibley stays on schedule either way.

##### If it is worse than that

| **Room left on the worst day**                 | **Renew at \$130M** | **Option A to \$165M** | **Recommended** |
|------------------------------------------------|---------------------|------------------------|-----------------|
| Spring 2022 again: wheat up 60% in three weeks | –\$9 million        | –\$9 million           | \$17 million    |
| Dry spring: wheat up 50%, corn up 40% by June  | –\$18 million       | –\$18 million          | \$15 million    |
| Winter rally: all grains up 40% by January     | –\$29 million       | \$6 million            | \$15 million    |

The recommended package comes through all three. If room still fell below \$10 million I would tell the chair that day. We would then sell and collect old-crop grain faster (about \$1.5 million of room for each \$10 million), ask the Board to hold the \$7 million February patronage payment if it had not gone out, and go to Tallgrass before we reached \$5 million. We would not lift hedges. Policy forbids it, and it would leave us betting on price.

##### How sure I am

The choice between packages is clear. The exact figure is not. It rests on how far prices move, and I used what the options market was pricing on October 16. If moves are 10 percent bigger, the recommended package comes out at 1.4 in 100. If extreme rallies come as often as option prices imply, it is about 5 in 100, against 37 for a plain renewal. If the next ten months are as quiet as the last three years, it is close to zero, and Option A would still be 18.

One point must be settled with Tallgrass before we sign. I assume our hedge account still counts toward what we can borrow once Option C is in place. If it does not, the chance is 4 in 100 and I will come back to you.

##### Motion

That the Finance Committee:

[TABLE]

## Seasonal\_Line\_Model.xlsx

[Open the file](output/Seasonal_Line_Model.xlsx) · Excel workbook, 7.2 MB

**Sheet: Answer**

| What to ask Tallgrass for |   |   |   |
|---|---|---|---|
| Osage Plains Grain Cooperative. Seasonal line, December 1, 2026 to August 31, 2027. October 16, 2026 settlements. |   |   |   |
| The request |   |   |   |
| Commitment | 155000000 |   |   |
| Option B: forward contract value | Yes |   |   |
| Option C: hedge margin facility | 10000000 |   |   |
| Our side: new-crop wheat sold forward now, bushels | 2500000 |   |   |
| Our side: limit on new-crop wheat contracts, bushels | 8000000 |   |   |
| Our side: stop new wheat contracts when Excess Availability is under | 25000000 |   |   |
| Our side: July \$8.00 wheat calls, premium | 397500 |   |   |
| Chance of a shortfall over the term (policy limit 1%) | Full run | About 1 in | Cost over a plain renewal, \$000 |
| Renew at \$130 million | 0.3701 | 2.7023 | 0 |
| Kevin: Option A to \$165 million | 0.3528 | 2.8345 | 132.417 |
| Everything the bank offers, nothing on our side | 0.0913 | 10.9481 | 286.714 |
| Our own steps, no change at the bank | 0.1271 | 7.8653 | 736.16 |
| Recommended: bank package and our own steps | 0.0064 | 155.521 | 1022.87 |
| Live: the package now chosen on Inputs | Recommended |   |   |
| Chance of a shortfall, workbook simulation (500 paths, approximate) | 0.0082 | Meets the policy |   |
| Cost over a plain renewal, \$ thousands | 1022.87 |   |   |
| Lowest Excess Availability if prices do not move, \$ thousands (before Options B and C) | 21990.2 |   |   |
| Recommended package if extreme price moves come as often as option prices imply (pessimistic end, full run) | 0.0519 |   |   |
| Yellow cells with blue type are inputs. Black is calculated. Blue tabs starting with C calculate the simulation; grey tabs starting with S hold its stored price paths. |   |   |   |
| The full run is fixed until the Python is rerun. The live line above moves when you change an input. |   |   |   |

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs: pick a package, or change the yellow cells |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Money in \$ thousands, grain in thousand bushels. Everything live in this workbook reads column C. Column C follows the package number in C4. |   |   |   |   |   |   |   |   |
| Package in use (1 to 5) |   | 1 | Recommended |   |   |   |   |   |
|   |   |   |   | 1 | 2 | 3 | 4 | 5 |
| The request and our own steps | Unit | In use | Note | Recommended | Renewal only | Kevin: Option A | All bank, nothing of ours | Your own |
| Commitment | \$000 | 155000 | Bank ceiling: Commitment plus Option C cannot pass 165,000 | 155000 | 130000 | 165000 | 155000 | 155000 |
| Option B in place (1 = yes) | 1/0 | 1 | Forward contract value in the Borrowing Base | 1 | 0 | 0 | 1 | 1 |
| Option C: hedge margin facility | \$000 | 10000 | Bank offers 10,000 | 10000 | 0 | 0 | 10000 | 10000 |
| New-crop wheat sold forward by October 30 | 000 bu | 2500 | Corliss and Twin Forks, July and August shipment | 2500 | 0 | 0 | 0 | 2500 |
| Limit on new-crop wheat purchase contracts | 000 bu | 8000 | Position plan v4 runs to 11,000 | 8000 | 11000 | 11000 | 11000 | 8000 |
| Stop line: no new wheat contracts while Excess Availability is under | \$000 | 25000 | Read from last week's figure here; nightly in the Python run. 0 = no stop | 25000 | 0 | 0 | 0 | 25000 |
| July 2027 wheat calls bought | contracts | 400 | 5,000 bushels each; \$400,000 policy ceiling on premium | 400 | 0 | 0 | 0 | 400 |
| strike | \$/bu | 8 | Listed strike | 8 | 8 | 8 | 8 | 8 |
| premium | \$/bu | 0.1988 | October 16 settlement | 0.1988 | 0.1988 | 0.1988 | 0.1988 | 0.1988 |
| Total bank hold, against the 165,000 ceiling |   | 165000 | Within the ceiling |   |   |   |   |   |
| Premium to be paid, against the 400 policy ceiling |   | 397.5 | Within policy 2.4 |   |   |   |   |   |
| Bank rules | Unit | In use | Source or note |   |   |   |   |   |
| Minimum Excess Availability | \$000 | 5000 | Credit agreement 6.04(b) |   |   |   |   |   |
| Advance on inventory | % | 0.85 | Schedule 1 |   |   |   |   |   |
| Advance on receivables | % | 0.8 | Schedule 1 |   |   |   |   |   |
| Advance on hedge account | % | 0.9 | Schedule 1 |   |   |   |   |   |
| Letters of credit | \$000 | 3500 | Cash plan note 7 |   |   |   |   |   |
| Option B: share of net gain counted | % | 0.6 | Indicative terms |   |   |   |   |   |
| Option B: ceiling | \$000 | 12000 | Indicative terms |   |   |   |   |   |
| Hedge account still counts in the base under Option C (1 = yes) | 1/0 | 1 | Our reading. To be confirmed with Tallgrass |   |   |   |   |   |
| Bank uses last night's hedge balance, before this morning's wire (1 = yes) | 1/0 | 1 | As the agreement is written. 0 = the posting change we ask for |   |   |   |   |   |
| Margin and prices | Unit | In use | Source or note |   |   |   |   |   |
| Wheat margin | \$000/contract | 1.815 | Pershing Road, with add-on |   |   |   |   |   |
| Corn margin | \$000/contract | 1.155 | Pershing Road, with add-on |   |   |   |   |   |
| Soybean margin | \$000/contract | 2.31 | Pershing Road, with add-on |   |   |   |   |   |
| Size of price moves, against what options priced on October 16 | x | 1 | 1.10 = every move 10% bigger |   |   |   |   |   |
| Share of refused wheat that still comes in on a basis contract | % | 0.3333 | Homer: about one in three |   |   |   |   |   |
| Costs | Unit | In use | Source or note |   |   |   |   |   |
| Term SOFR, assumed | % | 0.036 | Not in the folder. 3.6% is the rate at which October 16 put and call prices agree |   |   |   |   |   |
| Applicable Margin | % | 0.0175 | Agreement |   |   |   |   |   |
| Option B: added to the margin on all Loans | % | 0.0013 | Indicative terms |   |   |   |   |   |
| Option C margin | % | 0.0275 | Indicative terms |   |   |   |   |   |
| Unused fee, Commitment | % | 0.003 | Renewal terms (0.25% today) |   |   |   |   |   |
| Unused fee, Option C | % | 0.005 | Indicative terms |   |   |   |   |   |
| Upfront fee on the increase, Option A | % | 0.0015 | Indicative terms |   |   |   |   |   |
| Upfront fee, Option C | % | 0.0025 | Indicative terms |   |   |   |   |   |
| Amendment fee, Option B | \$000 | 40 | Indicative terms |   |   |   |   |   |
| Days in the term, December 1 to August 31 | days | 274 | Actual over 360 |   |   |   |   |   |
| Option C balance, average | \$000 | 7800 | Average in the simulation, drawn first for every margin wire |   |   |   |   |   |
| Basis given up on forward sales | \$/bu | 0.045 | Homer: 4 to 5 cents |   |   |   |   |   |
| Margin on a wheat contract | \$/bu | 0.11 | Homer |   |   |   |   |   |
| Wheat refused under the stop line, beyond the limit, average | 000 bu | 84 | Average in the simulation, recommended package |   |   |   |   |   |

**Sheet: Cost**

| What it costs, December 1, 2026 to August 31, 2027 |   |   |   |   |   |
|---|---|---|---|---|---|
| \$ thousands. Over and above a plain renewal at \$130 million. Prices flat for average balances. |   |   |   |   |   |
|   | Recommended | Renewal only | Kevin: Option A | All bank, nothing of ours | Your own |
| Option A: upfront fee on the increase | 37.5 | 0 | 52.5 | 37.5 | 37.5 |
| Option A: unused fee on the increase | 57.0833 | 0 | 79.9167 | 57.0833 | 57.0833 |
| Option B: amendment fee | 40 | 0 | 0 | 40 | 40 |
| Option B: higher margin on all Loans | 41.5817 | 0 | 0 | 41.5817 | 41.5817 |
| Option C: upfront fee | 25 | 0 | 0 | 25 | 25 |
| Option C: unused fee | 8.3722 | 0 | 0 | 8.3722 | 8.3722 |
| Option C: extra margin on what is drawn | 59.3667 | 0 | 0 | 59.3667 | 59.3667 |
| Option C: unused fee on the Commitment it frees up | 17.81 | 0 | 0 | 17.81 | 17.81 |
| Paid to the bank, over a plain renewal | 286.714 | 0 | 132.417 | 286.714 | 286.714 |
| Forward sales: basis given up | 112.5 | 0 | 0 | 0 | 112.5 |
| Wheat limit: margin lost on bushels refused | 220 | 0 | 0 | 0 | 220 |
| Stop line: margin lost on bushels refused | 6.16 | 0 | 0 | 0 | 6.16 |
| Calls: premium paid up front | 397.5 | 0 | 0 | 0 | 397.5 |
| Our own steps | 736.16 | 0 | 0 | 0 | 736.16 |
| Total over a plain renewal | 1022.87 | 0 | 132.417 | 286.714 | 1022.87 |
| The renewal itself |   |   |   |   |   |
| Unused fee on \$130 million at 0.30% |   | 171.236 |   |   |   |
| the same at today's 0.25% |   | 142.696 |   |   |   |
| Interest on Loans at SOFR + 1.75%, flat prices |   | 2097.31 |   |   |   |
| Letter of credit fees at 1.50% |   | 39.9583 |   |   |   |
| The calls are the only large item that can come back. If wheat stays under \$8.00 they expire worth nothing. |   |   |   |   |   |
| Grain lost under the limit does not include storage or handling lost beyond Homer's 11 cents, which is after handling. |   |   |   |   |   |
| Interest on money borrowed for margin calls in a rally is extra: about \$13 thousand a month for each \$3 million. |   |   |   |   |   |

**Sheet: Results**

| Full results: 100,000 price paths, every business day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fixed results of the Python run (code folder). Chance that Excess Availability falls under \$5 million on any day from December 1, 2026 to August 31, 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Excess Availability by date, \$000 (20,000 paths) |   |   |   |   |   |   |   |
| Request and own steps | Chance of a shortfall | About 1 in | If margin wires count the same morning | Lowest point, worst 1 path in 100, \$000 |   |   | Date | Renewal: middle | Renewal: worst 5 in 100 | Renewal: worst 1 in 100 | Recommended: middle | Recommended: worst 5 in 100 | Recommended: worst 1 in 100 | Minimum |
| Renewal only, \$130M | 0.3701 | 2.7023 | 0.2683 | -47479.1 |   |   | 2026-10-16 | 40391.3 | 40391.3 | 40391.3 | 46322.1 | 46322.1 | 46322.1 | 5000 |
| Kevin: Option A to \$165M | 0.3528 | 2.8345 | 0.2406 | -37397.2 |   |   | 2026-10-23 | 38772 | 35282 | 33377.9 | 45068.5 | 42546 | 41258.9 | 5000 |
| B only | 0.2988 | 3.3468 | 0.1923 | -44867.2 |   |   | 2026-10-30 | 36911.7 | 32467.1 | 30293.7 | 43251.7 | 40681.6 | 39191.8 | 5000 |
| C only | 0.1756 | 5.6935 | 0.1206 | -37479.1 |   |   | 2026-11-06 | 35375.7 | 30370.9 | 28052.9 | 42210.8 | 39258.1 | 37934.8 | 5000 |
| A to \$165M + B | 0.275 | 3.6369 | 0.1488 | -27390.6 |   |   | 2026-11-13 | 33903 | 28141 | 25164.1 | 41157.6 | 37931.8 | 36363.8 | 5000 |
| A to \$155M + C | 0.1622 | 6.1656 | 0.0991 | -28327 |   |   | 2026-11-20 | 31274.6 | 21587.3 | 11757.2 | 39280.6 | 35526.4 | 33828.4 | 5000 |
| B + C | 0.1148 | 8.7078 | 0.0809 | -34867.2 |   |   | 2026-11-30 | 31519.1 | 20519.3 | 9563.43 | 39347.7 | 35287.8 | 33249 | 5000 |
| A to \$155M + B + C (all the bank offers) | 0.0913 | 10.9481 | 0.0453 | -19428.1 |   |   | 2026-12-07 | 31610.8 | 20286.9 | 7523.33 | 39645 | 35203.5 | 33243.9 | 5000 |
| Own steps only (no bank change) | 0.1271 | 7.8653 | 0.0718 | -8548.76 |   |   | 2026-12-14 | 31726.7 | 20151.1 | 6042.25 | 39745.5 | 35201.4 | 32855 | 5000 |
| All bank + 2.5M presale | 0.0462 | 21.645 | 0.0224 | -10815.8 |   |   | 2026-12-21 | 31864.3 | 20013.6 | 4989.94 | 39934.8 | 35240.9 | 32930.1 | 5000 |
| All bank + presale + 8.0M limit | 0.0241 | 41.4766 | 0.0098 | -648.138 |   |   | 2026-12-29 | 32094.8 | 19777.8 | 4193.42 | 40171 | 35267.7 | 32641.3 | 5000 |
| All bank + presale + limit + stop | 0.0184 | 54.4366 | 0.0069 | 1917.19 |   |   | 2027-01-06 | 32223.5 | 13119.9 | -3930.02 | 40183.7 | 35189 | 32214.5 | 5000 |
| Recommended | 0.0064 | 155.521 | 0.0029 | 6593.03 |   |   | 2027-01-13 | 32186.5 | 8734.57 | -8669.09 | 40188.3 | 34861 | 30796.3 | 5000 |
| Recommended, plan volume 11.0M | 0.0118 | 84.6024 | 0.0051 | 4319.66 |   |   | 2027-01-21 | 32610.8 | 11877.7 | -7167.32 | 40446.5 | 35201.6 | 31820 | 5000 |
| Recommended without A | 0.0212 | 47.1032 | 0.0192 | -1818.22 |   |   | 2027-01-28 | 33060.7 | 15151.1 | -3421.68 | 40780.9 | 35268.6 | 31433.8 | 5000 |
| Recommended, A to \$145M | 0.0088 | 113.379 | 0.0059 | 5535.18 |   |   | 2027-02-04 | 33771 | 19195.5 | 1755.46 | 41237.8 | 36137.5 | 33081.4 | 5000 |
| Recommended without B | 0.0287 | 34.8675 | 0.011 | 124.335 |   |   | 2027-02-11 | 28131.4 | 13955.4 | -1673.14 | 35549.5 | 30205 | 26749.5 | 5000 |
| Recommended without C (A to \$165M) | 0.0379 | 26.3574 | 0.0068 | 1455.35 |   |   | 2027-02-19 | 27158.4 | 12698.6 | 543.872 | 34746.5 | 28889.9 | 25594.8 | 5000 |
| Recommended without presale | 0.0341 | 29.2912 | 0.0115 | -1170.65 |   |   | 2027-02-26 | 26583 | 11288.6 | 237.011 | 34111.5 | 27514.2 | 23762.8 | 5000 |
| Recommended without limit or stop | 0.0263 | 38.0518 | 0.0138 | -2800.21 |   |   | 2027-03-05 | 26952.5 | 11425.2 | 2000.78 | 34648.5 | 28282 | 24519.2 | 5000 |
| No calls, no stop, limit 6.0M | 0.0093 | 107.759 | 0.0038 | 5383.71 |   |   | 2027-03-12 | 27498.7 | 10887.8 | 2454.61 | 35115.2 | 28140.5 | 24122 | 5000 |
| Cheaper: no calls, limit 6.0M and stop | 0.0086 | 116.279 | 0.0034 | 5749.72 |   |   | 2027-03-19 | 26629.1 | 9216.85 | 234.108 | 34361.8 | 26642.4 | 22368.3 | 5000 |
| Sampling error at 100,000 paths is about 0.03 points either way near 1 percent. The bigger doubt is the price assumption: see below. |   |   |   |   |   |   | 2027-03-29 | 25771.7 | 7731.5 | -1975.06 | 33437 | 25047.6 | 20556.4 | 5000 |
|   |   |   |   |   |   |   | 2027-04-05 | 24202.4 | 5124.94 | -5018.21 | 32019 | 24603.7 | 20514.8 | 5000 |
| How much the answer moves |   |   |   |   |   |   | 2027-04-12 | 23926.2 | 3870.98 | -7358.56 | 31780.8 | 23227.9 | 18834.4 | 5000 |
| What changes | Recommended | Renewal only, \$130M | Kevin: Option A to \$165M | Paths |   |   | 2027-04-19 | 23474.7 | 2763.16 | -8948.59 | 31197.1 | 22207 | 17309.1 | 5000 |
| Central case | 0.0064 | 0.3701 | 0.3528 | 100000 |   |   | 2027-04-26 | 23777.1 | 1229.55 | -11263.8 | 31786.9 | 21217 | 15810.8 | 5000 |
| Price moves 10% bigger | 0.0143 | 0.415 | 0.3936 | 40000 |   |   | 2027-05-03 | 23637.7 | 250.835 | -13567.6 | 31750.7 | 23209.3 | 18858.6 | 5000 |
| Price moves 10% smaller | 0.0021 | 0.3135 | 0.3009 | 40000 |   |   | 2027-05-10 | 23693.8 | -1503.69 | -16493.4 | 31610.8 | 21911.4 | 16656.7 | 5000 |
| Price moves the size of the last three years | 0.0001 | 0.1936 | 0.1837 | 40000 |   |   | 2027-05-17 | 24059.6 | -2345.36 | -17119.4 | 31972 | 21377.8 | 15775.7 | 5000 |
| Grains move together more (0.85 / 0.70 / 0.80) | 0.0154 | 0.4091 | 0.3882 | 40000 |   |   | 2027-05-24 | 24363.1 | -2990.77 | -18660 | 32284.5 | 20537.8 | 14552.3 | 5000 |
| Extreme moves as dear as the option market prices them | 0.0519 | 0.367 | 0.336 | 40000 |   |   | 2027-06-01 | 24879 | -3949.81 | -19839.3 | 32574.9 | 23827.4 | 18913 | 5000 |
| Margin rates never change | 0.0036 | 0.3352 | 0.3215 | 40000 |   |   | 2027-06-08 | 25215.4 | -5089.44 | -21332.4 | 32982.7 | 22547.7 | 16955.6 | 5000 |
| Hedge account dropped from the Borrowing Base under C | 0.043 |   |   | 40000 |   |   | 2027-06-15 | 25585.7 | -5143.37 | -22733.8 | 33530.1 | 22067.8 | 15453.3 | 5000 |
| Stop rule not followed | 0.0095 |   |   | 40000 |   |   | 2027-06-23 | 25362.3 | -2109.11 | -17591.9 | 33959.6 | 23617 | 17644.4 | 5000 |
| Presale only half filled (1.25M) | 0.0158 |   |   | 40000 |   |   | 2027-06-30 | 24620.4 | 1043.01 | -12367.9 | 33932.4 | 25404.3 | 20137.4 | 5000 |
|   |   |   |   |   |   |   | 2027-07-08 | 24132.7 | 4491.6 | -12845.3 | 33504 | 26908.5 | 22639.3 | 5000 |
| Where and when the first shortfall comes |   |   |   |   |   |   | 2027-07-15 | 23672.1 | 2866.35 | -31251.5 | 33856.8 | 25949.9 | 21009.5 | 5000 |
|   | Renewal only, \$130M | Kevin: Option A to \$165M | Recommended |   |   |   | 2027-07-22 | 24034.4 | 3993.06 | -30345.6 | 34309.2 | 25732.8 | 20620.2 | 5000 |
| December 2026 | 0.0228 | 0.0007 | 0 |   |   |   | 2027-07-29 | 24420.2 | 4452.19 | -27928.9 | 34701.9 | 25957.7 | 20373.3 | 5000 |
| January 2027 | 0.037 | 0.0028 | 0.0004 |   |   |   | 2027-08-05 | 25101.8 | 5408.93 | -24247.1 | 34982.7 | 26430 | 21777 | 5000 |
| February 2027 | 0.0141 | 0.026 | 0.0001 |   |   |   | 2027-08-12 | 25567.8 | 5900.46 | -21056.2 | 35389.8 | 26503.5 | 21677.1 | 5000 |
| March 2027 | 0.0461 | 0.0572 | 0.0001 |   |   |   | 2027-08-19 | 25991.1 | 6047.79 | -20920.3 | 35785.7 | 26416.8 | 21068.6 | 5000 |
| April 2027 | 0.0986 | 0.108 | 0.0011 |   |   |   | 2027-08-26 | 26839.6 | 7271.24 | -13402.4 | 36468.5 | 27072.2 | 21571.3 | 5000 |
| May 2027 | 0.0868 | 0.0906 | 0.0025 |   |   |   |   |   |   |   |   |   |   |   |
| June 2027 | 0.0474 | 0.0492 | 0.0009 |   |   |   |   |   |   |   |   |   |   |   |
| July 2027 | 0.0078 | 0.0085 | 0.0008 |   |   |   |   |   |   |   |   |   |   |   |
| August 2027 | 0.0072 | 0.0075 | 0.0004 |   |   |   |   |   |   |   |   |   |   |   |
| Commitment is the limit that breaks | 0.0643 | 0.0015 | 0.0016 |   |   |   |   |   |   |   |   |   |   |   |
| Borrowing Base is the limit that breaks | 0.3036 | 0.3491 | 0.0046 |   |   |   |   |   |   |   |   |   |   |   |
| Chance on the single worst day | 0.1233 | 0.1233 | 0.0011 |   |   |   |   |   |   |   |   |   |   |   |
| that day | 2027-06-11 | 2027-06-11 | 2027-07-16 |   |   |   |   |   |   |   |   |   |   |   |
| Wheat price at first shortfall, middle case, x October 16 | 1.2692 | 1.2797 | 1.7803 |   |   |   |   |   |   |   |   |   |   |   |
| Highest loan, middle path, \$000 | 93181.3 | 93181.3 | 81185.1 |   |   |   |   |   |   |   |   |   |   |   |
| Highest loan, 1 path in 100, \$000 | 170054 | 170054 | 129551 |   |   |   |   |   |   |   |   |   |   |   |
| Average wheat refused, 000 bu | 0 | 0 | 3084.33 |   |   |   |   |   |   |   |   |   |   |   |

… (25 more rows in the original file)

**Sheet: Path**

| One price path, step by step |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The whole calculation for one path, week by week. This is the sheet to read to see how the model works. Uses the package on the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Price path (1 to 5, see Scenarios) |   |   | 1 | 1 Spring wheat spike |   | Lowest Excess Availability in the term |   |   | 17222.6 | Stays above the minimum |   |   | Weekly, after each call is settled. The nightly run on Results is a little harsher. Old-crop contracts and normal-run sales are close to a wash and are left out here. |   |   |
| Week ending | Wheat index | Corn index | Soybean index | Margin factor | Wheat contracts written to date, 000 bu | Cost of those contracts, index x bu | Corn cost | Soybean cost | (1) Inventory up \$000 | (2) Receivables up | (3) Wheat new-crop: futures loss | (4) Corn and soybean new-crop: futures loss | (5) Forward sale brings back | (6) Margin requirement | (7) Calls worth |
| 2026-10-16 | 1 | 1 | 1 | 1 | 2140 | 2140 | 460 | 120 | 0 | 0 | 0 | 0 | 0 | 5930.86 | 0 |
| 2026-10-23 | 1 | 1 | 1 | 1 | 2283 | 2283 | 509 | 136 | 0 | 0 | 0 | 0 | 0 | 6376.82 | 0 |
| 2026-10-30 | 1 | 1 | 1 | 1 | 2427 | 2427 | 558 | 153 | 0 | 0 | 0 | 0 | 0 | 5912.38 | 368.124 |
| 2026-11-06 | 1 | 1 | 1 | 1 | 2570 | 2570 | 607 | 169 | 0 | 0 | 0 | 0 | 0 | 6306.6 | 353.392 |
| 2026-11-13 | 1 | 1 | 1 | 1 | 2713 | 2713 | 656 | 185 | 0 | 0 | 0 | 0 | 0 | 6669.33 | 338.618 |
| 2026-11-20 | 1 | 1 | 1 | 1 | 2857 | 2857 | 705 | 202 | 0 | 0 | 0 | 0 | 0 | 7194 | 323.81 |
| 2026-11-27 | 1 | 1 | 1 | 1 | 3000 | 3000 | 755 | 218 | 0 | 0 | 0 | 0 | 0 | 7063.09 | 308.974 |
| 2026-12-04 | 1 | 1 | 1 | 1 | 3140 | 3140 | 804 | 235 | 0 | 0 | 0 | 0 | 0 | 7070.51 | 294.118 |
| 2026-12-11 | 1 | 1 | 1 | 1 | 3280 | 3280 | 853 | 251 | 0 | 0 | 0 | 0 | 0 | 6969.5 | 279.252 |
| 2026-12-18 | 1 | 1 | 1 | 1 | 3420 | 3420 | 902 | 267 | 0 | 0 | 0 | 0 | 0 | 6953.2 | 264.386 |
| 2026-12-25 | 1 | 1 | 1 | 1 | 3560 | 3560 | 951 | 284 | 0 | 0 | 0 | 0 | 0 | 6953.56 | 249.533 |
| 2027-01-01 | 1 | 1 | 1 | 1 | 3700 | 3700 | 1000 | 300 | 0 | 0 | 0 | 0 | 0 | 6958.31 | 234.708 |
| 2027-01-08 | 1 | 1 | 1 | 1 | 3956 | 3956 | 1122 | 339 | 0 | 0 | 0 | 0 | 0 | 6915.78 | 219.925 |
| 2027-01-15 | 1 | 1 | 1 | 1 | 4211 | 4211 | 1244 | 378 | 0 | 0 | 0 | 0 | 0 | 6954.32 | 205.204 |
| 2027-01-22 | 1 | 1 | 1 | 1 | 4467 | 4467 | 1367 | 417 | 0 | 0 | 0 | 0 | 0 | 6811.13 | 190.566 |
| 2027-01-29 | 1 | 1 | 1 | 1 | 4722 | 4722 | 1489 | 456 | 0 | 0 | 0 | 0 | 0 | 6742.23 | 176.035 |
| 2027-02-05 | 1 | 1 | 1 | 1 | 4978 | 4978 | 1611 | 494 | 0 | 0 | 0 | 0 | 0 | 6554.82 | 161.641 |
| 2027-02-12 | 1 | 1 | 1 | 1 | 5233 | 5233 | 1733 | 533 | 0 | 0 | 0 | 0 | 0 | 6514.56 | 147.416 |
| 2027-02-19 | 1 | 1 | 1 | 1 | 5489 | 5489 | 1856 | 572 | 0 | 0 | 0 | 0 | 0 | 6351.28 | 133.397 |
| 2027-02-26 | 1.1335 | 1.0498 | 1.038 | 1.16 | 6310.67 | 6365.51 | 1980.42 | 611.666 | 6621.29 | 792.069 | 4743.49 | 570.692 | 2010.01 | 8094.97 | 402.895 |
| 2027-03-05 | 1.3258 | 1.1156 | 1.0875 | 1.36 | 7133.33 | 7377.11 | 2110.43 | 652.862 | 14976.6 | 1845.38 | 12528.4 | 1362.38 | 4905.33 | 10686.7 | 1275.24 |
| 2027-03-12 | 1.5506 | 1.1855 | 1.1393 | 1.56 | 8000 | 8623.55 | 2320.75 | 707.937 | 23469.8 | 2992.71 | 22772.6 | 2252.14 | 8289.97 | 13986.4 | 3071.22 |
| 2027-03-19 | 1.6 | 1.2 | 1.15 | 1.5647 | 8000 | 8623.55 | 2536.07 | 764.402 | 24086 | 3167.75 | 25152.7 | 2450.29 | 9033.75 | 14091.7 | 3533.43 |
| 2027-03-26 | 1.6 | 1.2 | 1.15 | 1.5294 | 8000 | 8623.55 | 2752.44 | 821.104 | 23258.7 | 3101.95 | 25152.7 | 2450.29 | 9033.75 | 13626.7 | 3506.3 |
| 2027-04-02 | 1.6 | 1.2 | 1.15 | 1.4853 | 8000 | 8623.55 | 2969.96 | 877.806 | 21783.8 | 3044.03 | 25152.7 | 2450.29 | 9033.75 | 12845.3 | 3479.14 |
| 2027-04-09 | 1.6 | 1.2 | 1.15 | 1.4412 | 8000 | 8623.55 | 3187.48 | 934.508 | 20649.8 | 2965.49 | 25152.7 | 2450.29 | 9033.75 | 12268.8 | 3452.05 |
| 2027-04-16 | 1.6 | 1.2 | 1.15 | 1.3971 | 8000 | 8623.55 | 3403.84 | 991.21 | 19259.8 | 2866.41 | 25152.7 | 2450.29 | 9033.75 | 11615 | 3425.19 |
| 2027-04-23 | 1.6 | 1.2 | 1.15 | 1.3529 | 8000 | 8623.55 | 3620.21 | 1047.91 | 18644.9 | 2810.53 | 25152.7 | 2450.29 | 9033.75 | 11094.1 | 3398.75 |
| 2027-04-30 | 1.6 | 1.2 | 1.15 | 1.3088 | 8000 | 8623.55 | 3837.73 | 1104.61 | 17423.8 | 2747.04 | 25152.7 | 2450.29 | 9033.75 | 10502 | 3373 |
| 2027-05-07 | 1.6 | 1.2 | 1.15 | 1.2952 | 8000 | 8623.55 | 4102.69 | 1177.19 | 16200.3 | 2642.98 | 25152.7 | 2450.29 | 9033.75 | 10194.8 | 3348.34 |
| 2027-05-14 | 1.6 | 1.2 | 1.15 | 1.2892 | 8000 | 8623.55 | 4366.49 | 1250.9 | 14959.2 | 2516.37 | 25152.7 | 2450.29 | 9033.75 | 9950.22 | 3325.32 |
| 2027-05-21 | 1.6 | 1.2 | 1.15 | 1.2831 | 8000 | 8623.55 | 4631.45 | 1323.48 | 13938.5 | 2410.55 | 25152.7 | 2450.29 | 9033.75 | 9728.67 | 3304.7 |
| 2027-05-28 | 1.6 | 1.2 | 1.15 | 1.2771 | 8000 | 8623.55 | 4895.26 | 1396.06 | 12883.1 | 2284.5 | 25152.7 | 2450.29 | 9033.75 | 9538.65 | 3287.58 |
| 2027-06-04 | 1.6 | 1.2 | 1.15 | 1.2723 | 8000 | 8623.55 | 5160.22 | 1468.64 | 11660.1 | 2182.12 | 25152.7 | 2450.29 | 9033.75 | 9292.43 | 3275.38 |
| 2027-06-11 | 1.6 | 1.2 | 1.15 | 1.2663 | 8000 | 8623.55 | 5424.02 | 1542.35 | 11414.1 | 2156.26 | 25152.7 | 2450.29 | 8018.36 | 9249.87 | 3269.54 |
| 2027-06-18 | 1.6 | 1.2 | 1.15 | 1.2614 | 8000 | 8623.55 | 5688.98 | 1614.93 | 14731 | 2515.72 | 21951.4 | 2450.29 | 7136.66 | 9502.54 | 3269.77 |
| 2027-06-25 | 1.5784 | 1.1917 | 1.1417 | 1.2554 | 8000 | 8623.55 | 5835.52 | 1655.62 | 16584.1 | 2496.87 | 15124.8 | 2173.15 | 5960.12 | 9070.91 | 0 |
| 2027-07-02 | 1.5518 | 1.1814 | 1.1313 | 1.2494 | 8000 | 8623.55 | 5982.29 | 1697.14 | 17766.2 | 2407.67 | 8301.97 | 1819 | 4690.24 | 8609.09 | 0 |
| 2027-07-09 | 1.5309 | 1.1732 | 1.1231 | 1.2446 | 8000 | 8623.55 | 6127 | 1737.24 | 19149.8 | 2438.41 | 3571.11 | 1531.26 | 2807.58 | 8602.91 | 0 |
| 2027-07-16 | 1.5051 | 1.163 | 1.1129 | 1.2386 | 8000 | 8623.55 | 6270.81 | 1777.04 | 22159.2 | 2634.25 | 1122.57 | 1164.71 | 1121.99 | 9337.61 | 0 |
| 2027-07-23 | 1.4797 | 1.1529 | 1.1029 | 1.2325 | 8000 | 8623.55 | 6413.62 | 1817.61 | 18914.4 | 2285.64 | 0 | 794.671 | 0 | 8848.06 | 0 |
| 2027-07-30 | 1.4548 | 1.1429 | 1.0929 | 1.2265 | 8000 | 8623.55 | 6556.55 | 1856.77 | 16690.7 | 2049 | 0 | 418.098 | 0 | 8595.95 | 0 |
| 2027-08-06 | 1.4303 | 1.133 | 1.083 | 1.2205 | 8000 | 8623.55 | 6697.39 | 1896.69 | 14151.9 | 1782.9 | 0 | 36.7308 | 0 | 8197.14 | 0 |
| 2027-08-13 | 1.4062 | 1.1232 | 1.0732 | 1.2145 | 8000 | 8623.55 | 6837.24 | 1935.21 | 12085.2 | 1548.08 | 0 | -349.263 | 0 | 7954.39 | 0 |
| 2027-08-20 | 1.3825 | 1.1135 | 1.0635 | 1.2084 | 8000 | 8623.55 | 6976.13 | 1973.41 | 10105.7 | 1315.17 | 0 | -739.686 | 0 | 7672.18 | 0 |
| 2027-08-27 | 1.3592 | 1.1038 | 1.0538 | 1.2024 | 8000 | 8623.55 | 7115.14 | 2012.36 | 7047.26 | 974.968 | 0 | -1138.56 | 0 | 7097.8 | 0 |
| 2027-09-03 | 1.35 | 1.1 | 1.05 | 1.2 | 8000 | 8623.55 | 7252.39 | 2050.04 | 6344.14 | 883.238 | 0 | -1298.08 | 0 | 6960.55 | 0 |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Kevin check**

| Kevin's \$152 million: the sum is right, the test is incomplete |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The same price move he used, tested every week against both limits. \$ thousands. |   |   |   |   |   |   |   |   |   |
|   | Wheat | Corn and milo | Soybeans |   |   |   |   |   |   |
| One-year volatility, last three years | 0.2468 | 0.2068 | 0.1557 |   |   |   |   |   |   |
| Years, October 16 to August 31 | 0.874 | 0.874 | 0.874 |   |   |   |   |   |   |
| 1-in-100 move (2.326 x volatility x square root of time) | 0.5366 | 0.4497 | 0.3387 |   |   |   |   |   |   |
| I inferred this method: it gives \$152.2 million in the week of November 20, against the "around \$152 million" in his note. |   |   |   |   |   |   |   |   |   |
| Week ending | Planned loan | Margin paid on this move | Loan after the move | Usage plus \$5,000 minimum | Over / (under) \$165 million | Room under Borrowing Base before the move | Lost on grain not yet owned | Lost to the 15% and 20% haircuts | Excess Availability under the Borrowing Base |
| 2026-10-16 | 35602 | 48976.8 | 84578.8 | 93078.8 | -71921.2 | 40391.2 | 8565.16 | 6061.88 | 25764.2 |
| 2026-10-23 | 44697 | 52845.3 | 97542.3 | 106042 | -58957.7 | 38771.2 | 8167.68 | 6702.32 | 23901.2 |
| 2026-10-30 | 54007 | 56577.5 | 110585 | 119085 | -45915.5 | 36889.4 | 7598.95 | 7347.1 | 21943.4 |
| 2026-11-06 | 62207 | 59882.9 | 122090 | 130590 | -34410.1 | 35324.7 | 7030.33 | 7926.39 | 20368 |
| 2026-11-13 | 69514 | 62906.3 | 132420 | 140920 | -24079.7 | 33841.2 | 6557.84 | 8452.44 | 18831 |
| 2026-11-20 | 83173 | 69031.8 | 152205 | 160705 | -4295.21 | 31413.2 | 6451.31 | 9386.77 | 15575.1 |
| 2026-11-27 | 82110 | 67998.2 | 150108 | 158608 | -6391.83 | 31380.1 | 5713.34 | 9341.42 | 16325.3 |
| 2026-12-04 | 80976 | 68040.3 | 149016 | 157516 | -7483.68 | 31269.5 | 6360.12 | 9252.48 | 15656.9 |
| 2026-12-11 | 78641 | 67244.3 | 145885 | 154385 | -10614.7 | 31442.7 | 6501.07 | 9111.72 | 15829.9 |
| 2026-12-18 | 76558 | 67249.2 | 143807 | 152307 | -12692.8 | 31548.4 | 7365.62 | 8981.3 | 15201.5 |
| 2026-12-25 | 75099 | 67263.7 | 142363 | 150863 | -14137.3 | 31771.7 | 7829.01 | 8914.74 | 15028 |
| 2027-01-01 | 73622 | 67331.7 | 140954 | 149454 | -15546.3 | 31838.5 | 8458.63 | 8831.67 | 14548.2 |
| 2027-01-08 | 83151 | 66978.2 | 150129 | 158629 | -6370.76 | 31976.6 | 9504.95 | 8619.14 | 13852.5 |
| 2027-01-15 | 82653 | 67304.9 | 149958 | 158458 | -6542.06 | 31890 | 10597.6 | 8508.43 | 12784 |
| 2027-01-22 | 78582 | 66104.7 | 144687 | 153187 | -11813.3 | 32313.1 | 11620.1 | 8173.78 | 12519.3 |
| 2027-01-29 | 74261 | 65566.1 | 139827 | 148327 | -16672.9 | 32630.4 | 13015.4 | 7880.59 | 11734.4 |
| 2027-02-05 | 68279 | 63948.1 | 132227 | 140727 | -24272.9 | 33250.2 | 14173.2 | 7466.07 | 11611 |
| 2027-02-12 | 71758 | 63605.2 | 135363 | 143863 | -21136.8 | 26551.9 | 15442.5 | 7224.55 | 3884.81 |
| 2027-02-19 | 67850 | 63394.1 | 131244 | 139744 | -25255.9 | 26873.5 | 16913 | 6970.44 | 2990.06 |
| 2027-02-26 | 65174 | 62641.7 | 127816 | 136316 | -28684.3 | 25882.9 | 17942.8 | 6705.78 | 1234.36 |
| 2027-03-05 | 60583 | 61782.5 | 122365 | 130865 | -34134.5 | 26309.5 | 19185.6 | 6391.11 | 732.813 |
| 2027-03-12 | 55727 | 61359.7 | 117087 | 125587 | -39413.3 | 26786.2 | 21030 | 6049.68 | -293.449 |
| 2027-03-19 | 52849 | 61605.4 | 114454 | 122954 | -42045.6 | 25857.2 | 23273.8 | 5750.44 | -3167.08 |
| 2027-03-26 | 50199 | 62232 | 112431 | 120931 | -44069 | 26035.3 | 25191.7 | 5553.37 | -4709.76 |
| 2027-04-02 | 48394 | 61657.7 | 110052 | 118552 | -46448.3 | 23139.4 | 27100.8 | 5184.65 | -9146 |
| 2027-04-09 | 45025 | 62052.1 | 107077 | 115577 | -49422.9 | 23390 | 29143.9 | 4936.61 | -10690.5 |
| 2027-04-16 | 42639 | 62002.7 | 104642 | 113142 | -51858.3 | 22248.2 | 31035 | 4647.04 | -13433.9 |
| 2027-04-23 | 40275 | 63207.5 | 103483 | 111983 | -53017.5 | 22458.2 | 33317.3 | 4485.68 | -15344.8 |
| 2027-04-30 | 36182 | 63029.1 | 99211.1 | 107711 | -57288.9 | 22805.7 | 35100.4 | 4191.07 | -16485.8 |
| 2027-05-07 | 33153 | 63036.4 | 96189.4 | 104689 | -60310.6 | 21990.2 | 37091.5 | 3892.77 | -18994.1 |
| 2027-05-14 | 29324 | 63117.6 | 92441.6 | 100942 | -64058.4 | 22372.5 | 38974.9 | 3620.12 | -20222.5 |
| 2027-05-21 | 25873 | 63257.4 | 89130.4 | 97630.4 | -67369.6 | 22607 | 40759.3 | 3374.06 | -21526.3 |
| 2027-05-28 | 22686 | 63566.7 | 86252.7 | 94752.7 | -70247.3 | 22828.4 | 42638 | 3142.01 | -22951.6 |
| 2027-06-04 | 18148 | 63490.2 | 81638.2 | 90138.2 | -74861.8 | 23391.7 | 44533.7 | 2843.87 | -23985.8 |
| 2027-06-11 | 15563 | 63491.7 | 79054.7 | 87554.7 | -77445.3 | 23646 | 45509.9 | 2698.39 | -24562.2 |
| 2027-06-18 | 21512 | 64376.3 | 85888.3 | 94388.3 | -70611.7 | 23810.7 | 41755.3 | 3393.77 | -21338.4 |
| 2027-06-25 | 29767 | 61671.1 | 91438.1 | 99938.1 | -65061.9 | 23637.5 | 32864.3 | 4320.53 | -13547.3 |
| 2027-07-02 | 38777 | 58337.1 | 97114.1 | 105614 | -59385.9 | 23169.2 | 23053.8 | 5292.38 | -5176.99 |
| 2027-07-09 | 46107 | 56392.2 | 102499 | 110999 | -54000.8 | 23156 | 15497.4 | 6134.53 | 1524.05 |
| 2027-07-16 | 55556 | 58643.7 | 114200 | 122700 | -42300.3 | 22746 | 11307.8 | 7099.96 | 4338.28 |
| 2027-07-23 | 53052 | 55566.7 | 108619 | 117119 | -47881.3 | 23141.2 | 9319.54 | 6937.88 | 6883.82 |
| 2027-07-30 | 50821 | 55055.9 | 105877 | 114377 | -50623.1 | 23613.1 | 9856.61 | 6778.78 | 6977.7 |
| 2027-08-06 | 47690 | 53758.9 | 101449 | 109949 | -55051.1 | 24231.2 | 10084.4 | 6552.47 | 7594.26 |
| 2027-08-13 | 45554 | 53236.5 | 98790.5 | 107291 | -57709.5 | 24646.2 | 10610.5 | 6393.96 | 7641.78 |
| 2027-08-20 | 43522 | 52477.5 | 95999.5 | 104500 | -60500.5 | 25017.4 | 10861.2 | 6242.26 | 7913.9 |
| 2027-08-27 | 37943 | 49992.5 | 87935.5 | 96435.5 | -68564.5 | 25963.6 | 11214.8 | 5817.39 | 8931.44 |
| 2027-09-03 | 36726 | 49482.3 | 86208.3 | 94708.3 | -70291.7 | 26264.9 | 11251.7 | 5735.27 | 9277.94 |
| Highest loan |   |   | 152205 | 160705 |   |   |   | Lowest | -24562.2 |
| Weeks in the new term when the Borrowing Base leaves less than the \$5 million minimum: 23 of 40. A larger Commitment does not change column J. |   |   |   |   |   |   |   |   |   |
| Here every contract is taken as open before the move. The simulation is kinder: contracts written part way up lose less. |   |   |   |   |   |   |   |   |   |

**Sheet: Plan**

| The two plans side by side, and Excess Availability if prices do not move |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow columns are copied from position plan v4 and the cash plan. Change them here to run a new plan (then rerun the Python for the full result). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week ending | Inventory: wheat \$000 | Inventory: corn \$000 | Inventory: milo \$000 | Inventory: soybeans \$000 | Receivables \$000 | Hedge account \$000 | Producer payables \$000 | Working capital in grain \$000 | Inventory total \$000 | Loan \$000 | Usage with letters of credit \$000 | Borrowing Base \$000 | Room under Commitment \$000 | Room under Borrowing Base \$000 | Excess Availability \$000 |
| 2026-10-16 | 34052 | 21769 | 5372 | 24778 | 13100 | 5931 | 9400 | 60000 | 85971 | 35602 | 39102 | 79493.2 | 115898 | 40391.2 | 40391.2 |
| 2026-10-23 | 33722 | 27915 | 6575 | 27729 | 13200 | 6376 | 10880 | 59940 | 95941 | 44697 | 48197 | 86968.2 | 106803 | 38771.2 | 38771.2 |
| 2026-10-30 | 33041 | 35353 | 7567 | 29896 | 13300 | 6820 | 12360 | 59610 | 105857 | 54007 | 57507 | 94396.4 | 97493 | 36889.4 | 36889.4 |
| 2026-11-06 | 32349 | 41295 | 8881 | 32367 | 13400 | 7215 | 13840 | 59460 | 114892 | 62207 | 65707 | 101032 | 89293 | 35324.7 | 35324.7 |
| 2026-11-13 | 32073 | 46632 | 9798 | 34504 | 13500 | 7577 | 15320 | 59250 | 123007 | 69514 | 73014 | 106855 | 81986 | 33841.2 | 33841.2 |
| 2026-11-20 | 32422 | 55583 | 11267 | 38039 | 13600 | 8102 | 16800 | 59040 | 137311 | 83173 | 86673 | 118086 | 68327 | 31413.2 | 31413.2 |
| 2026-11-27 | 32372 | 56363 | 11348 | 36135 | 13700 | 7972 | 16930 | 58850 | 136218 | 82110 | 85610 | 116990 | 69390 | 31380.1 | 31380.1 |
| 2026-12-04 | 32076 | 56288 | 11109 | 35345 | 13800 | 7978 | 17070 | 58550 | 134818 | 80976 | 84476 | 115746 | 70524 | 31269.5 | 31269.5 |
| 2026-12-11 | 30604 | 57324 | 11092 | 33684 | 13620 | 7877 | 17200 | 58360 | 132704 | 78641 | 82141 | 113584 | 72859 | 31442.7 | 31442.7 |
| 2026-12-18 | 29784 | 57253 | 11203 | 32476 | 13440 | 7862 | 17330 | 58130 | 130716 | 76558 | 80058 | 111606 | 74942 | 31548.4 | 31548.4 |
| 2026-12-25 | 29399 | 58201 | 10638 | 31350 | 13270 | 7861 | 17470 | 58150 | 129588 | 75099 | 78599 | 110371 | 76401 | 31771.7 | 31771.7 |
| 2027-01-01 | 28568 | 59184 | 10506 | 29989 | 13090 | 7865 | 17600 | 57980 | 128247 | 73622 | 77122 | 108960 | 77878 | 31838.5 | 31838.5 |
| 2027-01-08 | 27614 | 58144 | 10454 | 28914 | 12910 | 7825 | 5100 | 57610 | 125126 | 83151 | 86651 | 118628 | 68349 | 31976.6 | 31976.6 |
| 2027-01-15 | 26409 | 59206 | 10326 | 27512 | 12730 | 7860 | 4150 | 57240 | 123453 | 82653 | 86153 | 118043 | 68847 | 31890 | 31890 |
| 2027-01-22 | 25835 | 56980 | 9757 | 25782 | 12560 | 7718 | 3200 | 56850 | 118354 | 78582 | 82082 | 114395 | 72918 | 32313.1 | 32313.1 |
| 2027-01-29 | 25182 | 55618 | 9265 | 23725 | 12380 | 7651 | 3120 | 56440 | 113790 | 74261 | 77761 | 110391 | 77239 | 32630.4 | 32630.4 |
| 2027-02-05 | 23721 | 53005 | 8872 | 22159 | 12200 | 7462 | 3040 | 56100 | 107757 | 68279 | 71779 | 105029 | 83221 | 33250.2 | 33250.2 |
| 2027-02-12 | 23113 | 51647 | 8363 | 21023 | 11970 | 7422 | 2970 | 48810 | 104146 | 71758 | 75258 | 101810 | 79742 | 26551.9 | 26551.9 |
| 2027-02-19 | 22305 | 51122 | 7883 | 18920 | 11730 | 7260 | 2890 | 48480 | 100230 | 67850 | 71350 | 98223.5 | 83650 | 26873.5 | 26873.5 |
| 2027-02-26 | 21599 | 49980 | 7477 | 17078 | 11500 | 7170 | 2810 | 46820 | 96134 | 65174 | 68674 | 94556.9 | 86326 | 25882.9 | 25882.9 |
| 2027-03-05 | 20586 | 48303 | 6988 | 15587 | 11270 | 7069 | 2730 | 46490 | 91464 | 60583 | 64083 | 90392.5 | 90917 | 26309.5 | 26309.5 |
| 2027-03-12 | 20000 | 45121 | 6517 | 14863 | 11030 | 7026 | 2660 | 46170 | 86501 | 55727 | 59227 | 86013.2 | 95773 | 26786.2 | 26786.2 |
| 2027-03-19 | 18771 | 43633 | 6238 | 13476 | 10800 | 7051 | 2580 | 44540 | 82118 | 52849 | 56349 | 82206.2 | 98651 | 25857.2 | 25857.2 |
| 2027-03-26 | 18123 | 42581 | 5779 | 12772 | 10570 | 7124 | 2500 | 44250 | 79255 | 50199 | 53699 | 79734.4 | 101301 | 26035.3 | 26035.3 |
| 2027-04-02 | 17104 | 39489 | 5522 | 11809 | 10330 | 7060 | 2420 | 40500 | 73924 | 48394 | 51894 | 75033.4 | 103106 | 23139.4 | 23139.4 |
| 2027-04-09 | 16040 | 38441 | 5085 | 10764 | 10100 | 7105 | 2340 | 40170 | 70330 | 45025 | 48525 | 71915 | 106475 | 23390 | 23390 |
| 2027-04-16 | 14623 | 36814 | 4697 | 10184 | 9870 | 7101 | 2270 | 38380 | 66318 | 42639 | 46139 | 68387.2 | 108861 | 22248.2 | 22248.2 |
| 2027-04-23 | 14268 | 36027 | 4332 | 9258 | 9630 | 7130 | 2190 | 38180 | 63885 | 40275 | 43775 | 66233.2 | 111225 | 22458.2 | 22458.2 |
| 2027-04-30 | 13340 | 33948 | 3974 | 8360 | 9400 | 7110 | 2110 | 37840 | 59622 | 36182 | 39682 | 62487.7 | 115318 | 22805.7 | 22805.7 |
| 2027-05-07 | 12435 | 31650 | 3593 | 7672 | 9030 | 7113 | 2030 | 36310 | 55350 | 33153 | 36653 | 58643.2 | 118347 | 21990.2 | 21990.2 |
| 2027-05-14 | 11280 | 29748 | 3342 | 7171 | 8670 | 7123 | 1960 | 36050 | 51541 | 29324 | 32824 | 55196.6 | 122176 | 22372.5 | 22372.5 |
| 2027-05-21 | 10503 | 27901 | 3107 | 6482 | 8300 | 7140 | 1880 | 35680 | 47993 | 25873 | 29373 | 51980.1 | 125627 | 22607 | 22607 |
| 2027-05-28 | 9522 | 26563 | 2727 | 5908 | 7930 | 7176 | 1800 | 35340 | 44720 | 22686 | 26186 | 49014.4 | 128814 | 22828.4 | 22828.4 |
| 2027-06-04 | 8617 | 24065 | 2528 | 5240 | 7570 | 7168 | 1850 | 35190 | 40450 | 18148 | 21648 | 45039.7 | 133352 | 23391.7 | 23391.7 |
| 2027-06-11 | 9110 | 22213 | 2166 | 4624 | 7200 | 7170 | 1900 | 35020 | 38113 | 15563 | 19063 | 42709.1 | 135937 | 23646 | 23646 |
| 2027-06-18 | 18776 | 20772 | 2085 | 4509 | 7880 | 7220 | 3200 | 36530 | 46142 | 21512 | 25012 | 48822.7 | 129988 | 23810.7 | 23810.7 |
| 2027-06-25 | 31391 | 19373 | 1937 | 4154 | 8560 | 6922 | 4500 | 38070 | 56855 | 29767 | 33267 | 56904.6 | 121733 | 23637.5 | 23637.5 |
| 2027-07-02 | 44313 | 18078 | 1867 | 3924 | 9240 | 6555 | 5800 | 39400 | 68182 | 38777 | 42277 | 65446.2 | 112723 | 23169.2 | 23169.2 |
| 2027-07-09 | 55891 | 16617 | 1745 | 3653 | 9920 | 6341 | 7100 | 40960 | 77906 | 46107 | 49607 | 72763 | 105393 | 23156 | 23156 |
| 2027-07-16 | 68635 | 15559 | 1602 | 3371 | 10600 | 6589 | 8400 | 42400 | 89167 | 55556 | 59056 | 81802.1 | 95944 | 22746 | 22746 |
| 2027-07-23 | 68031 | 14205 | 1545 | 3110 | 10500 | 6251 | 8190 | 42400 | 86891 | 53052 | 56552 | 79693.2 | 98448 | 23141.2 | 23141.2 |
| 2027-07-30 | 67201 | 13183 | 1441 | 2891 | 10400 | 6195 | 7970 | 42520 | 84716 | 50821 | 54321 | 77934.1 | 100679 | 23613.1 | 23613.1 |
| 2027-08-06 | 65382 | 12470 | 1306 | 2599 | 10300 | 6053 | 7760 | 42660 | 81757 | 47690 | 51190 | 75421.1 | 103810 | 24231.2 | 24231.2 |
| 2027-08-13 | 64346 | 11740 | 1193 | 2348 | 10200 | 5997 | 7540 | 42730 | 79627 | 45554 | 49054 | 73700.2 | 105946 | 24646.2 | 24646.2 |
| 2027-08-20 | 63226 | 11206 | 1088 | 2088 | 10100 | 5914 | 7330 | 42770 | 77608 | 43522 | 47022 | 72039.4 | 107978 | 25017.4 | 25017.4 |
| 2027-08-27 | 59025 | 10444 | 966 | 1847 | 10000 | 5641 | 7110 | 42870 | 72282 | 37943 | 41443 | 67406.6 | 113557 | 25963.6 | 25963.6 |
| 2027-09-03 | 58663 | 9987 | 884 | 1576 | 9900 | 5586 | 6900 | 42970 | 71110 | 36726 | 40226 | 66490.9 | 114774 | 26264.9 | 26264.9 |
| Lowest in the new term |   |   |   |   |   |   |   |   |   |   |   |   | 68349 | 21990.2 | 21990.2 |
| Average loan and usage in the new term |   |   |   |   |   |   |   |   |   | 51506.3 | 55006.3 |   |   |   |   |
| October 16: the hedge account and working capital are shown without the \$318 thousand of excess that was swept the next day. Commitment is the package in use on the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Scenarios**

| Price paths for the Path sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Index, October 16 = 1.00. Columns for path 5 are yours to change. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week ending | 1 Spring wheat spike: wheat | corn | soybeans | margin rate factor | extra wheat written, 000 bu | 2 Dry spring, all grains: wheat | corn | soybeans | margin rate factor | extra wheat written, 000 bu | 3 Winter rally, full bins: wheat | corn | soybeans | margin rate factor | extra wheat written, 000 bu |
| 2026-10-16 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 |
| 2026-10-23 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 |
| 2026-10-30 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 |
| 2026-11-06 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 |
| 2026-11-13 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 |

… (the rest is in the original file)

## Tallgrass\_Request\_Letter.docx

[Open the file](output/Tallgrass_Request_Letter.docx) · Word document, 37 KB

**Osage Plains Grain Cooperative**

October 23, 2026

Terrence Taylor  
Vice President, Relationship Management  
Tallgrass Cooperative Bank, ACB  
Kansas City

**Seasonal facility: renewal request, December 1, 2026 to August 31, 2027**

Dear Terrence,

Thank you for your October 14 terms. Our Finance Committee has approved this request, for your credit committee on November 4:

- **Commitment of \$155 million.** The \$130 million renewal plus a \$25 million increase under Option A.

- **Option B.** Forward contract value in the Borrowing Base, up to \$12 million.

- **Option C.** The \$10 million hedge margin facility. With the Commitment this comes to your \$165 million limit.

**Why we need it.** We plan a loan that peaks at \$83 million in late November and again in early January, and at least \$22 million of Excess Availability all term, at flat prices. Our risk is a rally. In winter it raises the loan on full bins, which the larger Commitment covers. In spring we pay margin on wheat that is contracted but not delivered and has no value in the Borrowing Base. Options B and C cover that. Our board’s standard is no more than a 1 percent chance of falling below your \$5 million minimum on any day of the term. A plain renewal does not meet it, and neither does a larger Commitment alone.

**How margin advances are repaid.** Every futures loss we fund is matched by a gain on hedged grain. If prices fall, the margin comes back and repays the advance. If they do not, the wheat arrives between mid June and late July, enters the Borrowing Base at market value, and is sold. Option C is repaid as that grain is collected.

**What we are doing ourselves.** We are selling 2.5 million bushels of new-crop wheat forward. We are limiting new-crop wheat purchase contracts to 8.0 million bushels, against 11.0 million in our plan, unless matched by further forward sales. We will stop writing them on any day Excess Availability is under \$25 million.

**Please confirm in the commitment letter:**

1.  The Hedge Account’s Net Liquidating Value stays in the Borrowing Base at 90 percent with Option C in place. Our request depends on this.

2.  A margin wire sent by 10:00 a.m. counts in that morning’s Hedge Account balance. Today the base shows the loss a day before it shows our payment. This changes no advance rate.

3.  Option C can be drawn in time for a 10:00 a.m. wire. The present notice deadline is 10:30 a.m.

4.  Option C may fund the margin requirement as well as daily settlements, and Option B counts June and July wheat once delivery is within 180 days.

I can send the model and our position and cash plans whenever they would help. I would like to have documents signed before the current line matures on November 30.

Sincerely,

Carmen Reyes  
Osage Plains Grain Cooperative
