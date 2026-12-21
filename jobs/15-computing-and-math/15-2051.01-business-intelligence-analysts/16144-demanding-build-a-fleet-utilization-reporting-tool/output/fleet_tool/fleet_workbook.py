"""Writes the branch workbook. Called by build_fleet_tool.py - don't run it by itself.

Only uses functions that work in Excel 2016 (no FILTER, XLOOKUP, SORT or MAXIFS), no macros and no
outside connections: the workbook carries its own data on the Data and Units sheets."""
import math

import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Protection, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.pagebreak import Break

INK, GREY = "1F2A36", "5F6B76"
HEAD = PatternFill("solid", fgColor="1F3A4D")
BAND = PatternFill("solid", fgColor="EAF0F3")
PICK = PatternFill("solid", fgColor="FFF2B3")
CALLS = {"BUY": "D5EBD8", "SELL": "F6D5D0", "MOVE": "FCE7C3", "LEAVE ALONE": "EDEFF1"}
LINE = Side(style="thin", color="C9D1D7")
BOX = Border(bottom=LINE)
PTS = '+0.0" pts";-0.0" pts";0.0" pts"'
PCT, PCT0, USD, NUM, YRS = "0.0%", "0%", '$#,##0', "#,##0", "0.0"


def cell(ws, ref, v=None, fmt=None, bold=False, color=INK, fill=None, size=11, wrap=False, h=None, v_="center", italic=False, border=None):
    c = ws[ref]
    if v is not None:
        c.value = v
    c.font = Font(name="Calibri", size=size, bold=bold, color=color, italic=italic)
    c.alignment = Alignment(horizontal=h, vertical=v_, wrap_text=wrap)
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    if border:
        c.border = border
    return c


def header(ws, row, labels, col=1, height=32):
    for i, t in enumerate(labels):
        cell(ws, f"{L(col + i)}{row}", t, bold=True, color="FFFFFF", fill=HEAD, size=10, wrap=True,
             h="left" if i == 0 else "center")
    ws.row_dimensions[row].height = height


def widths(ws, w):
    for i, x in enumerate(w, 1):
        ws.column_dimensions[L(i)].width = x


def para(ws, row, text, c1, c2, bold=False, color=INK, size=11, italic=False, pad=5):
    """Wrapped text across columns, with the row made tall enough to show it all."""
    a, b = L(c1), L(c2)
    ws.merge_cells(f"{a}{row}:{b}{row}")
    cell(ws, f"{a}{row}", text, bold=bold, color=color, size=size, wrap=True, v_="center", italic=italic)
    room = sum(ws.column_dimensions[L(i)].width or 9 for i in range(c1, c2 + 1)) * 11 / size * 1.02
    lines = sum(max(1, math.ceil(len(p) / room)) for p in str(text).split("\n"))
    ws.row_dimensions[row].height = lines * size * 1.38 + pad
    return row + 1


def section(ws, row, text, c2):
    ws.merge_cells(f"A{row}:{L(c2)}{row}")
    cell(ws, f"A{row}", text, bold=True, size=13, color="1F3A4D")
    for i in range(1, c2 + 1):
        ws[f"{L(i)}{row}"].border = Border(bottom=Side(style="medium", color="1F3A4D"))
    ws.row_dimensions[row].height = 24
    return row + 1


def page(ws, landscape=True, tall=0, rows=None):
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.paperSize = 1
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, tall
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.5
    ws.page_margins.top = ws.page_margins.bottom = 0.5
    ws.oddFooter.center.text = "&A   page &P of &N"
    if rows:
        ws.print_title_rows = rows


def mon(d, long=False):
    return pd.Timestamp(d).strftime("%B %Y" if long else "%b %Y")


def updown(x, up="up", down="down", flat="about the same", tol=0.0005):
    return flat if abs(x) < tol else up if x > 0 else down


def money(x):
    return f"${x:,.0f}"


def write(out, D, G, um, W, S, kpis, rt, rate_tbl, wl, act, buys, octo, moves, tie, late, notes):
    a, b, la, lb = W
    asof = D["asof"]
    br = D["branches"].sort_values("BR")
    bn = dict(zip(br.BR, br.NAME))
    wb = Workbook()
    ans = wb.active
    ans.title = "Answers"
    look, wat, unt, chk, how, dat, uni, lst, cal = [wb.create_sheet(t) for t in
        ("Look up", "Watch list", "Units to act on", "Checks", "How it's figured", "Data", "Units", "Lists", "Calc")]
    for ws in (ans, look, wat, unt, chk, how):
        ws.sheet_view.showGridLines = False
    for ws, color in ((ans, "1F3A4D"), (look, "E0B400"), (wat, "1F3A4D"), (unt, "1F3A4D"), (chk, "8A969F"), (how, "8A969F"),
                      (dat, "C9D1D7"), (uni, "C9D1D7"), (lst, "C9D1D7")):
        ws.sheet_properties.tabColor = color
    cal.sheet_state = "hidden"

    nrow = data_sheet(dat, um, D)
    first_last = {}
    for i, u in enumerate(um.UNIT, start=2):
        first_last.setdefault(u, [i, i])[1] = i
    fl = units_sheet(uni, D, G, first_last, bn)
    nclass = lists_sheet(lst, D, um, br)
    lookup(look, cal, nrow, len(fl), nclass, D, um, br, W)
    tot = answers(ans, D, um, W, S, kpis, rt, wl, act, buys, octo, moves, bn)
    watch(wat, wl, W, S)
    units_to_act(unt, act, buys, asof)
    checks(chk, D, um, tie, late, notes, W, tot, nrow, bn)
    explain(how, D, um, W, S, kpis, octo, rt)
    wb.calculation.fullCalcOnLoad = True
    wb.properties.creator = "Pole Mountain Equipment Rental"
    wb.properties.title = f"Fleet utilization through {mon(asof, True)}"
    wb.save(out)


# ---------------------------------------------------------------------------
def data_sheet(ws, um, D):
    grp = dict(zip(D["classes"].CAT_CLASS, D["classes"].GROUP))
    cols = ["Unit", "Cat-class", "Group", "Home branch", "Month", "Days in fleet", "Days on rent", "Days in shop",
            "First cost x days in fleet", "First cost x days on rent", "Rent", "First cost at month end", "First cost x age at month end"]
    header(ws, 1, cols, height=45)
    f = um[["UNIT", "CAT_CLASS", "HOME_BR", "MONTH", "DAYS_OWNED", "DAYS_RENT", "DAYS_SHOP", "COST_DAYS", "COST_DAYS_RENT", "RENT",
            "COST_MONTH_END", "COST_X_AGE"]]
    for r in f.itertuples(index=False):
        ws.append([r.UNIT, r.CAT_CLASS, grp[r.CAT_CLASS], r.HOME_BR, r.MONTH.to_pydatetime(), r.DAYS_OWNED, r.DAYS_RENT, r.DAYS_SHOP,
                   r.COST_DAYS, r.COST_DAYS_RENT, round(r.RENT, 4), r.COST_MONTH_END, round(r.COST_X_AGE, 2)])
    n = len(f) + 1
    for row in ws.iter_rows(min_row=2, max_row=n, min_col=5, max_col=13):
        row[0].number_format = "mmm yyyy"
        for c in row[4:]:
            c.number_format = "#,##0"
        row[6].number_format = "#,##0.00"
    widths(ws, [9, 10, 11, 9, 10, 9, 9, 9, 14, 14, 12, 13, 14])
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:M{n}"
    return n


