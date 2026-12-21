"""The monthly workbook (TR-114 section 8)."""
import datetime as dt
import os

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

def face(**kw):
    return Font(name="Calibri", **dict({"size": 11}, **kw))


NAVY = PatternFill("solid", fgColor="1F3864")
RED = PatternFill("solid", fgColor="F8CBAD")
YEL = PatternFill("solid", fgColor="FFF2CC")
GREY = PatternFill("solid", fgColor="EDEDED")
LINE = Border(bottom=Side(style="thin", color="BFBFBF"))
GAL = '#,##0.0;[Red]-#,##0.0;0.0'
WRAP = Alignment(wrap_text=True, vertical="top")

SUMMARY = [("Site", 22), ("Tank", 7), ("Product", 20), ("Opening", 12), ("Receipts", 12), ("Sales", 12),
           ("Other", 10), ("Book", 12), ("Physical", 12), ("Variance", 11), ("Limit (+/-)", 11),
           ("Result", 13), ("Corrected", 10)]
DAILY = [("Date", 11), ("Site", 6), ("Tank", 7), ("Product", 20), ("Opening", 12), ("Receipts", 12), ("Sales", 12),
         ("Other", 10), ("Book", 12), ("Physical", 12), ("Variance", 11), ("Corrected", 10), ("Note", 70)]
EXCEPT = [("Type", 22), ("Site", 6), ("Tank or dispenser", 17), ("Date", 11), ("Reference", 34), ("What was found", 58),
          ("Gallons at 60 F", 12), ("Original", 12), ("Corrected", 13), ("Reason and evidence", 70),
          ("Entered by, when", 20), ("Source record", 44)]
FLOWS = ["opening", "receipts", "sales", "other", "book", "physical", "variance"]


def _head(ws, row, cols):
    for i, (name, width) in enumerate(cols, 1):
        c = ws.cell(row, i, name)
        c.font, c.fill = face(bold=True, color="FFFFFF"), NAVY
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.row_dimensions[row].height = 30


def _page(ws, rows, landscape=True):
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = rows
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.oddFooter.left.text, ws.oddFooter.right.text = "&F  &A", "Page &P of &N"


def _date(s):
    return dt.datetime.strptime(s, "%Y-%m-%d") if s else ""


