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
            if j < 3: v = scn[snm[j]]["WCSm"[m]][ids[i]] if m < 4 else (1700 / 3 if j == 0 and i in (19, 20, 21) else 0)
            else: v = (1.0 if m < 4 else 0)
            put(ws, f"{L(2+j*5+m)}{r}", round(float(v), 4), "0.00" if m < 4 else "#,##0", inp=j == 4)
widths(ws, {"A": 14}); ws.freeze_panes = "B5"
ws = sheet("Path", "One price path, step by step", "The whole calculation for one path, week by week. This is the sheet to read to see how the model works. Uses the package on the Inputs sheet.", "2E75B6")
put(ws, "A3", "Price path (1 to 5, see Scenarios)", b=True); put(ws, "D3", 1, inp=True, al="center"); dv = DataValidation(type="list", formula1='"1,2,3,4,5"'); ws.add_data_validation(dv); dv.add("D3"); put(ws, "E3", "=INDEX({%s},1,D3)" % ",".join(f'"{x}"' for x in lab), b=True)
h = ["Week ending", "Wheat index", "Corn index", "Soybean index", "Margin factor", "Wheat contracts written to date, 000 bu", "Cost of those contracts, index x bu", "Corn cost", "Soybean cost",
     "(1) Inventory up $000", "(2) Receivables up", "(3) Wheat new-crop: futures loss", "(4) Corn and soybean new-crop: futures loss", "(5) Forward sale brings back", "(6) Margin requirement", "(7) Calls worth", "(8) Option C drawn", "Loan", "Usage",
     "Borrowing Base before B", "Option B value", "Room under Commitment", "Room under Borrowing Base", "Excess Availability", "Days contracts count (wheat share within 180 days)"]
header(ws, 5, h, h=78)
eligW = np.interp([(x - pd.Timestamp("1970-01-01")).days for x in k.wk], [(x - pd.Timestamp("1970-01-01")).days for x in M["me"]], M["elig"])
dates_ = pd.DatetimeIndex(k.wk); bk_ = lq.Book(INP, pm.days()); pos = [min(len(bk_.d) - 1, int(bk_.d.searchsorted(x, side="right") - 1)) for x in dates_]; eligW = bk_.elig180("W")[pos, 0]; eligC = bk_.elig180("C")[pos, 0]; eligS = bk_.elig180("S")[pos, 0]
lastme = [max([j for j in range(nW) if dates_[j] <= (x.to_period("M").start_time)] or [0]) for x in dates_]
for i in range(nW):
    r = 6 + i; p = P0 + i; s = 5 + i; b = r - 1
    ix = lambda m: f"=INDEX(Scenarios!B{s}:Z{s},1,($D$3-1)*5+{m})"
    lw = f"(1-SUM(Plan!T${P0}:T{p})/11000)"
    na = f"IF(A{r}>=DATE(2026,10,30),MAX(Presale_bu*(1-MIN(1,MAX(0,(A{r}-DATE(2027,6,30))/62)))-IF(A{r}>DATE(2027,6,4),MAX(Plan!V{p}-684,0),0)*MIN(1,Presale_bu/2500),0),0)"
    dO = f"(F{r}-SUM(Plan!S${P0}:S{p})-2140)*IF(F{r}>SUM(Plan!S${P0}:S{p})+2140,1,1-Basis_share)*SUM(Plan!T${P0}:T{p})/11000"
    T = f"MAX(0,(DATE(2027,6,25)-A{r})/365)"
    f = [f"=Plan!A{p}", ix(1), ix(2), ix(3), ix(4),
         "=2140" if i == 0 else f"=MIN(MAX(Wheat_limit,2140)+IF(Stop_line=0,SUM(INDEX(Scenarios!B$5:Z{s},0,($D$3-1)*5+5)),0),F{b}+(Plan!S{p}+INDEX(Scenarios!B{s}:Z{s},1,($D$3-1)*5+5))*IF(X{b}>=Stop_line,1,0))",
         "=2140" if i == 0 else f"=G{b}+(F{r}-F{b})*AVERAGE(B{b}:B{r})", "=460" if i == 0 else f"=H{b}+Plan!Z{p}*AVERAGE(C{b}:C{r})^0.8", "=120" if i == 0 else f"=I{b}+Plan!AF{p}*AVERAGE(D{b}:D{r})^0.9",
         f"=(Plan!Q{p}+{dO})*Plan!AJ{p}*(B{r}-1)+(Plan!W{p}+Plan!X{p})*Plan!AK{p}*(C{r}-1)+Plan!AD{p}*Plan!AL{p}*(D{r}-1)+{dO}*(Plan!AJ{p}-0.22)", f"=Plan!F{p}*J{r}/Plan!J{p}",
         f"=6.0225*(F{r}*B{r}-G{r})*{lw}", f"=4.6575*((460+SUM(Plan!Z${P0}:Z{p}))*C{r}^0.8-H{r})+10.735*((120+SUM(Plan!AF${P0}:AF{p}))*D{r}^0.9-I{r})", f"={na}*6.0225*(B{r}-1)",
         f"=((Plan!Q{p}+Plan!R{p}+F{r}*{lw}-Plan!V{p}-{na}+{dO})*Rate_W*MIN(3,MAX(1,B{r}*E{r}))+(Plan!W{p}+Plan!X{p}+Plan!Y{p}+Plan!AB{p}-Plan!AC{p})*Rate_C*MIN(3,MAX(1,C{r}*E{r}))+(Plan!AD{p}+Plan!AE{p}+Plan!AH{p}-Plan!AI{p})*Rate_S*MIN(3,MAX(1,D{r}*E{r})))/5",
         f"=IF(OR(Calls_n=0,{i}<2),0,IF({T}<=0,0,Calls_n*5*EXP(-0.036*{T})*(6.0225*B{r}*NORMSDIST((LN(6.0225*B{r}/Calls_strike)+0.5*0.37^2*{T})/(0.37*SQRT({T})))-Calls_strike*NORMSDIST((LN(6.0225*B{r}/Calls_strike)-0.5*0.37^2*{T})/(0.37*SQRT({T}))))))",
         f"=IF(OptC_size=0,0,MIN(OptC_size,O{r}+MAX(0,L{r}+M{r}-N{r})))",
         f"=Plan!K{p}+J{r}+K{r}+L{r}+M{r}-N{r}+O{r}-Plan!G{p}-P{r}+{'0' if i < 2 else 'Calls_n*5*Calls_prem'}-Q{r}", f"=R{r}+LC_face",
         f"=Adv_inv*(Plan!J{p}+J{r})+Adv_rec*(Plan!F{p}+K{r})+Adv_hedge*IF(AND(OptC_size>0,C_in_base=0),0,1)*O{r}-Plan!H{p}",
         f"=IF(OptB_on=1,MAX(0,MIN(B_cap,B_share*(Y{6+lastme[i]}-N{6+lastme[i]}))),0)", f"=Commitment-S{r}", f"=T{r}+U{r}-S{r}", f"=MIN(V{r},W{r})",
         f"=(L{r}+2140*(6.0225-5.9375)*{lw})*{eligW[i]:.4f}+4.6575*((460+SUM(Plan!Z${P0}:Z{p}))*C{r}^0.8-H{r})*{eligC[i]:.4f}+10.735*((120+SUM(Plan!AF${P0}:AF{p}))*D{r}^0.9-I{r})*{eligS[i]:.4f}"]
    for j, v in enumerate(f): put(ws, f"{L(j+1)}{r}", v, "mmm d, yyyy" if j == 0 else ("0.00" if j < 5 else MON), b=j == 23)