def units_sheet(ws, D, G, first_last, bn):
    f = D["fleet"]
    header(ws, 1, ["Unit", "Cat-class", "Description", "Group", "Make and model", "Model year", "Bought new", "First cost", "Book cost",
                   "Came from", "Home now", "Status", "First data row", "Last data row", "Old tag"], height=32)
    g = dict(zip(D["classes"].CAT_CLASS, zip(D["classes"].DESCRIPTION, D["classes"].GROUP)))
    for i, r in enumerate(f.itertuples()):
        sold = pd.notna(r.DISPOSED)
        st = f"Sold {r.DISPOSED:%m/%d/%y}" if sold else G.now(i)
        fr = first_last.get(r.UNIT, (0, 0))
        ws.append([r.UNIT, r.CAT_CLASS, g[r.CAT_CLASS][0], g[r.CAT_CLASS][1], f"{r.MAKE} {r.MODEL}", r.MODEL_YR,
                   r.BOUGHT_NEW.to_pydatetime(), r.FIRST_COST, r.BOOK_COST, "Snowy Range" if r.SOURCE == "A" else "Bought by us",
                   "Sold" if sold else bn[r.BR], st, fr[0], fr[1], r.PRIOR_TAG if isinstance(r.PRIOR_TAG, str) else None])
    n = len(f) + 1
    for row in ws.iter_rows(min_row=2, max_row=n, min_col=7, max_col=9):
        row[0].number_format = "mm/dd/yyyy"
        row[1].number_format = row[2].number_format = USD
    widths(ws, [9, 10, 25, 11, 22, 8, 12, 11, 11, 14, 13, 15, 10, 10, 10])
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = f"A1:O{n}"
    return f


SORTS = ["Most idle money first", "Busiest first", "Most rent first", "Unit number"]


def lists_sheet(ws, D, um, br):
    header(ws, 1, ["Branch", "Code test", "Cat-class", "Class test", "Group test", "Month", "Sort units by"], height=20)
    B = [("All branches", ">0")] + [(n, f"={b}") for b, n in zip(br.BR, br.NAME)]
    C = [("All cat-classes", ">0", "*")]
    C += [(f"All {g}", ">0", g) for g in D["classes"].GROUP.drop_duplicates()]
    C += [(f"{c} - {d}", f"={c}", "*") for c, d in zip(D["classes"].CAT_CLASS, D["classes"].DESCRIPTION)]
    M = sorted(um.MONTH.unique())
    for i, (n, t) in enumerate(B, 2):
        ws[f"A{i}"] = n
        ws[f"B{i}"].value = t
        ws[f"B{i}"].data_type = "s"
    for i, (n, t, g) in enumerate(C, 2):
        ws[f"C{i}"], ws[f"E{i}"] = n, g
        ws[f"D{i}"].value = t
        ws[f"D{i}"].data_type = "s"
    for i, m in enumerate(M, 2):
        ws[f"F{i}"] = pd.Timestamp(m).to_pydatetime()
        ws[f"F{i}"].number_format = "mmm yyyy"
    for i, s in enumerate(SORTS, 2):
        ws[f"G{i}"] = s
    widths(ws, [16, 10, 32, 10, 12, 11, 24])
    return dict(B=len(B) + 1, C=len(C) + 1, M=len(M) + 1, S=len(SORTS) + 1)


