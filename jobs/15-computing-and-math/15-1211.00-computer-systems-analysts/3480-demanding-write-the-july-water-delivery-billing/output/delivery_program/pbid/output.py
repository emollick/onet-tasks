"""Write the workbook and the readings file."""
import csv
import datetime as dt

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from .common import CFS_HOURS_TO_AF, CORRECTED, ESTIMATED, MEASURED, QUARTER, Stop, rounded
from .radio import QUALITY

HEAD = PatternFill("solid", fgColor="1F4E5F")
AMBER = PatternFill("solid", fgColor="FFF2CC")
GREY = PatternFill("solid", fgColor="EDEDED")
THIN = Side(style="thin", color="BFBFBF")
WHEN, DAY = "mm/dd/yyyy hh:mm", "mm/dd/yyyy"


def sheet(wb, title, heads, widths, formats, landscape=True):
    ws = wb.create_sheet(title)
    ws.append(heads)
    for i, (w, _) in enumerate(zip(widths, heads), 1):
        ws.column_dimensions[get_column_letter(i)].width = w
        c = ws.cell(1, i)
        c.fill, c.font = HEAD, Font(name="Calibri", bold=True, color="FFFFFF")
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    ws.row_dimensions[1].height = 62 if title == "Runs" else 34
    ws.freeze_panes = "A2"
    ws.formats = formats
    p = ws.page_setup
    p.orientation, p.paperSize, p.fitToWidth, p.fitToHeight = "landscape", 1, 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top = ws.page_margins.bottom = 0.5
    ws.print_title_rows = "1:1"
    ws.oddFooter.center.text = title + "  page &P of &N"
    return ws


def dress(ws, row, wrap=(), fill=None, bold=False, lines=1):
    for i, f in enumerate(ws.formats, 1):
        c = ws.cell(row, i)
        if f:
            c.number_format = f
        c.alignment = Alignment(wrap_text=i in wrap, vertical="top",
                                horizontal="center" if f in (WHEN, DAY) else "left" if i in wrap or f == "@" else None,
                                indent=1 if (i in wrap or f == "@") and i > 1 else 0)
        c.border = Border(bottom=THIN)
        if fill:
            c.fill = fill
        if bold:
            c.font = Font(name="Calibri", bold=True)
    if lines > 1:
        ws.row_dimensions[row].height = 15 * lines


