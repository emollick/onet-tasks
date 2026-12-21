"""Builds the results workbook (sheets T1 to T6) from the files named in a run config."""
from __future__ import annotations

import json
import platform
from pathlib import Path

import numpy as np
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Alignment, Border, PatternFill, Side
from openpyxl.styles import Font as _Font
from openpyxl.utils import get_column_letter

from . import __version__, bridge, evidence
from . import tape as tp
from .backtest import backtest
from .model import fit
from .simulate import interval, simulate

PCT, USD, INT, NUM = "0.00%", "#,##0", "#,##0", "0.00"


def Font(**k):
    """Calibri at 10 points unless told otherwise."""
    return _Font(**{"name": "Calibri", "size": 10, **k})


HEAD = PatternFill("solid", fgColor="1F3A4D")
TOTAL = Border(top=Side(style="thin", color="1F3A4D"))


class Sheet:
    """Small writer: titled tables stacked down one sheet."""

    def __init__(self, wb, title, heading, widths):
        self.ws = wb.create_sheet(title)
        self.ws.sheet_view.showGridLines = False
        self.row = 1
        self.width = len(widths)
        for i, w in enumerate(widths):
            self.ws.column_dimensions[get_column_letter(i + 1)].width = w
        self.text(heading, Font(bold=True, size=14, color="1F3A4D"))
        self.ws.page_setup.orientation = "landscape"
        self.ws.page_setup.fitToWidth, self.ws.page_setup.fitToHeight = 1, 0
        self.ws.sheet_properties.pageSetUpPr.fitToPage = True

    def text(self, s, font=None):
        c = self.ws.cell(self.row, 1, s)
        c.font = font or Font(size=10, color="444444")
        c.alignment = Alignment(wrap_text=True, vertical="top")
        self.ws.merge_cells(start_row=self.row, start_column=1, end_row=self.row, end_column=self.width)
        chars = sum(self.ws.column_dimensions[get_column_letter(i + 1)].width for i in range(self.width))
        big = 20 if font is not None and font.size and font.size > 12 else 14
        self.ws.row_dimensions[self.row].height = big * (1 + int(len(str(s)) / (chars * 1.02)))
        self.row += 1

    def table(self, df, formats=None, title=None, total=False, gap=1):
        """Write a DataFrame; returns (first data row, last data row)."""
        formats = formats or {}
        self.row += gap
        if title:
            self.text(title, Font(bold=True, size=11, color="1F3A4D"))
        lines = 1
        words = [df.iloc[:, j].map(lambda v: isinstance(v, str)).any() for j in range(len(df.columns))]
        for j, name in enumerate(df.columns, 1):
            c = self.ws.cell(self.row, j, str(name))
            c.font, c.fill = Font(bold=True, color="FFFFFF"), HEAD
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if j == 1 or words[j - 1] else "right", indent=int(j > 1 and words[j - 1]))
            lines = max(lines, 1 + int(len(str(name)) / (self.ws.column_dimensions[get_column_letter(j)].width * 0.95)))
        self.ws.row_dimensions[self.row].height = 15 * lines
        self.row += 1
        first = self.row
        for rec in df.itertuples(index=False):
            high = 1
            for j, (name, v) in enumerate(zip(df.columns, rec), 1):
                if v is None or (isinstance(v, (float, np.floating)) and np.isnan(v)):
                    v = None
                elif isinstance(v, np.generic):
                    v = v.item()
                elif isinstance(v, pd.Timestamp):
                    v = v.to_pydatetime()
                c = self.ws.cell(self.row, j, v)
                c.font = Font()
                f = formats.get(name)
                if isinstance(v, str):
                    c.alignment = Alignment(wrap_text=True, vertical="top", horizontal="left", indent=int(j > 1))
                    high = max(high, 1 + int(len(v) / (self.ws.column_dimensions[get_column_letter(j)].width * 1.0)))
                else:
                    c.alignment = Alignment(vertical="top", horizontal="left" if j == 1 else None)
                    if f:
                        c.number_format = f
            if high > 1:
                self.ws.row_dimensions[self.row].height = 14.5 * high
            self.row += 1
        if total:
            for j in range(1, len(df.columns) + 1):
                c = self.ws.cell(self.row - 1, j)
                c.font, c.border = Font(bold=True), TOTAL
        return first, self.row - 1