def lookup(ws, cal, nrow, nunit, n, D, um, br, W):
    a, b, la, lb = W
    widths(ws, [13, 11, 23, 27, 8, 12, 8, 12, 9, 9, 10, 10, 9, 12, 10, 12])
    cell(ws, "A1", "Look up any branch, cat-class and stretch of months", bold=True, size=16, color="1F3A4D")
    cell(ws, "A2", "Pick from the four yellow boxes. Everything below follows. If Excel shows a yellow bar across the top, click Enable Editing first.",
         color=GREY, italic=True)
    picks = [("Branch", "All branches", f"Lists!$A$2:$A${n['B']}"), ("Cat-class", "All cat-classes", f"Lists!$C$2:$C${n['C']}"),
             ("From month", a.to_pydatetime(), f"Lists!$F$2:$F${n['M']}"), ("To month", b.to_pydatetime(), f"Lists!$F$2:$F${n['M']}")]
    for i, (t, v, src) in enumerate(picks, 4):
        cell(ws, f"A{i}", t, bold=True)
        ws.merge_cells(f"B{i}:C{i}")
        c = cell(ws, f"B{i}", v, fill=PICK, bold=True, h="left", fmt="mmm yyyy" if i > 5 else None)
        ws[f"C{i}"].fill = PICK
        edge = Side(style="thin", color="B08F00")
        ws[f"B{i}"].border = Border(left=edge, top=edge, bottom=edge)
        ws[f"C{i}"].border = Border(right=edge, top=edge, bottom=edge)
        c.protection = Protection(locked=False)
        ws[f"C{i}"].protection = Protection(locked=False)
        dv = DataValidation(type="list", formula1=src, allow_blank=False, showErrorMessage=True,
                            errorTitle="Pick from the list", error="Please pick one from the drop-down list.")
        ws.add_data_validation(dv)
        dv.add(f"B{i}")

    # --- Calc sheet: the tests the pick boxes turn into
    R = lambda col: f"Data!${col}$2:${col}${nrow}"
    put = lambda ref, f: cal.__setitem__(ref, f)
    for i, (lab, f) in enumerate([
        ("Branch test", f"=INDEX(Lists!$B$2:$B${n['B']},MATCH('Look up'!$B$4,Lists!$A$2:$A${n['B']},0))"),
        ("Class test", f"=INDEX(Lists!$D$2:$D${n['C']},MATCH('Look up'!$B$5,Lists!$C$2:$C${n['C']},0))"),
        ("Group test", f"=INDEX(Lists!$E$2:$E${n['C']},MATCH('Look up'!$B$5,Lists!$C$2:$C${n['C']},0))"),
        ("From", "='Look up'!$B$6"), ("To", "='Look up'!$B$7"),
        ("From, year earlier", "=EDATE(B4,-12)"), ("To, year earlier", "=EDATE(B5,-12)"),
        ("Days in stretch", "=EDATE(B5,1)-B4"), ("Days, year earlier", "=EDATE(B7,1)-B6"),
        ("Months OK", "=IF(B5>=B4,1,0)"),
        ("Year earlier on file", f"=IF(AND(B10=1,B6>=Lists!$F$2),1,0)"),
        ("Sort choice", f"=MATCH('Look up'!$D$23,Lists!$G$2:$G${n['S']},0)")], 1):
        put(f"A{i}", lab)
        put(f"B{i}", f)
    for r in (4, 5, 6, 7):
        cal[f"B{r}"].number_format = "mmm yyyy"
    base = f"{R('D')},$B$1,{R('B')},$B$2,{R('C')},$B$3"
    sums = [("Days in fleet", "F"), ("Days on rent", "G"), ("Days in shop", "H"), ("Cost days", "I"), ("Cost days on rent", "J"), ("Rent", "K")]
    put("D1", "Totals"), put("E1", "This stretch"), put("F1", "Year earlier")
    for i, (t, c) in enumerate(sums, 2):
        put(f"D{i}", t)
        put(f"E{i}", f'=SUMIFS({R(c)},{base},{R("E")},">="&$B$4,{R("E")},"<="&$B$5)')
        put(f"F{i}", f'=SUMIFS({R(c)},{base},{R("E")},">="&$B$6,{R("E")},"<="&$B$7)')
    for i, (t, c) in enumerate([("Cost at end", "L"), ("Cost x age at end", "M")], 8):
        put(f"D{i}", t)
        put(f"E{i}", f'=SUMIFS({R(c)},{base},{R("E")},$B$5)')
        put(f"F{i}", f'=SUMIFS({R(c)},{base},{R("E")},$B$7)')

    # --- results
    header(ws, 9, ["", "", "", "This stretch", "", "Year earlier", "", "Change"], height=20)
    ws.merge_cells("A9:C9"), ws.merge_cells("D9:E9"), ws.merge_cells("F9:G9")
    cell(ws, "A9", "=IF(Calc!B10=0,\"The From month is after the To month - fix the yellow boxes\",\"\")", bold=True, color="FFFFFF", fill=HEAD, size=10)
    cell(ws, "D9", '=TEXT(Calc!B4,"mmm yyyy")&" - "&TEXT(Calc!B5,"mmm yyyy")', bold=True, color="FFFFFF", fill=HEAD, size=10, h="center")
    cell(ws, "F9", '=IF(Calc!B11=1,TEXT(Calc!B6,"mmm yy")&" - "&TEXT(Calc!B7,"mmm yy"),"Year earlier")', bold=True, color="FFFFFF", fill=HEAD, size=10, h="center")

    def two(f, col, ok):
        no = "check months" if ok.endswith("10") else "not on file"
        return f'=IF({ok}=1,IFERROR({f.replace("#", col)},"none"),"{no}")'
    rows = [("Time utilization", "Calc!#6/Calc!#5", PCT, PTS, 100), ("Dollar utilization (yearly rate, rent only)", "Calc!#7*365/Calc!#5", PCT, PTS, 100),
            ("Fleet age in years, at the end", "Calc!#9/Calc!#8", YRS, '+0.0" yrs";-0.0" yrs";0.0" yrs"', 1),
            ("Machines, on average", "Calc!#2/Calc!{d}", YRS, "+#,##0.0;-#,##0.0;0.0", 1), ("What they cost new, on average", "Calc!#5/Calc!{d}", USD, "+$#,##0;-$#,##0;$0", 1),
            ("Machine-days on rent", "Calc!#3*1", NUM, "+#,##0;-#,##0;0", 1), ("Rent earned", "Calc!#7*1", USD, "+$#,##0;-$#,##0;$0", 1),
            ("Share of time in the shop", "Calc!#4/Calc!#2", PCT, PTS, 100)]
    for i, (t, f, fm, chg, k) in enumerate(rows, 10):
        ws.merge_cells(f"A{i}:C{i}"), ws.merge_cells(f"D{i}:E{i}"), ws.merge_cells(f"F{i}:G{i}")
        big = i < 13
        cell(ws, f"A{i}", t, bold=big)
        cell(ws, f"D{i}", two(f.replace("{d}", "B8"), "E", "Calc!$B$10"), fmt=fm, bold=big, size=13 if big else 11, h="center")
        cell(ws, f"F{i}", two(f.replace("{d}", "B9"), "F", "Calc!$B$11"), fmt=fm, h="center", size=13 if big else 11)
        cell(ws, f"H{i}", f'=IFERROR((D{i}-F{i})*{k},"")', fmt=chg, h="center", bold=big)
        for c in "ABCDEFGH":
            ws[f"{c}{i}"].border = BOX
            if i % 2 == 0:
                ws[f"{c}{i}"].fill = BAND
        ws.row_dimensions[i].height = 21 if big else 17
    first = um.MONTH.min()
    ws.merge_cells("A18:H19")
    cell(ws, "A18", f"The pulls start in {mon(first, True)}, so a year-earlier figure needs a From month of {mon(first + pd.DateOffset(years=1), True)} or later. "
         "Branch means the machine's home branch, not who wrote the contract.", size=9, color=GREY, wrap=True, v_="top", italic=True)

    # --- monthly trend for the chart
    months = sorted(um.MONTH.unique())
    put("O1", "Month"), put("P1", "Time utilization"), put("Q1", "Dollar utilization")
    for i, m in enumerate(months, 2):
        cal[f"O{i}"] = pd.Timestamp(m).strftime("%b %y")
        cal[f"N{i}"] = pd.Timestamp(m).to_pydatetime()
        den = f'SUMIFS({R("I")},{base},{R("E")},$N{i})'
        put(f"P{i}", f'=IFERROR(SUMIFS({R("J")},{base},{R("E")},$N{i})/{den},NA())')
        put(f"Q{i}", f'=IFERROR(SUMIFS({R("K")},{base},{R("E")},$N{i})*365/{den},NA())')
        cal[f"P{i}"].number_format = cal[f"Q{i}"].number_format = "0%"
    ch = LineChart()
    ch.title = "Every month on file, for the branch and cat-class picked"
    ch.height, ch.width = 8.6, 17.2
    ch.add_data(Reference(cal, min_col=16, max_col=17, min_row=1, max_row=len(months) + 1), titles_from_data=True)
    ch.set_categories(Reference(cal, min_col=15, min_row=2, max_row=len(months) + 1))
    for s, col in zip(ch.series, ("1F6F8B", "D98324")):
        s.graphicalProperties.line.solidFill = col
        s.graphicalProperties.line.width = 28000
        s.smooth = False
    ch.y_axis.number_format = "0%"
    ch.y_axis.scaling.min = 0
    ch.y_axis.delete = ch.x_axis.delete = False
    ch.y_axis.majorGridlines.spPr = None
    ch.x_axis.tickLblSkip = 3
    ch.legend.position = "b"
    from openpyxl.chart.text import RichText
    from openpyxl.drawing.text import CharacterProperties, Paragraph, ParagraphProperties, RichTextProperties
    from openpyxl.chart.layout import Layout, ManualLayout
    small = lambda sz, bold=False: RichText(bodyPr=RichTextProperties(), p=[Paragraph(
        pPr=ParagraphProperties(defRPr=CharacterProperties(sz=sz, b=bold)), endParaRPr=CharacterProperties(sz=sz))])
    ch.x_axis.txPr = ch.y_axis.txPr = small(900)
    ch.legend.txPr = small(900)
    for p in ch.title.tx.rich.p:
        for run in p.r or []:
            run.rPr = CharacterProperties(sz=1100, b=True)
    ws.add_chart(ch, "I4")

    # --- the machines behind the number
    cell(ws, "A21", "Machines behind the number", bold=True, size=13, color="1F3A4D")
    cell(ws, "A22", "\"Points of idle\" is how much of the idle time in the number above comes from that one machine. Add up the column and you get 100% minus time utilization.",
         size=9, color=GREY, italic=True)
    cell(ws, "A23", "Put them in order by", bold=True)
    c = cell(ws, "D23", SORTS[0], fill=PICK, bold=True)
    c.protection = Protection(locked=False)
    c.border = Border(*(Side(style="thin", color="B08F00"),) * 4)
    dv = DataValidation(type="list", formula1=f"Lists!$G$2:$G${n['S']}", allow_blank=False, showErrorMessage=True)
    ws.add_data_validation(dv)
    dv.add("D23")
    cell(ws, "F23", '=Calc!$B$14&" machines"', color=GREY)
    hdr = ["#", "Unit", "Make and model", "What it is", "Model year", "Home now", "Age, years", "Cost new", "Days in fleet", "Days on rent",
           "Time utilization", "Year earlier", "Days in shop", "Rent", "Dollar utilization", "Points of idle", "Right now"]
    ws.column_dimensions["Q"].width = 15
    header(ws, 24, hdr, height=32)

    # Calc: one row per unit (row r here = row r on Units)
    off = 20
    put(f"A{off}", "Unit"), put(f"B{off}", "Picked")
    for c, t in zip("CDEFGHIJK", ["Days in fleet", "Days on rent", "Days in shop", "Rent", "Days in fleet LY", "Days on rent LY", "Show", "Sort value", "Order"]):
        put(f"{c}{off}", t)
    put("A14", "Machines shown"), put("B14", f"=SUM($I${off + 1}:$I${off + nunit})")
    put("A15", "Total cost days"), put("B15", "=E5")
    for k in range(nunit):
        r, u = off + 1 + k, k + 2
        put(f"A{r}", f"=Units!A{u}")
        put(f"B{r}", f'=IF(AND(OR($B$2=">0",$B$2="="&Units!B{u}),OR($B$3="*",$B$3=Units!D{u}),Units!M{u}>0,$B$10=1),1,0)')
        rng = lambda col: f"INDEX(Data!${col}:${col},Units!$M{u}):INDEX(Data!${col}:${col},Units!$N{u})"
        for c, d, lo, hi in (("C", "F", 4, 5), ("D", "G", 4, 5), ("E", "H", 4, 5), ("F", "K", 4, 5), ("G", "F", 6, 7), ("H", "G", 6, 7)):
            put(f"{c}{r}", f'=IF($B{r}=1,SUMIFS({rng(d)},{rng("D")},$B$1,{rng("E")},">="&$B${lo},{rng("E")},"<="&$B${hi}),0)')
        put(f"I{r}", f"=IF(OR(C{r}>0,ABS(F{r})>=0.5),1,0)")
        put(f"J{r}", f'=IF(I{r}=0,"",CHOOSE($B$12,Units!H{u}*(C{r}-D{r}),IF(C{r}>0,D{r}/C{r},0)*1000,F{r},-{k}/10)-{k}/100000)')
    last = off + nunit
    put("L20", "List order")
    for k in range(nunit):
        r, u, w = 25 + k, off + 1 + k, 0
        put(f"L{u}", f'=IF({k + 1}<=$B$14,MATCH(LARGE($J${off + 1}:$J${last},{k + 1}),$J${off + 1}:$J${last},0),"")')
        m = f"Calc!$L{u}"
        un = lambda col: f"INDEX(Units!${col}$2:${col}${nunit + 1},{m})"
        ca = lambda col: f"INDEX(Calc!${col}${off + 1}:${col}${last},{m})"
        fs = [(f"{k + 1}", NUM), (un("A"), None), (un("E"), None), (un("C"), None), (un("F"), "0"), (un("K"), None),
              (f"(MIN(EDATE(Calc!$B$5,1)-1,{asof_num(D)})-{un('G')})/365.25", YRS), (un("H"), USD), (ca("C"), NUM), (ca("D"), NUM),
              (f'IF({ca("C")}>0,{ca("D")}/{ca("C")},"")', PCT0), (f'IF(AND(Calc!$B$11=1,{ca("G")}>0),{ca("H")}/{ca("G")},"")', PCT0),
              (ca("E"), NUM), (ca("F"), USD), (f'IF({ca("C")}>0,{ca("F")}*365/({un("H")}*{ca("C")}),"")', PCT0),
              (f'{un("H")}*({ca("C")}-{ca("D")})/Calc!$B$15*100', "0.00"), (un("L"), None)]
        for i, (f, fm) in enumerate(fs, 1):
            c = ws.cell(r, i, f'=IF({m}="","",{f})')
            c.font = Font(name="Calibri", size=10, color=INK)
            c.alignment = Alignment(horizontal="left" if i in (1, 2, 3, 4, 6, 17) else "center")
            c.border = BOX
            if fm:
                c.number_format = fm
    end = 24 + nunit
    ws.conditional_formatting.add(f"K25:K{end}", FormulaRule(formula=['AND(ISNUMBER(K25),K25<0.4)'], fill=PatternFill("solid", bgColor="F6D5D0")))
    ws.conditional_formatting.add(f"K25:K{end}", FormulaRule(formula=['AND(ISNUMBER(K25),K25>0.7)'], fill=PatternFill("solid", bgColor="D5EBD8")))
    ws.protection.sheet = True
    ws.protection.formatColumns = ws.protection.formatRows = False
    page(ws, rows="24:24")
    ws.print_area = f"A1:Q{24 + 60}"