ws["Y5"].value = "Gain that counts toward Option B (delivery within 180 days)"
e = 5 + nW; put(ws, "G3", "Lowest Excess Availability in the term", b=True); put(ws, "J3", f"=MIN(X13:X{e})", MON, b=True, fill="key"); put(ws, "K3", "=IF(J3<Min_EA,\"BREACH of the minimum\",\"Stays above the minimum\")", b=True)
put(ws, "N3", "Weekly, after each call is settled. The nightly run on Results is a little harsher. Old-crop contracts and normal-run sales are close to a wash and are left out here.", col=GREY)
for c in range(1, 26): ws.column_dimensions[L(c)].width = 13
ws.freeze_panes = "B6"; ws.conditional_formatting.add(f"X13:X{e}", CellIsRule(operator="lessThan", formula=["Min_EA"], fill=PatternFill("solid", bgColor="F8CBAD")))
ch = LineChart(); ch.title = "Excess Availability on this path, $ thousands"; ch.height = 8.5; ch.width = 26; ch.add_data(Reference(ws, min_col=24, min_row=5, max_row=e), titles_from_data=True); ch.add_data(Reference(ws, min_col=2, min_row=5, max_row=5), titles_from_data=True) if False else None
ch.set_categories(Reference(ws, min_col=1, min_row=6, max_row=e)); ch.x_axis.number_format = "mmm yy"; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.x_axis.tickLblSkip = 4; ch.y_axis.number_format = "#,##0"; ch.legend = None; ws.add_chart(ch, f"A{e+3}")

# ------------------------------------------------------------------ simulation inside the workbook
C0 = 4; cols = [L(C0 + i) for i in range(nW)]; R0 = 8; R1 = R0 + N - 1
wkst = sheet("Weeks", "Weekly figures the simulation sheets read (linked to Plan, one column per week)", None, "A6A6A6")
wr_rows = {}
fut, o = pm.load_market(INP); qk = o[o.contract == "KEN27"].sort_values("m"); Tk = qk["T"].iloc[0]; zc = (qk.m / np.sqrt(Tk)).values; co = np.polyfit(zc, qk.iv.values, 3)
for nm, v, rr in [("Z_lo", zc.min(), 3), ("Z_hi", zc.max(), 4)] + [(f"Vc{3-j}", co[j], 5 + j) for j in range(4)]:
    put(wkst, f"B{20+rr}", nm, col=GREY); put(wkst, f"C{20+rr}", float(v), "0.00000", inp=True); name(nm, f"Weeks!$C${20+rr}")
put(wkst, "A22", "Volatility curve for July 2027 wheat options, October 16 (cubic in distance from the money / square root of time)", b=True)
defs = [("date", "Week ending", "=Plan!A{p}", "mmm d, yy"), ("loan", "Planned usage", "=Plan!L{p}", K), ("inv", "Inventory", "=Plan!J{p}", K), ("rec", "Receivables", "=Plan!F{p}", K), ("hed", "Hedge account", "=Plan!G{p}", K), ("pay", "Payables", "=Plan!H{p}", K),
        ("f0", "Wheat hedge month $/bu", "=Plan!AJ{p}", "0.0000"), ("wr", "Wheat contracts planned this week", "=Plan!S{p}", K), ("cum", "Planned to date", "=2140+SUM(Plan!S$5:S{p})", K), ("dl", "Share delivered", "=SUM(Plan!T$5:T{p})/11000", "0.00"),
        ("na", "Forward sale still open, net of normal-run sales it replaces", "=IF({c}4>=DATE(2026,10,30),MAX(Presale_bu*(1-MIN(1,MAX(0,({c}4-DATE(2027,6,30))/62)))-IF({c}4>DATE(2027,6,4),MAX(Plan!V{p}-684,0),0)*MIN(1,Presale_bu/2500),0),0)", K),
        ("T", "Years to option expiry", "=IF({i}<2,0,MAX(0,(DATE(2027,6,25)-{c}4)/365))", "0.000"), ("prem", "Premium paid", "=IF({i}<2,0,Calls_n*5*Calls_prem)", K), ("mi", "Month-end column for Option B", None, "0")]
