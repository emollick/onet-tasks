# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## code/make\_workbook.py

[Open the file](output/code/make_workbook.py) · Python code, 29 KB

```
"""Builds the Excel workbook and figures from the results of tp_loads.py."""
import os
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import Workbook, load_workbook
from openpyxl.drawing.image import Image
from openpyxl.styles import Alignment, Border, Font as _Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L

def Font(**k):
    return _Font(**{"name": "Calibri", "size": 11, **k})


NAVY, GREY, PALE = "1F3A5F", "6B7280", "EAF0F7"
HEAD = PatternFill("solid", fgColor=NAVY); KEY = PatternFill("solid", fgColor="FFF4D6"); SUB = PatternFill("solid", fgColor=PALE)
THIN = Side(style="thin", color="C9D1DB"); BOX = Border(top=THIN, bottom=THIN, left=THIN, right=THIN)
NUM, PC = "#,##0", '+0.0;-0.0;0.0'


def sheet(wb, title, heading, note, widths):
    ws = wb.create_sheet(title); ws.sheet_view.showGridLines = False
    ws["A1"] = heading; ws["A1"].font = Font(bold=True, size=14, color=NAVY)
    ws["A2"] = note; ws["A2"].alignment = Alignment(wrap_text=True, vertical="top"); ws["A2"].font = Font(color="374151")
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=len(widths))
    tot = sum(widths); ws.row_dimensions[2].height = 15.5 * max(1, int(np.ceil(len(note) / (tot * 1.0)))) + 4
    for i, w in enumerate(widths):
        ws.column_dimensions[L(i + 1)].width = w
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws


def header(ws, r, vals, c=1):
    for i, v in enumerate(vals):
        if v is None:
            continue
        x = ws.cell(r, c + i, v); x.font = Font(bold=True, color="FFFFFF"); x.fill = HEAD; x.border = BOX
        x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 0 and c == 1 else "center")


def row(ws, r, vals, fmts=None, c=1, bold=False, fill=None):
    for i, v in enumerate(vals):
        x = ws.cell(r, c + i, v); x.border = BOX
        if fmts and i < len(fmts) and fmts[i]:
            x.number_format = fmts[i]
        x.alignment = Alignment(vertical="center", wrap_text=isinstance(v, str) and not str(v).startswith("="),
                                horizontal="right" if not isinstance(v, str) or v.startswith("=") else ("left" if i == 0 or c > 1 or len(v) > 26 else "center"))
        x.font = Font(bold=bold)
        if fill:
            x.fill = fill


def figures(res, splits, outdir):
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    f = {}
    # 1 change by station, before and after the two adjustments
    fig, ax = plt.subplots(figsize=(7.6, 3.9))
    keys = [("NP", "Nonpoint total"), ("NP CS-1", "Camp Shoals Creek\nnonpoint (CS-1)"), ("PR-1", "Pea Ridge Branch\n(PR-1)"), ("CS-4", "CS-4 background\n(no projects)")]
    raw = next(s for s in res["scenarios"] if s["name"].startswith("No adjustment")); rci = res["side"]["raw"]
    for i, (k, n) in enumerate(keys):
        v = raw[k][2]; a, b = rci[k]; ax.errorbar(i - .13, v, yerr=[[v - a], [b - v]], fmt="s", color="#B45309", capsize=4, label="As recorded" if i == 0 else None)
        p = res["period"][k]; v = p["change"]; a, b = p["change_ci"]; ax.errorbar(i + .13, v, yerr=[[v - a], [b - v]], fmt="o", color="#" + NAVY, capsize=4, label="Adjusted for laboratory and sampler" if i == 0 else None)
    ax.axhline(0, color="k", lw=.8); ax.axhline(-20, color="#B91C1C", ls="--", lw=1); ax.text(3.45, -19.3, "20 percent goal", color="#B91C1C", ha="right", va="bottom", fontsize=9)
    ax.set_xticks(range(4), [n for _, n in keys]); ax.set_ylabel("Change in TP load, percent\n(95 percent interval)"); ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(.5, 1.0), ncol=2)
    f["change"] = os.path.join(outdir, "fig_change.png"); fig.tight_layout(); fig.savefig(f["change"], dpi=170); plt.close(fig)
    # 2 lab shortfall
    fig, ax = plt.subplots(figsize=(7.6, 3.9)); sp = splits
    ax.axhline(0, color="k", lw=.8)
    ax.semilogx(sp.tss, 100 * (1 - sp.bran / sp.cswa), "o", ms=4, color="#9CA3AF", label="Split pairs")
    x = np.geomspace(4, 1200, 80); b = res["lab_fit"]; ax.plot(x, 100 * (1 - np.exp(-np.clip(b[0] * np.log(x) + b[1], 0, None))), color="#" + NAVY, lw=2, label="Factor used, fitted to the splits")
    for st, c, m in (("CS-4", "#B45309", "D"), ("PR-1", "#047857", "s")):
        q = [z for z in res["lims_check"] if z["station"] == st and "same lab" not in z["tss_range"]]
        ax.errorbar([z["tss_median"] for z in q], [z["lims_gap"] for z in q], yerr=[[z["lims_gap"] - z["lo"] for z in q], [z["hi"] - z["lims_gap"] for z in q]], fmt=m, ms=5, capsize=3, color=c, label=f"Station record at {st}, before vs after July 2019")
    ax.set_xlabel("TSS, mg/L"); ax.set_ylabel("Brannon TP below\nAuthority lab TP, percent"); ax.legend(frameon=False, fontsize=8.5, loc="upper left", bbox_to_anchor=(0, .97)); ax.set_ylim(-20, 46); ax.set_xticks([3, 10, 30, 100, 300, 1000], ["3", "10", "30", "100", "300", "1,000"])
    f["lab"] = os.path.join(outdir, "fig_lab.png"); fig.tight_layout(); fig.savefig(f["lab"], dpi=170); plt.close(fig)
    # 3 annual loads
    fig, ax = plt.subplots(figsize=(7.6, 3.9)); y = res["settings"]["years"]; A = res["annual"]; N = [z["lb"] / 1e3 for z in A["NP"]]; O = [z["lb"] / 1e3 for z in A["Outfall"]]
    ax.bar(np.array(y) - .2, N, .4, color="#" + NAVY, label="Nonpoint to lake", yerr=[[(z["lb"] - z["lo"]) / 1e3 for z in A["NP"]], [(z["hi"] - z["lb"]) / 1e3 for z in A["NP"]]], capsize=3, ecolor="#6B7280")
    ax.bar(np.array(y) + .2, O, .4, color="#F59E0B", label="Outfall 001"); ax.set_xticks(y); ax.set_ylabel("TP load, thousand lb per water year"); ax.set_xlabel("Water year")
    f2 = ax.twinx(); q = [res["flow_mean"]["CS-1"][i] + res["flow_mean"]["PR-1"][i] for i in range(len(y))]; f2.plot(y, q, "o-", color="#0EA5E9", ms=3, lw=1.2, label="Mean flow, CS-1 plus PR-1 (right axis)"); f2.set_ylim(0, 320); f2.set_ylabel("cfs"); f2.spines["right"].set_visible(True)
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = f2.get_legend_handles_labels(); ax.legend(h1 + h2, l1 + l2, frameon=False, fontsize=8.5, loc="upper right"); ax.set_ylim(0, 95)
    f["annual"] = os.path.join(outdir, "fig_annual.png"); fig.tight_layout(); fig.savefig(f["annual"], dpi=170); plt.close(fig)
    return f


def build(res, inputs, outdir, name="TP_loads_WY2014-2025.xlsx"):
    from tp_loads import SPLIT_FILE, YEARS, SLOPE_GROUPS
    sp = pd.read_excel(os.path.join(inputs, SPLIT_FILE), header=3); sp.columns = ["id", "station", "t", "type", "tss", "cswa", "qc", "bran", "qb", "rpd"]
    use = sp[sp.qc.isna() & sp.qb.isna()]
    fig = figures(res, use, outdir); wb = Workbook(); wb.remove(wb.active)
    n, P, A = len(YEARS), res["period"], res["annual"]; B, S = res["settings"]["base"], res["settings"]["assess"]
    bt, at = f"WY{B[0]}-{B[1]}", f"WY{S[0]}-{S[1]}"
    r20 = P["NP"]; met = r20["change"] <= -20
    sg = lambda v: f"{round(v, 1):+.1f}" if round(v, 1) else "0.0"
    ci_t = lambda c: f"{sg(c[0])} to {sg(c[1])}"
    # ------------------------------------------------ Summary
    ws = sheet(wb, "Summary", "Total phosphorus loads to Lake Corley, water years %d to %d" % (YEARS[0], YEARS[-1]),
               f"Nonpoint goal (20 percent cut, {bt} to {at}, same flows): {'met' if met else 'NOT met'}. Estimated change {r20['change']:+.1f} percent, 95 percent confidence interval {ci_t(r20['change_ci'])} percent. Negative numbers are reductions.", [44, 18, 18, 16, 24])
    ws.cell(2, 1).font = Font(bold=True, size=12); ws.row_dimensions[2].height = 36
    header(ws, 4, ["Average annual TP load, same flows", f"Baseline {bt} (lb/yr)", f"Assessment {at} (lb/yr)", "Change (percent)", "95 percent confidence interval"])
    lab = [("Outfall 001", "Outfall"), ("Nonpoint, Camp Shoals Creek (CS-1)", "NP CS-1"), ("Nonpoint, Pea Ridge Branch (PR-1)", "PR-1"), ("Nonpoint, total", "NP"), ("All sources to lake", "All"), ("Background check: CS-4 (inside the CS-1 figure)", "CS-4")]
    for i, (t, k) in enumerate(lab):
        g = 5 + i; row(ws, g, [t, f"='Goal comparison'!B{g}", f"='Goal comparison'!E{g}", f"='Goal comparison'!H{g}", ci_t(P[k]["change_ci"])], [None, NUM, NUM, PC], bold=k == "NP", fill=KEY if k == "NP" else None)
    txt = ["What each sheet holds",
           "Annual loads: loads with 95 percent intervals for every water year, station, the outfall and nonpoint. Actual flows.",
           "Goal comparison: baseline against assessment under the same flows, set up as Plan section 3.3 requires. Also the plain averages, for reference.",
           "34 percent explained: the same comparison with and without the laboratory and sampler adjustments, and a test of the method on artificial data.",
           "Other choices: the answer under other reasonable methods.",
           "Laboratory: split samples, the factor fitted to them, and an independent check from the station record.",
           "Flow gaps / Filled hours: every outage, how it was filled and the flows used.",
           "Projects: modeled credits set beside the monitored change.",
           "Model / Samples: regression coefficients and sample counts.   Charts: three figures.   Method and choices: method steps and judgment calls."]
    for i, t in enumerate(txt):
        c = ws.cell(13 + i, 1, t); ws.merge_cells(start_row=13 + i, start_column=1, end_row=13 + i, end_column=5); c.alignment = Alignment(wrap_text=True, vertical="top"); ws.row_dimensions[13 + i].height = 31 if len(t) > 112 else 16
        if i == 0: c.font = Font(bold=True, color=NAVY)
    # ------------------------------------------------ Annual loads
    ws = sheet(wb, "Annual loads", "Annual total phosphorus load, pounds per water year",
               "Actual flows of each year, gaps filled, TP on the EPA 365.4 basis. Nonpoint = CS-1 + PR-1 - Outfall 001 (formula). Wet years carry more phosphorus, so these loads do not by themselves show progress. CS-4 lies inside the CS-1 basin: do not add it.",
               [22, 11, 10, 10, 11, 10, 10, 11, 10, 10, 11, 10, 10, 13, 10, 10, 13, 13])
    cols = [("CS-4 (background)", "CS-4"), ("CS-1", "CS-1"), ("PR-1", "PR-1"), ("Outfall 001", "Outfall"), ("Nonpoint to lake", "NP")]
    header(ws, 4, ["Water year"]); ws.merge_cells("A4:A5")
    for j, (t, k) in enumerate(cols):
        c = 2 + 3 * j; header(ws, 4, [t, None, None], c); ws.merge_cells(start_row=4, start_column=c, end_row=4, end_column=c + 2); header(ws, 5, ["Load", "95% low", "95% high"], c)
        ws.cell(4, c).alignment = Alignment(horizontal="center")
    header(ws, 4, ["Mean flow, cfs", None], 17); ws.merge_cells("Q4:R4"); header(ws, 5, ["CS-1", "PR-1"], 17)
    for i, y in enumerate(YEARS):
        r = 6 + i; v = [y]
        for t, k in cols:
            z = A[k][i]; v += [f"=E{r}+H{r}-K{r}" if k == "NP" else round(z["lb"], 1), round(z["lo"], 1), round(z["hi"], 1)]
        v += [res["flow_mean"]["CS-1"][i], res["flow_mean"]["PR-1"][i]]
        row(ws, r, v, ["0"] + [NUM] * 15 + ["0.0"] * 2)
        for c in (2, 5, 8, 11, 14): ws.cell(r, c).font = Font(bold=True)
    for m, (t, lo, hi) in enumerate(((f"Average {bt}", B[0], B[1]), (f"Average {at}", S[0], S[1]))):
        r = 6 + n + m; a, b = 6 + lo - YEARS[0], 6 + hi - YEARS[0]; v = [t]
        for j, (_, k) in enumerate(cols):
            c = L(2 + 3 * j); q = res["simple_avg"][k][m]["ci"]; v += [f"=AVERAGE({c}{a}:{c}{b})", q[0], q[1]]
        v += [f"=AVERAGE(Q{a}:Q{b})", f"=AVERAGE(R{a}:R{b})"]; row(ws, r, v, [None] + [NUM] * 15 + ["0.0"] * 2, bold=True, fill=SUB); ws.row_dimensions[r].height = 30
    ws.freeze_panes = "B6"
    # ------------------------------------------------ Goal comparison
    ws = sheet(wb, "Goal comparison", f"Baseline ({bt}) against assessment ({at}), same flows",
               f"Average annual load each period's phosphorus conditions would give over one set of flows: every hour of WY{YEARS[0]} to WY{YEARS[-1]}. Outfall 001 does not depend on creek flow, so its rows are the measured averages. Changes are formulas; intervals come from {res['settings']['boot']:,} bootstrap runs.",
               [44, 13, 11, 11, 13, 11, 11, 12, 11, 11])
    header(ws, 4, ["Source", "Baseline lb/yr", "95% low", "95% high", "Assessment lb/yr", "95% low", "95% high", "Change, percent", "95% low", "95% high"]); ws.row_dimensions[4].height = 32
    for i, (t, k) in enumerate(lab):
        r = 5 + i; p = P[k]; v = [t, p["base"], *p["base_ci"], p["assess"], *p["assess_ci"], f"=100*(E{r}/B{r}-1)", *p["change_ci"]]
        if k == "NP": v[1], v[4] = "=B6+B7", "=E6+E7"
        if k == "All": v[1], v[4] = "=B5+B8", "=E5+E8"
        row(ws, r, v, [None] + [NUM] * 6 + [PC] * 3, bold=k == "NP", fill=KEY if k == "NP" else None)
    ws["A13"] = "Test against the goal (Plan 3.3 d)"; ws["A13"].font = Font(bold=True, color=NAVY)
    row(ws, 14, ["Nonpoint load allowed if the goal were met, lb/yr (80 percent of baseline)", "=0.8*B8"], [None, NUM])
    row(ws, 15, ["Estimated assessment load above that level, lb/yr", "=E8-B14"], [None, NUM])
    row(ws, 16, ["Bootstrap runs with a cut of 20 percent or more, percent of runs", 100 * res["share_20"]], [None, "0.0"])
    row(ws, 17, ["Goal met?", '=IF(AND(H8<=-20),"Yes","No")'])
    ws["A19"] = "For reference: plain averages of the annual loads (not the Plan's test)"; ws["A19"].font = Font(bold=True, color=NAVY)
    header(ws, 20, ["Nonpoint to lake", "Baseline lb/yr", None, None, "Assessment lb/yr", None, None, "Change, percent"])
    ra, rb = 6 + n, 7 + n
    row(ws, 21, ["Nonpoint, plain average", f"='Annual loads'!N{ra}", None, None, f"='Annual loads'!N{rb}", None, None, "=100*(E21/B21-1)"], [None, NUM, None, None, NUM, None, None, PC])
    row(ws, 22, ["Mean flow, CS-1 plus PR-1, cfs", f"='Annual loads'!Q{ra}+'Annual loads'!R{ra}", None, None, f"='Annual loads'!Q{rb}+'Annual loads'!R{rb}", None, None, "=100*(E22/B22-1)"], [None, "0.0", None, None, "0.0", None, None, PC])
    c = ws["A23"]; c.value = "The assessment years were drier. Most of the drop in the plain averages is less water, which is why the Plan calls for the same flows."; ws.merge_cells("A23:J23"); c.alignment = Alignment(wrap_text=True); c.font = Font(italic=True)
    for r in (14, 15, 16): ws.row_dimensions[r].height = 30
    # ------------------------------------------------ 34 percent
    ws = sheet(wb, "34 percent explained", "Where a figure near 34 percent comes from",
               "Percent change in load, baseline to assessment, same flows. Two monitoring changes fall between the periods: storm samplers moved from early-storm to whole-storm collection (October 2018) and river TP moved to a laboratory whose digestion recovers less sediment-bound phosphorus (July 2019). Both lower the recorded numbers with no change in the creek. The first four rows fit each period's flow slope separately.",
               [52, 16, 16, 16, 18])
    header(ws, 4, ["Treatment of the record", "Nonpoint, CS-1", "Nonpoint, PR-1", "Nonpoint, total", "CS-4 background (no projects)"]); ws.row_dimensions[4].height = 32
    br = [s for s in res["scenarios"] if s["group"] == "bridge"]
    for i, s in enumerate(br): row(ws, 5 + i, [s["name"], s["NP CS-1"][2], s["PR-1"][2], s["NP"][2], s["CS-4"][2]], [None] + [PC] * 4, bold=i == len(br) - 1, fill=KEY if i == len(br) - 1 else None)
    r = 5 + len(br); q = res["side"]
    row(ws, r + 1, ["95 percent interval, no adjustment"] + [ci_t(q["raw"][k]) for k in ("NP CS-1", "PR-1", "NP", "CS-4")])
    row(ws, r + 2, ["95 percent interval, both adjusted, separate slopes"] + [ci_t(q["separate_slopes"][k]) for k in ("NP CS-1", "PR-1", "NP", "CS-4")])
    row(ws, r + 3, ["95 percent interval, reported result"] + [ci_t(P[k]["change_ci"]) for k in ("NP CS-1", "PR-1", "NP", "CS-4")], bold=True)
    c = ws.cell(r + 4, 1, f"One slope or three? After both adjustments the data do not call for separate slopes (likelihood ratio {q['slope_test']['lr']:.1f} on {q['slope_test']['df']} df, p = {q['slope_test']['p']:.2f}; AIC favors one by {q['slope_test']['aic_gain_of_one']:.1f})."); ws.merge_cells(start_row=r + 4, start_column=1, end_row=r + 4, end_column=5); c.alignment = Alignment(wrap_text=True); ws.row_dimensions[r + 4].height = 31
    r += 6; ws.cell(r, 1, "Test on artificial data").font = Font(bold=True, color=NAVY)
    c = ws.cell(r + 1, 1, f"Artificial TP was built at the real sampling times with a known change in the creek, including the laboratory shortfall, and analyzed both ways ({res['recovery'][0]['n']} runs each)."); ws.merge_cells(start_row=r + 1, start_column=1, end_row=r + 1, end_column=5); c.alignment = Alignment(wrap_text=True); ws.row_dimensions[r + 1].height = 31
    header(ws, r + 2, ["Analysis", "True change, nonpoint", "Average answer", "95% low", "95% high"]); ws.row_dimensions[r + 2].height = 32
    for i, s in enumerate(res["recovery"]): row(ws, r + 3 + i, ["No adjustment" if s["method"] == "raw" else "Both adjusted (method used here)", s["true"], s["mean"], s["lo"], s["hi"]], [None] + [PC] * 4)
    r += 8; ws.cell(r, 1, "Share of storm bottles filled while flow was rising").font = Font(bold=True, color=NAVY)
    header(ws, r + 1, ["Station", "Before Oct 2018", "From Oct 2018"])
    R = {(a, b): v for a, b, _, v in res["rising"]}
    for i, st in enumerate(("CS-4", "CS-1", "PR-1")): row(ws, r + 2 + i, [st, R[st, "before"], R[st, "after"]], [None, "0%", "0%"])
    # ------------------------------------------------ Other choices
    ws = sheet(wb, "Other choices", "The answer under other reasonable choices", "Percent change in load, baseline to assessment. Every row keeps both adjustments in some form. No row reaches a 20 percent cut.", [62, 16, 16, 16, 18])
    if any(s["NP"][2] <= -20 for s in res["scenarios"] if s["group"] == "alt"): ws["A2"] = "Percent change in load, baseline to assessment. At least one row reaches a 20 percent cut: review before reporting."
    header(ws, 4, ["Choice", "Nonpoint, CS-1", "Nonpoint, PR-1", "Nonpoint, total", "CS-4 background"])
    rows = [br[-1]] + [s for s in res["scenarios"] if s["group"] == "alt"]
    for i, s in enumerate(rows): row(ws, 5 + i, ["Reported result" if i == 0 else s["name"], s["NP CS-1"][2], s["PR-1"][2], s["NP"][2], s["CS-4"][2]], [None] + [PC] * 4, bold=i == 0, fill=KEY if i == 0 else None)
    r = 6 + len(rows); ca = res["control_adjusted"]
    row(ws, r, [f"Nonpoint change measured against CS-4 (reported result divided by the CS-4 change); 95 percent interval {ci_t(ca['ci'])}", None, None, ca["change"], None], [None, None, None, PC]); ws.row_dimensions[r].height = 31
    t = res["tss_change"]; row(ws, r + 1, ["TSS load, same regression. TSS never changed laboratory, so it is free of the digestion problem", t["CS-1"], t["PR-1"], None, t["CS-4"]], [None, PC, PC, PC, PC]); ws.row_dimensions[r + 1].height = 31
    # ------------------------------------------------ Laboratory
    b = res["lab_fit"]; ws = sheet(wb, "Laboratory", "Laboratory comparison: EPA 365.4 (Authority) and SM 4500-P J (Brannon)",
        f"Factor applied to every Brannon river result: exp({b[0]:.4f} x ln TSS {'-' if b[1] < 0 else '+'} {abs(b[1]):.4f}), never below 1. Fitted to {len(use)} pairs with both results above reporting limits. It raises TP by {100*(np.exp(b[0]*np.log(10)+b[1])-1):.0f} percent at TSS 10 mg/L, {100*(np.exp(b[0]*np.log(100)+b[1])-1):.0f} percent at 100 and {100*(np.exp(b[0]*np.log(1000)+b[1])-1):.0f} percent at 1,000.",
        [13, 9, 17, 10, 10, 13, 13, 14, 14, 4, 34, 11, 8, 13, 10, 10, 13])
    ws["A4"] = "Coefficients"; ws["B4"] = b[0]; ws["C4"] = b[1]; ws["D4"] = "slope on ln TSS; intercept"; ws["B4"].number_format = ws["C4"].number_format = "0.0000"
    header(ws, 6, ["Sample", "Station", "Collected (EST)", "Type", "TSS mg/L", "Authority TP mg/L", "Brannon TP mg/L", "Brannon below Authority, %", "Factor from fit"]); ws.row_dimensions[6].height = 46
    for i, s in enumerate(sp.sort_values("tss").itertuples()):
        r = 7 + i; u = pd.isna(s.qc) and pd.isna(s.qb)
        row(ws, r, [s.id, s.station, str(s.t), s.type, s.tss, s.cswa, s.bran, f"=100*(1-G{r}/F{r})" if u else "below limit", f"=MAX(1,EXP($B$4*LN(E{r})+$C$4))"], [None, None, None, None, "0.0", "0.000", "0.000", "0.0", "0.000"])
    header(ws, 6, ["Station record: TP at the same TSS, before and after 1 July 2019", "Median TSS", "n after", "Brannon lower by, %", "95% low", "95% high", "Splits say, %"], 11)
    for i, z in enumerate(res["lims_check"]): row(ws, 7 + i, [f"{z['station']}, TSS {z['tss_range']}" if "same lab" not in z["tss_range"] else f"{z['station']}, {z['tss_range']}", None if np.isnan(z["tss_median"]) else z["tss_median"], z["n"], z["lims_gap"], z["lo"], z["hi"], z["split_gap"]], [None, "0", "0", "0.0", "0.0", "0.0", "0.0"], c=11)
    r = 8 + len(res["lims_check"]); c = ws.cell(r, 11, "This check does not use the splits. It agrees with them in nearly every TSS range. The two 'same lab' rows show TP at a given TSS did not shift when the samplers changed, only when the laboratory did."); ws.merge_cells(start_row=r, start_column=11, end_row=r + 3, end_column=17); c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A7"
    # ------------------------------------------------ Gaps
    ws = sheet(wb, "Flow gaps", "Hours with no flow record and how they were filled", "Regression of ln flow on the other two gages (lagged up to 8 hours, weighted to high flow), tied to the record at both edges of the gap. Where Field Services has a surveyed peak, the storm was scaled to it. Error was found by blanking intact storms or dry spells and refilling them.", [9, 18, 18, 8, 12, 15, 12, 14, 14, 46])
    header(ws, 4, ["Station", "Start (EST)", "End (EST)", "Hours", "Mean cfs used", "Peak cfs from regression", "Peak cfs used", "Error in volume, 1 sd", "Error in load, 1 sd", "Method"]); ws.row_dimensions[4].height = 32
    for i, g in enumerate(res["gaps"]): row(ws, 5 + i, [g["station"], g["start"][:16], g["end"][:16], g["hours"], g["mean"], g["reg_peak"], g["peak"], g["sd_vol"], g["sd_load"], g["method"]], [None, None, None, "0", NUM, NUM, NUM, "0%", "0%"])
    ws2 = sheet(wb, "Filled hours", "Flow used for each missing hour", "Hourly mean, start of hour, EST. Estimated values, not approved record.", [10, 20, 12]); header(ws2, 4, ["Station", "Hour (EST)", "Flow cfs"])
    for i, (s, t, v) in enumerate(res["filled"]): row(ws2, 5 + i, [s, t[:16], v], [None, None, "#,##0.0"])
    ws2.freeze_panes = "A5"
    # ------------------------------------------------ Projects
    inv = load_workbook(os.path.join(inputs, "watershed_project_inventory.xlsx"), data_only=False).active
    cr = {"CS-1": 0.0, "PR-1": 0.0}; cnt = {"CS-1": 0, "PR-1": 0}
    for q in inv.iter_rows(min_row=5, values_only=True):
        if q[4] in cr: cr[q[4]] += q[9]; cnt[q[4]] += 1
    ws = sheet(wb, "Projects", "Modeled project credits beside the monitored change", "Credits are planning figures from the Watershed Project Inventory and do not replace monitoring (Plan 5.2). Even at full credit the projects add up to well under 20 percent of baseline.", [34, 10, 16, 16, 16, 18, 18, 20])
    header(ws, 4, ["Basin", "Projects", "Modeled credit lb/yr", "Baseline nonpoint lb/yr", "Credit as % of baseline", "Monitored change lb/yr", "Monitored change, %", "95 percent interval, %"]); ws.row_dimensions[4].height = 32
    for i, (t, k, g) in enumerate((("Camp Shoals Creek, CS-4 to CS-1", "CS-1", 6), ("Pea Ridge Branch", "PR-1", 7))): row(ws, 5 + i, [t, cnt[k], cr[k], f"='Goal comparison'!B{g}", f"=100*C{5+i}/D{5+i}", f"='Goal comparison'!E{g}-'Goal comparison'!B{g}", f"='Goal comparison'!H{g}", ci_t(P["NP CS-1" if k == "CS-1" else k]["change_ci"])], [None, "0", NUM, NUM, "0.0", NUM, PC])
    row(ws, 7, ["Both", "=B5+B6", "=C5+C6", "=D5+D6", "=100*C7/D7", "=F5+F6", "=100*F7/D7", ci_t(P["NP"]["change_ci"])], [None, "0", NUM, NUM, "0.0", NUM, PC], bold=True, fill=KEY)
    row(ws, 8, ["A 20 percent cut would be", None, "=0.2*D7"], [None, None, NUM])
    # ------------------------------------------------ Model
    ws = sheet(wb, "Model", "Regression coefficients", "ln TP = water-year term + flow terms + season + limb terms. x = ln(flow/100 cfs), without plant effluent at CS-1. limb = tanh(%g x ln(flow now / flow %d hours earlier)): +1 rising, -1 falling. At CS-1 the model is for nonpoint TP and the outfall load is added. sd of ln TP = exp(s0 + s1 x)." % (res["settings"]["limb_k"], res["settings"]["limb_h"]), [40, 14, 14, 14])
    names = [f"Water year {y}" for y in YEARS] + (["x (flow slope)"] if len(SLOPE_GROUPS) == 1 else [f"x, WY{a}-{b}" for a, b in SLOPE_GROUPS]) + ["x squared", "x cubed", "sin(2 pi day/365.25)", "cos(2 pi day/365.25)", "limb", "limb times x", "s0", "s1", "s2: ln sd of outfall part (CS-1 only)"]
    header(ws, 4, ["Term", "CS-4", "CS-1 nonpoint", "PR-1"])
    for i, t in enumerate(names): row(ws, 5 + i, [t] + [None if i == len(names) - 1 and s != "CS-1" else res["coef"][s][i] for s in ("CS-4", "CS-1", "PR-1")], [None] + ["0.0000"] * 3)
    row(ws, 6 + len(names), ["Share of scatter common to a whole storm"] + [res["event_share"][s] for s in ("CS-4", "CS-1", "PR-1")], [None] + ["0.00"] * 3)
    # ------------------------------------------------ Samples
    ws = sheet(wb, "Samples", "River TP samples used", f"{res['n_samples']:,} samples: routine grabs and storm bottles from {res['n_events']} storm events. Field duplicates and blanks are left out. {res['n_censored']} results below the reporting limit are treated as below it, not as the limit.", [12, 12, 12, 12, 12, 12, 12, 12])
    header(ws, 4, ["Water year", "CS-4 routine", "CS-4 storm", "CS-1 routine", "CS-1 storm", "PR-1 routine", "PR-1 storm", "Total"]); C = {(a, y): (r_, s_) for a, y, r_, s_ in res["counts"]}
    for i, y in enumerate(YEARS): row(ws, 5 + i, [y] + [int(v) for s in ("CS-4", "CS-1", "PR-1") for v in C[s, y]] + [f"=SUM(B{5+i}:G{5+i})"], ["0"] * 8)
    row(ws, 5 + n, ["Total"] + [f"=SUM({L(c)}5:{L(c)}{4+n})" for c in range(2, 9)], [None] + [NUM] * 7, bold=True, fill=SUB)
    # ------------------------------------------------ Charts
    ws = sheet(wb, "Charts", "Charts", "1. Change by basin, as recorded and after adjustment.   2. How far Brannon TP falls below the Authority laboratory.   3. Annual loads.", [14] * 9)
    for k, a in (("change", "A4"), ("lab", "A29"), ("annual", "A54")):
        ws.page_setup.orientation = "portrait"; ws.page_setup.fitToHeight = 1
        im = Image(fig[k]); im.width, im.height = 790, int(790 * im.height / im.width); ws.add_image(im, a)
    # ------------------------------------------------ Method
    ws = sheet(wb, "Method and choices", "Method and judgment calls", "Units and conversions follow QP-14 section 9. Water year = October to September.", [30, 110])
    q = P
    T = [("Flow", "Hourly approved flow. Twelve outages (%d station-hours) filled as shown on 'Flow gaps'. Leaving them blank would drop the remnants of Hurricane Helene at CS-1 and four other storm periods." % sum(g["hours"] for g in res["gaps"])),
         ("CS-1 in February 2016 and September 2024", "Storm peaks set to the surveyed 2,500 cfs (high-water mark) and 2,700 cfs (slope-area). The regression alone gave %s and %s cfs." % tuple(f"{g['reg_peak']:,.0f}" for g in res["gaps"] if "peak set" in g["method"])),
         ("TP basis", "All river TP is on the EPA 365.4 basis, the method of the baseline years and of the outfall. Brannon results are raised with the TSS factor on 'Laboratory'. The stored LIMS results are unchanged."),
         ("Above the split range", "The splits reach TSS 1,006 mg/L. Seventeen Brannon samples are higher (11 of them in the assessment years) and use the same curve."),
         ("Sampler change", "A rising/falling term lets early-storm bottles count as early-storm water only, so recessions are not given first-flush concentrations in the baseline years."),
         ("One flow slope", "Used for all years because the adjusted data do not support more (see '34 percent explained'). With separate slopes the nonpoint change is %+.1f percent, interval %s." % (br[-2]["NP"][2], ci_t(res["side"]["separate_slopes"]["NP"]))),
         ("CS-1 nonpoint", "The outfall load (daily flow x composite TP, interpolated between composite days) is added to the modeled nonpoint load, with no loss in the creek (Plan 3.3 b)."),
         ("Same flows", "Each period's water-year terms are run over every hour of WY%d to WY%d. Using only baseline or only assessment flows gives nearly the same percent change." % (YEARS[0], YEARS[-1])),
         ("From ln TP to load", "Predictions are converted from median to mean with exp(variance/2), variance rising with flow."),
         ("Intervals", "%d bootstrap runs. Two-week blocks are redrawn within each water year, the same blocks at all stations, so storms stay whole and stations stay linked. Splits and composite weeks are redrawn too. Annual loads also carry random storm-to-storm error and gap-filling error." % res["settings"]["boot"]),
         ("Not in the intervals", "Error in the gage ratings themselves. The rating checks in the gage notes are mostly within 5 percent and show no shift between periods."),
         ("Quality control", "All 82 field blank results (TP and TSS) were below reporting limits. All 42 TP duplicates agreed within 20 percent."),
         ("Outfall", "Composites drop from about 0.3 to 0.1 mg/L between 12 and 15 April 2019, which fits 'in full service since April 2019'. WY2019 is part old plant, part new."),
         ("Left out", "Water year 2026 (provisional).")]
    header(ws, 4, ["Item", "What was done"])
    for i, (a, b_) in enumerate(T): row(ws, 5 + i, [a, b_]); ws.row_dimensions[5 + i].height = 15.5 * int(np.ceil(len(b_) / 112)) + 3; ws.cell(5 + i, 1).font = Font(bold=True)
    path = os.path.join(outdir, name); wb.save(path); print("wrote", path)
    return path


if __name__ == "__main__":
    import json, sys
    here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
    out = sys.argv[1]; build(json.load(open(os.path.join(out, "results.json"))), sys.argv[2], out)
```

