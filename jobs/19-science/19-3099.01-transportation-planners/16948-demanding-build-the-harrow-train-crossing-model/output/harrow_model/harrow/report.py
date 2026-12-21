"""Writes the committee's table (on Lauren's blank) and the detail workbook."""
import copy
import os

import numpy as np
import openpyxl
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter

TABLE = {     # row in the blank: (measure, number format)
    12: ("no way across", "0"), 19: ("vehicle-hours waiting", "0"),
    21: ("scene share", "0.0%"), 22: ("scene median", "0.0"), 23: ("scene p90", "0.0")}
SECTION5 = [
    ("Scene to ER door: median, minutes", "ER median", "0.0"),
    ("Scene to ER door: 90th percentile, minutes", "ER p90", "0.0"),
    ("Runs a year losing over 2 min to a train, to scene (of {calls a year})", "out: runs a year losing over 2 min", "0"),
    ("Runs a year losing over 2 min to a train, to ER (of {transports a year})", "back: runs a year losing over 2 min", "0"),
    ("Runs a year losing over 10 min to a train, to scene", "out: runs a year losing over 10 min", "0.0"),
    ("Runs a year losing over 10 min to a train, to ER", "back: runs a year losing over 10 min", "0.0"),
    ("Vehicles per weekday that lose the crossing they would have used", "displaced vehicles", "#,##0"),
    ("  Extra distance for them, miles per trip", "displaced miles each", "0.0"),
    ("  Extra driving for them, minutes per trip", "displaced driving minutes each", "0.0"),
    ("  Net change in their time with gate waits, minutes per trip", "displaced net minutes each", "+0.0;-0.0;0.0"),
    ("Change in vehicle-miles per weekday, all crossing traffic, from 2040 no build", "change in vehicle-miles", "+#,##0;-#,##0;0"),
    ("County Road 29 (outside town): minutes per day shut", "gates {cr}", "0"),
    ("  Of that, minutes per day with a train standing on it", "standing {cr}", "0"),
    ("  Times per day a standing train blocks it", "trains a day standing on {cr}", "0.0"),
]
FOOT = [
    "Every figure is a long-run average from the model, today's included. Month-to-month ranges are on the next sheet.",
    "In A the Airport Rd vehicles are on the bridge. In B the Laramie Ave vehicles are on the bridge. Bridges have no gates.",
    "County Road 29 is outside town and does not count in section 2.",
]


def _style(dst, src):
    for a in ("font", "border", "fill", "alignment", "number_format", "protection"):
        setattr(dst, a, copy.copy(getattr(src, a)))


def _put(ws, row, col, v, fmt):
    c = ws.cell(row, col)
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    if isinstance(v, str):
        c.value = v
        c.font = Font(name="Calibri", size=10, italic=True, color="00595959")
    else:
        c.value = round(float(v), -1) if "#,##0" in fmt else float(v)      # vehicles to the nearest 10
        c.number_format = fmt


