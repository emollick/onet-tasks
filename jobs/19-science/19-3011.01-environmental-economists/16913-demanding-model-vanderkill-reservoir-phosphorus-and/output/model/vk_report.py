"""Charts and results workbook, written from the results of run_all.py."""
import os, textwrap
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as CL
from vk_slates import ASSUME, FY
from vk_fit import PN, PRIOR

NAVY, TEAL, RED, GREY, AMB = "#1F3A5F", "#2A7F8E", "#B5402E", "#8A8F98", "#C98A1B"


def _style():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.titlesize": 8.5, "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.edgecolor": "#666",
                         "xtick.color": "#444", "ytick.color": "#444"})


def charts(R, out):
    _style()
    fig, ax = plt.subplots(1, 2, figsize=(6.9, 2.55))
    a, fa = ax[0], R["fa"]
    a.axhline(35, color=RED, lw=1, ls="--"); a.text(1989, 35.5, "Health Department limit, 35", color=RED, fontsize=7)
    a.plot(fa.index, fa.model, color=NAVY, lw=1.5, label="Model"); a.plot(fa.index, fa.observed, "o", ms=3, color=AMB, label="Record")
    a.set_ylim(0, 39); a.set_title("Annual mean phosphorus, µg/L"); a.legend(frameon=False, loc="lower right", ncol=2, fontsize=7.5)
    a, c = ax[1], R["crit"]
    a.fill_between(c.index, c.crit_p5, c.crit_p95, color=TEAL, alpha=.18, lw=0)
    a.plot(c.index, c.critical, color=TEAL, lw=1.8); a.plot(c.index, c.average_year_load, color=RED, lw=1.8)
    a.text(1996, 1765, "Tipping load", color=TEAL, fontsize=7.5); a.text(2004, 1170, "Average-year load", color=RED, fontsize=7.5)
    a.set_ylim(900, 1900); a.set_title("Phosphorus coming in, kg a year"); a.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")
    fig.tight_layout(w_pad=2); fig.savefig(os.path.join(out, "fig1_fit_and_tipping_load.png"), dpi=220); plt.close(fig)

    fig, ax = plt.subplots(1, 2, figsize=(6.9, 2.65))
    a = ax[0]; t = R["tip"]["2012 repeated in 2026, loads held at today's"]; u = R["tip"]["no wet year"]
    y = np.arange(2026, 2026 + len(t["P"])); k = y <= 2050
    a.axhline(35, color=RED, lw=1, ls="--")
    a.fill_between(y[k], t["lo"][k], t["hi"][k], color=NAVY, alpha=.15, lw=0); a.plot(y[k], t["P"][k], color=NAVY, lw=1.8)
    a.plot(y[k], u["P"][k], color=GREY, lw=1.4)
    a.text(2030.5, 46.5, "If 2012's flows came in 2026", color=NAVY, fontsize=7.5); a.text(2038.5, 26.2, "Average years only", color=GREY, fontsize=7.5)
    a.set_ylim(0, 58); a.set_xticks(range(2026, 2051, 6)); a.set_title("Goes over, then comes back: annual µg/L")
    a = ax[1]; cum = R["cum"] * 100
    cols = {"A": GREY, "B": AMB, "C": "#7A5AA6", "D": "#5C9E4A", "E": TEAL, "F": "#A0522D", "G": RED}
    ends = {s: cum[s].iloc[-1] for s in cols}; pos, last = {}, -99
    for s in sorted(ends, key=ends.get):
        pos[s] = max(ends[s], last + 6.2); last = pos[s]
    for s, col in cols.items():
        a.plot(cum.index, cum[s], color=col, lw=2.4 if s == "G" else 1.3, zorder=5 if s == "G" else 2)
        a.text(2067, pos[s], s, color=col, fontsize=8, fontweight="bold", va="center")
    a.set_xlim(2027, 2069); a.set_ylim(0, 104); a.set_title("Chance a DAF order has been issued, %")
    fig.tight_layout(w_pad=2); fig.savefig(os.path.join(out, "fig2_recovery_and_order_risk.png"), dpi=220); plt.close(fig)


# ---------------------------------------------------------------- workbook
HEAD = PatternFill("solid", fgColor="1F3A5F"); PICK = PatternFill("solid", fgColor="FBE9D9"); NOTE = Font(name="Calibri", size=10, italic=True, color="555555")
THIN = Side(style="thin", color="D0D4DA")