def asof_num(D):
    return f"DATE({D['asof'].year},{D['asof'].month},{D['asof'].day})"


# ---------------------------------------------------------------------------
def answers(ws, D, um, W, S, kpis, rt, wl, act, buys, octo, moves, bn):
    a, b, la, lb = W
    C = 9
    widths(ws, [23, 12, 12, 11, 12, 12, 11, 13, 13])
    T, TL = kpis(um, a, b).iloc[0], kpis(um, la, lb).iloc[0]
    K, KL = kpis(um, a, b, "HOME_BR"), kpis(um, la, lb, "HOME_BR")
    cell(ws, "A1", "Fleet utilization: the five answers", bold=True, size=17, color="1F3A4D")
    ws.row_dimensions[1].height = 26
    span = f"{mon(a, True)} through {mon(b, True)}"
    cell(ws, "A2", f"{span}, against the 12 months before. Figured the way ARA and the public rental companies do it. Rent only.", color=GREY)

    # 1
    r = section(ws, 4, "1. Time and dollar utilization", C)
    dt, dd = T.TU - TL.TU, T.DU - TL.DU
    both = "Both are " + ("up." if dt > 0 else "down.") if (dt > 0) == (dd > 0) else \
        f"We kept the machines {'busier' if dt > 0 else 'less busy'} but they brought in {'less' if dd < 0 else 'more'} for what they cost."
    r = para(ws, r, f"Company: {T.TU:.1%} time and {T.DU:.1%} dollar, against {TL.TU:.1%} and {TL.DU:.1%} the year before. {both}", 1, C, bold=True)
    header(ws, r, ["", "Time utilization", "Year before", "Change", "Dollar utilization", "Year before", "Change", "Rent", "Fleet at cost new, average"])
    r += 1
    start = r
    rows = [("Company", T, TL)] + [(bn[x], K.loc[x], KL.loc[x]) for x in K.index]
    for nme, k, l in rows:
        bold = nme == "Company"
        vals = [(nme, None), (float(k.TU), PCT), (float(l.TU), PCT), (float(k.TU - l.TU) * 100, PTS), (float(k.DU), PCT), (float(l.DU), PCT),
                (float(k.DU - l.DU) * 100, PTS), (round(float(k.RENT), 2), USD), (round(float(k.AVG_COST), 2), USD)]
        for i, (v, f) in enumerate(vals, 1):
            cell(ws, f"{L(i)}{r}", v, fmt=f, bold=bold, h="left" if i == 1 else "center", border=BOX, fill=BAND if bold else None)
        r += 1
    r = para(ws, r, "Time utilization is the share of the fleet, in dollars of cost new, that was on rent. Dollar utilization is a year's rent divided by what the fleet cost new. "
             "A branch gets credit for its own machines, whoever wrote the contract, so rent here won't match its P&L. The Checks sheet ties it out.", 1, C, size=9, color=GREY, italic=True)

    # 2
    r = section(ws, r + 1, "2. Are our rates up or down?", C)
    x = rt["all"]
    r = para(ws, r, f"{updown(x).capitalize()} {abs(x):.1%}. But a day on rent brings in {abs(rt['per_day']):.1%} {'less' if rt['per_day'] < 0 else 'more'} than it did.", 1, C, bold=True)
    g = rt["groups"]
    names = {"AERIAL": "Aerial", "EARTH": "Earthmoving", "MATERIAL": "Material handling", "COMPACT": "Compaction", "POWER": "Power and air", "HEAT": "Heat"}
    order = sorted(g, key=lambda k: -g[k])
    header(ws, r, ["Contract rates, new rentals", "All classes"] + [names.get(k, k.title()) for k in order], height=32)
    r += 1
    cell(ws, f"A{r}", "Change on last year", border=BOX)
    cell(ws, f"B{r}", x, fmt="+0.0%;-0.0%", bold=True, h="center", border=BOX)
    for i, k in enumerate(order, 3):
        cell(ws, f"{L(i)}{r}", g[k], fmt="+0.0%;-0.0%", h="center", border=BOX)
    r += 1
    txt = ("That compares the rate on new rentals cat-class by cat-class, so a change in what went out doesn't move it. ")
    if rt["per_day"] < 0 < x:
        txt += (f"The money didn't follow, mainly because rentals got fewer and longer: {rt['count_ty']:,} went out against {rt['count_ly']:,}, and "
                f"{rt['long_ty']:.0%} of rented days were on rentals of four weeks or more, against {rt['long_ly']:.0%}. Those days earn the 4-week rate, the cheapest we have. ")
    big = D["bigjobs"]
    if len(big):
        j = big.iloc[0]
        from build_fleet_tool import nice
        txt += f"The {nice(j.CUSTOMER)} scissor job at ${j.RATE_4WK:,.0f} for 4 weeks is {abs(rt['per_day'] - rt['per_day_nobig']) * 100:.1f} points of the drop. " if rt["per_day"] < 0 and j.CAT_CLASS == 1019 else ""
    if g.get("AERIAL", 0) < 0 and x > 0:
        txt += "Aerial is the one group where rates slipped."
    r = para(ws, r, txt, 1, C)

    # 3
    r = section(ws, r + 1, "3. How old is the fleet?", C)
    old = K.AGE.idxmax()
    r = para(ws, r, f"{T.AGE:.1f} years at the end of {mon(b, True)}, up from {TL.AGE:.1f} a year earlier. {bn[old]} is the old one at {K.AGE[old]:.1f}."
             if T.AGE > TL.AGE else f"{T.AGE:.1f} years at the end of {mon(b, True)}, against {TL.AGE:.1f} a year earlier. {bn[old]} is the oldest at {K.AGE[old]:.1f}.", 1, C, bold=True)
    header(ws, r, ["Years, weighted by cost", "Company"] + [bn[x] for x in K.index], height=20)
    for lab, t, k in ((f"End of {mon(b)}", T, K), (f"End of {mon(lb)}", TL, KL)):
        r += 1
        cell(ws, f"A{r}", lab, border=BOX)
        cell(ws, f"B{r}", float(t.AGE), fmt=YRS, bold=True, h="center", border=BOX)
        for i, q in enumerate(K.index, 3):
            cell(ws, f"{L(i)}{r}", float(k.AGE[q]), fmt=YRS, h="center", border=BOX)
    r = para(ws, r + 1, "The Snowy Range machines are aged from the day Snowy Range bought them new, off the purchase schedule, not from the day we took them over.",
             1, C, size=9, color=GREY, italic=True)

    # 4
    r = section(ws, r + 1, "4. What to buy, sell and move", C)
    tb = float(buys.TOTAL.sum()) if len(buys) else 0
    sells = act[act.CALL == "SELL"] if len(act) else act
    ts = float(sells.LIKELY.sum()) if len(sells) else 0
    n = {k: int(wl[wl.CALL == k].QTY.sum()) for k in ("BUY", "SELL", "MOVE")}
    head = f"Buy {n['BUY']} (about {money(round(tb, -4))}), sell {n['SELL']} (worth maybe {money(round(ts, -4))}), move {n['MOVE']}. Leave the other {(wl.CALL == 'LEAVE ALONE').sum()} cat-classes alone."
    r = para(ws, r, head, 1, C, bold=True)
    ws.row_dimensions[r].height = 20
    for c1, c2, t in ((1, 1, "Call"), (2, 3, "Cat-class"), (4, 5, "What to do"), (6, 6, "Time utilization"), (7, 7, "Dollar utilization"), (8, 8, "Turned away"), (9, 9, "Money")):
        if c2 > c1:
            ws.merge_cells(f"{L(c1)}{r}:{L(c2)}{r}")
        for q in range(c1, c2 + 1):
            cell(ws, f"{L(q)}{r}", t if q == c1 else None, bold=True, color="FFFFFF", fill=HEAD, size=10, wrap=True, h="left" if c1 < 5 else "center")
    ws.row_dimensions[r].height = 32
    r += 1
    for w in wl[wl.CALL != "LEAVE ALONE"].itertuples():
        ws.merge_cells(f"B{r}:C{r}"), ws.merge_cells(f"D{r}:E{r}")
        fill = PatternFill("solid", fgColor=CALLS[w.CALL])
        cell(ws, f"A{r}", w.CALL, bold=True, fill=fill, border=BOX)
        cell(ws, f"B{r}", f"{w.CAT_CLASS} {w.DESCRIPTION}", border=BOX, size=10)
        cell(ws, f"D{r}", w.WHAT, border=BOX, wrap=True, size=10)
        cell(ws, f"F{r}", f"{w.TU_JUDGED:.0%}" + (" in season" if w.JUDGED_ON == "busy season" else ""), h="center", border=BOX, size=10)
        cell(ws, f"G{r}", w.DU, fmt=PCT0, h="center", border=BOX, size=10)
        cell(ws, f"H{r}", w.TURNED_AWAY, h="center", border=BOX, size=10)
        m = float(buys[buys.CAT_CLASS == w.CAT_CLASS].TOTAL.sum()) if w.CALL == "BUY" else float(sells[sells.CAT_CLASS == w.CAT_CLASS].LIKELY.sum()) if w.CALL == "SELL" else 0
        cell(ws, f"I{r}", ("spend " if w.CALL == "BUY" else "get ") + money(round(m, -3)) if m else "freight only", h="center", border=BOX, size=10)
        for q in "CE":
            ws[f"{q}{r}"].border = BOX
        ws.row_dimensions[r].height = 30 if len(str(w.WHAT)) > 24 else 18
        r += 1
    t2 = []
    jj = wl[(wl.CALL == "LEAVE ALONE") & (wl.JUDGED_ON == "without big job") & (wl.TU > S["buy_over"])]
    for w in jj.itertuples():
        t2.append(f"Not on the buy list: {w.DESCRIPTION.lower()}s. They show {w.TU:.0%}, but that's one cheap job. Without it they run {w.TU_JUDGED:.0%}.")
    if moves and moves["after"] > moves["before"]:
        t2.append(f"On moving: the {moves['n']} machines Raymond sent from {moves['frm']} to {moves['to']} in {mon(moves['first'])[:3]}-{mon(moves['last'])} ran "
                  f"{moves['same_season']:.0%} over the same months the year before and {moves['after']:.0%} since.")
    soft = wl[(wl.CALL == "BUY") & (wl.HAD_ONE >= 0.25 * wl.TURNED_AWAY)]
    if len(soft):
        t2.append(f"Before you buy, ask the counters about the turndowns: on {int(soft.HAD_ONE.sum())} of {int(soft.TURNED_AWAY.sum())} for "
                  f"{' and '.join(str(c) + ' ' + x for c, x in zip(soft.CAT_CLASS, soft.DESCRIPTION))}, our records show one sitting in that same yard. The buys still work if only half those rentals were real.")
    t2.append("The Watch list sheet has the why for every cat-class. Units to act on has the machine numbers.")
    r = para(ws, r, " ".join(t2), 1, C)

    # 5
    if octo:
        ws.row_breaks.append(Break(id=r))
        r = section(ws, r + 1, "5. The old sheet's October", C)
        s = octo["steps"]
        r = para(ws, r, f"The old sheet said {octo['old']:.1%}. The real number for October 2026 is {octo['real']:.1%}.", 1, C, bold=True)
        ws.merge_cells(f"C{r}:I{r}")
        for c, t in (("A", "Step"), ("B", "Time utilization"), ("C", "What was wrong")):
            cell(ws, f"{c}{r}", t, bold=True, color="FFFFFF", fill=HEAD, size=10, wrap=True, h="center" if c == "B" else "left")
        for c in "DEFGHI":
            ws[f"{c}{r}"].fill = HEAD
        ws.row_dimensions[r].height = 30
        r += 1
        prev = None
        for q in s.itertuples():
            ws.merge_cells(f"C{r}:I{r}")
            cell(ws, f"A{r}", q.STEP, border=BOX, wrap=True, size=10)
            cell(ws, f"B{r}", float(q.TU) if prev is None else (q.TU - prev) * 100, fmt=PCT if prev is None else PTS, h="center", border=BOX)
            cell(ws, f"C{r}", q.WHY or "Rent days divided by machines not in the shop.", border=BOX, wrap=True, size=10)
            for c in "DEFGHI":
                ws[f"{c}{r}"].border = BOX
            ws.row_dimensions[r].height = 30 if max(len(q.STEP) / 25, len(q.WHY) / 105) > 1 else 18
            prev = q.TU
            r += 1
        ws.merge_cells(f"C{r}:I{r}")
        cell(ws, f"A{r}", "The real number", bold=True, fill=BAND)
        cell(ws, f"B{r}", octo["real"], fmt=PCT, bold=True, h="center", fill=BAND)
        cell(ws, f"C{r}", f"Counting machines instead of dollars, it's {octo['count']:.1%}.", fill=BAND, size=10)
        for c in "DEFGHI":
            ws[f"{c}{r}"].fill = BAND
        r += 2
        header(ws, r, ["October by branch", "Old sheet", "Real", "Change"], height=20)
        ws.merge_cells(f"F{r}:I{r + 5}")
        bb = octo["branches"].set_index("BR")
        w = (bb.REAL_DAYS_BY_HOME - bb.OLD_DAYS_BY_WRITER)
        up, dn = w.idxmax(), w.idxmin()
        cell(ws, f"F{r}", f"Branches moved more than the company did because the old sheet gave the rented day to whoever wrote the contract but counted the machine where it lives. "
             f"That handed {bn[dn]} {abs(int(w[dn])):,} machine-days it earned with other yards' iron, and shorted {bn[up]} {int(w[up]):,}.\n"
             f"Its \"ROI\" ({octo['old_roi']:.0%}) also put haul, waiver and fees in with rent. Rent only, October ran at {octo['real_du']:.1%}.", wrap=True, v_="top", size=10)
        for q in octo["branches"].itertuples():
            r += 1
            cell(ws, f"A{r}", bn[q.BR], border=BOX)
            cell(ws, f"B{r}", float(q.OLD_TU), fmt=PCT, h="center", border=BOX)
            cell(ws, f"C{r}", float(q.REAL_TU), fmt=PCT, h="center", border=BOX, bold=True)
            cell(ws, f"D{r}", float(q.REAL_TU - q.OLD_TU) * 100, fmt=PTS, h="center", border=BOX)
        r += 2
        n1 = kpis(um, b, b).iloc[0]
        para(ws, r, f"{mon(b, True)} by itself is {n1.TU:.1%}, and it will likely come down a little. Late call-offs took {octo['late_pts'] * 100:.1f} points off October once the paperwork caught up.",
             1, C, size=10, color=GREY, italic=True)
    page(ws, landscape=False)
    ws.print_area = f"A1:I{r}"
    return dict(T=T, TL=TL, start=start)


