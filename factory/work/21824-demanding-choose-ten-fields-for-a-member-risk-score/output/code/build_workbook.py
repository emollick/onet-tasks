"""Lay the results out as the Excel workbook.

    python build_workbook.py --inputs ../../inputs --work work --out ../risk_score_fields_2027.xlsx
"""
import argparse
import json
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.pagebreak import Break
from openpyxl.utils import get_column_letter as L

import riskfields as rf
from reasons import REASONS

NAVY, PALE, GREEN, GREY = "1F3A5F", "E8EEF5", "E3F1E3", "6B6B6B"
HEAD = dict(font=Font(name="Calibri", bold=True, color="FFFFFF", size=11), fill=PatternFill("solid", fgColor=NAVY),
            alignment=Alignment(wrap_text=True, vertical="center"))
LINE = Border(bottom=Side(style="thin", color="D0D0D0"))
INPUT = Font(name="Calibri", color="0000FF", size=11)
FEEDS = {"FO": "Eligibility (Fund office)", "MM": "Member master", "MC": "Medical claims", "RX": "Pharmacy weekly file",
         "AD": "Hospital messages", "HR": "Health questionnaire", "CE": "Consumer data", "GR": "Risk grouper",
         "NL": "Nurse advice line"}
MEANING = {
    "dx_chf": "Heart failure coded in the last 24 months", "dx_ckd": "Chronic kidney disease coded in the last 24 months",
    "dx_htn": "High blood pressure coded in the last 24 months",
    "dx_bh": "Depression, anxiety or bipolar disorder coded in the last 24 months",
    "rx_class_count": "Different kinds of medicine filled in the year", "saba_fills_12m": "Rescue inhaler fills in the year",
    "controller_fills_12m": "Controller inhaler fills in the year", "insulin": "Any insulin fill in the year",
    "adt_ed_180d": "Emergency visits, July 5 to December 31, not admitted",
    "adt_disch_90d": "Hospital stays beginning October 3 to December 31"}


def p_text(p):
    return "<0.001" if p < 0.001 else (f"{p:.3f}" if p < 0.1 else f"{p:.2f}")


def title(ws, text, notes):
    ws["A1"] = text
    ws["A1"].font = Font(name="Calibri", bold=True, size=15, color=NAVY)
    for i, n in enumerate(notes, 2):
        ws.cell(i, 1, n).font = Font(name="Calibri", size=11)
    return len(notes) + 3


def header(ws, r, names):
    for c, n in enumerate(names, 1):
        x = ws.cell(r, c, n)
        x.font, x.fill, x.alignment, = HEAD["font"], HEAD["fill"], HEAD["alignment"]


def finish(ws, widths, freeze=None, landscape=True, rows=None):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[L(i)].width = w
    ws.sheet_view.showGridLines = False
    if freeze:
        ws.freeze_panes = freeze
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.oddFooter.center.text = "&A, page &P of &N"
    if rows:
        ws.print_title_rows = rows