def load_config(path):
    """Read a run config (JSON)."""
    return json.loads(Path(path).read_text())


def read_inputs(cfg, folder):
    """Tape, pool rows (tape fields for the notes in the pool file) and the pool file itself.

    Stops if a pool note is missing from the tape or differs from it in balance, rate or
    developer, or breaks the term summary's eligibility tests that the tape can check.
    """
    folder = Path(folder)
    tape = tp.load_tape(folder / cfg["tape"])
    pool = pd.read_csv(folder / cfg["pool"])
    j = pool.merge(tape, on="LOAN_ID", how="left", suffixes=("_POOL", ""))
    bad = (j["DEV_CD"].isna() | ((j["CUTOFF_BAL"] - j["CUR_BAL"]).abs() > 0.005) | (j["DEV_CD_POOL"] != j["DEV_CD"])
           | ((j["NOTE_RATE_POOL"] - j["NOTE_RATE"]).abs() > 1e-9))
    if bad.any() or pool["LOAN_ID"].duplicated().any():
        raise tp.TapeError(f"pool file and tape disagree on {int(bad.sum())} note(s)")
    if j["PAY_HIST"].str[-1].ne("C").any() or j["PAY_HIST"].str.contains("[45]").any():
        raise tp.TapeError("pool holds a note that is late or has already defaulted")
    return tape, tape[tape["LOAN_ID"].isin(pool["LOAN_ID"])], pool


def build(cfg, folder, out, log=print):
    """Run everything and write the workbook. Returns the pieces for charts and checks."""
    folder = Path(folder)
    asof = cfg["asof"]
    tape, notes, _ = read_inputs(cfg, folder)
    log("fitting")
    model = fit(tape, asof)
    base = model.project(notes, asof)
    bal = base.total.attrs["opening_balance"]
    wb = Workbook()
    wb.remove(wb.active)
    r = {"model": model, "base": base, "balance": bal, "cfg": cfg}

    _t1(wb, tape, cfg)
    _t2(wb, model, cfg)
    log("simulating the pool")
    sim = simulate(model, notes, asof, draws=cfg["draws"], seed=cfg["seed"])
    r["sim"] = sim
    log("scenarios")
    _t3(wb, r, tape, notes, cfg)
    log("backtest")
    _t4(wb, r, tape, cfg)
    _t5(wb, r, tape, notes, cfg, folder)
    letters = pd.read_excel(folder / cfg["letters"])
    _t6(wb, r, tape, cfg, letters)
    wb.save(out)
    log(f"wrote {out}")
    return r


# ---------------------------------------------------------------------------------- T1
def _t1(wb, tape, cfg):
    o = tp.outcomes(tape)
    t = pd.crosstab(tape["DEV_CD"], o["OUTCOME"]).reindex(columns=tp.OUTCOMES, fill_value=0)
    t["All notes"] = t.sum(1)
    t["Open: on the book"] = (o["OUTCOME"].eq("Open") & ~o["BUYBACK"]).groupby(tape["DEV_CD"]).sum()
    t["Open: bought back at 90+ days"] = o["BUYBACK"].groupby(tape["DEV_CD"]).sum()
    t.loc["Total"] = t.sum()
    s = Sheet(wb, "T1 Events", f"T1. Notes by developer and outcome, tape of {cfg['asof']}", [26, 15, 15, 15, 15, 15, 17, 19])
    s.text("One outcome per note, the first to happen. Gross default is the first month-end at 120 days past due, or charge-off if earlier; later cures and payoffs do not undo it.")
    s.table(t.reset_index(names="Developer"), {c: INT for c in t}, total=True)
    code = tape["LIQ_CD"].fillna("On the book")
    x = pd.crosstab(code, o["OUTCOME"]).reindex(columns=tp.OUTCOMES, fill_value=0)
    x = x.rename(index={"CO": "CO  charged off", "PIFD": "PIFD  paid by developer", "PIFO": "PIFO  paid by obligor"})
    x["All notes"] = x.sum(1)
    x.loc["Total"] = x.sum()
    s.table(x.reset_index(names="Tape removal code"), {c: INT for c in x}, "How the tape's removal codes map to outcomes", total=True)
    s.row += 1
    s.text("Bought back at 90+ days: the developer used its option under MLPSA 5.04 on a note 90-119 days past due. The note had not defaulted, prepaid by the obligor's choice or matured, so under QL-07 section 3 it is Open. The model treats it as censored at removal, not as a payoff.")
    s.text("A developer payoff of a current note is an upgrade (MLPSA 5.02) and counts as voluntary prepayment.")
    s.text("One Lantern Mesa note (205174) was bought back 90 days late in the month after its final scheduled month. Under the QL-07 convention a payoff at or after that month is scheduled maturity.")