def watch(ws, wl, W, S):
    a, b, la, lb = W
    cols = [("Call", 12), ("Cat-class", 25), ("What to do", 19), ("Time util., 12 months", 10), ("Time util. judged on", 12), ("Year before", 9),
            ("Dollar util.", 8), ("Machines now", 10), ("Most out on one day", 10), ("Age, years", 7), ("Turned away for want of one", 11), ("Days lost", 8),
            ("Re-rented from others", 10), ("Last 6 months: busiest and slackest branch (machines)", 24), ("Why", 78)]
    widths(ws, [w for _, w in cols])
    cell(ws, "A1", "Watch list: buy, sell, move or leave alone", bold=True, size=16, color="1F3A4D")
    cell(ws, "A2", f"{mon(a, True)} through {mon(b, True)}. Starts from Raymond's rule (buy over {S['buy_over']:.0%}, sell under {S['sell_under']:.0%}), then looks at season, one-off jobs, "
         "turndowns and which yard the machines are in.", color=GREY)
    header(ws, 4, [c for c, _ in cols], height=58)
    r = 5
    for w in wl.itertuples():
        fill = PatternFill("solid", fgColor=CALLS[w.CALL])
        judged = f"{w.TU_JUDGED:.0%}" + {"busy season": "\nin season", "without big job": "\nless big job"}.get(w.JUDGED_ON, "")
        vals = [(w.CALL, None), (f"{w.CAT_CLASS}\n{w.DESCRIPTION}", None), (w.WHAT or "-", None), (w.TU, PCT0), (judged, None), (w.TU_LY, PCT0), (w.DU, PCT0), (w.UNITS_NOW, NUM),
                (w.MOST_OUT, NUM), (w.AGE, YRS), (w.TURNED_AWAY, NUM), (w.TURNED_AWAY_DAYS, NUM), (w.RERENTS, NUM),
                (w.SPREAD.replace("), ", ")\n") if w.SPREAD else "seasonal", None), (w.WHY, None)]
        for i, (v, f) in enumerate(vals, 1):
            cell(ws, f"{L(i)}{r}", v, fmt=f, wrap=True, size=10, bold=i in (1, 3), fill=fill if i == 1 else None, border=BOX,
                 h="left" if i in (1, 2, 3, 14, 15) else "center", v_="top" if i > 1 else "top")
        ws.row_dimensions[r].height = max(30, math.ceil(len(w.WHY) / 84) * 13.8 + 5)
        r += 1
    ws.freeze_panes = "C5"
    ws.auto_filter.ref = f"A4:O{r - 1}"
    r = para(ws, r + 1, "How many to buy: enough to cover the days we turned away at 75% full, but not so many that the class would fall under 70% if only half those rentals had come through. "
             "How many to sell: whatever is left after covering the busiest single day of the year plus one spare. "
             "\"Days lost\" is how long the customers said they wanted the machine.", 1, 15, size=10, color=GREY, italic=True)
    page(ws, rows="4:4")
    ws.print_area = f"A1:O{r}"


