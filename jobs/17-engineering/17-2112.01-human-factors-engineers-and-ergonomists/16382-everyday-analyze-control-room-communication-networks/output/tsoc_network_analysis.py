#!/usr/bin/env python3
"""TSOC console trial: communication network analysis to HF-GL-014 Rev 3.

Reads the raw exports, screens every record, builds the twelve session matrices, works out the
measures, and writes the workbook and the sociogram page.

    python3 tsoc_network_analysis.py INPUT_DIR OUTPUT_DIR

INPUT_DIR holds voice_recorder_export_SIMRM.csv, face_to_face_coding_log.xlsx, session_register.xlsx.
Needs pandas, numpy, scipy, networkx, openpyxl, matplotlib. If LibreOffice (soffice) is on the path
the workbook is recalculated and saved so that its formulas also show values in previewers.

Counts, rates, density, centralization, differences, intervals and p values are live formulas in the
workbook. Betweenness cannot be a cell formula; it is calculated here twice, by networkx and by a
separate path count, and the run stops if the two disagree. The workbook formulas are then read back
and compared with this script's own figures.
"""
import itertools, shutil, subprocess, sys, tempfile
from collections import deque
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from scipy import stats

ROLES = ["SS", "RC", "TOE", "TOW", "BA", "GD", "SWC", "FDC", "DOL", "NTF"]
SWITCHING = ["SWC", "FDC", "TOE", "TOW"]
N = len(ROLES)
CUTOFF = 2                 # HF-GL-014 section 3: a tie is two or more events in the session
DRAW_MIN = 2.0             # sociogram: links below this hourly rate are not drawn
CREWS = list("ABCDEF")
XLSX, PDF = "TSOC_network_analysis.xlsx", "TSOC_sociograms.pdf"

# Console centers in feet, from DWG TSOC-SIM-A-112 Rev C (11 ft columns, 15 ft between rows)
PLAN = {"Current": [["TOW", "TOE", "RC", "BA", "GD"], ["FDC", "NTF", "SS", "DOL", "SWC"]],
        "Trial": [["TOW", "SWC", "TOE", "BA", "GD"], ["DOL", "FDC", "SS", "RC", "NTF"]]}
POS = {lay: {r: (11 * x, 15 * (1 - y)) for y, row in enumerate(rows) for x, r in enumerate(row)}
       for lay, rows in PLAN.items()}

REASONS = [  # order in which the rules are applied; the first that applies is the stated reason
    ("before", "Before exercise start"),
    ("after", "At or after exercise end"),
    ("hold", "During hold"),
    ("unans", "Call not answered"),
    ("ack", "Acknowledgement (ACK)"),
    ("ctl", "Exercise control (CTL), outside the ten roles"),
    ("unk", "Unknown addressee (UNK)"),
    ("bc", "Broadcast: in broadcast rate, not in network")]
RTEXT = dict(REASONS)


# ------------------------------------------------------------------ read and screen
def read_inputs(src):
    reg = pd.read_excel(src / "session_register.xlsx", sheet_name="Sessions", header=3)
    for c in ["Exercise start", "Exercise end", "Hold start", "Hold end"]:
        reg[c] = [pd.Timestamp(f"{d:%Y-%m-%d} {t}") if pd.notna(t) else pd.NaT for d, t in zip(reg.Date, reg[c])]
    reg["hold_h"] = ((reg["Hold end"] - reg["Hold start"]).dt.total_seconds() / 3600).fillna(0)
    reg["hours"] = (reg["Exercise end"] - reg["Exercise start"]).dt.total_seconds() / 3600 - reg.hold_h
    lines = pd.read_excel(src / "session_register.xlsx", sheet_name="Roles and lines", header=0)
    maps = {}
    for lay, col in (("Current", lines.columns[2]), ("Trial", lines.columns[3])):
        m = {}
        for code, val in zip(lines.iloc[:, 0], lines[col]):
            a, _, b = str(val).partition("-")
            m.update({str(n): code for n in range(int(a), int(b or a) + 1)})
        maps[lay] = m
    voice = pd.read_csv(src / "voice_recorder_export_SIMRM.csv", dtype=str)
    log = pd.read_excel(src / "face_to_face_coding_log.xlsx", sheet_name="Log")
    return reg, lines, maps, voice, log


def screen(reg, maps, voice, log):
    """One row per record and addressee, with the screening result."""
    by_date = {f"{r.Date:%Y-%m-%d}": r for _, r in reg.iterrows()}
    by_ses = {r.Session: r for _, r in reg.iterrows()}
    out = []

    def add(s, source, ref, t, frm, tos, code, dialled):
        hits = []
        if t < s["Exercise start"]: hits.append("before")
        if t >= s["Exercise end"]: hits.append("after")
        if pd.notna(s["Hold start"]) and s["Hold start"] <= t < s["Hold end"]: hits.append("hold")
        if source == "Phone" and code != "ANSWERED": hits.append("unans")
        if source == "Face to face" and code == "ACK": hits.append("ack")
        for i, to in enumerate(tos):
            h = hits + (["ctl"] if "CTL" in (frm, to) else []) + (["unk"] if to == "UNK" else []) \
                + (["bc"] if to == "ALL" else [])
            out.append(dict(Session=s.Session, Crew=s.Crew, Layout=s.Layout, Source=source, Ref=ref, t=t,
                            Dialled=dialled, From=frm, To=to, Code=code, Part=i + 1, Why=h[0] if h else "ok",
                            Also="; ".join(RTEXT[x] for x in h[1:])))

    for r in voice.itertuples():
        s = by_date[r.StartLocal[:10]]; m = maps[s.Layout]      # an unlisted line number stops the run
        add(s, "Phone", int(r.CallID), pd.Timestamp(r.StartLocal), m[r.CallingLine],
            [m[x] for x in r.CalledLine.split(";")], r.Disposition, f"{r.CallingLine} > {r.CalledLine}")
    for i, r in enumerate(log.itertuples()):
        s = by_ses[r.Session]
        assert r.Date == s.Date
        add(s, "Face to face", i + 2, pd.Timestamp(f"{r.Date:%Y-%m-%d} {r.Time}"), r.From, r.To.split(";"), r.Code, "")
    ev = pd.DataFrame(out)
    assert set(ev.From) | set(ev.To) <= set(ROLES) | {"CTL", "ALL", "UNK"}
    return ev.sort_values(["Session", "t", "Source", "Ref", "Part"], kind="stable").reset_index(drop=True)


# ------------------------------------------------------------------ measures
def betweenness(M, cut=CUTOFF):
    g = nx.DiGraph(); g.add_nodes_from(ROLES)
    g.add_edges_from((ROLES[i], ROLES[j]) for i in range(N) for j in range(N) if i != j and M[i, j] >= cut)
    nxb = nx.betweenness_centrality(g, normalized=True)
    # independent check: v is on a shortest s-t path when d(s,v)+d(v,t)=d(s,t)
    A = [[j for j in range(N) if j != i and M[i, j] >= cut] for i in range(N)]
    D, S = np.full((N, N), np.inf), np.zeros((N, N))
    for s in range(N):
        D[s, s], S[s, s], q = 0, 1, deque([s])
        while q:
            u = q.popleft()
            for w in A[u]:
                if D[s, w] == np.inf: D[s, w] = D[s, u] + 1; q.append(w)
                if D[s, w] == D[s, u] + 1: S[s, w] += S[s, u]
    for v in range(N):
        own = sum(S[s, v] * S[v, t] / S[s, t] for s in range(N) for t in range(N)
                  if len({s, v, t}) == 3 and D[s, t] < np.inf and D[s, v] + D[v, t] == D[s, t]) / ((N - 1) * (N - 2))
        assert abs(own - nxb[ROLES[v]]) < 1e-12
    return np.array([nxb[r] for r in ROLES])


def sign_flip_p(d):
    flips = np.array(list(itertools.product([1, -1], repeat=len(d)))) @ d / len(d)
    return float(np.mean(np.abs(flips) >= abs(np.mean(d)) - 1e-9))


def ptext(p): return f"{p + 1e-9:.3f}"        # rounds 0.0625 to 0.063, as Excel does


