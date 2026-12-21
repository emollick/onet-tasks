# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## code/README.md

[Open the file](output/code/README.md) · text, 4 KB

# Member risk score: field selection, January 2027

Chooses ten fields from the 73 in the matrix, fits the weights, tests them on the January 2025 file and builds the workbook.

## Run it

    pip install -r requirements.txt
    python run_analysis.py --inputs ../../inputs --work work
    python build_workbook.py --inputs ../../inputs --work work --out ../risk_score_fields_2027.xlsx

`--inputs` is the folder holding these four files, with their original names:
`member_year_matrix.csv`, `scoring_file_2025-01-06.csv`, `field_dictionary.xlsx`, `feed_rates_2027.xlsx`.

The first script takes 8 to 15 minutes on one processor. Most of that is the held-out tests. Random seeds are fixed, so the results repeat.
The `work` folder will hold member IDs and health data (`top200.csv`). Treat it like the source files.

The workbook holds formulas. Open and save it once in Excel or LibreOffice if another program needs to read the calculated values.

## Files

| File | What it does |
|---|---|
| `riskfields.py` | Limits and settings, file loading, feed costs, logistic fit, field search, held-out tests |
| `run_analysis.py` | The analysis, in numbered steps. Writes CSV tables and `results.json` to `work` |
| `reasons.py` | The written reason for each of the 73 fields. Figures are filled in from the results |
| `build_workbook.py` | Lays the results out in Excel |

## Method

1. **Who may compete.** A field is dropped before any modelling if the scoring table cannot hold it (text, dates, code labels), if it was written with hindsight, if its supplier contract has ended, or if it is late in January. "Late" means the January 2025 file differs from the settled 2024 rows for more than 1% of adults, or holds less than 95% of the settled total.
2. **Blanks are zero** in fitting as well as scoring, because the table reads them so.
3. **Search.** Logistic regression on feature years 2022 and 2023. Fields are added one at a time, then swapped singly and in pairs until the likelihood stops improving. Outcomes from 2025 are not used.
4. **Feeds.** The search is repeated for each affordable set of feeds. Sets are compared on events among the top 200, with people held out. The January 2025 results are reported beside these.
5. **Weights** are rounded to four decimals, as loaded. Standard errors are clustered by person.
6. **Test.** The weights score the January 2025 file as it was loaded. Ties are broken by member ID.

## To refit in a later year

A refit needs a January file kept exactly as it was loaded, and a matrix that holds the settled rows and the outcomes for that same year.

1. **Put the new files in the inputs folder.** Keep the column names. Name each matrix year in `feature_year` as now.
2. **Change the settings at the top of `riskfields.py`.** No year or file name is set anywhere else in the calculations.

   | Setting | Now | What it is |
   |---|---|---|
   | `SCORING_FILE` | `scoring_file_2025-01-06.csv` | The January file used for the test |
   | `SCORED_YEAR` | 2024 | The feature year that file describes |
   | `TRAIN_YEARS` | (2022, 2023) | Feature years used for the fit, oldest first, at least two. Never include `SCORED_YEAR`. The year before the last one must also be in the matrix |
   | `PILOT_YEAR` | 2022 | The year the pilot was built on. Leave it, and keep those rows in the matrix |
   | `RATES_FILE`, `RATES_SHEET`, `FORMS_COUNT` | 2027 rates, 2025 forms | The rate file, its sheet, and the row with the count of returned forms |
   | `MAX_FIELDS`, `BUDGET`, `N_CALLS` | 10, 25,000, 200 | The limits |

3. **Review the lists under the settings.** `HINDSIGHT` and `ENDED` name fields ruled out because of how they were recorded in this data. Change them if a feed or a record has changed.
4. **Run both scripts.** If the chosen feeds are no longer pharmacy and hospital messages, change `pool` in step 3 of `run_analysis.py`, and the `("RX+AD", SET)` and `["RX", "AD"]` lookups and the cost rows in `build_workbook.py`. If a new field is chosen, add its description to `MEANING` in `build_workbook.py`.
5. **Rewrite the words.** The titles, notes and reasons in `build_workbook.py` and `reasons.py` were written for this run. Search both files for `202` to find every date, and read each reason again against the new figures. Figures in braces fill themselves in.

Before relying on a new field, compare a January file with the settled rows for the same year, as step 1 of the method does.

## code/build\_workbook.py

[Open the file](output/code/build_workbook.py) · Python code, 28 KB

```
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

… (the rest is in the original file)
```

## code/reasons.py

[Open the file](output/code/reasons.py) · Python code, 12 KB

```
"""One plain reason per field. Numbers in braces are filled from field_checks.csv.

p1   p-value of the field tested alone        p11  p-value when added to the ten
sh   share of the settled 2024 total that was in the January 2025 file
ev   events found by the January 2025 list if this field were added as an eleventh
bl   share of rows blank
pr   p-value beside the ten, among people who returned the questionnaire
"""
REASONS = {
"age": "Older adults have more events, but the diagnoses and the number of medicines already carry that. Added to the ten, age gives nothing clear (p = {p11}).",
"sex_m": "Men and women have events at the same rate (p = {p1}).",
"relation": "Text (M, S, D). The scoring table takes numbers only.",
"coverage_tier": "Who else is on the card has no link with events (p = {p1}).",
"plan_option": "Text (A, B, R). The scoring table takes numbers only. The retiree plan was still tested, through field 13.",
"hire_date": "A date. The scoring table does not accept dates.",
"employer_no": "A number used as a name. Employer 1500 is not more of anything than employer 1100, so a weight on it would mean nothing, and the table cannot look codes up.",
"zip5": "A place, not a quantity. A weight would score people by how high their ZIP number is. The table cannot look codes up.",
"lodge_no": "Lodge numbers are labels. A weight would rank Lodge 1906 above Lodge 113 for no reason.",
"hours_worked_12m": "No link with events (p = {p1}). It is also blank for spouses and dependents ({bl} of rows), and the table would read that as zero hours.",
"hours_bank": "No link with events (p = {p1}). Blank for the same spouses and dependents as field 10.",
"months_elig_12m": "Length of cover in the year has no link with events (p = {p1}).",
"retiree": "Near miss. Retirees have more events, and it would pass as an eleventh field (p = {p11}). In the tenth place it fitted the history slightly less well than hypertension, so it lost the slot.",
"chronic_cond_count": "Built with hindsight. Each person has one undated count that is overwritten, so the 2022 row shows conditions added since. Adults who had an event in 2025 averaged {cc_jan} conditions in the January 2025 file and {cc_later} in the matrix. Adding it would have cut the January 2025 list from {ours} events to {ev}.",
"pcp_on_file": "Built with hindsight, like field 14. Of adults who had an event in 2025, {pcp_jan} had a physician on file that January and {pcp_later} do in the matrix. The name seems often to be added after the hospital visit, so it cannot be used to predict one.",
"lang_pref": "Text. The scoring table takes numbers only.",
"marital_status": "Text. The scoring table takes numbers only.",
"ed_visits_12m": "Arrives late. On January 6, 2025 only {sh} of the year's emergency visits were in claims. Field 54 counts visits from the hospitals' own messages, which are complete on December 31.",
"ed_visits_90d": "Arrives too late to use. Only {sh} of these visits were in claims on January 6, 2025. Field 54 replaces it.",
"ip_admits_12m": "Arrives late ({sh} of admissions were in claims on January 6, 2025), and it mixes planned with unplanned stays. Adding it lowered the January 2025 list from {ours} events to {ev}. Field 55 replaces it.",
"ip_days_90d": "Arrives too late to use. Hospital messages showed {stay_n} adults with a stay in the last 90 days of 2024. For {stay_missing} of them the January claims showed no days. The pilot called field 56 a copy of this one. They match only after the claims have settled, months later.",
"obs_stays_12m": "Rare, no clear link with events (p = {p1}), and only {sh} of stays were in claims by January 6, 2025.",
"pcp_visits_12m": "Arrives late ({sh} in by January 6, 2025). Adds nothing clear to the ten in any case (p = {p11}).",
"spec_visits_12m": "Arrives late ({sh} in by January 6, 2025). Its signal is already in the number of medicines (p = {p11} when added to the ten).",
"urgent_care_12m": "No link with events (p = {p1}), and late ({sh} in by January 6, 2025).",
"telehealth_12m": "No link with events (p = {p1}), and late ({sh} in by January 6, 2025).",
"imaging_12m": "A weak link alone (p = {p1}) that disappears beside the ten (p = {p11}). Also late ({sh} in by January 6, 2025).",
"pt_visits_12m": "Therapy visits have no link with events (p = {p1}), and arrive late ({sh} in by January 6, 2025).",
"allowed_12m": "Not settled in January. The figure later changed for {chg} of adults, and only {sh} of the dollars were in. It also treats a planned operation like an emergency.",
"allowed_90d": "Only {sh} of these dollars were in claims on January 6, 2025. Adds nothing to the ten even on settled figures (p = {p11}).",
"member_cost_share_12m": "The hardest one to drop. On settled claims it would take hypertension's place. In January it is short for the people who matter most: {cs_recent} of the final amount was in for adults with a recent hospital visit. With it in the ten, the January 2025 list finds {cs_swap} events, not {ours}.",
"dx_chf": "Heart failure about triples the odds of an event. Free. It looks back 24 months, so it is settled by January.",
"dx_cad": "Linked to events when tested alone, but these people are mostly caught by the number of medicines and the other diagnoses. Added to the ten, p = {p11}.",
"dx_copd": "A near tie with hypertension for the tenth place. When people were redrawn at random 100 times, COPD was picked {copd_n} times and hypertension {htn_n}, and with COPD in its place the January 2025 list also finds {copd_swap} events. Hypertension fitted the 2022 and 2023 records slightly better, so it took the slot. As an eleventh field COPD adds nothing firm (p = {p11}), because the inhaler fields already show whose breathing trouble is out of control.",
"dx_asthma": "Having asthma says little by itself. Whether it is under control says more, and fields 46 and 47 show that. Added to the ten, p = {p11}.",
"dx_dm": "Linked to events when tested alone, but insulin and the number of medicines already mark the diabetics at most risk. Added to the ten, p = {p11}.",
"dx_ckd": "Kidney disease multiplies the odds of an event by about 2.5. Free, and settled by January.",
"dx_htn": "Took the tenth place and is the weakest of the ten (p = {pin}). It was a near tie with COPD (field 34), and won by a slightly better fit to the 2022 and 2023 records. Free, settled by January, and it held up again on the 2025 outcomes.",
"dx_bh": "Depression, anxiety or bipolar disorder raises the odds by about 60%. It is common (about one adult in four), so it moves many people. Free.",
"dx_msk": "Back and joint trouble has a link alone, but none beside the ten (p = {p11}).",
"dx_cancer": "Linked to events when tested alone, but these people are already marked by their medicines and recent hospital stays. Added to the ten it gives nothing (p = {p11}).",
"rx_class_count": "The first field chosen. The number of different kinds of medicine is the best single sign of how much illness a person carries. Complete in January because pharmacies bill at the counter.",
"rx_fills_12m": "Nearly the same information as field 42 (correlation {r}). Beside it, nothing is added (p = {p11}).",
"rx_allowed_12m": "The price of the drugs says less than how many kinds there are. Added to the ten, p = {p11}.",
"rx_generic_pct": "Blank for adults with no fills ({bl} of rows), which the table would read as no generics at all. Adds nothing to the ten (p = {p11}).",
"saba_fills_12m": "Rescue inhalers. Many fills mean breathing trouble that is not under control. Works as a pair with field 47.",
"controller_fills_12m": "Controller inhalers, with a minus weight. The pilot rejected it because alone it shows nothing (p = {p1}). Beside rescue fills it matters: of adults with more than 3 rescue fills, {inh_few} had an event if they had 0 to 3 controller fills, and {inh_many} if they had more than 6.",
"steroid_bursts_12m": "No clear link with events (p = {p1}), and none once the inhaler fields are in (p = {p11}).",
"insulin": "About doubles the odds of an event. Says more than the diabetes diagnosis because it marks the harder cases.",
"opioid_days_12m": "No clear link with events (p = {p1}).",
"pdc_statin": "Blank for {bl} of rows, those with fewer than two statin fills. The table would read that as never taking a statin they were not prescribed, the worst possible result.",
"pdc_rasa": "Blank for {bl} of rows, those with fewer than two fills of these blood pressure drugs. The table reads blank as zero, so a person who does not need the drug looks like one who skips it.",
"pdc_diabetes": "Blank for {bl} of rows, those with fewer than two fills of these drugs. Read as zero, it would mark people without diabetes as skipping their diabetes medicine.",
"adt_ed_180d": "Emergency visits in the last six months, from the hospitals' own messages. The strongest paid field after field 42. The January 2025 file already held the full count, which claims took months to reach.",
"adt_disch_90d": "A hospital stay in the last 90 days has the largest weight of the ten. This feed shows it on December 31. In January claims, most of these stays are missing.",
"adt_los_90d": "Moves with field 55 (correlation {r}). Once we know there was a stay, its length adds nothing clear (p = {p11}).",
"hra_done": "Shows only that a form came back. Returners have events at about the same rate as others (p = {p1}). Its one use is to stop blanks misleading field 58, and the two would take two slots.",
"hra_q1": "The one question that earns attention: \"would you say your health is...\" Among people who answer, it predicts events even beside the ten (p {q1p}). But {bl} of rows are blank, and it needs field 57 beside it. In place of the two weakest of our ten, the pair finds {q1_swap} events in January 2025, not {ours}, and the feed breaks the $25,000 limit.",
"hra_q2": "Active days a week. Weak at best among people who answered (p = {pr} beside the ten). {bl} of rows are blank and would read as zero active days, which leaves no link at all (p = {p1}).",
"hra_q3": "Points the wrong way: people who said they smoke had fewer events. Using it would steer calls away from smokers. {bl} of rows are blank and would read as \"no\".",
"hra_q4": "Pain at work adds nothing, even among people who answered (p = {pr} beside the ten). {bl} of rows are blank.",
"hra_q5": "Skipping medicine because of cost has some signal among people who answered (p = {pr} beside the ten). But {bl} of rows are blank and would read as \"no\", and then the link is not firm (p = {p11}). Adding it leaves the January 2025 list at {ev} events.",
"hra_q6": "Living alone adds nothing clear, even among people who answered (p = {pr} beside the ten). {bl} of rows are blank and would read as \"no\".",
"hra_q7": "Has some signal (p = {p11} beside the ten), but {bl} of rows are blank, and adding it takes the January 2025 list only from {ours} events to {ev}. It asks for family medical history, which federal law restricts for health plans. See the covering note.",
"hra_q8": "Seeing a dentist adds nothing, even among people who answered (p = {pr} beside the ten). {bl} of rows are blank and would read as \"no\".",
"ce_income_band": "Estimated household income has no link with events (p = {p1}).",
"ce_owner": "Owning a home has no link with events (p = {p1}).",
"ce_vehicles": "Number of vehicles has no link with events (p = {p1}).",
"ce_life_stage": "The supplier's segment numbers are labels, so a weight would mean nothing.",
"ce_area_deprivation": "How deprived the neighborhood is has no link with events here (p = {p1}).",
"ce_recent_mover": "Moving house has no clear link with events (p = {p1}).",
"risk_score": "Built with hindsight. The matrix carries the run made the following June, five months into the year being predicted. In January we would hold the run from the June before. On 2023 rows that takes its c-statistic from {gr_hind} to {gr_jan}. Even so it would add a little, but the license ($6,368) would take the total to $30,953.",
"nurseline_calls_12m": "The contract ended June 30, 2024 and was not renewed. In January 2027 every value would be zero.",
}
```