def committee_table(path, blank, results, scen, data, committee=True):
    wb = openpyxl.load_workbook(blank)
    ws = wb.active
    cols = {s["table_column"]: k for k, s in scen.items() if committee and "table_column" in s}
    if not committee:                                   # same layout, one column per other scenario
        for c in "BCDEFG":
            ws[f"{c}4"].value = None
        for i, k in enumerate([k for k, s in scen.items() if "table_column" not in s]):
            cols[get_column_letter(2 + i)] = k
        ws["A1"].value = "Harrow Crossings model: other runs, same layout as the committee table"
    cr = data.outside[0]
    n5 = len(SECTION5)
    last = ws.max_row
    for r in range(25, 25 + n5):
        for c in range(1, 8):
            if r > last:
                _style(ws.cell(r, c), ws.cell(last, c))
    names = {r: ws.cell(r, 1).value for r in range(6, 11)}
    any_res = results[next(iter(results))]
    for j, (lab, _, _) in enumerate(SECTION5):
        lab = lab.replace("{calls a year}", str(any_res["calls a year"])).replace(
            "{transports a year}", str(any_res["transports a year"]))
        ws.cell(25 + j, 1).value = lab
        ws.cell(25 + j, 1).alignment = Alignment(wrap_text=True, vertical="center")
        if len(lab) > 66:
            ws.row_dimensions[25 + j].height = 30
    for L, k in cols.items():
        c, res = openpyxl.utils.column_index_from_string(L), results[k]
        if c > 7:
            for r in range(4, 25 + n5):
                _style(ws.cell(r, c), ws.cell(r, 7))
            ws.column_dimensions[L].width = 16
        ws.cell(4, c).value = scen[k]["title"]
        for r, nm in names.items():
            st = res["status"].get(nm)
            _put(ws, r, c, {"closed": "closed"}.get(st, "no gates (bridge)") if st else res[f"gates {nm}"], "0")
            v = res.get(f"vehicles {nm}")
            _put(ws, r + 8, c, "closed" if v is None else v, "#,##0")
        for r, (m, f) in TABLE.items():
            _put(ws, r, c, res[m], f)
        for j, (_, m, f) in enumerate(SECTION5):
            m = m.replace("{cr}", cr)
            if m in res:
                v = res[m]
            elif m.startswith("displaced"):
                v = "none"
            else:
                v = "base" if k == "no_build" else "n/a"
            _put(ws, 25 + j, c, v, f)
    for j, t in enumerate(FOOT):
        c = ws.cell(26 + n5 + j, 1)
        c.value = t
        c.font = Font(name="Calibri", size=10, italic=True)
    for r in range(1, 26 + n5):                          # the blank leaves the font unset on some cells
        for c in range(1, ws.max_column + 1):
            f = copy.copy(ws.cell(r, c).font)
            if f.name is None:
                ws.cell(r, c).font = Font(name="Calibri", size=f.sz or 11, bold=f.b, color=f.color)
    ws.freeze_panes = "B5"
    ws.print_area = f"A1:{get_column_letter(max(7, *[openpyxl.utils.column_index_from_string(L) for L in cols]))}{26 + n5 + len(FOOT)}"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 1
    ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    month_sheet(wb, results, scen, cols, data)
    wb.save(path)


def _head(ws, r, vals):
    from openpyxl.styles import PatternFill
    for i, v in enumerate(vals, 1):
        c = ws.cell(r, i, v)
        c.font = Font(bold=True, color="00FFFFFF")
        c.fill = PatternFill("solid", fgColor="003F5B73")
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[r].height = 45


def month_sheet(wb, results, scen, cols, data):
    """How much one four-week month, or one year of calls, can differ from the average."""
    ws = wb.create_sheet("Month to month")
    ws["A1"] = "How much a single month or year can differ from the averages on the first sheet"
    ws["A1"].font = Font(bold=True, size=12)
    ws["A2"] = ("8 in 10 simulated four-week months (or years of ambulance calls) fall in the range shown. "
                "This is luck of the draw in trains and calls only; it does not cover error in the 2040 forecast.")
    ks = [cols[c] for c in sorted(cols, key=lambda x: (len(x), x))]
    _head(ws, 4, ["Measure"] + [scen[k]["title"] for k in ks])
    rows = [(f"Gates down, {c}, minutes per day (month)", f"gates {c}", 1, "{:.0f} to {:.0f}") for c in data.town + data.outside]
    rows += [("No way across town, minutes per day (month)", "no way across", 1, "{:.0f} to {:.0f}"),
             ("Vehicle-hours waiting, average weekday (month)", "vehicle-hours waiting", 1, "{:.0f} to {:.0f}"),
             ("Share of calls reached in 8 minutes or less (year)", "_year share", 100, "{:.0f}% to {:.0f}%"),
             ("Dispatch to scene, 90th percentile, minutes (year)", "_year p90", 1, "{:.1f} to {:.1f}"),
             ("Scene to ER door, 90th percentile, minutes (year)", "_year ER p90", 1, "{:.1f} to {:.1f}")]
    for i, (lab, m, f, t) in enumerate(rows):
        ws.cell(5 + i, 1, lab)
        for j, k in enumerate(ks):
            x = results[k]["_months"].get(m)
            short = m[6:] if m.startswith("gates ") else ""
            st = results[k]["status"].get(short)
            v = ("closed" if st == "closed" else "no gates") if st else t.format(*(f * np.quantile(x, [.1, .9])))
            c = ws.cell(5 + i, 2 + j, v)
            c.alignment = Alignment(horizontal="center")
    ws.column_dimensions["A"].width = 56
    for j in range(len(ks)):
        ws.column_dimensions[get_column_letter(2 + j)].width = 18
    ws.freeze_panes = "B5"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToHeight = 1
    ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)