def analyse(reg, ev):
    ok = ev[ev.Why == "ok"]
    ix = {r: i for i, r in enumerate(ROLES)}
    res = {}
    for s in reg.itertuples():
        e = ok[ok.Session == s.Session]
        M = np.zeros((N, N), int); np.add.at(M, (e.From.map(ix).values, e.To.map(ix).values), 1)
        assert np.trace(M) == 0
        b = {c: betweenness(M, c) for c in (1, 2, 3)}
        st = (M.sum(1) + M.sum(0)) / s.hours / (N - 1)
        bc = ev[(ev.Session == s.Session) & (ev.Why == "bc")]
        res[s.Session] = dict(M=M, B=b, status=st, density=(M >= CUTOFF).sum() / (N * (N - 1)),
                              central=(b[2].max() - b[2]).sum() / (N - 1), bcast=len(bc) / s.hours,
                              key=[r for r, x in zip(ROLES, st) if x > st.mean() + st.std(ddof=1)])
    return res


def thinning_check(reg, ev, res, reps=1000):
    """Extra check, not in HF-GL-014: is the fall only because trial sessions had more events?
    Draw trial events at random down to the same crew's current-layout count, recompute, average."""
    rng = np.random.default_rng(14); ok = ev[ev.Why == "ok"]; ix = {r: i for i, r in enumerate(ROLES)}
    d = []
    for c in CREWS:
        a, b = (reg[(reg.Crew == c) & (reg.Layout == x)].Session.iloc[0] for x in ("Current", "Trial"))
        e = ok[ok.Session == b]; f, t = e.From.map(ix).values, e.To.map(ix).values
        n = int(res[a]["M"].sum()); v = []
        for _ in range(reps):
            p = rng.choice(len(e), min(n, len(e)), replace=False)
            M = np.zeros((N, N), int); np.add.at(M, (f[p], t[p]), 1)
            v.append(nx.betweenness_centrality(nx.from_numpy_array(M >= CUTOFF, create_using=nx.DiGraph))[0])
        d.append(np.mean(v) - res[a]["B"][2][0])
    return np.array(d)


# ------------------------------------------------------------------ workbook
NAVY, PALE, BAND, INPUT = "1F3A4D", "DCE6EC", "F4F7F9", "1F4FA3"
thin = Side(style="thin", color="B8C4CC"); BOX = Border(bottom=thin)


def put(ws, ref, v, bold=False, size=10, color="000000", fill=None, fmt=None, wrap=False, h=None, va="center", it=False):
    c = ws[ref]; c.value = v
    c.font = Font(name="Calibri", size=size, bold=bold, color=color, italic=it)
    c.alignment = Alignment(horizontal=h, vertical=va, wrap_text=wrap)
    if fill: c.fill = PatternFill("solid", fgColor=fill)
    if fmt: c.number_format = fmt
    return c


def head(ws, row, col, labels, height=30):
    for i, t in enumerate(labels):
        put(ws, f"{L(col + i)}{row}", t, True, 10, "FFFFFF", NAVY, wrap=True, h="center" if i or col > 1 else "left")
    ws.row_dimensions[row].height = max(height, ws.row_dimensions[row].height or 0)


def para(ws, row, text, c1, c2, height, size=10, bold=False, fill=None, color="000000", it=False):
    ws.merge_cells(start_row=row, end_row=row, start_column=c1, end_column=c2)
    put(ws, f"{L(c1)}{row}", text, bold, size, color, fill, wrap=True, va="top", it=it)
    ws.row_dimensions[row].height = height


def setup(ws, widths, title, sub=None, landscape=True, freeze=None, repeat=None):
    ws.sheet_view.showGridLines = False
    for i, w in enumerate(widths): ws.column_dimensions[L(i + 1)].width = w
    put(ws, "A1", title, True, 15, NAVY); ws.row_dimensions[1].height = 24
    if sub: put(ws, "A2", sub, size=10, color="555555")
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.paperSize = 1; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.header = ws.page_margins.footer = 0.3
    ws.page_margins.left = ws.page_margins.right = 0.5; ws.page_margins.top = ws.page_margins.bottom = 0.6
    ws.oddFooter.center.text = "&A, page &P of &N"
    if freeze: ws.freeze_panes = freeze
    if repeat: ws.print_title_rows = repeat