for j, (nm, lab_, f, fmt) in enumerate(defs):
    rr = 4 + j; wr_rows[nm] = rr; put(wkst, f"A{rr}", lab_)
    for i, c in enumerate(cols):
        if nm == "mi":
            m = [x for x in range(len(M["me"])) if M["me"][x] <= dates_[i] - pd.Timedelta(days=4)]; v = (m[-1] + 1) if m else 0
        else: v = f.format(p=P0 + i, c=c, i=i)
        put(wkst, f"{c}{rr}", v, fmt)
widths(wkst, {"A": 56}); wkst.freeze_panes = "D4"
W_ = lambda nm, c: f"Weeks!{c}${wr_rows[nm]}"


def simsheet(nm, title, note, color):
    s = sheet(nm, title, note, color); header(s, 7, ["Path", "Weight", ""] + wk); s.freeze_panes = "D8"
    for c in cols: s[f"{c}7"].number_format = "mmm d, yy"; s.column_dimensions[c].width = 10
    for i in range(N):
        s.cell(R0 + i, 1, i + 1); s.cell(R0 + i, 2, float(M["w"][i])).number_format = "0.00000"
    return s


stored = [("S Wheat", "W", "Wheat price index on the worst day of each week", 4), ("S Wheat avg", "WA", "Wheat price index, week average (what contracts are written at)", 4), ("S Inventory", "dInv", "Change in the value of owned grain, plan bushels, $ thousands", 0),
          ("S Other fwd", "Fo", "Net futures loss on all other contracts: corn, soybeans, old crop, less our planned sales, $ thousands", 0), ("S Margin", "Req", "Margin requirement at plan bushels, $ thousands", 0), ("S Timing", "Tm", "One-day gap between the wire and the bank's posted balance, plan bushels, $ thousands", 0),
          ("S Wheat day", "dW", "Change in the wheat index that day", 4), ("S Margin rate", "mW", "Wheat margin rate, multiple of October 16", 3)]
for nm, key, t, dp in stored:
    s = simsheet(nm, t, f"Stored results of {N} price paths from the Python run. Do not edit.", "A6A6A6")
    a = np.round(g[key].astype(float), dp)
    for i in range(N):
        for j in range(nW): s.cell(R0 + i, C0 + j, float(a[i, j]) if dp else int(a[i, j]))
s = sheet("S Month-end", "Month-end figures for Option B, by path", "Stored. Left block: wheat index. Right block: gain on other eligible contracts, net of losses on planned sales, $ thousands.", "A6A6A6"); nm_ = len(M["me"])
header(s, 7, ["Path", "Weight", ""] + [x.to_pydatetime() for x in M["me"]] + [""] + [x.to_pydatetime() for x in M["me"]])
for rr, lab_, v in ((4, "Share of wheat contracts still open", M["left"]), (5, "Share of those deliverable within 180 days", M["elig"]), (6, "Week it falls in", np.array(M["wkme"]) + 1)):
    put(s, f"A{rr}", lab_, col=GREY)
    for j in range(nm_): put(s, f"{L(4+j)}{rr}", float(v[j]), "0.00")
for j in range(nm_): s[f"{L(4+j)}7"].number_format = s[f"{L(5+nm_+j)}7"].number_format = "mmm d, yy"; s.column_dimensions[L(4 + j)].width = s.column_dimensions[L(5 + nm_ + j)].width = 10
for i in range(N):
    s.cell(R0 + i, 1, i + 1); s.cell(R0 + i, 2, float(M["w"][i]))
    for j in range(nm_): s.cell(R0 + i, 4 + j, round(float(g["Wme"][i, j]), 4)); s.cell(R0 + i, 5 + nm_ + j, int(round(float(g["Elo"][i, j]))))
calc = {n_: simsheet(n_, t, "Formulas. Follows the package and inputs in use.", "2E75B6") for n_, t in [("C Written", "Wheat contracts written to date, thousand bushels (limit and stop applied)"), ("C Cost", "Cost of those contracts, index x bushels"), ("C Forward", "Net futures loss on new-crop wheat, after the forward sale, $ thousands"),
        ("C Margin", "Margin requirement, $ thousands"), ("C Calls", "Value of the July calls, $ thousands"), ("C Usage", "Loans plus letters of credit, $ thousands"), ("C Excess", "Excess Availability on the worst day of each week, $ thousands")]}