# ---------------------------------------------------------------------------------- T2
def _t2(wb, model, cfg):
    ref = pd.DataFrame(cfg["reference_notes"]).set_index("Ref")
    marks = cfg["curve_mobs"]
    def wide(c, col):
        w = c.pivot(index="NOTE", columns="MOB", values=col)[marks]
        w.columns = [f"MOB {k}" for k in marks]
        return ref.join(w).reset_index()
    c = model.curve(ref, max(marks))
    s = Sheet(wb, "T2 Reference notes", f"T2. Reference notes originated {cfg['asof']}: cumulative probability by note count", [10, 11, 12, 12, 12] + [11] * 6)
    f = {f"MOB {k}": PCT for k in marks}
    s.table(wide(c, "cum_default"), f, "Gross default")
    s.table(wide(c, "cum_prepayment"), f, "Voluntary prepayment (obligor payoffs and developer upgrades)")
    devs = {x.dev for x in model.shifts}
    sub = ref[ref["DEV_CD"].isin(devs)]
    if len(sub):
        off = model.curve(sub, max(marks), shift_path={d: ("end", 0) for d in devs})
        w = off.pivot(index="NOTE", columns="MOB", values="cum_default")[marks]
        w.columns = [f"MOB {k}" for k in marks]
        s.table(sub.join(w).reset_index(), f, "Gross default if the developer step ended at origination (not the base case)")
    s.row += 1
    s.text("Conditional on nothing but the characteristics shown. Default and prepayment compete: a note that prepays cannot default later. No credit for developer buy-backs.")
    s.text("R3: Sierra Palms has only sold us seasoned portfolios (7 months old or more), so its first months rest on the age pattern of the flow developers.")
    s.text("R5 is priced as an unscored note. Country of residence adds nothing once the no-score flag is in (tested). At 84 months the note matures, so MOB 120 equals MOB 84 plus a few late defaults.")


# ---------------------------------------------------------------------------------- T3
def _marks(v, months, bal):
    c = np.cumsum(np.asarray(v, float)) / bal
    return [c[k - 1] for k in months] + [c[-1]]