def details(path, results, scen, rows):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "All scenarios"
    ks = list(results)
    _head(ws, 1, ["Measure"] + [scen[k]["title"] for k in ks])
    meas, flat = [], {}
    for k in ks:
        flat[k] = {}
        for m, v in results[k].items():
            if m.startswith("_") or m == "status":
                continue
            for mm, vv in ({f"{m}: {a}": b for a, b in v.items()} if isinstance(v, dict) else {m: v}).items():
                flat[k][mm] = vv
                if mm not in meas:
                    meas.append(mm)
    for i, m in enumerate(meas, 2):
        ws.cell(i, 1, m)
        for j, k in enumerate(ks, 2):
            if m in flat[k]:
                c = ws.cell(i, j, round(float(flat[k][m]), 4))
                c.number_format = "0.0%" if " share" in m or m.startswith("share") else "#,##0.0"
    ws.column_dimensions["A"].width = 52
    for j in range(len(ks)):
        ws.column_dimensions[get_column_letter(2 + j)].width = 20
    ws.freeze_panes = "B2"

    ws = wb.create_sheet("By south zone")
    _head(ws, 1, ["South zone", "Scenario", "Trips per weekday", "Driving, min per trip", "Gate wait, min per trip",
                  "Total, min per trip", "Miles per trip"])
    i = 2
    for z in range(len(results[ks[0]]["_zone"])):
        for k in ks:
            q = results[k]["_zone"].iloc[z]
            for j, v in enumerate([q.zone, scen[k]["title"], q.trips, q.drive_min, q.wait_min, q.drive_min + q.wait_min, q.miles], 1):
                c = ws.cell(i, j, v if isinstance(v, str) else float(v))
                if j > 2:
                    c.number_format = "#,##0" if j == 3 else "0.0"
            i += 1
    for L, wd in zip("ABCDEFG", (32, 48, 16, 16, 16, 16, 16)):
        ws.column_dimensions[L].width = wd
    ws.freeze_panes = "A2"

    ws = wb.create_sheet("Ambulance by hour")
    _head(ws, 1, ["Hour of dispatch"] + [scen[k]["title"] for k in ks])
    for h in range(24):
        ws.cell(2 + h, 1, f"{h:02d}:00")
        for j, k in enumerate(ks, 2):
            if h in results[k]["_hour"].index:
                ws.cell(2 + h, j, float(results[k]["_hour"][h])).number_format = "0%"
    ws.cell(27, 1, "Share of south-side priority 1 and 2 calls reached in 8 minutes or less. Few calls in any one hour, so read the pattern, not the single cells.")
    ws.column_dimensions["A"].width = 18
    for j in range(len(ks)):
        ws.column_dimensions[get_column_letter(2 + j)].width = 20
    ws.freeze_panes = "B2"

    if rows:
        ws = wb.create_sheet("Match to today")
        _head(ws, 1, ["Group", "What", "Measured", "Model", "Difference", "Note"])
        for i, (g, w, a, b, n) in enumerate(rows, 2):
            for j, v in enumerate([g, w, float(a), float(b), float(b) - float(a), n], 1):
                c = ws.cell(i, j, v)
                if 3 <= j <= 5:
                    c.number_format = "#,##0.0"
        for L, wd in zip("ABCDEF", (40, 58, 12, 12, 12, 60)):
            ws.column_dimensions[L].width = wd
        ws.freeze_panes = "A2"
    wb.save(path)