cb = sheet("C Option B", "Option B value set at each month-end, $ thousands", "Formulas. Follows the package and inputs in use.", "2E75B6"); header(cb, 7, ["Path", "Weight", ""] + [x.to_pydatetime() for x in M["me"]])
for j in range(nm_): cb[f"{L(4+j)}7"].number_format = "mmm d, yy"; cb.column_dimensions[L(4 + j)].width = 10
sc = lambda x: f"(1+({x}-1)*Price_scale)"
na3 = cols[2]
for n_ in range(N):
    r = R0 + n_
    for i, c in enumerate(cols):
        pc = cols[i - 1] if i else None; w = sc(f"'S Wheat'!{c}{r}")
        calc["C Written"][f"{c}{r}"] = 2140 if i == 0 else f"=MIN(MAX(Wheat_limit,2140),{pc}{r}+{W_('wr',c)}*('C Excess'!{pc}{r}>=Stop_line))"
        calc["C Cost"][f"{c}{r}"] = 2140 if i == 0 else f"={pc}{r}+('C Written'!{c}{r}-'C Written'!{pc}{r})*{sc(chr(39)+'S Wheat avg'+chr(39)+'!'+c+str(r))}"
        calc["C Forward"][f"{c}{r}"] = f"=6.0225*(('C Written'!{c}{r}*{w}-'C Cost'!{c}{r})*(1-{W_('dl',c)})-{W_('na',c)}*({w}-{sc(chr(39)+'S Wheat avg'+chr(39)+'!$'+na3+str(r))}))"
        calc["C Margin"][f"{c}{r}"] = f"={W_('hed',c)}+('S Margin'!{c}{r}-{W_('hed',c)})*Price_scale+(('C Written'!{c}{r}-{W_('cum',c)})*(1-{W_('dl',c)}*Basis_share)-{W_('na',c)})/5*Rate_W*'S Margin rate'!{c}{r}"
        # vol x sqrt(T) inlined through a capped distance from the money
        z = f"MAX(Z_lo,MIN(Z_hi,LN(Calls_strike/(6.0225*{w}))/SQRT({W_('T',c)})))"
        calc["C Calls"][f"{c}{r}"] = 0 if i < 2 or wk[i] >= pd.Timestamp("2027-06-25") else (f"=IF(Calls_n=0,0,Calls_n*5*EXP(-0.036*{W_('T',c)})*(6.0225*{w}*NORMSDIST(LN(6.0225*{w}/Calls_strike)/'C Vol'!{c}{r}+'C Vol'!{c}{r}/2)-Calls_strike*NORMSDIST(LN(6.0225*{w}/Calls_strike)/'C Vol'!{c}{r}-'C Vol'!{c}{r}/2)))")
        dO = f"('C Written'!{c}{r}-{W_('cum',c)})*(1-Basis_share)*{W_('dl',c)}*({W_('f0',c)}*{w}-0.22)"
        calc["C Usage"][f"{c}{r}"] = (f"={W_('loan',c)}+'S Inventory'!{c}{r}*Price_scale*(1+{W_('rec',c)}/{W_('inv',c)})+{dO}+'C Margin'!{c}{r}-{W_('hed',c)}+'C Forward'!{c}{r}+'S Other fwd'!{c}{r}*Price_scale-'C Calls'!{c}{r}+{W_('prem',c)}"
                                      f"-MIN(OptC_size,MAX(0,'C Margin'!{c}{r}+MAX(0,'C Forward'!{c}{r}+'S Other fwd'!{c}{r}*Price_scale)))")
        mi = wkst[f"{c}{wr_rows['mi']}"].value; bv = f"+'C Option B'!{L(3+mi)}{r}" if mi else ""
        dl = "0" if i < 2 or wk[i] >= pd.Timestamp("2027-06-25") else f"IF(Calls_n=0,0,Calls_n*5*NORMSDIST(LN(6.0225*{w}/Calls_strike)/'C Vol'!{c}{r}+'C Vol'!{c}{r}/2)*6.0225)"
        calc["C Excess"][f"{c}{r}"] = (f"=MIN(Commitment,Adv_inv*({W_('inv',c)}+'S Inventory'!{c}{r}*Price_scale+{dO})+Adv_rec*{W_('rec',c)}*(1+'S Inventory'!{c}{r}*Price_scale/{W_('inv',c)})+Adv_hedge*IF(AND(OptC_size>0,C_in_base=0),0,1)*'C Margin'!{c}{r}-{W_('pay',c)}{bv}"
                                       f"+Timing_on*Price_scale*('S Timing'!{c}{r}-Adv_hedge*((('C Written'!{c}{r}-{W_('cum',c)})*(1-{W_('dl',c)}*Basis_share)-{W_('na',c)})*{W_('f0',c)}-{dl})*'S Wheat day'!{c}{r}))-'C Usage'!{c}{r}")
    calc["C Excess"][f"C{r}"] = f"=MIN({cols[7]}{r}:{cols[-1]}{r})"
    for j in range(nm_):
        c = L(4 + j); wc = cols[M["wkme"][j]]; wm = sc(f"'S Month-end'!{c}{r}")
        cb[f"{c}{r}"] = f"=IF(OptB_on=1,MAX(0,MIN(B_cap,B_share*('S Month-end'!{L(5+nm_+j)}{r}*Price_scale+(6.0225*('C Written'!{wc}{r}*{wm}-'C Cost'!{wc}{r})+2140*(6.0225-5.9375))*'S Month-end'!{c}$4*'S Month-end'!{c}$5-{W_('na',wc)}*6.0225*({wm}-{sc(chr(39)+'S Wheat avg'+chr(39)+'!$'+na3+str(r))})))),0)"
    cb[f"A{r}"] = n_ + 1; cb[f"B{r}"] = float(M["w"][n_])
cv = simsheet("C Vol", "Option volatility x square root of time, from the October 16 curve", "Formulas.", "2E75B6")
for n_ in range(N):
    r = R0 + n_
    for i, c in enumerate(cols):
        if 2 <= i and wk[i] < pd.Timestamp("2027-06-25"):
            z = f"MAX(Z_lo,MIN(Z_hi,LN(Calls_strike/(6.0225*{sc(chr(39)+'S Wheat'+chr(39)+'!'+c+str(r))}))/SQRT({W_('T',c)})))"
            cv[f"{c}{r}"] = f"=SQRT({W_('T',c)})*(Vc0+{z}*(Vc1+{z}*(Vc2+{z}*Vc3)))"
for s in calc.values():
    for row in s.iter_rows(min_row=R0, max_row=R1, min_col=C0, max_col=C0 + nW - 1):
        for x in row: x.number_format = "#,##0"