def build_workbook(path, reg, ev, res, lines, thin_d):
    wb = Workbook(); wb.properties.creator = ""; wb.properties.title = "TSOC console trial: communication network analysis"
    names = ["Answer", "Comparison", "Link changes", "Session measures", "Sociometric status", "Betweenness",
             "Matrices", "Screening summary", "Events", "Exact test", "Notes"]
    W = {n: (wb.active if i == 0 else wb.create_sheet()) for i, n in enumerate(names)}
    for n, w in W.items(): w.title = n
    S = list(reg.Session); R = reg.set_index("Session")
    cur = {c: reg[(reg.Crew == c) & (reg.Layout == "Current")].Session.iloc[0] for c in CREWS}
    tri = {c: reg[(reg.Crew == c) & (reg.Layout == "Trial")].Session.iloc[0] for c in CREWS}

    # ---- Events
    ws = W["Events"]
    setup(ws, [7, 9, 6, 9, 12, 11, 17, 18, 7, 7, 12, 10, 10, 42, 42], "Screened event list",
          "One row per record and addressee: a record addressed to two roles has two rows. Reference = recorder CallID, or row number in the coding log.",
          freeze="A5", repeat="4:4")
    head(ws, 4, 1, ["No.", "Session", "Crew", "Layout", "Source", "Reference", "Start", "Lines (from > to)", "From", "To",
                    "Disposition or code", "Addressee no.", "Result", "Reason left out of the network", "Other rules that also apply"])
    for i, e in enumerate(ev.itertuples()):
        r = i + 5
        rec = [i + 1, e.Session, e.Crew, e.Layout, e.Source, e.Ref, e.t.to_pydatetime(), e.Dialled, e.From, e.To, e.Code, e.Part,
               "Counted" if e.Why == "ok" else "Broadcast" if e.Why == "bc" else "Excluded",
               "" if e.Why == "ok" else RTEXT[e.Why], e.Also]
        for j, v in enumerate(rec):
            c = ws.cell(r, j + 1, v if v != "" else None); c.font = Font(name="Calibri", size=10, color="000000" if e.Why == "ok" else "7A7A7A")
            c.alignment = Alignment(horizontal="center" if j in (0, 2, 8, 9, 11) else "left")
            if j == 6: c.number_format = "yyyy-mm-dd hh:mm:ss"
    last = len(ev) + 4; ws.auto_filter.ref = f"A4:O{last}"
    E = {k: f"Events!${c}$5:${c}${last}" for k, c in dict(ses="B", src="E", frm="I", to="J", part="L", res="M", why="N").items()}

    # ---- Session measures (register part first: hours are used everywhere)
    ws = W["Session measures"]
    setup(ws, [9, 6, 9, 9, 11, 10, 10, 9, 9, 9, 9, 9, 8, 9, 10, 11, 11, 11, 12, 10, 10, 10], "Measures for each session",
          "HF-GL-014 Rev 3. SS = Shift Supervisor. Blue figures are typed in from the register or calculated by the script; black figures are formulas.", freeze="B5")
    head(ws, 4, 1, ["Session", "Crew", "Layout", "Scenario", "Date", "Exercise start", "Exercise end", "Hold, min", "Running hours",
                    "Events in network", "by phone", "face to face", "Ties (2+)", "Density", "SS sociometric status",
                    "SS betweenness, cut-off 2 (primary)", "SS betweenness, cut-off 1", "SS betweenness, cut-off 3",
                    "Betweenness centralization", "Broadcasts", "Broadcast rate, per h", "Unknown addressee"], 58)
    MR, SR, BR = {}, {}, {}
    for i, s in enumerate(S): MR[s] = 5 + i; SR[s] = 5 + i; BR[s] = 5 + i
    mat = {}
    for k, c in enumerate(CREWS):
        for side, s in ((0, cur[c]), (1, tri[c])): mat[s] = (5 + k * 15, 1 + side * 13)   # title row, first column
    cell = lambda s, i, j: f"Matrices!${L(mat[s][1] + 1 + j)}${mat[s][0] + 2 + i}"
    block = lambda s: f"Matrices!${L(mat[s][1] + 1)}${mat[s][0] + 2}:${L(mat[s][1] + N)}${mat[s][0] + 1 + N}"
    for s in S:
        r, q = MR[s], R.loc[s]
        vals = [s, q.Crew, q.Layout, q.Scenario, q.Date.to_pydatetime(), q["Exercise start"].time(), q["Exercise end"].time(), round(q.hold_h * 60),
                f"=ROUND((G{r}-F{r})*1440-H{r},0)/60", f"=SUM({block(s)})",
                f'=COUNTIFS({E["ses"]},A{r},{E["src"]},"Phone",{E["res"]},"Counted")', f'=COUNTIFS({E["ses"]},A{r},{E["src"]},"Face to face",{E["res"]},"Counted")',
                f'=COUNTIF({block(s)},">=2")', f"=M{r}/90", f"='Sociometric status'!D{SR[s]}", f"=Betweenness!D{BR[s]}",
                float(res[s]["B"][1][0]), float(res[s]["B"][3][0]), f"=Betweenness!N{BR[s]}",
                f'=COUNTIFS({E["ses"]},A{r},{E["res"]},"Broadcast")', f"=T{r}/I{r}", f'=COUNTIFS({E["ses"]},A{r},{E["why"]},"{RTEXT["unk"]}")']
        fm = [None] * 4 + ["d mmm yyyy", "hh:mm", "hh:mm", "0", "0.000", "0", "0", "0", "0", "0.000", "0.00", "0.000", "0.000", "0.000", "0.000", "0", "0.00", "0"]
        for j, v in enumerate(vals):
            put(ws, f"{L(j + 1)}{r}", v, fmt=fm[j], h="left" if j < 4 else "right", color=INPUT if j < 8 or j in (16, 17) else "000000",
                fill=BAND if r % 2 else None).border = BOX
    for k, (lab, a) in enumerate((("Current, mean of six", 5), ("Trial, mean of six", 11))):
        r = 18 + k; put(ws, f"A{r}", lab, True)
        for j in list(range(9, 22)): put(ws, f"{L(j)}{r}", f"=AVERAGE({L(j)}{a}:{L(j)}{a + 5})", True, fmt={9: "0.000", 10: "0.0", 11: "0.0", 12: "0.0", 13: "0.0", 15: "0.00", 20: "0.0", 21: "0.00"}.get(j, "0.000"), h="right")
    put(ws, "A20", "Unknown addressee, all sessions", True); put(ws, "V20", "=SUM(V5:V16)", True, h="right")

    # ---- Matrices
    ws = W["Matrices"]
    setup(ws, ([9] + [5.7] * 10 + [7, 3]) * 2, "Session matrices: counted events, phone and face to face together",
          "Rows = from, columns = to. One crew per row of blocks, current layout on the left. Shaded cells are ties (two or more events).", freeze="A4")
    ws.page_setup.fitToHeight = 0
    for s in S:
        r0, c0 = mat[s]; q = R.loc[s]
        put(ws, f"{L(c0)}{r0}", f"{s}   Crew {q.Crew}   {q.Layout} layout   {q.Scenario}", True, 11, NAVY)
        head(ws, r0 + 1, c0, ["From \\ To"] + ROLES + ["Sent"], 18)
        for i, a in enumerate(ROLES):
            r = r0 + 2 + i; put(ws, f"{L(c0)}{r}", a, True, fill=PALE)
            for j, b in enumerate(ROLES):
                f = None if i == j else f'=COUNTIFS({E["ses"]},"{s}",{E["frm"]},"{a}",{E["to"]},"{b}",{E["res"]},"Counted")'
                put(ws, f"{L(c0 + 1 + j)}{r}", f, h="center", fill="C9CFD3" if i == j else None, fmt='0;-0;"·"').border = BOX
            put(ws, f"{L(c0 + 11)}{r}", f"=SUM({L(c0 + 1)}{r}:{L(c0 + 10)}{r})", True, h="center")
        r = r0 + 12; put(ws, f"{L(c0)}{r}", "Received", True, fill=PALE)
        for j in range(11): put(ws, f"{L(c0 + 1 + j)}{r}", f"=SUM({L(c0 + 1 + j)}{r0 + 2}:{L(c0 + 1 + j)}{r0 + 11})", True, h="center")
        tl = f"{L(c0 + 1)}{r0 + 2}"
        ws.conditional_formatting.add(f"{tl}:{L(c0 + 10)}{r0 + 11}", FormulaRule(formula=[f"AND(ISNUMBER({tl}),{tl}>=2)"], fill=PatternFill("solid", bgColor="CFE3EE")))
    from openpyxl.worksheet.pagebreak import Break
    for k in (2, 4): ws.row_breaks.append(Break(id=4 + k * 15))

    # ---- Sociometric status
    ws = W["Sociometric status"]
    setup(ws, [10, 7, 10] + [8] * 10 + [3, 9, 9, 11, 14], "Sociometric status, all ten roles",
          "(Events sent + received) per running hour, divided by 9. Key role = above the mean plus one standard deviation (n - 1) of the ten roles; shaded.", freeze="D5")
    head(ws, 4, 1, ["Session", "Crew", "Layout"] + ROLES); head(ws, 4, 15, ["Mean", "SD", "Key role above", "Key roles"])
    def tail(r):
        put(ws, f"O{r}", f"=AVERAGE(D{r}:M{r})", fmt="0.00", h="right"); put(ws, f"P{r}", f"=STDEV(D{r}:M{r})", fmt="0.00", h="right")
        put(ws, f"Q{r}", f"=O{r}+P{r}", fmt="0.00", h="right")
        put(ws, f"R{r}", "=TRIM(" + "&".join(f'IF({L(4 + j)}{r}>$Q{r},"{x} ","")' for j, x in enumerate(ROLES)) + ")", True, h="center")
    for s in S:
        r = SR[s]; r0, c0 = mat[s]
        for j, v in enumerate((s, R.loc[s].Crew, R.loc[s].Layout)): put(ws, f"{L(j + 1)}{r}", v).border = BOX
        for j in range(N):
            put(ws, f"{L(4 + j)}{r}", f"=(Matrices!{L(c0 + 11)}{r0 + 2 + j}+Matrices!{L(c0 + 1 + j)}{r0 + 12})/'Session measures'!$I{MR[s]}/9", fmt="0.00", h="right").border = BOX
        tail(r)
    for r, lab, a in ((18, "Current, mean of six", 5), (19, "Trial, mean of six", 11)):
        put(ws, f"A{r}", lab, True)
        for j in range(N): put(ws, f"{L(4 + j)}{r}", f"=AVERAGE({L(4 + j)}{a}:{L(4 + j)}{a + 5})", True, fmt="0.00", h="right")
        tail(r)
    put(ws, "A20", "Change", True)
    for j in range(N): put(ws, f"{L(4 + j)}20", f"={L(4 + j)}19-{L(4 + j)}18", True, fmt="+0.00;-0.00;0.00", h="right")
    ws.conditional_formatting.add("D5:M19", FormulaRule(formula=["AND(ISNUMBER(D5),D5>$Q5)"], fill=PatternFill("solid", bgColor="F6C99A")))

    # ---- Betweenness
    ws = W["Betweenness"]
    setup(ws, [10, 7, 10] + [8] * 10 + [14, 16], "Betweenness, all ten roles, two-event cut-off",
          "Share of shortest directed paths between other pairs that pass through the role. Blue = calculated by the script, checked by two routines. Highest in each session shaded.", freeze="D5")
    head(ws, 4, 1, ["Session", "Crew", "Layout"] + ROLES + ["Centralization", "Highest among the other nine"], 44)
    for s in S:
        r = BR[s]
        for j, v in enumerate((s, R.loc[s].Crew, R.loc[s].Layout)): put(ws, f"{L(j + 1)}{r}", v).border = BOX
        for j in range(N): put(ws, f"{L(4 + j)}{r}", float(res[s]["B"][2][j]), fmt="0.000", h="right", color=INPUT).border = BOX
        put(ws, f"N{r}", f"=(10*MAX(D{r}:M{r})-SUM(D{r}:M{r}))/9", fmt="0.000", h="right"); put(ws, f"O{r}", f"=MAX(E{r}:M{r})", fmt="0.000", h="right")
    for r, lab, a in ((18, "Current, mean of six", 5), (19, "Trial, mean of six", 11)):
        put(ws, f"A{r}", lab, True)
        for j in range(N + 1): put(ws, f"{L(4 + j)}{r}", f"=AVERAGE({L(4 + j)}{a}:{L(4 + j)}{a + 5})", True, fmt="0.000", h="right")
    ws.conditional_formatting.add("D5:M16", FormulaRule(formula=["D5=MAX($D5:$M5)"], fill=PatternFill("solid", bgColor="F6C99A")))

    # ---- Comparison
    ws = W["Comparison"]
    setup(ws, [31] + [10.5] * 12, "Crew-by-crew comparison of the two layouts", "Crew is the unit of analysis. Difference = trial minus current, so a minus sign means less in the trial layout.", freeze="A4")
    T = "'Session measures'!"
    XR = {}                                                  # measure -> (diff column, first crew row)
    def triple(r, c, key, col, fmt):
        for k, crew in enumerate(CREWS):
            rr = r + k; d = fmt.split(";")[0]
            put(ws, f"{L(c)}{rr}", f"={T}{col}{MR[cur[crew]]}", fmt=d, h="right").border = BOX
            put(ws, f"{L(c + 1)}{rr}", f"={T}{col}{MR[tri[crew]]}", fmt=d, h="right").border = BOX
            put(ws, f"{L(c + 2)}{rr}", f"={L(c + 1)}{rr}-{L(c)}{rr}", True, fmt=f"+{d};-{d};{d}", h="right", fill=BAND).border = BOX
        XR[key] = (L(c + 2), r); D = f"{L(c + 2)}{r}:{L(c + 2)}{r + 5}"; m = r + 6; d = fmt.split(";")[0]; sg = f"+{d};-{d};{d}"
        for j in (0, 1): put(ws, f"{L(c + j)}{m}", f"=AVERAGE({L(c + j)}{r}:{L(c + j)}{r + 5})", True, fmt=d, h="right", fill=PALE)
        put(ws, f"{L(c + 2)}{m}", f"=AVERAGE({D})", True, fmt=sg, h="right", fill=PALE)
        put(ws, f"{L(c + 2)}{m + 1}", f'=COUNTIF({D},"<0")&" of 6"', h="right")
        put(ws, f"{L(c + 2)}{m + 2}", f"=MIN({D})", fmt=sg, h="right"); put(ws, f"{L(c + 2)}{m + 3}", f"=MAX({D})", fmt=sg, h="right")
        return m
    def stub(r, labels):
        for i, t in enumerate(labels): put(ws, f"A{r + i}", t, i == 0 or t.startswith("Exact two-sided"), fill=PALE if i == 0 else None)
    order = list(range(6)); crewlab = [f"Crew {c}   {cur[c]}, {tri[c]}" for c in CREWS]
    sumlab = ["Mean", "Crews lower in the trial layout", "Exact 96.9% interval, low end", "Exact 96.9% interval, high end", "Exact two-sided p"]
    # 1 primary
    put(ws, "A4", "1. Primary measure: Shift Supervisor betweenness, two-event cut-off (the reported result)", True, 12, NAVY)
    head(ws, 5, 1, ["Crew   current, trial session", "Current", "Trial", "Difference", "Scenario, current", "Scenario, trial"])
    m = triple(6, 2, "B2", "P", "0.000")
    for k, c in enumerate(CREWS):
        put(ws, f"A{6 + k}", crewlab[k]).border = BOX
        put(ws, f"E{6 + k}", R.loc[cur[c]].Scenario, h="center").border = BOX; put(ws, f"F{6 + k}", R.loc[tri[c]].Scenario, h="center").border = BOX
    stub(m, sumlab); put(ws, f"D{m + 4}", "='Exact test'!D6", True, fmt="0.000", h="right")
    put(ws, "A17", "For comparison only", it=True, color="555555")
    for i, (t, f, fm) in enumerate([("Wilcoxon signed-rank, exact p", "='Exact test'!D13", "0.000"), ("Paired t test, p", "=TDIST(ABS(D12/(STDEV(D6:D11)/SQRT(6))),5,2)", "0.000"),
                                   ("Paired t 95% interval, low end", "=D12-TINV(0.05,5)*STDEV(D6:D11)/SQRT(6)", "+0.000;-0.000"), ("Paired t 95% interval, high end", "=D12+TINV(0.05,5)*STDEV(D6:D11)/SQRT(6)", "+0.000;-0.000")]):
        put(ws, f"A{18 + i}", t, color="555555"); put(ws, f"D{18 + i}", f, fmt=fm, h="right", color="555555")
    d = {k: np.array([f(res[tri[c]]) - f(res[cur[c]]) for c in CREWS]) for k, f in
         dict(B1=lambda x: x["B"][1][0], B2=lambda x: x["B"][2][0], B3=lambda x: x["B"][3][0], status=lambda x: x["status"][0],
              density=lambda x: x["density"], central=lambda x: x["central"], bcast=lambda x: x["bcast"]).items()}
    r1 = [R.loc[cur[c]].Scenario == "R1" for c in CREWS]; s1, s2 = d["B2"][r1].mean(), d["B2"][[not x for x in r1]].mean()
    tp = stats.ttest_1samp(d["B2"], 0).pvalue
    why = [("Why this test suits six crews", True),
           ("Exact paired sign-flip test on the mean difference. Each crew is its own control, so there are six differences, not twelve sessions. If layout made no difference, "
            "each crew's difference could as easily have had the opposite sign. Six crews give 64 sign patterns; p is the share of them with a mean at least as far from zero as the one seen. "
            "All 64 are on the Exact test sheet.", False),
           ("It is calculated in full, with no large-sample approximation and no need for normal differences, which six values cannot show. It is two-sided because the notes record no direction fixed in advance.", False),
           (f"The price is coarseness: the smallest p six crews can give is 2/64 = 0.031, when all move the same way. Crew E did not, so this result is 4/64 = {ptext(sign_flip_p(d['B2']))}.", False),
           (f"The paired t test gives p = {tp:.3f}. It leans on normality at n = 6, so it is shown but not relied on.", False),
           ("The interval holds every true shift the same test would not reject. With six crews it runs from the lowest to the highest crew difference and covers 62/64 = 96.9%. "
            "Test and interval both assume differences scatter evenly about their center.", False)]
    for i, ((t, b), (a, z)) in enumerate(zip(why, [(5, 5), (6, 8), (9, 10), (11, 12), (13, 14), (15, 17)])):
        ws.merge_cells(f"H{a}:M{z}"); put(ws, f"H{a}", t, b, 11 if b else 10, NAVY if b else "000000", wrap=True, va="center" if b else "top")
    for r in range(6, 19): ws.row_dimensions[r].height = 22
    # 2 cut-off
    put(ws, "A24", "2. Cut-off check: the same measure with a tie set at one, two and three events", True, 12, NAVY)
    for c, t in ((2, "One event"), (5, "Two events (reported)"), (8, "Three events")):
        ws.merge_cells(start_row=25, end_row=25, start_column=c, end_column=c + 2); put(ws, f"{L(c)}25", t, True, 11, NAVY, PALE, h="center")
    head(ws, 26, 1, ["Crew   current, trial session"] + ["Current", "Trial", "Difference"] * 3, 18)
    for k in order: put(ws, f"A{27 + k}", crewlab[k]).border = BOX
    for c, k, col, tr in ((2, "B1", "Q", 7), (5, "B2c", "P", 6), (8, "B3", "R", 8)):
        m = triple(27, c, k, col, "0.000"); put(ws, f"{L(c + 2)}{m + 4}", f"='Exact test'!D{tr}", True, fmt="0.000", h="right")
    stub(m, sumlab)
    up1 = [c for c, x in zip(CREWS, d["B1"]) if x > 0]
    para(ws, 39, f"The direction holds at every cut-off; the strength does not. At one event the fall is half the size ({d['B1'].mean():+.3f}), crews {' and '.join(up1)} rise, and p = {sign_flip_p(d['B1']):.2f}. "
         f"At three events the fall is also about half ({d['B3'].mean():+.3f}) but all six crews fall, p = {ptext(sign_flip_p(d['B3']))}. Two events stays the reported result; the cut-off of three was not chosen in advance and should not be quoted in its place.", 1, 13, 32)
    # 3 secondary
    put(ws, "A41", "3. Secondary measures: descriptive, p values unadjusted for the number of measures", True, 12, NAVY)
    for c, t in ((2, "SS sociometric status"), (5, "Density"), (8, "Betweenness centralization"), (11, "Broadcast rate, per h")):
        ws.merge_cells(start_row=42, end_row=42, start_column=c, end_column=c + 2); put(ws, f"{L(c)}42", t, True, 11, NAVY, PALE, h="center")
    head(ws, 43, 1, ["Crew   current, trial session"] + ["Current", "Trial", "Difference"] * 4, 18)
    for k in order: put(ws, f"A{44 + k}", crewlab[k]).border = BOX
    for c, k, col, f, tr in ((2, "status", "O", "0.00", 9), (5, "density", "N", "0.000", 10), (8, "central", "S", "0.000", 11), (11, "bcast", "U", "0.00", 12)):
        m = triple(44, c, k, col, f); put(ws, f"{L(c + 2)}{m + 4}", f"='Exact test'!D{tr}", True, fmt="0.000", h="right")
    stub(m, sumlab[:4] + ["Exact two-sided p, unadjusted"])
    para(ws, 56, f"Scenario: three crews ran R1 then R2 and three the reverse, so a scenario effect cancels in the mean. The mean difference was {s1:+.3f} in the first group and {s2:+.3f} in the second.", 1, 13, 18)
    para(ws, 57, f"More traffic: trial sessions had more events, which by itself can lower betweenness. Extra check outside HF-GL-014: thinning each trial session at random to the same crew's current-layout count "
         f"leaves the mean difference at {thin_d.mean():+.3f}, against {d['B2'].mean():+.3f} as reported, so volume does not explain much of the fall.", 1, 13, 32)
    ws.row_breaks.append(Break(id=23)); ws.page_setup.fitToHeight = 0

    # ---- Exact test
    ws = W["Exact test"]
    setup(ws, [30, 10, 10, 10, 3] + [9] * 6, "Exact sign-flip test: all 64 patterns", "p = share of the 64 patterns whose mean is at least as far from zero as the observed mean. The first pattern is the observed one.", freeze="A16")
    head(ws, 5, 1, ["Measure", "Observed mean", "Patterns as extreme", "p, two-sided"]); head(ws, 5, 6, [f"Crew {c}" for c in CREWS])
    tests = [("B2", "SS betweenness, cut-off 2 (primary)"), ("B1", "SS betweenness, cut-off 1"), ("B3", "SS betweenness, cut-off 3"), ("status", "SS sociometric status"),
             ("density", "Density"), ("central", "Betweenness centralization"), ("bcast", "Broadcast rate"), ("rank", "Wilcoxon: signed ranks, primary")]
    for i, (k, t) in enumerate(tests):
        r = 6 + i; put(ws, f"A{r}", t, i == 0).border = BOX; pc = L(8 + i)
        for j in range(6):
            src = f"=SIGN({L(6 + j)}6)*(1+SUMPRODUCT(--(ABS($F$6:$K$6)<ABS({L(6 + j)}6))))" if k == "rank" else f"=Comparison!{XR[k][0]}{XR[k][1] + j}"
            put(ws, f"{L(6 + j)}{r}", src, fmt="+0;-0" if k == "rank" else "+0.0000;-0.0000;0", h="right").border = BOX
        put(ws, f"B{r}", f"=AVERAGE(F{r}:K{r})", fmt="+0.0000;-0.0000;0", h="right").border = BOX
        put(ws, f"C{r}", f"=SUMPRODUCT(--(ABS({pc}17:{pc}80)>=ABS(B{r})-0.000000001))", fmt="0", h="right").border = BOX
        put(ws, f"D{r}", f"=C{r}/64", True, fmt="0.000", h="right").border = BOX
    head(ws, 16, 1, ["Pattern: sign for crews A to F"])
    ws.column_dimensions["L"].width = 9
    for c in "MNO": ws.column_dimensions[c].width = 9
    # signs in B..G, means in H..O
    head(ws, 16, 2, [f"Crew {c}" for c in CREWS] + ["Primary", "Cut-off 1", "Cut-off 3", "Status", "Density", "Central.", "Broadcast", "Ranks"])
    for p, sg in enumerate(itertools.product([1, -1], repeat=6)):
        r = 17 + p; put(ws, f"A{r}", p + 1, h="left")
        for j, x in enumerate(sg): put(ws, f"{L(2 + j)}{r}", x, fmt="+0;-0", h="center", color=INPUT)
        for i in range(len(tests)): put(ws, f"{L(8 + i)}{r}", f"=SUMPRODUCT($B{r}:$G{r},$F${6 + i}:$K${6 + i})/6", fmt="+0.0000;-0.0000;0", h="right")
    put(ws, "A14", "Shaded patterns are those counted for the primary measure.", it=True, color="555555")
    ws.conditional_formatting.add("H17:H80", FormulaRule(formula=["ABS(H17)>=ABS($B$6)-0.000000001"], fill=PatternFill("solid", bgColor="F6C99A")))
    ws.column_dimensions["E"].width = 9

    # ---- Link changes
    ws = W["Link changes"]
    rate = {s: res[s]["M"] / R.loc[s].hours for s in S}
    rc, rt = (sum(rate[x[c]] for c in CREWS) / 6 for x in (cur, tri))
    okk = ev[ev.Why == "ok"]
    links = sorted(((a, b) for a in range(N) for b in range(N) if a != b), key=lambda p: (-round(abs(rt[p] - rc[p]), 9), p))
    group = lambda a, b: ("Among SWC, FDC, TOE, TOW" if {a, b} <= set(SWITCHING) else "SS with SWC, FDC, TOE, TOW" if "SS" in (a, b) and {a, b} & set(SWITCHING)
                          else "SS with RC" if {a, b} == {"SS", "RC"} else "SS with NTF, DOL, BA, GD" if "SS" in (a, b) else "All other links")
    setup(ws, [6, 8, 8, 10, 10, 10, 8, 8, 11, 11, 10, 10, 29, 3] + [8] * 12, "Change in hourly rate for every directed link, largest first",
          "Mean of six session rates in each layout, events per running hour. Ordered by size of change, up or down. Descriptive: no tests on single links.", freeze="D15", repeat="14:14")
    put(ws, "A4", "Links in groups", True, 12, NAVY)
    head(ws, 5, 1, ["Group (both directions)", "", "", "Current", "Trial", "Change", "Crews up", "Crews down"])
    ws.merge_cells("A5:C5")
    a0, z0 = 15, 14 + len(links)
    groups = ["SS with SWC, FDC, TOE, TOW", "SS with RC", "SS with NTF, DOL, BA, GD", "Among SWC, FDC, TOE, TOW", "All other links"]
    cols = [cur[c] for c in CREWS] + [tri[c] for c in CREWS]; first = 15                 # working columns O..Z
    put(ws, "O4", "Group rates by session", it=True, color="555555")
    head(ws, 5, first, cols, 18)
    for i, g in enumerate(groups + ["All links"]):
        r = 6 + i; tot = g == "All links"
        put(ws, f"A{r}", g, tot); ws.merge_cells(f"A{r}:C{r}")
        for j in range(12):
            cc = L(first + j); put(ws, f"{cc}{r}", f"=SUM({cc}6:{cc}10)" if tot else f"=SUMIFS({cc}{a0}:{cc}{z0},$M${a0}:$M${z0},$A{r})", fmt="0.0", h="right")
    ws.column_dimensions["A"].width = 8
    def link_tail(r, fmt, bold=False):
        put(ws, f"D{r}", f"=AVERAGE(O{r}:T{r})", bold, fmt=fmt, h="right"); put(ws, f"E{r}", f"=AVERAGE(U{r}:Z{r})", bold, fmt=fmt, h="right")
        put(ws, f"F{r}", f"=E{r}-D{r}", True, fmt=f"+{fmt};-{fmt};{fmt}", h="right")
        put(ws, f"G{r}", f"=SUMPRODUCT(--(U{r}:Z{r}-O{r}:T{r}>0.000000001))", h="center"); put(ws, f"H{r}", f"=SUMPRODUCT(--(O{r}:T{r}-U{r}:Z{r}>0.000000001))", h="center")
    for i in range(6): link_tail(6 + i, "0.0", i == 5)
    put(ws, "A13", "Every directed link", True, 12, NAVY); put(ws, "O13", "Rate in each session, crews A to F current then A to F trial", it=True, color="555555")
    head(ws, 14, 1, ["Rank", "From", "To", "Current", "Trial", "Change", "Crews up", "Crews down", "Change by phone", "Change face to face",
                     "Distance current, ft", "Distance trial, ft", "Group"], 44); head(ws, 14, first, cols)
    dist = lambda lay, a, b: round(float(np.hypot(*(np.subtract(POS[lay][a], POS[lay][b])))), 1)
    for k, (i, j) in enumerate(links):
        r = a0 + k; a, b = ROLES[i], ROLES[j]; e = okk[(okk.From == a) & (okk.To == b)]
        chan = lambda src: sum((1 if s in tri.values() else -1) * ((e.Session == s) & (e.Source == src)).sum() / R.loc[s].hours for s in S) / 6
        put(ws, f"A{r}", k + 1, h="center"); put(ws, f"B{r}", a, True); put(ws, f"C{r}", b, True); link_tail(r, "0.00")
        for c, v, f in (("I", chan("Phone"), "+0.00;-0.00;0.00"), ("J", chan("Face to face"), "+0.00;-0.00;0.00"), ("K", dist("Current", a, b), "0.0"), ("L", dist("Trial", a, b), "0.0")):
            put(ws, f"{c}{r}", float(v), fmt=f, h="right", color=INPUT)
        put(ws, f"M{r}", group(a, b)); ws[f"M{r}"].alignment = Alignment(horizontal="left", indent=1, vertical="center")
        for q, s in enumerate(cols): put(ws, f"{L(first + q)}{r}", f"={cell(s, i, j)}/{T}$I${MR[s]}", fmt="0.00", h="right", color="555555")
        for c in "ABCDEFGHIJKLM": ws[f"{c}{r}"].border = BOX
    for rng in (f"F6:F10", f"F{a0}:F{z0}"):
        t = rng.split(":")[0]
        ws.conditional_formatting.add(rng, FormulaRule(formula=[f"{t}>=1"], fill=PatternFill("solid", bgColor="CFE3EE")))
        ws.conditional_formatting.add(rng, FormulaRule(formula=[f"{t}<=-1"], fill=PatternFill("solid", bgColor="F6C99A")))
    put(ws, "J4", "Blue shading: up by 1 or more per hour", size=9, color="555555"); put(ws, "J5", "Orange shading: down by 1 or more per hour", size=9, color="555555")
    put(ws, "J6", "Distances: console centers, DWG TSOC-SIM-A-112 Rev C", size=9, color="555555")
    ws.print_area = f"A1:M{z0}"

    # ---- Screening summary
    ws = W["Screening summary"]
    setup(ws, [9, 13, 10] + [16] * 8 + [10, 11, 11, 9], "Screening summary: every record accounted for", "Formulas count the Events sheet. A record that breaks several rules is listed once, under the first that applies, left to right.", freeze="C5")
    head(ws, 4, 1, ["Session", "Source", "Records in export"] + [t for _, t in REASONS] + ["Records counted", "Extra: second addressee", "Events in network", "Check"], 62)
    r = 5
    for s in S:
        for src in ("Phone", "Face to face"):
            put(ws, f"A{r}", s).border = BOX; put(ws, f"B{r}", src).border = BOX
            base = f'{E["ses"]},$A{r},{E["src"]},$B{r}'
            fs = [f'=COUNTIFS({base},{E["part"]},1)'] + [f'=COUNTIFS({base},{E["part"]},1,{E["why"]},{L(4 + q)}$4)' for q in range(8)] + \
                 [f'=COUNTIFS({base},{E["part"]},1,{E["res"]},"Counted")', f'=COUNTIFS({base},{E["part"]},2,{E["res"]},"Counted")', f"=L{r}+M{r}", f'=IF(SUM(D{r}:L{r})=C{r},"OK","Check")']
            for q, f in enumerate(fs): put(ws, f"{L(3 + q)}{r}", f, h="center", bold=q == 11).border = BOX
            r += 1
    for lab in ("Phone", "Face to face", "All"):
        put(ws, f"A{r}", "Total", True, fill=PALE); put(ws, f"B{r}", lab, True, fill=PALE)
        for q in range(12):
            c = L(3 + q); put(ws, f"{c}{r}", f"=SUM({c}5:{c}28)" if lab == "All" else f'=SUMIF($B$5:$B$28,"{lab}",{c}$5:{c}$28)', True, h="center", fill=PALE)
        put(ws, f"O{r}", f'=IF(SUM(D{r}:L{r})=C{r},"OK","Check")', True, h="center", fill=PALE); r += 1

    # ---- Notes
    ws = W["Notes"]
    setup(ws, [24, 110], "Method notes, assumptions and role codes", landscape=False)
    both = sum(ev.Part == 2)
    nts = [("Guide", "HF-GL-014 Rev 3, with no local variations. Added to what it asks for: the cut-off check agreed on 10 March, the thinning check on the Comparison sheet, and phone/face-to-face split and console distance on Link changes."),
           ("Line numbers", "Read by layout. SWC, FDC and DOL moved from 4407, 4408, 4409 to 4421, 4422, 4423 for the trial. No call used a number missing from the register for its layout."),
           ("Two addressees", f"{both} records name two roles. Each is counted once to each role, so they add {both} events."),
           ("Broadcasts", "Calls to 4500 and face-to-face entries to ALL. All came from TSOC roles. Those outside running time are excluded, not counted in the rate."),
           ("Boundary times", "Start at exercise start or at hold end counts; start at exercise end or hold start does not. On the boundary and counted: a CT-10 call at 08:30:00, a CT-11 call at 09:30:00, a CT-12 face-to-face entry at 13:00:00."),
           ("Unknown addressee", f"{int((ev.Why == 'unk').sum())} face-to-face entries in running time, left out of the network."),
           ("Duplicates", "No record appears twice, and no two counted events between the same pair of roles start within eight seconds of each other, so nothing was removed as a duplicate."),
           ("Ties", "The cut-off is a count per session, as the guide sets it, not a rate. Running time is close in the two layouts (mean 1.47 h and 1.48 h)."),
           ("Betweenness", "Calculated by networkx and by a separate path count in the script; the two agree for all sessions and cut-offs."),
           ("Sociogram page", f"Consoles sit in their plan positions, with spacing opened up around SS so that short links show. Links under {DRAW_MIN:g} an hour are left off the drawing only; all 90 are on Link changes."),
           ("Formulas", "Black figures are formulas back to the Events sheet. Blue figures are typed in or calculated by the script. Link order is fixed by the script and does not re-sort."),
           ("Observers", "TOE, SWC, DOL and NTF changed half of the room, so the observer who logs what they start changed with the layout. The files hold no agreement figure between the two observers.")]
    r = 3; put(ws, f"A{r}", "Notes", True, 12, NAVY); r += 1
    for a, b in nts:
        put(ws, f"A{r}", a, True, va="top"); put(ws, f"B{r}", b, wrap=True, va="top"); ws.row_dimensions[r].height = 15 * (1 + len(b) // 118) + 3; r += 1
    r += 1; head(ws, r, 1, ["Code", "Role"], 18); ws[f"B{r}"].alignment = Alignment(horizontal="left", vertical="center"); r += 1
    for a, b in zip(lines.iloc[:, 0], lines.iloc[:, 1]): put(ws, f"A{r}", a, True).border = BOX; put(ws, f"B{r}", b).border = BOX; r += 1

    # ---- Answer
    ws = W["Answer"]
    setup(ws, [46, 13, 13, 13, 19, 12], "Does the trial layout take the Shift Supervisor out of the middle of the traffic?",
          "TSOC console trial, six crews, one simulator session in each layout. For the design review, Thursday 26 March 2026.", landscape=False)
    b2c, b2t = (np.mean([res[x[c]]["B"][2][0] for c in CREWS]) for x in (cur, tri))
    gs = lambda g, M: sum(M[i, j] for i, j in links if group(ROLES[i], ROLES[j]) == g)
    f = lambda g: (gs(g, rc), gs(g, rt)); sw, am, rcx = f(groups[0]), f(groups[3]), f(groups[1])
    ssall = [M[0].sum() + M[:, 0].sum() for M in (rc, rt)]
    up = [c for c, x in zip(CREWS, d["B2"]) if x > 0]; nkey = sum("SS" in res[s]["key"] for s in tri.values())
    assert len(up) == 1 and nkey == 6 and all(res[s]["B"][2].argmax() == 0 for s in S)
    tb = [res[s]["B"][2][0] for s in tri.values()]; nxt = max(res[s]["B"][2][1:].max() for s in tri.values())
    para(ws, 4, "Only partly. The evidence points to less traffic routed through the Shift Supervisor, but the Supervisor is still the center of the network in every trial session.", 1, 6, 36, 13, True, PALE, NAVY)
    body = [f"The share of shortest paths between other roles that run through the Shift Supervisor (betweenness, the primary measure) averaged {b2t:.2f} in the trial layout against {b2c:.2f} in the current one. "
            f"It fell in five crews and rose slightly in crew {up[0]}.",
            f"With six crews this is suggestive, not proven. The exact test gives p = {ptext(sign_flip_p(d['B2']))}, just short of the usual 0.05, and the interval runs from a fall of {-d['B2'].min():.2f} to a rise of {d['B2'].max():.2f}.",
            f"The Supervisor had the highest betweenness in all six trial sessions ({min(tb):.2f} to {max(tb):.2f}; no other role passed {nxt:.2f}) and was a key role in all six. Supervisor traffic fell only {100 * (1 - ssall[1] / ssall[0]):.0f}%.",
            f"What moved is switching traffic. In every crew, the Switching Coordinator, Field Dispatch and the two Transmission Operators dealt more directly with each other ({am[0]:.0f} to {am[1]:.0f} exchanges an hour) and less to the Supervisor ({sw[0]:.0f} to {sw[1]:.0f}). "
            f"Part of that was offset by the Reliability Coordinator, now at the next console, whose traffic with the Supervisor rose from {rcx[0]:.0f} to {rcx[1]:.0f} an hour."]
    for i, t in enumerate(body): para(ws, 5 + i, t, 1, 6, (34, 34, 34, 62)[i], 11)
    put(ws, "A10", "The numbers", True, 12, NAVY)
    head(ws, 11, 1, ["Mean of six sessions in each layout", "Current", "Trial", "Difference", "Exact 96.9% interval", "Exact p"])
    CM = "Comparison!"
    iv = lambda c, r, f: f'=TEXT({CM}{c}{r},"{f}")&" to "&TEXT({CM}{c}{r + 1},"{f}")'
    rows = [("SS betweenness (primary)", "B12", "C12", "D12", iv("D", 14, "+0.000;-0.000"), "D16", "0.000"), ("   same, one-event cut-off", "B33", "C33", "D33", iv("D", 35, "+0.000;-0.000"), "D37", "0.000"),
            ("   same, three-event cut-off", "H33", "I33", "J33", iv("J", 35, "+0.000;-0.000"), "J37", "0.000"),
            ("SS sociometric status", "B50", "C50", "D50", iv("D", 52, "+0.00;-0.00"), "D54", "0.00"), ("Density", "E50", "F50", "G50", iv("G", 52, "+0.000;-0.000"), "G54", "0.000"),
            ("Betweenness centralization", "H50", "I50", "J50", iv("J", 52, "+0.000;-0.000"), "J54", "0.000"), ("Broadcasts per hour", "K50", "L50", "M50", iv("M", 52, "+0.0;-0.0"), "M54", "0.0")]
    for i, (t, a, b, c, v, p, fm) in enumerate(rows):
        r = 12 + i; bo = i == 0; fl = PALE if bo else None
        put(ws, f"A{r}", t, bo, fill=fl).border = BOX
        for col, x, ff in (("B", a, fm), ("C", b, fm), ("D", c, f"+{fm};-{fm};{fm}")): put(ws, f"{col}{r}", f"={CM}{x}", bo, fmt=ff, h="center", fill=fl).border = BOX
        put(ws, f"E{r}", v, bo, h="center", fill=fl).border = BOX; put(ws, f"F{r}", f"={CM}{p}", bo, fmt="0.000", h="center", fill=fl).border = BOX
    LC = "'Link changes'!"
    head(ws, 20, 1, ["Exchanges per hour, both directions", "Current", "Trial", "Difference", "Crews up, crews down", ""]); ws.merge_cells("E20:F20")
    for i, (t, q) in enumerate((("SS with SWC, FDC, TOE, TOW", 6), ("SS with RC", 7), ("SS with NTF, DOL, BA, GD", 8), ("Among SWC, FDC, TOE, TOW", 9), ("All links", 11))):
        r = 21 + i; put(ws, f"A{r}", t).border = BOX
        for col, x, ff in (("B", "D", "0.0"), ("C", "E", "0.0"), ("D", "F", "+0.0;-0.0")): put(ws, f"{col}{r}", f"={LC}{x}{q}", fmt=ff, h="center").border = BOX
        put(ws, f"E{r}", f'={LC}G{q}&" up, "&{LC}H{q}&" down"', h="center").border = BOX; ws[f"F{r}"].border = BOX; ws.merge_cells(f"E{r}:F{r}")
    para(ws, 26, f"Interval: the range of true differences the exact test would not reject. p values other than the primary are descriptive and unadjusted. The network holds {int((ev.Why == 'ok').sum()):,} events; {int((ev.Why == 'unk').sum())} entries with an unknown addressee were left out. SS = Shift Supervisor; other codes are on the Notes sheet.", 1, 6, 38, 9, color="555555")
    put(ws, "A28", "What limits this", True, 12, NAVY)
    lim = ["Every crew used the trial layout second, about three months after the first session. Practice or any other change over that time cannot be separated from the layout without some crews taking them in the reverse order.",
           f"Six crews, and one went the other way. No p below 0.031 is possible with six.",
           f"The size depends on the cut-off for a tie. At one event the fall is {-d['B1'].mean():.2f}, two crews rise and p = {sign_flip_p(d['B1']):.2f}; at three it is {-d['B3'].mean():.2f} and all six fall.",
           "Face-to-face traffic was coded by two observers who could see which layout was in use. For TOE, SWC, DOL and NTF the observer changed when the consoles moved.",
           "Who talks to whom is not workload, speed or error. These data do not show whether crews restored the system better or whether the Supervisor's awareness changed.",
           "Two storm scenarios in the simulator. Routine operation and other events were not tested."]
    for i, t in enumerate(lim):
        para(ws, 29 + i, "•  " + t, 1, 6, 29 if len(t) > 118 else 15.5, 10)
    ws.page_setup.fitToHeight = 1; ws.print_area = "A1:F34"
    wb.save(path)
    return d, rc, rt


def recalc_and_verify(path, reg, res, d):
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if not exe: print("LibreOffice not found: open and save the workbook in Excel to store values."); return
    with tempfile.TemporaryDirectory() as t:
        subprocess.run([exe, "--headless", f"-env:UserInstallation=file://{t}/p", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", t, str(path)], check=True, capture_output=True)
        shutil.copyfile(Path(t) / path.name, path)
    wb = load_workbook(path, data_only=True); close = lambda a, b: abs(a - b) < 1e-9
    for ws in wb:
        for row in ws.iter_rows():
            for c in row: assert not (isinstance(c.value, str) and c.value.startswith(("#", "Err:"))), (ws.title, c.coordinate, c.value)
    sm, ss = wb["Session measures"], wb["Sociometric status"]
    for i, s in enumerate(reg.itertuples()):
        x, r = res[s.Session], 5 + i
        assert close(sm[f"I{r}"].value, s.hours) and sm[f"J{r}"].value == x["M"].sum() == sm[f"K{r}"].value + sm[f"L{r}"].value
        assert close(sm[f"N{r}"].value, x["density"]) and close(sm[f"S{r}"].value, x["central"]) and close(sm[f"U{r}"].value, x["bcast"])
        assert all(close(ss.cell(r, 4 + j).value, x["status"][j]) for j in range(N)) and (ss[f"R{r}"].value or "").split() == x["key"]
    for i, k in enumerate(["B2", "B1", "B3", "status", "density", "central", "bcast"]):
        assert close(wb["Exact test"][f"D{6 + i}"].value, sign_flip_p(d[k])) and close(wb["Exact test"][f"B{6 + i}"].value, d[k].mean())
    assert close(wb["Exact test"]["D13"].value, stats.wilcoxon(d["B2"]).pvalue) and close(wb["Comparison"]["D19"].value, stats.ttest_1samp(d["B2"], 0).pvalue)
    assert all(wb["Screening summary"][f"O{r}"].value == "OK" for r in range(5, 32))
    ch = [abs(wb["Link changes"][f"F{r}"].value) for r in range(15, 105)]; assert all(a >= b - 1e-9 for a, b in zip(ch, ch[1:]))
    print("Workbook formulas agree with the script.")


# ------------------------------------------------------------------ sociograms
def sociograms(path, rc, rt, res, reg, fell, pval):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.font_manager as fm
    from matplotlib.patches import Circle, Polygon
    plt.rcParams.update({"font.family": [f for f in ("Liberation Sans", "Arial", "DejaVu Sans") if f in {x.name for x in fm.fontManager.ttflist}][:1], "pdf.fonttype": 42})
    ORANGE, BLUE, GREY, INK = "#D1570A", "#14558F", "#9AA3A9", "#1B2730"
    LW, RAD = 0.030, 0.25            # inches per event/h (line width); node radius = RAD * sqrt(status)
    XS, dy = [0, 1.42, 2.8, 4.25, 5.4], 2.5      # columns opened up around SS so its short links show
    fig = plt.figure(figsize=(13.333, 7.5)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 13.333); ax.set_ylim(0, 7.5); ax.axis("off")
    txt = lambda x, y, s, size, c=INK, w="normal", **k: ax.text(x, y, s, fontsize=size, color=c, fontweight=w, **({"ha": "center", "va": "center"} | k))
    txt(0.35, 7.1, "Trial layout: more switching traffic bypasses the Shift Supervisor (SS),", 27, w="bold", ha="left")
    txt(0.35, 6.67, "but SS is still the center of the network", 27, w="bold", ha="left")
    ax.plot([6.667] * 2, [1.15, 6.3], color="#C9D0D4", lw=1.5)

    def arrow(p, q, rp, rq, w, color, bend, z, off=0.0):
        """Constant-width curved arrow from circle p to circle q, bulging to its own left by bend inches
        and shifted to its left by off inches."""
        p, q = np.array(p), np.array(q); u = (q - p) / np.hypot(*(q - p)); nrm = np.array([-u[1], u[0]])
        ctrl = (p + q) / 2 + nrm * bend * 2
        t = np.linspace(0, 1, 600)[:, None]; B = (1 - t) ** 2 * p + 2 * t * (1 - t) * ctrl + t ** 2 * q + nrm * off
        keep = (np.hypot(*(B - p).T) > rp + 0.03) & (np.hypot(*(B - q).T) > rq + 0.04); B = B[keep]
        hl, hw = 0.13 + w * 0.6, 0.06 + w * 0.68
        arc = np.hypot(*(B[-1] - B).T); body = B[arc > hl * 0.95]; base = body[-1]; v = (B[-1] - base) / np.hypot(*(B[-1] - base)); m = np.array([-v[1], v[0]])
        g = np.gradient(body, axis=0); g /= np.hypot(*g.T)[:, None]; n = np.c_[-g[:, 1], g[:, 0]] * w / 2
        poly = np.vstack([body + n, [base + m * hw, B[-1], base - m * hw], (body - n)[::-1]])
        ax.add_patch(Polygon(poly, closed=True, fc=color, ec="white", lw=0.9, zorder=z, joinstyle="miter"))

    for lay, M, x0 in (("Current", rc, 0.75), ("Trial", rt, 7.42)):
        st = (M.sum(0) + M.sum(1)) / (N - 1); rad = {r: RAD * np.sqrt(s) for r, s in zip(ROLES, st)}
        P = {r: (x0 + XS[round(x / 11)], 2.4 + y / 15 * dy) for r, (x, y) in POS[lay].items()}
        ses = reg[reg.Layout == lay].Session; b = np.mean([res[s]["B"][2][0] for s in ses])
        txt(x0 - 0.4, 6.13, f"{lay} layout", 24, w="bold", ha="left")
        txt(x0 + XS[4] + 0.35, 6.13, f"SS betweenness {b:.2f}", 24, ORANGE, "bold", ha="right")
        for i, a in enumerate(ROLES):
            for j, c in enumerate(ROLES):
                if i == j or M[i, j] < DRAW_MIN: continue
                color, z = (ORANGE, 4) if "SS" in (a, c) else (BLUE, 3) if {a, c} <= set(SWITCHING) else (GREY, 2)
                p, q = P[a], P[c]; bend = 0.04; off = 0.02 + 0.65 * LW * (M[i, j] + M[j, i]) / 2 if M[j, i] >= DRAW_MIN else 0
                if p[1] == q[1]:
                    gap = abs(POS[lay][a][0] - POS[lay][c][0])
                    if gap > 11:                      # same row, not neighbors: pass around the console between
                        outside = 1 if p[1] > 3 else -1; left = 1 if q[0] > p[0] else -1
                        back = M[j, i] >= DRAW_MIN
                        bend = outside * left * (0.62 if left == outside or not back else 0.84)
                        off = 0 if left == outside or not back else outside * left * 0.13
                arrow(p, q, rad[a], rad[c], M[i, j] * LW, color, bend, z, off)
        for r, p in P.items():
            main = r == "SS"
            ax.add_patch(Circle(p, rad[r], fc=ORANGE if main else BLUE if r in SWITCHING else "#66727A", ec="white", lw=1.5, zorder=6))
            txt(p[0], p[1] - 0.01, r, 32 if main else min(21, 31 * np.sqrt(rad[r]) * 1.02, 2 * rad[r] * 72 * 0.46), "white", "bold", zorder=8)

    # legend, one scale for both drawings
    ax.add_patch(plt.Rectangle((0, 0), 13.333, 1.12, fc="#EEF2F4", ec="none", zorder=0))
    y1, y2 = 0.80, 0.33
    for x, c, s in ((0.35, ORANGE, "To or from SS"), (3.05, BLUE, "Among SWC, FDC, TOE, TOW"), (7.35, GREY, "Other")):
        arrow((x, y1), (x + 0.62, y1), 0, 0, 0.11, c, 0, 3); txt(x + 0.72, y1, s, 18, ha="left")
    arrow((9.05, y1), (9.67, y1), 0, 0, 2 * LW, INK, 0, 3); txt(9.77, y1, "2 an hour", 18, ha="left")
    arrow((11.15, y1), (11.77, y1), 0, 0, 6 * LW, INK, 0, 3); txt(11.87, y1, "6 an hour", 18, ha="left")
    txt(0.35, y2, f"Links under {DRAW_MIN:g} an hour not drawn. Circle area: sociometric status. SS betweenness fell in {fell} of six crews (p = {ptext(pval)}).", 17, ha="left")
    fig.savefig(path, metadata={"Title": "TSOC console trial: sociograms, current and trial layouts", "Creator": None, "Producer": None}); plt.close(fig)


def main():
    src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    reg, lines, maps, voice, log = read_inputs(src)
    ev = screen(reg, maps, voice, log); assert (ev.Part == 1).sum() == len(voice) + len(log)
    res = analyse(reg, ev); td = thinning_check(reg, ev, res)
    ok = ev[ev.Why == "ok"].assign(pair=lambda x: ["-".join(sorted(p)) for p in zip(x.From, x.To)])
    assert (ok.groupby(["Session", "pair"]).t.diff().dropna().dt.total_seconds() > 8).all()       # no exchange logged twice
    d, rc, rt = build_workbook(out / XLSX, reg, ev, res, lines, td)
    recalc_and_verify(out / XLSX, reg, res, d)
    sociograms(out / PDF, rc, rt, res, reg, "five" if (d["B2"] < 0).sum() == 5 else (d["B2"] < 0).sum(), sign_flip_p(d["B2"]))
    print(f"Events in network: {(ev.Why == 'ok').sum()}. SS betweenness difference {d['B2'].mean():+.3f}, exact p {sign_flip_p(d['B2']):.4f}. Thinned {td.mean():+.3f}.")


if __name__ == "__main__":
    main()