## code/README.md

[Open the file](output/code/README.md) · text, 2 KB

# Total phosphorus loads to Lake Corley: how to run

    pip install numpy pandas scipy statsmodels matplotlib openpyxl
    python tp_loads.py --inputs PATH_TO_INPUTS --out PATH_FOR_RESULTS

Takes about 10 minutes. For a quick check add `--boot 50 --sims 5` (about a minute; the intervals will be rough).
Built with Python 3.13.18; numpy 2.5.3, pandas 3.0.5, scipy 1.18.1, statsmodels 0.15.0, matplotlib 3.11.2, openpyxl 3.1.5.
The random seed is fixed, so a rerun on the same files gives the same numbers.

| File | What it does |
|---|---|
| tp_loads.py | Reads the raw files, fills flow gaps, adjusts laboratory results, fits the regressions, computes loads, intervals and checks. Writes results.json |
| make_workbook.py | Called by tp_loads.py. Writes the Excel workbook and three charts |

Inputs, unchanged from the folder: the hourly flow file, the LIMS export, the Outfall 001 workbook, the split-sample workbook and the project inventory.
The numbers in Section 4 were taken from results.json. The Word text is not generated by this code.

## To add water year 2026

1. Wait until Field Services approves the year. Put the new files in the inputs folder.
2. In the SETTINGS block at the top of tp_loads.py, change the file names and LAST_WY. Leave BASE and ASSESS alone unless the plan changes.
3. Read the gage notes. If a new outage covers a storm and a peak was surveyed, add it to PEAKS.
4. If river TP moves to another laboratory, stop. The code treats every laboratory except CSWA as Brannon. A new one needs its own split samples and its own factor.
5. If new split samples are run, add them to the split file. The factor refits itself.
6. After the run, check three things in the workbook: the CS-4 change should be near zero, the "Laboratory" station-record check should still match the splits, and filled storm peaks should look reasonable.
7. The "Method and choices" sheet has some typed facts (number of outages, QC results, the April 2019 upgrade). Edit them in make_workbook.py.