calc["C Excess"]["C7"] = "Lowest in term"; calc["C Excess"].column_dimensions["C"].width = 14
name("Sim_low", f"'C Excess'!$C${R0}:$C${R1}"); name("Sim_wt", f"'C Excess'!$B${R0}:$B${R1}")

# ------------------------------------------------------------------ Results
ws = sheet("Results", "Full results: 100,000 price paths, every business day", "Fixed results of the Python run (code folder). Chance that Excess Availability falls under $5 million on any day from December 1, 2026 to August 31, 2027.", "C00000")
header(ws, 4, ["Request and own steps", "Chance of a shortfall", "About 1 in", "If margin wires count the same morning", "Lowest point, worst 1 path in 100, $000"], h=48); r = 5
for n_, v in st_.items():
    b = n_ in ("Recommended", "Kevin: Option A to $165M", "Renewal only, $130M"); put(ws, f"A{r}", n_, b=b); put(ws, f"B{r}", v["p"], "0.0%" if v["p"] > .02 else "0.00%", b=b); put(ws, f"C{r}", f"=IF(B{r}>0,1/B{r},0)", "#,##0", b=b); put(ws, f"D{r}", v["p_settled"], "0.0%" if v["p_settled"] > .02 else "0.00%"); put(ws, f"E{r}", v["worst1pct"], MON)
    if n_ == "Recommended":
        for c in "ABCDE": ws[f"{c}{r}"].fill = fills["key"]
    r += 1
put(ws, f"A{r}", "Sampling error at 100,000 paths is about 0.03 points either way near 1 percent. The bigger doubt is the price assumption: see below.", col=GREY); r += 2
put(ws, f"A{r}", "How much the answer moves", b=True); r += 1; header(ws, r, ["What changes", "Recommended", "Renewal only, $130M", "Kevin: Option A to $165M", "Paths"], h=32); r += 1
for n_, v in sens.items():
    put(ws, f"A{r}", n_)
    for c, x in (("B", "Recommended"), ("C", "Renewal only, $130M"), ("D", "Kevin: Option A to $165M")):
        if x in v: put(ws, f"{c}{r}", v[x]["p"], "0.0%" if v[x]["p"] > .02 else "0.00%")
    put(ws, f"E{r}", list(v.values())[0]["n"], "#,##0"); r += 1
r += 1; put(ws, f"A{r}", "Where and when the first shortfall comes", b=True); r += 1; header(ws, r, ["", "Renewal only, $130M", "Kevin: Option A to $165M", "Recommended"], h=32); r += 1
dn = ["Renewal only, $130M", "Kevin: Option A to $165M", "Recommended"]
months = sorted({m for n_ in dn for m in det[n_]["first"]})
for m in months:
    put(ws, f"A{r}", pd.Timestamp(m + "-01").strftime("%B %Y"))
    for c, n_ in zip("BCD", dn): put(ws, f"{c}{r}", det[n_]["first"].get(m, 0), "0.00%")
    r += 1
for lab_, f, fmt in [("Commitment is the limit that breaks", lambda x: x["commit"], "0.00%"), ("Borrowing Base is the limit that breaks", lambda x: x["base"], "0.00%"), ("Chance on the single worst day", lambda x: x["worst_day"], "0.00%"), ("   that day", lambda x: x["worst_day_date"], None), ("Wheat price at first shortfall, middle case, x October 16", lambda x: x["wheat_at_breach"][1], "0.00"), ("Highest loan, middle path, $000", lambda x: x["peak_loan"][0], K), ("Highest loan, 1 path in 100, $000", lambda x: x["peak_loan"][2], K), ("Average wheat refused, 000 bu", lambda x: x["avg_turned_away"], K), ("Shortfall before December 1 at this structure", lambda x: x["pre_dec"], "0.000%")]:
    put(ws, f"A{r}", lab_, b=lab_.startswith("C"))
    for c, n_ in zip("BCD", dn): put(ws, f"{c}{r}", f(det[n_]), fmt, al="right")
    r += 1
put(ws, f"A{r}", "Stop line of $25 million reached at least once by mid June"); put(ws, f"D{r}", det["Recommended"]["under25_by_mid_june"], "0%", al="right"); r += 1
put(ws, f"A{r}", "This block uses 40,000 paths, so totals differ slightly from the top table.", col=GREY); r += 2
put(ws, f"A{r}", "Severe scenarios", b=True); r += 1
for n_ in snm:
    put(ws, f"A{r}", n_, b=True); r += 1; ws.merge_cells(f"A{r}:G{r}"); put(ws, f"A{r}", scn[n_]["text"], wrap=True, col=GREY); ws.row_dimensions[r].height = 46; r += 1
    header(ws, r, ["", "Lowest Excess Availability $000", "On", "First day under $5 million", "Business days under", "Highest loan $000", "Limit at the low"], h=34); r += 1
    for lab_, v in scn[n_]["rows"].items():
        put(ws, f"A{r}", lab_)
        for c, x, fm in zip("BCDEFG", [v["low"], v["date"], v["first"] or "none", v["days"], v["loan"], v["side"]], [MON, None, None, "0", K, None]): put(ws, f"{c}{r}", x, fm, al="right")
        if v["low"] < 5000: ws[f"B{r}"].fill = PatternFill("solid", fgColor="F8CBAD")
        r += 1
    r += 1