def _t3(wb, r, tape, notes, cfg):
    model, base, bal, sim = r["model"], r["base"], r["balance"], r["sim"]
    asof, months, T = cfg["asof"], cfg["pool_months"], base.total
    names = [f"Month {k}" for k in months] + ["Lifetime"]
    ix = [k - 1 for k in months] + [-1]
    lo, hi = interval(sim["dollars"] / bal, cfg["interval"])
    s = Sheet(wb, "T3 Pool 2026-B", f"T3. Pool {cfg['pool_name']}: monthly projection from cut-off {asof}", [44, 14, 14, 14, 14, 14, 14, 14, 14, 14])
    s.text(f"{len(notes):,} notes, ${bal:,.2f}. Month 1 is {T['month_end'].iloc[0]:%B %Y}. Base case: Lantern Mesa step carried forward, no credit for developer buy-backs, no credit for recoveries.")
    q = f"{cfg['interval']:.0%}"
    tab = pd.DataFrame([["Cumulative gross default"] + _marks(T["gross_default"], months, bal),
                        [f"  {q} interval, low"] + [lo[i] for i in ix], [f"  {q} interval, high"] + [hi[i] for i in ix],
                        ["Cumulative voluntary prepayment"] + _marks(T["voluntary_prepayment"], months, bal),
                        ["Cumulative scheduled principal"] + _marks(T["scheduled_principal"], months, bal)],
                       columns=["% of cut-off balance"] + names)
    s.table(tab, {n: PCT for n in names}, "Base case")
    r["summary"] = tab
    s.text(f"Interval: {cfg['draws']:,} simulations (seed {cfg['seed']}) covering estimation error, year-to-year variation seen since 2018 and chance across notes. It is conditional on the base case and does not cover the Lantern Mesa step ending, a deeper recession or buy-back behaviour.")

    trig = {int(k): v for k, v in cfg["triggers"].items()}
    cum = (T["gross_default"].cumsum() / bal).to_numpy()
    rows = []
    for k, lev in list(trig.items()) + [(None, cfg["trigger_after"])]:
        i = k - 1 if k else len(cum) - 1
        later = [q for q in trig if k and q > k]
        over = np.flatnonzero(cum[:(min(later) - 1 if later else len(cum))] > lev)
        rows.append([f"{tp.month_end(tp.asof_month(asof) + k):%B %Y} (month {k})" if k else "Thereafter, tested at maturity", lev, cum[i], lev - cum[i], hi[i],
                     float((sim["dollars"][:, i] / bal > lev).mean()), lev / cum[i] - 1,
                     f"{T['month_end'].iloc[over[0]]:%b %Y}" if len(over) else "No"])
    tt = pd.DataFrame(rows, columns=["Trigger date", "Trigger level", "Base case", "Headroom", "Interval high", "Simulated chance above", "Defaults could rise by", "Above this level before the next date?"])
    s.table(tt, {"Trigger level": PCT, "Base case": PCT, "Headroom": PCT, "Interval high": PCT, "Simulated chance above": PCT, "Defaults could rise by": "0%"}, "Against the term summary triggers")
    s.text("Tested on the dates listed. The draft does not say what level applies between dates. The last column shows the month the base case would pass each level if that level held until the next date.")
    r["triggers"] = tt

    lf = base.lifetime("DEV_CD")
    lf.loc["Total"] = lf.sum()
    dv = pd.DataFrame({"Developer": lf.index, "Notes": lf["notes"].to_numpy(), "Cut-off balance": lf["balance"].to_numpy(),
                       "Gross default $": lf["gross_default"].to_numpy(), "Gross default %": (lf["gross_default"] / lf["balance"]).to_numpy(),
                       "Voluntary prepayment %": (lf["voluntary_prepayment"] / lf["balance"]).to_numpy(),
                       "Share of pool defaults": (lf["gross_default"] / lf["gross_default"].iloc[-1]).to_numpy()})
    s.table(dv, {"Notes": INT, "Cut-off balance": USD, "Gross default $": USD, "Gross default %": PCT, "Voluntary prepayment %": PCT, "Share of pool defaults": PCT},
            "Lifetime by developer, base case", total=True)
    r["by_dev"] = dv

    rows = [["Base case"] + _marks(T["gross_default"], months, bal) + [_marks(T["voluntary_prepayment"], months, bal)[-1], "Yes", ""]]
    for sc in cfg["scenarios"]:
        m = model
        if "fit" in sc:
            o = dict(sc["fit"])
            o["shifts"] = [tuple(x) for x in o["shifts"]] if o.get("shifts") else None
            o["vintages"] = [tuple(x) for x in o.get("vintages", [])]
            m = fit(tape, asof, **o)
        k = {a: ({d: tuple(p) for d, p in v.items()} if a == "shift_path" else v) for a, v in sc.get("project", {}).items()}
        x = m.project(notes, asof, **k).total
        d = _marks(x["gross_default"], months, bal)
        ok = all(a <= b for a, b in zip(d, [trig[q_] for q_ in months] + [cfg["trigger_after"]]))
        rows.append([sc["name"]] + d + [_marks(x["voluntary_prepayment"], months, bal)[-1], "Yes" if ok else "No", sc["note"]])
    sc = pd.DataFrame(rows, columns=["Cumulative gross default, % of cut-off balance"] + names + ["Lifetime prepay", "Inside all triggers", "Note"])
    r["scenarios"] = sc
    wide = sc.drop(columns="Note")
    s.table(wide, {n: PCT for n in names + ["Lifetime prepay"]}, "Alternative scenarios")
    for a, b in zip(sc.iloc[1:, 0], sc["Note"].iloc[1:]):
        s.text(f"{a}: {b}")

    level = [trig.get(k) for k in T["month"]]
    mo = pd.DataFrame({"Month end": T["month_end"], "Month": T["month"], "Gross default": T["gross_default"], "Voluntary prepayment": T["voluntary_prepayment"],
                       "Scheduled principal": T["scheduled_principal"], "Ending balance": T["ending_balance"], "Cum. default %": cum,
                       "Interval low": lo, "Interval high": hi, "Trigger": np.array(level, float)})
    f1, f2 = s.table(mo, {"Month end": "mmm yyyy", "Month": INT, "Gross default": USD, "Voluntary prepayment": USD, "Scheduled principal": USD,
                          "Ending balance": USD, "Cum. default %": PCT, "Interval low": PCT, "Interval high": PCT, "Trigger": PCT}, "Monthly projection, dollars")
    for i in range(f1, f2 + 1):
        s.ws.cell(i, 1).alignment = Alignment(horizontal="left")
    foot = pd.DataFrame([["Total", None, T["gross_default"].sum(), T["voluntary_prepayment"].sum(), T["scheduled_principal"].sum()]],
                        columns=["a", "b", "c", "d", "e"])
    for j, v in enumerate(foot.iloc[0], 1):
        c = s.ws.cell(s.row, j, None if v is None or v != v else v)
        c.font, c.border, c.number_format = Font(bold=True), TOTAL, USD
    s.row += 1
    s.text("Defaults plus prepayment plus scheduled principal equal the cut-off balance. Gross default dollars are the balance after the last payment received. Prepayment dollars are the balance paid off. Scheduled principal includes catch-up and final payments.")
    ch = LineChart()
    ch.title, ch.height, ch.width = "Cumulative gross default and triggers", 9, 18
    for col in (7, 8, 9, 10):
        ch.add_data(Reference(s.ws, min_col=col, min_row=f1 - 1, max_row=f1 + 83), titles_from_data=True)
    ch.set_categories(Reference(s.ws, min_col=2, min_row=f1, max_row=f1 + 83))
    for srs, colr, dash in zip(ch.series, ("1F3A4D", "8FA9B8", "8FA9B8", "B5482F"), (None, "dash", "dash", None)):
        srs.graphicalProperties.line.solidFill = colr
        srs.graphicalProperties.line.width = 22000 if dash is None else 12000
        if dash:
            srs.graphicalProperties.line.dashStyle = dash
        srs.smooth = False
    ch.series[3].marker.symbol, ch.series[3].marker.size = "diamond", 9
    ch.series[3].marker.graphicalProperties.solidFill = "B5482F"
    ch.series[3].graphicalProperties.line.noFill = True
    ch.y_axis.number_format, ch.x_axis.title = "0%", "Months after cut-off"
    ch.x_axis.delete = ch.y_axis.delete = False
    ch.x_axis.tickLblSkip = 12
    ch.legend.position = "b"
    s.ws.add_chart(ch, "L3")