## code/tp\_loads.py

[Open the file](output/code/tp_loads.py) · Python code, 32 KB

```
#!/usr/bin/env python3
"""
Total phosphorus loads to Lake Corley: annual loads and goal comparison.

Run:   python tp_loads.py --inputs ../../inputs --out ../run [--boot 2000]
Makes: results.json, the Excel workbook and three figures in --out.
See README.md for the yearly update steps. Everything that should change from
year to year is in the SETTINGS block.

Method in brief
  1. Fill gaps in the hourly flow record from the other two gages, matched at the
     gap edges and to the surveyed or indirect peak where Field Services has one.
  2. Put all river TP on one laboratory basis (EPA 365.4). Persulfate (SM 4500-P J)
     results are raised by a TSS-dependent factor fitted to the 2019-20 splits.
  3. Regress ln(TP) on flow, season, rising/falling limb and water year, by maximum
     likelihood with results below the reporting limit treated as censored.
     At CS-1 the outfall load is an additive, known term, so the regression is for the
     nonpoint part only.
  4. Predict every hour; sum to water years (actual flows) and to the full 12-year flow
     record with each period's water-year terms (same flows).
  5. 95 percent intervals: block bootstrap (two-week blocks, drawn jointly for the three
     stations within each water year; splits redrawn too) plus prediction error.
"""
import argparse, json, os
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import norm

# ------------------------------------------------------------------ SETTINGS
FLOW_FILE = "flow_hourly_wy2014_2025.csv.gz"
LIMS_FILE = "river_samples_lims_export.csv"
OUTFALL_FILE = "outfall001_daily_2013_2025.xlsx"
SPLIT_FILE = "tp_split_samples_2019.xlsx"
FIRST_WY, LAST_WY = 2014, 2025
BASE, ASSESS = (2014, 2017), (2022, 2025)      # goal periods, Plan section 3.3
# One slope of ln(TP) on ln(flow) for the whole record. To let it differ by period list the
# periods here, e.g. [(2014, 2017), (2018, 2021), (2022, 2025)]; run as a check below.
SLOPE_GROUPS = [(FIRST_WY, LAST_WY)]
SEPARATE = [(FIRST_WY, 2017), (2018, 2021), (2022, LAST_WY)]   # used for the checks
LIMB_K, LIMB_H = 3.0, 2   # limb term = tanh(K * ln(flow now / flow H hours ago)); best fit of those tried
# Peaks established after an outage (gage notes): station, window, cfs, 1-sd error
PEAKS = [("CS-1", "2016-02-26 02:00", "2016-02-28 00:00", 2500.0, 0.10),
         ("CS-1", "2024-09-26 19:00", "2024-09-29 00:00", 2700.0, 0.075)]
K_RIVER, K_EFF, CFS_PER_MGD = 5.394, 8.34, 1.5472   # QP-14 section 9
SEED = 2026
STATIONS = ["CS-4", "CS-1", "PR-1"]
# ---------------------------------------------------------------------------
YEARS = list(range(FIRST_WY, LAST_WY + 1))
T0 = pd.Timestamp(f"{FIRST_WY-1}-10-01")


def wyear(t):
    t = pd.DatetimeIndex(t)
    return np.asarray(t.year + (t.month >= 10))


# ------------------------------------------------------------------ INPUT
def read_inputs(d):
    f = pd.read_csv(os.path.join(d, FLOW_FILE), parse_dates=["datetime_est"])
    Q = f.pivot(index="datetime_est", columns="station", values="flow_cfs")[STATIONS]
    full = pd.date_range(T0, f"{LAST_WY}-09-30 23:00", freq="h")
    assert Q.index.equals(full), "flow record is not a complete hourly index"
    s = pd.read_csv(os.path.join(d, LIMS_FILE), parse_dates=["collected_est"])
    assert not s.duplicated(["sample_id", "analyte"]).any()
    s = s[s.sample_type.isin(["ROUTINE", "STORM"])]          # FD and FB are QC only
    tp = s[s.analyte == "TP"].set_index("sample_id")
    tss = s[s.analyte == "TSS"].set_index("sample_id")
    w = tp[["station", "collected_est", "sample_type", "event_id", "lab"]].copy()
    w["tp"], w["cens"] = tp.result, tp.qualifier.eq("U")
    w["tss"] = tss.result
    w["wy"] = wyear(w.collected_est)
    w = w[w.wy.between(FIRST_WY, LAST_WY)]
    o = pd.read_excel(os.path.join(d, OUTFALL_FILE), header=3)
    o.columns = ["date", "mgd", "tp", "tss", "type"]
    o = o.set_index("date")
    p = pd.read_excel(os.path.join(d, SPLIT_FILE), header=3)
    p.columns = ["id", "station", "t", "type", "tss", "cswa", "qc", "bran", "qb", "rpd"]
    p = p[p.qc.isna() & p.qb.isna()].reset_index(drop=True)
    return Q, w, o, p


# ------------------------------------------------------------------ FLOW GAPS
LAGS = {"CS-1": {"CS-4": range(0, 9), "PR-1": range(0, 9)},
        "PR-1": {"CS-4": range(-2, 5), "CS-1": range(-6, 1)},
        "CS-4": {"CS-1": range(-8, 1), "PR-1": range(-4, 2)}}


def gap_groups(mask):
    k = (mask != mask.shift()).cumsum()[mask]
    return [ix for _, ix in mask[mask].groupby(k).groups.items()]


def edge_blend(p, resid, ix):
    """Predicted ln flow plus the edge residuals, interpolated across the gap."""
    a = resid.get(ix[0] - pd.Timedelta("1h"), np.nan)
    z = resid.get(ix[-1] + pd.Timedelta("1h"), np.nan)
    a = z if np.isnan(a) else a
    z = a if np.isnan(z) else z
    u = (np.arange(len(ix)) + 1) / (len(ix) + 1)
    return p[ix].values + a + (z - a) * u


def fill_gaps(Q):
    """ln flow on the other two gages (lagged 0-8 h, squared, 24-h mean), weighted toward high
    flow, then tied to the record at both gap edges and to any surveyed peak."""
    L, out, rows = np.log(Q), Q.copy(), []
    for t in STATIONS:
        c = []
        for donor, lags in LAGS[t].items():
            for l in lags:
                c.append(L[donor].shift(l).rename(f"{donor}{l}"))
            m = L[donor].rolling(3, center=True, min_periods=1).mean().shift(int(np.mean(lags)))
            c.append((m ** 2).rename(donor + "sq"))
            c.append(L[donor].rolling(24, min_periods=1).mean().rename(donor + "d"))
        X = pd.concat(c, axis=1); X["one"] = 1.0
        ok = X.notna().all(axis=1) & L[t].notna()
        wt = np.exp((L[t][ok] - L[t][ok].median()) / 2).values
        b = np.linalg.lstsq(X[ok].values * wt[:, None], L[t][ok].values * wt, rcond=None)[0]
        p = X @ b
        resid = (L[t] - p).where(ok)

        def test(ix):
            """Blank known hours ix, refill, return ln error in volume and in sum of Q^1.7,
            a stand-in for load."""
            if not ok.reindex(ix).fillna(False).astype(bool).all():
                return None
            y, q = np.exp(edge_blend(p, resid, ix)), Q[t][ix].values
            return np.log(y.sum() / q.sum()), np.log((y ** 1.7).sum() / (q ** 1.7).sum())

        hi = Q[t].quantile(0.99)
        tops = Q.index[(Q[t] == Q[t].rolling(73, center=True, min_periods=40).max()) & (Q[t] > hi)]
        storm = [test(pd.date_range(k - pd.Timedelta("14h"), k + pd.Timedelta("60h"), freq="h")) for k in tops]
        storm = np.array([e for e in storm if e])
        dry = [test(Q.index[i:i + 48]) for i in range(200, len(Q) - 300, 157)
               if Q[t].iloc[i:i + 48].max() < Q[t].quantile(0.9)]
        dry = np.array([e for e in dry if e])
        for ix in gap_groups(Q[t].isna()):
            y = edge_blend(p, resid, ix)
            reg_peak, note = np.exp(y.max()), "Regression on other two gages"
            e = storm if reg_peak > hi else dry
            for st, a, z, pk, s in PEAKS:
                if st == t and pd.Timestamp(a) in ix:
                    # scale the hump so its top equals the surveyed peak; the weight falls to
                    # zero at low flow and at the gap edges
                    tt = (ix >= a) & (ix <= z)
                    lo, top = y.min(), y[tt].max()
                    y = y + np.where(tt, np.clip((y - lo) / (top - lo), 0, 1), 0) * (np.log(pk) - top)
                    note = f"Regression, peak set to {pk:,.0f} cfs"
            out.loc[ix, t] = np.exp(y)
            rows.append(dict(station=t, start=ix[0], end=ix[-1] + pd.Timedelta("1h"), hours=len(ix),
                             peak=float(np.exp(y).max()), reg_peak=float(reg_peak), mean=float(np.exp(y).mean()),
                             sd_vol=float(e[:, 0].std()), sd_load=float(e[:, 1].std()), n_test=len(e),
                             method=note, ix=ix))
    return out, rows


# ------------------------------------------------------------------ OUTFALL
def outfall_daily(o):
    d = o.copy()
    d["tpi"] = np.exp(np.log(d.tp).interpolate().bfill())
    d["lb"] = d.mgd * d.tpi * K_EFF
    d["cfs"] = d.mgd * CFS_PER_MGD
    return d


def outfall_boot(d, rng):
    """Deviation of annual load when composite weeks are redrawn (flow is metered daily)."""
    out = {}
    for y, g in d.groupby(wyear(d.index)):
        c = g.dropna(subset=["tp"]); wk = (c.index.dayofyear // 7).values
        # blocks are drawn within thirds of the year so a mid-year upgrade stays in place
        third = (np.arange(len(c)) * 3 // len(c)); dev = 0.0
        tot = g.lb.sum()
        for k in range(3):
            cc, w = c[third == k], wk[third == k]; u = np.unique(w)
            r0 = (cc.mgd * cc.tp).sum() / cc.mgd.sum()
            pick = np.concatenate([np.flatnonzero(w == j) for j in rng.choice(u, len(u))])
            r1 = (cc.mgd.values[pick] * cc.tp.values[pick]).sum() / cc.mgd.values[pick].sum()
            dev += (r1 - r0) * g.mgd.sum() / 3 * K_EFF
        out[y] = tot + dev
    return out


# ------------------------------------------------------------------ LAB BASIS
def lab_fit(p, form="log"):
    """ln(EPA 365.4 / persulfate) as a function of TSS. Returns a function of TSS."""
    y, t = np.log(p.cswa / p.bran).values, p.tss.values.astype(float)
    if form == "none":
        return lambda s: np.zeros(len(s))
    if form == "constant":
        return lambda s, a=y.mean(): np.full(len(s), a)
    if form == "log":
        b = np.polyfit(np.log(t), y, 1)
        return lambda s: np.clip(np.polyval(b, np.log(s)), 0, None)
    if form == "linear":
        b = np.polyfit(t, y, 1)
        return lambda s: np.clip(np.polyval(b, np.clip(s, None, t.max())), 0, None)
    if form == "saturating":
        from scipy.optimize import curve_fit
        f = lambda s, a, c: a * s / (s + abs(c))
        b = curve_fit(f, t, y, p0=[.3, 80], maxfev=20000)[0]
        return lambda s: f(s, *b)
    raise ValueError(form)


# ------------------------------------------------------------------ REGRESSION
def add_flow_terms(w, Qf, out):
    """Flow at the sampling minute and LIMB_H hours earlier, from hourly means centred at :30."""
    x = np.arange(len(Qf)) + 0.5
    w = w.copy()
    h = (w.collected_est - T0).dt.total_seconds().values / 3600
    for st in STATIONS:
        i = (w.station == st).values
        lq = np.log(Qf[st].values)
        w.loc[i, "q"] = np.exp(np.interp(h[i], x, lq))
        w.loc[i, "q_before"] = np.exp(np.interp(h[i] - LIMB_H, x, lq))
    day = w.collected_est.dt.normalize()
    w["eff_lb"], w["eff_cfs"] = out.lb.reindex(day).values, out.cfs.reindex(day).values
    cs1 = w.station == "CS-1"
    w.loc[~cs1, ["eff_lb", "eff_cfs"]] = 0.0
    w["qn"] = w.q - w.eff_cfs                       # flow without plant effluent
    w["x"] = np.log(w.qn / 100)
    w["h"] = np.tanh(LIMB_K * np.log(w.q / w.q_before))   # +1 rising, -1 falling, 0 steady
    w["doy"] = w.collected_est.dt.dayofyear
    return w


def design(x, h, doy, wy, limb=True, extra=None):
    a = 2 * np.pi * np.asarray(doy) / 365.25
    c = [(wy == y) * 1.0 for y in YEARS]
    c += [((wy >= lo) & (wy <= hi)) * x for lo, hi in SLOPE_GROUPS]
    c += [x ** 2, x ** 3, np.sin(a), np.cos(a)]
    if limb:
        c += [h, h * x]
    if extra == "limb_by_period":
        c += [h * (wy > 2018)]
    return np.column_stack(c)


def fit(X, x, y, cens, q, qn, eff_lb, start=None):
    """Max. likelihood. TP = (nonpoint load + outfall load) / flow.
    ln-sd of the nonpoint part is exp(s0 + s1 x); of the outfall part exp(s2)."""
    k, n = X.shape[1], len(y); point = eff_lb.max() > 0

    def nll(p):
        b, s0, s1, s2 = p[:k], p[k], p[k + 1], p[k + 2]
        L = np.exp(np.clip(X @ b, -20, 10)) * qn * K_RIVER
        tot = L + eff_lb; fr = L / tot; mu = np.log(tot / (K_RIVER * q))
        va, ve = np.exp(2 * (s0 + s1 * x)), np.exp(2 * s2)
        v = fr ** 2 * va + (1 - fr) ** 2 * ve; sd = np.sqrt(v); z = (y - mu) / sd
        lc = norm.logcdf(z)
        ll = np.where(cens, lc, -0.5 * z * z - np.log(sd))
        m = np.exp(norm.logpdf(z) - lc)
        d_mu = np.where(cens, -m / sd, z / sd)                      # dll/dmu
        d_v = np.where(cens, -m * z, z * z - 1) / (2 * v)           # dll/dv
        dfr = fr * (1 - fr)
        g_eta = d_mu * fr + d_v * (2 * fr * va - 2 * (1 - fr) * ve) * dfr
        g = np.r_[X.T @ g_eta, (d_v * fr ** 2 * 2 * va).sum(), (d_v * fr ** 2 * 2 * va * x).sum(),
                  (d_v * (1 - fr) ** 2 * 2 * ve).sum() + (0 if point else -2 * (s2 + 2))]
        return -ll.sum() + (0 if point else (s2 + 2) ** 2), -g

    if start is None:
        start = np.r_[np.linalg.lstsq(X, y, rcond=None)[0], -1.2, 0.2, -2.0]
        if point:
            start[:k] = 0; start[:len(YEARS)] = -3.0
            start[len(YEARS):len(YEARS) + len(SLOPE_GROUPS)] = 0.6
    m = minimize(nll, start, jac=True, method="BFGS", options=dict(maxiter=600, gtol=1e-3))
    return m.x, m.fun


def fit_station(g, lab, limb=True, start=None, extra=None):
    y = np.log(g.tp.values) + np.where(g.lab.values == "CSWA", 0.0, lab(g.tss.values))
    X = design(g.x.values, g.h.values, g.doy.values, g.wy.values, limb, extra)
    return fit(X, g.x.values, y, g.cens.values, g.q.values, g.qn.values, g.eff_lb.values, start)


# ------------------------------------------------------------------ PREDICTION
class Hourly:
    """Hourly flow terms for one station, held once and reused by the bootstrap."""
    def __init__(self, st, Qf, out):
        q = Qf[st].values; day = Qf.index.normalize()
        cfs = out.cfs.reindex(day).values if st == "CS-1" else 0.0
        self.q, self.qn = q, q - cfs
        self.x = np.log(self.qn / 100)
        lq = np.log(q)
        self.h = np.tanh(LIMB_K * np.r_[np.zeros(LIMB_H), lq[LIMB_H:] - lq[:-LIMB_H]])
        self.doy = Qf.index.dayofyear.values; self.wy = wyear(Qf.index)
        self.n_yr = len(YEARS)
        # columns other than the water-year and slope columns
        a = 2 * np.pi * self.doy / 365.25
        self.Z = np.column_stack([self.x ** 2, self.x ** 3, np.sin(a), np.cos(a), self.h, self.h * self.x])
        self.slope_idx = np.array([[lo <= y <= hi for lo, hi in SLOPE_GROUPS].index(True) for y in YEARS])

    def lb(self, p, limb=True, year=None, extra=None):
        """Expected nonpoint lb per hour (mean, not median). year: use that water year's
        terms for every hour; None: each hour's own water year."""
        ny, ns = self.n_yr, len(SLOPE_GROUPS)
        k = len(p) - 3; a, s = p[:ny], p[ny:ny + ns]; r = p[ny + ns:k]
        eta = self.Z[:, :6 if limb else 4] @ r[:6 if limb else 4]
        if extra == "limb_by_period":
            late = (self.wy > 2018) if year is None else (year > 2018)
            eta = eta + r[6] * self.h * late
        j = self.wy - FIRST_WY if year is None else np.full(len(self.x), year - FIRST_WY)
        eta = eta + a[j] + s[self.slope_idx[j]] * self.x
        v = np.exp(2 * (p[k] + p[k + 1] * self.x))
        return np.exp(eta + v / 2) * self.qn * K_RIVER / 24

    def annual(self, p, **kw):
        return np.bincount(self.wy - FIRST_WY, self.lb(p, **kw), minlength=self.n_yr)

    def period(self, p, per, keep=None, **kw):
        """Average annual load with the period's terms run over one common set of flows."""
        keep = np.ones(len(self.x), bool) if keep is None else keep
        n = keep.sum() / (365.25 * 24)
        # years in a period share slopes, so the sum factors by year intercept
        tot = [self.lb(p, year=y, **kw)[keep].sum() / n for y in range(per[0], per[1] + 1)]
        return float(np.mean(tot))


def event_share(g, resid):
    """Share of residual variance common to a whole storm, from sample pairs in an event."""
    d = g.assign(z=resid)[g.event_id.notna()]; num = cnt = 0.0
    for _, e in d.groupby("event_id"):
        z = e.z.values; num += (z.sum() ** 2 - (z ** 2).sum()) / 2; cnt += len(z) * (len(z) - 1) / 2
    return float(np.clip(num / cnt / np.mean(resid ** 2), 0, 0.9))


def std_resid(g, lab, p, **kw):
    y = np.log(g.tp.values) + np.where(g.lab.values == "CSWA", 0.0, lab(g.tss.values))
    X = design(g.x.values, g.h.values, g.doy.values, g.wy.values, kw.get("limb", True), kw.get("extra"))
    k = X.shape[1]; L = np.exp(X @ p[:k]) * g.qn.values * K_RIVER; tot = L + g.eff_lb.values; fr = L / tot
    sd = np.sqrt(fr ** 2 * np.exp(2 * (p[k] + p[k + 1] * g.x.values)) + (1 - fr) ** 2 * np.exp(2 * p[k + 2]))
    return (y - np.log(tot / (K_RIVER * g.q.values))) / sd


def pct(a, b):
    return 100 * (b / a - 1)


# ------------------------------------------------------------------ POINT ESTIMATES
def estimate(w, lab, H, off, limb=True, keep=None, extra=None, starts=None):
    """All headline quantities for one data set."""
    P, ann, per = {}, {}, {}
    for st in STATIONS:
        g = w[w.station == st]
        P[st], _ = fit_station(g, lab, limb, None if starts is None else starts[st], extra)
        ann[st] = H[st].annual(P[st], limb=limb, extra=extra)
        per[st] = tuple(H[st].period(P[st], pp, keep, limb=limb, extra=extra) for pp in (BASE, ASSESS))
    o = np.array([off[y] for y in YEARS])
    ann = {"CS-4": ann["CS-4"], "CS-1": ann["CS-1"] + o, "PR-1": ann["PR-1"], "Outfall": o,
           "NP": ann["CS-1"] + ann["PR-1"], "NP CS-1": ann["CS-1"]}
    oo = tuple(np.mean([off[y] for y in range(p[0], p[1] + 1)]) for p in (BASE, ASSESS))
    per = {"Outfall": oo, "NP CS-1": per["CS-1"], "PR-1": per["PR-1"],
           "NP": tuple(per["CS-1"][i] + per["PR-1"][i] for i in (0, 1)), "CS-4": per["CS-4"]}
    per["All"] = tuple(per["NP"][i] + oo[i] for i in (0, 1))
    return P, ann, per


def ar1(n, tau, rng):
    from scipy.signal import lfilter
    r = np.exp(-1 / tau); e = rng.standard_normal(n); e[0] /= np.sqrt(1 - r * r)
    return lfilter([np.sqrt(1 - r * r)], [1, -r], e)


def bootstrap(w, splits, H, out, gaps, P0, share, n, seed=SEED, limb=True, unadjusted=False):
    rng = np.random.default_rng(seed)
    w = w.copy(); w["blk"] = ((w.collected_est - T0).dt.days // 14)
    # blocks that straddle 1 October are split so every block sits in one water year
    w["blk"] = w.blk.astype(str) + "_" + w.wy.astype(str)
    by = {b: ix for b, ix in w.groupby("blk").indices.items()}
    blocks = {y: sorted({b for b in by if b.endswith(str(y))}) for y in YEARS}
    A, R = [], []
    for it in range(n):
        idx = np.concatenate([by[b] for y in YEARS for b in rng.choice(blocks[y], len(blocks[y]))])
        wb = w.iloc[idx]; lab = lab_fit(splits.iloc[rng.integers(0, len(splits), len(splits))], "none" if unadjusted else "log")
        off = outfall_boot(out, rng)
        _P, ann, per = estimate(wb, lab, H, off, starts=P0, limb=limb)
        # prediction error of the loads that actually occurred
        for st in STATIONS:
            p = _P[st]; h = H[st]; sd = np.exp(p[-3] + p[-2] * h.x)
            c = share[st]     # storm-scale part (24-h memory) plus short-term part
            e = np.sqrt(c) * ar1(len(sd), 24, rng) + np.sqrt(1 - c) * ar1(len(sd), 1, rng)
            l = h.lb(p, limb=limb)
            f = np.exp(sd * e - sd ** 2 / 2)
            for g in gaps:
                if g["station"] == st:
                    i = int((g["ix"][0] - T0) / pd.Timedelta("1h"))
                    f[i:i + g["hours"]] *= np.exp(rng.normal(0, g["sd_load"]))
            dev = np.bincount(h.wy - FIRST_WY, l * (f - 1), minlength=len(YEARS))
            for k in {"CS-4": ["CS-4"], "CS-1": ["CS-1", "NP CS-1", "NP"], "PR-1": ["PR-1", "NP"]}[st]:
                ann[k] = ann[k] + dev
        A.append(ann); R.append(per)
        if (it + 1) % 100 == 0:
            print("  bootstrap", it + 1, flush=True)
    return A, R


def ci(v):
    return [float(a) for a in np.percentile(v, [2.5, 97.5])]


# ------------------------------------------------------------------ CHECKS
def lims_lab_check(w, lab):
    """Second line of evidence on the lab change, independent of the splits: TP at a given TSS
    in the station record before and after 1 July 2019 (CS-4 and PR-1, no effluent)."""
    import statsmodels.api as sm
    rows = []; edges = [5, 10, 20, 50, 100, 200, 500, 5000]
    for st in ("CS-4", "PR-1"):
        g = w[(w.station == st) & ~w.cens & (w.tss > edges[0])]
        t = np.log(g.tss.values / 50); B = (g.lab != "CSWA").values
        bins = pd.cut(g.tss, edges); D = [np.ones(len(g)), t, t ** 2, t ** 3]
        cats = list(bins.cat.categories)
        D += [(B & (bins == c).values) * 1.0 for c in cats]
        m = sm.OLS(np.log(g.tp.values), np.column_stack(D)).fit()
        for i, c in enumerate(cats):
            mid = float(g.tss[B & (bins == c).values].median())
            rows.append(dict(station=st, tss_range=f"{int(c.left)} to {int(c.right)}", tss_median=mid,
                             n=int((B & (bins == c).values).sum()), lims_gap=100 * (1 - np.exp(m.params[4 + i])),
                             lo=100 * (1 - np.exp(m.params[4 + i] + 1.96 * m.bse[4 + i])),
                             hi=100 * (1 - np.exp(m.params[4 + i] - 1.96 * m.bse[4 + i])),
                             split_gap=100 * (1 - np.exp(-float(lab(np.array([mid]))[0])))))
        # sampler change alone (Oct 2018 to Jun 2019, still the Authority lab)
        G = w[(w.station == st) & ~w.cens & (w.tss > edges[0]) & (w.lab == "CSWA")]
        t = np.log(G.tss.values / 50); late = (G.collected_est >= "2018-10-01").values * 1.0
        m = sm.OLS(np.log(G.tp.values), np.column_stack([np.ones(len(G)), t, t ** 2, t ** 3, late])).fit()
        rows.append(dict(station=st, tss_range="Oct 2018 to Jun 2019, same lab", tss_median=np.nan, n=int(late.sum()),
                         lims_gap=100 * (1 - np.exp(m.params[4])), lo=100 * (1 - np.exp(m.params[4] + 1.96 * m.bse[4])),
                         hi=100 * (1 - np.exp(m.params[4] - 1.96 * m.bse[4])), split_gap=0.0))
    return rows


def tss_change(w, H):
    """Same regression on TSS, which stayed in one laboratory: percent change, same flows."""
    z = w.copy(); z["tp"], z["cens"], z["eff_lb"] = z.tss, False, 0.0; out = {}
    for st in STATIONS:
        p, _ = fit_station(z[z.station == st], lambda s: np.zeros(len(s)))
        out[st] = float(pct(H[st].period(p, BASE), H[st].period(p, ASSESS)))
    return out


def scenarios(w, sp, H, Qf, out, off):
    """Percent change under other reasonable choices. Nothing here feeds the main result."""
    global SLOPE_GROUPS, LIMB_K, LIMB_H
    lab, none, res = lab_fit(sp), lab_fit(sp, "none"), []
    wy = H["CS-1"].wy

    def add(group, name, per):
        res.append(dict(group=group, name=name, **{k: [float(per[k][0]), float(per[k][1]), float(pct(*per[k]))]
                                                  for k in ("NP CS-1", "PR-1", "NP", "CS-4")}))
        print(f"  {name:62s}", {k: round(v[2], 1) for k, v in res[-1].items() if isinstance(v, list)}, flush=True)
    E = lambda **k: estimate(k.pop("w", w), k.pop("lab", lab), k.pop("H", H), off, **k)[2]
    # The bridge lets flow slope differ by period, as fitting each period alone would do.
    keep0, SLOPE_GROUPS = SLOPE_GROUPS, SEPARATE
    Hs = {s: Hourly(s, Qf, out) for s in STATIONS}
    add("bridge", "No adjustment for laboratory or sampler", E(lab=none, limb=False, H=Hs))
    add("bridge", "Laboratory adjusted only", E(limb=False, H=Hs))
    add("bridge", "Sampler timing adjusted only", E(lab=none, H=Hs))
    add("bridge", "Both adjusted", E(H=Hs))
    SLOPE_GROUPS = keep0
    add("bridge", "Both adjusted, one flow slope (reported result)", E())
    add("alt", "Laboratory factor the same at every TSS (fits splits poorly)", E(lab=lab_fit(sp, "constant")))
    add("alt", "Laboratory factor linear in TSS", E(lab=lab_fit(sp, "linear")))
    add("alt", "Laboratory factor levels off at high TSS", E(lab=lab_fit(sp, "saturating")))
    add("alt", "Limb effect allowed to differ before and after October 2018", E(extra="limb_by_period"))
    r = w[(w.h > 0) | (w.sample_type == "ROUTINE")]
    add("alt", "Rising-limb storm bottles only in all years, no limb term", E(w=r, limb=False))
    add("alt", "Same flows = baseline years only", E(keep=wy <= BASE[1]))
    add("alt", "Same flows = assessment years only", E(keep=wy >= ASSESS[0]))
    SLOPE_GROUPS = SEPARATE
    add("alt", "Flow slope allowed to differ by period", E(H=Hs))
    SLOPE_GROUPS = keep0
    k0 = LIMB_K, LIMB_H
    for LIMB_K, LIMB_H in ((8.0, 1), (5.0, 3)):
        w2 = add_flow_terms(w.drop(columns=["q", "qn"]), Qf, out)
        add("alt", f"Limb measured over {LIMB_H} hour" + ("s" if LIMB_H > 1 else ""),
            E(w=w2, H={s: Hourly(s, Qf, out) for s in STATIONS}))
    LIMB_K, LIMB_H = k0
    return res


def side_intervals(w, sp, H, Qf, out, gaps, off, share, n):
    """95 percent intervals for two bridge rows, and a test of one flow slope against three."""
    global SLOPE_GROUPS
    lab, none = lab_fit(sp), lab_fit(sp, "none")
    one = sum(fit_station(w[w.station == s], lab)[1] for s in STATIONS)
    keep0, SLOPE_GROUPS = SLOPE_GROUPS, SEPARATE
    Hs = {s: Hourly(s, Qf, out) for s in STATIONS}; res = {}
    three = sum(fit_station(w[w.station == s], lab)[1] for s in STATIONS)
    for name, kw in (("raw", dict(limb=False, unadjusted=True)), ("separate_slopes", {})):
        P0, _, _ = estimate(w, none if name == "raw" else lab, Hs, off, limb=kw.get("limb", True))
        _, R = bootstrap(w, sp, Hs, out, gaps, P0, share, n, **kw)
        res[name] = {k: ci([pct(*r[k]) for r in R]) for k in ("NP CS-1", "PR-1", "NP", "CS-4")}
    SLOPE_GROUPS = keep0
    from scipy.stats import chi2
    lr, df = 2 * (one - three), 2 * len(STATIONS)
    res["slope_test"] = dict(lr=float(lr), df=df, p=float(chi2.sf(lr, df)), aic_gain_of_one=float(2 * df - lr))
    return res


def recovery_test(w, sp, H, Hs, off, P, share, true_changes=(0.0, -20.0), n=200, seed=7):
    """Would this method have seen a 20 percent cut? Build artificial TP at the real sampling
    times with a known change in the assessment years, including the laboratory shortfall, then
    run the unadjusted (each period on its own) and adjusted analyses on it."""
    global SLOPE_GROUPS
    keep0 = SLOPE_GROUPS
    rng = np.random.default_rng(seed); lab, none = lab_fit(sp), lab_fit(sp, "none"); res = []
    resid_sd = float(np.std(np.log(sp.cswa / sp.bran) - lab(sp.tss.values)))
    for tc in true_changes:
        got = {"raw": [], "adj": []}
        for _ in range(n):
            z = w.copy()
            for st in ("CS-1", "PR-1"):
                i = (z.station == st).values; g = z[i]; p = P[st].copy(); ny = len(YEARS)
                a = p[:4].mean(); p[:ny] = a
                p[[y - FIRST_WY for y in range(ASSESS[0], ASSESS[1] + 1)]] += np.log(1 + tc / 100)
                k = len(p) - 3
                L = np.exp(design(g.x.values, g.h.values, g.doy.values, g.wy.values) @ p[:k]) * g.qn.values * K_RIVER
                ev = g.event_id.fillna("r" + g.index.to_series()).values; u, j = np.unique(ev, return_inverse=True)
                e = np.sqrt(share[st]) * rng.standard_normal(len(u))[j] + np.sqrt(1 - share[st]) * rng.standard_normal(len(g))
                tot = L * np.exp(e * np.exp(p[k] + p[k + 1] * g.x.values)) + g.eff_lb.values
                y = np.log(tot / (K_RIVER * g.q.values)) - np.where(g.lab == "CSWA", 0, lab(g.tss.values))
                lim = np.where(g.lab == "CSWA", 0.020, 0.025); c = np.exp(y)
                z.loc[i, "tp"] = np.maximum(c, lim); z.loc[i, "cens"] = c < lim
            sb = sp.copy(); sb["cswa"] = sb.bran * np.exp(lab(sb.tss.values) + rng.normal(0, resid_sd, len(sb)))
            for key, l, lm in (("raw", none, False), ("adj", lab_fit(sb), True)):
                t = [0.0, 0.0]; SLOPE_GROUPS = SEPARATE if key == "raw" else keep0
                for st in ("CS-1", "PR-1"):
                    q, _ = fit_station(z[z.station == st], l, lm)
                    for m, pp in enumerate((BASE, ASSESS)):
                        t[m] += (Hs if key == "raw" else H)[st].period(q, pp, limb=lm)
                SLOPE_GROUPS = keep0
                got[key].append(pct(*t))
        for key in got:
            res.append(dict(true=tc, method=key, mean=float(np.mean(got[key])), lo=ci(got[key])[0], hi=ci(got[key])[1], n=n))
            print("  recovery", res[-1], flush=True)
    return res


# ------------------------------------------------------------------ MAIN
def main():
    ap = argparse.ArgumentParser(); here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--inputs", default=os.path.join(here, "..", "..", "inputs"))
    ap.add_argument("--out", default=os.path.join(here, "..", "run"))
    ap.add_argument("--boot", type=int, default=2000); ap.add_argument("--sims", type=int, default=200)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    Q, w, o, sp = read_inputs(a.inputs)
    Qf, gaps = fill_gaps(Q)
    out = outfall_daily(o); off = out.lb.groupby(wyear(out.index)).sum().to_dict()
    w = add_flow_terms(w, Qf, out); H = {s: Hourly(s, Qf, out) for s in STATIONS}; lab = lab_fit(sp)
    P, ann, per = estimate(w, lab, H, off)
    share = {s: event_share(w[w.station == s], std_resid(w[w.station == s], lab, P[s])) for s in STATIONS}
    print("Point estimates", {k: (round(v[0]), round(v[1]), round(float(pct(*v)), 1)) for k, v in per.items()})
    A, R = bootstrap(w, sp, H, out, gaps, P, share, a.boot)
    chg = {k: np.array([pct(*r[k]) for r in R]) for k in per}
    res = dict(
        settings=dict(base=BASE, assess=ASSESS, years=YEARS, boot=a.boot, limb_k=LIMB_K, limb_h=LIMB_H, seed=SEED),
        annual={k: [dict(wy=y, lb=float(ann[k][i]), lo=ci([z[k][i] for z in A])[0], hi=ci([z[k][i] for z in A])[1])
                    for i, y in enumerate(YEARS)] for k in ann},
        simple_avg={k: [dict(lb=float(np.mean(ann[k][i])), ci=ci([np.mean(z[k][i]) for z in A]))
                        for i in (slice(BASE[0] - FIRST_WY, BASE[1] - FIRST_WY + 1),
                                  slice(ASSESS[0] - FIRST_WY, ASSESS[1] - FIRST_WY + 1))] for k in ann},
        period={k: dict(base=float(per[k][0]), base_ci=ci([r[k][0] for r in R]), assess=float(per[k][1]),
                        assess_ci=ci([r[k][1] for r in R]), change=float(pct(*per[k])), change_ci=ci(chg[k]))
                for k in per},
        share_20=float((chg["NP"] <= -20).mean()), share_drop=float((chg["NP"] < 0).mean()),
        control_adjusted=dict(
            change=float(100 * ((per["NP"][1] / per["NP"][0]) / (per["CS-4"][1] / per["CS-4"][0]) - 1)),
            ci=ci([100 * ((r["NP"][1] / r["NP"][0]) / (r["CS-4"][1] / r["CS-4"][0]) - 1) for r in R])),
        gaps=[{k: (str(v) if isinstance(v, pd.Timestamp) else v) for k, v in g.items() if k != "ix"} for g in gaps],
        filled=[[g["station"], str(t), float(Qf[g["station"]][t])] for g in gaps for t in g["ix"]],
        flow_mean={s: [float(Qf[s].values[H[s].wy == y].mean()) for y in YEARS] for s in STATIONS},
        coef={s: [float(v) for v in P[s]] for s in STATIONS}, event_share=share,
        counts=w.groupby(["station", "wy", "sample_type"]).size().unstack().reset_index().values.tolist(),
        n_samples=len(w), n_events=int(w.event_id.nunique()), n_censored=int(w.cens.sum()),
        lab_fit=[float(v) for v in np.polyfit(np.log(sp.tss), np.log(sp.cswa / sp.bran), 1)],
        lims_check=lims_lab_check(w, lab), tss_change=tss_change(w, H),
        rising=[[s, e, int(n), float(v)] for (s, e), (n, v) in
                w[w.event_id.notna()].assign(e=np.where(w[w.event_id.notna()].collected_est < "2018-10-01", "before", "after"))
                .groupby(["station", "e"]).h.agg(["size", lambda v: (v > 0).mean()]).iterrows()])
    res["boot_change"] = {k: [float(x) for x in chg[k]] for k in ("NP", "NP CS-1", "PR-1", "CS-4")}
    res["scenarios"] = scenarios(w, sp, H, Qf, out, off)
    res["side"] = side_intervals(w, sp, H, Qf, out, gaps, off, share, max(20, a.boot // 2))
    global SLOPE_GROUPS
    keep0, SLOPE_GROUPS = SLOPE_GROUPS, SEPARATE
    Hs = {s: Hourly(s, Qf, out) for s in STATIONS}; SLOPE_GROUPS = keep0
    res["recovery"] = recovery_test(w, sp, H, Hs, off, P, share, n=a.sims)
    with open(os.path.join(a.out, "results.json"), "w") as f:
        json.dump(res, f, indent=1)
    try:
        import make_workbook
        make_workbook.build(res, a.inputs, a.out)
    except ImportError:
        print("make_workbook.py not found: results.json written, no workbook")


if __name__ == "__main__":
    main()
```