widths(ws, {"A": 60, "B": 18, "C": 18, "D": 20, "E": 18, "F": 16, "G": 18})
# chart data: range of Excess Availability by date
put(ws, "J3", "Excess Availability by date, $000 (20,000 paths)", b=True); header(ws, 4, ["Date", "Renewal: middle", "Renewal: worst 5 in 100", "Renewal: worst 1 in 100", "Recommended: middle", "Recommended: worst 5 in 100", "Recommended: worst 1 in 100", "Minimum"], c0=10)
for i in range(0, len(det["dates"]), 5):
    rr = 5 + i // 5; put(ws, f"J{rr}", pd.Timestamp(det["dates"][i]).to_pydatetime(), "mmm d, yy")
    for j, (n_, q_) in enumerate([(dn[0], 2), (dn[0], 1), (dn[0], 0), (dn[2], 2), (dn[2], 1), (dn[2], 0)]): put(ws, f"{L(11+j)}{rr}", det[n_]["ea_pct"][q_][i], MON)
    put(ws, f"Q{rr}", "=Min_EA", K)
for c in "JKLMNOPQ": ws.column_dimensions[c].width = 14

# ------------------------------------------------------------------ Prices
ws = sheet("Prices", "Where the price moves come from", "Size of moves: October 16 option settlements. Shape of days and link between grains: futures_nearby_history.csv.", "7F7F7F")
header(ws, 4, ["Contract", "Grain", "Options expire", "Futures $/bu", "Volatility priced by at-the-money options"], h=48); r = 5
for i in range(len(res["vols"]["contract"])):
    for c, v, fm in zip("ABCDE", [res["vols"]["contract"][i], {"W": "Wheat", "C": "Corn", "S": "Soybeans"}[res["vols"]["grain"][i]], res["vols"]["expiry"][i], res["vols"]["settle"][i] / 100, res["vols"]["atm_vol"][i]], [None, None, None, "0.0000", "0.0%"]): put(ws, f"{c}{r}", v, fm)
    r += 1
r += 1; header(ws, r, ["Volatility used for each stretch", "Wheat", "Corn", "Soybeans"]); r += 1
for j, t in enumerate(["October 16 to the first expiry", "to the February expiry", "to the April expiry", "to the June expiry and after"]):
    put(ws, f"A{r}", t)
    for c, gg in zip("BCD", "WCS"): put(ws, f"{c}{r}", res["period_vols"][gg]["vols"][j], "0.0%")
    r += 1
put(ws, f"A{r}", "New-crop month moves, as a share of old crop"); put(ws, f"B{r}", 1.0, "0.00"); put(ws, f"C{r}", res["period_vols"]["C"]["newcrop_scale"], "0.00"); put(ws, f"D{r}", res["period_vols"]["S"]["newcrop_scale"], "0.00"); r += 1
put(ws, f"A{r}", "Actual volatility, last three years", b=True)
for c, v in zip("BCD", res["hist_vol"]): put(ws, f"{c}{r}", v, "0.0%", b=True)
r += 2; header(ws, r, ["Daily moves together (correlation)", "Wheat", "Corn", "Soybeans"]); r += 1
for j, t in enumerate(["Wheat", "Corn", "Soybeans"]):
    put(ws, f"A{r}", t)
    for c, v in zip("BCD", res["corr"][j]): put(ws, f"{c}{r}", v, "0.00")
    r += 1
r += 1
for t in ["Central case: blocks of 10 real days, all three grains together, are drawn from the last three years and stretched so their size matches what options priced on October 16. No trend is assumed.",
          "Why not the three-year history as it stands: it holds no year like 2022. Options price wheat moves about a third bigger.",
          "Harsher case: a second price model is fitted to the whole range of strikes, including the far-out calls. It gives rallies a fatter tail. The table at right shows the fit.",
          "Call prices carry a charge for risk on top of a forecast, so the harsher case likely overstates the odds. I show it as the pessimistic end, not the base.",
          "Margin rates follow price times volatility, half from options and half from the last 20 days, never below today's rate and never above three times it."]:
    ws.merge_cells(f"A{r}:E{r}"); put(ws, f"A{r}", t, wrap=True); ws.row_dimensions[r].height = 48; r += 1
header(ws, 4, ["Contract", "Strike / futures", "Option market volatility", "Harsher model volatility"], c0=8)
for i, x in enumerate(smile.itertuples()):
    for c, v, fm in zip("HIJK", [x.contract, x.strike_to_futures, x.market_iv, x.model_iv], [None, "0.00", "0.0%", "0.0%"]): put(ws, f"{c}{5+i}", v, fm)
widths(ws, {"A": 46, "B": 13, "C": 16, "D": 13, "E": 18, "H": 12, "I": 12, "J": 14, "K": 14})

# ------------------------------------------------------------------ Checks
ws = sheet("Checks", "Do the files agree, and does the workbook agree with the full run", None, "7F7F7F"); header(ws, 3, ["Check", "A", "B", "Difference", "Comment"]); r = 4
oc = pd.read_csv(INP + "open_contracts_20261016.csv"); net = {}
for gg, nm in (("W", ["HRW WHEAT"]), ("C", ["CORN", "MILO"]), ("S", ["SOYBEANS"])): x = oc[oc.grain.isin(nm)]; net[gg] = (x[x.side == "PURCHASE"].open_bu.sum() - x[x.side == "SALE"].open_bu.sum()) / 1000
chk = [("Wheat: owned plus contracts less sales (000 bu) / hedge statement", 6300 + net["W"], 1440 * 5, "Within rounding to 5,000 bushels"), ("Corn and milo", 6407 + net["C"], 1844 * 5, "Within rounding"), ("Soybeans", 2484 + net["S"], 514 * 5, "Within rounding"),
       ("Margin requirement on statement / contracts x rates ($000)", 5930.76, 1440 * 1.815 + 1844 * 1.155 + 514 * 2.31, "Agrees"), ("New-crop wheat written by plan end / Homer's 11.0 million", 2140 + tab["W"].wr.sum(), 11000, "Agrees"),
       ("Cash plan inventory / bushels x price deck, largest weekly gap ($000)", float(max(abs(tab["W"].own * (f0["W"] - .22) - k.iW).max(), abs(tab["C"].own * (f0["C"] - .12) - k.iC).max(), abs(tab["S"].own * (f0["S"] - .45) - k.iS).max())), 0, "Rounding"),
       ("Sibley in the cash plan / remaining on the contract ($000)", 5500, 5500, "All in, February 26 to May 7")]