def write(rep, changes, closed_at, path):
    """rep: a month from Calc.month or a closed month's stored figures."""
    month = dt.datetime.strptime(rep["month"], "%Y-%m")
    title = "Tank reconciliation, %s" % month.strftime("%B %Y")
    if closed_at:
        status = "CLOSED %s. Figures are fixed as they stood then." % closed_at
    elif rep["complete"]:
        status = "OPEN. Not yet reviewed and closed by Fuel Compliance."
    else:
        status = "OPEN. Month not finished; readings through %s." % _date(rep["through"]).strftime("%m/%d/%Y")
    wb = Workbook()
    wb.properties.creator = "tankrec"

    # ---- Summary
    ws = wb.active
    ws.title = "Summary"
    ws["A1"], ws["A2"] = title, status
    ws["A1"].font, ws["A2"].font = face(bold=True, size=14), face(bold=True)
    ws["A3"] = ("All quantities are gallons at 60 F. Book = opening + receipts - sales + other. "
                "Variance = physical - book; a shortage is negative.")
    top = 5
    _head(ws, top, SUMMARY)
    r = top
    for x in rep["summary"]:
        r += 1
        vals = ["%s %s" % (x["site"], x["name"]), x["tank"], x["product"]] + [x[f] for f in FLOWS] + [
            x["limit"], x["result"], x["corrected"]]
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, v)
            c.border = LINE
            if 4 <= i <= 11:
                c.number_format = GAL
            elif i in (2, 12, 13):
                c.alignment = Alignment(horizontal="center")
        if x["result"] == "Fail":
            for i in (10, 12):
                ws.cell(r, i).fill, ws.cell(r, i).font = RED, face(bold=True)
        if x["corrected"]:
            ws.cell(r, 13).fill = YEL
    ws.freeze_panes = ws.cell(top + 1, 4)
    ws.auto_filter.ref = "A%d:M%d" % (top, r)
    notes = ["Limit is the federal inventory-control standard, 40 CFR 280.43(a): 1.0% of the month's sales plus 130 gallons."
             " A pass means only that the variance is inside that limit. It does not prove a tank tight.",
             "Corrected = Y: at least one figure in the row rests on an entered correction. Each is listed on Exceptions."]
    if any("+" in x["tank"] for x in rep["summary"]):
        notes.append("Tanks shown with a plus sign, such as 3+4, are joined by a siphon bar and reconciled together.")
    idle = [e for e in rep["exceptions"] if e["category"] == "Loss while idle"]
    for e in idle:
        notes.append("ATTENTION: Site %s %s lost fuel while nothing was being sold. See the first lines of Exceptions."
                     % (e["site"], e["where"]))
    for x in rep["summary"]:
        if x["note"]:
            notes.append("Site %s tank %s: %s." % (x["site"], x["tank"], x["note"]))
    if changes:
        notes.append("ATTENTION: records received or corrections entered since would have changed a closed month. Closed"
                     " figures were left as they are. The differences are at the top of Exceptions.")
    r += 1
    for n in notes:
        r += 1
        c = ws.cell(r, 1, n)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=13)
        c.alignment = WRAP
        ws.row_dimensions[r].height = 15 * (1 + len(n) // 190)
        if n.startswith("ATTENTION"):
            c.font, c.fill = face(bold=True), RED
    _page(ws, "%d:%d" % (top, top))

    # ---- Daily
    ws = wb.create_sheet("Daily")
    _head(ws, 1, DAILY)
    for r, x in enumerate(rep["daily"], 2):
        vals = [_date(x["date"]), x["site"], x["tank"], x["product"]] + [x[f] for f in FLOWS] + [x["corrected"], x["note"]]
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, v)
            if i == 1:
                c.number_format = "mm/dd/yyyy"
            elif 5 <= i <= 11:
                c.number_format = GAL
            elif i in (2, 3, 12):
                c.alignment = Alignment(horizontal="center")
    last = len(rep["daily"]) + 1
    if last > 1:
        ws.conditional_formatting.add("A2:M%d" % last, FormulaRule(formula=['$L2="Y"'], fill=YEL))
        ws.conditional_formatting.add("A2:M%d" % last, FormulaRule(formula=['$M2<>""'], fill=GREY))
    ws.freeze_panes = "E2"
    ws.auto_filter.ref = "A1:M%d" % last
    _page(ws, "1:1")

    # ---- Exceptions
    ws = wb.create_sheet("Exceptions")
    _head(ws, 1, EXCEPT)
    rows = []
    for c in changes:
        d = c["diff"]
        parts = ["%s %+.1f" % (f, d[f]) for f in FLOWS if d[f]]
        res = "" if c["old_result"] == c["new_result"] else " Result would go from %s to %s." % (c["old_result"], c["new_result"])
        rows.append(["Closed month changed", c["site"], "T" + c["tank"], _date(c["month"] + "-01"), "Month of " + c["month"],
                     "Would now differ from the closed figures by: %s.%s Gallons shown are the change in variance; the"
                     " two columns after are the closed variance and what it would be now." % (", ".join(parts) or "none", res),
                     d["variance"], c["old"], c["new"], "", "", ""])
    for e in rep["exceptions"]:
        rows.append([e["category"], e["site"], e["where"], _date(e["date"]), e["reference"], e["detail"], e["gallons"],
                     _num(e["original"]), _num(e["corrected"]), e["reason"], e["entered"], e["source"]])
    for r, vals in enumerate(rows or [["None"]], 2):
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, v)
            c.alignment, c.border = WRAP, LINE
            if i in (8, 9):
                c.alignment = Alignment(horizontal="right", vertical="top")
            elif i == 10:
                c.alignment = Alignment(wrap_text=True, vertical="top", indent=1)
            if i == 4:
                c.number_format = "mm/dd/yyyy"
            elif i == 7:
                c.number_format = GAL
            elif i in (8, 9) and isinstance(v, float):
                c.number_format = "#,##0.0"
        if vals[0] in ("Closed month changed", "Loss while idle", "Correction not applied", "Check the console"):
            ws.cell(r, 1).fill = RED
        elif vals[0] == "Correction applied":
            ws.cell(r, 1).fill = YEL
        need = max([len(str(v)) / (EXCEPT[i][1] - 1) for i, v in enumerate(vals) if v not in (None, "") and i != 3] + [1])
        ws.row_dimensions[r].height = 15 * (int(need) + 1 if need > 1 else 1)
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = "A1:L%d" % (len(rows) + 1)
    _page(ws, "1:1")

    tmp = path + ".tmp"
    wb.save(tmp)
    try:
        os.replace(tmp, path)     # a half-written workbook never takes the old one's place
    except OSError:
        os.remove(tmp)
        raise


def _num(s):
    """Quantities as numbers; site codes such as 07 and dates stay text."""
    if isinstance(s, (int, float)):
        return float(s)
    try:
        return float(s) if s and not (s.startswith("0") and len(s) == 2) else s
    except ValueError:
        return s