def units_to_act(ws, act, buys, asof):
    widths(ws, [10, 27, 10, 20, 8, 14, 8, 12, 9, 12, 13, 13, 36])
    cell(ws, "A1", "Units to act on", bold=True, size=16, color="1F3A4D")
    cell(ws, "A2", f"As of {asof:%B %d, %Y}. A place to start, not an order. Walk the machine before you decide.", color=GREY)
    r = 4
    for call, title in (("SELL", "Sell"), ("MOVE", "Move")):
        x = act[act.CALL == call] if len(act) else act
        if not len(x):
            continue
        r = section(ws, r, title, 13)
        sell = call == "SELL"
        header(ws, r, ["Unit", "What it is", "Cat-class", "Make and model", "Model year", "Home now", "Age, years", "Cost new", "Meter", "Time util., 12 months",
                       "Right now", "Might bring" if sell else "", "Note"], height=32)
        r += 1
        for q in x.sort_values(["CAT_CLASS", "AGE"], ascending=[True, False]).itertuples() if sell else x.sort_values("TU").itertuples():
            for i, (v, f) in enumerate([(q.UNIT, None), (q.DESCRIPTION, None), (q.CAT_CLASS, None), (q.MAKE_MODEL, None), (q.MODEL_YR, "0"), (q.HOME, None), (q.AGE, YRS),
                                        (q.FIRST_COST, USD), (None if pd.isna(q.METER) else int(q.METER), NUM), (q.TU, PCT0), (q.NOW, None),
                                        (float(q.LIKELY) if sell else None, USD), (q.NOTE, None)], 1):
                cell(ws, f"{L(i)}{r}", v, fmt=f, size=10, border=BOX, h="left" if i in (1, 2, 4, 6, 13) else "center")
            r += 1
        if sell:
            r = para(ws, r, "\"Might bring\" is what our own sales since December 2024 have fetched, as a share of cost new, at that age. Ask Judy what's left on the books before you sell. "
                     "Oldest go first. If a branch likes its old one better than a newer one, swap them.", 1, 13, size=10, color=GREY, italic=True)
        r += 1
    if len(buys):
        r = section(ws, r, "Buy", 13)
        header(ws, r, ["How many", "What it is", "Cat-class", "Each, about", "", "Total, about"], height=20)
        r += 1
        for q in buys.itertuples():
            for i, (v, f) in enumerate([(int(q.QTY), NUM), (q.DESCRIPTION, None), (q.CAT_CLASS, None), (round(q.UNIT_COST, -2), USD), (None, None), (round(q.TOTAL, -3), USD)], 1):
                cell(ws, f"{L(i)}{r}", v, fmt=f, size=10, border=BOX, h="left" if i == 2 else "center")
            r += 1
        r = para(ws, r, "\"Each\" is the average of the last five we bought in that cat-class. Get a current quote.", 1, 13, size=10, color=GREY, italic=True)
    page(ws, tall=1)


