"""outputs.py - figures (PNG) and the Excel workbook, from results/fit.json and results/predictions.json."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.chart import ScatterChart, Reference, Series
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L

from ageing import NAMES, Fit, T_CART, T_DOOR, T_N2, T_VENT, functions
from cellgas import AIR, ATM, BETA, NU0, TRACER_HE, cell_volume, CAV_AREA
from deployment import BUILDS, LAST_WAIT, Housing

plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.alpha": .25, "figure.dpi": 200, "savefig.bbox": "tight", "font.family": "DejaVu Sans"})
C = {"b": "#1f4e79", "o": "#d9822b", "r": "#b03030", "g": "#3a7d44", "k": "#333333", "v": "#7a5195", "c": "#4a9fb5"}
E12 = 1e12 / NU0


# ------------------------------------------------------------------------------------------ figures
def figures(folder, fit, R, out):
    F = Fit(folder); p = np.array(fit["p"]); F.residuals(p); F.p = p
    tt = np.arange(0.5, 112.6, .25)

    def draw(ax, cells, cols, off=1.0):
        for k, c in zip(cells, cols):
            t, f, u = F.data[k]
            base = F.nu[k][0] + F.nu[k][1] * (1 - 56) + F.gas_shift(k, p, np.array([1.0]))[0]
            ax.plot(t, (f - base) * E12 * off, ".", ms=2.2, color=c, alpha=.65)
            m = F.gas_shift(k, p, tt) + F.nu[k][0] + F.nu[k][1] * (tt - 56) - base
            ax.plot(tt, m * E12 * off, "-", lw=1.0, color=c, label=k)
        ax.set_xlim(0, 113)
    fig, ax = plt.subplots(2, 3, figsize=(7.6, 4.3), constrained_layout=True)
    a = ax.flat
    draw(a[0], ["B-01", "B-02", "B-03", "B-04"], [C["b"], C["o"], C["g"], C["v"]])
    a[0].set_title("Borosilicate 80 °C, room air", fontsize=8)
    draw(a[1], ["B-07", "B-08"], [C["b"], C["o"]])
    a[1].axvline(T_N2, color=C["k"], lw=.8, ls="--"); a[1].text(T_N2 - 1.5, -60, "oven 2 to dry\nnitrogen", ha="right", fontsize=7)
    a[1].set_title("Borosilicate 80 °C, nitrogen from day 71", fontsize=8)
    draw(a[2], ["B-05", "B-06", "B-09", "B-10", "B-11"], [C["c"], C["g"], C["b"], C["o"], C["r"]])
    a[2].set_title("Borosilicate 95 °C (B-05, 06), 110 °C", fontsize=8)
    draw(a[3], ["A-01", "A-02", "A-05", "A-06"], [C["b"], C["c"], C["o"], C["r"]])
    a[3].set_title("Aluminosilicate 80 °C, 110 °C, room air", fontsize=8)
    draw(a[4], ["A-03", "A-04", "A-07"], [C["b"], C["c"], C["r"]], 1e-3)
    a[4].axvline(T_VENT, color=C["k"], lw=.8, ls="--"); a[4].text(T_VENT + 2, 3, "vented\nday 63", fontsize=7)
    a[4].set_title("Aluminosilicate, 5 % helium (note scale)", fontsize=8)
    for i in (0, 1, 2):
        a[i].axvspan(T_CART, T_DOOR, color=C["o"], alpha=.18, lw=0)
    for i in (0, 3):
        a[i].set_ylabel("Δy since day 1 (10⁻¹²)")
    a[4].set_ylabel("Δy (10⁻⁹)")
    for i in range(5):
        a[i].legend(fontsize=6, frameon=False, ncol=2, loc="lower left" if i in (1, 2, 3) else "upper left" if i == 4 else "lower right")
        a[i].set_xlabel("Test day")
    x = []
    for k in F.data:
        x.append(F.norm_resid(k))
    a[5].hist(np.concatenate(x), np.arange(-5, 5.1, .4), color=C["b"], alpha=.7, density=True)
    z = np.linspace(-5, 5, 200); s = np.sqrt(fit["s2"])
    a[5].plot(z, np.exp(-z * z / 2 / s ** 2) / np.sqrt(2 * np.pi) / s, color=C["o"], lw=1.2)
    a[5].set_title(f"Residuals / stated 1σ, all {fit['n']} points", fontsize=8); a[5].set_yticks([]); a[5].grid(False)
    a[5].set_xlabel("(data − model) / σ"); a[5].text(1.9, .25, f"σ × {s:.2f}", color=C["o"], fontsize=7)
    fig.savefig(out / "fig1_fit.png"); plt.close(fig)

    # fig 2: what each gas does in B-03 and B-09 and B-07
    fig, ax = plt.subplots(1, 3, figsize=(7.6, 2.15), constrained_layout=True, sharey=True)
    for a, k, ttl in zip(ax, ("B-03", "B-10", "B-07"), ("B-03: 80 °C, room air", "B-10: 110 °C, room air", "B-07: 80 °C, nitrogen from day 71")):
        g = F.gas_shift(k, p, tt, parts=True)
        tot = 0
        for n, c in (("He", C["b"]), ("Ne", C["r"])):
            y = (g[n] - np.interp(1, tt, g[n])) * E12; tot = tot + y
            a.plot(tt, y, color=c, lw=1.3, label={"He": "helium", "Ne": "neon"}[n])
        a.plot(tt, tot, color=C["k"], lw=1.0, ls="--", label="sum")
        a.axvspan(T_CART, T_DOOR, color=C["o"], alpha=.18, lw=0)
        a.set_title(ttl, fontsize=8); a.set_xlabel("Test day"); a.set_xlim(0, 113)
    ax[0].set_ylabel("Δy since day 1 (10⁻¹²)"); ax[0].legend(fontsize=7, frameon=False)
    fig.savefig(out / "fig2_gases.png"); plt.close(fig)

    # fig 3: residual as planned
    fig, ax = plt.subplots(1, 2, figsize=(7.6, 2.5), constrained_layout=True)
    for b, c in zip("ABC", (C["b"], C["o"], C["g"])):
        s = R["series"][b]["395"]
        ax[0].plot(s["t"], np.array(s["y"]) * 1e12 / 1e3, color=c, label=f"Build {b}", lw=1.4, ls="--" if b == "B" else "-")
        ax[1].plot(s["t"], s["r_ms"], color=c, label=f"Build {b}", lw=1.4, ls="--" if b == "B" else "-")
    ax[0].set_ylabel("Δy since launch sync (10⁻⁹)"); ax[1].set_ylabel("Residual timing error (ms)")
    ax[1].axhspan(-.5, .5, color=C["r"], alpha=.6, lw=0); ax[1].text(200, 4, "±0.50 ms allocation", color=C["r"], fontsize=7, ha="center")
    for a in ax:
        a.set_xlabel("Days from launch sync"); a.legend(fontsize=7, frameon=False); a.set_xlim(0, 395)
    fig.savefig(out / "fig3_planned.png"); plt.close(fig)

    # fig 4: recommended
    fig, ax = plt.subplots(1, 2, figsize=(7.6, 2.5), constrained_layout=True, sharey=True)
    for a, T in zip(ax, ("395", "455")):
        for key, c, lab in (("C2", C["g"], "best estimate"), ("C2_neon_bound", C["r"], "bound, neon-led"),
                            ("C2_helium_bound", C["b"], "bound, helium-led")):
            s = R["series"][key][T]; a.plot(s["t"], s["r_ms"], color=c, lw=1.4, label=lab)
        for y in (-.5, .5):
            a.axhline(y, color=C["k"], lw=1, ls="--")
        for y in (-STAND, STAND):
            a.axhline(y, color=C["o"], lw=1, ls=":")
        a.text(int(T) * .02, .52, "0.50 ms allocation", fontsize=7)
        a.text(int(T) * .02, STAND - .02, f"{STAND:.2f} ms figure offered", fontsize=7, color=C["o"], va="top")
        a.set_title(f"{T} days between syncs", fontsize=8); a.set_xlabel("Days from launch sync"); a.set_ylim(-.65, .65); a.set_xlim(0, int(T))
        a.text(int(T) * .5, .075, "best estimate", color=C["g"], fontsize=7, ha="center")
        a.text(int(T) * .5, R["bound"][T] - .03, "bound, neon-led", color=C["r"], fontsize=7, ha="center", va="top")
        a.text(int(T) * .5, -.25, "bound, helium-led", color=C["b"], fontsize=7, ha="center")
    ax[0].set_ylabel("Residual timing error (ms)")
    fig.savefig(out / "fig4_recommended.png"); plt.close(fig)


STAND = 0.45            # ms, the figure offered to the customer (bound at 455 days, rounded up)

# ------------------------------------------------------------------------------------------ workbook
HF = PatternFill("solid", fgColor="1F4E79"); INP = PatternFill("solid", fgColor="F2F2F2")
OK, BAD = PatternFill("solid", fgColor="D8EBD3"), PatternFill("solid", fgColor="F6D5D0")
THIN = Border(bottom=Side(style="thin", color="BFBFBF"))


def head(ws, r, vals, c0=1):
    for i, v in enumerate(vals):
        c = ws.cell(r, c0 + i, v); c.font = Font(name="Calibri", bold=True, color="FFFFFF"); c.fill = HF
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")


def rows(ws, r, data, fmt=None, c0=1):
    for d in data:
        for i, v in enumerate(d):
            c = ws.cell(r, c0 + i, v); c.border = THIN
            c.alignment = Alignment(wrap_text=isinstance(v, str), vertical="top")
            if fmt and i < len(fmt) and fmt[i] and not isinstance(v, str) or (isinstance(v, str) and v.startswith("=") and fmt and i < len(fmt) and fmt[i]):
                c.number_format = fmt[i]
        r += 1
    return r


def widths(ws, w):
    for i, x in enumerate(w):
        ws.column_dimensions[L(i + 1)].width = x


def daily(wb, title, note, sets):
    """One sheet per configuration.  Frequency columns are simulation output; time error and residual are formulas."""
    ws = wb.create_sheet(title)
    ws["A1"] = note[0]; ws["A1"].font = Font(name="Calibri", bold=True, size=12); ws["A2"] = note[1]
    ws["A3"] = "Grey columns are simulation output. Other columns are formulas: time error = running trapezoid of Δy; residual = time error less the straight line between the two syncs."
    H, F1 = 7, 8; last = F1 + 455; r395 = F1 + 395
    ws.cell(H, 1, "")
    head(ws, H, ["Day from launch sync"])
    for d in range(456):
        ws.cell(F1 + d, 1, d)
    c = 2; peaks = []
    for label, s in sets:
        ws.cell(H - 1, c, label).font = Font(name="Calibri", bold=True)
        head(ws, H, ["Δy helium (1e-12)", "Δy neon (1e-12)", "Δy total (1e-12)", "Time error (ms)", "Residual, 395 d (ms)", "Residual, 455 d (ms)"], c)
        h, n, y, x, r1, r2 = (L(c + i) for i in range(6))
        for d in range(456):
            r = F1 + d
            ws[f"{h}{r}"] = round(s["y_He"][d] * 1e12, 5); ws[f"{n}{r}"] = round(s["y_Ne"][d] * 1e12, 5)
            ws[f"{h}{r}"].fill = ws[f"{n}{r}"].fill = INP
            ws[f"{y}{r}"] = f"={h}{r}+{n}{r}"
            ws[f"{x}{r}"] = 0 if d == 0 else f"={x}{r-1}+({y}{r-1}+{y}{r})/2*0.0000864"
            if d <= 395:
                ws[f"{r1}{r}"] = f"={x}{r}-{x}${r395}*$A{r}/395"
            ws[f"{r2}{r}"] = f"={x}{r}-{x}${last}*$A{r}/455"
            for q in (h, n, y):
                ws[f"{q}{r}"].number_format = "0.000"
            for q in (x, r1, r2):
                ws[f"{q}{r}"].number_format = "0.0000"
        ws[f"{x}{H-2}"] = "Peak |residual| (ms)"; ws[f"{x}{H-2}"].font = Font(name="Calibri", bold=True)
        for q, e in ((r1, r395), (r2, last)):
            ws[f"{q}{H-2}"] = f"=MAX(MAX({q}{F1}:{q}{e}),-MIN({q}{F1}:{q}{e}))"
            ws[f"{q}{H-2}"].font = Font(name="Calibri", bold=True); ws[f"{q}{H-2}"].number_format = "0.000"
        peaks.append((f"='{title}'!{r1}{H-2}", f"='{title}'!{r2}{H-2}"))
        c += 7
    ws.row_dimensions[H].height = 45
    ws.freeze_panes = ws.cell(F1, 2)
    widths(ws, [10] + [12.5] * 6 + ([3] + [12.5] * 6) * (len(sets) - 1))
    ch = ScatterChart(); ch.title = f"{title}: residual timing error"; ch.style = 13; ch.height, ch.width = 8.5, 17
    ch.x_axis.title, ch.y_axis.title = "Days from launch sync", "ms"; ch.x_axis.delete = ch.y_axis.delete = False
    ch.x_axis.scaling.min, ch.x_axis.scaling.max = 0, 455; ch.x_axis.tickLblPos = "low"
    for col, e, nm in ((6, r395, "395 days"), (7, last, "455 days")):
        se = Series(Reference(ws, min_col=col, min_row=F1, max_row=e), Reference(ws, min_col=1, min_row=F1, max_row=e), title=nm)
        se.marker.symbol = "none"; se.smooth = False
        se.graphicalProperties.line.solidFill = "1F4E79" if nm[0] == "3" else "D9822B"; se.graphicalProperties.line.width = 19000; ch.series.append(se)
    ws.add_chart(ch, f"{L(c + 0)}{H}")
    return peaks


def workbook(folder, fit, R, path):
    wb = Workbook(); ws0 = wb.active; ws0.title = "Summary"
    S = {k: v["455"] for k, v in R["series"].items()}
    pk = {}
    cyc = "burn-in, SOP-118 Rev G as written, 21 days housed; first unit sealed."
    pk["A"] = daily(wb, "Daily_A", ("Build A as planned: borosilicate, 60 days at 80 °C", "Rev D cell, 10 days cabinet, " + cyc), [("Best estimate", S["A"])])[0]
    pk["B"] = daily(wb, "Daily_B", ("Build B as planned: borosilicate, 30 days at 110 °C + 2 days at 80 °C", "Rev D cell, 10 days cabinet, " + cyc), [("Best estimate", S["B"])])[0]
    pk["C"] = daily(wb, "Daily_C", ("Build C as planned: aluminosilicate, 14 days at 80 °C", "Rev D cell, 10 days cabinet, " + cyc), [("Best estimate", S["C"])])[0]
    q = daily(wb, "Daily_C_recommended", ("Recommended: Build C with two added evacuate/nitrogen-refill cycles after SOP-118 step 4.6",
              "Rev D cell, 14 days at 80 °C, 21 days housed. Bounds stack neon or helium terms at their limits; see Checks."),
              [("Best estimate", S["C2"]), ("Bound, neon-led", S["C2_neon_bound"]), ("Bound, helium-led", S["C2_helium_bound"])])
    ws = ws0
    ws["A1"] = "OBN-4 cell gas: predicted residual timing error"; ws["A1"].font = Font(name="Calibri", bold=True, size=14)
    ws["A2"] = "KBS-7715 table 2 line 1, peak of |residual| between launch sync and recovery sync. Rev D cell at 80 °C."
    ws["A4"] = "Allocation (ms)"; ws["B4"] = 0.5; ws["A5"] = "Figure offered for every unit (ms), to 455 days"; ws["B5"] = STAND
    ws["B4"].number_format = ws["B5"].number_format = "0.00"
    head(ws, 7, ["Configuration", "Peak, 395 d (ms)", "Peak, 455 d (ms)", "Within 0.50 ms at 455 d?", "95 % range from fit, 395 d (ms)"])
    bd = R["band"]; fmtb = lambda k: f"{bd[k][0]:.2g} to {bd[k][2]:.2g}" if bd[k][2] < 1 else f"{bd[k][0]:.1f} to {bd[k][2]:.1f}"
    r = 8
    for name, x, b in (("Build A as planned", pk["A"], fmtb("A0_395")), ("Build B as planned", pk["B"], fmtb("B0_395")), ("Build C as planned", pk["C"], fmtb("C0_395")),
                    ("Recommended: Build C + two nitrogen cycles, best estimate", q[0], fmtb("C2_395")),
                    ("Recommended, bound (neon-led)", q[1], "bound"), ("Recommended, bound (helium-led)", q[2], "bound")):
        rows(ws, r, [[name, x[0], x[1], f'=IF(C{r}<=$B$4,"yes","no")', b]], [None, "0.00", "0.00"])
        ws.cell(r, 4).alignment = ws.cell(r, 5).alignment = Alignment(horizontal="center")
        r += 1
    from openpyxl.formatting.rule import FormulaRule
    ws.conditional_formatting.add(f"B8:C{r-1}", FormulaRule(formula=["B8>$B$4"], fill=BAD))
    ws.conditional_formatting.add(f"B8:C{r-1}", FormulaRule(formula=["B8<=$B$4"], fill=OK))
    r += 1
    ws.cell(r, 1, "Sheets").font = Font(name="Calibri", bold=True)
    rows(ws, r + 1, [["Daily_A, Daily_B, Daily_C", "Day-by-day frequency change and residual, builds as planned"],
                     ["Daily_C_recommended", "The same for the recommended configuration, with its two bounds"],
                     ["Options", "Peak residual for 0 to 3 added cycles, first and last unit sealed, one or three helium soaks, 395 and 455 days"],
                     ["Parameters", "Fitted parameters and derived diffusivity, solubility and permeability"],
                     ["Cells", "Fit quality, offset and channel drift of each of the 18 cells; forecast test"],
                     ["Checks", "Bound build-up, sensitivities, alternative fits"],
                     ["Inputs", "Constants and assumptions, with source"]])
    for i in range(r + 1, r + 8):
        ws.merge_cells(start_row=i, start_column=2, end_row=i, end_column=5); ws.row_dimensions[i].height = 30
    widths(ws, [58, 17, 17, 22, 26]); ws.row_dimensions[7].height = 32

    ws = wb.create_sheet("Options")
    ws["A1"] = "Peak residual for each build and number of added evacuate/nitrogen-refill cycles (best-estimate parameters)"; ws["A1"].font = Font(name="Calibri", bold=True, size=12)
    head(ws, 3, ["Build", "Added cycles", "Wait before housing seal (days)", "Sync interval (days)", "Helium soaks (3 = two reworks)", "Peak residual (ms)", "Helium alone (ms)", "Neon alone (ms)", "Within 0.50 ms"])
    rows(ws, 4, [[m["build"], m["extra_purges"], m["wait"], m["deploy"], m["soaks"], m["peak"], m["he"], m["ne"], f'=IF(F{4+i}<=Summary!$B$4,"yes","no")'] for i, m in enumerate(R["matrix"])],
         [None, None, "0", None, None, "0.000", "0.000", "0.000"])
    ws.auto_filter.ref = f"A3:I{3+len(R['matrix'])}"; ws.freeze_panes = "A4"; widths(ws, [8, 9, 16, 14, 16, 13, 13, 13, 12]); ws.row_dimensions[3].height = 48

    ws = wb.create_sheet("Parameters")
    p = np.array(fit["p"]); se = np.sqrt(np.diag(np.array(fit["cov"])))
    ws["A1"] = "Fitted parameters (all 18 cells together)"; ws["A1"].font = Font(name="Calibri", bold=True, size=12)
    ws["A2"] = "K = D×S, Q = S×√D, at 80 °C. D in mm²/day; S = gas density in glass / gas density outside. Activation energies in kJ/mol. Errors are 1σ, scaled by √(χ²/dof)."
    glass = {"BF": "Borosilicate", "AS": "Aluminosilicate"}; out = []
    for i, n in enumerate(NAMES):
        g = glass.get(n[:2], ""); nm = n[3:] if g else n
        ln = " ln" in n and n[:2] in glass or n.startswith("ln")
        com = ""
        if n.endswith("lnD_Ne"):
            u = R[f"{n[:2]} lnD_Ne upper"]; com = f"Not fixed by the data, only bounded: D ≤ {np.exp(u):.1e} mm²/day (95 %). Predictions use the profile, not this error."; e = "see comment"
        elif n.endswith("E_D_Ne"):
            com = "Poorly fixed, goes with D of neon."; e = float(se[i])
        else:
            e = float(se[i])
        if n.startswith("pulse"): com = "Days from 2026-01-12 00:00. Cart was left in the bay on day 32.7."
        if n.startswith("ln pulse"): com = f"Helium above ambient, integrated to day 36.3: {np.exp(p[i]):.4f} Torr·day, mean {1e3*np.exp(p[i])/(T_DOOR-p[NAMES.index('pulse start day')]):.1f} mTorr (air holds {1e3*AIR['He']:.1f} mTorr)."
        if n.startswith("N2"): com = "Helium in oven 2 after the change to house nitrogen, as a fraction of that in air."
        if "d_th" in n or "d_ln" in n: com = "Cell-to-cell tolerance, tracer cells only."
        out.append([g, nm, float(p[i]), e, float(np.exp(p[i])) if ln else "", com])
    head(ws, 4, ["Glass", "Parameter", "Value", "1σ", "exp(value)", "Comment"])
    r = rows(ws, 5, out, [None, None, "0.0000", "0.0000", "0.000E+00"]) + 1
    ws.cell(r, 1, "Derived values").font = Font(name="Calibri", bold=True)
    head(ws, r + 1, ["Glass", "Gas, temperature", "D (mm²/day)", "S", "K = D×S (mm²/day)", "Comment"])
    rr = r + 2
    for g in ("BF", "AS"):
        for gas in ("He", "Ne"):
            for T in (21, 80, 95, 110):
                D, Sf = functions(p, g, gas)
                D, Sf = float(D(T)), float(Sf(T))
                if gas == "He":
                    rows(ws, rr, [[glass[g], f"He, {T} °C", D, Sf, f"=C{rr}*D{rr}", "extrapolated below 80 °C" if T == 21 else f"delay L²/6D: {0.25/6/D:.2f} d at 0.50 mm, {0.09/6/D:.2f} d at 0.30 mm"]], [None, None, "0.00E+00", "0.00E+00", "0.00E+00"])
                else:
                    rows(ws, rr, [[glass[g], f"Ne, {T} °C", "bounded only", "", "", f"Q = S√D = {Sf*np.sqrt(D):.2e} mm/day^½ is what the data fix" + (" (extrapolated)" if T == 21 else "")]])
                rr += 1
    widths(ws, [17, 24, 15, 14, 18, 95]); ws.freeze_panes = "A5"

    ws = wb.create_sheet("Cells")
    ws["A1"] = "Fit quality and forecast test, by cell"; ws["A1"].font = Font(name="Calibri", bold=True, size=12)
    ws["A2"] = "Forecast test: fit to days 1 to 62 only, then predict days 63 to 112, with the changes of gas taken from the e-log. Drift limit for non-gas causes, TN-031: 5e-14 per day."
    head(ws, 4, ["Cell", "Points", "χ² / point", "Channel drift (1e-14/day)", "Change, day 62 to last five points (1e-12)", "Forecast error, last five points (1e-12)", "Forecast error, RMS days 63-112 (1e-12)"])
    F = Fit(folder)
    rows(ws, 5, [[k, len(F.data[k][0]), fit["chi_cell"][k], fit["nu"][k][1] / NU0 * 1e14, fit["forecast"][k]["moved"], fit["forecast"][k]["end_err"], fit["forecast"][k]["rms"]] for k in F.data],
         [None, None, "0.00", "0.0", "0.0", "0.0", "0.0"])
    widths(ws, [10, 10, 12, 16, 24, 24, 24]); ws.row_dimensions[4].height = 48; ws.freeze_panes = "A5"

    ws = wb.create_sheet("Checks")
    ws["A1"] = "Bound, sensitivities and alternative fits"; ws["A1"].font = Font(name="Calibri", bold=True, size=12)
    head(ws, 3, ["Build-up of the bound, Build C + two cycles (each line adds to the one above)", "395 d (ms)", "455 d (ms)"])
    r = rows(ws, 4, R["bound_steps"] + [["Neon-led bound if gas spread sideways in the glass (3-D form, rejected by the tracer cells)", R["bound_3d"]["395"], R["bound_3d"]["455"]]], [None, "0.000", "0.000"]) + 1
    head(ws, r, ["Sensitivity of Build C + two cycles, best-estimate parameters", "395 d (ms)", "455 d (ms)"])
    r = rows(ws, r + 1, [[k] + v for k, v in R["sensitivity"].items()], [None, "0.000", "0.000"]) + 1
    head(ws, r, ["Alternative fit: peak residual at 395 d (ms)", "A as planned", "B as planned", "C as planned", "C + two cycles", "χ²", "dof"])
    r = rows(ws, r + 1, [[k, v["A0_395"], v["B0_395"], v["C0_395"], v["C2_395"], fit["chi2"] if k == "baseline" else fit["alternatives"][k]["chi2"], fit["dof"] if k == "baseline" else fit["alternatives"][k]["dof"]] for k, v in R["alternatives"].items()],
             [None, "0.0", "0.0", "0.0", "0.000", "0", "0"]) + 1
    head(ws, r, ["If no helium were used in the leak test (395 d)", "Peak (ms)", "Helium alone (ms)", "Neon alone (ms)", "Peak, 455 d (ms)"])
    r = rows(ws, r + 1, [[f"Build {k}", v["peak"], v["he"], v["ne"], v["peak_455"]] for k, v in R["no_helium_test"].items()], [None, "0.000", "0.000", "0.000", "0.000"]) + 1
    head(ws, r, ["Neon diffusivity profile: ln D at 80 °C (mm²/day)", "Rise in χ², borosilicate", "Rise in χ², aluminosilicate"])
    a = {x["lnD"]: x["cost"] for x in fit["profile"]["BF"]}; b = {x["lnD"]: x["cost"] for x in fit["profile"]["AS"]}
    rows(ws, r + 1, [[k, a[k] - min(a.values()) if k in a else "", b[k] - min(b.values()) if k in b else ""] for k in sorted(set(a) | set(b))], ["0.00", "0.0", "0.0"])
    widths(ws, [70, 15, 15, 16, 16, 12, 12])

    ws = wb.create_sheet("Inputs")
    ws["A1"] = "Constants and assumptions"; ws["A1"].font = Font(name="Calibri", bold=True, size=12)
    h = Housing()
    head(ws, 3, ["Item", "Value", "Source or reason"])
    rows(ws, 4, [
        ["Line frequency (Hz)", NU0, "TN-031"], ["β helium, neon (Hz/Torr, 0 °C ref)", f"{BETA['He']:.0f}, {BETA['Ne']:.0f}", "TN-031"],
        ["Helium, neon in room air (mTorr)", f"{AIR['He']*1e3:.2f}, {AIR['Ne']*1e3:.2f}", "Standard dry air: 5.24 and 18.18 ppm at 760 Torr. Not in the supplied files."],
        ["Tracer mix", f"{TRACER_HE*100:.1f} % helium", "Certificate, e-log 9 January"],
        ["Open window area, each window (mm²)", CAV_AREA, "LP-2207: Ø2.00 + 1.60 × 1.60, both cavities"],
        ["Gas volume Rev B, Rev D (mm³)", f"{cell_volume(1.4):.2f}, {cell_volume(1.0):.2f}", "Both cavities through-etched, less the solid pill (0.47 mm³)"],
        ["Rate factor Rev D / Rev B", (cell_volume(1.4) * .5) / (cell_volume(1.0) * .3), "Area / (volume × thickness)"],
        ["Helium during leak test (mbar, Torr)", f"{h.he_soak()/.750062:.1f}, {h.he_soak():.1f}", "SOP-118: tracer mix from 50 to 1100 mbar"],
        ["Duration of helium soak (h)", h.soak_h, "4 h hold, plus sniffing, filling and pump-down"],
        ["Helium left after step 4.6, then after 1, 2, 3 added cycles (mTorr)", ", ".join(f"{x:.3g}" for x in R["housing_He_mTorr"]), "Dilution 50/1100, then 50/1050 each cycle"],
        ["Helium in house nitrogen", "fitted from B-07, B-08", "The housing fill comes from the same supply"],
        ["Housing gas pressure at the cell", "constant at the sealed value", "Cold seabed lowers it by about 6 %; ignoring that is slightly cautious"],
        ["Wait in room air at 80 °C before housing seal (days)", f"A {LAST_WAIT['A']:.0f}, B {LAST_WAIT['B']:.0f}, C {LAST_WAIT['C']:.0f} for the last unit; 1 for the first", "Schedule sheet, last seal 18 August"],
        ["Silicon frame", "impermeable", "LP-2207 sheet 2"],
        ["Glass at make-seal", "empty of gas", "Bonded in vacuum before fill, traveller note"],
    ], [None, "General"])
    widths(ws, [58, 42, 80])
    wb._sheets = [wb[n] for n in ("Summary", "Daily_A", "Daily_B", "Daily_C", "Daily_C_recommended", "Options", "Parameters", "Cells", "Checks", "Inputs")]
    for w in wb:
        w.sheet_view.showGridLines = False
        w.page_setup.orientation = "landscape"; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0; w.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(path)