## code/requirements.txt

[Open the file](output/code/requirements.txt) · text, 1 KB

```
numpy==2.5.3
pandas==3.0.5
scipy==1.18.1
statsmodels==0.15.0
scikit-learn==1.10.0
openpyxl==3.1.5
```

## code/riskfields.py

[Open the file](output/code/riskfields.py) · Python code, 9 KB

```
"""Shared pieces: file loading, field groups, feed costs, logistic fit, field search."""
from itertools import combinations
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
import statsmodels.api as sm
from sklearn.metrics import roc_auc_score

# ---- Change these for a later run -------------------------------------------
SCORING_FILE = "scoring_file_2025-01-06.csv"    # the January file the score is tested on
SCORED_YEAR = 2024       # feature year that file describes; its outcomes fall in the year after
TRAIN_YEARS = (2022, 2023)   # feature years used to choose fields and fit weights, oldest first
PILOT_YEAR = 2022        # feature year the pilot was built on
RATES_FILE, RATES_SHEET = "feed_rates_2027.xlsx", "2027 rates"
FORMS_COUNT = "Questionnaires returned, 2025"   # row of the billing sheet used for the questionnaire
# ------------------------------------------------------------------------------

N_CALLS = 200          # people Ann calls each January
MAX_FIELDS = 10        # limit of the scoring table
BUDGET = 25_000        # recurring dollars a year, 2027 rates
SAME_IN_JANUARY = 0.99 # a field must match its settled value for this share of adults ...
TOTAL_IN_JANUARY = 0.95 # ... and January must hold this share of the settled total
SEED = 20261030
OUTCOME = "acute_next_year"
PAID = ["RX", "AD", "HR", "CE", "GR"]   # feeds with a 2027 price

# Numbers that are only labels; a weight on them would mean nothing.
CODES = ["employer_no", "zip5", "lodge_no", "ce_life_stage"]
# Overwritten in place or run after the year being predicted has begun.
HINDSIGHT = ["chronic_cond_count", "pcp_on_file", "risk_score"]
# Supplier contract ended 30 June 2024.
ENDED = ["nurseline_calls_12m"]


def load(inputs):
    inputs = Path(inputs)
    matrix = pd.read_csv(inputs / "member_year_matrix.csv")
    january = pd.read_csv(inputs / SCORING_FILE)
    dictionary = pd.read_excel(inputs / "field_dictionary.xlsx", sheet_name="Fields")
    known = matrix[matrix.feature_year == SCORED_YEAR].set_index("member_id")[OUTCOME]
    january[OUTCOME] = january.member_id.map(known)   # blank = lost eligibility
    return matrix, january, dictionary


def zero_blanks(df):
    """The scoring table reads a blank as zero, so the fit must do the same."""
    out = df.copy()
    num = [c for c in out if pd.api.types.is_numeric_dtype(out[c]) and c != OUTCOME]
    out[num] = out[num].fillna(0)
    return out


def feed_costs(inputs):
    """Recurring and set-up dollars for each feed at 2027 rates."""
    wb = openpyxl.load_workbook(Path(inputs) / RATES_FILE, data_only=True)
    rates = {r[0].value: [c.value for c in r] for r in wb[RATES_SHEET].iter_rows(min_row=6)}
    counts = {r[0].value: r[1].value for r in wb["Counts for billing"].iter_rows(min_row=2)}
    lives = counts["Covered lives, all ages"]
    adults = counts["Adults aged 18 to 64"]
    forms = counts[FORMS_COUNT]
    units = {"RX": 12, "AD": lives * 12, "HR": forms, "CE": adults, "GR": lives * 12}
    return pd.DataFrame(
        {f: {"rate": rates[f][4], "units": u, "other": rates[f][5] or 0,
             "recurring": rates[f][4] * u + (rates[f][5] or 0), "setup": rates[f][6] or 0}
         for f, u in units.items()}).T


# ---------------------------------------------------------------- model fit
def _design(df, fields):
    return np.column_stack([np.ones(len(df)), df[fields].to_numpy(float)])


def irls(X, y, ridge=1e-6, iters=100):
    """Plain logistic regression by Newton steps, halving any step that fails to improve the fit.

    Columns are scaled inside for stability. The tiny ridge only guards singular trials.
    Column 0 must be the constant.
    """
    mu, sd = X.mean(0), X.std(0)
    sd = np.where(sd > 0, sd, 1.0)
    mu[0], sd[0] = 0.0, 1.0
    A = (X - mu) / sd

    def loglik(b):
        eta = A @ b
        return (y * eta - np.logaddexp(0, eta)).sum() - ridge * (b @ b) / 2

    b = np.zeros(X.shape[1])
    b[0] = np.log(y.mean() / (1 - y.mean()))
    ll = loglik(b)
    for _ in range(iters):
        p = 1 / (1 + np.exp(-np.clip(A @ b, -500, 500)))
        H = A.T @ (A * (p * (1 - p))[:, None]) + ridge * np.eye(len(b))
        step = np.linalg.solve(H, A.T @ (y - p) - ridge * b)
        size = 1.0
        while (new := loglik(b + size * step)) < ll and size > 1e-6:
            size /= 2
        gain = new - ll
        if gain <= 0:
            break
        b, ll = b + size * step, new
        if gain < 1e-9:
            break
    p = 1 / (1 + np.exp(-np.clip(A @ b, -500, 500)))
    coef = b / sd
    coef[0] = b[0] - (b[1:] * mu[1:] / sd[1:]).sum()
    return coef, ll, p


def fit(df, fields):
    """Final-quality fit: standard errors allow for one person appearing in several years."""
    X = sm.add_constant(df[fields].astype(float), has_constant="add")
    groups = df.member_id.astype("category").cat.codes.values
    return sm.Logit(df[OUTCOME].astype(float), X).fit(
        disp=0, maxiter=100, cov_type="cluster", cov_kwds={"groups": groups})


def linear(df, fields, coef):
    return coef[0] + df[fields].to_numpy(float) @ np.asarray(coef[1:])


def search(df, candidates, k=MAX_FIELDS):
    """Best k fields by likelihood.

    Adds one field at a time, then keeps swapping one or two fields for one or two
    others until nothing improves. The pair swaps matter: some fields only show their
    worth together (rescue and controller inhalers; 'form returned' and its answers).
    """
    y = df[OUTCOME].to_numpy(float)
    Z = df[candidates].to_numpy(float)
    sd = Z.std(0)
    usable = sd > 0
    Z = (Z - Z.mean(0)) / np.where(usable, sd, 1)
    one, m = np.ones((len(y), 1)), len(candidates)
    k = min(k, int(usable.sum()))

    def X(S):
        return np.hstack([one, Z[:, S]])

    def best_add(S, q):
        """Shortlist by score test, settle by exact likelihood."""
        A = X(S)
        _, _, p = irls(A, y)
        W = p * (1 - p)
        C = A.T @ (Z * W[:, None])
        V = Z.T @ (Z * W[:, None]) - C.T @ np.linalg.solve(A.T @ (A * W[:, None]) + 1e-6 * np.eye(A.shape[1]), C)
        U = Z.T @ (y - p)
        scale = W.sum()
        o = [j for j in range(m) if j not in S and usable[j] and V[j, j] > 1e-4 * scale]
        if len(o) < q:
            return -np.inf, S
        U, V = U[o], V[np.ix_(o, o)]
        dg = np.diag(V)
        if q == 1:
            picks = [[o[j]] for j in np.argsort(-U ** 2 / dg)[:3]]
        else:
            prod = dg[:, None] * dg[None]
            det = prod - V ** 2
            stat = (U[:, None] ** 2 * dg[None] + U[None] ** 2 * dg[:, None] - 2 * np.outer(U, U) * V)
            stat = np.triu(np.where(det > 1e-3 * prod, stat / np.maximum(det, 1e-12), 0), 1)
            flat = np.argsort(-stat, axis=None)[:3]
            picks = [[o[f // len(o)], o[f % len(o)]] for f in flat]
            picks = [t for t in picks if t[0] != t[1]] or [[o[0], o[1]]]
        return max((irls(X(S + t), y)[1], S + t) for t in picks)

    S, ll = [], -np.inf
    while len(S) < k:
        ll, S = best_add(S, 1)
    while True:
        top = (ll, S)
        for q in (1, 2):
            for drop in combinations(S, q):
                trial = best_add([j for j in S if j not in drop], q)
                if len(trial[1]) == k and trial[0] > top[0] + 1e-6:
                    top = trial
        if top[0] <= ll + 1e-6:
            return [candidates[j] for j in S], ll
        ll, S = top


# ---------------------------------------------------------------- performance
def top_calls(df, score, n=N_CALLS):
    """Highest scores first; ties broken by member_id so the list can be repeated."""
    t = df.assign(_s=np.round(np.asarray(score, float), 6))
    return t.sort_values(["_s", "member_id"], ascending=[False, True]).head(n)


def january_result(january, score):
    score = np.asarray(score, float)
    known = january[OUTCOME].notna().values
    top = top_calls(january, score)
    return {"c": roc_auc_score(january[OUTCOME][known], score[known]),
            "events": int(top[OUTCOME].sum()), "not_covered": int(top[OUTCOME].isna().sum())}


def cross_validate(df, candidates, repeats=5, folds=5, k=MAX_FIELDS):
    """Whole search repeated inside each fold; a person is never in both sides.

    Returns the c-statistic over all years, then the c-statistic and the events among
    the top 200 for each year in turn.
    """
    ids = df.member_id.unique()
    y = df[OUTCOME].to_numpy(float)
    years = [df.feature_year.values == v for v in sorted(df.feature_year.unique())]
    cs, cs_year, hits = [], [], []
    for r in range(repeats):
        rng = np.random.default_rng(SEED + r)
        fold = df.member_id.map(dict(zip(ids, rng.integers(0, folds, len(ids))))).values
        s = np.zeros(len(df))
        for f in range(folds):
            tr, te = df[fold != f], df[fold == f]
            S, _ = search(tr, candidates, k)
            b, _, _ = irls(_design(tr, S), tr[OUTCOME].to_numpy(float))
            s[fold == f] = linear(te, S, b)
        cs.append(roc_auc_score(y, s))
        cs_year.append([roc_auc_score(y[yr], s[yr]) for yr in years])
        hits.append([y[yr][np.argsort(-s[yr], kind="stable")[:N_CALLS]].sum() for yr in years])
    return np.mean(cs), np.mean(cs_year, axis=0), np.mean(hits, axis=0)
```