# ---------------------------------------------------------------------------------- T4
def _t4(wb, r, tape, cfg):
    b = cfg["backtest"]
    tab, timing, det = backtest(tape, b["asof"], b["months"], draws=cfg["draws"], seed=cfg["seed"], level=cfg["interval"])
    r["backtest"], r["timing"], r["bt_detail"] = tab, timing, det
    s = Sheet(wb, "T4 Backtest", f"T4. Backtest: fit as of {b['asof']}, {b['months']} months projected", [14, 10, 12, 10, 10, 10, 12, 13, 13, 16, 13, 14, 13])
    s.text("Every note on the book that day that had not already defaulted, late notes included. The fit sees only what was known then. Number of notes.")
    one = {c: "0.0" for c in ("Expected defaults (A)", "90% low", "90% high", "Expected, no buy-backs (B)", "Actual incl. buy-backs x conversion (B)", "Expected (A) without step", "Current tool, same date")}
    two = {"Actual / expected (A)": NUM, "Actual / expected (B)": NUM, "Notes on book": INT, "Actual defaults": INT, "Bought back at 90+": INT}
    s.table(tab, {**one, **two}, total=True)
    s.row += 1
    s.text("A is the comparison QL-07 asks for. Developer buy-backs kept some 90-day notes from reaching default, so the expected number also lets developers buy back at the share known on that date.")
    s.text(f"B tests the base-case assumption of no buy-backs: actual defaults plus bought-back notes times {det['conversion']:.3f}, the share of other 90-day notes that went on to default.")
    s.text("Without step: the same fit with no developer step. Current tool: curve_tool_v3.py run on the tape as of that date, its 24-month default probability summed over the same notes.")
    found = ", ".join(x.label for x in det["model"].shifts) or "none"
    s.text(f"Steps found using data to {b['asof']} only: {found}.")
    s.table(timing, {"Expected defaults (A)": "0.0", "90% low": "0.0", "90% high": "0.0", "Actual defaults": INT}, "Timing: cumulative gross defaults, all developers (basis A)")