def lines_needed(pairs):
    """Rows of text each wrapped cell needs: [(text, column width)]."""
    return max(1, *(sum(-(-len(p) // max(1, int(w * 0.95))) or 1 for p in str(t or "").split("\n")) for t, w in pairs))


def workbook(path, runs, accounts, stations, exc_rows, settings, first, last, allotment_heading):
    wb = Workbook()
    wb.remove(wb.active)

    ws = sheet(wb, "Runs",
               ["Work order", "Account", "Name", "Lateral", "On", "Off", "Hours", "Ordered rate (miner's inches)",
                "Average delivered rate (miner's inches)", "Ordered AF", "Delivered AF", "Percent difference",
                "Hours estimated", "Billed AF", "Billed on", "How the number was reached"],
               [10, 9, 36, 11, 17, 17, 7.5, 12, 13, 9.5, 10, 11, 10.5, 9, 13, 84],
               ["@", "0", "@", "@", WHEN, WHEN, "0.00", "0", "0", "0.00", "0.00", '+0.0"%";-0.0"%";0.0"%"', "0.00", "0.00", "@", "@"])
    for r in runs:
        text = r.explanation
        ws.append([r.order, r.account, r.name, r.lateral, r.on, r.off, round(r.hours, 4), r.rate, rounded(r.avg_mi, 1),
                   r.ordered_af, r.delivered_af, rounded(r.percent, 1), rounded(r.est_hours), r.billed_af, r.billed_on, text])
        dress(ws, ws.max_row, (16,), AMBER if r.billed_on == "ESTIMATE" else None, lines=lines_needed([(text, 84)]))
    if runs:
        ws.auto_filter.ref = f"A1:P{ws.max_row}"
    ws.freeze_panes = "B2"

    ws = sheet(wb, "Accounts", ["Account", "Name", "Runs", "Billed AF", "Base AF", "Excess AF", "Charge",
                                "The statement must say"],
               [10, 38, 8, 12, 12, 12, 14, 52], ["0", "@", "0", "0.00", "0.00", "0.00", '"$"#,##0.00', "@"])
    for a in accounts:
        note = ("Run " + ", ".join(a["estimated"]) + (" was an estimated delivery" if len(a["estimated"]) == 1 else
                " were estimated deliveries") + " (Rules 7.5)") if a["estimated"] else ""
        ws.append([a["account"], a["name"], a["runs"], a["af"], a["base"], a["excess"], a["charge"], note])
        dress(ws, ws.max_row, (8,), AMBER if note else None, lines=lines_needed([(note, 52)]))
    ws.append(["TOTAL", None, sum(a["runs"] for a in accounts), rounded(sum(a["af"] for a in accounts)), None,
               rounded(sum(a["excess"] for a in accounts)), rounded(sum(a["charge"] for a in accounts))])
    dress(ws, ws.max_row, (), GREY, True)
    ws["E1"] = f"Base AF ({allotment_heading})" if first.strftime("%B").lower() not in allotment_heading.lower() else "Base AF"

    numbers = sorted(stations)
    ws = sheet(wb, "Daily", ["Day"] + [settings.lateral(n) + " AF" for n in numbers] + ["All laterals AF", "Of that, estimated AF"],
               [44] + [12] * len(numbers) + [12, 13], [DAY] + ["0.00"] * (len(numbers) + 2))
    daily, kinds = {}, {k: {n: 0.0 for n in numbers} for k in
                        (MEASURED, CORRECTED, ESTIMATED, "order", "none", "all")}
    for n in numbers:
        sm = stations[n]
        for t in sm.stamps:
            if not first < t <= last:
                continue
            r = sm.r[t]
            af = r.flow * 0.25 * CFS_HOURS_TO_AF
            d = daily.setdefault((t - QUARTER).date(), {})
            d[n] = d.get(n, 0.0) + af
            if r.status == ESTIMATED:
                d["est"] = d.get("est", 0.0) + af
            kinds[r.status][n] += af
            kinds["all"][n] += af
            if r.from_order:
                kinds["order"][n] += af
            kinds["none"][n] += sm.no_run.get(t, 0.0)
    for day in sorted(daily):
        d = daily[day]
        ws.append([dt.datetime.combine(day, dt.time())] + [rounded(d[n]) for n in numbers]
                  + [rounded(sum(d[n] for n in numbers)), rounded(d.get("est", 0.0))])
        dress(ws, ws.max_row)
        ws.cell(ws.max_row, 1).alignment = Alignment(horizontal="left")
    def total(label, k, bold=False):
        v = kinds[k]
        ws.append([label] + [rounded(v[n]) for n in numbers] + [rounded(sum(v.values())), None])
        dress(ws, ws.max_row, (1,), GREY, bold)
    total("Month total", "all", True)
    ws.cell(ws.max_row, len(numbers) + 3, rounded(sum(kinds[ESTIMATED].values())))
    total("  of which MEASURED", MEASURED)
    total("  of which CORRECTED", CORRECTED)
    total("  of which ESTIMATED", ESTIMATED)
    total("  of the estimated, taken from an order", "order")
    total("Passed with no run open (in the total above)", "none")

    ws = sheet(wb, "Exceptions", ["Station", "From", "To", "What was found", "What the program did about it",
                                  "Who should look at it"],
               [9, 17, 17, 74, 62, 42], ["@", WHEN, WHEN, "@", "@", "@"])
    for e in exc_rows:
        a, b = e["start"] or first, e["end"] or last
        ws.append([str(e["station"]) if str(e["station"]).isdigit() is False else int(e["station"]), a, b, e["found"],
                   e["did"], e["who"]])
        dress(ws, ws.max_row, (4, 5, 6), AMBER if e["urgent"] else None,
              lines=lines_needed([(e["found"], 72), (e["did"], 60), (e["who"], 40)]))
        ws.cell(ws.max_row, 1).alignment = Alignment(horizontal="center", vertical="top")
    if exc_rows:
        ws.auto_filter.ref = f"A1:F{ws.max_row}"
    save(wb.save, path)
    return kinds


def save(write, path):
    try:
        write(path)
    except PermissionError:
        raise Stop(f"Cannot write {path}. If it is open in Excel, close it and run again.")


def readings_file(path, stations, first, last):
    def f3(x):
        return "" if x is None else f"{x:.3f}"

    def write(p):
        with open(p, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["station", "quarter_hour_end", "raw_ha_ft", "raw_hb_ft", "ha_used_ft", "hb_used_ft", "flow_cfs",
                        "status", "reason", "sent_a", "sent_b", "sent_unit", "sensor_depth_taken_off_by_logger",
                        "quality_a", "quality_b", "logger_clock", "radio_file", "radio_line"])
            for n in sorted(stations):
                sm = stations[n]
                for t in sm.stamps:
                    if not first < t <= last:
                        continue
                    r = sm.r[t]
                    two = r.qb is not None
                    w.writerow([n, f"{t:%Y-%m-%d %H:%M}", f3(r.raw_a), f3(r.raw_b), f3(r.ha), f3(r.hb), f"{r.flow:.3f}",
                                r.status, "; ".join(r.reasons), "" if r.na is None else r.na,
                                "" if r.nb is None else r.nb, r.unit or "",
                                "" if r.keyed is None else "yes" if r.keyed else "no",
                                QUALITY[r.qa], QUALITY[r.qb] if two else "",
                                f"{r.logger_time:%Y-%m-%d %H:%M}" if r.logger_time else "", r.file or "", r.line or ""])
    save(write, path)