## code/run\_analysis.py

[Open the file](output/code/run_analysis.py) · Python code, 16 KB

```
"""Choose the fields, fit the weights, test on a January file as it was loaded.

    python run_analysis.py --inputs ../../inputs --work work

Writes CSV tables and results.json to the work folder. build_workbook.py reads them.
"""
import argparse
import json
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import chi2

import riskfields as rf
from riskfields import OUTCOME


def field_checks(matrix, january, dictionary):
    """One line per field: does January show the same value the history shows?"""
    m = matrix[matrix.feature_year == rf.SCORED_YEAR].set_index("member_id")
    j = january.set_index("member_id").loc[m.index]
    rows = []
    for _, d in dictionary.iterrows():
        f = d.Field
        same = ((m[f] == j[f]) | (m[f].isna() & j[f].isna())).mean()
        numeric = pd.api.types.is_numeric_dtype(m[f])
        share = j[f].sum() / m[f].sum() if numeric else np.nan   # January total / settled total
        if not numeric:
            rule = "not a number"
        elif f in rf.CODES:
            rule = "code label"
        elif f in rf.HINDSIGHT:
            rule = "hindsight"
        elif f in rf.ENDED:
            rule = "feed ended"
        elif same < rf.SAME_IN_JANUARY or share < rf.TOTAL_IN_JANUARY:
            rule = "late in January"
        else:
            rule = "candidate"
        rows.append({"no": d["No."], "field": f, "source": d.Source, "same_in_january": same, "january_share": share,
                     "jan_mean": j[f].mean() if numeric else np.nan,
                     "settled_mean": m[f].mean() if numeric else np.nan,
                     "blank": matrix[f].isna().mean(), "rule": rule})
    return pd.DataFrame(rows).set_index("field")


def honest_grouper(matrix, train):
    """Rows of the last fitting year with the grouper run that was really on file that January.

    For 2023 rows this is the June 2023 run, which the matrix carries on the 2022 rows.
    """
    last = rf.TRAIN_YEARS[-1]
    earlier_run = matrix[matrix.feature_year == last - 1].set_index("member_id").risk_score
    t = train[train.feature_year == last].copy()
    t["risk_score"] = t.member_id.map(earlier_run)
    return t[t.risk_score.notna()].reset_index(drop=True)


def main(inputs, work):
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    matrix, january, dictionary = rf.load(inputs)
    res = {}

    # 1. Which fields may compete ------------------------------------------------
    checks = field_checks(matrix, january, dictionary)
    cand = {s: checks.index[(checks.source == s) & (checks.rule == "candidate")].tolist()
            for s in checks.source.unique()}
    late = checks.index[(checks.rule == "late in January")].tolist()
    late12 = [f for f in late if f.endswith("_12m")]
    free = cand["FO"] + cand["MC"]
    costs = rf.feed_costs(inputs)

    # Fields and weights are settled on TRAIN_YEARS only. The January file and the
    # outcomes of the year it was loaded in are kept for the test.
    assert rf.SCORED_YEAR not in rf.TRAIN_YEARS, "the test year must stay out of the fit"
    train = rf.zero_blanks(matrix[matrix.feature_year.isin(rf.TRAIN_YEARS)]).reset_index(drop=True)
    jan = rf.zero_blanks(january)

    # 2. Which feeds ------------------------------------------------------------
    rows = []
    for n in range(len(rf.PAID) + 1):
        for combo in combinations(rf.PAID, n):
            rows.append({"feeds": "+".join(combo) or "none",
                         "cost": costs.loc[list(combo), "recurring"].sum() if combo else 0.0})
    combos = pd.DataFrame(rows)
    combos["affordable"] = combos.cost <= rf.BUDGET
    combos.to_csv(work / "feed_combinations.csv", index=False)

    tests = {"none": [], "RX": ["RX"], "AD": ["AD"], "RX+AD": ["RX", "AD"], "RX+HR": ["RX", "HR"],
             "RX+CE": ["RX", "CE"], "AD+CE": ["AD", "CE"], "HR+CE": ["HR", "CE"],
             "RX+AD+HR": ["RX", "AD", "HR"], "RX+AD+HR+CE": ["RX", "AD", "HR", "CE"]}
    rows = []
    for name, feeds in tests.items():
        for label, extra in (("settled fields only", []), ("late claims fields let in", late12)):
            pool = free + [f for s in feeds for f in cand[s]] + extra
            S, ll = rf.search(train, pool)
            b, _, _ = rf.irls(rf._design(train, S), train[OUTCOME].to_numpy(float))
            c, c_year, hits = rf.cross_validate(train, pool, repeats=3)
            rows.append({"feeds": name, "pool": label,
                         "cost": costs.loc[feeds, "recurring"].sum() if feeds else 0.0,
                         "cv_c": c, **{f"cv_c_{v}": x for v, x in zip(rf.TRAIN_YEARS, c_year)},
                         **{f"cv_events_{v}": x for v, x in zip(rf.TRAIN_YEARS, hits)},
                         "cv_events": hits.mean(),
                         **{"jan_" + k: v for k, v in rf.january_result(jan, rf.linear(jan, S, b)).items()},
                         "fields": ", ".join(S)})
            print(rows[-1], flush=True)
    feeds = pd.DataFrame(rows)
    feeds.to_csv(work / "feed_tests.csv", index=False)

    # Grouper, tested with the run that would really have been on file in January.
    g = honest_grouper(matrix, train)
    rows = []
    for name, f in {"AD+GR": ["AD"], "RX+GR": ["RX"], "RX+GR+CE": ["RX", "CE"], "HR+GR": ["HR"],
                    "RX+AD": ["RX", "AD"], "RX+AD+GR": ["RX", "AD"]}.items():
        pool = free + late12 + [x for s in f for x in cand[s]] + (["risk_score"] if "GR" in name else [])
        S, _ = rf.search(g, pool)
        b, _, _ = rf.irls(rf._design(g, S), g[OUTCOME].to_numpy(float))
        rows.append({"feeds": name, **rf.january_result(jan, rf.linear(jan, S, b)), "fields": ", ".join(S)})
        print(rows[-1], flush=True)
    pd.DataFrame(rows).to_csv(work / "grouper_tests.csv", index=False)

    # 3. The ten fields ---------------------------------------------------------
    pool = free + cand["RX"] + cand["AD"]
    ten, _ = rf.search(train, pool)
    ten = [f for f in checks.index if f in ten]          # dictionary order
    m = rf.fit(train, ten)
    quick, _, _ = rf.irls(rf._design(train, pool), train[OUTCOME].to_numpy(float))
    assert np.allclose(quick, rf.fit(train, pool).params, atol=1e-3), "the fast fit disagrees with statsmodels"
    confirm = rf.fit(jan[jan[OUTCOME].notna()], ten)     # separate fit on the test year
    weights = pd.DataFrame({"weight": m.params.round(4), "se": m.bse, "p": m.pvalues,
                            "weight_test_year": confirm.params, "p_test_year": confirm.pvalues})
    weights.index = ["constant"] + ten
    weights.to_csv(work / "weights.csv", index_label="field")
    w = weights.weight.values                            # four decimals, as loaded

    # 4. Test on the January file ------------------------------------------------------
    score = rf.linear(jan, ten, w)
    top = rf.top_calls(january.assign(score=score), score)
    top = top.assign(rank=range(1, len(top) + 1))
    top[["rank", "member_id", "score", *ten, OUTCOME]].to_csv(work / "top200.csv", index=False)
    known = january[OUTCOME].notna().values
    res["ours"] = rf.january_result(jan, score)
    res["pilot_live"] = rf.january_result(jan, january.pilot_score)
    rng = np.random.default_rng(rf.SEED)
    y = january[OUTCOME].fillna(0).to_numpy()
    b_hits, b_pilot, b_c = [], [], []
    for _ in range(2000):
        i = rng.integers(0, len(y), len(y))
        b_hits.append(y[i][np.argsort(-score[i], kind="stable")[:rf.N_CALLS]].sum())
        b_pilot.append(y[i][np.argsort(-january.pilot_score.values[i], kind="stable")[:rf.N_CALLS]].sum())
        k = i[known[i]]
        b_c.append(rf.roc_auc_score(y[k], score[k]))
    pct = lambda v: [float(x) for x in np.percentile(v, [2.5, 97.5])]
    res["ours"].update(events_range=pct(b_hits), c_range=pct(b_c))
    res["gain_over_pilot_range"] = pct(np.array(b_hits) - np.array(b_pilot))
    res["january"] = {"adults": len(january), "known": int(known.sum()), "events": int(y.sum())}
    jp = 1 / (1 + np.exp(-score))
    res["expected_events_top200"] = float(jp[january.member_id.isin(top.member_id).values].sum())
    new = known & ~january.member_id.isin(train.member_id).values
    res["new_people"] = {"n": int(new.sum()), "c": float(rf.roc_auc_score(y[new], score[new]))}

    # Same ten, weights refitted with the test year's rows added: does the list change much?
    allrows = rf.zero_blanks(matrix[matrix.feature_year.isin([*rf.TRAIN_YEARS, rf.SCORED_YEAR])])
    refit = rf.fit(allrows, ten)
    res["refit_overlap"] = len(set(top.member_id) & set(
        rf.top_calls(january, rf.linear(jan, ten, refit.params.values)).member_id))

    # Forward in time: choose and fit on all but the last fitting year, test on that last year.
    last = rf.TRAIN_YEARS[-1]
    a, z = train[train.feature_year < last], train[train.feature_year == last]
    S, _ = rf.search(a, pool)
    b, _, _ = rf.irls(rf._design(a, S), a[OUTCOME].to_numpy(float))
    sc = rf.linear(z, S, b)
    res["forward_test"] = {"c": float(rf.roc_auc_score(z[OUTCOME], sc)),
                           "events": int(rf.top_calls(z, sc)[OUTCOME].sum())}

    # How close was the last place? Put each runner-up where the weakest field is.
    weakest = m.pvalues[ten].idxmax()
    res["last_place"] = {"field": weakest}
    for alt in ("dx_copd", "retiree"):
        S = [f for f in ten if f != weakest] + [alt]
        b, ll_alt, _ = rf.irls(rf._design(train, S), train[OUTCOME].to_numpy(float))
        res["last_place"][alt] = {**rf.january_result(jan, rf.linear(jan, S, b)), "loglik_behind": float(m.llf - ll_alt)}

    # 5. The limits -------------------------------------------------------------
    def wide(fields):
        b, _, _ = rf.irls(rf._design(train, fields), train[OUTCOME].to_numpy(float))
        return rf.january_result(jan, rf.linear(jan, fields, b))
    all_settled = pool + cand["HR"] + cand["CE"]
    res["limits"] = {
        "ten_fields_our_feeds": res["ours"],
        "no_field_limit_our_feeds": {**wide(pool), "n": len(pool)},
        "no_field_limit_all_feeds": {**wide(all_settled), "n": len(all_settled)},
        "ten_plus_q1": wide(ten + ["hra_done", "hra_q1"]),
        "ten_plus_all_questions": wide(ten + cand["HR"])}
    from sklearn.ensemble import HistGradientBoostingClassifier as GB
    p = sum(GB(max_iter=120, learning_rate=.04, max_leaf_nodes=6, min_samples_leaf=40, l2_regularization=5,
               max_features=.3, random_state=s).fit(train[all_settled], train[OUTCOME]).predict_proba(
                   jan[all_settled])[:, 1] for s in range(5))
    res["limits"]["boosted_trees_all_feeds"] = rf.january_result(jan, p)

    # 6. Evidence per field: alone, and as an eleventh field --------------------
    g_rows = {}
    for f in checks.index:
        if checks.rule[f] in ("not a number", "code label"):
            continue
        data = g if f == "risk_score" else train
        one = rf.fit(data, [f])
        e = {"p_alone": one.pvalues.iloc[1], "sign_alone": np.sign(one.params.iloc[1])}
        if f in ten:
            e["p_in_ten"] = m.pvalues[f]
        else:
            eleven = rf.fit(data, ten + [f])
            e.update(p_eleventh=eleven.pvalues[f], weight_eleventh=eleven.params[f])
            b, _, _ = rf.irls(rf._design(data, ten + [f]), data[OUTCOME].to_numpy(float))
            e["jan_events_eleventh"] = rf.january_result(jan, rf.linear(jan, ten + [f], b))["events"]
        corr = train[ten].corrwith(train[f]).drop(f, errors="ignore")
        e.update(nearest=corr.abs().idxmax(), nearest_r=corr[corr.abs().idxmax()])
        g_rows[f] = e
    checks = checks.join(pd.DataFrame(g_rows).T)
    checks["kept"] = checks.index.isin(ten)
    rng = np.random.default_rng(rf.SEED)
    ids, groups = train.member_id.unique(), train.groupby("member_id").indices
    count = pd.Series(0, index=checks.index)
    B = 100
    for _ in range(B):                                   # resample people, repeat the search
        draw = rng.choice(ids, len(ids))
        S, _ = rf.search(train.iloc[np.concatenate([groups[i] for i in draw])], pool)
        count[S] += 1
    checks["picked_in_100"] = count.where(checks.index.isin(pool))
    checks.to_csv(work / "field_checks.csv")

    # 7. Questionnaire ----------------------------------------------------------
    back = train[train.hra_done == 1].reset_index(drop=True)
    r = back.groupby("hra_q1")[OUTCOME].agg(["size", "sum", "mean"])
    r_all = matrix[matrix.hra_done == 1].groupby("hra_q1")[OUTCOME].agg(["size", "sum", "mean"])
    base, plus = rf.irls(rf._design(back, ten), back[OUTCOME].to_numpy(float)), rf.irls(
        rf._design(back, ten + ["hra_q1"]), back[OUTCOME].to_numpy(float))
    item_p = {}
    for f in [x for x in cand["HR"] if x != "hra_done"]:   # people who answered only, so no blanks
        e = rf.fit(back, ten + [f])
        item_p[f] = [float(e.params[f]), float(e.pvalues[f])]
    res["questionnaire_items_returners"] = item_p
    res["questionnaire"] = {"returned_share": float(matrix.hra_done.mean()),
                            "rate_by_q1": r.reset_index().values.tolist(),
                            "rate_by_q1_all_years": r_all.reset_index().values.tolist(),
                            "q1_p_given_ten": float(chi2.sf(2 * (plus[1] - base[1]), 1)),
                            "returned_top200_jan": int(january.set_index("member_id").loc[top.member_id].hra_done.sum()),
                            "rate_returned": float(train[train.hra_done == 1][OUTCOME].mean()),
                            "rate_not": float(train[train.hra_done == 0][OUTCOME].mean())}

    # 8. Pilot: how 0.93 came about --------------------------------------------
    pf = ["chronic_cond_count", "pcp_on_file", "risk_score", "nurseline_calls_12m"]
    p22 = matrix[matrix.feature_year == rf.PILOT_YEAR]
    pm = rf.fit(p22, pf)
    res["pilot_rebuilt"] = {"c": float(rf.roc_auc_score(p22[OUTCOME], pm.fittedvalues)),
                            "events": int(rf.top_calls(p22, pm.fittedvalues)[OUTCOME].sum()),
                            "weights": pm.params.round(4).tolist()}
    settled = matrix[matrix.feature_year == rf.SCORED_YEAR].set_index("member_id")
    j = january.set_index("member_id").loc[settled.index]
    had = settled[OUTCOME] == 1
    stay = january.adt_disch_90d > 0             # everyone in the January file, as it stood that day
    res["recent_stays"] = {"people": int(stay.sum()),
                           "no_days_in_january_claims": int((stay & (january.ip_days_90d.fillna(0) == 0)).sum())}
    res["chronic_count"] = {"jan_event": j.chronic_cond_count[had].mean(), "later_event": settled.chronic_cond_count[had].mean(),
                            "jan_none": j.chronic_cond_count[~had].mean(), "later_none": settled.chronic_cond_count[~had].mean(),
                            "same_every_year": bool((matrix.groupby("member_id").chronic_cond_count.nunique() == 1).all())}
    res["grouper_check"] = {"c_run_in_outcome_year": float(rf.roc_auc_score(g[OUTCOME], train[train.feature_year == last].set_index("member_id").risk_score.loc[g.member_id])),
                           "c_run_on_file_in_january": float(rf.roc_auc_score(g[OUTCOME], g.risk_score)), "n": len(g)}
    heavy = train[train.saba_fills_12m > 3]
    few = heavy.controller_fills_12m <= 3
    many = heavy.controller_fills_12m > 6
    res["inhalers_over_3_rescue_fills"] = {
        "controller_0_to_3": [int(few.sum()), float(heavy[OUTCOME][few].mean())],
        "controller_over_6": [int(many.sum()), float(heavy[OUTCOME][many].mean())]}
    res["costs"] = costs.reset_index().to_dict("records")
    (work / "results.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--inputs", default="../../inputs")
    ap.add_argument("--work", default="work")
    main(**vars(ap.parse_args()))
```