def main(inputs, work, out):
    work = Path(work)
    matrix, january, dictionary = rf.load(inputs)
    res = json.loads((work / "results.json").read_text())
    fc = pd.read_csv(work / "field_checks.csv").set_index("field")
    W = pd.read_csv(work / "weights.csv").set_index("field")
    top = pd.read_csv(work / "top200.csv")
    tests = pd.read_csv(work / "feed_tests.csv").set_index(["feeds", "pool"])
    grouper = pd.read_csv(work / "grouper_tests.csv").set_index("feeds")
    costs = pd.DataFrame(res["costs"]).set_index("index")
    ten = [f for f in W.index if f != "constant"]
    ours, pilot = res["ours"], res["pilot_live"]
    SET, LATE = "settled fields only", "late claims fields let in"
    chosen = tests.loc[("RX+AD", SET)]
    c_years = [chosen[f"cv_c_{v}"] for v in rf.TRAIN_YEARS]

    # numbers quoted inside the reasons
    m24 = matrix[matrix.feature_year == rf.SCORED_YEAR].set_index("member_id")   # settled rows
    j = january.set_index("member_id").loc[m24.index]
    had = m24[rf.OUTCOME] == 1
    recent = (m24.adt_ed_180d + m24.adt_disch_90d) > 0
    cc, inh = res["chronic_count"], res["inhalers_over_3_rescue_fills"]
    q1p = res["questionnaire"]["q1_p_given_ten"]
    quoted = dict(
        ours=ours["events"], cc_jan=f"{cc['jan_event']:.1f}", cc_later=f"{cc['later_event']:.1f}",
        pcp_jan=f"{j.pcp_on_file[had].mean():.0%}", pcp_later=f"{m24.pcp_on_file[had].mean():.0%}",
        stay_n=res["recent_stays"]["people"], stay_missing=res["recent_stays"]["no_days_in_january_claims"],
        chg=f"{1 - fc.same_in_january['allowed_12m']:.0%}",
        cs_recent=f"{j.member_cost_share_12m[recent].sum() / m24.member_cost_share_12m[recent].sum():.0%}",
        cs_swap=tests.loc[("RX+AD", LATE), "jan_events"], q1_swap=tests.loc[("RX+AD+HR", SET), "jan_events"],
        q1p="below 0.001" if q1p < .001 else f"= {q1p:.3f}",
        inh_few=f"{inh['controller_0_to_3'][1]:.0%}", inh_many=f"{inh['controller_over_6'][1]:.0%}",
        gr_hind=f"{res['grouper_check']['c_run_in_outcome_year']:.2f}",
        gr_jan=f"{res['grouper_check']['c_run_on_file_in_january']:.2f}",
        copd_swap=res["last_place"]["dx_copd"]["events"],
        copd_n=f"{fc.picked_in_100['dx_copd']:.0f}", htn_n=f"{fc.picked_in_100['dx_htn']:.0f}")

    items = res["questionnaire_items_returners"]

    def reason(f):
        r = fc.loc[f]
        num = lambda k, g: g(r[k]) if pd.notna(r[k]) else "n/a"
        return REASONS[f].format(p1=num("p_alone", p_text), p11=num("p_eleventh", p_text), pin=num("p_in_ten", p_text),
                                 sh=num("january_share", "{:.0%}".format), ev=num("jan_events_eleventh", "{:.0f}".format),
                                 pr=p_text(items[f][1]) if f in items else "n/a",
                                 bl=f"{r.blank:.0%}", r=num("nearest_r", "{:.2f}".format), **quoted)

    wb = Workbook()
    wb.properties.creator = "Tulip Street Analytics LLC"
    wb.properties.title = "Member risk score fields, 2027"

    # ---------------------------------------------------------------- sheet 1
    ws = wb.active
    ws.title = "1 All 73 fields"
    r0 = title(ws, "Member risk score: the 73 fields, kept or dropped", [
        f"{len(ten)} kept, {len(fc) - len(ten)} dropped. Recurring cost of the feeds behind them: "
        f"${costs.loc[['RX', 'AD'], 'recurring'].sum():,.0f} a year. The ten-field and $25,000 limits are met.",
        f"The 0.93 c-statistic is not met. On the January 2025 file this score gives {ours['c']:.2f} and the pilot {pilot['c']:.2f}. "
        f"In two earlier years this score gave {' and '.join(f'{c:.2f}' for c in c_years)}. Sheet 5 shows why.",
        "\"Alone\" tests the field by itself against events, feature years 2022 and 2023. \"Beside the ten\" adds it to the ten kept fields. "
        "A p-value below 0.05 is the usual mark of a real link. A dash means no test was possible or needed.",
        "\"In by January\" compares the January 6, 2025 file with the same year after all claims had arrived: the share of the total already there.",
        "Blanks are tested as zeros, because the scoring table reads them so. The p-values for fields 14 and 15 are flattered by hindsight. Field 72 was tested with the run that would really have been on file."])
    header(ws, r0, ["No.", "Field", "Feed", "Decision", "Reason", "In by January", "p-value alone", "p-value beside the ten"])
    for i, (_, d) in enumerate(dictionary.iterrows(), r0 + 1):
        f, kept = d.Field, d.Field in ten
        e = fc.loc[f]
        if f in ("chronic_cond_count", "pcp_on_file") or pd.notna(e.january_share) and e.rule not in ("code label", "hindsight"):
            share = e.january_share
        else:
            share = "-"
        p11 = e.p_in_ten if kept else e.p_eleventh
        vals = [d["No."], f, FEEDS[d.Source], "Kept" if kept else "Dropped", reason(f), share,
                p_text(e.p_alone) if pd.notna(e.p_alone) else "-", p_text(p11) if pd.notna(p11) else "-"]
        for c, v in enumerate(vals, 1):
            x = ws.cell(i, c, v)
            x.alignment = Alignment(wrap_text=True, vertical="top", horizontal="right" if c in (6, 7, 8) else "center" if c == 1 else "left")
            x.border = LINE
            x.font = Font(name="Calibri", size=11, bold=kept and c in (2, 4))
            if kept:
                x.fill = PatternFill("solid", fgColor=GREEN)
        ws.cell(i, 6).number_format = "0%"
        ws.row_dimensions[i].height = 15.5 * max(1, -(-len(vals[4]) // 96)) + 4
    ws.auto_filter.ref = f"A{r0}:H{r0 + len(fc)}"
    ws.row_dimensions[r0].height = 32
    finish(ws, [6, 25, 24, 11, 88, 11, 11, 13], f"C{r0 + 1}", rows=f"{r0}:{r0}")

    # ---------------------------------------------------------------- sheet 2
    ws = wb.create_sheet("2 Final fields")
    r0 = title(ws, "The final ten fields and the constant", [
        "Score = constant + the sum of each weight times its field. Load the weights as shown, to four decimals.",
        "Weights were fitted on feature years 2022 and 2023 (6,963 rows). Standard errors allow for the same person appearing in both years.",
        "The last two columns refit the same ten on the January 2025 file and 2025 outcomes, which played no part in choosing fields or weights."])
    header(ws, r0, ["No.", "Field", "What it is", "Feed", "Weight", "Standard error", "p-value", "Odds multiplied by, per unit",
                    "Weight on 2025 check", "p-value on 2025 check"])
    where = {}
    for i, f in enumerate(ten + ["constant"], r0 + 1):
        w = W.loc[f]
        where[f] = i
        vals = ["", "constant", "Added once to every score", ""] if f == "constant" else [
            int(fc.no[f]), f, MEANING[f], FEEDS[fc.source[f]]]
        vals += [w.weight, w.se, p_text(w.p), f"=EXP(E{i})" if f != "constant" else "", w.weight_test_year, p_text(w.p_test_year)]
        for c, v in enumerate(vals, 1):
            x = ws.cell(i, c, v)
            x.border, x.font = LINE, Font(name="Calibri", size=11, bold=c in (2, 5))
            x.alignment = Alignment(wrap_text=True, vertical="top", horizontal="right" if c > 4 else "center" if c == 1 else "left")
        for c, n in ((5, "0.0000"), (6, "0.0000"), (8, "0.00"), (9, "0.0000")):
            ws.cell(i, c).number_format = n
    r = r0 + len(ten) + 3
    for t in ["The minus weight on controller_fills_12m is right. For two people with the same number of rescue fills, the one filling more controller inhalers is safer.",
              "The fields were picked by a search through many, so these p-values look a little better than they should. The 2025 check does not have that problem. "
              f"All ten kept the same sign there. dx_bh is the only one above 0.05 (p = {p_text(W.p_test_year['dx_bh'])}).",
              "dx_htn showed no effect in feature year 2023 taken alone, and a clear one in 2022 and 2024. It is the least certain of the ten, and only just beat COPD to its place (sheet 1, field 34)."]:
        ws.cell(r, 1, t).font = Font(name="Calibri", size=11)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=10)
        ws.cell(r, 1).alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[r].height = 18 if len(t) < 170 else 32
        r += 1
    ws.row_dimensions[r0].height = 48
    finish(ws, [6, 24, 52, 25, 11, 11, 10, 14, 13, 13], f"C{r0 + 1}")

    # ---------------------------------------------------------------- sheet 3
    ws = wb.create_sheet("3 Yearly cost")
    r0 = title(ws, "Yearly cost by feed, 2027 rates", [
        "Blue figures are copied from the Fund office rate sheet of October 2, 2026. Everything else is calculated."])
    ws.cell(r0, 1, "Billing counts").font = Font(name="Calibri", bold=True)
    C = {}
    for k, (n, v) in enumerate([("Covered lives, all ages", int(costs.units["AD"] / 12)), ("Adults aged 18 to 64", int(costs.units["CE"])),
                                ("Questionnaires returned, 2025", int(costs.units["HR"]))], r0 + 1):
        ws.cell(k, 1, n)
        ws.cell(k, 2, v).font = INPUT
        ws.cell(k, 2).number_format = "#,##0"
        C[n[:3]] = f"$B${k}"
    r = r0 + 5
    header(ws, r, ["Feed", "Fields used", "Rate", "Units charged a year", "Other yearly charges", "Recurring cost", "One-off set-up (reserves)", "How it is charged"])
    ws.row_dimensions[r].height = 32
    used = {s: [f for f in ten if fc.source[f] == s] for s in FEEDS}

    def row(r, name, n, rate, units, other, setup, how, fill=False):
        for c, v in enumerate([name, n, rate, units, other, f"=C{r}*D{r}+E{r}", setup, how], 1):
            x = ws.cell(r, c, v)
            x.border = LINE
            x.alignment = Alignment(wrap_text=True, vertical="top", **({"indent": 1, "horizontal": "left"} if c == 8 else {}))
            if c in (3, 5, 7):
                x.font = INPUT
            x.number_format = {3: "$#,##0.000", 4: "#,##0", 5: "$#,##0.00", 6: "$#,##0.00", 7: "$#,##0"}.get(c, "General")
    a = r + 1
    row(a, "Medical claims", len(used["MC"]), 0, 0, 0, 0, "In the administration fee")
    row(a + 1, "Pharmacy weekly file", len(used["RX"]), costs.rate["RX"], 12, 0, 0, "Flat, per month. Charged from January 1, 2027")
    row(a + 2, "Hospital messages, daily", len(used["AD"]), costs.rate["AD"], f"={C['Cov']}*12", costs.other["AD"], costs.setup["AD"],
        "Per covered life per month, children included, plus connection maintenance. State grant ends December 31, 2026")
    t = a + 3
    for c, v in enumerate(["Total for the ten fields", f"=SUM(B{a}:B{a+2})", None, None, f"=SUM(E{a}:E{a+2})", f"=SUM(F{a}:F{a+2})", f"=SUM(G{a}:G{a+2})"], 1):
        x = ws.cell(t, c, v)
        x.font, x.fill = Font(name="Calibri", bold=True), PatternFill("solid", fgColor=PALE)
        x.number_format = {5: "$#,##0.00", 6: "$#,##0.00", 7: "$#,##0"}.get(c, "General")
    ws.cell(t + 1, 1, "Limit"); ws.cell(t + 1, 6, rf.BUDGET).font = INPUT
    ws.cell(t + 2, 1, "Left under the limit"); ws.cell(t + 2, 6, f"=F{t+1}-F{t}")
    ws.cell(t + 3, 1, "Most covered lives that stay within the limit"); ws.cell(t + 3, 6, f"=ROUNDDOWN({C['Cov']}+F{t+2}/(C{a+2}*12),0)")
    for k in (1, 2):
        ws.cell(t + k, 6).number_format = "$#,##0.00"
    ws.cell(t + 3, 6).number_format = "#,##0"
    ws.cell(t + 3, 1).alignment = Alignment(wrap_text=True)
    ws.row_dimensions[t + 3].height = 32
    r = t + 5
    ws.cell(r, 1, "Feeds not used").font = Font(name="Calibri", bold=True)
    header(ws, r + 1, ["Feed", "Fields used", "Rate", "Units charged a year", "Other yearly charges", "Recurring cost", "One-off set-up (reserves)", "How it is charged"])
    ws.row_dimensions[r + 1].height = 32
    row(r + 2, "Health questionnaire", 0, costs.rate["HR"], f"={C['Que']}", costs.other["HR"], 0, "Per returned form, $5.00 gift card included, plus printing, mailing and web form")
    row(r + 3, "Consumer data", 0, costs.rate["CE"], f"={C['Adu']}", 0, costs.setup["CE"], "Per adult record")
    row(r + 4, "Risk grouper license", 0, costs.rate["GR"], f"={C['Cov']}*12", 0, 0, "Per covered life per month, children included")
    ws.cell(r + 5, 1, "Nurse advice line"); ws.cell(r + 5, 2, 0); ws.cell(r + 5, 8, "Contract ended June 30, 2024. No rate quoted")
    ws.cell(r + 5, 8).alignment = Alignment(indent=1, horizontal="left")
    for k in range(a, a + 3):
        ws.row_dimensions[k].height = 48 if k == a + 2 else 18
    for k in range(r + 2, r + 5):
        ws.row_dimensions[k].height = 32
    for k in [*range(a, t + 1), *range(r + 2, r + 6)]:
        ws.cell(k, 2).alignment = Alignment(horizontal="center", vertical="top")
    finish(ws, [34, 12, 12, 15, 15, 16, 17, 54])

    # ---------------------------------------------------------------- sheet 4
    ws = wb.create_sheet("4 January 2025 list")
    ev, nc = ours["events"], ours["not_covered"]
    r0 = title(ws, "The 200 people this score would have picked on January 6, 2025", [
        "Contains members' health information. Keep it out of the trustees' packet.",
        f"{ev} had an event in 2025, {200 - ev - nc} did not, and {nc} were later found to have lost eligibility, so no outcome is on file.",
        "An event is an unplanned admission, or two or more emergency visits. The files do not say which. Nobody on any list was called in 2025, so calls did not affect the results.",
        "Scores are calculated here from the weights on sheet 2. Chance is the model's own estimate of an event in 2025."])
    wr = r0
    ws.cell(wr, 3, "Weight").font = Font(name="Calibri", bold=True, color=GREY)
    ws.cell(wr, 4, f"='2 Final fields'!$E${where['constant']}")
    for c, f in enumerate(ten, 6):
        ws.cell(wr, c, f"='2 Final fields'!$E${where[f]}")
    for c in range(4, 6 + len(ten)):
        ws.cell(wr, c).number_format, ws.cell(wr, c).font = "0.0000", Font(name="Calibri", color=GREY, italic=True)
    ws.cell(wr, 5, None)
    header(ws, wr + 1, ["Rank", "Member ID", "What happened in 2025", "Score", "Chance of an event", *ten])
    first, last = L(6), L(5 + len(ten))
    for i, (_, q) in enumerate(top.iterrows(), wr + 2):
        y = q[rf.OUTCOME]
        what = "Lost eligibility, no outcome on file" if pd.isna(y) else "Had an event" if y == 1 else "No event"
        vals = [int(q["rank"]), q.member_id, what, f"=$D${wr}+SUMPRODUCT(${first}${wr}:${last}${wr},{first}{i}:{last}{i})", f"=1/(1+EXP(-D{i}))",
                *[int(q[f]) for f in ten]]
        for c, v in enumerate(vals, 1):
            x = ws.cell(i, c, v)
            x.border = LINE
            x.font = Font(name="Calibri", size=11, bold=(c == 3 and y == 1))
            if c == 3 and y == 1:
                x.fill = PatternFill("solid", fgColor="F6DDD3")
            elif c == 3 and pd.isna(y):
                x.fill = PatternFill("solid", fgColor="EEEEEE")
            if c != 3 and c != 2:
                x.alignment = Alignment(horizontal="center")
        ws.cell(i, 4).number_format, ws.cell(i, 5).number_format = "0.0000", "0%"
    ws.auto_filter.ref = f"A{wr + 1}:{last}{wr + 1 + len(top)}"
    ws.row_dimensions[wr + 1].height = 48
    finish(ws, [7, 12, 35, 10, 12] + [15.5] * len(ten), f"D{wr + 2}", rows=f"{wr + 1}:{wr + 1}")

    # ---------------------------------------------------------------- sheet 5
    ws = wb.create_sheet("5 Checks")
    r = title(ws, "Checks behind the memo", [
        "Fields and weights were settled on 2022 and 2023. Results below are for the January 2025 file as it was loaded, unless marked otherwise."])

    def block(r, head, names, rows, fmts=None, note=None, new_page=False):
        if new_page:
            ws.row_breaks.append(Break(id=r - 1))
        ws.cell(r, 1, head).font = Font(name="Calibri", bold=True, size=12, color=NAVY)
        r += 1
        if note:
            ws.cell(r, 1, note).alignment = Alignment(wrap_text=True, vertical="top")
            ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
            ws.row_dimensions[r].height = 16 * max(1, -(-len(note) // 135)) + 2
            r += 1
        header(ws, r, names)
        ws.row_dimensions[r].height = 48
        for row_ in rows:
            r += 1
            for c, v in enumerate(row_, 1):
                x = ws.cell(r, c, v)
                x.border = LINE
                x.alignment = Alignment(wrap_text=True, vertical="top", indent=1 if c == 7 else 0, horizontal="left" if c == 1 or isinstance(v, str) and len(v) > 12 else "right")
                if fmts and c in fmts:
                    x.number_format = fmts[c]
            ws.row_dimensions[r].height = 15.5 * max(1, *[-(-len(v) // {0: 58, 1: 16, 2: 16, 3: 20, 4: 18, 5: 16, 6: 64}[c]) for c, v in enumerate(row_) if isinstance(v, str)]) + 2
        return r + 2

    gap = res["pilot_rebuilt"]
    g = res["grouper_check"]
    fw = res["forward_test"]
    r = block(r, "A. This score and the pilot", ["Score and data", "c-statistic", "Events among the 200", "No longer covered"], [
        ["This score, January 2025 file", ours["c"], ours["events"], ours["not_covered"]],
        ["Pilot score as loaded, January 2025 file", pilot["c"], pilot["events"], pilot["not_covered"]],
        ["Pilot rebuilt on the 2022 rows, as its report did", gap["c"], gap["events"], "-"],
        ["Pilot as reported, 2022 rows", 0.93, 129, "-"],
        ["200 adults picked at random, January 2025 file", 0.50, round(200 * res["january"]["events"] / res["january"]["adults"], 0), "-"]],
        {2: "0.00"}, f"The file held {res['january']['adults']:,} adults, of whom {res['january']['events']} went on to have an event.")
    r = block(r, "B. How sure we are", ["Check", "c-statistic", "Events among the 200", "Remark"], [
        ["Range from resampling the January 2025 file (95%)", f"{ours['c_range'][0]:.2f} to {ours['c_range'][1]:.2f}",
         f"{ours['events_range'][0]:.0f} to {ours['events_range'][1]:.0f}", ""],
        ["Earlier years together: whole search repeated, people held out", chosen.cv_c, chosen.cv_events, "Average of the two years"],
        *[[f"Same test, {v} alone", c, chosen[f"cv_events_{v}"], "The weaker year" if c == min(c_years) else ""] for v, c in zip(rf.TRAIN_YEARS, c_years)],
        ["Chosen and fitted on 2022 alone, tested on 2023", fw["c"], fw["events"], ""],
        [f"Adults in the January 2025 file but not in 2022 or 2023 ({res['new_people']['n']})", res["new_people"]["c"], "-", "New people score as well"],
        ["Weights refitted with the 2024 rows added", "-", "-", f"{res['refit_overlap']} of 200 names the same"]], {2: "0.00", 3: "0"},
        f"January 2025 was the best of the three years for this score. In the two earlier years, tested on people held out of the fitting, fewer of the 200 had an event and the c-statistic was lower. "
        f"Expect a later January to give roughly {min(c_years):.2f} to {ours['c']:.2f}.")
    names = {"none": "No paid feed", "RX": "Pharmacy only", "AD": "Hospital messages only", "RX+AD": "Pharmacy + hospital messages (chosen)",
             "RX+HR": "Pharmacy + questionnaire", "RX+CE": "Pharmacy + consumer data", "AD+CE": "Hospital messages + consumer data", "HR+CE": "Questionnaire + consumer data",
             "RX+AD+HR": "Pharmacy + hospital messages + questionnaire", "RX+AD+HR+CE": "All but the grouper"}
    rows = [[names[f] + (", late claims fields allowed" if pool == LATE else ""), t.cost, "Yes" if t.cost <= rf.BUDGET else "No",
             round(t.cv_events, 1), t.cv_c, t.jan_events, t.fields, t.jan_c] for (f, pool), t in tests.iterrows()]
    rows = [[*x[:6], x[6]] for x in rows]
    r = block(r, "C. Best ten fields for each set of feeds", ["Feeds", "Yearly cost", "Within $25,000", "Events in 200, 2022-23 history (held out)",
              "c-statistic, 2022-23 history (held out)", "Events in 200, January 2025", "Ten fields picked"], rows, new_page=True, fmts={2: "$#,##0", 4: "0.0", 5: "0.000"},
              note="\"Late claims fields\" are counts and dollars from medical claims that are incomplete in January. The history shows them complete, so the history flatters any set that leans on them. "
              "Hospital messages with the questionnaire ($28,244) is over the limit. "
              "With late fields allowed, the questionnaire set scores well on the history's c-statistic and then falls behind in January, when the claims are not in. "
              "The memo shows each cheaper set at the better of its two January 2025 results.")
    gn = {"AD+GR": "Hospital messages + grouper", "RX+GR": "Pharmacy + grouper", "RX+GR+CE": "Pharmacy + grouper + consumer data", "HR+GR": "Questionnaire + grouper",
          "RX+AD": "Pharmacy + hospital messages", "RX+AD+GR": "Pharmacy + hospital messages + grouper"}
    gc = {k: costs.loc[k.split("+"), "recurring"].sum() for k in gn}
    r = block(r, "D. The risk grouper, using the run that would have been on file in January", ["Feeds", "Yearly cost", "Within $25,000", "c-statistic, January 2025", "Events in 200, January 2025"], new_page=True, rows=
              [[gn[k], gc[k], "Yes" if gc[k] <= rf.BUDGET else "No", x.c, x.events] for k, x in grouper.iterrows()], fmts={2: "$#,##0", 4: "0.00"},
              note=f"Fitted on {g['n']:,} rows of 2023 only, because the run from June 2022 is not in the files. Compare these with each other, not with table C. Late claims fields were allowed in all six.")
    lim = res["limits"]
    feed_all = costs.loc[["RX", "AD", "HR", "CE"], "recurring"].sum()
    r = block(r, "E. What the limits cost us", ["Score", "Yearly cost", "Fields", "c-statistic, January 2025", "Events in 200, January 2025"], [
        ["Ten fields, $25,000 (chosen)", costs.loc[["RX", "AD"], "recurring"].sum(), 10, ours["c"], ours["events"]],
        ["Our two paid feeds, no limit on fields", costs.loc[["RX", "AD"], "recurring"].sum(), lim["no_field_limit_our_feeds"]["n"], lim["no_field_limit_our_feeds"]["c"], lim["no_field_limit_our_feeds"]["events"]],
        ["Our ten plus the questionnaire's health question (two fields)", costs.loc[["RX", "AD", "HR"], "recurring"].sum(), 12, lim["ten_plus_q1"]["c"], lim["ten_plus_q1"]["events"]],
        ["Our ten plus all nine questionnaire fields", costs.loc[["RX", "AD", "HR"], "recurring"].sum(), 19, lim["ten_plus_all_questions"]["c"], lim["ten_plus_all_questions"]["events"]],
        ["Every usable field from every feed but the grouper", feed_all, lim["no_field_limit_all_feeds"]["n"], lim["no_field_limit_all_feeds"]["c"], lim["no_field_limit_all_feeds"]["events"]],
        ["Same, with a machine-learning method the table cannot run", feed_all, lim["no_field_limit_all_feeds"]["n"], lim["boosted_trees_all_feeds"]["c"], lim["boosted_trees_all_feeds"]["events"]]],
        {2: "$#,##0", 4: "0.00"})
    r = block(r, "F. Why the pilot's 0.93 could not last", ["Evidence", "When the history was built", "In a January file"], [
        ["Average chronic conditions, adults who had an event in 2025", cc["later_event"], cc["jan_event"]],
        ["Average chronic conditions, adults who did not", cc["later_none"], cc["jan_none"]],
        ["Primary care physician on file, adults who had an event in 2025", quoted["pcp_later"], quoted["pcp_jan"]],
        ["c-statistic of the risk grouper alone, 2023 rows", g["c_run_in_outcome_year"], g["c_run_on_file_in_january"]]],
        {2: "0.00", 3: "0.00"}, "The condition count and the physician flag are single records overwritten in place. For every person in the matrix they are the same in every year.")
    q = res["questionnaire"]
    said = ["Excellent", "Very good", "Good", "Fair", "Poor"]
    r = block(r, "G. The questionnaire's health question", ["\"Would you say your health is...\"", "Had an event, 2022 and 2023 forms", "Share", "Had an event, all three years of forms", "Share"], new_page=True,
              rows=[[said[int(x[0]) - 1], f"{x[2]:.0f} of {x[1]:.0f}", x[3], f"{z[2]:.0f} of {z[1]:.0f}", z[3]] for x, z in zip(q["rate_by_q1"], q["rate_by_q1_all_years"])], fmts={3: "0.0%", 5: "0.0%"},
              note=f"Events are in the year after the form. The memo quotes all three years. Over those years {q['returned_share']:.0%} of adults returned a form. In 2022 and 2023, the event rate among returners was {q['rate_returned']:.1%}, among the rest {q['rate_not']:.1%}.")
    asked = {"hra_q1": "Health in general", "hra_q2": "Active days a week", "hra_q3": "Smokes", "hra_q4": "Pain at work", "hra_q5": "Skipped medicine for cost",
             "hra_q6": "Lives alone", "hra_q7": "Family history before 60", "hra_q8": "Saw a dentist"}
    r = block(r, "H. Each question beside our ten fields, people who answered only", ["Question", "Weight", "p-value"],
              [[asked[k], v[0], p_text(v[1])] for k, v in items.items()], {2: "0.00"},
              "This gives each question its best chance, because blanks are left out. The scoring table cannot leave blanks out.")
    pk = fc.picked_in_100.dropna().sort_values(ascending=False).head(12)
    r = block(r, "I. How steady the choice is", ["Field", "Times picked in 100 resamples", "Kept"],
              [[k, int(v), "Yes" if k in ten else "No"] for k, v in pk.items()],
              note="People were redrawn at random 100 times and the ten-field search repeated each time. The first eight are firm. Insulin is fairly firm. "
                   "The tenth place is close: hypertension and COPD came up equally often, and either gives 100 events in January 2025.")
    finish(ws, [52, 16, 16, 20, 18, 16, 62], landscape=True)
    wb.save(out)
    print("saved", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--inputs", default="../../inputs")
    ap.add_argument("--work", default="work")
    ap.add_argument("--out", default="../risk_score_fields_2027.xlsx")
    main(**vars(ap.parse_args()))