# ---------------------------------------------------------------------------------- T5
def _t5(wb, r, tape, notes, cfg, folder):
    asof, bal, months = cfg["asof"], r["balance"], cfg["pool_months"]
    ws = load_workbook(folder / cfg["tool_results"], data_only=True)
    filed = next(row for sh in ws for row in sh.iter_rows(values_only=True) if row[0] == "Total")
    paths = bridge.tool_paths(tape, notes, asof)
    plain = fit(tape, asof, shifts=None)
    paths.append(("drivers", plain.project(notes, asof).flows["gross_default"]))
    paths.append(("step", r["base"].flows["gross_default"]))
    if abs(paths[0][1].sum() - filed[2]) > 1:
        raise RuntimeError("could not reproduce the current tool's filed figure")
    devs = sorted(notes["DEV_CD"].unique())
    masks = {d: (notes["DEV_CD"] == d).to_numpy() for d in devs}
    b = notes["CUR_BAL"].to_numpy()
    rows, prev = [], None
    for key, x in paths:
        tot = x.sum()
        c = x.sum(0).cumsum() / bal
        rows.append([bridge.LABELS[key][0], tot / bal, None if prev is None else (tot - prev) / bal, tot, bridge.LABELS[key][1]]
                    + [x[masks[d]].sum() / b[masks[d]].sum() for d in devs] + [c[k - 1] for k in months])
        prev = tot
    rows.append(["New base case", prev / bal, (prev - filed[2]) / bal, prev, "Change shown is the whole move from the current tool."]
                + rows[-1][5:])
    cols = ["Cause", "Lifetime default after this step", "Change", "Dollars after this step", "Why"] + devs + [f"Month {k}" for k in months]
    t = pd.DataFrame(rows, columns=cols)
    r["bridge"] = t
    s = Sheet(wb, "T5 Bridge", f"T5. Lifetime gross default on {cfg['pool_name']}: current tool to new figure", [36, 15, 11, 15, 64] + [10] * 8)
    s.text("Each line changes one thing and keeps the changes above it. A different order would give different line sizes but the same total.")
    s.table(t, {"Lifetime default after this step": PCT, "Change": '+0.00%;-0.00%;0.00%', "Dollars after this step": USD, **{d: PCT for d in devs}, **{f"Month {k}": PCT for k in months}},
            total=True)
    s.row += 1
    s.text("Developer columns are lifetime default as a share of that developer's balance. Month columns are cumulative default on the whole pool, as a share of cut-off balance.")