## risk\_score\_fields\_2027.xlsx

[Open the file](output/risk_score_fields_2027.xlsx) · Excel workbook, 48 KB

**Sheet: 1 All 73 fields**

| Member risk score: the 73 fields, kept or dropped |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 10 kept, 63 dropped. Recurring cost of the feeds behind them: \$24,585 a year. The ten-field and \$25,000 limits are met. |   |   |   |   |   |   |   |
| The 0.93 c-statistic is not met. On the January 2025 file this score gives 0.83 and the pilot 0.73. In two earlier years this score gave 0.82 and 0.74. Sheet 5 shows why. |   |   |   |   |   |   |   |
| "Alone" tests the field by itself against events, feature years 2022 and 2023. "Beside the ten" adds it to the ten kept fields. A p-value below 0.05 is the usual mark of a real link. A dash means no test was possible or needed. |   |   |   |   |   |   |   |
| "In by January" compares the January 6, 2025 file with the same year after all claims had arrived: the share of the total already there. |   |   |   |   |   |   |   |
| Blanks are tested as zeros, because the scoring table reads them so. The p-values for fields 14 and 15 are flattered by hindsight. Field 72 was tested with the run that would really have been on file. |   |   |   |   |   |   |   |
| No. | Field | Feed | Decision | Reason | In by January | p-value alone | p-value beside the ten |
| 1 | age | Eligibility (Fund office) | Dropped | Older adults have more events, but the diagnoses and the number of medicines already carry that. Added to the ten, age gives nothing clear (p = 0.18). | 1 | &lt;0.001 | 0.18 |
| 2 | sex\_m | Eligibility (Fund office) | Dropped | Men and women have events at the same rate (p = 0.96). | 1 | 0.96 | 0.65 |
| 3 | relation | Eligibility (Fund office) | Dropped | Text (M, S, D). The scoring table takes numbers only. | - | - | - |
| 4 | coverage\_tier | Eligibility (Fund office) | Dropped | Who else is on the card has no link with events (p = 0.54). | 1 | 0.54 | 0.22 |
| 5 | plan\_option | Eligibility (Fund office) | Dropped | Text (A, B, R). The scoring table takes numbers only. The retiree plan was still tested, through field 13. | - | - | - |
| 6 | hire\_date | Eligibility (Fund office) | Dropped | A date. The scoring table does not accept dates. | - | - | - |
| 7 | employer\_no | Eligibility (Fund office) | Dropped | A number used as a name. Employer 1500 is not more of anything than employer 1100, so a weight on it would mean nothing, and the table cannot look codes up. | - | - | - |
| 8 | zip5 | Eligibility (Fund office) | Dropped | A place, not a quantity. A weight would score people by how high their ZIP number is. The table cannot look codes up. | - | - | - |
| 9 | lodge\_no | Eligibility (Fund office) | Dropped | Lodge numbers are labels. A weight would rank Lodge 1906 above Lodge 113 for no reason. | - | - | - |
| 10 | hours\_worked\_12m | Eligibility (Fund office) | Dropped | No link with events (p = 0.18). It is also blank for spouses and dependents (30% of rows), and the table would read that as zero hours. | 1 | 0.18 | 0.68 |
| 11 | hours\_bank | Eligibility (Fund office) | Dropped | No link with events (p = 0.66). Blank for the same spouses and dependents as field 10. | 1 | 0.66 | 0.96 |
| 12 | months\_elig\_12m | Eligibility (Fund office) | Dropped | Length of cover in the year has no link with events (p = 0.75). | 1 | 0.75 | 0.48 |
| 13 | retiree | Eligibility (Fund office) | Dropped | Near miss. Retirees have more events, and it would pass as an eleventh field (p = 0.037). In the tenth place it fitted the history slightly less well than hypertension, so it lost the slot. | 1 | &lt;0.001 | 0.037 |
| 14 | chronic\_cond\_count | Member master | Dropped | Built with hindsight. Each person has one undated count that is overwritten, so the 2022 row shows conditions added since. Adults who had an event in 2025 averaged 3.7 conditions in the January 2025 file and 5.2 in the matrix. Adding it would have cut the January 2025 list from 100 events to 84. | 0.8924 | &lt;0.001 | &lt;0.001 |
| 15 | pcp\_on\_file | Member master | Dropped | Built with hindsight, like field 14. Of adults who had an event in 2025, 63% had a physician on file that January and 79% do in the matrix. The name seems often to be added after the hospital visit, so it cannot be used to predict one. | 0.9748 | &lt;0.001 | &lt;0.001 |
| 16 | lang\_pref | Member master | Dropped | Text. The scoring table takes numbers only. | - | - | - |
| 17 | marital\_status | Member master | Dropped | Text. The scoring table takes numbers only. | - | - | - |
| 18 | ed\_visits\_12m | Medical claims | Dropped | Arrives late. On January 6, 2025 only 86% of the year's emergency visits were in claims. Field 54 counts visits from the hospitals' own messages, which are complete on December 31. | 0.8586 | &lt;0.001 | 0.008 |
| 19 | ed\_visits\_90d | Medical claims | Dropped | Arrives too late to use. Only 41% of these visits were in claims on January 6, 2025. Field 54 replaces it. | 0.4115 | &lt;0.001 | 0.81 |
| 20 | ip\_admits\_12m | Medical claims | Dropped | Arrives late (81% of admissions were in claims on January 6, 2025), and it mixes planned with unplanned stays. Adding it lowered the January 2025 list from 100 events to 96. Field 55 replaces it. | 0.8123 | &lt;0.001 | &lt;0.001 |
| 21 | ip\_days\_90d | Medical claims | Dropped | Arrives too late to use. Hospital messages showed 71 adults with a stay in the last 90 days of 2024. For 48 of them the January claims showed no days. The pilot called field 56 a copy of this one. They match only after the claims have settled, months later. | 0.3188 | &lt;0.001 | 0.29 |
| 22 | obs\_stays\_12m | Medical claims | Dropped | Rare, no clear link with events (p = 0.21), and only 83% of stays were in claims by January 6, 2025. | 0.8276 | 0.21 | 0.37 |
| 23 | pcp\_visits\_12m | Medical claims | Dropped | Arrives late (92% in by January 6, 2025). Adds nothing clear to the ten in any case (p = 0.18). | 0.9158 | &lt;0.001 | 0.18 |
| 24 | spec\_visits\_12m | Medical claims | Dropped | Arrives late (92% in by January 6, 2025). Its signal is already in the number of medicines (p = 0.68 when added to the ten). | 0.9166 | &lt;0.001 | 0.68 |
| 25 | urgent\_care\_12m | Medical claims | Dropped | No link with events (p = 0.30), and late (92% in by January 6, 2025). | 0.925 | 0.30 | 0.86 |
| 26 | telehealth\_12m | Medical claims | Dropped | No link with events (p = 0.22), and late (94% in by January 6, 2025). | 0.9373 | 0.22 | 0.29 |
| 27 | imaging\_12m | Medical claims | Dropped | A weak link alone (p = 0.008) that disappears beside the ten (p = 0.31). Also late (90% in by January 6, 2025). | 0.897 | 0.008 | 0.31 |
| 28 | pt\_visits\_12m | Medical claims | Dropped | Therapy visits have no link with events (p = 0.80), and arrive late (91% in by January 6, 2025). | 0.9108 | 0.80 | 0.56 |
| 29 | allowed\_12m | Medical claims | Dropped | Not settled in January. The figure later changed for 54% of adults, and only 86% of the dollars were in. It also treats a planned operation like an emergency. | 0.86 | &lt;0.001 | 0.010 |
| 30 | allowed\_90d | Medical claims | Dropped | Only 39% of these dollars were in claims on January 6, 2025. Adds nothing to the ten even on settled figures (p = 0.61). | 0.3949 | &lt;0.001 | 0.61 |
| 31 | member\_cost\_share\_12m | Medical claims | Dropped | The hardest one to drop. On settled claims it would take hypertension's place. In January it is short for the people who matter most: 76% of the final amount was in for adults with a recent hospital visit. With it in the ten, the January 2025 list finds 97 events, not 100. | 0.8952 | &lt;0.001 | &lt;0.001 |
| 32 | dx\_chf | Medical claims | Kept | Heart failure about triples the odds of an event. Free. It looks back 24 months, so it is settled by January. | 1 | &lt;0.001 | &lt;0.001 |
| 33 | dx\_cad | Medical claims | Dropped | Linked to events when tested alone, but these people are mostly caught by the number of medicines and the other diagnoses. Added to the ten, p = 0.091. | 0.983 | &lt;0.001 | 0.091 |
| 34 | dx\_copd | Medical claims | Dropped | A near tie with hypertension for the tenth place. When people were redrawn at random 100 times, COPD was picked 29 times and hypertension 29, and with COPD in its place the January 2025 list also finds 100 events. Hypertension fitted the 2022 and 2023 records slightly better, so it took the slot. … | 1 | &lt;0.001 | 0.079 |
| 35 | dx\_asthma | Medical claims | Dropped | Having asthma says little by itself. Whether it is under control says more, and fields 46 and 47 show that. Added to the ten, p = 0.61. | 0.9873 | 0.034 | 0.61 |
| 36 | dx\_dm | Medical claims | Dropped | Linked to events when tested alone, but insulin and the number of medicines already mark the diabetics at most risk. Added to the ten, p = 0.50. | 0.9926 | &lt;0.001 | 0.50 |
| 37 | dx\_ckd | Medical claims | Kept | Kidney disease multiplies the odds of an event by about 2.5. Free, and settled by January. | 0.9919 | &lt;0.001 | &lt;0.001 |
| 38 | dx\_htn | Medical claims | Kept | Took the tenth place and is the weakest of the ten (p = 0.012). It was a near tie with COPD (field 34), and won by a slightly better fit to the 2022 and 2023 records. Free, settled by January, and it held up again on the 2025 outcomes. | 0.9833 | &lt;0.001 | 0.012 |
| 39 | dx\_bh | Medical claims | Kept | Depression, anxiety or bipolar disorder raises the odds by about 60%. It is common (about one adult in four), so it moves many people. Free. | 0.9827 | &lt;0.001 | &lt;0.001 |
| 40 | dx\_msk | Medical claims | Dropped | Back and joint trouble has a link alone, but none beside the ten (p = 0.64). | 0.9864 | &lt;0.001 | 0.64 |
| 41 | dx\_cancer | Medical claims | Dropped | Linked to events when tested alone, but these people are already marked by their medicines and recent hospital stays. Added to the ten it gives nothing (p = 0.99). | 0.9942 | &lt;0.001 | 0.99 |
| 42 | rx\_class\_count | Pharmacy weekly file | Kept | The first field chosen. The number of different kinds of medicine is the best single sign of how much illness a person carries. Complete in January because pharmacies bill at the counter. | 1 | &lt;0.001 | &lt;0.001 |
| 43 | rx\_fills\_12m | Pharmacy weekly file | Dropped | Nearly the same information as field 42 (correlation 0.95). Beside it, nothing is added (p = 0.91). | 1 | &lt;0.001 | 0.91 |
| 44 | rx\_allowed\_12m | Pharmacy weekly file | Dropped | The price of the drugs says less than how many kinds there are. Added to the ten, p = 0.31. | 1 | &lt;0.001 | 0.31 |
| 45 | rx\_generic\_pct | Pharmacy weekly file | Dropped | Blank for adults with no fills (13% of rows), which the table would read as no generics at all. Adds nothing to the ten (p = 0.85). | 1 | &lt;0.001 | 0.85 |
| 46 | saba\_fills\_12m | Pharmacy weekly file | Kept | Rescue inhalers. Many fills mean breathing trouble that is not under control. Works as a pair with field 47. | 1 | &lt;0.001 | &lt;0.001 |
| 47 | controller\_fills\_12m | Pharmacy weekly file | Kept | Controller inhalers, with a minus weight. The pilot rejected it because alone it shows nothing (p = 0.52). Beside rescue fills it matters: of adults with more than 3 rescue fills, 24% had an event if they had 0 to 3 controller fills, and 6% if they had more than 6. | 1 | 0.52 | &lt;0.001 |
| 48 | steroid\_bursts\_12m | Pharmacy weekly file | Dropped | No clear link with events (p = 0.16), and none once the inhaler fields are in (p = 0.75). | 1 | 0.16 | 0.75 |
| 49 | insulin | Pharmacy weekly file | Kept | About doubles the odds of an event. Says more than the diabetes diagnosis because it marks the harder cases. | 1 | &lt;0.001 | &lt;0.001 |
| 50 | opioid\_days\_12m | Pharmacy weekly file | Dropped | No clear link with events (p = 0.14). | 1 | 0.14 | 0.69 |
| 51 | pdc\_statin | Pharmacy weekly file | Dropped | Blank for 82% of rows, those with fewer than two statin fills. The table would read that as never taking a statin they were not prescribed, the worst possible result. | 1 | &lt;0.001 | 0.25 |
| 52 | pdc\_rasa | Pharmacy weekly file | Dropped | Blank for 81% of rows, those with fewer than two fills of these blood pressure drugs. The table reads blank as zero, so a person who does not need the drug looks like one who skips it. | 1 | &lt;0.001 | 0.42 |
| 53 | pdc\_diabetes | Pharmacy weekly file | Dropped | Blank for 89% of rows, those with fewer than two fills of these drugs. Read as zero, it would mark people without diabetes as skipping their diabetes medicine. | 1 | &lt;0.001 | 0.31 |

