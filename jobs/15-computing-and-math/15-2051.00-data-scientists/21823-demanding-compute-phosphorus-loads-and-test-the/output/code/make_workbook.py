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