# ---------------------------------------------------------------------------------- T6
def _t6(wb, r, tape, cfg, letters):
    model, st = r["model"], cfg["step_test"]
    s = Sheet(wb, "T6 Parameters", f"T6. Estimates, fit as of {cfg['asof']}", [42, 46, 14, 14, 14, 16, 14, 14])
    s.text(f"Monthly rates are 1 - exp(-exp(sum of terms)). Baseline note: {model.base_dev}, score 700, 10% down, 120 months. Spline: natural cubic in years on book, knots at {', '.join(map(str, model.knots))} months, flat after {model.knots[-1]}. Standard errors of the first three blocks are clustered by obligor.")
    s.table(model.params, {"Estimate": "0.0000", "Std. error": "0.0000", "z": NUM, "Rate multiplier": NUM, "Events": INT})
    s.text("Events: removals or missed payments among notes where the term is not zero. Spline terms have no meaning one at a time.")
    ev = pd.DataFrame([{"Rate": h.name, "Based on": f"{h.exposure:,} months of current notes", "Events": h.events,
                        "Year-to-year variation": model.wobble[k]} for k, h in model.hazards.items()])
    s.table(ev, {"Events": INT, "Year-to-year variation": PCT}, "Exposure and extra year-to-year variation (standard deviation, used in the interval)")
    log = pd.DataFrame(model.scan_log)
    log.insert(0, "Pass", (log["Developer"] == log["Developer"].iloc[0]).cumsum().map(lambda k: f"Scan {k}"))
    log["Accepted"] = log["Accepted"].map({True: "Yes", False: "No"})
    s.table(log, {"LR statistic": NUM, "Critical value": NUM, "Observed after": INT, "Expected after at prior level": "0.0"},
            "Scan for a lasting step in missed payments (1% chance of any false step)")
    step = next((x for x in model.shifts if x.dev == st["dev"]), None)
    if step is not None:
        lab = f"{step.start // 12}-{step.start % 12 + 1:02d}"
        r["step"] = step
        r["lik"] = evidence.step_or_vintage(tape, cfg["asof"], st["dev"], lab, st["vintage"])
        r["vint"] = evidence.by_vintage(model, step)
        r["after"] = evidence.after_event(model, step, st["first_month_after"])
        r["quarterly"] = evidence.quarterly(model, step, letters, st["sender"])
        s.table(r["lik"], {"Gain in fit (2 x log-likelihood)": "0.0"}, f"{st['dev']}: step or vintage")
        s.table(r["vint"], {"Before the step": NUM, "After the step": NUM, "Missed payments after": INT},
                f"{st['dev']}: missed payments divided by the number expected at the pre-{lab} level, by origination year")
        s.table(r["after"], {"Current note-months": INT, "Missed payments, actual": INT, "Expected if the step continues": "0.0",
                             "Expected at the pre-step level": "0.0", "Chance of this many at the pre-step level": "0.0E+00"},
                f"{st['dev']}: after the 24 April 2026 settlement")
        q = r["quarterly"].reset_index(names="Quarter")
        q["Quarter"] = q["Quarter"].astype(str)
        q.columns = ["Quarter", "Missed-payment rate of current notes, per month", "Fitted", "Without step", "Letters"]
        s.table(q, {"Missed-payment rate of current notes, per month": PCT, "Fitted": PCT, "Without step": PCT, "Letters": INT},
                f"{st['dev']}: missed payments and letters from {st['sender']} (last quarter is part-complete)")
    r["buyback"] = evidence.buyback_use(tape, cfg["asof"])
    s.table(r["buyback"], {"Balance bought": USD, "Notes bought back": INT, "Bought back": USD, "of which last 12 months": USD, "Share used": PCT, "Cap": PCT},
            "Developer buy-backs against the MLPSA 5.04 cap")
    run = pd.DataFrame({"Run record": ["Library", "Python", "numpy / pandas", "Simulation seed", "Scan seed", "Input tape", "Pool file"],
                        "Value": [f"calico_curves {__version__}", platform.python_version(), f"{np.__version__} / {pd.__version__}", str(cfg["seed"]),
                                  "20260731", cfg["tape"], cfg["pool"]]})
    s.table(run)