… (20 more rows in the original file)

**Sheet: 2 Final fields**

| The final ten fields and the constant |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Score = constant + the sum of each weight times its field. Load the weights as shown, to four decimals. |   |   |   |   |   |   |   |   |   |
| Weights were fitted on feature years 2022 and 2023 (6,963 rows). Standard errors allow for the same person appearing in both years. |   |   |   |   |   |   |   |   |   |
| The last two columns refit the same ten on the January 2025 file and 2025 outcomes, which played no part in choosing fields or weights. |   |   |   |   |   |   |   |   |   |
| No. | Field | What it is | Feed | Weight | Standard error | p-value | Odds multiplied by, per unit | Weight on 2025 check | p-value on 2025 check |
| 32 | dx\_chf | Heart failure coded in the last 24 months | Medical claims | 1.0954 | 0.2171 | &lt;0.001 | 2.9904 | 0.6903 | 0.026 |
| 37 | dx\_ckd | Chronic kidney disease coded in the last 24 months | Medical claims | 0.9216 | 0.2093 | &lt;0.001 | 2.5133 | 0.8046 | 0.009 |
| 38 | dx\_htn | High blood pressure coded in the last 24 months | Medical claims | 0.2714 | 0.1083 | 0.012 | 1.3118 | 0.653 | &lt;0.001 |
| 39 | dx\_bh | Depression, anxiety or bipolar disorder coded in the last 24 months | Medical claims | 0.4716 | 0.1064 | &lt;0.001 | 1.6026 | 0.2804 | 0.067 |
| 42 | rx\_class\_count | Different kinds of medicine filled in the year | Pharmacy weekly file | 0.2705 | 0.0242 | &lt;0.001 | 1.3106 | 0.2588 | &lt;0.001 |
| 46 | saba\_fills\_12m | Rescue inhaler fills in the year | Pharmacy weekly file | 0.2557 | 0.032 | &lt;0.001 | 1.2914 | 0.3438 | &lt;0.001 |
| 47 | controller\_fills\_12m | Controller inhaler fills in the year | Pharmacy weekly file | -0.212 | 0.0335 | &lt;0.001 | 0.809 | -0.2698 | &lt;0.001 |
| 49 | insulin | Any insulin fill in the year | Pharmacy weekly file | 0.7174 | 0.1937 | &lt;0.001 | 2.0491 | 1.1848 | &lt;0.001 |
| 54 | adt\_ed\_180d | Emergency visits, July 5 to December 31, not admitted | Hospital messages | 1.0784 | 0.0836 | &lt;0.001 | 2.94 | 1.3234 | &lt;0.001 |
| 55 | adt\_disch\_90d | Hospital stays beginning October 3 to December 31 | Hospital messages | 2.127 | 0.2186 | &lt;0.001 | 8.3897 | 2.3232 | &lt;0.001 |
|   | constant | Added once to every score |   | -3.9508 | 0.1001 | &lt;0.001 |   | -4.2674 | &lt;0.001 |
| The minus weight on controller\_fills\_12m is right. For two people with the same number of rescue fills, the one filling more controller inhalers is safer. |   |   |   |   |   |   |   |   |   |
| The fields were picked by a search through many, so these p-values look a little better than they should. The 2025 check does not have that problem. All ten kept the same sign there. dx\_bh is the only one above 0.05 (p = 0.067). |   |   |   |   |   |   |   |   |   |
| dx\_htn showed no effect in feature year 2023 taken alone, and a clear one in 2022 and 2024. It is the least certain of the ten, and only just beat COPD to its place (sheet 1, field 34). |   |   |   |   |   |   |   |   |   |