## Cover\_Note.docx

[Open the file](output/Cover_Note.docx) · Word document, 38 KB

**To:** Charlotte Jensen, Stephen Jordan **Date:** October 2026

**Subject:** Nonpoint phosphorus goal, and what to fix before the EPD report is signed

**We did not meet the 20 percent goal.** Under the same flows, nonpoint phosphorus to the lake fell about 5.5 percent from 2014–2017 to 2022–2025 (95 percent confidence interval 1.3 to 9.7 percent). Twenty percent is outside that range. The plant upgrade did meet its goal: Outfall 001 went from 16,700 to 3,000 pounds a year, below the 4,500-pound goal.

**Why the 34 percent does not hold**

Run without adjustments, the data give a 35 percent drop, so this is probably how Marvin got his number, though I cannot confirm it without his files. Most of that drop comes from two changes in our own monitoring between the periods. In October 2018 the samplers went from filling bottles early in a storm, when phosphorus is highest, to filling them across the whole storm. In July 2019 river samples moved to Brannon, whose method misses more phosphorus the muddier the water.

| **Change in load, percent**     | **CS-1 nonpoint** | **PR-1** | **Nonpoint total** | **CS-4 (no projects)** |
|---------------------------------|-------------------|----------|--------------------|------------------------|
| No adjustment                   | −31.2             | −39.9    | −34.9              | −24.4                  |
| Sampler change adjusted only    | −17.1             | −24.9    | −20.4              | −9.6                   |
| Laboratory change adjusted only | −18.1             | −27.2    | −22.0              | −8.5                   |
| **Both adjusted (reported)**    | **−4.0**          | **−7.6** | **−5.5**           | **+0.6**               |

