#!/usr/bin/env python3
"""
Project 26-0147: KM-150 vs KM-120E durability analysis.

Reads the project files exactly as delivered and writes the results workbook.

    python analyze_26-0147.py                          (files in ./inputs, results to ./output)
    python analyze_26-0147.py --in DIR --out DIR       (other folders)
    python analyze_26-0147.py --charts DIR             (also save the two charts as PNG)

Needs Python 3.9+ with numpy, pandas, scipy 1.11+, openpyxl (and matplotlib for --charts).
If LibreOffice is installed the workbook is recalculated once so that previewers show values;
Excel recalculates it on opening either way.

What it does
  1. Checks the station current against the load bank's own shunt (finds the ST-3 error).
  2. Cell voltage at 0.80 A/cm2 from the polarization curves. Two repairs:
       RTL-2607 at 0, 500, 1000 h: station read 80 A while the stack carried 82 A
                                   -> read the cell's own curve at a true 80 A.
       RTL-2601 at 2500 h:         run without the overnight recovery -> not used.
  3. Decay rate per cell = straight-line slope through all usable checkpoints.
  4. Crossover per cell = LSV current with the electrical-short part (slope) removed.
  5. Compares MEAs with the STACK as the unit, and splits KM-120E by membrane roll.
  6. Projects to the two end-of-life limits in RTL-TP-0412 section 3.
"""
import argparse, os, shutil, subprocess, tempfile
from datetime import datetime
import numpy as np
import pandas as pd
from scipy import stats
from scipy.interpolate import PchipInterpolator
from scipy.optimize import curve_fit
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L

# ---------------------------------------------------------------- settings
HOURS = [0, 500, 1000, 1500, 2000, 2500]
CELLS = [f"c{i:02d}" for i in range(1, 11)]
AREA = 100.0                    # cm2, test plan section 2, confirmed by T. Patterson 9 Dec 2026
I_RATED = 80.0                  # A, = 0.80 A/cm2
# MC-2609-114, CT SN 40233 on ST-3, reference A / display A at the five test points
CT3_FACTOR = float(np.mean([20.51/20, 40.99/40, 82.01/80, 122.99/120, 164.00/160]))
CT3_STACK, CT3_LAST_H = "RTL-2607", 1240          # station log 17 Sep 2026: CT swapped at 1240 h
NO_RECOVERY = ("RTL-2601", 2500)                  # station log 2 Jun 2026: chiller down, no soak
LSV_WINDOW = (0.35, 0.60)       # V, limiting-current region used for the straight-line fit
V_LOSS, X_LIMIT = 0.10, 10.0    # end of life: 10 % voltage loss / 10 mA/cm2 in any one cell
PILOT_START = datetime(2026, 11, 2, 8, 0)         # "morning of Nov 2"; 08:00 assumed
GOOD, BAD = "26-0688", "26-0719"                  # the two KM-120E membrane rolls


# ---------------------------------------------------------------- read
def load(folder):
    f = lambda n: os.path.join(folder, n)
    cells = pd.read_excel(f("26-0147_stack_build_records.xlsx"), sheet_name="Cells")
    cells = cells.iloc[:, [0, 1, 2, 3, 4, 6, 9, 10]]
    cells.columns = ["stack", "cell", "serial", "mea", "roll", "gdl", "thick_um", "screen"]
    st = pd.read_excel(f("26-0147_stack_build_records.xlsx"), sheet_name="Stacks")
    cells = cells.merge(st.rename(columns={"Stack": "stack", "Station": "station"})[["stack", "station"]], on="stack")
    book = pd.ExcelFile(f("26-0147_polcurves.xlsx"))
    pol = pd.concat([book.parse(s, header=3).assign(stack=s) for s in book.sheet_names], ignore_index=True)
    lsv = pd.read_csv(f("26-0147_LSV_all.csv"))
    dur = pd.concat([pd.read_csv(f(f"26-0147_durability_C{c}.csv")) for c in (1, 2)], ignore_index=True)
    eliz = pd.read_excel(f("quicklook_MEA_Dec7.xlsx"), sheet_name="Crossover").iloc[:, [0, 2, 3]]
    eliz.columns = ["stack", "cell", "x04_mA"]
    return cells, pol, lsv, dur, eliz


# ---------------------------------------------------------------- voltage
def check_current(dur):
    """Load-bank shunt / station display. A step inside a run means one of them moved."""
    r = (dur.I_aux_A / dur.I_A).groupby([dur["stack"], np.where(dur.run_h <= CT3_LAST_H, "to1240", "after")]).mean()
    return r.unstack()[["to1240", "after"]]


def checkpoint_voltage(pol):
    rows = []
    for (s, h), g in pol.groupby(["stack", "checkpoint_h"]):
        g = g.sort_values("i_set_A_cm2")
        at = int(np.argmin(abs(g.i_set_A_cm2.values - I_RATED / AREA)))
        bad_ct = s == CT3_STACK and h < CT3_LAST_H
        for c in range(10):
            v = g[f"{CELLS[c]}_V"].values
            used = float(PchipInterpolator(g.I_A.values * CT3_FACTOR, v)(I_RATED)) if bad_ct else v[at]
            rows.append((s, c + 1, h, v[at], np.nan if (s, h) == NO_RECOVERY else used))
    hfr = pol.groupby(["stack", "checkpoint_h"]).HFR_stack_mohm.mean().unstack()
    return pd.DataFrame(rows, columns=["stack", "cell", "h", "v_raw", "v"]), hfr


def onload(dur):
    """Cell-mean on-load voltage (mV). RTL-2603 cell 6 reads 0 from 812 to 844 h: left out there."""
    v = dur[[f"{c}_V" for c in CELLS]].where(lambda x: x > 0.3)
    return dur.assign(**{f"{c}_V": v[f"{c}_V"] for c in CELLS})


def recoverable(dur, volts):
    """Checkpoint voltage (after recovery) minus the last 24 h on load before it, mV."""
    out = {}
    cols = [f"{c}_V" for c in CELLS]
    for s, g in dur.groupby("stack"):
        for h in HOURS[1:]:
            e = g[(g.run_h > h - 24) & (g.run_h <= h)][cols].mean().mean()
            p = volts[(volts["stack"] == s) & (volts.h == h)].v_raw.mean()
            out[s, h] = (p - e) * 1e3
    return pd.Series(out).unstack()


def plateau(dur, rate):
    """Time constant of the recoverable part: fit the first stretch after each recovery, up to the first stop."""
    cols = [f"{c}_V" for c in CELLS]
    amp, tau = [], []
    for s, g in dur.groupby("stack"):
        m = g[cols].mean(axis=1).values * 1e3 + rate[s] * g.run_h.values / 1e3
        for h in HOURS[:-1]:
            w = (g.run_h.values > h) & (g.run_h.values <= h + 500)
            x, y = g.run_h.values[w] - h, m[w]
            jump = np.where(np.diff(pd.Series(y).rolling(3, center=True).mean()) > 0.9)[0]
            n = jump[0] - 2 if len(jump) else len(x)
            if n < 100:
                continue
            p, _ = curve_fit(lambda x, a, b, c: a - b * (1 - np.exp(-x / c)), x[:n], y[:n], p0=[y[0], 8, 120])
            amp.append(p[1]); tau.append(p[2])
    return np.median(amp), np.median(tau), len(amp)