**Sheet: 3 Yearly cost**

| Yearly cost by feed, 2027 rates |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue figures are copied from the Fund office rate sheet of October 2, 2026. Everything else is calculated. |   |   |   |   |   |   |   |
| Billing counts |   |   |   |   |   |   |   |
| Covered lives, all ages | 6243 |   |   |   |   |   |   |
| Adults aged 18 to 64 | 3948 |   |   |   |   |   |   |
| Questionnaires returned, 2025 | 1190 |   |   |   |   |   |   |
| Feed | Fields used | Rate | Units charged a year | Other yearly charges | Recurring cost | One-off set-up (reserves) | How it is charged |
| Medical claims | 4 | 0 | 0 | 0 | 0 | 0 | In the administration fee |
| Pharmacy weekly file | 4 | 850 | 12 | 0 | 10200 | 0 | Flat, per month. Charged from January 1, 2027 |
| Hospital messages, daily | 2 | 0.18 | 74916 | 900 | 14384.9 | 3500 | Per covered life per month, children included, plus connection maintenance. State grant ends December 31, 2026 |
| Total for the ten fields | 10 |   |   | 900 | 24584.9 | 3500 |   |
| Limit |   |   |   |   | 25000 |   |   |
| Left under the limit |   |   |   |   | 415.12 |   |   |
| Most covered lives that stay within the limit |   |   |   |   | 6435 |   |   |
| Feeds not used |   |   |   |   |   |   |   |
| Feed | Fields used | Rate | Units charged a year | Other yearly charges | Recurring cost | One-off set-up (reserves) | How it is charged |
| Health questionnaire | 0 | 6.1 | 1190 | 6600 | 13859 | 0 | Per returned form, \$5.00 gift card included, plus printing, mailing and web form |
| Consumer data | 0 | 1.45 | 3948 | 0 | 5724.6 | 250 | Per adult record |
| Risk grouper license | 0 | 0.085 | 74916 | 0 | 6367.86 | 0 | Per covered life per month, children included |
| Nurse advice line | 0 |   |   |   |   |   | Contract ended June 30, 2024. No rate quoted |

**Sheet: 4 January 2025 list**