def checks(ws, D, um, tie, late, notes, W, tot, nrow, bn):
    a, b, la, lb = W
    widths(ws, [30, 17, 17, 17, 17, 17, 14])
    cell(ws, "A1", "Checks", bold=True, size=16, color="1F3A4D")
    cell(ws, "A2", "Look here before you trust the rest. Everything should say OK or be explained.", color=GREY)
    r = section(ws, 4, "Things to look at", 7)
    for t in notes or ["Nothing. The pulls were complete and everything tied."]:
        r = para(ws, r, ("- " if notes else "") + t, 1, 7)

    r = section(ws, r + 1, "Does the workbook agree with itself?", 7)
    header(ws, r, ["12 months, company", "Answers page", "Added up from Data", "Result"], height=20)
    r += 1
    R = lambda c: f"Data!${c}$2:${c}${nrow}"
    rng = f'{R("E")},">="&DATE({a.year},{a.month},1),{R("E")},"<="&DATE({b.year},{b.month},1)'
    s = tot["start"]
    for t, ref, f, fm, tol in (("Time utilization", f"=Answers!B{s}", f"=SUMIFS({R('J')},{rng})/SUMIFS({R('I')},{rng})", "0.00%", 0.00005),
                               ("Dollar utilization", f"=Answers!E{s}", f"=SUMIFS({R('K')},{rng})*365/SUMIFS({R('I')},{rng})", "0.00%", 0.00005),
                               ("Rent", f"=Answers!H{s}", f"=SUMIFS({R('K')},{rng})", USD, 1)):
        cell(ws, f"A{r}", t, border=BOX)
        cell(ws, f"B{r}", ref, fmt=fm, h="center", border=BOX)
        cell(ws, f"C{r}", f, fmt=fm, h="center", border=BOX)
        cell(ws, f"D{r}", f'=IF(ABS(B{r}-C{r})<{tol},"OK","LOOK INTO THIS")', h="center", border=BOX, bold=True)
        r += 1

    r = section(ws, r + 1, "Does rent tie to the ledger? (4010 billed + 4015 change in unbilled)", 7)
    have = tie.LEDGER.notna()
    t12 = tie[(tie.MONTH >= a) & have]
    if len(t12):
        r = para(ws, r, f"12 months through {mon(t12.MONTH.max(), True)}, by branch that wrote the contract, the way the P&L has it. The last column is the same rent by the machine's home branch, which is what the rest of this workbook uses.", 1, 7, size=10, color=GREY)
        header(ws, r, ["Branch", "Ledger", "This tool", "Late paperwork", "Left over", "Result", "By home branch"], height=32)
        home = um[(um.MONTH >= a) & (um.MONTH <= t12.MONTH.max())].groupby("HOME_BR").RENT.sum()
        g = t12.groupby("BR")[["LEDGER", "RENT", "LATE_PAPERWORK", "UNEXPLAINED"]].sum()
        g.loc[0] = g.sum()
        home.loc[0] = home.sum()
        r += 1
        for br_, q in g.iterrows():
            row(ws, r, ["Company" if br_ == 0 else bn[br_], q.LEDGER, q.RENT, q.LATE_PAPERWORK, q.UNEXPLAINED, None, float(home[br_])], [None, USD, USD, USD, '$#,##0.00;-$#,##0.00;$0.00', None, USD], bold=br_ == 0)
            cell(ws, f"F{r}", f'=IF(ABS(E{r})<1,"OK","LOOK INTO THIS")', h="center", border=BOX, bold=True)
            r += 1
        r += 1
        header(ws, r, ["Month, company", "Ledger", "This tool", "Late paperwork", "Left over", "Result", "Worst branch"], height=20)
        r += 1
        for m, q in tie[have].groupby("MONTH"):
            row(ws, r, [mon(m), q.LEDGER.sum(), q.RENT.sum(), q.LATE_PAPERWORK.sum(), q.UNEXPLAINED.sum(), None, q.UNEXPLAINED.abs().max()],
                [None, USD, USD, USD, '$#,##0.00;-$#,##0.00;$0.00', None, "$#,##0.00"])
            cell(ws, f"F{r}", f'=IF(G{r}<1,"OK","LOOK INTO THIS")', h="center", border=BOX, bold=True)
            r += 1
    else:
        r = para(ws, r, "No ledger file was in the pulls, so this hasn't been checked.", 1, 7, bold=True)
    miss = [mon(m) for m in tie[~have].MONTH.unique()]
    if len(t12) and miss:
        r = para(ws, r, f"NOT CHECKED: {', '.join(miss)}. Judy's file doesn't go that far yet.", 1, 7, bold=True)

    if len(late):
        r = section(ws, r + 1, "Late call-off paperwork", 7)
        big = late.LEDGER_OVER.sum()
        txt = (f"These {len(late)} rentals were called off before a month end but keyed after it, so the ledger booked unbilled rent past the real call-off. "
               f"We stop at the call-off. It's {money(big)} of timing in all, and the ledger backs it out the next month.")
        odd = late[late.INVOICE_NOT_CUT > 0]
        for o in odd.itertuples():
            txt += (f" For Judy: on contract {o.CONTRACT} line {o.LINE} the 4-week bill of {money(o.INVOICE_NOT_CUT)} was due in {mon(o.MONTH_END)} but not cut until {o.INVOICED:%m/%d/%Y}, "
                    f"and the unbilled figure left it out, so the ledger is {money(o.INVOICE_NOT_CUT)} light for {mon(o.MONTH_END)} and catches up the next month.")
        r = para(ws, r, txt, 1, 7, size=10)
        header(ws, r, ["Contract and line", "Unit", "Branch", "Called off", "Final invoice", "Ledger over (under)"], height=20)
        r += 1
        for o in late.itertuples():
            row(ws, r, [f"{o.CONTRACT} - {o.LINE}", o.UNIT, bn[o.WRITE_BR], o.CALLED_OFF.to_pydatetime(), o.INVOICED.to_pydatetime(), o.LEDGER_OVER],
                [None, None, None, "mm/dd/yyyy", "mm/dd/yyyy", "$#,##0;-$#,##0"])
            r += 1

    r = section(ws, r + 1, "What went in", 7)
    cl, il, td = D["cl"], D["il"], D["td"]
    for t, v in (("Contract lines", len(cl)), ("  of those, re-rents (left out)", int(cl.RERENT.sum())), ("Invoice lines", len(il)),
                 ("Machines in the fleet today", int(D["fleet"].DISPOSED.isna().sum())), ("Machines sold since Nov 2024", int(D["fleet"].DISPOSED.notna().sum())),
                 ("Snowy Range machines matched to the schedule", int((D["fleet"].SOURCE == "A").sum())),
                 ("Turndowns in the log", len(td)), ("  same customer, same day, second counter (counted once)", int(td.REPEAT_CALL.sum()) if len(td) else 0),
                 ("  counted as wanting a machine we didn't have", int(td.COUNTS.sum()) if len(td) else 0)):
        ws.merge_cells(f"A{r}:C{r}")
        cell(ws, f"A{r}", t, border=BOX)
        cell(ws, f"D{r}", v, fmt=NUM, h="center", border=BOX)
        for c in "BC":
            ws[f"{c}{r}"].border = BOX
        r += 1
    page(ws, landscape=False)