CS-4 is the giveaway. It sits above every project, yet the unadjusted data show it dropping 24 percent too. When I ran the unadjusted method on artificial data with no change in the creeks, it reported a 33 percent drop. The adjusted method reported almost none, and it found a true 20 percent cut when I put one in. Averaging the loads in Table 4-1 also shows a 34 percent drop, but that is mostly lower flow and is not the plan's test.

**Stephen, before you sign**

1.  **Correct the 34 percent with the Board before the reserve vote.** The plan (3.4) releases the stream restoration reserve only if the goal is met.

2.  **Section 4 now says the goal was not met** and commits the Authority to bring EPD a revised schedule within 12 months, as the plan requires. The maintenance-schedule sentence is gone.

3.  **Have Dwight Ford review the laboratory adjustment before the 23rd.** The result depends on it. With only the sampler adjusted, the drop reads about 20 percent, though CS-4 still drops 10. It also reverses his 2020 memo, which said no adjustment was needed. His splits passed on average, but only 9 of 63 were above 100 mg/L TSS, where roughly two-thirds or more of the load moves. Brannon read 8 to 35 percent low in those nine, and the station records show the same gap.

4.  **Earlier reports may need a note.** Any that used river phosphorus from July 2019 on without adjustment will understate it.

**Charlotte, the calls I made**