| The 200 people this score would have picked on January 6, 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Contains members' health information. Keep it out of the trustees' packet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 100 had an event in 2025, 92 did not, and 8 were later found to have lost eligibility, so no outcome is on file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| An event is an unplanned admission, or two or more emergency visits. The files do not say which. Nobody on any list was called in 2025, so calls did not affect the results. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scores are calculated here from the weights on sheet 2. Chance is the model's own estimate of an event in 2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Weight | -3.9508 |   | 1.0954 | 0.9216 | 0.2714 | 0.4716 | 0.2705 | 0.2557 | -0.212 | 0.7174 | 1.0784 | 2.127 |
| Rank | Member ID | What happened in 2025 | Score | Chance of an event | dx\_chf | dx\_ckd | dx\_htn | dx\_bh | rx\_class\_count | saba\_fills\_12m | controller\_fills\_12m | insulin | adt\_ed\_180d | adt\_disch\_90d |
| 1 | M104766 | Had an event | 3.293 | 0.9642 | 0 | 1 | 1 | 1 | 10 | 0 | 0 | 1 | 2 | 0 |
| 2 | M133135 | Had an event | 3.2697 | 0.9634 | 1 | 1 | 0 | 0 | 4 | 11 | 4 | 0 | 2 | 0 |
| 3 | M139164 | Had an event | 3.1264 | 0.958 | 1 | 1 | 1 | 1 | 4 | 0 | 0 | 0 | 3 | 0 |
| 4 | M133428 | Had an event | 2.4957 | 0.9238 | 1 | 0 | 1 | 1 | 5 | 6 | 7 | 0 | 1 | 1 |
| 5 | M122804 | No event | 2.3942 | 0.9164 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 1 | 2 |
| 6 | M132768 | Had an event | 2.3848 | 0.9157 | 1 | 0 | 1 | 1 | 6 | 0 | 0 | 1 | 2 | 0 |
| 7 | M121239 | Had an event | 2.1994 | 0.9002 | 0 | 0 | 1 | 1 | 8 | 16 | 4 | 0 | 0 | 0 |
| 8 | M131844 | Had an event | 2.158 | 0.8964 | 0 | 0 | 1 | 1 | 4 | 0 | 0 | 0 | 2 | 1 |
| 9 | M138195 | Lost eligibility, no outcome on file | 1.6767 | 0.8425 | 1 | 0 | 1 | 0 | 3 | 6 | 1 | 0 | 0 | 1 |
| 10 | M126404 | Had an event | 1.5724 | 0.8281 | 1 | 0 | 0 | 1 | 4 | 0 | 0 | 1 | 2 | 0 |
| 11 | M102153 | No event | 1.5106 | 0.8192 | 1 | 1 | 1 | 1 | 6 | 0 | 0 | 0 | 1 | 0 |
| 12 | M133449 | Had an event | 1.4988 | 0.8174 | 1 | 0 | 1 | 0 | 5 | 3 | 6 | 0 | 3 | 0 |
| 13 | M118877 | Lost eligibility, no outcome on file | 1.4627 | 0.8119 | 1 | 0 | 1 | 0 | 3 | 0 | 0 | 0 | 3 | 0 |
| 14 | M110721 | Had an event | 1.4457 | 0.8093 | 0 | 0 | 1 | 0 | 3 | 0 | 0 | 0 | 4 | 0 |
| 15 | M138018 | Had an event | 1.438 | 0.8081 | 0 | 0 | 0 | 1 | 7 | 3 | 8 | 1 | 3 | 0 |
| 16 | M105039 | Had an event | 1.4114 | 0.804 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 1 |
| 17 | M110549 | Had an event | 1.4041 | 0.8028 | 1 | 0 | 1 | 1 | 13 | 0 | 0 | 0 | 0 | 0 |
| 18 | M107679 | Had an event | 1.3492 | 0.794 | 0 | 0 | 0 | 1 | 6 | 0 | 0 | 0 | 1 | 1 |
| 19 | M114803 | Had an event | 1.3492 | 0.794 | 0 | 0 | 0 | 1 | 6 | 0 | 0 | 0 | 1 | 1 |
| 20 | M132754 | No event | 1.276 | 0.7818 | 0 | 1 | 0 | 1 | 10 | 6 | 7 | 0 | 1 | 0 |
| 21 | M119440 | No event | 1.2729 | 0.7812 | 0 | 1 | 0 | 1 | 11 | 0 | 6 | 0 | 0 | 1 |
| 22 | M121813 | Had an event | 1.1847 | 0.7658 | 0 | 0 | 1 | 1 | 6 | 5 | 3 | 0 | 0 | 1 |
| 23 | M104269 | Had an event | 1.1526 | 0.76 | 0 | 0 | 1 | 0 | 10 | 0 | 0 | 0 | 0 | 1 |
| 24 | M105847 | Had an event | 1.149 | 0.7593 | 0 | 0 | 1 | 0 | 6 | 8 | 3 | 1 | 1 | 0 |
| 25 | M130479 | No event | 1.1336 | 0.7565 | 1 | 0 | 1 | 1 | 12 | 0 | 0 | 0 | 0 | 0 |
| 26 | M112119 | Had an event | 1.1326 | 0.7563 | 0 | 1 | 1 | 1 | 6 | 0 | 0 | 1 | 1 | 0 |
| 27 | M124339 | Had an event | 1.0976 | 0.7498 | 0 | 1 | 0 | 1 | 6 | 2 | 3 | 0 | 2 | 0 |
| 28 | M126192 | Had an event | 1.0963 | 0.7496 | 0 | 0 | 0 | 0 | 4 | 7 | 5 | 0 | 3 | 0 |
| 29 | M120119 | Had an event | 1.0832 | 0.7471 | 0 | 0 | 1 | 1 | 8 | 0 | 0 | 0 | 0 | 1 |
| 30 | M122868 | No event | 1.0541 | 0.7416 | 0 | 0 | 1 | 1 | 12 | 3 | 9 | 0 | 2 | 0 |
| 31 | M135249 | No event | 1.054 | 0.7415 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 1 | 1 | 1 |
| 32 | M118139 | Had an event | 1.0261 | 0.7362 | 0 | 0 | 1 | 1 | 13 | 0 | 0 | 1 | 0 | 0 |
| 33 | M137500 | Had an event | 0.8749 | 0.7058 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 2 | 1 |
| 34 | M135764 | Had an event | 0.8673 | 0.7042 | 0 | 0 | 1 | 0 | 8 | 9 | 3 | 1 | 0 | 0 |
| 35 | M113409 | No event | 0.8621 | 0.7031 | 0 | 1 | 1 | 1 | 5 | 0 | 0 | 1 | 1 | 0 |
| 36 | M105692 | Had an event | 0.8313 | 0.6966 | 0 | 0 | 1 | 1 | 10 | 1 | 0 | 0 | 1 | 0 |
| 37 | M100366 | Had an event | 0.8127 | 0.6927 | 0 | 0 | 1 | 1 | 7 | 0 | 0 | 0 | 0 | 1 |
| 38 | M110901 | Had an event | 0.8127 | 0.6927 | 0 | 0 | 1 | 1 | 7 | 0 | 0 | 0 | 0 | 1 |
| 39 | M131647 | Had an event | 0.8127 | 0.6927 | 0 | 0 | 1 | 1 | 7 | 0 | 0 | 0 | 0 | 1 |
| 40 | M133726 | No event | 0.8091 | 0.6919 | 0 | 0 | 1 | 1 | 3 | 0 | 0 | 0 | 1 | 1 |
| 41 | M101593 | Had an event | 0.8082 | 0.6917 | 0 | 0 | 0 | 1 | 4 | 0 | 0 | 0 | 1 | 1 |
| 42 | M111600 | Had an event | 0.7871 | 0.6872 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 1 | 0 | 1 |
| 43 | M133965 | No event | 0.769 | 0.6833 | 1 | 0 | 1 | 1 | 8 | 0 | 0 | 1 | 0 | 0 |
| 44 | M137529 | Had an event | 0.7556 | 0.6804 | 0 | 0 | 1 | 1 | 12 | 0 | 0 | 1 | 0 | 0 |
| 45 | M126061 | Had an event | 0.7391 | 0.6768 | 0 | 0 | 1 | 0 | 4 | 3 | 3 | 0 | 1 | 1 |
| 46 | M111817 | Had an event | 0.7304 | 0.6749 | 0 | 0 | 0 | 1 | 3 | 9 | 5 | 0 | 2 | 0 |
| 47 | M104105 | No event | 0.7146 | 0.6714 | 0 | 1 | 1 | 1 | 6 | 2 | 1 | 0 | 1 | 0 |
| 48 | M127639 | Had an event | 0.6519 | 0.6574 | 0 | 0 | 1 | 0 | 2 | 3 | 1 | 0 | 3 | 0 |
| 49 | M121959 | No event | 0.6205 | 0.6503 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 50 | M134099 | No event | 0.6157 | 0.6492 | 0 | 0 | 1 | 1 | 6 | 1 | 1 | 0 | 2 | 0 |
| 51 | M132602 | Had an event | 0.5792 | 0.6409 | 0 | 0 | 1 | 1 | 14 | 0 | 0 | 0 | 0 | 0 |
| 52 | M130558 | Had an event | 0.572 | 0.6392 | 0 | 0 | 1 | 1 | 6 | 0 | 0 | 0 | 2 | 0 |
| 53 | M104418 | Had an event | 0.5711 | 0.639 | 0 | 0 | 0 | 1 | 7 | 0 | 0 | 0 | 2 | 0 |

… (147 more rows in the original file)

**Sheet: 5 Checks**

| Checks behind the memo |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Fields and weights were settled on 2022 and 2023. Results below are for the January 2025 file as it was loaded, unless marked otherwise. |   |   |   |   |   |   |
| A. This score and the pilot |   |   |   |   |   |   |
| The file held 3,566 adults, of whom 273 went on to have an event. |   |   |   |   |   |   |
| Score and data | c-statistic | Events among the 200 | No longer covered |   |   |   |
| This score, January 2025 file | 0.8347 | 100 | 8 |   |   |   |
| Pilot score as loaded, January 2025 file | 0.7341 | 64 | 6 |   |   |   |
| Pilot rebuilt on the 2022 rows, as its report did | 0.9315 | 132 | - |   |   |   |
| Pilot as reported, 2022 rows | 0.93 | 129 | - |   |   |   |
| 200 adults picked at random, January 2025 file | 0.5 | 15 | - |   |   |   |
| B. How sure we are |   |   |   |   |   |   |
| January 2025 was the best of the three years for this score. In the two earlier years, tested on people held out of the fitting, fewer of the 200 had an event and the c-statistic was lower. Expect a later January to give roughly 0.74 to 0.83. |   |   |   |   |   |   |
| Check | c-statistic | Events among the 200 | Remark |   |   |   |
| Range from resampling the January 2025 file (95%) | 0.81 to 0.86 | 86 to 116 |   |   |   |   |
| Earlier years together: whole search repeated, people held out | 0.7787 | 89 | Average of the two years |   |   |   |
| Same test, 2022 alone | 0.8181 | 95 |   |   |   |   |
| Same test, 2023 alone | 0.7414 | 83 | The weaker year |   |   |   |
| Chosen and fitted on 2022 alone, tested on 2023 | 0.7407 | 82 |   |   |   |   |
| Adults in the January 2025 file but not in 2022 or 2023 (471) | 0.8602 | - | New people score as well |   |   |   |
| Weights refitted with the 2024 rows added | - | - | 192 of 200 names the same |   |   |   |
| C. Best ten fields for each set of feeds |   |   |   |   |   |   |
| "Late claims fields" are counts and dollars from medical claims that are incomplete in January. The history shows them complete, so the history flatters any set that leans on them. Hospital messages with the questionnaire (\$28,244) is over the limit. With late fields allowed, the questionnaire set … |   |   |   |   |   |   |
| Feeds | Yearly cost | Within \$25,000 | Events in 200, 2022-23 history (held out) | c-statistic, 2022-23 history (held out) | Events in 200, January 2025 | Ten fields picked |
| No paid feed | 0 | Yes | 63 | 0.6935 | 55 | dx\_bh, dx\_htn, dx\_chf, dx\_ckd, dx\_dm, dx\_cad, dx\_msk, dx\_copd, dx\_cancer, retiree |
| No paid feed, late claims fields allowed | 0 | Yes | 80.5 | 0.7392 | 69 | member\_cost\_share\_12m, ed\_visits\_12m, dx\_bh, dx\_htn, dx\_chf, dx\_ckd, dx\_dm, dx\_cad, dx\_msk, age |
| Pharmacy only | 10200 | Yes | 64.2 | 0.744 | 71 | rx\_class\_count, dx\_bh, dx\_chf, dx\_ckd, insulin, saba\_fills\_12m, controller\_fills\_12m, dx\_htn, dx\_copd, dx\_cad |
| Pharmacy only, late claims fields allowed | 10200 | Yes | 84.8 | 0.7767 | 85 | rx\_class\_count, member\_cost\_share\_12m, ed\_visits\_12m, dx\_bh, dx\_chf, dx\_ckd, controller\_fills\_12m, saba\_fills\_12m, insulin, dx\_htn |
| Hospital messages only | 14384.9 | Yes | 81.8 | 0.7384 | 87 | adt\_ed\_180d, adt\_disch\_90d, dx\_bh, dx\_htn, dx\_chf, dx\_ckd, dx\_dm, dx\_cad, dx\_msk, dx\_copd |
| Hospital messages only, late claims fields allowed | 14384.9 | Yes | 85.3 | 0.7387 | 85 | member\_cost\_share\_12m, adt\_ed\_180d, dx\_bh, dx\_htn, dx\_chf, dx\_ckd, dx\_dm, dx\_cad, dx\_msk, adt\_los\_90d |
| Pharmacy + hospital messages (chosen) | 24584.9 | Yes | 89 | 0.7787 | 100 | rx\_class\_count, adt\_ed\_180d, adt\_disch\_90d, dx\_bh, dx\_chf, dx\_ckd, saba\_fills\_12m, controller\_fills\_12m, insulin, dx\_htn |
| Pharmacy + hospital messages (chosen), late claims fields allowed | 24584.9 | Yes | 90.5 | 0.7806 | 97 | rx\_class\_count, adt\_ed\_180d, adt\_disch\_90d, member\_cost\_share\_12m, dx\_bh, dx\_chf, dx\_ckd, saba\_fills\_12m, controller\_fills\_12m, insulin |
| Pharmacy + questionnaire | 24059 | Yes | 65.2 | 0.7555 | 70 | rx\_class\_count, dx\_bh, dx\_chf, dx\_ckd, insulin, saba\_fills\_12m, controller\_fills\_12m, dx\_htn, hra\_done, hra\_q1 |
| Pharmacy + questionnaire, late claims fields allowed | 24059 | Yes | 84.2 | 0.7854 | 85 | rx\_class\_count, member\_cost\_share\_12m, ed\_visits\_12m, dx\_bh, dx\_chf, dx\_ckd, controller\_fills\_12m, saba\_fills\_12m, hra\_done, hra\_q1 |
| Pharmacy + consumer data | 15924.6 | Yes | 64.2 | 0.7442 | 71 | rx\_class\_count, dx\_bh, dx\_chf, dx\_ckd, insulin, saba\_fills\_12m, controller\_fills\_12m, dx\_htn, dx\_copd, dx\_cad |
| Pharmacy + consumer data, late claims fields allowed | 15924.6 | Yes | 84.8 | 0.7767 | 85 | rx\_class\_count, member\_cost\_share\_12m, ed\_visits\_12m, dx\_bh, dx\_chf, dx\_ckd, controller\_fills\_12m, saba\_fills\_12m, insulin, dx\_htn |
| Hospital messages + consumer data | 20109.5 | Yes | 81.8 | 0.7384 | 87 | adt\_ed\_180d, adt\_disch\_90d, dx\_bh, dx\_htn, dx\_chf, dx\_ckd, dx\_dm, dx\_cad, dx\_msk, dx\_copd |
| Hospital messages + consumer data, late claims fields allowed | 20109.5 | Yes | 85.3 | 0.7387 | 85 | member\_cost\_share\_12m, adt\_ed\_180d, dx\_bh, dx\_htn, dx\_chf, dx\_ckd, dx\_dm, dx\_cad, dx\_msk, adt\_los\_90d |
| Questionnaire + consumer data | 19583.6 | Yes | 63.2 | 0.7096 | 59 | dx\_bh, dx\_htn, dx\_chf, dx\_ckd, dx\_dm, dx\_cad, dx\_msk, hra\_q7, hra\_done, hra\_q1 |
| Questionnaire + consumer data, late claims fields allowed | 19583.6 | Yes | 81.7 | 0.7512 | 69 | member\_cost\_share\_12m, ed\_visits\_12m, dx\_bh, dx\_htn, dx\_chf, dx\_ckd, dx\_dm, dx\_cad, hra\_done, hra\_q1 |
| Pharmacy + hospital messages + questionnaire | 38443.9 | No | 87.7 | 0.7865 | 99 | rx\_class\_count, adt\_ed\_180d, adt\_disch\_90d, dx\_bh, dx\_chf, dx\_ckd, saba\_fills\_12m, controller\_fills\_12m, hra\_done, hra\_q1 |
| Pharmacy + hospital messages + questionnaire, late claims fields allowed | 38443.9 | No | 88.7 | 0.7848 | 96 | rx\_class\_count, adt\_ed\_180d, adt\_disch\_90d, member\_cost\_share\_12m, dx\_chf, dx\_ckd, saba\_fills\_12m, controller\_fills\_12m, hra\_done, hra\_q1 |
| All but the grouper | 44168.5 | No | 87.7 | 0.7865 | 99 | rx\_class\_count, adt\_ed\_180d, adt\_disch\_90d, dx\_bh, dx\_chf, dx\_ckd, saba\_fills\_12m, controller\_fills\_12m, hra\_done, hra\_q1 |
| All but the grouper, late claims fields allowed | 44168.5 | No | 88.7 | 0.7848 | 96 | rx\_class\_count, adt\_ed\_180d, adt\_disch\_90d, member\_cost\_share\_12m, dx\_chf, dx\_ckd, saba\_fills\_12m, controller\_fills\_12m, hra\_done, hra\_q1 |
| D. The risk grouper, using the run that would have been on file in January |   |   |   |   |   |   |
| Fitted on 2,925 rows of 2023 only, because the run from June 2022 is not in the files. Compare these with each other, not with table C. Late claims fields were allowed in all six. |   |   |   |   |   |   |
| Feeds | Yearly cost | Within \$25,000 | c-statistic, January 2025 | Events in 200, January 2025 |   |   |
| Hospital messages + grouper | 20752.7 | Yes | 0.7829 | 84 |   |   |
| Pharmacy + grouper | 16567.9 | Yes | 0.7827 | 85 |   |   |
| Pharmacy + grouper + consumer data | 22292.5 | Yes | 0.7827 | 85 |   |   |
| Questionnaire + grouper | 20226.9 | Yes | 0.7415 | 67 |   |   |
| Pharmacy + hospital messages | 24584.9 | Yes | 0.8162 | 92 |   |   |
| Pharmacy + hospital messages + grouper | 30952.7 | No | 0.8213 | 95 |   |   |
| E. What the limits cost us |   |   |   |   |   |   |
| Score | Yearly cost | Fields | c-statistic, January 2025 | Events in 200, January 2025 |   |   |
| Ten fields, \$25,000 (chosen) | 24584.9 | 10 | 0.8347 | 100 |   |   |
| Our two paid feeds, no limit on fields | 24584.9 | 32 | 0.8343 | 103 |   |   |
| Our ten plus the questionnaire's health question (two fields) | 38443.9 | 12 | 0.8412 | 102 |   |   |
| Our ten plus all nine questionnaire fields | 38443.9 | 19 | 0.8412 | 103 |   |   |
| Every usable field from every feed but the grouper | 44168.5 | 46 | 0.8408 | 101 |   |   |
| Same, with a machine-learning method the table cannot run | 44168.5 | 46 | 0.8297 | 95 |   |   |