# ---------------------------------------------------------------- crossover
def crossover(lsv):
    rows = []
    for (s, h), g in lsv.groupby(["stack", "checkpoint_h"]):
        w = g.E_V.between(*LSV_WINDOW)
        for c in range(10):
            y = g[f"{CELLS[c]}_mA"] / AREA
            slope, icpt = np.polyfit(g.E_V[w], y[w], 1)
            rows.append((s, c + 1, h, icpt, slope, float(y[np.isclose(g.E_V, 0.4)].iloc[0])))
    return pd.DataFrame(rows, columns=["stack", "cell", "h", "x", "short", "x04"])


def growth_models(xw):
    """Which growth law predicts the 2500 h reading from 0-2000 h data? Roll 26-0719 only."""
    h = np.array(HOURS, float)
    laws = {"straight line": (lambda z: z, lambda z: z),
            "exponential": (np.log, np.exp),
            "steady thinning (1/crossover falls on a straight line)": (lambda z: 1 / z, lambda z: 1 / z)}
    out = []
    for name, (f, inv) in laws.items():
        miss, first = [], []
        for y in xw.values:
            miss.append(inv(np.polyval(np.polyfit(h[:5], f(y[:5]), 1), 2500.0)) - y[5])
            p = np.polyfit(h, f(y), 1)
            first.append((f(X_LIMIT) - p[1]) / p[0])
        out.append((name, np.mean(miss), np.sqrt(np.mean(np.square(miss))), min(first), np.median(first)))
    return out


def welch(a, b):
    r = stats.ttest_ind(a, b, equal_var=False)
    ci = r.confidence_interval()
    return np.mean(a) - np.mean(b), ci.low, ci.high, r.pvalue


# ---------------------------------------------------------------- workbook helpers
FONT = "Calibri"
HEAD = PatternFill("solid", fgColor="1F3A4D")
NOTE = PatternFill("solid", fgColor="FFF2CC")
REDF = PatternFill("solid", fgColor="F8D9CF")
GRNF = PatternFill("solid", fgColor="DDEBE6")
THIN = Side(style="thin", color="D0D5D9")


