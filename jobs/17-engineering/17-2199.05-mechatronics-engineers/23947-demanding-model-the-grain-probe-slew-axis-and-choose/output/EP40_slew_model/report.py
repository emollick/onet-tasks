"""Workbook and plots.  No engineering here, only presentation."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.chart import ScatterChart, Reference, Series
from openpyxl.drawing.image import Image
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import slew_model as S
import analysis as A

COL = {"test": "#222222", "model": "#D1495B", "a": "#1F5A7A", "b": "#D98324", "c": "#5A8F5A", "d": "#8C6BB1", "grey": "#8A8A8A"}
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#E4E4E4", "grid.linewidth": 0.6, "axes.titlesize": 8.5, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "legend.frameon": False, "font.family": "DejaVu Sans"})
WALL_NAME = lambda P, w: f"{w / 25.4 * 16:.0f}/16 boom"


def cname(P, c):
    return f"{c[0]}, {WALL_NAME(P, c[1])}"


# ------------------------------------------------------------------------------------------ plots
def plots(R, out):
    P, tr = R["P"], R["traces"]
    fig, ax = plt.subplots(2, 2, figsize=(7.4, 3.7), constrained_layout=True)
    span = {"T1": (0, 5), "T2": (0, 5), "T3": (0, 3), "T4": (-2.7, 4)}
    note = {"T1": "pads fitted to this run", "T2": "drive fitted to this run", "T3": "frequency predicted", "T4": "all predicted"}
    for a, n in zip(ax.flat, P.TESTS):
        d, t0 = tr[n], R["tests"][n].get("t_stop", R["tests"][n]["t0"])
        a.plot(d["t"] - t0, d["test"] / S.G0, color=COL["test"], lw=1.3, label="test")
        a.plot(d["t"] - t0, d["model"] / S.G0, color=COL["model"], lw=0.8, label="model")
        a.set_xlim(*span[n]); a.set_title(f"{n}: {P.TESTS[n]['ext']:.0f} mm, {note[n]}")
        a.set_ylabel("flange accel., g")
        a.set_xlabel("s after the stop" if n == "T4" else "s after release")
    for n, a in zip(P.TESTS, ax.flat):
        if n != "T4":
            m = 1.15 * np.abs(tr[n]["test"]).max() / S.G0; a.set_ylim(-m, m)
    ax[0, 0].legend(ncol=2, loc="upper right")
    fig.savefig(os.path.join(out, "fig1_model_vs_tests.png"), dpi=200); plt.close(fig)

    fig, ax = plt.subplots(figsize=(3.6, 2.75), constrained_layout=True)
    M = R["modes"]; sty = [("-", COL["a"]), ("-", COL["b"]), ("--", COL["a"]), ("--", COL["b"])]
    for c, (ls, co) in zip(M["combos"], sty):
        ax.plot(M["ext"], M["table"][c], ls=ls, color=co, lw=1.4, label=cname(P, c))
    ax.plot(M["ext"], M["mule"], ":", color=COL["grey"], lw=1.2, label="Mule with plates, PG-115-70")
    for n, T in P.TESTS.items():
        if T["gearbox"]:
            ax.plot(T["ext"], R["tests"][n]["ring"]["f"], "o", color=COL["test"], ms=4)
            ax.annotate(n, (T["ext"], R["tests"][n]["ring"]["f"]), xytext=(4, 4), textcoords="offset points", fontsize=7)
    ax.set_xlabel("extension reading, mm"); ax.set_ylabel("first slew mode, Hz"); ax.set_ylim(0, None)
    ax.legend(fontsize=6.3, loc="lower left"); ax.set_title("Production head, drive holding")
    fig.savefig(os.path.join(out, "fig2_mode_vs_extension.png"), dpi=200); plt.close(fig)

    fig, ax = plt.subplots(figsize=(3.6, 2.75), constrained_layout=True)
    i = 5
    for n, co, lw in (("Concept 1", COL["grey"], 1.0), ("Concept 2", COL["b"], 1.0), ("Concept 4", COL["a"], 1.1), ("Recommended", COL["model"], 1.8)):
        m = R["runs"][n]["moves"][i]
        ax.plot(m["t"] - m["stop"], m["y"], color=co, lw=lw, label=n)
    ax.axhspan(-P.SWAY_LIMIT, P.SWAY_LIMIT, color="#DDEBDD", zorder=0); ax.set_xlim(0, 8)
    ax.set_xlabel("s after commanded stop at hole 6"); ax.set_ylabel("probe sway, mm")
    ax.legend(fontsize=6.5, ncol=2, loc="lower right"); ax.set_title("Move 5-6. Band is PS-118 4.3, ±6 mm")
    lim = 1.5 * max(np.abs(R["runs"][n]["moves"][i]["y"][R["runs"][n]["moves"][i]["t"] >= R["runs"][n]["moves"][i]["stop"]]).max() for n in ("Concept 1", "Concept 2"))
    ax.set_ylim(-lim, lim)
    fig.savefig(os.path.join(out, "fig3_sway_hole6.png"), dpi=200); plt.close(fig)

    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.2), constrained_layout=True)
    e = np.array([x[0] for x in R["freq"]]) * 100
    a.plot(e, [x[1]["total"] for x in R["freq"]], "-o", color=COL["model"], ms=3, lw=1.3)
    a.axhline(P.PATTERN_TIME_MAX, color=COL["test"], lw=0.9, ls="--"); a.text(e.max(), P.PATTERN_TIME_MAX + 0.5, "limit 75 s", ha="right", fontsize=7)
    a.set_title("Pattern time"); a.set_ylabel("s")
    b.plot(e, [max(x[1]["gb"], x[1]["gb_aid"]) for x in R["freq"]], "-o", color=COL["a"], ms=3, lw=1.3)
    b.axhline(R["runs"]["Recommended"]["T2B"], color=COL["test"], lw=0.9, ls="--"); b.text(e.max(), R["runs"]["Recommended"]["T2B"] + 8, "T2B 640 N·m", ha="right", fontsize=7)
    b.set_ylim(0, 720); b.set_title("Peak gearbox torque, worst wind direction"); b.set_ylabel("N·m")
    for x in (a, b):
        x.set_xlabel("real frequency against model, %")
    fig.savefig(os.path.join(out, "fig4_frequency_error.png"), dpi=200); plt.close(fig)


# ------------------------------------------------------------------------------------------ workbook helpers
def _F(**k):
    return Font(name="Calibri", **{"size": 11, **k})


HEAD = PatternFill("solid", fgColor="1F3B4D"); SUB = PatternFill("solid", fgColor="E6EDF1")
GOOD, BAD = PatternFill("solid", fgColor="DCEFDC"), PatternFill("solid", fgColor="F6D5D5")
THIN = Side(style="thin", color="C9D1D6"); BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


class Sheet:
    def __init__(self, wb, name, title, widths, note=None, left=(1,), one_page=True):
        self.ws = wb.create_sheet(name); self.r = 1; self.left = left
        self.ws.sheet_view.showGridLines = False
        for i, w in enumerate(widths, 1):
            self.ws.column_dimensions[get_column_letter(i)].width = w
        self.n = len(widths)
        c = self.ws.cell(1, 1, title); c.font = _F(bold=True, size=14, color="1F3B4D"); self.r = 2
        self.ws.page_setup.orientation = "landscape"; self.ws.page_setup.fitToWidth = 1; self.ws.page_setup.fitToHeight = 1 if one_page else 0
        self.ws.sheet_properties.pageSetUpPr.fitToPage = True
        if note:
            self.text(note)
        self.r += 1

    def text(self, s, bold=False, height=None):
        for line in ([s] if isinstance(s, str) else s):
            c = self.ws.cell(self.r, 1, line); c.font = _F(bold=bold, color="333333"); c.alignment = Alignment(wrap_text=True, vertical="top")
            self.ws.merge_cells(start_row=self.r, start_column=1, end_row=self.r, end_column=self.n)
            w = sum(self.ws.column_dimensions[get_column_letter(i)].width for i in range(1, self.n + 1))
            self.ws.row_dimensions[self.r].height = 15 * max(1, int(np.ceil(len(line) * 1.08 / w)))
            self.r += 1

    def section(self, s):
        c = self.ws.cell(self.r, 1, s); c.font = _F(bold=True, size=11, color="1F3B4D"); self.r += 1

    def header(self, cols):
        for i, h in enumerate(cols, 1):
            c = self.ws.cell(self.r, i, h); c.fill, c.font, c.border = HEAD, _F(bold=True, color="FFFFFF"), BOX
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i in self.left else "center")
        longest = max(len(h) / max(6, self.ws.column_dimensions[get_column_letter(i)].width - 2) for i, h in enumerate(cols, 1))
        self.ws.row_dimensions[self.r].height = 15 * (int(np.ceil(longest)) + 0.7 * (longest > 1)) + 4; self.r += 1

    def row(self, vals, fmt=None, bold=False, fill=None):
        for i, v in enumerate(vals, 1):
            if isinstance(v, (np.floating, np.integer)):
                v = v.item()
            if isinstance(v, (bool, np.bool_)):
                v = "PASS" if v else "FAIL"
            c = self.ws.cell(self.r, i, v); c.border = BOX; c.font = _F(bold=bold)
            f = fmt[i - 1] if fmt else None
            if f and isinstance(v, (int, float)):
                c.number_format = f
            c.alignment = Alignment(horizontal="left" if i in self.left else "center", vertical="center", wrap_text=True)
            if fill:
                c.fill = fill
            if v == "PASS":
                c.fill = GOOD
            elif isinstance(v, str) and v.startswith("FAIL"):
                c.fill = BAD
        need = max((len(v) / max(5, self.ws.column_dimensions[get_column_letter(i)].width + 1) for i, v in enumerate(vals, 1) if isinstance(v, str)), default=1)
        if need > 1:
            self.ws.row_dimensions[self.r].height = 15 * int(np.ceil(need))
        self.r += 1

    def gap(self):
        self.r += 1


def settings_text(P, cfg):
    if "table" in cfg:
        return "One motion-table row per move, see Drive_settings"
    return f"{cfg['vel']:.2f} rad/s, {cfg['acc']:.2f} rad/s², F1 {cfg['F1']} ms, F2 {cfg['F2']} ms, every move"


def pattern_sheet(wb, name, title, P, r):
    cfg = r["cfg"]; G = P.GEARBOXES[cfg["gearbox"]]
    sh = Sheet(wb, name, title, [11, 9, 14, 11, 9, 9, 13, 9, 10, 10, 10, 12, 9, 13, 13, 12, 12, 12, 12],
               [f"{cfg['gearbox']}, {WALL_NAME(P, cfg['wall'])}. Slew: {settings_text(P, cfg)}. Extension 600 mm/s, 1000 mm/s² (frozen).",
                "Each move starts from rest. Start of down-feed = commanded stop plus the wait for sway to stay inside ±6 mm (PS-118 4.3). No wait is needed at park."])
    if r["rpm"] > P.MOTOR_SPEED_MAX:
        sh.text(f"This concept cannot run as written: {cfg['vel']:.2f} rad/s needs {r['rpm']:.0f} rpm and the drive trips above {P.MOTOR_SPEED_MAX:.0f} rpm. The table shows what would happen if it did not trip.", bold=True)
    if r["mot"] > P.MOTOR_PEAK:
        sh.text(f"Motor demand passes {P.MOTOR_PEAK:.0f} N·m. The real drive would clamp the current and can trip on following error (AN-31 section 5). The table assumes it does not.", bold=True)
    sh.section("Move by move")
    sh.header(["Move", "Slew angle, deg", "Extension reading, mm", "Motor speed, rpm", "Slew stop, s", "Ext. stop, s", "Commanded stop, s", "Mode at stop, Hz",
               "Peak sway after stop, mm", "Wait for ±6 mm, s", "Move total, s", "Clock at down-feed, s", "Steady offset, mm",
               "Gearbox peak, N·m (4.4a)", "Gearbox peak, wind behind, N·m", "Motor peak, N·m (4.4b)", "Motor, wind behind, N·m", "4.4 (a) and (b) peaks", "Motor speed"])
    f = [None, "0.0", None, "0", "0.00", "0.00", "0.00", "0.00", "0.0", "0.00", "0.00", "0.0", "0.0", "0", "0", "0.0", "0.0", None, None]
    for m in r["moves"]:
        sh.row([m["move"], m["dist"], f"{m['ext0']:.0f} to {m['ext1']:.0f}", m["rpm"], m["te_slew"], m["te_ext"], m["stop"], m["f_stop"], m["resid"],
                "-" if m["last"] else m["settle"], m["ready"], m["clock_ready"], m["offset"], m["gb"], m["gb_aid"], m["mot"], m["mot_aid"],
                m["gb"] <= G["T2B"] and m["mot"] <= P.MOTOR_PEAK, m["rpm"] <= P.MOTOR_SPEED_MAX], f)
    moving = sum(m["stop"] for m in r["moves"])
    sh.row(["Pattern", "", "", r["rpm"], "", "", moving, "", max(m["resid"] for m in r["moves"][:-1]), r["settle_total"], moving + r["settle_total"], r["total"],
            max(m["offset"] for m in r["moves"]), r["gb"], r["gb_aid"], r["mot"], r["mot_aid"], r["gb"] <= r["T2B"] and r["mot"] <= P.MOTOR_PEAK, r["rpm"] <= P.MOTOR_SPEED_MAX], f, bold=True, fill=SUB)
    sh.text(["Clock: the last row adds seven 7.0 s probe cycles. Peak sway at park does not count against 4.3.",
             "Gearbox peak (4.4a): model torque plus wind, 1° slope and friction, all opposing the motion. Wind behind: wind and slope push the boom along instead, which is worse when braking. PS-118 does not ask for it; it is shown for information."])
    sh.gap(); sh.section("PS-118 section 4")
    ws = sh.ws
    for c, h in zip((1, 4, 7, 10), ("Clause", "Model", "Limit", "Result")):
        x = ws.cell(sh.r, c, h); x.fill, x.font = HEAD, _F(bold=True, color="FFFFFF")
        for k in range(c, c + (3 if c < 10 else 1)):
            ws.cell(sh.r, k).fill = HEAD
    sh.r += 1
    for k, v in clauses(P, r):
        for c, val in zip((1, 4, 7, 10), (k, v[0], v[1], "PASS" if v[2] else "FAIL")):
            x = ws.cell(sh.r, c, val)
            if c == 10:
                x.fill = GOOD if v[2] else BAD; x.alignment = Alignment(horizontal="center")
        sh.r += 1
    ws.freeze_panes = "B4"


def clauses(P, r):
    """Checks plus the two clauses that are met by how the sequence is built."""
    c = list(r["checks"].items())
    k = [i for i, x in enumerate(c) if x[0].startswith("4.4a")][0]
    c.insert(k, ("4.3 Sway at probe entry", (f"waits {r['settle_total']:.1f} s in total", "inside ±6 mm first", True)))
    c.append(("4.7 Holding", ("drive enabled", "drive enabled", True)))
    return c


def workbook(R, path):
    P, runs, cal = R["P"], R["runs"], R["cal"]
    wb = Workbook(); wb.remove(wb.active)
    rec = runs["Recommended"]

    sh = Sheet(wb, "Summary", "EP-40 slew axis: results against PS-118 section 4", [34, 25, 25, 25, 25, 27],
               "Written by run_all.py from params.py and the four test files. Values are model output, not formulas: change params.py and run again. Units: kg, mm, N·m, s.")
    sh.header(["", *[n for n in runs]])
    sh.row(["Gearbox"] + [r["cfg"]["gearbox"] for r in runs.values()]); sh.row(["Boom"] + [WALL_NAME(P, r["cfg"]["wall"]) for r in runs.values()])
    sh.row(["Motion"] + ["trapezoid, no filter" if r["cfg"].get("F1", 1) == 0 else (f"F1 {r['cfg']['F1']} ms, all moves" if "F1" in r["cfg"] else "rows and filters per move") for r in runs.values()])
    names = [k for k, _ in clauses(P, rec)]
    for i, k in enumerate(names):
        sh.row([k + " (limit " + clauses(P, rec)[i][1][1] + ")" if not k.startswith(("4.3", "4.4a", "4.7")) else k] +
               [("" if clauses(P, r)[i][1][2] else "FAIL: ") + clauses(P, r)[i][1][0] + (f" of {r['T2B']:.0f}" if k.startswith("4.4a") else "") for r in runs.values()])
    sh.row(["Meets section 4"] + [r["ok"] for r in runs.values()], bold=True)
    sh.gap(); sh.section("Time lost waiting for sway, and worst sway at a hole")
    sh.header(["", *runs]); sh.row(["Waiting in the pattern, s"] + [r["settle_total"] for r in runs.values()], [None] + ["0.0"] * 5)
    sh.row(["Worst sway after a stop, mm"] + [max(m["resid"] for m in r["moves"][:-1]) for r in runs.values()], [None] + ["0.0"] * 5)
    sh.row(["First mode at hole 2, Hz"] + [r["moves"][1]["f_stop"] for r in runs.values()], [None] + ["0.00"] * 5)
    sh.row(["Motor peak, wind behind, N·m"] + [r["mot_aid"] for r in runs.values()], [None] + ["0.0"] * 5)
    sh.row(["Gearbox peak, wind behind, N·m"] + [r["gb_aid"] for r in runs.values()], [None] + ["0"] * 5)
    sh.gap(); sh.text("Motor speed is not a PS-118 clause. It is the drive trip point in the parameter book. Wind-behind torques are for information (see the P7 sheets).")

    sh = Sheet(wb, "Drive_settings", "Recommended motion table, HX drive (AN-31)", [8, 12, 15, 17, 14, 17, 17, 11, 11, 15, 16],
               "Type one row per move. Acceleration and deceleration are equal. Filter times latch at the start of a row, with the axis at commanded standstill, so each row must wait for the probe-clear input.")
    sh.header(["Row", "Move", "Target angle, deg", "Target position, counts", "Velocity, rpm", "Acceleration, rev/s²", "Deceleration, rev/s²", "F1, ms", "F2, ms", "Velocity at slew, rad/s", "Accel. at slew, rad/s²"])
    for r in A.drive_rows(P, P.RECOMMENDED):
        sh.row([r["row"], r["move"], r["angle"], r["counts"], r["rpm"], r["acc"], r["acc"], r["F1"], r["F2"], r["vel_slew"], r["acc_slew"]],
               ["0", None, "0.00", "#,##0", "0", "0", "0", "0", "0", "0.000", "0.000"])
    sh.gap(); sh.text([f"Counts are from park = 0, CCW positive, {P.ENCODER_COUNTS:,} counts per motor rev, {S.motor_ratio(P, P.RECOMMENDED['gearbox']):.2f} motor revs per slew rev. Check direction sign and encoder scaling in the drive before the first move.",
                       "Velocity is an upper limit. The short moves do not reach it."] + [f"CHECK: {x}" for x in A.check_settings(P, P.RECOMMENDED)])

    sh = Sheet(wb, "Tests_vs_model", "Model against TR-0426 runs T1 to T4", [8, 42, 8, 12, 12, 12, 14, 26],
               "Four numbers were tuned to the tests: pad stiffness (T1), drive stiffness beyond the gearhead (T2), and two damping numbers (T1 to T3). Everything marked prediction was not used in tuning.", left=(1, 2))
    sh.header(["Run", "Quantity", "Unit", "Test", "Model", "Difference", "Difference, %", "Used for tuning?"])
    for n, q, u, a, b, t in R["compare"]:
        d = "0.000" if u == "Hz" and "First" in q else ("0.00" if u in ("g", "N.m", "mm") else ("0.0" if u == "Hz" else "#,##0.0"))
        sh.row([n, q, u.replace("N.m", "N·m"), a, b, b - a, round(100 * (b / a - 1), 1) + 0.0, t], [None, None, None, d, d, d, "+0.0;-0.0;0.0", None])
    sh.gap(); sh.ws.add_image(_img(path, "fig1_model_vs_tests.png", 900), f"A{sh.r}")

    sh = Sheet(wb, "Ringdown_detail", "Frequency and damping against sway, three-cycle windows", [8, 13, 15, 15, 17, 17],
               "Test data only, as reduced from the CSV files. Frequency does not shift as the sway dies away, so lash is not showing. Damping falls as sway falls.", one_page=False)
    sh.header(["Run", "Time, s", "Sway at flange, mm", "Frequency, Hz", "Damping, % critical", "± one std. error"])
    for n in P.TESTS:
        for x in R["tests"][n]["ring"]["rows"]:
            sh.row([n, x[0], x[3], x[1], 100 * x[2], 100 * x[5]], [None, "0.00", "0.0", "0.000", "0.00", "0.00"])

    M = R["modes"]
    sh = Sheet(wb, "Mode_vs_extension", "First slew mode against extension, Hz", [18, 17, 17, 17, 17, 19, 19],
               f"Production head {A.head_mass(P):.1f} kg, drive holding, for each boom and drive. The last two columns are the mule with {P.PLATE_MASS:.0f} kg plates, for comparison with the tests.")
    top = sh.r
    sh.header(["Extension, mm"] + [cname(P, c) for c in M["combos"]] + ["Mule, drive holding", "Mule, lock pin in"])
    for i, x in enumerate(M["ext"]):
        sh.row([x] + [M["table"][c][i] for c in M["combos"]] + [M["mule"][i], M["mule_pin"][i]], ["0"] + ["0.00"] * 6)
    last = sh.r - 1
    ch = ScatterChart(); ch.style = 2; ch.height, ch.width = 9.5, 17; ch.title = "First slew mode, production head"
    ch.x_axis.title, ch.y_axis.title = "Extension reading, mm", "Hz"; ch.x_axis.scaling.min, ch.x_axis.scaling.max = P.EXT_MIN - 100, P.EXT_MAX + 100
    ch.y_axis.scaling.min = 0; ch.x_axis.delete = ch.y_axis.delete = False; ch.x_axis.number_format = "0"; ch.y_axis.number_format = "0.0"; ch.legend.position = "b"
    for k in range(4):
        se = Series(Reference(sh.ws, min_col=2 + k, min_row=top + 1, max_row=last), Reference(sh.ws, min_col=1, min_row=top + 1, max_row=last), title=cname(P, M["combos"][k]))
        se.marker.symbol = "none"; se.graphicalProperties.line.solidFill = ("1F5A7A", "D98324", "5A8F5A", "8C6BB1")[k]; se.graphicalProperties.line.width = 22000; se.smooth = False
        ch.series.append(se)
    sh.ws.add_chart(ch, f"I{top}")
    sh.gap(); sh.section("At the holes of P7")
    sh.header(["Stop"] + [cname(P, c) for c in M["combos"]] + ["Extension, mm", "Period, PG and 3/16, ms"])
    for i, x in enumerate(A.pattern(P)[2][:-1]):
        f = [R["modes_holes"][c][i] for c in M["combos"]]
        sh.row([P.STOP_NAMES[i]] + f + [x, 1e3 / f[0]], [None] + ["0.00"] * 4 + ["0", "0"])
    sh.gap(); sh.section("Where the sway comes from at hole 2, % of first-mode strain energy")
    sh.header(["Part"] + [f"{n}" for n in R["budget"]])
    for k in R["budget"]["Concept 1"]:
        sh.row([k] + [R["budget"][n][k] for n in R["budget"]], [None] + ["0"] * 3)

    for n, r in runs.items():
        pattern_sheet(wb, n.replace("Concept ", "P7_Concept_") if n != "Recommended" else "P7_Recommended", f"Pattern P7, {n}: {r['cfg']['title']}", P, r)

    sh = Sheet(wb, "Sensitivity", "How far off can the model be?", [70, 14, 12, 16, 18, 14, 10, 64],
               "The recommended motion table is held fixed unless the line says otherwise. Torques are the worse of wind opposing and wind behind; PASS or FAIL uses the PS-118 4.4 reading (wind opposing).", left=(1, 8))
    head = ["Case", "Pattern time, s", "Waiting, s", "Worst sway at a hole, mm", "Gearbox peak, N·m", "Motor peak, N·m", "PS-118", "Fails on"]
    fm = [None, "0.0", "0.0", "0.0", "0", "0.0", None, None]
    line = lambda n, r: sh.row([n, r["total"], r["settle_total"], max(m["resid"] for m in r["moves"][:-1]), max(r["gb"], r["gb_aid"]), max(r["mot"], r["mot_aid"]), r["ok"], ", ".join(k for k, v in r["checks"].items() if not v[2])], fm)
    sh.section("Real frequency different from the model at every reach"); sh.header(head)
    for e, r in R["freq"]:
        line(f"{e*100:+.0f} %" if e else "Model as is", r)
    sh.text("The motion table does not pass even with the model as it is. Run tune.py." if R["freq_low"] is None else f"Lowest frequency that still passes: {100*R['freq_low']:.1f} %.")
    sh.gap(); sh.section("One cause at a time"); sh.header(head)
    for n, r in R["what"]:
        line(n, r)
    sh.gap(); sh.section("Other hardware, and concepts with their obvious fault corrected"); sh.header(head)
    for n, r in R["other"]:
        line(n, r)
    sh.gap(); sh.section("The four concepts as written, with the frequency 15 % off either way"); sh.header(head)
    for n, e, r in R["band"]:
        line(f"{n}, {e*100:+.0f} %", r)
    sh.gap(); sh.ws.add_image(_img(path, "fig4_frequency_error.png", 860), f"A{sh.r}")

    sh = Sheet(wb, "Model_basis", "Fitted values, assumptions and self-checks", [64, 20, 14, 76], left=(1, 4))
    sh.section("Stiffness at the slew axis and fitted values"); sh.header(["Item", "Value", "Unit", "Source"])
    kg = S.gearhead_stiffness(P, "PG-115-70")
    for x in [("Column twist", S.column_stiffness(P), "N·m/rad", "Pipe section and height from PB-01 and GA-01"),
              ("PG-115-70 gearhead", kg, "N·m/rad", "24 N·m/arcmin, Marlow 4107-EN, times ratio squared"),
              ("CX-40-100 gearhead", S.gearhead_stiffness(P, "CX-40-100"), "N·m/rad", "96 N·m/arcmin, Marlow 4107-EN, times ratio squared"),
              ("Pinion shaft, mesh and bracket", cal["k_mount"], "N·m/rad", "Fitted to T2. Poorly defined on its own; the gearhead plus this value is well defined"),
              ("Drive as measured (the two above in series)", 1 / (1 / kg + 1 / cal["k_mount"]), "N·m/rad", "T2"),
              ("Pads, sideways, per set", cal["k_pad"] * 1e3, "N/mm", "Fitted to T1. Checked on T3"),
              ("Damping at small sway", 100 * cal["zeta0"], "% critical", "Fitted to T1 to T3"),
              ("Added damping per mm of flange sway", 100 * cal["zeta1"], "%/mm", "Fitted to T1 to T3"),
              ("Inertia about slew axis at hole 2, 3/16 boom, rotor excluded", runs["Concept 1"]["boom"].inertia(A.pattern(P)[2][2]), "kg·m²", "PB-01 masses"),
              ("Same, 5/16 boom", runs["Concept 3"]["boom"].inertia(A.pattern(P)[2][2]), "kg·m²", "Tube masses scaled by steel area"),
              ("5/16 boom, outer and inner tube mass", f"{runs['Concept 3']['boom'].m_outer:.0f} and {runs['Concept 3']['boom'].m_inner:.0f}", "kg", "Tube masses scaled by steel area"),
              ("Wind and slope moment at hole 2", rec["boom"].steady_load(A.pattern(P)[2][2])[1], "N·m", "PS-118 4.5"),
              ("Free play at the probe, hole 2, data-sheet lash", A.lash_at_probe(P, "PG-115-70", A.pattern(P)[1][2]), "mm", "4 arcmin gearhead and 0.05 mm mesh. Added to the 4.6 check"),
              ("Slew friction at which the gearbox reaches T2B", R["friction_room"], "N·m", "Recommended motion; shop value is 90 N·m")]:
        sh.row(x, [None, "#,##0" if not isinstance(x[1], str) and x[1] > 50 else "0.000", None, None])
    sh.gap(); sh.section("Self-checks, no test data used"); sh.header(["Check", "Result", "Unit", ""])
    for n, v, u in R["selfcheck"]:
        sh.row([n, v, u, ""], [None, "0.00", None, None])
    sh.gap(); sh.section("Assumptions")
    for s in ASSUME:
        sh.text("•  " + s)
    sh.gap(); sh.section("Left out")
    for s in LEFT_OUT:
        sh.text("•  " + s)

    nums = memo_numbers(R)
    sh = Sheet(wb, "Memo_numbers", "Every number quoted in the memo", [84, 18, 14], "So any figure in the memo can be traced and will change if params.py changes.", one_page=False)
    sh.header(["Quantity", "Value", "Unit"])
    for n, v, u, f in nums:
        sh.row([n, v, u], [None, f, None])
    wb.save(path)


ASSUME = [
    "The boom bends sideways about its weak axis. Width is horizontal (GA-01 note 1).",
    "The motor holds its angle. TR-0426 note 4 saw at most 3° at the motor shaft, about 0.6 mm at the probe.",
    "The lock pin bypasses the drive but not the column, so T1 and T3 still contain column twist.",
    "The mount stiffness found with the PG-115 is kept for the CX-40. The pads are kept for the 5/16 boom.",
    "Pad stiffness and damping are the same with the production head as with the plates. No run was made with the heavier head.",
    "Each move starts from rest. Carrying leftover sway forward is a line on the Sensitivity sheet.",
    "Mesh and gearbox losses count against us in both directions. T4 braking torque supports this.",
    "Motor RMS assumes wind and slope oppose every move and are held through every probe cycle.",
    "Eight moves in 73 s is about 400 moves an hour, two torque peaks each, inside the 1,000 cycles an hour that T2B allows.",
    "Steel E 200,000 MPa and G 77,000 MPa, handbook values.",
]
LEFT_OUT = [
    "Vertical bounce, twisting of the boom tube, tube-wall buzz, hose swing.",
    "Lash in the motion. The tests show no frequency shift down to 1 mm of sway. Data-sheet lash is added to the steady position check.",
    "Cold or hot values for pads and slew friction. Nothing was measured outside 66 to 69 °F. Covered by sensitivity cases only.",
    "Gusts. PS-118 asks for steady wind.",
    "Extra telescope and screw load from the heavier 5/16 inner tube. CN-009 would have to be checked if that boom came back.",
]


def memo_numbers(R):
    """(name, value, unit, number format).  The memo takes its figures from this list."""
    P, runs, cal = R["P"], R["runs"], R["cal"]; o = []
    add = lambda n, v, u="", f="0.0": o.append((n, float(v) if not isinstance(v, str) else v, u, f))
    for n, r in runs.items():
        add(f"{n}: pattern time", r["total"], "s"); add(f"{n}: waiting for sway", r["settle_total"], "s")
        add(f"{n}: worst sway at a hole", max(m["resid"] for m in r["moves"][:-1]), "mm")
        add(f"{n}: gearbox peak (4.4a)", r["gb"], "N·m", "0"); add(f"{n}: gearbox peak, wind behind", r["gb_aid"], "N·m", "0")
        add(f"{n}: motor peak", r["mot"], "N·m"); add(f"{n}: motor RMS", r["rms"], "N·m"); add(f"{n}: motor speed", r["rpm"], "rpm", "0"); add(f"{n}: steady position", r["offset"], "mm")
    m1 = {c: R["modes_holes"][c] for c in R["modes"]["combos"]}; c = R["modes"]["combos"]; b = m1[c[0]]
    for i, s in enumerate(P.STOP_NAMES[:-1]):
        add(f"First mode at stop {s}, PG-115-70 and 3/16", b[i], "Hz", "0.00")
    add("CX-40 raises the first mode at hole 2 by", 100 * (m1[c[1]][2] / b[2] - 1), "%"); add("5/16 boom raises the first mode at hole 2 by", 100 * (m1[c[2]][2] / b[2] - 1), "%")
    i1, i3 = (runs[f"Concept {k}"]["boom"].inertia(A.pattern(P)[2][2]) for k in (1, 3)); add("5/16 boom raises slew inertia at hole 2 by", 100 * (i3 / i1 - 1), "%")
    b1, b3 = runs["Concept 1"]["boom"], runs["Concept 3"]["boom"]; add("5/16 boom adds tube mass", b3.m_outer + b3.m_inner - b1.m_outer - b1.m_inner, "kg", "0")
    for k, v in R["budget"]["Concept 1"].items():
        add(f"Sway share at hole 2: {k}", v, "%", "0")
    for n, q, u, x, y, t in R["compare"]:
        if q.startswith(("First", "Peak", "Second")) or n == "T4" and "sway" in q:
            u = u.replace("N.m", "N·m"); add(f"{n} {q}: test", x, u, "0.000" if q.startswith("First") else "0.00"); add(f"{n} {q}: model", y, u, "0.000" if q.startswith("First") else "0.00"); add(f"{n} {q}: difference", 100 * (y / x - 1), "%", "+0.0;-0.0")
    add("Lowest frequency error that still passes", "none" if R["freq_low"] is None else 100 * R["freq_low"], "%"); add("Highest frequency error tried (passes)" if R["freq"][-1][1]["ok"] else "Highest frequency error tried (fails)", 100 * R["freq"][-1][0], "%", "0")
    for e, r in R["freq"]:
        if e < -0.15:
            add(f"Pattern time with frequency {e*100:.0f} %", r["total"], "s")
    for n, r in R["what"] + R["other"]:
        add(f"{n}: pattern time", r["total"], "s"); add(f"{n}: gearbox peak (4.4a)", r["gb"], "N·m", "0"); add(f"{n}: gearbox peak, either wind", max(r["gb"], r["gb_aid"]), "N·m", "0"); add(f"{n}: motor speed", r["rpm"], "rpm", "0"); add(f"{n}: section 4", "PASS" if r["ok"] else "FAIL")
    add("Slew friction at which gearbox reaches T2B", R["friction_room"], "N·m", "0")
    add("Damping at small sway", 100 * cal["zeta0"], "%", "0.00"); add("Pads, per set", cal["k_pad"] * 1e3, "N/mm", "0")
    for n, v, u in R["selfcheck"]:
        add(n, v, u, "0.00")
    return o


def _img(path, name, width):
    im = Image(os.path.join(os.path.dirname(path), name)); im.height = int(im.height * width / im.width); im.width = width
    return im