… (41 more rows in the original file)

## risk\_score\_memo\_trustees.docx

[Open the file](output/risk_score_memo_trustees.docx) · Word document, 40 KB

**To:** Board of Trustees, Delaware River Riggers & Millwrights Health and Welfare Fund, through Denise Howard, Fund Administrator

**From:** Wei Tanaka, Tulip Street Analytics LLC

**Date:** October 30, 2026, for the meeting of November 10

**We recommend a score built on ten fields, with feeds costing \$24,585 a year.** Tested on the January 2025 file, 100 of the 200 people it picked went on to have an event that year. An event means an unplanned hospital admission, or two or more emergency visits.

**One of the Fund’s three requirements cannot be met.** The score uses ten fields and costs less than \$25,000, as asked. But its c-statistic was 0.83 on the January 2025 file, not the 0.93 the pilot reported. January 2025 was the best of the three years we tested. The other two gave 0.82 and 0.74, so expect roughly 0.74 to 0.83 in a later January. On the January 2025 file, the best we could reach by any method, with no limits, was 0.84. The pilot itself reached 0.73 there, and found 64 people to our 100.

**We ask the trustees to approve** the 2027 pharmacy file and hospital message contracts, and \$3,500 from reserves to set up the new hospital connection.

##### The ten fields and what they cost

| **Feed**          | **What the score looks at**                                                                                        | **Field names**                                               | **Cost in 2027** |
|-------------------|--------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|------------------|
| Medical claims    | Heart failure, kidney disease, high blood pressure, and depression, anxiety or bipolar disorder                    | dx_chf, dx_ckd, dx_htn, dx_bh                                 | \$0              |
| Pharmacy file     | Number of different kinds of medicine, rescue inhaler fills, controller inhaler fills (more is safer), any insulin | rx_class_count, saba_fills_12m, controller_fills_12m, insulin | \$10,200         |
| Hospital messages | Emergency visits in the last six months, hospital stays in the last 90 days                                        | adt_ed_180d, adt_disch_90d                                    | \$14,385         |
| **Total**         |                                                                                                                    |                                                               | **\$24,585**     |

Hospital messages are worth paying for because claims arrive late. On January 6, 2025, the hospitals’ messages showed 71 people with a stay in the last 90 days. For 48 of them, claims showed nothing yet.

Both paid feeds are free until December 31, 2026. The hospital charge follows the number of people covered. We are \$415 under the limit, and would pass it at 6,436 covered lives. The Fund now averages 6,243.

##### Who Ann’s 200 calls will reach

In the January 2025 test, 100 of the 200 had an event, 92 did not, and 8 turned out to have lost eligibility. Names drawn at random would have found about 15. In all, 273 adults had an event that year, so 200 calls would reach 37% of them.

Two earlier years, tested on people held out of the fitting, gave 95 and 83. We would plan on 80 to 115 in January 2027, or about half the calls. The score finds people at risk. It does not show that a call prevents the event, because nobody was called from the 2025 list.

##### Why 0.83 and not 0.93

The c-statistic says how often a score ranks a person who had an event above a person who did not. A coin toss scores 0.50, and a perfect score is 1.00.

The pilot was tested on records that had been updated after the events took place. A person goes into the hospital, new conditions are added to the record, and the pilot then “predicts” the hospital stay from those conditions. It is like grading a weather forecast written the day after. Three of its four fields had this fault: the count of chronic conditions, the physician on file, and the outside risk score. In January, when the list is printed, none of that later information exists yet.

We used only fields that read almost exactly the same in January as they do once all the claims are in. The result will still move from year to year, but in none of the three years we tested did it come near 0.93.

##### What we give up by stopping at ten fields and \$25,000

Very little. Going past the limits finds one to three more people in 200, a difference too small to tell from luck. Spending less finds fewer. The best cheaper score uses hospital messages alone. It costs \$14,385 and found 87 people, so the \$10,200 pharmacy file adds 13. In the two earlier years it added about 7 a year.

| **Score, tested on the January 2025 file**                     | **Fields** | **Yearly cost** | **Had an event, of 200 called** |
|----------------------------------------------------------------|------------|-----------------|---------------------------------|
| Pilot score                                                    | 4          | Cannot run\*    | 64                              |
| No paid feeds†                                                 | 10         | \$0             | 69                              |
| Pharmacy file only†                                            | 10         | \$10,200        | 85                              |
| Hospital messages only                                         | 10         | \$14,385        | 87                              |
| Pharmacy file and questionnaire†                               | 10         | \$24,059        | 85                              |
| **Recommended: pharmacy file and hospital messages**           | **10**     | **\$24,585**    | **100**                         |
| Same two feeds, every usable field                             | 32         | \$24,585        | 103                             |
| Recommended ten plus the questionnaire’s health question       | 12         | \$38,444        | 102                             |
| Every usable field, with questionnaire and consumer data added | 46         | \$44,168        | 101                             |

\* The nurse line, one of its four fields, ended in June 2024.

† Each cheaper score is shown at its best. These three use claims fields that arrive late, which we kept out of our own. Without those fields they find 55, 71 and 70.

##### Has the questionnaire earned its place?

**No, not in this score.** It would cost \$13,859 in 2027. With our two feeds that makes \$38,444, well over the limit. If it replaced the hospital messages, Ann’s list would find 85 people, not 100. That is the same 85 the pharmacy file finds without it.

One question does carry real information. It asks people to rate their own health. Over three years of forms, 9 of the 417 people who answered “excellent” had an event the next year (2%). Of those who answered “fair”, 64 of 399 did (16%), and of those who answered “poor”, 15 of 43 (35%). But seven in ten adults do not send the form back, and the scoring table reads a blank as zero. “Poor” is a strong sign, but only about 14 people a year give it. The question helps with too few people to change the list. The Fund may have other reasons to keep the form. This score is not one.

##### Dates that matter

The January 5, 2027 run reads 2026 records. The state grant covers the hospital messages for that year. The last December pharmacy file comes in January, so the new pharmacy contract must be in force on January 1. Hospital messages for the last days of December may also arrive in January. The Fund office should confirm that the grant covers their delivery. If it does not, the hospital contract must start on January 1 too. The cost above already covers twelve months. The January 2028 run also needs hospital messages from July 5, 2027 at the latest. Before Ann calls, the Fund office should check that each person on the list is still covered.