class Sheet:
    def __init__(self, wb, name, title, intro, widths, freeze=None, landscape=True):
        self.ws = ws = wb.create_sheet(name)
        ws["A1"] = title; ws["A1"].font = Font(name=FONT, size=14, bold=True, color="1F3A4D")
        for i, t in enumerate(intro):
            ws.cell(2 + i, 1, t).font = Font(name=FONT, size=10, color="555555")
        for i, w in enumerate(widths):
            ws.column_dimensions[L(i + 1)].width = w
        self.r = 3 + len(intro)
        ws.sheet_view.showGridLines = False
        if freeze: ws.freeze_panes = freeze
        ws.page_setup.orientation = "landscape" if landscape else "portrait"
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True

    def head(self, vals, fmts=None, height=32):
        for i, v in enumerate(vals):
            c = self.ws.cell(self.r, i + 1, v)
            c.font = Font(name=FONT, size=10, bold=True, color="FFFFFF"); c.fill = HEAD
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 0 else "center")
            if fmts and fmts[i]: c.number_format = fmts[i]
        self.ws.row_dimensions[self.r].height = height
        self.r += 1
        return self.r - 1

    def row(self, vals, fmts=None, fill=None, bold=False, wrap=False, height=None):
        for i, v in enumerate(vals):
            if isinstance(v, float) and np.isnan(v): v = None
            if isinstance(v, np.generic): v = v.item()
            c = self.ws.cell(self.r, i + 1, v)
            c.font = Font(name=FONT, size=10, bold=bold)
            c.border = Border(bottom=THIN)
            num = isinstance(v, (int, float, datetime)) or (isinstance(v, str) and v.startswith("="))
            c.alignment = Alignment(wrap_text=wrap, vertical="top" if wrap else "center",
                                    horizontal="right" if num else "left", indent=1 if i and not num else 0)
            if fmts and i < len(fmts) and fmts[i]: c.number_format = fmts[i]
            if fill: c.fill = fill
        if height: self.ws.row_dimensions[self.r].height = height
        self.r += 1
        return self.r - 1

    def text(self, t, bold=False, size=10, gap=0):
        self.r += gap
        c = self.ws.cell(self.r, 1, t); c.font = Font(name=FONT, size=size, bold=bold, color="1F3A4D" if bold else "333333")
        self.r += 1


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="KM-150 vs KM-120E, project 26-0147")
    ap.add_argument("--in", dest="inp", default="inputs")
    ap.add_argument("--out", default="output")
    ap.add_argument("--charts", default=None, help="folder for the two PNG charts")
    a = ap.parse_args()

    cells, pol, lsv, dur, eliz = load(a.inp)
    dur = onload(dur)
    ratio = check_current(dur)
    volts, hfr = checkpoint_voltage(pol)
    gap = recoverable(dur, volts)
    xo = crossover(lsv)

    key = ["stack", "cell"]
    vw_raw = volts.pivot(index=key, columns="h", values="v_raw")
    vw = volts.pivot(index=key, columns="h", values="v")
    xw = xo.pivot(index=key, columns="h", values="x")
    sw = xo.pivot(index=key, columns="h", values="short")
    info = cells.set_index(key)
    slope = lambda r: -np.polyfit(np.array(HOURS)[r.notna()], r.dropna() * 1e6, 1)[0]
    res = info.copy()
    res["eliz"] = (vw_raw[0] - vw_raw[2500]) / 2500 * 1e6
    res["endpt"] = vw.apply(lambda r: (r[0] - r[r.last_valid_index()]) / r.last_valid_index() * 1e6, axis=1)
    res["rate"] = vw.apply(slope, axis=1)
    res["v0"] = vw[0]
    inv = (1 / xw).apply(lambda r: pd.Series(np.polyfit(HOURS, r, 1), index=["s", "i"]), axis=1)
    res["h10"] = (1 / X_LIMIT - inv.i) / inv.s
    stack_rate = res.groupby(level=0).rate.mean()
    mea_of = info.groupby(level=0).mea.first()
    K150 = [s for s in stack_rate.index if mea_of[s] == "KM-150"]
    K120 = [s for s in stack_rate.index if mea_of[s] == "KM-120E"]
    roll_rate = res.groupby(["roll", "stack"]).rate.mean()

    # second, independent route to the decay rate: last 24 h on load before 500 ... 2500 h
    cols = [f"{c}_V" for c in CELLS]
    tail = {}
    for s, g in dur.groupby("stack"):
        corr = g[cols].copy()
        if s == CT3_STACK:      # voltage shift for 82.0 -> 80.0 A, from that stack's own curves
            m = g.run_h <= CT3_LAST_H
            d = (vw.loc[s][[0, 500, 1000]] - vw_raw.loc[s][[0, 500, 1000]]).mean(axis=1).values
            corr.loc[m] = corr.loc[m] + d
        for h in HOURS[1:]:
            w = (g.run_h > h - 24) & (g.run_h <= h)
            tail[s, h] = corr[w].mean().values
    tail = {s: -np.polyfit(HOURS[1:], np.array([tail[s, h] for h in HOURS[1:]]) * 1e6, 1)[0] for s in stack_rate.index}
    tail = pd.DataFrame(tail, index=range(1, 11)).T.stack(); tail.index.names = key
    res["onload"] = tail

    amp, tau, nfit = plateau(dur, stack_rate)
    models = growth_models(xw[res.roll == BAD])
    G = {"KM-150": stack_rate[K150], GOOD: roll_rate[GOOD], BAD: roll_rate[BAD], "KM-120E": stack_rate[K120]}

    # ------------------------------------------------------------ console
    print(f"ST-3 current: reference/display = {CT3_FACTOR:.4f}; shunt/display step = "
          f"{ratio.loc[CT3_STACK, 'to1240'] / ratio.loc[CT3_STACK, 'after']:.4f}")
    for k, g in G.items(): print(f"decay {k:8s} {g.mean():.2f} uV/h  (stack SD {g.std():.2f})")
    d = welch(G["KM-150"], G[GOOD])
    print(f"KM-150 minus KM-120E roll {GOOD}: {d[0]:.2f} uV/h, 95% CI {d[1]:.2f} to {d[2]:.2f}, p={d[3]:.2f}")
    print(f"recoverable loss {gap.drop(index='RTL-2601').stack().mean():.1f} mV; plateau fit {amp:.1f} mV, "
          f"time constant {tau:.0f} h ({nfit} stretches)")
    for m in models: print("growth law: %-58s mean miss %+.2f  rms %.2f  first cell at limit %.0f h" % m[:4])
    print("other rolls, projected hours to 10 mA/cm2, lowest cell:",
          round(res[(res.roll != BAD) & (res.h10 > 0)].h10.min()))

    # ------------------------------------------------------------ workbook
    wb = Workbook(); wb.remove(wb.active); wb.properties.creator = "Robledo Test Laboratories"
    order = [(s, c) for s in K150 + K120 for c in range(1, 11)]
    F, N = 6, 6 + len(order) - 1         # first and last data row on the two by-cell sheets

    # placeholders so that the sheet order is right
    S = Sheet(wb, "Summary", "KM-150 vs KM-120E: results", ["Project 26-0147. Every number below is a live formula into the sheets behind it."],
              [58, 15, 18, 18, 62])
    B = Sheet(wb, "Elizabeth vs this", "From 36% to about zero: where the numbers part ways",
              ["Each step changes one thing. Decay in µV/h, average of cells. 1 µV/h is the same as 1 mV per 1,000 h, the unit used in the note."], [56, 13, 13, 15, 78])
    T = Sheet(wb, "By stack", "Results by stack",
              ["Decay = slope of cell voltage at 80 A through the checkpoints, averaged over the cells named. Life is for a 60-cell CRP-60 run without a break."],
              [12, 10, 9, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13])
    V = Sheet(wb, "Voltage by cell", "Voltage at 0.80 A/cm² and decay, by cell",
              ["Yellow = ST-3 was really carrying 82 A; value re-read from the cell's own curve at a true 80 A. "
               "Red = no overnight recovery before the curve; not used.",
               "Roll 26-0719 is the KM-120E roll whose membrane is thinning."],
              [11, 10, 10, 6, 8] + [9] * 6 + [9] * 6 + [12, 12, 12, 13], freeze="E6")
    X = Sheet(wb, "Crossover by cell", "Hydrogen crossover, by cell (mA/cm²)",
              ["Crossover = LSV current with the electrical-short part taken out (straight line from 0.35 to 0.60 V, read at 0 V). Limit is 10 in any one cell.",
               "Hours to limit: 1/crossover is fitted with a straight line, the pattern of a membrane thinning at a steady pace. Shown for roll 26-0719 only; the other rolls show next to no growth."],
              [11, 10, 10, 6, 13] + [8] * 6 + [12, 12] + [8] * 6 + [13, 12], freeze="E6")
    C = Sheet(wb, "Comparison", "Is KM-120E really slower? Statistics with the stack as the unit",
              ["Ten cells in one stack share one station, one build and one history, so they are not ten independent tests. There are 4 stacks per MEA, not 40 cells."],
              [52, 13, 13, 13, 13, 13, 15, 15, 11])
    E = Sheet(wb, "CRP-60 life", "Hours to expect from a CRP-60",
              ["Two limits, whichever comes first: mean voltage down 10%, or any one cell at 10 mA/cm² crossover (RTL-TP-0412 section 3)."],
              [62, 14, 14, 14, 14, 50])
    P = Sheet(wb, "Pilot stacks", "The three pilot CRP-60s west of Hatch",
              ["All three were built from roll 26-0719 (T. Patterson, 9 Dec 2026). On load since the morning of 2 Nov 2026, round the clock; 08:00 assumed."],
              [62, 16, 20, 50])
    D = Sheet(wb, "Data checks", "What was found in the data, and what was done about it", [], [30, 52, 52, 40])
    Q = Sheet(wb, "Sensitivity", "Does the answer change if I do it differently?", [], [66, 13, 13, 13, 15, 15])

    # ---- Voltage by cell
    hh = '0" h"'
    V.r = F - 2
    V.ws.cell(F - 2, 6, "As recorded, V").font = Font(name=FONT, size=10, bold=True)
    V.ws.cell(F - 2, 12, "Used here, V").font = Font(name=FONT, size=10, bold=True)
    V.ws.cell(F - 2, 18, "Decay, µV/h").font = Font(name=FONT, size=10, bold=True)
    V.r = F - 1
    V.head(["Stack", "MEA", "Roll", "Cell", "Station"] + HOURS + HOURS +
           ["Elizabeth (0 and 2500 h)", "This analysis (slope)", "Difference", "Check: on-load trace"],
           [None] * 5 + [hh] * 12 + [None] * 4, 44)
    for s, c in order:
        r = V.r
        k = res.loc[(s, c)]
        V.row([s, k.mea, k.roll, c, k.station] + [vw_raw.loc[(s, c), h] for h in HOURS] + [vw.loc[(s, c), h] for h in HOURS] +
              [f"=(F{r}-K{r})/2500*1000000", f"=-SLOPE(L{r}:Q{r},L${F-1}:Q${F-1})*1000000", f"=R{r}-S{r}", k.onload],
              [None] * 5 + ["0.0000"] * 12 + ["0.00"] * 4)
        if s == CT3_STACK:
            for j in (12, 13, 14): V.ws.cell(r, j).fill = NOTE
        if s == NO_RECOVERY[0]:
            V.ws.cell(r, 11).fill = REDF; V.ws.cell(r, 17).fill = REDF
        if k.roll == BAD: V.ws.cell(r, 3).fill = REDF
    V.ws.print_title_rows = f"{F-2}:{F-1}"; X.ws.print_title_rows = f"{F-2}:{F-1}"
    V.ws.auto_filter.ref = f"A{F-1}:U{N}"

    # ---- Crossover by cell
    X.ws.cell(F - 2, 5, "Elizabeth").font = Font(name=FONT, size=10, bold=True)
    X.ws.cell(F - 2, 6, "Crossover, short removed").font = Font(name=FONT, size=10, bold=True)
    X.ws.cell(F - 2, 14, "1 / crossover").font = Font(name=FONT, size=10, bold=True)
    X.r = F - 1
    X.head(["Stack", "MEA", "Roll", "Cell", "Reading at 0.4 V, 2500 h"] + HOURS +
           ["Short at 2500 h, mA/cm² per V", "Growth 0 to 2500 h"] + HOURS + ["Fall in 1/x per 1000 h", "Hours to 10 mA/cm²"],
           [None] * 5 + [hh] * 6 + [None] * 2 + [hh] * 6 + [None] * 2, 58)
    ez = eliz.set_index(key).x04_mA
    for s, c in order:
        r = X.r
        k = res.loc[(s, c)]
        bad = k.roll == BAD
        X.row([s, k.mea, k.roll, c, float(ez[(s, c)]) / AREA] + [round(xw.loc[(s, c), h], 4) for h in HOURS] +
              [round(sw.loc[(s, c), 2500], 3), f"=K{r}-F{r}"] + [f"=1/{L(6+j)}{r}" for j in range(6)] +
              [f"=-SLOPE(N{r}:S{r},N${F-1}:S${F-1})*1000",
               f"=(INTERCEPT(N{r}:S{r},N${F-1}:S${F-1})-1/10)/T{r}*1000" if bad else "no trend"],
              [None] * 4 + ["0.00"] * 7 + ["0.00"] * 2 + ["0.000"] * 6 + ["0.000", "#,##0"])
        X.ws.cell(r, 21).alignment = Alignment(horizontal="right")
        if bad: X.ws.cell(r, 3).fill = REDF
        if sw.loc[(s, c), 2500] > 2: X.ws.cell(r, 5).fill = NOTE; X.ws.cell(r, 12).fill = NOTE
    X.ws.auto_filter.ref = f"A{F-1}:U{N}"

    # ---- By stack
    vr = lambda col: f"'Voltage by cell'!${col}${F}:${col}${N}"
    xr = lambda col: f"'Crossover by cell'!${col}${F}:${col}${N}"
    T.head(["Stack", "MEA", "Station", "Start voltage, mV", "Elizabeth decay, µV/h", "Decay here, all cells", f"Decay, cells of roll {GOOD}",
            f"Decay, cells of roll {BAD}", "Recoverable loss, mV", "Worst crossover at 2500 h, mA/cm²", "Stack resistance 0 h, mΩ", "Stack resistance 2500 h, mΩ",
            "Voltage life, h"], height=58)
    trow = {}
    for s in K150 + K120:
        r = T.r; trow[s] = r
        avg = lambda col, roll=None: f"=AVERAGEIFS({vr(col)},{vr('A')},$A{r}" + (f",{vr('C')},\"{roll}\"" if roll else "") + ")"
        is120 = mea_of[s] == "KM-120E"
        g = gap.loc[s].copy()
        if s == NO_RECOVERY[0]: g[2500] = np.nan
        first = F + order.index((s, 1))
        T.row([s, mea_of[s], info.loc[(s, 1), "station"], avg("L") + "*1000", avg("R"), avg("S"),
               avg("S", GOOD) if is120 else "", avg("S", BAD) if is120 else "", round(g.mean(), 2),
               f"=MAX('Crossover by cell'!K{first}:K{first+9})", hfr.loc[s, 0], hfr.loc[s, 2500],
               f"=(D{r}*0.1-'CRP-60 life'!$B$6)/{'G' if is120 else 'F'}{r}*1000"],
              [None] * 3 + ["0.0", "0.00", "0.00", "0.00", "0.00", "0.0", "0.00", "0.00", "0.00", "#,##0"])
    r1, r4, r5, r8 = trow[K150[0]], trow[K150[-1]], trow[K120[0]], trow[K120[-1]]
    T.r += 1
    for t in ["Voltage life uses the recoverable loss averaged over all stacks ('CRP-60 life'). For KM-120E it uses the roll 26-0688 cells only, because roll 26-0719 cells reach the crossover limit first.",
              "Recoverable loss = voltage after the overnight recovery minus the last 24 h on load before it. RTL-2601 excludes 2500 h, where no recovery was run.",
              "Stack resistance of every KM-120E stack fell while KM-150 stayed flat: the second, independent sign that roll 26-0719 membrane is getting thinner."]:
        T.text(t)

    # ---- Comparison
    C.head(["Group", "Stack 1", "Stack 2", "Stack 3", "Stack 4", "Mean, µV/h", "SD between stacks", "Number of stacks", ""])
    def grp(name, col, a_, b_, fill=None):
        r = C.r
        C.row([name] + [f"='By stack'!{col}{i}" for i in range(a_, b_ + 1)] + [f"=AVERAGE(B{r}:E{r})", f"=STDEV(B{r}:E{r})", f"=COUNT(B{r}:E{r})"],
              [None] + ["0.00"] * 6 + ["0"], fill); return r
    c1 = grp("KM-150", "F", r1, r4)
    c2 = grp("KM-120E, all cells", "F", r5, r8)
    c3 = grp(f"KM-120E, roll {GOOD} cells only (steady membrane)", "G", r5, r8, GRNF)
    c4 = grp(f"KM-120E, roll {BAD} cells only (thinning membrane)", "H", r5, r8, REDF)
    C.r += 1
    C.head(["Slower than KM-150 by", "Difference, µV/h", "Std. error", "Deg. of freedom", "95% low", "95% high", "Percent slower", "95% range, %", "p value"])
    crow = {}
    for nm, c_ in (("KM-120E, all cells", c2), (f"KM-120E, roll {GOOD}", c3), (f"KM-120E, roll {BAD}", c4)):
        r = C.r; crow[c_] = r
        v1, v2 = f"G{c1}^2/4", f"G{c_}^2/4"
        # Excel truncates the degrees of freedom in TINV/TDIST; interpolation is not worth the clutter
        C.row([nm, f"=F{c1}-F{c_}", f"=SQRT({v1}+{v2})", f"=({v1}+{v2})^2/(({v1})^2/3+({v2})^2/3)", f"=B{r}-TINV(0.05,ROUND(D{r},0))*C{r}", f"=B{r}+TINV(0.05,ROUND(D{r},0))*C{r}",
               f"=B{r}/F{c1}", f'=TEXT(E{r}/F{c1},"0%")&" to "&TEXT(F{r}/F{c1},"0%")', f"=TTEST(B{c1}:E{c1},B{c_}:E{c_},2,3)"],
              [None, "0.00", "0.00", "0.0", "0.00", "0.00", "0%", None, "0.0000"], GRNF if c_ == c3 else None)
        C.ws.cell(r, 8).alignment = Alignment(horizontal="right")
    r = C.r; crow["rolls"] = r
    C.row([f"Roll {BAD} vs roll {GOOD}, inside the same four stacks", f"=F{c3}-F{c4}", None, None, None, None, None, None, f"=TTEST(B{c3}:E{c3},B{c4}:E{c4},2,1)"],
          [None, "0.00"] + [None] * 6 + ["0.0000"])
    C.text("How to read it", True, 11, 1)
    for t in [f"All of KM-120E's apparent advantage sits in roll {BAD}. The roll {GOOD} cells, in the same stacks on the same days, decay at KM-150's pace.",
              f"Why a wearing membrane looks good: a thinner membrane has less electrical resistance, which props up the voltage. 'Thinning check' below shows the size is right.",
              "Two rolls are two samples of Corvane's process, whatever the number of cells. One of two went bad; the 95% range for the share of bad rolls is 1% to 99%. The test cannot say what the January rolls will do."]:
        C.text(t)
    C.text("Thinning check: does the fall in stack resistance explain the roll difference?", True, 11, 1)
    C.head(["Stack", f"Cells of roll {BAD}", "Resistance fall, mΩ", "Fall expected from crossover, mΩ", "Voltage propped up per thinning cell, mV", "Same, µV/h", "", "", ""], height=58)
    # 12 vs 15 um nominal: resistance difference at 0 h gives mOhm per um per cell
    per_um = (hfr.loc[K150, 0].mean() - hfr.loc[K120, 0].mean()) / 10 / 3
    h1 = C.r
    for s in K120:
        r = C.r
        sub = res.loc[s]; b = sub.index[sub.roll == BAD]
        expect = sum(per_um * 12 * (1 - xw.loc[(s, c), 0] / xw.loc[(s, c), 2500]) for c in b)
        C.row([s, len(b), f"='By stack'!K{trow[s]}-'By stack'!L{trow[s]}", round(expect, 3), f"=C{r}*80/B{r}", f"=E{r}/2500*1000"],
              [None, "0", "0.000", "0.000", "0.0", "0.00"])
    C.row(["Average", None, f"=AVERAGE(C{h1}:C{h1+3})", f"=AVERAGE(D{h1}:D{h1+3})", f"=AVERAGE(E{h1}:E{h1+3})", f"=AVERAGE(F{h1}:F{h1+3})"],
          [None, None, "0.000", "0.000", "0.0", "0.00"], bold=True)
    C.text(f"Expected fall: 12 µm membrane at {per_um*1000:.1f} µΩ per µm per cell (from the 15 vs 12 µm resistance difference at 0 h), thinned in proportion to 1/crossover. "
           "The meter and the LSV agree within about 12% on average.")
    C.text("The resistance effect is as large as the whole decay gap between the two rolls (first table), so there is no sign of a better catalyst layer.")

    # ---- CRP-60 life
    assert E.r == 4
    E.text("1. Voltage limit", True, 11)
    E.head(["Input", "Value", "", "", "", "Where it comes from"], height=20)         # row 5
    E.row(["Recoverable loss that a non-stop unit carries, mV", f"=AVERAGE('By stack'!I{r1}:I{r8})", None, None, None,
           "Levels off within a 500 h stretch, same at every checkpoint"], [None, "0.0"])  # row 6
    E.row(["Allowed voltage loss", V_LOSS, None, None, None, "RTL-TP-0412 section 3"], [None, "0%"])
    E.r += 1
    E.head(["Hours to 10% voltage loss = (10% of start voltage - recoverable loss) / decay", "Stack 1", "Stack 2", "Stack 3", "Stack 4", ""])
    e1 = E.row(["KM-150"] + [f"='By stack'!M{i}" for i in range(r1, r4 + 1)], [None] + ["#,##0"] * 4)
    e2 = E.row([f"KM-120E if every roll behaved like {GOOD}"] + [f"='By stack'!M{i}" for i in range(r5, r8 + 1)], [None] + ["#,##0"] * 4)
    E.r += 1
    E.head(["", "KM-150", f"KM-120E, roll {GOOD}", "", "", ""])
    m1 = E.row(["Expected life, h (mean of four stacks)", f"=AVERAGE(B{e1}:E{e1})", f"=AVERAGE(B{e2}:E{e2})"], [None, "#,##0", "#,##0"], bold=True)
    m2 = E.row(["Life that 95% of new stacks should beat, h", f"=B{m1}-TINV(0.1,3)*STDEV(B{e1}:E{e1})*SQRT(1+1/4)", f"=C{m1}-TINV(0.1,3)*STDEV(B{e2}:E{e2})*SQRT(1+1/4)",
                None, None, "Prediction limit from 4 stacks; assumes decay stays straight past 2,500 h"], [None, "#,##0", "#,##0"])
    m3 = E.row(["Same, if the unit got a full overnight recovery before being judged, h", f"=0.1*AVERAGE('By stack'!D{r1}:D{r4})/Comparison!F{c1}*1000",
                f"=0.1*AVERAGE('By stack'!D{r5}:D{r8})/Comparison!F{c3}*1000", None, None, "Not how a CRP-60 runs; shown for comparison with Elizabeth"], [None, "#,##0", "#,##0"])
    m4 = E.row(["Voltage loss at 10,000 h", f"=(10*Comparison!F{c1}+B6)/AVERAGE('By stack'!D{r1}:D{r4})", f"=(10*Comparison!F{c3}+B6)/AVERAGE('By stack'!D{r5}:D{r8})",
                None, None, "Over 10% means 10,000 h is not supported"], [None, "0.0%", "0.0%"])
    m5 = E.row(["Decay needed to reach 10,000 h, µV/h", f"=(0.1*AVERAGE('By stack'!D{r1}:D{r4})-B6)/10", f"=(0.1*AVERAGE('By stack'!D{r5}:D{r8})-B6)/10", None, None,
                "Measured values are on 'Comparison'"], [None, "0.0", "0.0"])
    m6 = E.row(["Datasheet number I would stand behind, h", f"=FLOOR(B{m2},1000)", "none", None, None, "Rounded down; label it a projection from 2,500 h tests"], [None, "#,##0"], GRNF, True)
    E.ws.cell(m6, 3).alignment = Alignment(horizontal="right")
    E.text(f"2. Crossover limit, KM-120E roll {BAD}", True, 11, 1)
    E.head(["Pace of thinning (fall in 1/crossover per 1000 h)", "Value", "", "", "", "Note"], height=20)
    x_bad = [F + i for i, o in enumerate(order) if res.loc[o].roll == BAD]
    cellsT = ",".join(f"'Crossover by cell'!T{i}" for i in x_bad)
    cellsU = ",".join(f"'Crossover by cell'!U{i}" for i in x_bad)
    n0 = ",".join(f"'Crossover by cell'!N{i}" for i in x_bad)
    p1 = E.row(["Mean of 20 cells", f"=AVERAGE({cellsT})", None, None, None, "'Crossover by cell'"], [None, "0.000"])
    p2 = E.row(["Spread between cells (SD)", f"=STDEV({cellsT})"], [None, "0.000"])
    p3 = E.row(["1/crossover at start, mean", f"=AVERAGE({n0})"], [None, "0.000"])
    p4 = E.row(["First of the 20 tested cells to reach the limit, h", f"=MIN({cellsU})"], [None, "#,##0"])
    p5 = E.row(["Typical tested cell, h", f"=MEDIAN({cellsU})"], [None, "#,##0"])
    E.r += 1
    E.head(["The worst cell sets the life, so more cells means an earlier stop", "Likely, h", "Early (1 in 20), h", "Late (1 in 20), h", "", ""])
    fast = lambda n, q: f"=($B${p3}-0.1)/($B${p1}+NORMSINV({q}^(1/{n}))*$B${p2})*1000"
    q1 = E.row([f"One CRP-60 (60 cells, all roll {BAD})", fast(60, 0.5), fast(60, 0.95), fast(60, 0.05), None, "Bell-curve spread between cells assumed"], [None] + ["#,##0"] * 3, REDF, True)
    q2 = E.row(["First of the three pilot CRP-60s (180 cells)", fast(180, 0.5), fast(180, 0.95), fast(180, 0.05)], [None] + ["#,##0"] * 3)
    E.text("No tested cell got past 4.7 mA/cm². The climb from there to 10 is a projection.")
    E.text(f"KM-150 and roll {GOOD} crossover", True, 11, 1)
    E.head(["Largest value in any cell at 2500 h, mA/cm²", "KM-150", f"KM-120E, roll {GOOD}", "", "", ""], height=32)
    f1, f2 = F, F + 39
    good_rows = [F + i for i, o in enumerate(order) if res.loc[o].roll == GOOD]
    z1 = E.row(["Worst cell", f"=MAX('Crossover by cell'!K{f1}:K{f2})", "=MAX(" + ",".join(f"'Crossover by cell'!K{i}" for i in good_rows) + ")", None, None, "Limit is 10"], [None, "0.00", "0.00"])
    z2 = E.row(["Largest growth over 2500 h", f"=MAX('Crossover by cell'!M{f1}:M{f2})", "=MAX(" + ",".join(f"'Crossover by cell'!M{i}" for i in good_rows) + ")", None, None,
                "At this pace voltage, not crossover, ends life"], [None, "0.00", "0.00"])
    E.text("What this cannot tell you: whether something new sets in after 2,500 h (a faster decay, a pinhole), or how dust, altitude, starts and stops change things. None of it was tested.", gap=1)

    # ---- Pilot stacks
    P.head(["", "Run hours", "Date", "Note"], height=20)
    P.row(["On load", 0, PILOT_START, "From T. Patterson's e-mail"], [None, "#,##0", "d mmm yyyy"])
    s0 = P.r - 1
    for nm, dt in (("Monday 14 Dec 2026", datetime(2026, 12, 14, 8)), ("Friday 18 Dec 2026 (planned signing)", datetime(2026, 12, 18, 8)),
                   ("Friday 29 Jan 2027: have them swapped by here", datetime(2027, 1, 29, 8))):
        r = P.r; P.row([nm, f"=(C{r}-C{s0})*24", dt, ""], [None, "#,##0", "d mmm yyyy"], GRNF if "swap" in nm else None, "swap" in nm)
    sw_row = P.r - 1
    for nm, src in (("Early: first cell of 180 reaches the limit (1 in 20 chance by here)", f"C{q2}"), ("Likely: first cell of 180 reaches the limit", f"B{q2}"),
                    ("Any one given unit, likely", f"B{q1}")):
        r = P.r; P.row([nm, f"='CRP-60 life'!{src}", f"=C{s0}+B{r}/24", "Projection"], [None, "#,##0", "d mmm yyyy"], REDF)
        if nm.startswith("Early"): early = r
        if nm.startswith("Likely"): likely = r
    r = P.r
    P.row(["Highest crossover expected among the 180 cells on the swap date, mA/cm²",
           f"=1/('CRP-60 life'!B{p3}-B{sw_row}/1000*('CRP-60 life'!B{p1}+NORMSINV(0.5^(1/180))*'CRP-60 life'!B{p2}))", None, "Limit is 10"], [None, "0.0"])
    P.r += 1
    for t in ["At the limit the exhaust hydrogen monitor locks the unit out and it cannot be reset on site: the repeater goes dark until the stack is changed.",
              "Assumes site conditions wear the membrane as the test stands did. Real air, altitude and temperature swings could move the date either way.",
              "The overnight recovery runs at each checkpoint in the test do not happen on site. Their effect on membrane wear is not known."]:
        P.text(t)

    # ---- Data checks
    D.head(["What", "Evidence", "What was done", "Effect"], height=20)
    old, new = ratio.loc[CT3_STACK, "to1240"], ratio.loc[CT3_STACK, "after"]
    dv = (vw.loc[CT3_STACK][[0, 500, 1000]] - vw_raw.loc[CT3_STACK][[0, 500, 1000]]).mean() * 1e3
    chk = [
        ("RTL-2607 (KM-120E, ST-3): current was 82 A, not 80 A, from start to 1240 h",
         f"MC-2609-114: CT SN 40233 read 2.4% low. Load bank shunt / display was {old:.3f} up to 1240 h and {new:.3f} after the swap, a step of {100*(old/new-1):.1f}%. "
         "The ratio was already off at the first hour on load and steady until the swap.",
         f"Voltages at 0, 500 and 1000 h re-read from each cell's own curve at a true 80 A (adds {dv[0]:.1f}, {dv[500]:.1f} and {dv[1000]:.1f} mV on average). 1500 h on needs no change.",
         "Start voltage had looked too low, so decay looked too slow: 4.46 becomes 5.95 µV/h on Elizabeth's two-point method."),
        ("RTL-2603 (KM-150, ST-3, campaign 1): not affected",
         f"Shunt / display was {ratio.loc['RTL-2603'].mean():.3f} all through, the same as after the CT swap. The error came in between campaigns. The ST-3 power trip on 8 Jul is the likely moment; not proven.",
         "Used as recorded.", "None"),
        ("RTL-2601 (KM-150) at 2500 h: no overnight recovery",
         f"Station log 2 Jun: chiller down, curve run straight off load. Curve sits {gap.loc['RTL-2601', 2500]:+.1f} mV from the on-load trace; at other checkpoints it is about 8 mV above it.",
         "2500 h voltage left out; slope from 0 to 2000 h. The on-load trace, which needs no recovery, gives the same rate to 2500 h. LSV was run next day and is used.",
         "KM-150 had looked worse than it is: 10.81 becomes 7.22 µV/h for this stack."),
        ("RTL-2608 cell 3 (KM-150): electrical short, not crossover",
         f"0.4 V reading jumps from 1.5 to 5.2 mA/cm² between 1000 and 1500 h. The LSV line turns steep (slope 0.4 to {sw.loc[('RTL-2608', 3), 2500]:.1f} mA/cm² per V), while its zero-volt reading stays at 1.3. "
         "Tie rods were re-torqued from 8.0 to 9.5 N·m at 1000 h.",
         "Short removed by the straight-line fit. Cell kept.",
         "Elizabeth's 'worst cell about the same for both' compared this short with a real leak in RTL-2604 cell 2."),
        (f"KM-120E came from two rolls that behave differently",
         f"Crossover at 2500 h: roll {GOOD} {xw[2500][res.roll==GOOD].min():.1f} to {xw[2500][res.roll==GOOD].max():.1f}, roll {BAD} {xw[2500][res.roll==BAD].min():.1f} to {xw[2500][res.roll==BAD].max():.1f} mA/cm². Both rolls sit side by side in all four stacks, with the same coating batch and GDL lots.",
         "Reported separately.", "This is the main finding."),
        ("New MEAs do not show which roll they are from",
         f"At 0 h: roll {GOOD} {xw[0][res.roll==GOOD].mean():.2f}, roll {BAD} {xw[0][res.roll==BAD].mean():.2f} mA/cm². MEA thickness {res.thick_um[res.roll==GOOD].mean():.0f} and {res.thick_um[res.roll==BAD].mean():.0f} µm. All 80 passed Corvane's screen.",
         "Growth at 1000 h does separate them: every bad-roll cell grew by "
         f"{(xw[1000]-xw[0])[res.roll==BAD].min():.2f} or more, every other cell by {(xw[1000]-xw[0])[res.roll!=BAD].max():.2f} or less.",
         "A 1000 h run per roll would catch this. Today's screen does not."),
        ("RTL-2603 cell 6 reads 0 V from 812 to 844 h", "Loose monitor connector, station log 20 Mar.", "Those 17 readings left out.", "None on checkpoints"),
        ("Active area", "Old drawing says 108 cm²; T. Patterson confirms 100 cm² active.", "100 cm² used.", "None"),
        ("Stops between checkpoints", "One to three trips per stack give a small temporary voltage rise.", "Decay is taken from checkpoints, where every stack had the same recovery.", "None"),
    ]
    for c in chk: D.row(c, wrap=True, height=8 + 13.5 * max(int(np.ceil(len(t) * 1.12 / w)) for t, w in zip(c, (30, 52, 52, 40))))
    D.text("Station current against load bank shunt (shunt is good to 2%, not calibrated; only a step inside a run matters)", True, 11, 1)
    D.head(["Stack", "Shunt / display, 0 to 1240 h", "Shunt / display, after 1240 h", "Step"], height=20)
    for s in K150 + K120:
        r = D.r; D.row([s, ratio.loc[s, "to1240"], ratio.loc[s, "after"], f"=B{r}/C{r}-1"], [None, "0.0000", "0.0000", "0.0%"], NOTE if s == CT3_STACK else None)

    # ---- Sensitivity
    Q.text("Voltage decay, µV/h", True, 11)
    Q.head(["Method", "KM-150", f"KM-120E roll {GOOD}", f"KM-120E roll {BAD}", f"Roll {GOOD} slower by", "95% range"])
    def sens(name, col, skip=()):
        g = res[~res.index.get_level_values(0).isin(skip)].groupby(["roll", "stack"])[col].mean()
        k1 = res[(res.mea == "KM-150") & ~res.index.get_level_values(0).isin(skip)].groupby(level=0)[col].mean()
        w = welch(k1, g[GOOD]); m = k1.mean()
        Q.row([name, m, g[GOOD].mean(), g[BAD].mean(), w[0] / m, f"{100*w[1]/m:.0f}% to {100*w[2]/m:.0f}%"], [None, "0.00", "0.00", "0.00", "0%"])
        Q.ws.cell(Q.r - 1, 6).alignment = Alignment(horizontal="right")
    sens("Slope through checkpoints (used)", "rate")
    sens("First and last usable checkpoint only", "endpt")
    sens("On-load trace, last 24 h before each checkpoint, 500 to 2500 h", "onload")
    sens("Leave out both repaired stacks (RTL-2601 and RTL-2607)", "rate", ("RTL-2601", "RTL-2607"))
    mid = res[~res.index.get_level_values(1).isin([1, 10])]
    k1, g1, g2 = mid[mid.mea == "KM-150"].groupby(level=0).rate.mean(), mid[mid.roll == GOOD].groupby(level=0).rate.mean(), mid[mid.roll == BAD].groupby(level=0).rate.mean()
    w = welch(k1, g1)
    Q.row(["Leave out end cells 1 and 10", k1.mean(), g1.mean(), g2.mean(), w[0] / k1.mean(), f"{100*w[1]/k1.mean():.0f}% to {100*w[2]/k1.mean():.0f}%"], [None, "0.00", "0.00", "0.00", "0%"])
    Q.ws.cell(Q.r - 1, 6).alignment = Alignment(horizontal="right")
    Q.text("Every route says the same: roll 26-0688 and KM-150 cannot be told apart on voltage decay.")
    Q.text("Crossover growth in roll 26-0719: which pattern predicts the 2500 h reading from the 0 to 2000 h data?", True, 11, 1)
    Q.head(["Pattern", "Average miss, mA/cm²", "Typical miss, mA/cm²", "First tested cell at 10, h", "Typical tested cell at 10, h"], height=44)
    for i, m in enumerate(models):
        Q.row(list(m), [None, "+0.00;-0.00", "0.00", "#,##0", "#,##0"], GRNF if i == 2 else None)
    Q.text("The first two patterns fall short of what was measured at 2500 h, so their longer lives are too hopeful. Steady thinning fits and has a physical reason.")
    Q.text("Recoverable voltage loss", True, 11, 1)
    Q.head(["Gap at each checkpoint, mV"] + HOURS[1:], [None] + [hh] * 5, height=20)
    for s in K150 + K120:
        Q.row([s] + [None if (s, h) == NO_RECOVERY else gap.loc[s, h] for h in HOURS[1:]], [None] + ["0.0"] * 5)
    Q.text(f"The gap does not grow with age. Fitting the stretches after each recovery gives a plateau of {amp:.1f} mV, two-thirds reached in {tau:.0f} h. Longest stretch tested without recovery: 500 h.")

    # ---- Elizabeth vs this
    B.head(["Step", "KM-150", "KM-120E", "KM-120E slower by", "What changed and why"], height=20)
    e = lambda c, a_, b_: f"=AVERAGE('Voltage by cell'!{c}{a_}:{c}{b_})"
    a1, a2, a3 = F, F + 39, F + 40
    bf = [None, "0.00", "0.00", "0%"]
    b1 = B.row(["Elizabeth's sheet, 7 Dec", e("R", a1, a2), e("R", a3, N), f"=1-C{B.r}/B{B.r}", "Voltage at 0 h minus 2500 h, all cells"], bf, wrap=True)
    o26 = order.index(("RTL-2601", 1)) + F
    o27 = order.index(("RTL-2607", 1)) + F
    b2 = B.row(["1. RTL-2601 at 2500 h left out", f"=(SUM('Voltage by cell'!R{a1}:R{a2})-SUM('Voltage by cell'!R{o26}:R{o26+9})+SUMPRODUCT('Voltage by cell'!L{o26}:L{o26+9}-'Voltage by cell'!P{o26}:P{o26+9})/2000*1000000)/40",
                f"=C{b1}", f"=1-C{B.r}/B{B.r}", "That curve was run without the overnight recovery every other checkpoint had, which made a KM-150 stack look 8 mV worse. 0 to 2000 h used."], bf, wrap=True, height=30)
    b3 = B.row(["2. RTL-2607 put on a true 80 A", f"=B{b2}",
                f"=(SUM('Voltage by cell'!R{a3}:R{N})-SUM('Voltage by cell'!R{o27}:R{o27+9})+SUMPRODUCT('Voltage by cell'!L{o27}:L{o27+9}-'Voltage by cell'!Q{o27}:Q{o27+9})/2500*1000000)/40",
                f"=1-C{B.r}/B{B.r}", "The ST-3 sensor read 2.4% low until 17 Sep, so this stack started at 82 A and finished at 80 A. That hid part of its decay."], bf, wrap=True, height=30)
    b4 = B.row(["3. All checkpoints, not just first and last", e("S", a1, a2), e("S", a3, N), f"=1-C{B.r}/B{B.r}", "Slope through up to six points per cell. Less noise, same story."], bf, wrap=True)
    b5 = B.row([f"4a. KM-120E, roll {GOOD} only", f"=B{b4}", f"=Comparison!F{c3}", f"=1-C{B.r}/B{B.r}", "The roll with a steady membrane. No real difference from KM-150."], bf, GRNF, True, True)
    b6 = B.row([f"4b. KM-120E, roll {BAD} only", f"=B{b4}", f"=Comparison!F{c4}", f"=1-C{B.r}/B{B.r}", "The roll with a thinning membrane. The voltage looks good because the membrane is wearing out."], bf, REDF, False, True, 30)
    B.text("Other differences", True, 11, 1)
    B.head(["Item", "Elizabeth", "This analysis", "", "Why"], height=20)
    B.row(["p value", f"=TTEST('Voltage by cell'!R{a1}:R{a2},'Voltage by cell'!R{a3}:R{N},2,3)", f"=Comparison!I{crow[c3]}", None,
           f"40 cells against 40 treats cells in one stack as separate tests. Here it is 4 stacks against 4, roll {GOOD}."], [None, "0.0E+00", "0.00"], wrap=True, height=30)
    B.row(["Hours to 10% loss, KM-150", f"=0.1*AVERAGE('Voltage by cell'!F{a1}:F{a2})/B{b1}*1000000", f"='CRP-60 life'!B{m1}", None,
           "Close by luck: the faster decay from step 1 stood in for the 8 mV a non-stop unit carries and the test recovers overnight."], [None, "#,##0", "#,##0"], wrap=True, height=30)
    B.row(["Hours to 10% loss, KM-120E", f"=0.1*AVERAGE('Voltage by cell'!F{a3}:F{N})/C{b1}*1000000", f"='CRP-60 life'!C{m1}", None, f"Roll {GOOD} only. Roll {BAD} stops on crossover first, see next line."], [None, "#,##0", "#,##0"], wrap=True)
    B.row(["Hours to crossover limit, KM-120E", "not looked at", f"='CRP-60 life'!B{q1}", None, f"60-cell unit, all roll {BAD}"], [None, None, "#,##0"], wrap=True)
    B.row(["Worst crossover, KM-150, mA/cm²", f"=MAX('Crossover by cell'!E{a1}:E{a2})", f"='CRP-60 life'!B{z1}", None, "The 5.17 is an electrical short in RTL-2608 cell 3, not hydrogen."], [None, "0.00", "0.00"], wrap=True)
    B.row(["Worst crossover, KM-120E, mA/cm²", f"=MAX('Crossover by cell'!E{a3}:E{N})", f"=MAX('Crossover by cell'!K{a3}:K{N})", None, "Real, and it tripled during the test. A snapshot at 2500 h hides the climb."], [None, "0.00", "0.00"], wrap=True)

    # ---- Summary
    S.head(["Question", "KM-150", f"KM-120E roll {GOOD}", f"KM-120E roll {BAD}", "Comment"])
    S.row(["Voltage decay, µV/h", f"=Comparison!F{c1}", f"=Comparison!F{c3}", f"=Comparison!F{c4}", "Average of four stacks"], [None, "0.00", "0.00", "0.00"], wrap=True)
    S.row(["Slower than KM-150 by", None, f"=Comparison!G{crow[c3]}", f"=Comparison!G{crow[c4]}", "The second figure is a side effect of the membrane wearing thin"], [None, None, "0%", "0%"], wrap=True)
    S.row(["95% range", None, f"=Comparison!H{crow[c3]}", f"=Comparison!H{crow[c4]}", "Zero is inside the range for the steady roll"], wrap=True)
    S.row(["Crossover at 2500 h, worst cell, mA/cm²", f"='CRP-60 life'!B{z1}", f"='CRP-60 life'!C{z1}", f"=MAX('Crossover by cell'!K{a3}:K{N})", "Limit is 10. New cells start at 1.2 to 1.8"], [None, "0.00", "0.00", "0.00"], wrap=True)
    S.row(["What ends life", "voltage", "voltage", "crossover", ""], wrap=True)
    S.row(["Expected CRP-60 life, h, non-stop at rated load", f"='CRP-60 life'!B{m1}", f"='CRP-60 life'!C{m1}", f"='CRP-60 life'!B{q1}", "Projected from 2,500 h of test"], [None, "#,##0", "#,##0", "#,##0"], None, True, True)
    S.row(["Cautious life (95% of units should beat it), h", f"='CRP-60 life'!B{m2}", f"='CRP-60 life'!C{m2}", f"='CRP-60 life'!C{q1}", "Holds only for rolls like the ones tested"], [None, "#,##0", "#,##0", "#,##0"], wrap=True)
    S.row(["Datasheet number, h", f"='CRP-60 life'!B{m6}", "none", "none", "KM-120E: no number until new rolls have been tested"], [None, "#,##0"], GRNF, True, True)
    for row in S.ws.iter_rows(min_row=4, max_row=S.r - 1, min_col=2, max_col=4):
        for c in row: c.alignment = Alignment(horizontal="center" if c.row == 4 else "right", vertical="center", wrap_text=True)
    S.r += 1
    S.head(["Pilot CRP-60s west of Hatch (all roll 26-0719)", "Run hours", "Date", "", ""], height=20)
    S.row(["First unit likely to lock out", f"='Pilot stacks'!B{likely}", f"='Pilot stacks'!C{likely}"], [None, "#,##0", "d mmm yyyy"], REDF)
    S.row(["Could be as early as (1 in 20)", f"='Pilot stacks'!B{early}", f"='Pilot stacks'!C{early}"], [None, "#,##0", "d mmm yyyy"], REDF)
    S.row(["Swap them by", f"='Pilot stacks'!B{sw_row}", f"='Pilot stacks'!C{sw_row}"], [None, "#,##0", "d mmm yyyy"], GRNF, True)
    S.text("Sheets", True, 11, 1)
    for t in ["Elizabeth vs this: step by step from her 36% to the result here", "By stack / Voltage by cell / Crossover by cell: the results themselves, with the as-recorded values beside the ones used",
              "Comparison: the statistics, and the check that thinning explains the roll difference", "CRP-60 life / Pilot stacks: projections", "Data checks: problems found and what was done", "Sensitivity: other ways of doing it",
              "Made by analyze_26-0147.py from the files as delivered. Polarization, LSV and durability values are written in as numbers, and so is the Sensitivity sheet; the rest are formulas."]:
        S.text(t)

    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, "26-0147_results.xlsx")
    wb.save(path)
    recalc(path)
    print("wrote", path)
    if a.charts: charts(a.charts, res, xw, G, inv)