- Loads come from a regression on flow, season, year and rising or falling water, using 3,159 samples. Other reasonable choices gave drops of 4 to 8 percent. The least settled choice is one flow slope for all years. With a separate slope for each period the drop is 4.0 percent (interval: 11.6 percent drop to 4.0 percent rise), still short of 20, but CS-4 then rises 10 percent.

- I filled twelve flow gaps from the other gages. Hurricane Helene at CS-1 is tied to Richard’s 2,700 cfs peak.

- I no longer credit the decline to the 12 projects. Their modeled credits total 3,203 pounds a year, 8 percent of the baseline, so 20 percent was out of reach even if every project performs as modeled.

- I added confidence intervals, a CS-4 row in Table 4-2, and Section 4.3 on the two adjustments.

- To firm this up, split more storm samples above 100 mg/L TSS between Brannon and a lab running EPA 365.4. Our WRF lab still does.

## Section4\_Phosphorus\_Loads.docx

[Open the file](output/Section4_Phosphorus_Loads.docx) · Word document, 40 KB

Camp Shoals Water Authority \| 2026 Annual Watershed Report to Georgia EPD

#### 4. Phosphorus loads to Lake Corley

##### 4.1 Annual loads

Table 4-1 gives the total phosphorus (TP) load at each monitoring station and from Outfall 001 for water years 2014 through 2025. River loads were computed from hourly flow and 3,159 river samples using a regression of TP concentration on flow, season, water year and storm stage (rising or falling water), fitted separately at each station. Outfall 001 loads come from daily effluent flow and composite samples taken about three times a week.

**Table 4-1. Total phosphorus load, pounds per water year (95 percent confidence interval below each load)**

[TABLE]

Rounded to the nearest 100 pounds; nonpoint loads were computed before rounding. CS-4 lies within the CS-1 basin and is already counted at CS-1.

Twelve gaps in the flow record were filled from the other two gages. At CS-1 the storms of February 2016 and September 2024 (the remnants of Hurricane Helene) were scaled to peaks surveyed after the event. All river TP is reported on the basis of EPA Method 365.4; Section 4.3 explains the adjustment.

Loads rise and fall with rainfall. Combined flow at CS-1 and PR-1 averaged 18 percent less in water years 2022 through 2025 than in 2014 through 2017, and the plain average of the nonpoint loads is 34 percent lower. Most of that difference is less water, not less phosphorus under like conditions. Section 4.2 compares the two periods under the same flows.

##### 4.2 Progress since the baseline

**Table 4-2. Average annual load, baseline and assessment periods, compared under the same flows (95 percent confidence interval below each load)**

[TABLE]

Each period's phosphorus conditions were applied to the same flows, the full hourly record for water years 2014 through 2025. Outfall 001 does not depend on creek flow, so measured averages are shown. Changes were computed before rounding; negative values are reductions.

The WRF upgrade, in full service since April 2019, cut the effluent phosphorus load from 16,700 to 3,000 pounds a year, below the goal of 4,500 pounds. Every water year since 2020 has been below the goal. With nonpoint sources included, the phosphorus load reaching Lake Corley fell by 27.9 percent (95 percent confidence interval 25.2 to 30.8 percent), most of it from the upgrade.

The nonpoint goal has not been met. Nonpoint phosphorus reaching Lake Corley is estimated to have fallen by 5.5 percent since the baseline period (95 percent confidence interval 1.3 to 9.7 percent). The Watershed Protection Plan calls for a reduction of at least 20 percent, which is outside the interval.

Twelve stream restoration, detention retrofit and stormwater projects were completed between 2018 and 2021. Together they carry modeled credits of 3,203 pounds a year, about 8 percent of the baseline nonpoint load. The monitored change is in line with credits of that size, but it is too small for monitoring to separate the effect of the projects from other causes. Background station CS-4, upstream of all the projects, showed no change (+0.6 percent; 95 percent confidence interval −3.6 to +5.0).

As the Watershed Protection Plan requires when the goal is not met, the Authority will bring EPD a revised implementation schedule within 12 months of this report.

##### 4.3 Adjustments to the monitoring record

Two changes in the monitoring program fall between the baseline and assessment periods. Each lowers recorded phosphorus without any change in the creeks, so both were adjusted for.

**Laboratory method.** On 1 July 2019 river TP analysis moved from the Authority laboratory (EPA 365.4, block digestion) to Brannon Environmental (SM 4500-P J, persulfate digestion). Split samples from 2019 and 2020 show that the persulfate method recovers less of the phosphorus bound to sediment, and that the shortfall grows with total suspended solids (TSS). Results from Brannon were raised by a factor fitted to 63 split pairs: 5 percent at 10 mg/L TSS, 17 percent at 100 mg/L and 30 percent at 1,000 mg/L. The long-term record at CS-4 and PR-1 shows a shift of the same size at the same date.

**Storm sampling.** Through September 2018 the automatic samplers filled storm bottles during the first six hours of an event, and 90 percent of them were taken on rising water, when concentrations are highest. Since October 2018 bottles are spread over the whole event and 53 percent are taken on rising water. The regression includes a rising or falling term so that the two sets of samples can be compared.

Without these adjustments the same comparison would show a 35 percent drop in nonpoint load, but it would also show a 24 percent drop at CS-4, where no projects were built. The adjusted result stayed well short of 20 percent under every alternative form of the analysis tested (4 to 8 percent).

## TP\_loads\_WY2014-2025.xlsx

[Open the file](output/TP_loads_WY2014-2025.xlsx) · Excel workbook, 269 KB

**Sheet: Summary**

| Total phosphorus loads to Lake Corley, water years 2014 to 2025 |   |   |   |   |
|---|---|---|---|---|
| Nonpoint goal (20 percent cut, WY2014-2017 to WY2022-2025, same flows): NOT met. Estimated change -5.5 percent, 95 percent confidence interval -9.7 to -1.3 percent. Negative numbers are reductions. |   |   |   |   |
| Average annual TP load, same flows | Baseline WY2014-2017 (lb/yr) | Assessment WY2022-2025 (lb/yr) | Change (percent) | 95 percent confidence interval |
| Outfall 001 | 16683.4 | 3010.25 | -81.9566 | -82.5 to -81.4 |
| Nonpoint, Camp Shoals Creek (CS-1) | 23298.7 | 22367.1 | -3.9987 | -9.8 to +2.4 |
| Nonpoint, Pea Ridge Branch (PR-1) | 16890.3 | 15610.4 | -7.5778 | -11.7 to -3.2 |
| Nonpoint, total | 40189.1 | 37977.5 | -5.5029 | -9.7 to -1.3 |
| All sources to lake | 56872.5 | 40987.8 | -27.9304 | -30.8 to -25.2 |
| Background check: CS-4 (inside the CS-1 figure) | 10057.3 | 10118.3 | 0.6069 | -3.6 to +5.0 |
| What each sheet holds |   |   |   |   |
| Annual loads: loads with 95 percent intervals for every water year, station, the outfall and nonpoint. Actual flows. |   |   |   |   |
| Goal comparison: baseline against assessment under the same flows, set up as Plan section 3.3 requires. Also the plain averages, for reference. |   |   |   |   |
| 34 percent explained: the same comparison with and without the laboratory and sampler adjustments, and a test of the method on artificial data. |   |   |   |   |
| Other choices: the answer under other reasonable methods. |   |   |   |   |
| Laboratory: split samples, the factor fitted to them, and an independent check from the station record. |   |   |   |   |
| Flow gaps / Filled hours: every outage, how it was filled and the flows used. |   |   |   |   |
| Projects: modeled credits set beside the monitored change. |   |   |   |   |
| Model / Samples: regression coefficients and sample counts.   Charts: three figures.   Method and choices: method steps and judgment calls. |   |   |   |   |

**Sheet: Annual loads**

| Annual total phosphorus load, pounds per water year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Actual flows of each year, gaps filled, TP on the EPA 365.4 basis. Nonpoint = CS-1 + PR-1 - Outfall 001 (formula). Wet years carry more phosphorus, so these loads do not by themselves show progress. CS-4 lies inside the CS-1 basin: do not add it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Water year | CS-4 (background) |   |   | CS-1 |   |   | PR-1 |   |   | Outfall 001 |   |   | Nonpoint to lake |   |   |
|   | Load | 95% low | 95% high | Load | 95% low | 95% high | Load | 95% low | 95% high | Load | 95% low | 95% high | Load | 95% low | 95% high |
| 2014 | 8888.6 | 7567.9 | 10463.5 | 41447.2 | 38267.3 | 45176 | 15292 | 13184.3 | 17998.4 | 16684.5 | 15986.9 | 17348.8 | 40054.7 | 36083.9 | 44479.1 |
| 2015 | 8260.1 | 6914.4 | 10022.7 | 36518.2 | 34228.3 | 39251.4 | 14077.3 | 12187.3 | 16851.2 | 16614 | 15974.2 | 17279.6 | 33981.5 | 30856.3 | 37647.7 |
| 2016 | 16438.7 | 13041.1 | 20903 | 49061.4 | 43812.8 | 55434.9 | 35796.6 | 27715.2 | 47525.1 | 16593.5 | 16028.8 | 17165.6 | 68264.5 | 58003.7 | 81900.6 |
| 2017 | 6459.3 | 5763.7 | 7300.7 | 32969.8 | 31481.3 | 34596 | 9612.6 | 8639.1 | 10811 | 16841.7 | 16159.3 | 17575.1 | 25740.7 | 24011.7 | 27560.5 |
| 2018 | 13154 | 11245.4 | 15295.8 | 49542.1 | 46358.3 | 53303.8 | 21391.3 | 18231.5 | 25439.6 | 17197.7 | 16386 | 17998.9 | 53735.7 | 48917 | 59369.5 |
| 2019 | 13039.5 | 11201.2 | 15418 | 38083.9 | 34874.9 | 41794.1 | 21623.2 | 18553.2 | 25317.7 | 9872.5 | 8916.8 | 10936.5 | 49834.6 | 45155.3 | 54976.6 |
| 2020 | 9353.7 | 7741.8 | 11266.8 | 24404.3 | 22157.3 | 27054.5 | 15868.1 | 12969 | 20049.3 | 3187.2 | 3060.6 | 3312 | 37085.2 | 33048.7 | 41958 |
| 2021 | 12189.1 | 10161.8 | 14556.5 | 34990.5 | 30950.1 | 39331.2 | 18966.8 | 14696.7 | 27648.5 | 3179.5 | 2986.8 | 3386.6 | 50777.8 | 44512.5 | 60909.2 |
| 2022 | 9341.5 | 7522.3 | 11965.5 | 20549.2 | 18269.9 | 23340.5 | 13847.3 | 11174.3 | 17588.8 | 2935.5 | 2820.3 | 3049.4 | 31461 | 27771.8 | 36159.1 |
| 2023 | 5113.8 | 4622.9 | 5648.6 | 13512.1 | 12624.7 | 14431.3 | 7579.7 | 6669.3 | 8617.5 | 3038.9 | 2896.9 | 3190 | 18052.9 | 16617.3 | 19550.2 |
| 2024 | 7467.3 | 6071.8 | 9316.6 | 19430.3 | 16374.9 | 23790.5 | 9085.1 | 7389.1 | 11180.9 | 3059.5 | 2906.6 | 3212.7 | 25455.9 | 21917.4 | 30434.7 |
| 2025 | 9481.1 | 8039.4 | 11236.4 | 25480.3 | 22758.7 | 28569 | 12724.6 | 10705.2 | 15907.9 | 3007.1 | 2903.2 | 3110.5 | 35197.8 | 31649.8 | 39525.5 |
| Average WY2014-2017 | 10011.7 | 8874.89 | 11372.1 | 39999.2 | 38206.6 | 42077.6 | 18694.6 | 16315.8 | 22000.5 | 16683.4 | 16361 | 17019.2 | 42010.3 | 38687.3 | 45821.7 |
| Average WY2022-2025 | 7850.93 | 7054.56 | 8764.21 | 19743 | 18384.2 | 21346.6 | 10809.2 | 9697.6 | 12245.5 | 3010.25 | 2946.04 | 3078.01 | 27541.9 | 25649.6 | 29763.4 |

… (more columns in the original file)

**Sheet: Goal comparison**