def row(ws, r, vals, fmts, bold=False):
    for i, (v, f) in enumerate(zip(vals, fmts), 1):
        cell(ws, f"{L(i)}{r}", v, fmt=f, h="left" if i == 1 else "center", border=BOX, bold=bold, fill=BAND if bold else None)


def explain(ws, D, um, W, S, kpis, octo, rt):
    a, b, la, lb = W
    widths(ws, [27, 96])
    cell(ws, "A1", "How it's figured", bold=True, size=16, color="1F3A4D")
    T = kpis(um, a, b).iloc[0]
    book = D["fleet"].set_index("UNIT").BOOK_COST
    f = um[um.MONTH >= a]
    du_book = f.RENT.sum() * 365 / (f.UNIT.map(book) * f.DAYS_OWNED).sum()
    items = [("THE MEASURES", None),
             ("Time utilization", "Dollars of fleet on rent divided by dollars of fleet owned, day by day. Dollars means what each machine cost new. Machines in the shop stay in the fleet count. That's the ARA and public-company way."),
             ("Dollar utilization", "Rent at a yearly rate, divided by the average cost new of the fleet. Rent only: no haul, damage waiver, environmental fee, fuel or re-rents. Credit memos come off."),
             ("Fleet age", "Years since each machine was bought new, weighted by cost, at the end of the stretch."),
             ("Year earlier", "The same months, 12 months back.")]
    if D["gl"] is not None:
        g = D["gl"][(D["gl"].MONTH >= a) & (D["gl"].MONTH <= b)]
        if g.MONTH.nunique() == 12:
            extra = (g.A4030 + g.A4040 + g.A4050).sum()
            items.append(("For the bank", f"Some public companies leave delivery, waiver and fees in their rental revenue. Ours is rent only, {T.DU:.1%}. With haul, waiver and the environmental fee added back it would be "
                          f"{(T.RENT + extra) / T.AVG_COST:.1%}. Make sure the company you're lined up against is on the same footing."))
    items += [("THE RULES", None),
              ("A rental day", "The day it goes out counts. The day it's called off doesn't. Out and off the same day is one day. Rent stops at the call-off, not when we haul it home."),
              ("Cost new", f"For machines we bought, the book cost. For the {int((D['fleet'].SOURCE == 'A').sum())} that came from Snowy Range, the original invoice cost off the purchase schedule, not the price we paid. On book cost, dollar utilization would look like {du_book:.1%}."),
              ("In the fleet", "From the in-service date to the day before it was sold."),
              ("Home branch", "Where the machine lived on each day, from the transfer log. It changes the day the receiving branch checks it in. Working off another branch's contract isn't a transfer, so the home branch keeps the credit."),
              ("Exchanges", "The bill stays under the first machine. Here each machine gets the days and rent for the time it was on the job."),
              ("Substitutions", "Days and rent go to the machine that went out. Rates are compared on what the customer paid for."),
              ("Re-rents", "Left out of everything. They aren't our machines. The watch list shows how many we took."),
              ("Rent by month", "What was invoiced in the month plus the change in unbilled, figured Judy's way, so it ties to 4010 + 4015. A single month can be off a percent or two. It washes out over a year."),
              ("Rate change", f"Average 4-week rate on new rentals, cat-class by cat-class, weighted by last year's rent. Day rates moved {rt['day']:+.1%} and week rates {rt['wk']:+.1%}."),
              ("THE WATCH LIST", None),
              ("Starting point", f"Buy over {S['buy_over']:.0%}, sell under {S['sell_under']:.0%}. Change those in reference\\settings.csv."),
              ("Season", "Heaters and thaw units are judged on November through March, when they work."),
              ("One big job", f"If one contract has {S['big_job_share']:.0%} or more of a cat-class's rented days and {S['big_job_units']:.0f} or more machines on it, we judge the class without it."),
              ("Turndowns", "A buy needs real ones. The same customer calling two counters the same day counts once. Price, too far and no answer back don't count. \"NA\" was read as not available. Days are what the customer asked for."),
              ("Move", f"One branch under {S['sell_under']:.0%} and another over {S['buy_over']:.0%} in the same cat-class, over both 12 and 6 months, with at least {S['move_min_units']:.0f} machines each."),
              ("KNOW THE LIMITS", None),
              ("The latest month", "It can still come down when late call-offs are keyed." + (f" October dropped {octo['late_pts'] * 100:.1f} points that way." if octo else "")),
              ("Before December 2024", "There's no data, so nothing before December 2025 has a year-earlier figure."),
              ("The definitions", "These follow the way ARA and the public companies describe the measures. No company's latest filing was pulled for this, so check the bank's comparison numbers, and how they were figured, at the source.")]
    r = 3
    for t, x in items:
        if x is None:
            r = section(ws, r + (0 if r == 3 else 1), t.capitalize(), 2)
            continue
        cell(ws, f"A{r}", t, bold=True, v_="top", border=BOX)
        cell(ws, f"B{r}", x, wrap=True, v_="top", border=BOX)
        ws.row_dimensions[r].height = math.ceil(len(x) / 106) * 15.2 + 4
        r += 1
    page(ws, landscape=False)