for t, a, b, cm in chk: put(ws, f"A{r}", t); put(ws, f"B{r}", float(a), "#,##0.0"); put(ws, f"C{r}", float(b), "#,##0.0"); put(ws, f"D{r}", f"=B{r}-C{r}", "#,##0.0;(#,##0.0);0.0"); put(ws, f"E{r}", cm, col=GREY); r += 1
r += 1; put(ws, f"A{r}", "Workbook simulation against the full run", b=True); r += 1; header(ws, r, ["Package", "Workbook", "Full run", "Difference", "Comment"]); r += 1; LIVE0 = r
LV = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else {}
for n_, f in (("Recommended", "Recommended"), ("Renewal only", "Renewal only, $130M"), ("Kevin: Option A", "Kevin: Option A to $165M"), ("All bank, nothing of ours", "A to $155M + B + C (all the bank offers)")):
    put(ws, f"A{r}", n_); put(ws, f"B{r}", LV.get(n_, None), "0.0%"); put(ws, f"C{r}", st_[f]["p"], "0.0%"); put(ws, f"D{r}", f"=B{r}-C{r}", "0.0%"); put(ws, f"E{r}", "Recorded when the workbook was built, package by package", col=GREY); r += 1
put(ws, f"A{r}", "Package in use now"); put(ws, f"B{r}", "=SUMPRODUCT(Sim_wt,--(Sim_low<Min_EA))", "0.0%", b=True); put(ws, f"E{r}", "Live", col=GREY); r += 2
for t in [f"The workbook holds {N} paths, picked more heavily from the bad end and weighted back. It works week by week on the worst day of each week.", "Use it to see which way a change pushes the answer and by about how much. Quote the full run."]: put(ws, f"A{r}", t, col=GREY); r += 1
widths(ws, {"A": 66, "B": 14, "C": 14, "D": 14, "E": 56})

# ------------------------------------------------------------------ Notes
ws = sheet("Notes", "How it works, what I assumed, and how to rerun it", None, "7F7F7F"); r = 3
NOTES = [("How to use it", ["1. Inputs: choose a package in C4, or change the yellow cells in the last column and choose 5. The Answer sheet shows the new result.", "2. Path: choose a price path in D3 and read across. Every step of the calculation is there for one path.", "3. The workbook recalculates about 200,000 formulas. Expect a few seconds.", "4. For a number to quote, rerun the Python: python run_all.py, scenarios.py, make_sample.py, build_workbook.py. See README.txt in the code folder."]),
 ("What a shortfall is", ["Policy FIN-07, 3.1 and 3.2: Excess Availability under $5 million on any business day in the term. The chance is counted over the whole term, not at one date.", "Excess Availability = the lesser of the Commitment and the Borrowing Base, less loans and letters of credit."]),
 ("Why a rally hurts", ["We are short futures against every bushel we own or have contracted. When prices rise we pay the loss in cash by 10:00 the next morning.", "On grain we own, the Borrowing Base rises by 85 cents for each dollar we pay. On grain contracted but not delivered it rises by nothing (Schedule 1, note 1)."]),
 ("What I assumed", ["Prices have no trend. Basis stays at plan, as the policy says.", "Old-crop contracts and normal-run sales are priced about four weeks before they ship (Homer). Receivables move with prices; payables stay at plan.",
   "Corn and soybean new crop move with old crop, scaled to their own option prices.", "The forward sale is signed and hedged by October 30 and ships evenly in July and August. Once it ships it replaces normal-run summer sales bushel for bushel.",
   "The wheat limit works first come, first served. The stop is checked against the last reported Excess Availability and lifts when it recovers.", "Two in three bushels refused are lost; they also leave our summer inventory and loan. One in three comes in on a basis contract, which needs no hedge.",
   "Option C is drawn first for every deposit and settlement, up to the requirement plus the net loss on contracts not yet delivered. Old-crop inventory is left out of that count, which is cautious.",
   "Option B: value is fixed at the last business day of each month, net of losses on our own fixed-price sales, counting only contracts that deliver within 180 days. June wheat starts to count at December month-end.",
   "Bank timing as written: the Borrowing Base on any morning uses the hedge account at last night's close, so a loss wired at 10:00 raises the loan before the account shows it.", "Calls are valued on the October 16 volatility curve, with no credit for volatility rising. They are taken as bought by October 30 at October 16 prices. The memo allows until November 13, so the real price will differ.",
   "Term SOFR is not in the folder; 3.6% is assumed. It does not affect any extra cost except in the renewal interest line."]),
 ("What is not in the numbers", ["A member or buyer who does not perform. Basis moves. A change in advance rates under 2.05(c). Interest on money borrowed for margin. A strike, outage or late harvest.", "The present line, to November 30: about a 0.8 percent chance of a shortfall before it matures if nothing changes, nearly all from the $130 million ceiling.", "The facility ends August 31, 2027 with about $38 million planned outstanding. The next renewal has to be in hand before then."])]