class Sheet:
    def __init__(s, wb, name, title, note=None, widths=()):
        s.ws = wb.create_sheet(name); s.r = 1
        s.ws.sheet_view.showGridLines = False
        s.ws.cell(1, 1, title).font = Font(name="Calibri", size=14, bold=True, color="1F3A5F"); s.r = 2
        for n in ([note] if isinstance(note, str) else note or []):
            s.ws.cell(s.r, 1, n).font = NOTE; s.r += 1
        s.r += 1
        for i, w in enumerate(widths): s.ws.column_dimensions[CL(i + 1)].width = w

    def sub(s, text):
        s.r += 1; s.ws.cell(s.r, 1, text).font = Font(name="Calibri", size=12, bold=True, color="1F3A5F"); s.r += 1

    def table(s, head, rows, fmts=(), freeze=False, pick=None, wrap=()):
        for j, h in enumerate(head):
            c = s.ws.cell(s.r, j + 1, h); c.font = Font(name="Calibri", bold=True, color="FFFFFF"); c.fill = HEAD
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if j == 0 or j in wrap else "center")
        w_ = lambda j: max(6, (s.ws.column_dimensions[CL(j + 1)].width or 10) - 1.5)
        s.ws.row_dimensions[s.r].height = 4 + 14 * max(len(textwrap.wrap(str(h), int(w_(j)))) or 1 for j, h in enumerate(head))
        s.r += 1; top = s.r
        if freeze: s.ws.freeze_panes = s.ws.cell(s.r, 2)
        for row in rows:
            for j, v in enumerate(row):
                if isinstance(v, (np.floating, np.integer)): v = v.item()
                if isinstance(v, float) and np.isnan(v): v = "none"
                c = s.ws.cell(s.r, j + 1, v); c.border = Border(bottom=THIN); c.font = Font(name="Calibri")
                c.alignment = Alignment(vertical="top", wrap_text=j in wrap, horizontal="center" if isinstance(v, str) and (v.startswith("=IF(") or v in ("Yes", "No", "not dated")) else "left" if isinstance(v, str) and not v.startswith("=") else None,
                                        indent=1 if j and isinstance(v, str) and not v.startswith("=") else 0)
                if j < len(fmts) and fmts[j] and not (isinstance(v, str) and not v.startswith("=")): c.number_format = fmts[j]
                if pick is not None and row[0] == pick: c.fill = PICK; c.font = Font(name="Calibri", bold=True)
            s.r += 1
        s.r += 1
        return top, s.r - 2