def recalc(path):
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if not exe: return
    with tempfile.TemporaryDirectory() as t:
        try:
            subprocess.run([exe, "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", t, path],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
            shutil.copyfile(os.path.join(t, os.path.basename(path)), path)
        except (subprocess.SubprocessError, OSError):
            pass        # the workbook is complete without this; Excel calculates on opening


def charts(folder, res, xw, G, inv):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    have = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Calibri", "Carlito", "Arial", "DejaVu Sans") if f in have), "sans-serif")
    plt.rcParams.update({"font.family": font, "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    os.makedirs(folder, exist_ok=True)
    col = {"KM-150": "#5B6B77", GOOD: "#1F8A70", BAD: "#C8451B"}
    fig, ax = plt.subplots(figsize=(3.45, 2.75))
    labels = ["KM-150", f"KM-120E\nroll {GOOD}", f"KM-120E\nroll {BAD}"]
    for i, k in enumerate(["KM-150", GOOD, BAD]):
        ax.bar(i, G[k].mean(), color=col[k], alpha=.35, width=.6)
        ax.scatter(i + np.linspace(-.12, .12, 4), G[k].values, color=col[k], s=20, zorder=3)
        ax.text(i, G[k].max() + .3, f"{G[k].mean():.1f}", ha="center", color=col[k], fontweight="bold", fontsize=11)
    ax.set_xticks(range(3), labels); ax.set_ylim(0, 9); ax.set_ylabel("Voltage lost per 1,000 h, mV")
    ax.tick_params(axis="x", length=0)
    fig.tight_layout(pad=.4); fig.savefig(os.path.join(folder, "fig1_decay.png"), dpi=300); plt.close(fig)

    fig, ax = plt.subplots(figsize=(3.45, 2.75))
    for k, r in xw.iterrows():
        roll = res.loc[k].roll; g = roll if roll in (GOOD, BAD) else "KM-150"
        ax.plot(HOURS, r.values, color=col[g], lw=.8, alpha=.75, zorder=3 if g == BAD else 2)
        if g == BAD:
            t = np.linspace(2500, min(3800, (0.1 - inv.loc[k].i) / inv.loc[k].s), 60)
            ax.plot(t, 1 / (inv.loc[k].i + inv.loc[k].s * t), color=col[g], lw=.6, ls=(0, (3, 2)), alpha=.55)
    ax.axhline(10, color="black", lw=1); ax.text(30, 10.2, "Lockout limit", fontsize=9)
    ax.axvline(2500, color="#999999", lw=.7, ls=":"); ax.text(2460, 10.2, "tested", fontsize=8.5, color="#666666", ha="right")
    ax.text(2540, 10.2, "projected", fontsize=8.5, color="#666666")
    ax.text(700, 4.0, f"KM-120E\nroll {BAD}", color=col[BAD], fontsize=9, fontweight="bold")
    ax.text(3790, 2.0, f"KM-120E\nroll {GOOD}", color=col[GOOD], fontsize=9, fontweight="bold", ha="right", va="center")
    ax.text(3790, .7, "KM-150", color=col["KM-150"], fontsize=9, fontweight="bold", ha="right", va="center")
    ax.set_xlim(0, 3800); ax.set_ylim(0, 11); ax.set_xlabel("Run hours"); ax.set_ylabel("Crossover, mA/cm², each cell")
    ax.set_xticks([0, 1000, 2000, 3000], ["0", "1,000", "2,000", "3,000"])
    fig.tight_layout(pad=.4); fig.savefig(os.path.join(folder, "fig2_crossover.png"), dpi=300); plt.close(fig)


if __name__ == "__main__":
    main()