for t, ls in NOTES:
    put(ws, f"A{r}", t, b=True, col=NAVY); r += 1
    for x in ls: put(ws, f"A{r}", x, wrap=True); ws.row_dimensions[r].height = 15.5 * (1 + len(x) // 125); r += 1
    r += 1
ws.column_dimensions["A"].width = 125

# ------------------------------------------------------------------ Answer
ws = ans; put(ws, "A2", "Osage Plains Grain Cooperative. Seasonal line, December 1, 2026 to August 31, 2027. October 16, 2026 settlements.", col=GREY)
put(ws, "A4", "The request", b=True, fill="sub"); put(ws, "B4", None, fill="sub"); put(ws, "C4", None, fill="sub")
for i, (a, b) in enumerate([("Commitment", "=Inputs!E7*1000"), ("Option B: forward contract value", "Yes"), ("Option C: hedge margin facility", "=Inputs!E9*1000"), ("Our side: new-crop wheat sold forward now, bushels", "=Inputs!E10*1000"), ("Our side: limit on new-crop wheat contracts, bushels", "=Inputs!E11*1000"), ("Our side: stop new wheat contracts when Excess Availability is under", "=Inputs!E12*1000"), ("Our side: July $8.00 wheat calls, premium", "=Inputs!E13*5*Inputs!E15*1000")]):
    put(ws, f"A{5+i}", a); put(ws, f"B{5+i}", b, "$#,##0" if i in (0, 2, 5, 6) else "#,##0", b=True, al="right")
header(ws, 13, ["Chance of a shortfall over the term (policy limit 1%)", "Full run", "About 1 in", "Cost over a plain renewal, $000"], h=32)
res0 = 5; order = list(st_); rr = 14
for n_, lab_, cc in [("Renewal only, $130M", "Renew at $130 million", "C"), ("Kevin: Option A to $165M", "Kevin: Option A to $165 million", "D"), ("A to $155M + B + C (all the bank offers)", "Everything the bank offers, nothing on our side", "E"), ("Own steps only (no bank change)", "Our own steps, no change at the bank", None), ("Recommended", "Recommended: bank package and our own steps", "B")]:
    b = n_ == "Recommended"; s = res0 + order.index(n_)
    put(ws, f"A{rr}", lab_, b=b, fill="key" if b else None); put(ws, f"B{rr}", f"=Results!B{s}", "0.0%", b=b, fill="key" if b else None); put(ws, f"C{rr}", f"=Results!C{s}", "#,##0", b=b, fill="key" if b else None)
    put(ws, f"D{rr}", f"=Cost!{cc}{COST['tot']}" if cc else f"=Cost!B{COST['own']}", "#,##0", b=b, fill="key" if b else None); rr += 1
put(ws, "A20", "Live: the package now chosen on Inputs", b=True); put(ws, "B20", "=INDEX(Inputs!E6:I6,1,Package)", b=True, al="right")
put(ws, "A21", f"Chance of a shortfall, workbook simulation ({N} paths, approximate)"); put(ws, "B21", "=SUMPRODUCT(Sim_wt,--(Sim_low<Min_EA))", "0.0%", b=True, inp=False, fill="key"); put(ws, "C21", '=IF(B21<=0.01,"Meets the policy","Does not meet the policy")', b=True)
put(ws, "A22", "Cost over a plain renewal, $ thousands"); put(ws, "B22", f"=INDEX(Cost!B{COST['tot']}:F{COST['tot']},1,Package)", "#,##0", b=True, fill="key")
ws["C21"].alignment = Alignment(indent=1)
put(ws, "A24", "Recommended package if extreme price moves come as often as option prices imply (pessimistic end, full run)"); put(ws, "B24", sens["Extreme moves as dear as the option market prices them"]["Recommended"]["p"], "0.0%", b=True)
put(ws, "A23", "Lowest Excess Availability if prices do not move, $ thousands (before Options B and C)"); put(ws, "B23", f"=Plan!P{P1+2}", "#,##0", b=True, fill="key")
ch = LineChart(); ch.title = "Excess Availability, worst 5 paths in 100, $ thousands"; ch.height = 9; ch.width = 24; rs = wb["Results"]; nl = 5 + (len(det["dates"]) - 1) // 5
for c_, colr in ((12, "7F7F7F"), (15, "2E75B6"), (17, "C00000")):
    ch.add_data(Reference(rs, min_col=c_, min_row=4, max_row=nl), titles_from_data=True); ch.series[-1].graphicalProperties.line.solidFill = colr; ch.series[-1].graphicalProperties.line.width = 22000; ch.series[-1].smooth = False
ch.set_categories(Reference(rs, min_col=10, min_row=5, max_row=nl)); ch.x_axis.number_format = "mmm yy"; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.number_format = "#,##0"; ch.x_axis.tickLblSkip = 4; ch.x_axis.tickLblPos = "low"; ch.legend.position = "b"; ws.add_chart(ch, "A26")
r = 46
for t in ["Yellow cells with blue type are inputs. Black is calculated. Blue tabs starting with C calculate the simulation; grey tabs starting with S hold its stored price paths.", "The full run is fixed until the Python is rerun. The live line above moves when you change an input."]: put(ws, f"A{r}", t, col=GREY); r += 1
widths(ws, {"A": 92, "B": 20, "C": 24, "D": 20})
order_ = ["Answer", "Inputs", "Cost", "Results", "Path", "Kevin check", "Plan", "Scenarios", "Prices", "Checks", "Notes", "Weeks", "C Excess", "C Usage", "C Forward", "C Margin", "C Option B", "C Calls", "C Vol", "C Written", "C Cost"] + [x[0] for x in stored] + ["S Month-end"]
for x in ("Answer", "Inputs", "Cost", "Kevin check", "Path", "Prices"): wb[x].page_setup.fitToHeight = 1
wb["Answer"].page_setup.orientation = "portrait"
wb._sheets = [wb[x] for x in order_]; wb.active = 0
wb.calculation.fullCalcOnLoad = True
wb.save(XL); print("saved", XL, N, "paths")