| Baseline (WY2014-2017) against assessment (WY2022-2025), same flows |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Average annual load each period's phosphorus conditions would give over one set of flows: every hour of WY2014 to WY2025. Outfall 001 does not depend on creek flow, so its rows are the measured averages. Changes are formulas; intervals come from 2,000 bootstrap runs. |   |   |   |   |   |   |   |   |   |
| Source | Baseline lb/yr | 95% low | 95% high | Assessment lb/yr | 95% low | 95% high | Change, percent | 95% low | 95% high |
| Outfall 001 | 16683.4 | 16361 | 17019.2 | 3010.25 | 2946.04 | 3078.01 | -81.9566 | -82.4666 | -81.4035 |
| Nonpoint, Camp Shoals Creek (CS-1) | 23298.7 | 22014.2 | 24736.3 | 22367.1 | 21103.7 | 23679.6 | -3.9987 | -9.7869 | 2.3923 |
| Nonpoint, Pea Ridge Branch (PR-1) | 16890.3 | 15674.7 | 18247.5 | 15610.4 | 14465.3 | 16867.5 | -7.5778 | -11.7229 | -3.2266 |
| Nonpoint, total | 40189.1 | 38292.3 | 42184.4 | 37977.5 | 35986.8 | 40087.8 | -5.5029 | -9.6975 | -1.325 |
| All sources to lake | 56872.5 | 54926.8 | 58865.3 | 40987.8 | 39016.7 | 43087.4 | -27.9304 | -30.7718 | -25.1599 |
| Background check: CS-4 (inside the CS-1 figure) | 10057.3 | 9385.31 | 10774.4 | 10118.3 | 9382.2 | 10844.8 | 0.6069 | -3.6423 | 4.9503 |
| Test against the goal (Plan 3.3 d) |   |   |   |   |   |   |   |   |   |
| Nonpoint load allowed if the goal were met, lb/yr (80 percent of baseline) | 32151.2 |   |   |   |   |   |   |   |   |
| Estimated assessment load above that level, lb/yr | 5826.26 |   |   |   |   |   |   |   |   |
| Bootstrap runs with a cut of 20 percent or more, percent of runs | 0 |   |   |   |   |   |   |   |   |
| Goal met? | No |   |   |   |   |   |   |   |   |
| For reference: plain averages of the annual loads (not the Plan's test) |   |   |   |   |   |   |   |   |   |
| Nonpoint to lake | Baseline lb/yr |   |   | Assessment lb/yr |   |   | Change, percent |   |   |
| Nonpoint, plain average | 42010.3 |   |   | 27541.9 |   |   | -34.4402 |   |   |
| Mean flow, CS-1 plus PR-1, cfs | 183.864 |   |   | 151.107 |   |   | -17.8159 |   |   |
| The assessment years were drier. Most of the drop in the plain averages is less water, which is why the Plan calls for the same flows. |   |   |   |   |   |   |   |   |   |

**Sheet: 34 percent explained**

| Where a figure near 34 percent comes from |   |   |   |   |
|---|---|---|---|---|
| Percent change in load, baseline to assessment, same flows. Two monitoring changes fall between the periods: storm samplers moved from early-storm to whole-storm collection (October 2018) and river TP moved to a laboratory whose digestion recovers less sediment-bound phosphorus (July 2019). Both … |   |   |   |   |
| Treatment of the record | Nonpoint, CS-1 | Nonpoint, PR-1 | Nonpoint, total | CS-4 background (no projects) |
| No adjustment for laboratory or sampler | -31.1532 | -39.9017 | -34.9176 | -24.4217 |
| Laboratory adjusted only | -18.1167 | -27.1666 | -22.0124 | -8.4784 |
| Sampler timing adjusted only | -17.1425 | -24.8849 | -20.4245 | -9.5938 |
| Both adjusted | -0.7696 | -8.3389 | -3.9815 | 10.2896 |
| Both adjusted, one flow slope (reported result) | -3.9987 | -7.5778 | -5.5029 | 0.6069 |
| 95 percent interval, no adjustment | -37.1 to -25.6 | -45.1 to -33.3 | -39.7 to -30.4 | -30.6 to -17.3 |
| 95 percent interval, both adjusted, separate slopes | -10.3 to +7.7 | -17.5 to +2.6 | -11.6 to +4.0 | 0.0 to +22.6 |
| 95 percent interval, reported result | -9.8 to +2.4 | -11.7 to -3.2 | -9.7 to -1.3 | -3.6 to +5.0 |
| One slope or three? After both adjustments the data do not call for separate slopes (likelihood ratio 10.6 on 6 df, p = 0.10; AIC favors one by 1.4). |   |   |   |   |
| Test on artificial data |   |   |   |   |
| Artificial TP was built at the real sampling times with a known change in the creek, including the laboratory shortfall, and analyzed both ways (200 runs each). |   |   |   |   |
| Analysis | True change, nonpoint | Average answer | 95% low | 95% high |
| No adjustment | 0 | -33.0592 | -37.4482 | -28.4352 |
| Both adjusted (method used here) | 0 | -0.3453 | -3.6129 | 3.6936 |
| No adjustment | -20 | -46.2423 | -49.9709 | -42.6476 |
| Both adjusted (method used here) | -20 | -20.2699 | -23.1082 | -16.9059 |
| Share of storm bottles filled while flow was rising |   |   |   |   |
| Station | Before Oct 2018 | From Oct 2018 |   |   |
| CS-4 | 0.8384 | 0.5344 |   |   |
| CS-1 | 0.9748 | 0.5681 |   |   |
| PR-1 | 0.8791 | 0.4942 |   |   |

**Sheet: Other choices**

| The answer under other reasonable choices |   |   |   |   |
|---|---|---|---|---|
| Percent change in load, baseline to assessment. Every row keeps both adjustments in some form. No row reaches a 20 percent cut. |   |   |   |   |
| Choice | Nonpoint, CS-1 | Nonpoint, PR-1 | Nonpoint, total | CS-4 background |
| Reported result | -3.9987 | -7.5778 | -5.5029 | 0.6069 |
| Laboratory factor the same at every TSS (fits splits poorly) | -6.8092 | -8.1394 | -7.358 | 0.7293 |
| Laboratory factor linear in TSS | -6.8586 | -8.3246 | -7.4725 | 0.2297 |
| Laboratory factor levels off at high TSS | -3.8481 | -7.4893 | -5.3778 | 0.7252 |
| Limb effect allowed to differ before and after October 2018 | -4.8526 | -7.583 | -5.9941 | 0.6624 |
| Rising-limb storm bottles only in all years, no limb term | -7.3189 | -9.1726 | -8.116 | -1.376 |
| Same flows = baseline years only | -3.9987 | -7.5778 | -5.5876 | 0.6069 |
| Same flows = assessment years only | -3.9987 | -7.5778 | -5.4461 | 0.6069 |
| Flow slope allowed to differ by period | -0.7696 | -8.3389 | -3.9815 | 10.2896 |
| Limb measured over 1 hour | -4.299 | -7.7294 | -5.7425 | 0.0673 |
| Limb measured over 3 hours | -6.2611 | -8.5509 | -7.2161 | 0.1286 |
| Nonpoint change measured against CS-4 (reported result divided by the CS-4 change); 95 percent interval -10.8 to -1.4 |   |   | -6.0729 |   |
| TSS load, same regression. TSS never changed laboratory, so it is free of the digestion problem | -3.3645 | -8.7393 |   | 4.2288 |

**Sheet: Laboratory**

| Laboratory comparison: EPA 365.4 (Authority) and SM 4500-P J (Brannon) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Factor applied to every Brannon river result: exp(0.0458 x ln TSS - 0.0562), never below 1. Fitted to 63 pairs with both results above reporting limits. It raises TP by 5 percent at TSS 10 mg/L, 17 percent at 100 and 30 percent at 1,000. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coefficients | 0.0458 | -0.0562 | slope on ln TSS; intercept |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Station | Collected (EST) | Type | TSS mg/L | Authority TP mg/L | Brannon TP mg/L | Brannon below Authority, % | Factor from fit | Station record: TP at the same TSS, before and after 1 July 2019 | Median TSS | n after | Brannon lower by, % | 95% low | 95% high | Splits say, % |
| W1908-031 | CS-1 | 2019-08-21 09:15 | ROUTINE | 4.7 | 0.053 | 0.053 | 0 | 1.0147 | CS-4, TSS 5 to 10 | 7.85 | 48 | 2.081 | -2.4544 | 6.4156 | 3.7396 |
| W1907-013 | CS-1 | 2019-07-11 09:20 | ROUTINE | 4.7 | 0.058 | 0.059 | -1.7241 | 1.0147 | CS-4, TSS 10 to 20 | 14.75 | 80 | 5.6717 | 2.5119 | 8.7291 | 6.4795 |
| W1908-011 | CS-1 | 2019-08-08 08:30 | ROUTINE | 4.9 | 0.05 | 0.044 | 12 | 1.0167 | CS-4, TSS 20 to 50 | 33.7 | 100 | 9.1827 | 6.4239 | 11.8602 | 9.9513 |
| W1907-021 | CS-1 | 2019-07-24 11:25 | ROUTINE | 5.1 | 0.05 | 0.048 | 4 | 1.0185 | CS-4, TSS 50 to 100 | 68.4 | 77 | 12.8072 | 9.9345 | 15.5884 | 12.8229 |
| W1910-007 | CS-4 | 2019-10-30 08:15 | ROUTINE | 5.3 | 0.021 | 0.025 | below limit | 1.0203 | CS-4, TSS 100 to 200 | 140.5 | 84 | 15.7377 | 12.9359 | 18.4493 | 15.6492 |
| W1905-001 | CS-4 | 2019-05-01 12:10 | ROUTINE | 5.6 | 0.025 | 0.026 | -4 | 1.0229 | CS-4, TSS 200 to 500 | 296 | 65 | 16.394 | 13.1514 | 19.5155 | 18.4784 |
| W1912-025 | CS-1 | 2019-12-25 08:15 | ROUTINE | 6.7 | 0.046 | 0.046 | 0 | 1.0313 | CS-4, TSS 500 to 5000 | 791 | 37 | 21.48 | 16.8145 | 25.8838 | 22.0658 |
| W1907-011 | PR-1 | 2019-07-10 10:30 | ROUTINE | 6.9 | 0.034 | 0.032 | 5.8824 | 1.0327 | CS-4, Oct 2018 to Jun 2019, same lab |   | 56 | -1.0215 | -4.6788 | 2.508 | 0 |
| W1904-012 | PR-1 | 2019-04-16 08:05 | ROUTINE | 7 | 0.027 | 0.025 | 7.4074 | 1.0334 | PR-1, TSS 5 to 10 | 7.9 | 44 | 1.7865 | -3.0015 | 6.352 | 3.7675 |
| W1910-001 | PR-1 | 2019-10-01 09:30 | ROUTINE | 7 | 0.033 | 0.033 | 0 | 1.0334 | PR-1, TSS 10 to 20 | 13.25 | 76 | 8.1737 | 4.9106 | 11.3248 | 6.0192 |
| W2001-001 | CS-4 | 2020-01-07 12:40 | ROUTINE | 7.2 | 0.03 | 0.026 | 13.3333 | 1.0347 | PR-1, TSS 20 to 50 | 32.35 | 96 | 10.6103 | 7.7789 | 13.3548 | 9.7826 |
| W1905-004 | CS-1 | 2019-05-02 08:35 | ROUTINE | 7.2 | 0.041 | 0.044 | -7.3171 | 1.0347 | PR-1, TSS 50 to 100 | 72.9 | 97 | 13.5101 | 10.8992 | 16.0445 | 13.0769 |
| W1909-004 | PR-1 | 2019-09-17 13:45 | ROUTINE | 7.8 | 0.031 | 0.03 | 3.2258 | 1.0385 | PR-1, TSS 100 to 200 | 132 | 76 | 17.3562 | 14.5728 | 20.0489 | 15.4078 |
| W1905-002 | PR-1 | 2019-05-01 13:55 | ROUTINE | 7.9 | 0.028 | 0.028 | 0 | 1.0392 | PR-1, TSS 200 to 500 | 323 | 80 | 19.9813 | 17.1366 | 22.7283 | 18.8035 |
| W1910-009 | CS-1 | 2019-10-31 08:50 | ROUTINE | 8.1 | 0.054 | 0.063 | -16.6667 | 1.0403 | PR-1, TSS 500 to 5000 | 650 | 27 | 17.8647 | 13.1186 | 22.3515 | 21.3621 |
| W1912-024 | CS-4 | 2019-12-24 09:55 | ROUTINE | 8.2 | 0.022 | 0.025 | below limit | 1.0409 | PR-1, Oct 2018 to Jun 2019, same lab |   | 65 | 2.1702 | -1.2084 | 5.4361 | 0 |
| W1905-024 | CS-1 | 2019-05-16 09:50 | ROUTINE | 8.3 | 0.043 | 0.041 | 4.6512 | 1.0415 |   |   |   |   |   |   |   |
| W1911-002 | CS-1 | 2019-11-13 10:40 | ROUTINE | 8.5 | 0.052 | 0.05 | 3.8462 | 1.0426 | This check does not use the splits. It agrees with them in nearly every TSS range. The two 'same lab' rows show TP at a given TSS did not shift when the samplers changed, only when the laboratory did. |   |   |   |   |   |   |
| W1912-020 | CS-4 | 2019-12-10 08:25 | ROUTINE | 8.9 | 0.03 | 0.027 | 10 | 1.0448 |   |   |   |   |   |   |   |
| W1908-033 | CS-4 | 2019-08-21 12:35 | ROUTINE | 9.1 | 0.03 | 0.026 | 13.3333 | 1.0459 |   |   |   |   |   |   |   |
| W1904-001 | PR-1 | 2019-04-02 08:40 | ROUTINE | 9.4 | 0.026 | 0.026 | 0 | 1.0475 |   |   |   |   |   |   |   |
| W1908-032 | PR-1 | 2019-08-21 10:40 | ROUTINE | 9.4 | 0.034 | 0.031 | 8.8235 | 1.0475 |   |   |   |   |   |   |   |
| W1912-021 | PR-1 | 2019-12-10 10:55 | ROUTINE | 9.6 | 0.024 | 0.025 | below limit | 1.0485 |   |   |   |   |   |   |   |
| W1910-005 | CS-1 | 2019-10-16 08:40 | ROUTINE | 9.7 | 0.051 | 0.047 | 7.8431 | 1.049 |   |   |   |   |   |   |   |
| W1910-008 | PR-1 | 2019-10-30 12:55 | ROUTINE | 9.9 | 0.029 | 0.027 | 6.8966 | 1.0499 |   |   |   |   |   |   |   |
| W1903-003 | CS-1 | 2019-03-06 09:50 | ROUTINE | 10.2 | 0.069 | 0.07 | -1.4493 | 1.0514 |   |   |   |   |   |   |   |
| W2001-004 | PR-1 | 2020-01-21 08:55 | ROUTINE | 10.5 | 0.031 | 0.028 | 9.6774 | 1.0528 |   |   |   |   |   |   |   |
| W2002-003 | PR-1 | 2020-02-05 09:10 | ROUTINE | 10.7 | 0.029 | 0.026 | 10.3448 | 1.0537 |   |   |   |   |   |   |   |
| W1904-003 | CS-4 | 2019-04-03 11:45 | ROUTINE | 11 | 0.028 | 0.026 | 7.1429 | 1.055 |   |   |   |   |   |   |   |
| W1911-001 | CS-4 | 2019-11-12 10:35 | ROUTINE | 11.8 | 0.035 | 0.032 | 8.5714 | 1.0584 |   |   |   |   |   |   |   |
| W2001-006 | CS-4 | 2020-01-22 10:30 | ROUTINE | 11.8 | 0.031 | 0.03 | 3.2258 | 1.0584 |   |   |   |   |   |   |   |
| W1911-011 | CS-1 | 2019-11-28 09:55 | ROUTINE | 11.9 | 0.044 | 0.05 | -13.6364 | 1.0588 |   |   |   |   |   |   |   |
| W1906-014 | CS-4 | 2019-06-26 13:05 | ROUTINE | 12.1 | 0.037 | 0.033 | 10.8108 | 1.0596 |   |   |   |   |   |   |   |
| W1903-014 | PR-1 | 2019-03-20 08:45 | ROUTINE | 12.4 | 0.029 | 0.027 | 6.8966 | 1.0608 |   |   |   |   |   |   |   |
| W1908-009 | PR-1 | 2019-08-06 11:55 | ROUTINE | 12.8 | 0.04 | 0.036 | 10 | 1.0624 |   |   |   |   |   |   |   |
| W1904-002 | CS-1 | 2019-04-03 11:35 | ROUTINE | 13.3 | 0.087 | 0.076 | 12.6437 | 1.0642 |   |   |   |   |   |   |   |
| W1905-023 | PR-1 | 2019-05-14 10:45 | ROUTINE | 13.6 | 0.038 | 0.033 | 13.1579 | 1.0653 |   |   |   |   |   |   |   |
| W1903-002 | PR-1 | 2019-03-05 12:40 | ROUTINE | 13.7 | 0.031 | 0.028 | 9.6774 | 1.0657 |   |   |   |   |   |   |   |
| W1910-006 | CS-4 | 2019-10-16 08:40 | ROUTINE | 14.7 | 0.033 | 0.033 | 0 | 1.0691 |   |   |   |   |   |   |   |
| W1905-031 | PR-1 | 2019-05-29 11:40 | ROUTINE | 15.4 | 0.036 | 0.034 | 5.5556 | 1.0714 |   |   |   |   |   |   |   |
| W1903-015 | CS-1 | 2019-03-21 10:45 | ROUTINE | 16.2 | 0.078 | 0.071 | 8.9744 | 1.0739 |   |   |   |   |   |   |   |
| W2002-002 | CS-1 | 2020-02-05 08:30 | ROUTINE | 16.4 | 0.043 | 0.041 | 4.6512 | 1.0745 |   |   |   |   |   |   |   |
| W2002-001 | CS-4 | 2020-02-05 08:15 | ROUTINE | 17.6 | 0.042 | 0.042 | 0 | 1.078 |   |   |   |   |   |   |   |
| W1910-004 | PR-1 | 2019-10-15 10:35 | ROUTINE | 22.9 | 0.043 | 0.038 | 11.6279 | 1.091 |   |   |   |   |   |   |   |
| W1912-022 | CS-1 | 2019-12-11 13:45 | ROUTINE | 23.3 | 0.055 | 0.054 | 1.8182 | 1.0919 |   |   |   |   |   |   |   |
| W2001-002 | PR-1 | 2020-01-08 12:10 | ROUTINE | 27.9 | 0.056 | 0.047 | 16.0714 | 1.1009 |   |   |   |   |   |   |   |
| W1910-003 | CS-1 | 2019-10-03 09:45 | ROUTINE | 29.2 | 0.067 | 0.059 | 11.9403 | 1.1032 |   |   |   |   |   |   |   |
| W2001-003 | CS-1 | 2020-01-09 13:55 | ROUTINE | 32 | 0.059 | 0.056 | 5.0847 | 1.1079 |   |   |   |   |   |   |   |
| W1907-010 | CS-1 | 2019-07-07 03:30 | STORM | 42.7 | 0.077 | 0.065 | 15.5844 | 1.1226 |   |   |   |   |   |   |   |
| W1909-001 | CS-4 | 2019-09-04 08:30 | ROUTINE | 46.2 | 0.082 | 0.073 | 10.9756 | 1.1267 |   |   |   |   |   |   |   |
| W1907-019 | CS-4 | 2019-07-23 11:20 | ROUTINE | 55.6 | 0.077 | 0.078 | -1.2987 | 1.1363 |   |   |   |   |   |   |   |
| W1906-013 | PR-1 | 2019-06-26 08:25 | ROUTINE | 67.4 | 0.089 | 0.073 | 17.9775 | 1.1463 |   |   |   |   |   |   |   |
| W1912-011 | CS-1 | 2019-12-01 13:40 | STORM | 70.8 | 0.116 | 0.098 | 15.5172 | 1.1489 |   |   |   |   |   |   |   |
| W1912-019 | PR-1 | 2019-12-06 10:55 | STORM | 78.6 | 0.105 | 0.095 | 9.5238 | 1.1544 |   |   |   |   |   |   |   |
| W2002-030 | PR-1 | 2020-02-13 04:00 | STORM | 78.9 | 0.106 | 0.094 | 11.3208 | 1.1546 |   |   |   |   |   |   |   |
| W1909-007 | CS-1 | 2019-09-18 12:35 | ROUTINE | 81.5 | 0.121 | 0.102 | 15.7025 | 1.1563 |   |   |   |   |   |   |   |

… (10 more rows in the original file)

**Sheet: Flow gaps**

| Hours with no flow record and how they were filled |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Regression of ln flow on the other two gages (lagged up to 8 hours, weighted to high flow), tied to the record at both edges of the gap. Where Field Services has a surveyed peak, the storm was scaled to it. Error was found by blanking intact storms or dry spells and refilling them. |   |   |   |   |   |   |   |   |   |
| Station | Start (EST) | End (EST) | Hours | Mean cfs used | Peak cfs from regression | Peak cfs used | Error in volume, 1 sd | Error in load, 1 sd | Method |
| CS-4 | 2017-01-24 13:00 | 2017-01-26 10:00 | 45 | 29.79 | 30.823 | 30.823 | 0.0381 | 0.0642 | Regression on other two gages |
| CS-4 | 2018-11-30 03:00 | 2018-12-01 16:00 | 37 | 497.745 | 1340.7 | 1340.7 | 0.1 | 0.1799 | Regression on other two gages |
| CS-4 | 2023-06-12 09:00 | 2023-06-13 14:00 | 29 | 20.5929 | 21.9012 | 21.9012 | 0.0381 | 0.0642 | Regression on other two gages |
| CS-1 | 2014-07-08 11:00 | 2014-07-10 09:00 | 46 | 49.1931 | 59.2104 | 59.2104 | 0.0256 | 0.0447 | Regression on other two gages |
| CS-1 | 2016-02-26 02:00 | 2016-03-01 14:00 | 108 | 619.441 | 2615.26 | 2500 | 0.1066 | 0.2101 | Regression, peak set to 2,500 cfs |
| CS-1 | 2018-05-21 09:00 | 2018-05-22 15:00 | 30 | 170.757 | 279.183 | 279.183 | 0.0256 | 0.0447 | Regression on other two gages |
| CS-1 | 2021-10-13 10:00 | 2021-10-15 13:00 | 51 | 51.6014 | 221.457 | 221.457 | 0.0256 | 0.0447 | Regression on other two gages |
| CS-1 | 2024-09-26 19:00 | 2024-10-01 10:00 | 111 | 718.756 | 2764.21 | 2700 | 0.1066 | 0.2101 | Regression, peak set to 2,700 cfs |
| PR-1 | 2015-06-16 08:00 | 2015-06-19 12:00 | 76 | 22.0418 | 36.8052 | 36.8052 | 0.024 | 0.0428 | Regression on other two gages |
| PR-1 | 2019-08-05 10:00 | 2019-08-07 09:00 | 47 | 26.4071 | 32.1257 | 32.1257 | 0.024 | 0.0428 | Regression on other two gages |
| PR-1 | 2021-02-19 22:00 | 2021-02-23 11:00 | 85 | 762.005 | 2127.13 | 2127.13 | 0.1863 | 0.3703 | Regression on other two gages |
| PR-1 | 2025-02-21 12:00 | 2025-02-24 15:00 | 75 | 385.541 | 1454.25 | 1454.25 | 0.1863 | 0.3703 | Regression on other two gages |

**Sheet: Filled hours**

| Flow used for each missing hour |   |   |
|---|---|---|
| Hourly mean, start of hour, EST. Estimated values, not approved record. |   |   |
| Station | Hour (EST) | Flow cfs |
| CS-4 | 2017-01-24 13:00 | 30.0694 |
| CS-4 | 2017-01-24 14:00 | 30.2875 |
| CS-4 | 2017-01-24 15:00 | 30.7088 |
| CS-4 | 2017-01-24 16:00 | 30.5284 |
| CS-4 | 2017-01-24 17:00 | 29.8176 |
| CS-4 | 2017-01-24 18:00 | 29.4236 |
| CS-4 | 2017-01-24 19:00 | 29.1757 |
| CS-4 | 2017-01-24 20:00 | 28.48 |
| CS-4 | 2017-01-24 21:00 | 29.5394 |
| CS-4 | 2017-01-24 22:00 | 28.7856 |
| CS-4 | 2017-01-24 23:00 | 29.2201 |
| CS-4 | 2017-01-25 00:00 | 30.6997 |
| CS-4 | 2017-01-25 01:00 | 30.4822 |
| CS-4 | 2017-01-25 02:00 | 30.36 |
| CS-4 | 2017-01-25 03:00 | 30.3881 |
| CS-4 | 2017-01-25 04:00 | 29.6666 |
| CS-4 | 2017-01-25 05:00 | 30.823 |
| CS-4 | 2017-01-25 06:00 | 30.2438 |
| CS-4 | 2017-01-25 07:00 | 30.2289 |
| CS-4 | 2017-01-25 08:00 | 30.3622 |
| CS-4 | 2017-01-25 09:00 | 29.9436 |
| CS-4 | 2017-01-25 10:00 | 30.1567 |
| CS-4 | 2017-01-25 11:00 | 29.9946 |
| CS-4 | 2017-01-25 12:00 | 29.9319 |
| CS-4 | 2017-01-25 13:00 | 30.1995 |
| CS-4 | 2017-01-25 14:00 | 29.777 |
| CS-4 | 2017-01-25 15:00 | 29.4381 |
| CS-4 | 2017-01-25 16:00 | 29.5546 |
| CS-4 | 2017-01-25 17:00 | 30.2711 |
| CS-4 | 2017-01-25 18:00 | 30.6297 |
| CS-4 | 2017-01-25 19:00 | 30.2652 |
| CS-4 | 2017-01-25 20:00 | 30.2413 |
| CS-4 | 2017-01-25 21:00 | 29.9893 |
| CS-4 | 2017-01-25 22:00 | 29.8728 |
| CS-4 | 2017-01-25 23:00 | 30.228 |
| CS-4 | 2017-01-26 00:00 | 29.8334 |
| CS-4 | 2017-01-26 01:00 | 30.2788 |
| CS-4 | 2017-01-26 02:00 | 29.6971 |
| CS-4 | 2017-01-26 03:00 | 28.8391 |
| CS-4 | 2017-01-26 04:00 | 29.233 |
| CS-4 | 2017-01-26 05:00 | 28.5373 |
| CS-4 | 2017-01-26 06:00 | 28.9234 |
| CS-4 | 2017-01-26 07:00 | 29.1079 |
| CS-4 | 2017-01-26 08:00 | 28.2378 |
| CS-4 | 2017-01-26 09:00 | 28.077 |
| CS-4 | 2018-11-30 03:00 | 399.941 |
| CS-4 | 2018-11-30 04:00 | 387.44 |
| CS-4 | 2018-11-30 05:00 | 439.115 |
| CS-4 | 2018-11-30 06:00 | 607.19 |
| CS-4 | 2018-11-30 07:00 | 762.758 |
| CS-4 | 2018-11-30 08:00 | 915.105 |
| CS-4 | 2018-11-30 09:00 | 975.174 |
| CS-4 | 2018-11-30 10:00 | 1068.54 |
| CS-4 | 2018-11-30 11:00 | 1251.31 |
| CS-4 | 2018-11-30 12:00 | 1340.7 |
| CS-4 | 2018-11-30 13:00 | 1312.98 |
| CS-4 | 2018-11-30 14:00 | 1211.66 |

… (683 more rows in the original file)

**Sheet: Projects**

| Modeled project credits beside the monitored change |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Credits are planning figures from the Watershed Project Inventory and do not replace monitoring (Plan 5.2). Even at full credit the projects add up to well under 20 percent of baseline. |   |   |   |   |   |   |   |
| Basin | Projects | Modeled credit lb/yr | Baseline nonpoint lb/yr | Credit as % of baseline | Monitored change lb/yr | Monitored change, % | 95 percent interval, % |
| Camp Shoals Creek, CS-4 to CS-1 | 4 | 870 | 23298.7 | 3.7341 | -931.64 | -3.9987 | -9.8 to +2.4 |
| Pea Ridge Branch | 8 | 2333 | 16890.3 | 13.8126 | -1279.91 | -7.5778 | -11.7 to -3.2 |
| Both | 12 | 3203 | 40189.1 | 7.9698 | -2211.55 | -5.5029 | -9.7 to -1.3 |
| A 20 percent cut would be |   | 8037.81 |   |   |   |   |   |

**Sheet: Model**

| Regression coefficients |   |   |   |
|---|---|---|---|
| ln TP = water-year term + flow terms + season + limb terms. x = ln(flow/100 cfs), without plant effluent at CS-1. limb = tanh(3 x ln(flow now / flow 2 hours earlier)): +1 rising, -1 falling. At CS-1 the model is for nonpoint TP and the outfall load is added. sd of ln TP = exp(s0 + s1 x). |   |   |   |
| Term | CS-4 | CS-1 nonpoint | PR-1 |
| Water year 2014 | -2.547 | -3.0609 | -2.6892 |
| Water year 2015 | -2.6195 | -3.1788 | -2.7051 |
| Water year 2016 | -2.5532 | -3.1926 | -2.7121 |
| Water year 2017 | -2.5344 | -3.1804 | -2.7424 |
| Water year 2018 | -2.5899 | -3.1784 | -2.7488 |
| Water year 2019 | -2.6207 | -3.201 | -2.7048 |
| Water year 2020 | -2.5466 | -3.1675 | -2.7502 |
| Water year 2021 | -2.626 | -3.174 | -2.811 |
| Water year 2022 | -2.5325 | -3.1999 | -2.8144 |
| Water year 2023 | -2.5766 | -3.242 | -2.7692 |
| Water year 2024 | -2.5607 | -3.1961 | -2.7863 |
| Water year 2025 | -2.5584 | -3.135 | -2.794 |
| x (flow slope) | 0.7507 | 0.5832 | 0.7618 |
| x squared | 0.0558 | 0.1116 | 0.0787 |
| x cubed | -0.0172 | -0.0206 | -0.0209 |
| sin(2 pi day/365.25) | -0.0591 | -0.0802 | -0.0754 |
| cos(2 pi day/365.25) | -0.1433 | -0.1579 | -0.1464 |
| limb | 0.2713 | 0.2434 | 0.2828 |
| limb times x | 0.0784 | 0.0376 | 0.0406 |
| s0 | -1.349 | -1.5179 | -1.4209 |
| s1 | 0.2266 | 0.148 | 0.2302 |
| s2: ln sd of outfall part (CS-1 only) |   | -2.253 |   |
| Share of scatter common to a whole storm | 0.2037 | 0.1796 | 0.2622 |

**Sheet: Samples**

| River TP samples used |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 3,159 samples: routine grabs and storm bottles from 433 storm events. Field duplicates and blanks are left out. 92 results below the reporting limit are treated as below it, not as the limit. |   |   |   |   |   |   |   |
| Water year | CS-4 routine | CS-4 storm | CS-1 routine | CS-1 storm | PR-1 routine | PR-1 storm | Total |
| 2014 | 26 | 69 | 26 | 57 | 26 | 59 | 263 |
| 2015 | 25 | 60 | 26 | 68 | 24 | 52 | 255 |
| 2016 | 25 | 66 | 26 | 60 | 24 | 70 | 271 |
| 2017 | 25 | 72 | 24 | 64 | 26 | 65 | 276 |
| 2018 | 25 | 61 | 25 | 69 | 24 | 60 | 264 |
| 2019 | 25 | 56 | 25 | 62 | 26 | 65 | 259 |
| 2020 | 26 | 66 | 25 | 57 | 24 | 67 | 265 |
| 2021 | 26 | 64 | 27 | 54 | 26 | 54 | 251 |
| 2022 | 26 | 64 | 25 | 51 | 25 | 53 | 244 |
| 2023 | 23 | 60 | 23 | 71 | 25 | 67 | 269 |
| 2024 | 25 | 63 | 25 | 69 | 25 | 62 | 269 |
| 2025 | 26 | 63 | 26 | 69 | 26 | 63 | 273 |
| Total | 303 | 764 | 303 | 751 | 301 | 737 | 3159 |

**Sheet: Charts**

- Charts
- 1. Change by basin, as recorded and after adjustment.   2. How far Brannon TP falls below the Authority laboratory.   3. Annual loads.

… (1 more sheets in the original file: Method and choices)