def workbook(R, path):
    wb = Workbook(); wb.remove(wb.active)
    res, N = R["res"], R["N"]; D = R["D"]; now = R["now"]
    rr = 1.073 / 1.0235 - 1
    names = list(res)
    # ---- slates
    s = Sheet(wb, "Slates", "Comparison of slates", [
        "Present cost 2027-2066 in million 2026 dollars, discounted to 2026 (FS-14). Expected values over " + f"{N:,} simulated futures; every slate meets the same futures.",
        "Alum is priced at Northfield Alternate 1 (buffered, $44/kg Al) on the sediment phosphorus the model has at placement. Tinted row: the recommended slate."],
        (10, 52, 10, 10, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 12, 12, 12))
    s.ws.cell(s.r, 1, "Limit"); s.ws.cell(s.r, 2, "Envelope 2028-2032, $M (file 11)"); lim = f"$C${s.r}"; s.ws.cell(s.r, 3, 14.0).number_format = "0.0"; s.r += 2
    top = s.r + 1; rows = []; gi = top + names.index("G")
    for i, k in enumerate(names):
        r, n = res[k], top + i; p = r["parts"]
        rows.append([k, r["label"], r["p2035"], r["p2066"], f"=SUM(I{n}:P{n})", f"=E{n}-E${gi}", r["cap2832"], "not dated" if k.startswith("W") else f'=IF(G{n}<={lim},"Yes","No")',
                     p["treatment"], p["tilford"], p["alum"], p["oxygenation"], p["farm"], p["daf_capital"], p["interim"], p["daf_running"], r["pv5"], r["pv95"]])
    s.table(["Slate", "Works", "DAF order by end 2035", "DAF order by end 2066", "Expected present cost", "More than G", "Capital 2028-2032", "Within limit?",
             "Ordinary treatment", "Tilford", "Alum", "Oxygenation", "Farm programme", "DAF capital", "DAF interim", "DAF running", "Present cost, 5th pct", "Present cost, 95th pct"],
            rows, [None, None, "0.0%", "0.0%"] + ["0.0"] * 2 + ["0.0"] + [None] + ["0.0"] * 10, pick="G", wrap=(1,))
    for n in ["Capital 2028-2032 is the filed amount, in futures where no order cancels it. W25 and W30 show the average spent, because the alum date is not fixed; they cannot be filed as dated works.",
              "DAF capital, interim and running costs are weighted by the chance and date of an order. DAF capital sits outside the envelope (file 02).",
              f"Simulation error on an expected cost is about {max(r['epv_se'] for r in res.values()):.2f}; on the difference from G, see below. Probabilities are good to about 0.4 points.",
              "No slate includes permits and monitoring. Northfield's quote excludes them and no file prices them."]:
        s.ws.cell(s.r, 1, n).font = NOTE; s.r += 1
    s.sub("Difference from G in the same futures, $M")
    s.table(["Slate", "Works", "Mean difference", "Simulation error"], [[k, res[k]["label"], v[0], v[1]] for k, v in R["paired"].items() if k != "G"], [None, None, "0.00", "0.00"], wrap=(1,))
    s.sub("Alum cost at placement and the envelope, $M")
    s.table(["Slate", "Works", "Planned, 2028-2032", "95th percentile", "Planned, 2033-2037"], [[k, res[k]["label"], res[k]["cap2832"], res[k]["cap2832_p95"], res[k]["cap3337"]] for k in names if not k.startswith("W")], [None, None, "0.00", "0.00", "0.00"], wrap=(1,))
    s.sub("Mean sediment stock at year end under each slate, g/m2, and share of futures above 35 ug/L")
    yy = [2027, 2028, 2030, 2031, 2035, 2040, 2050, 2066]
    s.table(["Slate", "Works"] + [f"M {y}" for y in yy] + [f"Over 35, {y}" for y in (2030, 2035, 2050)], [[k, res[k]["label"]] + [R["trace"][k]["Mm"][y - 2026] for y in yy] + [R["trace"][k]["over"][y - 2026] for y in (2030, 2035, 2050)] for k in names], [None, None] + ["0.00"] * 8 + ["0.0%"] * 3, pick="G", wrap=(1,))
    # ---- capital by year
    s = Sheet(wb, "Capital by year", "Filed capital by year, million 2026 dollars", "Excludes the farm programme (operating expense) and DAF (compliance capital). Cost in the year it is spent.", (10, 52) + (9,) * 12)
    yrs = list(range(2028, 2038)); top = s.r + 1
    s.table(["Slate", "Works"] + yrs + ["2028-2032", "2033-2037"],
            [[k, res[k]["label"]] + [res[k]["capyr"][y] for y in yrs] + [f"=SUM(C{top+i}:G{top+i})", f"=SUM(H{top+i}:L{top+i})"] for i, k in enumerate([n for n in names if not n.startswith("W")])],
            [None, None] + ["0.00"] * 12, pick="G", wrap=(1,))
    # ---- risk by year
    s = Sheet(wb, "DAF risk by year", "Chance that a DAF order has been issued by the end of each year", "The order comes on the second of two calendar years with a measured mean above 35 ug/L.", (10,) + (9,) * 17)
    s.table(["Year"] + names, [[y] + list(v) for y, v in zip(R["cum"].index, R["cum"].values)], [None] + ["0.0%"] * len(names), freeze=True)
    # ---- fitted values
    s = Sheet(wb, "Fitted values", "Fitted values of the model in SWS-26-041", f"Bayesian fit to {len(R['fm'])} month means of volume-weighted phosphorus and three sediment surveys, 1989-2025. 12,000 posterior draws.", (9, 60, 16, 24, 11, 11, 11))
    dr = R["post"]; pq = np.quantile(dr, [.5, .05, .95], axis=0)
    mean = {"s": ("Net settling rate", "per year", "none (positive)"), "m": ("Water phosphorus at which release reaches half its maximum", "ug/L", "flat, 25 to 60"),
            "q": ("Steepness of the release curve", "-", "flat, 2 to 20"), "M0": ("Mobile sediment phosphorus, start of 1989", "g/m2", "flat, 1 to 6"),
            "r": ("Share of M released in a fully anoxic year", "per year", "0.24 +/- 0.015"), "phi": ("Share of settled phosphorus joining the mobile pool", "-", "0.72 +/- 0.04"),
            "b": ("Burial below 10 cm", "per year", "0.035 +/- 0.004"), "P0": ("Water phosphorus, start of 1989", "ug/L", "flat, 8 to 22"),
            "g": ("Multiplier on grab-sample loads, 1989-2004", "-", f"{D['li']['ratio']:.3f} +/- {D['li']['se']:.3f}")}
    rows = [[k, *mean[k], *pq[:, i]] for i, k in enumerate(PN)]
    s.table(["Term", "Meaning", "Unit", "Information before the fit", "Fitted", "5%", "95%"], rows, [None] * 4 + ["0.000"] * 3, wrap=(1,))
    s.sub("State at the end of 2025 and fit quality")
    h = R["hold"]; st = R["stats"]
    s.table(["Item", "Meaning", "Unit", "", "Value", "5%", "95%"], [
        ["P", "Water phosphorus, end of 2025", "ug/L", "", R["P_end"], "", ""],
        ["M", "Mobile sediment phosphorus, end of 2025", "g/m2", "", R["M_end"], *R["Mendq"]],
        ["RMSE", "Annual mean, model against record (same months)", "ug/L", "", st["rmse"], "", ""],
        ["R2", "Annual mean", "-", "", st["r2"], "", ""],
        ["Month", "Scatter of single surveys about the model", "share", "", st["month_sd"], "", ""],
        ["Year", "Scatter of annual means about the model", "share", "", R["annual_sd"], "", ""],
        ["Year", "Scatter expected from survey noise alone", "share", "", st["expected_annual_sd"], "", ""]], [None] * 4 + ["0.000"] * 3, wrap=(1,))
    s.sub("Other relations used")
    c, ru = R["cost"], R["rule"]
    s.table(["Item", "Meaning", "Unit", "", "Value", "Std error"], [
        ["Cost a", "Treatment cost per ML at zero phosphorus", "2026 $/ML", "", c["a"], ""],
        ["Cost b", "Added treatment cost per ug/L of raw water phosphorus", "2026 $/ML", "", c["b"], c["se_b"]],
        ["Cost n", "Months used (August to October 2011 left out)", "months", "", c["n"], ""],
        ["Load a", "ln(tributary kg/yr at 2025 soils), intercept", "-", "", ru["coef"][0], ru["se"][0]],
        ["Load b", "Slope on ln(annual flow, million m3)", "-", "", ru["coef"][1], ru["se"][1]],
        ["Load sd", "Scatter of ln load about the line", "-", "", ru["sd"], ""],
        ["Flow mu", "Mean of ln(annual flow)", "-", "", ru["mu"], ""], ["Flow sd", "Std deviation of ln(annual flow)", "-", "", ru["sdq"], ""],
        ["Soil", "Soil test P trend, 1990-2025 (balance implies 0.450)", "mg/kg/yr", "", D["soil"]["slope"], ""]], [None] * 4 + ["0.000"] * 2, wrap=(1,))
    # ---- fit annual
    s = Sheet(wb, "Fit annual", "Annual means: record against model", "Both columns use the months that were sampled. Loads include the grab-sample correction for 1989-2004.", (9,) + (13,) * 9)
    fa, cr = R["fa"], R["crit"]; top = s.r + 1
    rows = [[y, fa.observed[y], fa.model[y], f"=C{top+i}-B{top+i}", f"=D{top+i}/B{top+i}", cr.recorded_load[y], cr.flow[y], cr.M_july[y], D["prof"]["naive"][y]] for i, y in enumerate(fa.index)]
    t1, t2 = s.table(["Year", "Record, ug/L", "Model, ug/L", "Difference", "Difference, %", "External load, kg", "Flow, million m3", "Model M in July, g/m2", "Plain average of all rows, ug/L (not used)"],
                     rows, ["0", "0.0", "0.0", "0.0", "0.0%", "#,##0", "0.0", "0.00", "0.0"], freeze=True)
    s.ws.cell(s.r, 1, "RMSE"); s.ws.cell(s.r, 4, f"=SQRT(SUMSQ(D{t1}:D{t2})/COUNT(D{t1}:D{t2}))").number_format = "0.00"; s.r += 1
    s.sub("Sediment: mobile phosphorus, g/m2 over 2.60 km2")
    co = D["cores"]
    s.table(["Survey", "Zone 1 cores", "Zone 2 cores", "Area mean", "Std error", "Model", "Zone 1 share"], [[y, co.z1[y], co.z2[y], co.M[y], co.se[y], cr.M_july[y], co.share1[y]] for y in co.index], ["0"] + ["0.00"] * 5 + ["0.0%"])
    s = Sheet(wb, "Fit by survey", "Month means: record against model", None, (9, 9, 14, 14, 13)); top = s.r + 1
    s.table(["Year", "Month", "Record, ug/L", "Model, ug/L", "Difference"], [[r.year, r.month, r.observed, r.model, f"=D{top+i}-C{top+i}"] for i, r in enumerate(R["fm"].itertuples())], ["0", "0", "0.0", "0.0", "0.0"], freeze=True)
    # ---- hold-out
    s = Sheet(wb, "Hold-out test", "Fitting the early record only, then predicting the rest", ["Recorded flows and loads drive the later years; phosphorus after the cut-off is not shown to the fit.",
              "Cut at 2011, the fit has not seen the reservoir near the edge. Its middle prediction has 2013 going over and staying high for years, which did not happen; only its 5% edge follows the record.",
              "Cut at 2015, it has seen 2012-2015 and predicts the next ten years closely. The tipping point therefore rests on that one excursion."], (12,) + (12,) * 5)
    for last, hh in R["hold"].items():
        s.sub(f"Fitted to 1989-{last}. RMSE after {last}: {hh['rmse']:.2f} ug/L. m {hh['m'][1]:.1f} ({hh['m'][0]:.1f} to {hh['m'][2]:.1f}), q {hh['q'][1]:.1f} ({hh['q'][0]:.1f} to {hh['q'][2]:.1f}), M in 2024 {hh['M2024'][1]:.2f} g/m2 (cores 4.46)")
        s.table(["Year", "Record", "Predicted", "5%", "95%"], [[y, *v] for y, v in zip(hh["table"].index, hh["table"].values)], ["0"] + ["0.0"] * 4)
    # ---- critical load
    s = Sheet(wb, "Tipping load", "Tipping load and average-year load, 1989-2025", [
        f"Tipping load: the steady external load, at average flow ({R['Qbar']:.1f} million m3), above which no low-phosphorus state exists with the sediment stock of that year.",
        "Return load: the load below which the high state would no longer hold, with the sediment stock of that year. Average-year load: mean over 37 years' weather at that year's soils and plant flow."], (9,) + (13,) * 10)
    s.table(["Year", "M in July, g/m2", "Tipping load, kg/yr", "5%", "95%", "P at the tip, ug/L", "Return load, kg/yr", "Average-year load, kg/yr", "Average as % of tipping", "Recorded load, kg"],
            [[y, r.M_july, r.critical, r.crit_p5, r.crit_p95, r.P_at_tip, r.return_load, r.average_year_load, f"=H{s.r+1+i}/C{s.r+1+i}", r.recorded_load] for i, (y, r) in enumerate(cr.iterrows())],
            ["0", "0.00", "#,##0", "#,##0", "#,##0", "0.0", "#,##0", "#,##0", "0%", "#,##0"], freeze=True)
    s.sub("End of 2025")
    s.table(["Item", "Value", "5%", "95%"], [["Tipping load", now["tip"], *now["tipq"]], ["Return load", now["ret"], *now["retq"]], ["Average load", now["avg"], "", ""], ["  tributaries", now["avg_trib"], "", ""], ["  Tilford", now["tilford"], "", ""]], [None] + ["#,##0"] * 3)
    s.ws.cell(s.r, 1, f"One-year push: from today's state, a single year with flow above {R['pulse']['Q']:.0f} million m3 (about {R['pulse']['L']:,.0f} kg), followed by average years, gives two years above 35. Chance {R['pulse']['prob']:.1%} a year.").font = NOTE; s.r += 1
    s.ws.cell(s.r, 1, f"Chance, given fit uncertainty, that today's average-year load is already past the tipping load: {now['p_over']:.0%}.").font = NOTE; s.r += 1
    # ---- tip and recover
    s = Sheet(wb, "Tip and recover", "What happens if it goes over", ["Annual mean phosphorus, ug/L, and end-year sediment stock, g/m2, with average years except where stated. No works, no DAF effect."], (46,) + (14,) * 12)
    tip = R["tip"]; head, cols = ["Year"], []
    for k, v in tip.items(): head += [k + ": P", "sediment M"]; cols += [v["P"], v["M"]]
    s.table(head, [[2026 + i] + [float(c[i]) for c in cols] for i in range(41)], ["0"] + ["0.0", "0.00"] * len(tip), freeze=True)
    s.sub("Average-year path with no works: two readings of an average year")
    s.table(["Reading", "Load at 2025, kg", "Load at 2066, kg", "First year past tipping load", "First year above 35", "5%", "95%"],
            [[k, v["load2025"], v["load2066"], v["past"], v["first"] or "none", v["first_q"][0], v["first_q"][2] if v["first_q"][2] < 2100 else "after 2066"] for k, v in R["path"].items()], [None, "#,##0", "#,##0", "0", "0", "0", "0"])
    dc = R["decade"]
    s.ws.cell(s.r, 1, f"The last ten years were dry: flow {dc['flow']:.1f} against {dc['flow_all']:.1f} million m3, load {dc['load']:,.0f} kg a year.").font = NOTE; s.r += 1
    s.sub("Length of the excursion")
    s.table(["Case", "Years above 35", "First year above 35", "Fitted draws with two years running", "Years above 35: 5%", "median", "95%"],
            [[k, v["n_over"], v["first"] or "none", v["share2"], *v["n_q"]] for k, v in tip.items()], [None, "0", "0", "0%", "0", "0", "0"])
    sp = R["spell"]
    s.ws.cell(s.r, 1, f"In random weather with no works (slate A), excursions starting before 2047 last {sp['q'][1]:.0f} years at the median (10th to 90th percentile {sp['q'][0]:.0f} to {sp['q'][2]:.0f}); {sp['never']:.0%} were still above 35 in 2066.").font = NOTE; s.r += 1
    s.sub("The flows and load of 2012 arriving on the sediment of different dates (same starting water, average years after)")
    s.table(["Sediment", "M, g/m2", "P year 1", "P year 2", "P year 3"], R["storm_vs_M"].values.tolist(), [None, "0.00", "0.0", "0.0", "0.0"])
    s.sub("Long-run states at a constant load, sediment free to adjust")
    s.table(["Load, kg/yr", "P, ug/L", "M, g/m2", "State"], R["longrun"].values.tolist(), ["#,##0", "0.0", "0.00", None])
    # ---- sensitivity
    s = Sheet(wb, "Sensitivity", "What would change the answer", f"Each case re-runs {R['nS']:,} futures. Expected present cost, $M; then the chance of an order by 2035 and by 2066, and capital 2028-2032.", (46,) + (10,) * 16)
    S = R["sens"]; ks = list(S["Base case"])
    feas = lambda v: {k: x for k, x in v.items() if x[3] <= 14.0}
    best = lambda v: min(feas(v), key=lambda k: v[k][0])
    def lead(v):
        o = sorted(x[0] for x in feas(v).values()); return o[1] - o[0]
    s.sub("Expected present cost, $M")
    s.table(["Case"] + ks + ["Cheapest within 14.0", "Its lead, $M"], [[c] + [v[k][0] for k in ks] + [best(v), lead(v)] for c, v in S.items()], [None] + ["0.0"] * (len(ks)) + [None, "0.0"])
    for t, i in (("Chance of a DAF order by the end of 2035", 1), ("Chance of a DAF order by the end of 2066", 2)):
        s.sub(t); s.table(["Case"] + ks, [[c] + [v[k][i] for k in ks] for c, v in S.items()], [None] + ["0.0%"] * len(ks))
    s.sub("Capital 2028-2032, $M"); s.table(["Case"] + ks, [[c] + [v[k][3] for k in ks] for c, v in S.items()], [None] + ["0.0"] * len(ks))
    s.sub("Break-even points"); s.table(["Item", "Value"], [[k, v if v > 0 else "at no price"] for k, v in R["breakeven"].items()], [None, "0.0"])
    s.sub(f"Split by the fitted tipping load (lowest third below {R['tercile_edges'][0]:,.0f} kg, highest third above {R['tercile_edges'][1]:,.0f} kg)")
    s.table(["Slate", "Cost, low third", "Cost, middle", "Cost, high third", "Order 2035, low", "middle", "high"], [[k] + [x[0] for x in v] + [x[1] for x in v] for k, v in R["tercile"].items()], [None] + ["0.0"] * 3 + ["0.0%"] * 3, pick="G")
    # ---- screening
    s = Sheet(wb, "Screening", f"All {len(R['screen'])} combinations screened, cheapest first", f"{R['nC']:,} futures each, a different random draw from the Slates sheet, so figures differ slightly. Limits: 14.0 in 2028-2032, 16.0 (planning figure) in 2033-2037.", (18, 32, 13, 12, 12, 12, 12, 12, 12, 12))
    s.table(["Tilford", "Alum", "Oxygenation", "Farm", "Expected present cost", "Order by 2035", "Order by 2066", "Capital 2028-2032", "Capital 2033-2037", "Inside both?"],
            [list(v) + [f'=IF(AND(H{s.r+1+i}<=14,I{s.r+1+i}<=16),"Yes","No")'] for i, v in enumerate(R["screen"].values.tolist())], [None] * 4 + ["0.0", "0.0%", "0.0%", "0.0", "0.0"], freeze=True)
    s.ws.auto_filter.ref = f"A{4 if s.ws.cell(4,1).value=='Tilford' else 3}:J{s.r-2}"
    # ---- assumptions
    s = Sheet(wb, "Inputs and assumptions", "Prices, rules and assumptions used", None, (44, 18, 80))
    ch = R["chem"]
    rows = [["Real discount rate", rr, "1.0730/1.0235 - 1. FS-14 has costs in 2026 dollars without escalation, so the 7.30% nominal rate is taken net of 2.35% escalation."],
            ["Period and base", "2027-2066", "Discounted to 2026, a 2027 cost is one year out. No residual value (FS-14)."],
            ["DAF", "58.0 + 4 x 2.4, then 3.1/yr", "RA-26-118. Capital in four equal parts after the order year. Ordinary cost held at its 35 ug/L level in construction years, then replaced. Order never lifted."],
            ["Health condition after 2044", "unchanged", "The approval runs to 2044. Assumed renewed on the same terms."],
            ["Measured annual mean", f"model x (1 +/- {R['annual_sd']:.1%})", "The 35 ug/L test is applied to the measured mean, with the scatter found in the fit."],
            ["Treatment cost", f"${R['cost']['a']:.1f} + {R['cost']['b']:.2f} x TP per ML", "File 07, put into 2026 dollars with the Finance index. A straight line fits; a squared term adds nothing (t = %.1f). 11,000 ML a year." % R["cost"]["t_square"]],
            ["Alum product", "$44/kg Al", f"Northfield Alternate 1. Plain alum uses {ch['use']:.2f} mg/L of alkalinity per mg/L Al. Zone 1 needs {ch['conc1']:.1f} mg/L Al in the water above it, {ch['conc1']*ch['use']:.0f} mg/L of alkalinity against {ch['alk']:.1f} present, so pH would not stay at 6.0."],
            ["Alum dose and effect", "15 g Al per g P, 70-90% bound", "Q-2616. Drawn evenly between 70% and 90% (mean 80%). Dose on modelled mobile phosphorus at placement. Later settling is not bound. No credit for stripping the water column."],
            ["Alum placement", "start of May", "Cost falls in the placement year. No works start after an order is issued."],
            ["Alum quantity, Zone 1 in 2028", f"{ch['kg1']/1000:.0f} t Al", f"Both zones {ch['kgb']/1000:.0f} t Al."],
            ["Zone shares", D["cores"].share1.mean(), "Zone 1 share of mobile phosphorus, mean of three surveys. Settling is split in the same proportion."],
            ["Oxygenation", "6.8 in 2028, 0.45/yr from 2029", "Proposal 26-0417. Release cut by 60% while running."],
            ["Tilford with grant", "3.85 in 2028 and 2029", "Term sheet draft 5. In service January 1, 2030. $0.12M a year from then. Effluent 0.15 mg/L."],
            ["Tilford without grant", "7.0 in each of two years", "14.0 in total, three-year lead."],
            ["Village flow", "0.42 to 0.44 MGD by 2030", "Straight line from 2025, then capped by permit. Effluent 1.26 mg/L without the upgrade."],
            ["Farm soils", "+0.45 mg/kg a year", "Surplus 8.1 / 18. Enrolled fields -0.10 a year. Buffers cut runoff 22%. Enrolment and buffers phase in by thirds over 2028-2030, full annual cost from 2028."],
            ["Farm share of tributary load", 0.71, "At present. The other 29% is constant."],
            ["Annual flow", "lognormal", "Fitted to 37 years. No trend and no year-to-year correlation found. Uncertainty in its mean and spread is included."],
            ["Monthly pattern", "drawn from record", "Each future year takes the month-by-month shape of one recorded year."],
            ["Outflow", "gauged inflow", "File 04. The Village's effluent volume (under 2% of flow) is left out of the water balance."],
            ["2026", "simulated", "No 2026 samples. A first year above 35 in 2026 counts towards an order in 2027. 2026 costs are not counted."]]
    s.table(["Item", "Value", "Basis"], rows, [None, "0.000", None], wrap=(1, 2))
    s.ws.cell(s.r - 1 - len(rows), 2).number_format = "0.00%"
    s.sub("How the data were treated")
    i = D["prof"]
    s.table(["Data", "Count or value", "Treatment"], [
        ["Reservoir samples flagged by the laboratory", i["n_flagged"], "Dropped (7 contaminated bottles, 4 lab accidents). The depth is interpolated from its neighbours."],
        ["Field duplicates", i["n_dup"], "Averaged with their pair so they carry no extra weight."],
        ["129 ug/L at 20 m, September 2013", "kept", "Not flagged, and in line with the depths above it and the months either side."],
        ["Depth weighting", "6 strata", "Weighted by the volumes in file 04. A plain average of rows overstates phosphorus, since deep water is a small share of volume."],
        ["Grab-sample loads, 1989-2004", D["li"]["ratio"], "Multiplied up. In the 2005-2007 overlap the composite samplers gave this ratio to the grabs. The flow-load line gives 1.48 and the reservoir fit %.2f." % np.median(R["post"][:, 8])],
        ["Change of crew, April 1994", "no step", "Model residuals show no shift in 1994."],
        ["August to October 2011 plant costs", "left out", "Storm turbidity from Irene and Lee raised cost at ordinary phosphorus."],
        ["2025", "9 months", "January, February and July 2025 were not sampled."]], [None, "0.00", None], wrap=(1, 2))
    # ---- summary
    s = Sheet(wb, "Summary", "Vanderkill: answers in numbers (RE-2026-0317)", "Each figure is explained on the sheet named beside it. Money in million 2026 dollars.", (78, 18, 22))
    g, b_, t1, pa = res["G"], res["B"], R["tip"]["2012 repeated in 2026, loads held at today's"], R["path"]["mean of 37 years' loads"]
    rows = [["1. Load that would tip the reservoir over at the end of 2025, kg a year", now["tip"], "Tipping load", "#,##0"],
            ["    the same in 1989", cr.critical[1989], "Tipping load", "#,##0"],
            ["    average-year load in 2025", now["avg"], "Tipping load", "#,##0"],
            ["    average-year load in 1989", cr.average_year_load[1989], "Tipping load", "#,##0"],
            ["    years above 35 ug/L if it goes over, at today's average load", t1["n_over"], "Tip and recover", "0"],
            ["    years above 35 ug/L in random weather with no works, median", R["spell"]["q"][1], "Tip and recover", "0"],
            ["    first year average-year loads alone carry it above 35", pa["first"], "Tip and recover", "0"],
            ["2. Finance's slates: see the Slates sheet", "A to F", "Slates", None],
            ["3. Recommended slate G: expected present cost", g["epv"], "Slates", "0.0"],
            ["    chance of a DAF order by the end of 2035", g["p2035"], "DAF risk by year", "0.0%"],
            ["    chance of a DAF order by the end of 2066", g["p2066"], "DAF risk by year", "0.0%"],
            ["    capital 2028-2032, against a limit of 14.0", g["cap2832"], "Capital by year", "0.00"],
            ["    expected saving against B, the best of Finance's slates", R["paired"]["B"][0], "Slates", "0.0"],
            ["    added cost if the alum slips a year to 2029", R["paired"]["G-slip"][0], "Slates", "0.0"],
            ["4. Tilford contribution above which G is no longer cheapest", R["breakeven"]["Tilford contribution ($M) above which H is cheaper than G"], "Sensitivity", "0.0"],
            ["    alum price above which B is cheaper than G, $/kg Al", R["breakeven"]["Alum price ($/kg Al) above which B is cheaper than G"], "Sensitivity", "0"],
            ["    DAF capital below which B is cheaper than G", R["breakeven"]["DAF capital ($M) below which B is cheaper than G"], "Sensitivity", "0.0"]]
    top, _ = s.table(["Question", "Value", "Sheet"], [r[:3] for r in rows])
    for i, r in enumerate(rows):
        c = s.ws.cell(top + i, 2); c.alignment = Alignment(horizontal="right")
        if r[3]: c.number_format = r[3]
        s.ws.cell(top + i, 3).alignment = Alignment(indent=2)
    s.ws.cell(s.r, 1, "Other sheets: Fitted values, Fit annual, Fit by survey, Hold-out test, Screening (504 combinations), Inputs and assumptions.").font = NOTE
    wb._sheets.sort(key=lambda w: {"Summary": 0, "Slates": 1}.get(w.title, 2)); wb.active = 0
    for ws in wb:
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(path)
