#!/usr/bin/env python3
"""make_figures.py   Write the section 3 figures (F1 to F7) from the database to one Excel workbook.

  python make_figures.py DATABASE.db FIGURES.xlsx --from 2026-04 --to 2026-06

Every number is read from a v_ view. Nothing is worked out here except totals over the months asked for.
The VINs for F7 are those in requirements rev 4; give others with --vin, once for each.
"""
import argparse, datetime as dt, os, sqlite3
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table

VINS = ["YX7F4SBG5TB022076", "YX7T3BAE9TB022507", "YX7T3BAE4TG022420", "YX7T3BAE7TG022296",
        "YX7T3WAE4TG022280", "YX7T3BAE7TG022170", "YX7S5VCG7TB022530", "YX7S5VCG2TG021692"]
USD, QTY, DAYS, STAMP, DATE = '#,##0.00;[Red]-#,##0.00;"-"', '#,##0;-#,##0;"-"', "0.0", "yyyy-mm-dd hh:mm", "yyyy-mm-dd"
HEAD, TOTAL, RULE = PatternFill("solid", fgColor="1F3A4D"), PatternFill("solid", fgColor="E6ECF0"), Side(style="thin", color="9AA7B0")
FONT = "Calibri"


class Sheet:
    def __init__(self, wb, name, title, basis, widths):
        self.ws = wb.create_sheet(name); self.row = 1
        self.put(title, Font(name=FONT, size=14, bold=True))
        for line in basis:
            self.put(line, Font(name=FONT, size=10, color="44525C"))
        self.row += 1
        for i, w in enumerate(widths, 1):
            self.ws.column_dimensions[get_column_letter(i)].width = w
        self.ws.sheet_view.showGridLines = False
        p = self.ws.page_setup
        p.orientation, p.fitToWidth, p.fitToHeight = "landscape", 1, 0
        self.ws.page_margins.left = self.ws.page_margins.right = 0.4
        self.ws.sheet_properties.pageSetUpPr.fitToPage = True
        self.ws.print_options.horizontalCentered = False
        self.ws.oddFooter.left.text, self.ws.oddFooter.right.text = name, "Page &P of &N"

    def put(self, text, font):
        c = self.ws.cell(self.row, 1, text); c.font = font; c.alignment = Alignment(vertical="top"); self.row += 1

    def heading(self, text):
        self.row += 1
        self.put(text, Font(name=FONT, size=11, bold=True))

    def table(self, heads, rows, formats, totals=0, keep=False, wrap=()):
        """heads, then rows; the last `totals` rows are styled as totals. keep=True makes it an Excel table."""
        top = self.row
        for i, h in enumerate(heads, 1):
            c = self.ws.cell(top, i, h)
            c.font, c.fill = Font(name=FONT, size=10, bold=True, color="FFFFFF"), HEAD
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="right") if formats[i - 1] else Alignment(wrap_text=True, vertical="center", horizontal="left", indent=1 if i > 1 else 0)
        for k, r in enumerate(rows):
            last = k >= len(rows) - totals
            for i, v in enumerate(r, 1):
                f = formats[i - 1]
                if f in (STAMP, DATE) and isinstance(v, str) and v[:2] == "20":
                    v = dt.datetime.strptime(v[:16] if f == STAMP else v[:10], "%Y-%m-%d %H:%M" if f == STAMP else "%Y-%m-%d")
                c = self.ws.cell(top + 1 + k, i, v)
                c.font = Font(name=FONT, size=10, bold=last)
                if f:
                    c.number_format = f; c.alignment = Alignment(horizontal="right", vertical="top")
                else:
                    c.alignment = Alignment(wrap_text=(i - 1) in wrap, vertical="top", horizontal="left", indent=1 if i > 1 else 0)
                if last:
                    c.fill, c.border = TOTAL, Border(top=RULE)
        self.row = top + len(rows) + 1
        if keep:
            # An Excel table: filter buttons, and the headings replace the column letters while scrolling
            t = Table(displayName="DifferenceLines", ref=f"A{top}:{get_column_letter(len(heads))}{self.row - 1}")
            self.ws.add_table(t)
            self.ws.print_title_rows = f"{top}:{top}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("database"); p.add_argument("workbook")
    p.add_argument("--from", dest="first", required=True, metavar="YYYY-MM"); p.add_argument("--to", dest="last", required=True, metavar="YYYY-MM")
    p.add_argument("--vin", action="append")
    a = p.parse_args()
    con = sqlite3.connect(a.database)
    q = lambda sql, *args: con.execute(sql, args).fetchall()
    local = lambda ts: q("SELECT datetime(?1, (SELECT utc_offset_minute_qty FROM time_zone_offset WHERE time_zone_cd = 'America/New_York' AND offset_start_ts <= ?1 "
                         "ORDER BY offset_start_ts DESC LIMIT 1) || ' minutes')", ts)[0][0]
    months = [m for m, in q("SELECT DISTINCT strftime('%Y-%m', calendar_dt) FROM calendar_day WHERE strftime('%Y-%m', calendar_dt) BETWEEN ? AND ? ORDER BY 1", a.first, a.last)]
    name = lambda m: dt.datetime.strptime(m, "%Y-%m").strftime("%B %Y")
    quarter = months[-1][:4] + "-Q" + str((int(months[-1][5:]) + 2) // 3)
    span = quarter if len(months) == 3 and int(months[0][5:]) % 3 == 1 else f"{months[0]} to {months[-1]}"
    pulled = local(q("SELECT MAX(extract_ts) FROM load_batch")[0][0])[:16]
    rng = (a.first, a.last)
    now = f"Records and agreement as held at the extract of {pulled} ET."
    wb = Workbook(); wb.remove(wb.active)

    # ------------------------------------------------------------ F1
    missing = q("SELECT COUNT(*) FROM v_data_exception WHERE exception_type_text = 'Manifest unit with no arrival'")[0][0]
    s = Sheet(wb, "F1 Units on terminal", "F1. Units on the terminal at the close of each month, by model",
              ["Source: v_terminal_count. Close = midnight, Baltimore time. " + now]
              + ([f"{missing} units on the manifests are not counted: their arrival was scanned under a wrong VIN and not yet corrected (v_data_exception)."] if missing else []), [10, 22] + [15] * len(months))
    ends = [q("SELECT date(? || '-01', '+1 month', '-1 day')", m)[0][0] for m in months]
    count = {(d, m): n for d, m, n in q("SELECT storage_dt, model_cd, SUM(unit_qty) FROM v_terminal_count GROUP BY 1, 2")}
    models = q("SELECT model_cd, model_name FROM model ORDER BY model_cd")
    s.table(["Model", "Name"] + [dt.date.fromisoformat(d).strftime("%-d %B %Y") if os.name != "nt" else d for d in ends],
            [[c, n] + [count.get((d, c), 0) for d in ends] for c, n in models] + [["Total", ""] + [sum(count.get((d, c), 0) for c, _ in models) for d in ends]],
            [None, None] + [QTY] * len(ends), 1)

    # ------------------------------------------------------------ F2
    cols = "storage_day_qty, excluded_day_qty, free_day_used_qty, chargeable_day_qty, tier_1_day_qty, tier_2_day_qty, tier_3_day_qty, tier_4_up_day_qty, charge_amt"
    rows = [list(r) for r in q(f"SELECT month_no, unit_qty, receipt_qty, {cols} FROM v_storage_total WHERE month_no BETWEEN ? AND ? ORDER BY 1", *rng)]
    whole = q("SELECT COUNT(DISTINCT vin), COUNT(DISTINCT vin || '/' || receipt_no) FROM v_storage_month WHERE month_no BETWEEN ? AND ?", *rng)[0]
    total = [span, *whole] + [sum(r[i] for r in rows) for i in range(3, 12)]
    heads = ["Month", "Units", "Receipts", "Storage days", "Excluded days", "Free days used", "Chargeable days", "Tier 1 days", "Tier 2 days", "Tier 3 days", "Tier 4+ days", "Charge USD"]
    keep = [i for i in range(12) if i != 10 or total[10]]
    s = Sheet(wb, "F2 Storage by month", "F2. Storage days and charge by month",
              ["Source: v_storage_total. " + now, "Storage days = excluded + free + chargeable. Chargeable = the sum of the tiers.",
               "A unit or receipt present in two months counts in both, so the bottom line counts each once and is less than the column sum."], [13] + [13] * 11)
    s.table([heads[i] for i in keep], [[r[i] for i in keep] for r in rows + [total]], [([None] + [QTY] * 10 + [USD])[i] for i in keep], 1)

    # ------------------------------------------------------------ F3
    rows = [list(r) for r in q("""SELECT invoice_no, month_no, cut_off_ts, issued_dt, invoiced_line_qty, invoiced_amt, cut_off_line_qty, cut_off_charge_amt, cut_off_difference_amt,
                                  billing_run_charge_amt, billing_run_match_line_qty, hold_history_inferred_flag FROM v_invoice_check WHERE month_no BETWEEN ? AND ? ORDER BY month_no""", *rng)]
    for r in rows:
        r[2] = local(r[2]); r[11] = "Part inferred" if r[11] else "Logged"
    s = Sheet(wb, "F3 Cut-off vs invoice", "F3. Charge on the records held at each invoice cut-off, against the invoice",
              ["Source: v_invoice_check. Records, size classes, free time and rates as entered by the cut-off. Later corrections and terms are left out.",
               "The whole difference is the hour at which a day closes. The billing run closed days at midnight UTC; the agreement (1.8) closes them at midnight in Baltimore.",
               "The last three columns show this: with days closed at midnight UTC, the database reproduces every invoice line to the cent.",
               "Hold history before 18 May 2026 13:00 UTC was not logged, so the April figure rests partly on inferred hold states (design note, section 4)."],
              [14, 10, 17, 12, 10, 13, 11, 15, 13, 15, 13, 14])
    tot = ["Total", "", "", ""] + [sum(r[i] for r in rows) for i in range(4, 11)] + [""]
    s.table(["Invoice", "Month", "Cut-off (ET)", "Issued", "Invoice lines", "Invoiced USD", "Receipts charged", "Charge at cut-off USD", "Difference USD", "Charge, UTC midnight USD", "Lines reproduced", "Hold history"],
            rows + [tot], [None, None, STAMP, DATE, QTY, USD, QTY, USD, USD, USD, QTY, None], 1)

    # ------------------------------------------------------------ F4
    parts = [("DAY", "day"), ("YARD", "yard"), ("HOLD", "hold"), ("TERMS", "terms"), ("RUN", "run")]
    names = dict(q("SELECT cause_cd, cause_name FROM difference_cause"))
    s = Sheet(wb, "F4 Differences", "F4. Every invoice line and every unit-month with a charge now: invoiced, current, difference, cause",
              ["Source: v_charge_difference (lines), v_difference_summary (causes). " + now, "Difference = current less invoiced. Negative (red) is a credit due to Norvane.",
               "The causes are separated by changing one thing at a time in the order shown, so they add to the difference exactly. A line can have more than one.",
               "A unit with two receipts in a month has a row for each. A blank line number means a charge now with no invoice line."],
              [13, 10, 10, 22, 17, 9, 13, 13, 14, 14, 14, 14, 15, 14, 52, 64])
    s.heading("Totals by month")
    sums = q("""SELECT month_no, invoice_no, COUNT(*), ROUND(SUM(invoiced_amt), 2), ROUND(SUM(current_charge_amt), 2), ROUND(SUM(difference_amt), 2), ROUND(SUM(day_cause_amt), 2), ROUND(SUM(yard_cause_amt), 2),
                ROUND(SUM(hold_cause_amt), 2), ROUND(SUM(terms_cause_amt), 2), ROUND(SUM(run_cause_amt), 2) FROM v_charge_difference WHERE month_no BETWEEN ? AND ? GROUP BY 1, 2 ORDER BY 1""", *rng)
    lay = lambda r: [r[1], r[0], None, "", "", r[2]] + list(r[3:])
    blank = [None, None, None, None, None, QTY] + [USD] * 8
    short = ["Day closed on UTC clock", "Yard record corrected", "Hold record corrected", "New terms (Amendment 3)", "Run not reproduced"]
    if any(t for t, in q("SELECT DISTINCT change_text FROM v_difference_summary WHERE cause_cd = 'TERMS' AND month_no BETWEEN ? AND ?", *rng) if "Amd 3" not in t):
        short[3] = "New terms"
    s.table(["Invoice", "Month", "", "", "", "Rows", "Invoiced USD", "Current USD", "Difference USD"] + [x + " USD" for x in short],
            [lay(r) for r in sums] + [lay(["", "Total"] + [round(sum(r[i] for r in sums), 2) for i in range(2, 11)])], blank, 1)
    s.heading("Totals by cause")
    by = {}
    for m, cd, ch, n, v in q("SELECT month_no, cause_cd, change_text, line_qty, cause_amt FROM v_difference_summary WHERE month_no BETWEEN ? AND ? ORDER BY step_no, change_text", *rng):
        by.setdefault((cd, ch), {})[m] = (n, v)
    rows = []
    for (cd, ch), v in by.items():
        rows.append([names[cd], None, None, ch if ch != names[cd] else "", None, sum(n for n, _ in v.values())] + [v.get(m, (0, 0))[1] for m in months] + [round(sum(x for _, x in v.values()), 2)])
    end = ["Total", None, None, None, None, None] + [round(sum(r[6 + i] for r in rows), 2) for i in range(len(months) + 1)]
    s.table(["Cause", "", "", "What changed", "", "Rows"] + [name(m) + " USD" for m in months] + ["Total USD"], rows + [end], [None] * 5 + [QTY] + [USD] * (len(months) + 1), 1)
    s.heading("Lines")
    rows = [list(r) for r in q("""SELECT invoice_no, month_no, line_no, vin, model_name, receipt_no, invoiced_amt, current_charge_amt, difference_amt, day_cause_amt, yard_cause_amt, hold_cause_amt, terms_cause_amt, run_cause_amt,
                                  cause_list_text, record_text FROM v_charge_difference WHERE month_no BETWEEN ? AND ? ORDER BY invoice_no, line_no IS NULL, line_no, vin""", *rng)]
    s.table(["Invoice", "Month", "Line", "VIN", "Model", "Receipt", "Invoiced USD", "Current USD", "Difference USD"] + [x + " USD" for x in short] + ["Cause", "Source record"],
            rows, [None, None, "0", None, None, "0"] + [USD] * 8 + [None, None], 0, True)

    # ------------------------------------------------------------ F5
    s = Sheet(wb, "F5 Hold days", "F5. Hold days by month, hold code and responsible party",
              ["Source: v_hold_day_total. " + now, "A hold day is a storage day at whose close at least one hold was open on the unit. One unit on one day counts once in every row.",
               "A unit with two holds counts once in each code's row and once in the total, so the code rows and the party rows add to more than the total."], [12, 38, 22] + [14] * (len(months) + 1))
    s.ws.page_setup.fitToHeight = 1
    data = {}
    for m, b, h, r, n in q("SELECT period_no, breakdown_text, hold_cd, party_cd, hold_day_qty FROM v_hold_day_total WHERE period_type_text = 'MONTH' AND period_no BETWEEN ? AND ?", *rng):
        data[b, h, r, m] = n
    hn, pn = dict(q("SELECT hold_cd, hold_name FROM hold_code")), dict(q("SELECT party_cd, party_name FROM party"))
    line = lambda b, h, r: [data.get((b, h, r, m), 0) for m in months]
    heads = [name(m) for m in months] + [span]
    fm = [None] * 3 + [QTY] * (len(months) + 1)
    days = dict(q("SELECT month_no, storage_day_qty FROM v_storage_total"))
    s.heading("Total, each unit-day once")
    t = line("TOTAL", None, None); d = [days.get(m, 0) for m in months]
    s.table(["", "", ""] + heads, [["Hold days", "", ""] + t + [sum(t)], ["Storage days (F2)", "", ""] + d + [sum(d)]], fm)
    for title, b, h0 in (("By hold code", "HOLD CODE", ["Code", "Hold", ""]), ("By responsible party", "PARTY", ["Party", "Name", ""]), ("By hold code and responsible party", "HOLD CODE AND PARTY", ["Code", "Hold", "Responsible party"])):
        s.heading(title)
        keys = sorted({(h, r) for (x, h, r, _) in data if x == b}, key=lambda k: (k[0] or "", k[1] or ""))
        s.table(h0 + heads, [([h, hn[h], pn[r] if r else ""] if h else [r, pn[r], ""]) + line(b, h, r) + [sum(line(b, h, r))] for h, r in keys], fm)

    # ------------------------------------------------------------ F6
    s = Sheet(wb, "F6 Dwell", "F6. Average dwell by model, for receipts finally released in the period",
              ["Source: v_dwell. " + now, "Dwell = receipt to final release, in days. Time off the terminal inside one receipt is not deducted.",
               "The figure for the whole period is total dwell over total releases, not an average of the monthly averages."], [10, 20] + [12] * (2 * (len(months) + 1)))
    dw = {(m, c): (n, x, v) for m, c, n, x, v in q("SELECT period_no, model_cd, release_qty, dwell_day_total_qty, average_dwell_day_qty FROM v_dwell WHERE period_type_text = 'MONTH' AND period_no BETWEEN ? AND ?", *rng)}
    rows = []
    for c, n in models + [(None, "All models")]:
        r = [c or "Total", n]
        got = [dw.get((m, c), (0, 0, None)) for m in months]
        for g in got:
            r += [g[0], g[2]]
        k = sum(g[0] for g in got)
        rows.append(r + [k, round(sum(g[1] for g in got) / k, 1) if k else None])
    s.table(["Model", "Name"] + [x for m in months + [span] for x in ((name(m) if m != span else span) + " releases", "Average days")], rows, [None, None] + [QTY, DAYS] * (len(months) + 1), 1)

    # ------------------------------------------------------------ F7
    vins = a.vin or VINS
    s = Sheet(wb, "F7 Named VINs", "F7. Receipts and charges for the VINs asked for",
              ["Source: v_receipt, v_stay, v_charge_difference. Times are Eastern. " + now,
               "A unit back within 72 hours continues the same receipt (agreement 6.2); after that it is a new receipt with its own free time."], [21, 16, 9, 18, 18, 18, 18, 12, 60])
    s.heading("Receipts, with each time in and out")
    rows = []
    for v in vins:
        for r in q("""SELECT s.vin, r.model_name, s.receipt_no, r.receipt_local_ts, r.release_local_ts, s.in_local_ts, s.out_local_ts, r.dwell_day_qty, r.stay_qty
                      FROM v_stay s JOIN v_receipt r ON r.vin = s.vin AND r.receipt_no = s.receipt_no WHERE s.vin = ? ORDER BY s.stay_no""", v):
            r = list(r); n = r.pop()
            again = len(rows) > 0 and rows[-1][0] == v and rows[-1][2] == r[2]
            rows.append(r[:7] + [None if again else r[7], ("Same receipt: back within 72 hours" if again else "Left and came back within this receipt" if n > 1 else "")])
            if again:
                rows[-1][3] = rows[-1][4] = None
    s.table(["VIN", "Model", "Receipt", "Receipt start", "Final release", "In", "Out", "Dwell days", "Note"], rows, [None, None, "0", STAMP, STAMP, STAMP, STAMP, DAYS, None])
    s.heading("Invoiced and current charge by month")
    rows = [list(r) for r in q("""SELECT vin, month_no, receipt_no, invoice_no, line_no, invoiced_amt, current_charge_amt, difference_amt, cause_list_text || COALESCE(' [' || record_text || ']', '')
                                  FROM v_charge_difference WHERE month_no BETWEEN ? AND ? ORDER BY month_no, receipt_no""", *rng) if r[0] in vins]
    rows.sort(key=lambda r: vins.index(r[0]))
    tot = ["Total", "", None, "", None] + [round(sum(r[i] for r in rows), 2) for i in (5, 6, 7)] + [""]
    s.table(["VIN", "Month", "Receipt", "Invoice", "Line", "Invoiced USD", "Current USD", "Difference USD", "Cause"], rows + [tot], [None, None, "0", None, "0", USD, USD, USD, None], 1, wrap=(8,))

    wb.properties.creator = ""; wb.properties.title = f"Norvane storage figures, {a.first} to {a.last}"
    wb.save(a.workbook)
    print("Written", a.workbook)


if __name__ == "__main__":
    main()
