# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## tsoc\_network\_analysis.py

[Open the file](output/tsoc_network_analysis.py) · Python code, 53 KB

```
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

… (the rest is in the original file)
```

## TSOC\_network\_analysis.xlsx

[Open the file](output/TSOC_network_analysis.xlsx) · Excel workbook, 315 KB

**Sheet: Answer**

| Does the trial layout take the Shift Supervisor out of the middle of the traffic? |   |   |   |   |   |
|---|---|---|---|---|---|
| TSOC console trial, six crews, one simulator session in each layout. For the design review, Thursday 26 March 2026. |   |   |   |   |   |
| Only partly. The evidence points to less traffic routed through the Shift Supervisor, but the Supervisor is still the center of the network in every trial session. |   |   |   |   |   |
| The share of shortest paths between other roles that run through the Shift Supervisor (betweenness, the primary measure) averaged 0.46 in the trial layout against 0.65 in the current one. It fell in five crews and rose slightly in crew E. |   |   |   |   |   |
| With six crews this is suggestive, not proven. The exact test gives p = 0.063, just short of the usual 0.05, and the interval runs from a fall of 0.31 to a rise of 0.03. |   |   |   |   |   |
| The Supervisor had the highest betweenness in all six trial sessions (0.38 to 0.56; no other role passed 0.25) and was a key role in all six. Supervisor traffic fell only 10%. |   |   |   |   |   |
| What moved is switching traffic. In every crew, the Switching Coordinator, Field Dispatch and the two Transmission Operators dealt more directly with each other (19 to 41 exchanges an hour) and less to the Supervisor (35 to 22). Part of that was offset by the Reliability Coordinator, now at the … |   |   |   |   |   |
| The numbers |   |   |   |   |   |
| Mean of six sessions in each layout | Current | Trial | Difference | Exact 96.9% interval | Exact p |
| SS betweenness (primary) | 0.6541 | 0.4588 | -0.1953 | -0.310 to +0.028 | 0.0625 |
| same, one-event cut-off | 0.3737 | 0.2743 | -0.0994 | -0.292 to +0.182 | 0.25 |
| same, three-event cut-off | 0.5949 | 0.5041 | -0.0909 | -0.153 to -0.019 | 0.0312 |
| SS sociometric status | 6.9862 | 6.3136 | -0.6726 | -1.62 to +0.45 | 0.0938 |
| Density | 0.363 | 0.3963 | 0.0333 | -0.022 to +0.078 | 0.125 |
| Betweenness centralization | 0.6295 | 0.4125 | -0.217 | -0.359 to +0.049 | 0.0625 |
| Broadcasts per hour | 4.0808 | 3.1619 | -0.9189 | -6.8 to +2.0 | 0.5938 |
| Exchanges per hour, both directions | Current | Trial | Difference | Crews up, crews down |   |
| SS with SWC, FDC, TOE, TOW | 35.4128 | 22.174 | -13.2389 | 0 up, 6 down |   |
| SS with RC | 7.6448 | 12.7796 | 5.1347 | 5 up, 1 down |   |
| SS with NTF, DOL, BA, GD | 19.8184 | 21.8687 | 2.0503 | 5 up, 1 down |   |
| Among SWC, FDC, TOE, TOW | 19.2766 | 40.768 | 21.4913 | 6 up, 0 down |   |
| All links | 114.125 | 135.528 | 21.4029 | 6 up, 0 down |   |
| Interval: the range of true differences the exact test would not reject. p values other than the primary are descriptive and unadjusted. The network holds 2,212 events; 15 entries with an unknown addressee were left out. SS = Shift Supervisor; other codes are on the Notes sheet. |   |   |   |   |   |
| What limits this |   |   |   |   |   |
| •  Every crew used the trial layout second, about three months after the first session. Practice or any other change over that time cannot be separated from the layout without some crews taking them in the reverse order. |   |   |   |   |   |
| •  Six crews, and one went the other way. No p below 0.031 is possible with six. |   |   |   |   |   |
| •  The size depends on the cut-off for a tie. At one event the fall is 0.10, two crews rise and p = 0.25; at three it is 0.09 and all six fall. |   |   |   |   |   |
| •  Face-to-face traffic was coded by two observers who could see which layout was in use. For TOE, SWC, DOL and NTF the observer changed when the consoles moved. |   |   |   |   |   |
| •  Who talks to whom is not workload, speed or error. These data do not show whether crews restored the system better or whether the Supervisor's awareness changed. |   |   |   |   |   |
| •  Two storm scenarios in the simulator. Routine operation and other events were not tested. |   |   |   |   |   |

**Sheet: Comparison**

| Crew-by-crew comparison of the two layouts |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Crew is the unit of analysis. Difference = trial minus current, so a minus sign means less in the trial layout. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Primary measure: Shift Supervisor betweenness, two-event cut-off (the reported result) |   |   |   |   |   |   |   |   |   |   |   |   |
| Crew   current, trial session | Current | Trial | Difference | Scenario, current | Scenario, trial |   | Why this test suits six crews |   |   |   |   |   |
| Crew A   CT-01, CT-08 | 0.656 | 0.3752 | -0.2808 | R1 | R2 |   | Exact paired sign-flip test on the mean difference. Each crew is its own control, so there are six differences, not twelve sessions. If layout made no difference, each crew's difference could as easily have had the opposite sign. Six crews give 64 sign patterns; p is the share of them with a mean … |   |   |   |   |   |
| Crew B   CT-02, CT-07 | 0.7338 | 0.4641 | -0.2697 | R2 | R1 |   |   |   |   |   |   |   |
| Crew C   CT-03, CT-10 | 0.5671 | 0.397 | -0.1701 | R1 | R2 |   |   |   |   |   |   |   |
| Crew D   CT-04, CT-09 | 0.7292 | 0.419 | -0.3102 | R2 | R1 |   | It is calculated in full, with no large-sample approximation and no need for normal differences, which six values cannot show. It is two-sided because the notes record no direction fixed in advance. |   |   |   |   |   |
| Crew E   CT-05, CT-12 | 0.5301 | 0.5579 | 0.0278 | R1 | R2 |   |   |   |   |   |   |   |
| Crew F   CT-06, CT-11 | 0.7083 | 0.5394 | -0.169 | R2 | R1 |   | The price is coarseness: the smallest p six crews can give is 2/64 = 0.031, when all move the same way. Crew E did not, so this result is 4/64 = 0.063. |   |   |   |   |   |
| Mean | 0.6541 | 0.4588 | -0.1953 |   |   |   |   |   |   |   |   |   |
| Crews lower in the trial layout |   |   | 5 of 6 |   |   |   | The paired t test gives p = 0.012. It leans on normality at n = 6, so it is shown but not relied on. |   |   |   |   |   |
| Exact 96.9% interval, low end |   |   | -0.3102 |   |   |   |   |   |   |   |   |   |
| Exact 96.9% interval, high end |   |   | 0.0278 |   |   |   | The interval holds every true shift the same test would not reject. With six crews it runs from the lowest to the highest crew difference and covers 62/64 = 96.9%. Test and interval both assume differences scatter evenly about their center. |   |   |   |   |   |
| Exact two-sided p |   |   | 0.0625 |   |   |   |   |   |   |   |   |   |
| For comparison only |   |   |   |   |   |   |   |   |   |   |   |   |
| Wilcoxon signed-rank, exact p |   |   | 0.0625 |   |   |   |   |   |   |   |   |   |
| Paired t test, p |   |   | 0.012 |   |   |   |   |   |   |   |   |   |
| Paired t 95% interval, low end |   |   | -0.3257 |   |   |   |   |   |   |   |   |   |
| Paired t 95% interval, high end |   |   | -0.065 |   |   |   |   |   |   |   |   |   |
| 2. Cut-off check: the same measure with a tie set at one, two and three events |   |   |   |   |   |   |   |   |   |   |   |   |
|   | One event |   |   | Two events (reported) |   |   | Three events |   |   |   |   |   |
| Crew   current, trial session | Current | Trial | Difference | Current | Trial | Difference | Current | Trial | Difference |   |   |   |
| Crew A   CT-01, CT-08 | 0.441 | 0.1488 | -0.2921 | 0.656 | 0.3752 | -0.2808 | 0.5139 | 0.3611 | -0.1528 |   |   |   |
| Crew B   CT-02, CT-07 | 0.4225 | 0.1526 | -0.2699 | 0.7338 | 0.4641 | -0.2697 | 0.6458 | 0.5648 | -0.081 |   |   |   |
| Crew C   CT-03, CT-10 | 0.3889 | 0.2148 | -0.1741 | 0.5671 | 0.397 | -0.1701 | 0.5903 | 0.4884 | -0.1019 |   |   |   |
| Crew D   CT-04, CT-09 | 0.2627 | 0.4444 | 0.1817 | 0.7292 | 0.419 | -0.3102 | 0.5556 | 0.4653 | -0.0903 |   |   |   |
| Crew E   CT-05, CT-12 | 0.2759 | 0.3588 | 0.0829 | 0.5301 | 0.5579 | 0.0278 | 0.4653 | 0.4468 | -0.0185 |   |   |   |
| Crew F   CT-06, CT-11 | 0.4514 | 0.3264 | -0.125 | 0.7083 | 0.5394 | -0.169 | 0.7986 | 0.6979 | -0.1007 |   |   |   |
| Mean | 0.3737 | 0.2743 | -0.0994 | 0.6541 | 0.4588 | -0.1953 | 0.5949 | 0.5041 | -0.0909 |   |   |   |
| Crews lower in the trial layout |   |   | 4 of 6 |   |   | 5 of 6 |   |   | 6 of 6 |   |   |   |
| Exact 96.9% interval, low end |   |   | -0.2921 |   |   | -0.3102 |   |   | -0.1528 |   |   |   |
| Exact 96.9% interval, high end |   |   | 0.1817 |   |   | 0.0278 |   |   | -0.0185 |   |   |   |
| Exact two-sided p |   |   | 0.25 |   |   | 0.0625 |   |   | 0.0312 |   |   |   |
| The direction holds at every cut-off; the strength does not. At one event the fall is half the size (-0.099), crews D and E rise, and p = 0.25. At three events the fall is also about half (-0.091) but all six crews fall, p = 0.031. Two events stays the reported result; the cut-off of three was not … |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Secondary measures: descriptive, p values unadjusted for the number of measures |   |   |   |   |   |   |   |   |   |   |   |   |
|   | SS sociometric status |   |   | Density |   |   | Betweenness centralization |   |   | Broadcast rate, per h |   |   |
| Crew   current, trial session | Current | Trial | Difference | Current | Trial | Difference | Current | Trial | Difference | Current | Trial | Difference |
| Crew A   CT-01, CT-08 | 6.8217 | 5.3933 | -1.4284 | 0.3444 | 0.3667 | 0.0222 | 0.624 | 0.2996 | -0.3243 | 3.4884 | 4.0449 | 0.5566 |
| Crew B   CT-02, CT-07 | 7.3485 | 6.7399 | -0.6086 | 0.3556 | 0.4 | 0.0444 | 0.7258 | 0.4154 | -0.3104 | 5.4545 | 2.6374 | -2.8172 |
| Crew C   CT-03, CT-10 | 8.2105 | 6.59 | -1.6205 | 0.4 | 0.4556 | 0.0556 | 0.5422 | 0.3593 | -0.1829 | 3.1579 | 2.7586 | -0.3993 |
| Crew D   CT-04, CT-09 | 6.3566 | 5.6061 | -0.7505 | 0.3222 | 0.3444 | 0.0222 | 0.6991 | 0.3405 | -0.3585 | 3.4884 | 5.4545 | 1.9662 |
| Crew E   CT-05, CT-12 | 6.5909 | 7.037 | 0.4461 | 0.4111 | 0.3889 | -0.0222 | 0.4995 | 0.5489 | 0.0494 | 7.5 | 0.6667 | -6.8333 |
| Crew F   CT-06, CT-11 | 6.5891 | 6.5152 | -0.074 | 0.3444 | 0.4222 | 0.0778 | 0.6867 | 0.5113 | -0.1754 | 1.3953 | 3.4091 | 2.0137 |
| Mean | 6.9862 | 6.3136 | -0.6726 | 0.363 | 0.3963 | 0.0333 | 0.6295 | 0.4125 | -0.217 | 4.0808 | 3.1619 | -0.9189 |
| Crews lower in the trial layout |   |   | 5 of 6 |   |   | 1 of 6 |   |   | 5 of 6 |   |   | 3 of 6 |
| Exact 96.9% interval, low end |   |   | -1.6205 |   |   | -0.0222 |   |   | -0.3585 |   |   | -6.8333 |
| Exact 96.9% interval, high end |   |   | 0.4461 |   |   | 0.0778 |   |   | 0.0494 |   |   | 2.0137 |
| Exact two-sided p, unadjusted |   |   | 0.0938 |   |   | 0.125 |   |   | 0.0625 |   |   | 0.5938 |
| Scenario: three crews ran R1 then R2 and three the reverse, so a scenario effect cancels in the mean. The mean difference was -0.141 in the first group and -0.250 in the second. |   |   |   |   |   |   |   |   |   |   |   |   |
| More traffic: trial sessions had more events, which by itself can lower betweenness. Extra check outside HF-GL-014: thinning each trial session at random to the same crew's current-layout count leaves the mean difference at -0.175, against -0.195 as reported, so volume does not explain much of the … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Link changes**

| Change in hourly rate for every directed link, largest first |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mean of six session rates in each layout, events per running hour. Ordered by size of change, up or down. Descriptive: no tests on single links. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Links in groups |   |   |   |   |   |   |   |   | Blue shading: up by 1 or more per hour |   |   |   | Group rates by session |   |   |
| Group (both directions) |   |   | Current | Trial | Change | Crews up | Crews down |   | Orange shading: down by 1 or more per hour |   |   |   | CT-01 | CT-02 | CT-03 |
| SS with SWC, FDC, TOE, TOW |   |   | 35.4128 | 22.174 | -13.2389 | 0 | 6 |   | Distances: console centers, DWG TSOC-SIM-A-112 Rev C |   |   |   | 36.2791 | 37.5 | 40.4211 |
| SS with RC |   |   | 7.6448 | 12.7796 | 5.1347 | 5 | 1 |   |   |   |   |   | 8.3721 | 9.5455 | 12 |
| SS with NTF, DOL, BA, GD |   |   | 19.8184 | 21.8687 | 2.0503 | 5 | 1 |   |   |   |   |   | 16.7442 | 19.0909 | 21.4737 |
| Among SWC, FDC, TOE, TOW |   |   | 19.2766 | 40.768 | 21.4913 | 6 | 0 |   |   |   |   |   | 12.5581 | 18.4091 | 17.6842 |
| All other links |   |   | 31.9725 | 37.9379 | 5.9654 | 4 | 2 |   |   |   |   |   | 30 | 36.8182 | 32.2105 |
| All links |   |   | 114.125 | 135.528 | 21.4029 | 6 | 0 |   |   |   |   |   | 103.954 | 121.364 | 123.79 |
| Every directed link |   |   |   |   |   |   |   |   |   |   |   |   | Rate in each session, crews A to F current then A to F trial |   |   |
| Rank | From | To | Current | Trial | Change | Crews up | Crews down | Change by phone | Change face to face | Distance current, ft | Distance trial, ft | Group | CT-01 | CT-02 | CT-03 |
| 1 | SWC | TOE | 1.0055 | 4.9675 | 3.962 | 5 | 1 | -0.6633 | 4.6252 | 36.2 | 11 | Among SWC, FDC, TOE, TOW | 0 | 1.3636 | 1.8947 |
| 2 | SWC | FDC | 1.2659 | 5.1862 | 3.9204 | 6 | 0 | -0.1408 | 4.0612 | 44 | 15 | Among SWC, FDC, TOE, TOW | 2.093 | 1.3636 | 0 |
| 3 | SS | TOE | 5.5695 | 2.2541 | -3.3154 | 0 | 6 | -1.1441 | -2.1713 | 18.6 | 15 | SS with SWC, FDC, TOE, TOW | 9.7674 | 4.0909 | 5.6842 |
| 4 | FDC | SWC | 0.884 | 3.834 | 2.95 | 6 | 0 | 0.0152 | 2.9348 | 44 | 15 | Among SWC, FDC, TOE, TOW | 0 | 1.3636 | 1.8947 |
| 5 | TOE | SWC | 2.1163 | 5.0562 | 2.9398 | 6 | 0 | -2.0027 | 4.9425 | 36.2 | 11 | Among SWC, FDC, TOE, TOW | 0 | 2.7273 | 4.4211 |
| 6 | RC | SS | 3.8116 | 6.391 | 2.5794 | 6 | 0 | -0.5806 | 3.16 | 15 | 11 | SS with RC | 3.4884 | 6.1364 | 6.3158 |
| 7 | SS | RC | 3.8332 | 6.3885 | 2.5553 | 3 | 3 | -0.8875 | 3.4428 | 15 | 11 | SS with RC | 4.8837 | 3.4091 | 5.6842 |
| 8 | SS | SWC | 6.1491 | 3.6103 | -2.5388 | 1 | 5 | -2.6298 | 0.0911 | 22 | 18.6 | SS with SWC, FDC, TOE, TOW | 7.6744 | 8.8636 | 4.4211 |
| 9 | SWC | TOW | 1.7257 | 3.9285 | 2.2028 | 5 | 1 | -1.3885 | 3.5913 | 46.5 | 11 | Among SWC, FDC, TOE, TOW | 0.6977 | 1.3636 | 0 |
| 10 | SWC | SS | 3.72 | 1.6794 | -2.0406 | 0 | 6 | -2.4844 | 0.4438 | 22 | 18.6 | SS with SWC, FDC, TOE, TOW | 4.186 | 2.0455 | 5.0526 |
| 11 | SS | NTF | 2.8638 | 4.8361 | 1.9723 | 4 | 2 | 3.5907 | -1.6184 | 11 | 22 | SS with NTF, DOL, BA, GD | 3.4884 | 2.0455 | 1.2632 |
| 12 | TOW | SS | 5.6981 | 3.8361 | -1.8619 | 1 | 5 | -1.6255 | -0.2365 | 26.6 | 26.6 | SS with SWC, FDC, TOE, TOW | 2.7907 | 9.5455 | 3.1579 |
| 13 | TOW | SWC | 2.0468 | 3.8285 | 1.7817 | 5 | 1 | -1.8232 | 3.605 | 46.5 | 11 | Among SWC, FDC, TOE, TOW | 2.7907 | 0.6818 | 1.8947 |
| 14 | BA | GD | 4.1856 | 5.9606 | 1.775 | 4 | 2 | 0.3294 | 1.4456 | 11 | 11 | All other links | 2.7907 | 7.5 | 4.4211 |
| 15 | DOL | SS | 2.5621 | 4.2835 | 1.7214 | 5 | 1 | 3.1556 | -1.4342 | 11 | 22 | SS with NTF, DOL, BA, GD | 1.3953 | 2.0455 | 5.6842 |
| 16 | DOL | FDC | 0.8919 | 2.3575 | 1.4656 | 5 | 1 | -0.8919 | 2.3575 | 33 | 11 | All other links | 1.3953 | 0 | 1.8947 |
| 17 | TOE | TOW | 3.8755 | 5.1759 | 1.3004 | 5 | 1 | 3.4838 | -2.1835 | 11 | 22 | Among SWC, FDC, TOE, TOW | 3.4884 | 3.4091 | 1.8947 |
| 18 | FDC | SS | 2.7087 | 1.4585 | -1.2503 | 1 | 5 | -1.7057 | 0.4554 | 22 | 11 | SS with SWC, FDC, TOE, TOW | 2.093 | 1.3636 | 3.7895 |
| 19 | FDC | TOE | 0.1136 | 1.3587 | 1.245 | 4 | 1 | 0.5682 | 0.6768 | 18.6 | 18.6 | Among SWC, FDC, TOE, TOW | 0 | 0.6818 | 0 |
| 20 | FDC | TOW | 0.2273 | 1.3437 | 1.1164 | 5 | 0 | 0.5507 | 0.5657 | 15 | 18.6 | Among SWC, FDC, TOE, TOW | 0 | 0.6818 | 0 |
| 21 | SS | TOW | 4.0354 | 2.9422 | -1.0932 | 2 | 4 | -0.9782 | -0.115 | 26.6 | 26.6 | SS with SWC, FDC, TOE, TOW | 3.4884 | 2.0455 | 7.5789 |
| 22 | GD | BA | 5.7672 | 4.7405 | -1.0267 | 3 | 3 | -0.2009 | -0.8258 | 11 | 11 | All other links | 5.5814 | 12.2727 | 6.3158 |
| 23 | SS | BA | 3.9336 | 2.9399 | -0.9938 | 1 | 5 | -0.2243 | -0.7695 | 18.6 | 18.6 | SS with NTF, DOL, BA, GD | 2.7907 | 4.0909 | 5.6842 |
| 24 | SS | DOL | 2.5119 | 1.5671 | -0.9448 | 2 | 4 | 1.1162 | -2.061 | 11 | 22 | SS with NTF, DOL, BA, GD | 4.186 | 1.3636 | 1.8947 |
| 25 | TOE | BA | 0.4541 | 1.2462 | 0.7921 | 4 | 0 | -0.3488 | 1.141 | 22 | 11 | All other links | 1.3953 | 0 | 0.6316 |
| 26 | FDC | DOL | 1.5869 | 2.3764 | 0.7895 | 3 | 3 | -1.4733 | 2.2628 | 33 | 11 | All other links | 2.7907 | 0.6818 | 1.8947 |
| 27 | GD | SS | 0.9197 | 1.6997 | 0.78 | 4 | 2 | 1.0073 | -0.2273 | 26.6 | 26.6 | SS with NTF, DOL, BA, GD | 1.3953 | 2.0455 | 0 |
| 28 | DOL | TOE | 0.906 | 1.6821 | 0.7761 | 5 | 1 | 0.8814 | -0.1053 | 26.6 | 26.6 | All other links | 0 | 2.0455 | 0.6316 |
| 29 | TOE | SS | 4.1688 | 3.4625 | -0.7063 | 2 | 4 | -1.8958 | 1.1896 | 18.6 | 15 | SS with SWC, FDC, TOE, TOW | 4.186 | 4.7727 | 5.6842 |
| 30 | RC | TOE | 1.9331 | 1.3561 | -0.577 | 2 | 4 | 0.2356 | -0.8126 | 11 | 18.6 | All other links | 1.3953 | 0.6818 | 1.8947 |
| 31 | DOL | NTF | 0.7977 | 1.3462 | 0.5485 | 4 | 2 | 0.7811 | -0.2326 | 22 | 44 | All other links | 0 | 0.6818 | 0.6316 |
| 32 | TOW | RC | 2.0472 | 1.5784 | -0.4688 | 2 | 4 | 0.2099 | -0.6787 | 22 | 36.2 | All other links | 2.093 | 4.0909 | 1.2632 |
| 33 | NTF | DOL | 0.6761 | 1.1151 | 0.439 | 3 | 1 | 0.6579 | -0.2189 | 22 | 44 | All other links | 0.6977 | 1.3636 | 0.6316 |
| 34 | TOE | RC | 1.2328 | 1.6708 | 0.438 | 3 | 3 | 1.0065 | -0.5685 | 11 | 18.6 | All other links | 0.6977 | 1.3636 | 1.8947 |
| 35 | SS | FDC | 3.3632 | 2.9308 | -0.4324 | 2 | 4 | -2.341 | 1.9085 | 22 | 11 | SS with SWC, FDC, TOE, TOW | 2.093 | 4.7727 | 5.0526 |
| 36 | RC | TOW | 1.9415 | 1.5861 | -0.3554 | 2 | 4 | 0.326 | -0.6814 | 22 | 36.2 | All other links | 1.3953 | 2.0455 | 1.2632 |
| 37 | TOE | FDC | 0.5567 | 0.908 | 0.3512 | 3 | 1 | 0.4495 | -0.0982 | 18.6 | 18.6 | Among SWC, FDC, TOE, TOW | 0 | 0 | 1.2632 |
| 38 | FDC | RC | 0 | 0.3409 | 0.3409 | 3 | 0 | 0.3409 | 0 | 26.6 | 22 | All other links | 0 | 0 | 0 |
| 39 | TOW | DOL | 0.3488 | 0.6769 | 0.328 | 3 | 2 | -0.1266 | 0.4546 | 36.2 | 15 | All other links | 0.6977 | 0 | 0 |
| 40 | SWC | NTF | 0.2326 | 0 | -0.2326 | 0 | 2 | -0.2326 | 0 | 33 | 36.2 | All other links | 0.6977 | 0 | 0 |
| 41 | NTF | SS | 2.5009 | 2.2703 | -0.2305 | 3 | 3 | 1.252 | -1.4825 | 11 | 22 | SS with NTF, DOL, BA, GD | 2.093 | 2.0455 | 2.5263 |
| 42 | NTF | TOE | 0.1136 | 0.3422 | 0.2286 | 3 | 1 | 0.2286 | 0 | 15 | 26.6 | All other links | 0 | 0 | 0 |
| 43 | BA | NTF | 0.2273 | 0 | -0.2273 | 0 | 1 | -0.2273 | 0 | 26.6 | 18.6 | All other links | 0 | 0 | 0 |
| 44 | TOW | NTF | 0 | 0.2247 | 0.2247 | 2 | 0 | 0.2247 | 0 | 18.6 | 46.5 | All other links | 0 | 0 | 0 |
| 45 | TOE | NTF | 0.1136 | 0.3359 | 0.2222 | 3 | 1 | 0.3359 | -0.1136 | 15 | 26.6 | All other links | 0 | 0 | 0 |
| 46 | RC | FDC | 0 | 0.221 | 0.221 | 2 | 0 | 0.221 | 0 | 26.6 | 22 | All other links | 0 | 0 | 0 |
| 47 | GD | FDC | 0 | 0.221 | 0.221 | 2 | 0 | 0.221 | 0 | 46.5 | 36.2 | All other links | 0 | 0 | 0 |
| 48 | DOL | RC | 0 | 0.221 | 0.221 | 2 | 0 | 0.221 | 0 | 18.6 | 33 | All other links | 0 | 0 | 0 |

… (42 more rows and more columns in the original file)

**Sheet: Session measures**

| Measures for each session |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HF-GL-014 Rev 3. SS = Shift Supervisor. Blue figures are typed in from the register or calculated by the script; black figures are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Session | Crew | Layout | Scenario | Date | Exercise start | Exercise end | Hold, min | Running hours | Events in network | by phone | face to face | Ties (2+) | Density | SS sociometric status | SS betweenness, cut-off 2 (primary) |
| CT-01 | A | Current | R1 | 2025-11-04 | 08:30 | 10:02 | 6 | 1.4333 | 149 | 73 | 76 | 31 | 0.3444 | 6.8217 | 0.656 |
| CT-02 | B | Current | R2 | 2025-11-05 | 08:30 | 09:58 | 0 | 1.4667 | 178 | 83 | 95 | 32 | 0.3556 | 7.3485 | 0.7338 |
| CT-03 | C | Current | R1 | 2025-11-06 | 13:00 | 14:35 | 0 | 1.5833 | 196 | 100 | 96 | 36 | 0.4 | 8.2105 | 0.5671 |
| CT-04 | D | Current | R2 | 2025-11-12 | 08:30 | 10:00 | 4 | 1.4333 | 156 | 83 | 73 | 29 | 0.3222 | 6.3566 | 0.7292 |
| CT-05 | E | Current | R1 | 2025-11-13 | 08:30 | 10:07 | 9 | 1.4667 | 172 | 85 | 87 | 37 | 0.4111 | 6.5909 | 0.5301 |
| CT-06 | F | Current | R2 | 2025-11-18 | 13:00 | 14:26 | 0 | 1.4333 | 157 | 80 | 77 | 31 | 0.3444 | 6.5891 | 0.7083 |
| CT-07 | B | Trial | R1 | 2026-02-03 | 08:30 | 10:01 | 0 | 1.5167 | 215 | 83 | 132 | 36 | 0.4 | 6.7399 | 0.4641 |
| CT-08 | A | Trial | R2 | 2026-02-04 | 08:30 | 09:59 | 0 | 1.4833 | 190 | 70 | 120 | 33 | 0.3667 | 5.3933 | 0.3752 |
| CT-09 | D | Trial | R1 | 2026-02-05 | 13:00 | 14:39 | 11 | 1.4667 | 174 | 81 | 93 | 31 | 0.3444 | 5.6061 | 0.419 |
| CT-10 | C | Trial | R2 | 2026-02-10 | 08:30 | 09:57 | 0 | 1.45 | 213 | 95 | 118 | 41 | 0.4556 | 6.59 | 0.397 |
| CT-11 | F | Trial | R1 | 2026-02-11 | 08:30 | 10:03 | 5 | 1.4667 | 206 | 90 | 116 | 38 | 0.4222 | 6.5152 | 0.5394 |
| CT-12 | E | Trial | R2 | 2026-02-12 | 13:00 | 14:30 | 0 | 1.5 | 206 | 82 | 124 | 35 | 0.3889 | 7.037 | 0.5579 |
| Current, mean of six |   |   |   |   |   |   |   | 1.4694 | 168 | 84 | 84 | 32.6667 | 0.363 | 6.9862 | 0.6541 |
| Trial, mean of six |   |   |   |   |   |   |   | 1.4806 | 200.667 | 83.5 | 117.167 | 35.6667 | 0.3963 | 6.3136 | 0.4588 |
| Unknown addressee, all sessions |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Sociometric status**

| Sociometric status, all ten roles |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (Events sent + received) per running hour, divided by 9. Key role = above the mean plus one standard deviation (n - 1) of the ten roles; shaded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Session | Crew | Layout | SS | RC | TOE | TOW | BA | GD | SWC | FDC | DOL | NTF | Mean | SD | Key role above |
| CT-01 | A | Current | 6.8217 | 1.938 | 2.9457 | 2.3256 | 2.0155 | 1.3178 | 2.093 | 1.3953 | 1.3953 | 0.8527 | 2.3101 | 1.6936 | 4.0036 |
| CT-02 | B | Current | 7.3485 | 2.2727 | 2.8788 | 3.1818 | 3.3333 | 2.6515 | 2.197 | 1.3636 | 0.9848 | 0.7576 | 2.697 | 1.8623 | 4.5592 |
| CT-03 | C | Current | 8.2105 | 2.5263 | 3.4386 | 2.5263 | 2.9474 | 1.5439 | 2.3158 | 1.7544 | 1.6842 | 0.5614 | 2.7509 | 2.0814 | 4.8323 |
| CT-04 | D | Current | 6.3566 | 2.4031 | 2.7132 | 3.4109 | 2.2481 | 1.2403 | 2.4806 | 1.0078 | 1.2403 | 1.0853 | 2.4186 | 1.6041 | 4.0227 |
| CT-05 | E | Current | 6.5909 | 1.7424 | 3.7121 | 3.7879 | 2.2727 | 0.9848 | 2.6515 | 1.8182 | 1.3636 | 1.1364 | 2.6061 | 1.7098 | 4.3159 |
| CT-06 | F | Current | 6.5891 | 2.0155 | 3.2558 | 3.4109 | 2.4031 | 1.4729 | 1.3953 | 1.3178 | 1.1628 | 1.3178 | 2.4341 | 1.6727 | 4.1068 |
| CT-07 | B | Trial | 6.7399 | 4.0293 | 4.0293 | 2.5641 | 3.0769 | 1.978 | 3.1502 | 2.3443 | 2.3443 | 1.2454 | 3.1502 | 1.5305 | 4.6807 |
| CT-08 | A | Trial | 5.3933 | 2.397 | 4.1948 | 3.1461 | 2.6966 | 1.573 | 3.221 | 2.3221 | 1.8727 | 1.6479 | 2.8464 | 1.2037 | 4.0501 |
| CT-09 | D | Trial | 5.6061 | 2.3485 | 4.3939 | 2.9545 | 2.0455 | 1.0606 | 2.9545 | 1.7424 | 1.8182 | 1.4394 | 2.6364 | 1.4113 | 4.0477 |
| CT-10 | C | Trial | 6.59 | 2.8352 | 3.6015 | 3.1418 | 3.7548 | 2.3755 | 4.0613 | 3.6015 | 1.6858 | 0.9962 | 3.2644 | 1.5198 | 4.7842 |
| CT-11 | F | Trial | 6.5152 | 2.3485 | 3.6364 | 4.5455 | 2.4242 | 1.8939 | 3.8636 | 2.9545 | 1.5909 | 1.4394 | 3.1212 | 1.5688 | 4.69 |
| CT-12 | E | Trial | 7.037 | 2.5185 | 4.0741 | 4.0741 | 1.5556 | 1.1852 | 4.5185 | 2.8889 | 1.8519 | 0.8148 | 3.0519 | 1.9033 | 4.9551 |
| Current, mean of six |   |   | 6.9862 | 2.1497 | 3.1574 | 3.1072 | 2.5367 | 1.5352 | 2.1889 | 1.4429 | 1.3052 | 0.9519 | 2.5361 | 1.7323 | 4.2684 |
| Trial, mean of six |   |   | 6.3136 | 2.7462 | 3.9883 | 3.4043 | 2.5923 | 1.6777 | 3.6282 | 2.6423 | 1.8606 | 1.2639 | 3.0117 | 1.4504 | 4.4621 |
| Change |   |   | -0.6726 | 0.5965 | 0.831 | 0.2971 | 0.0556 | 0.1425 | 1.4393 | 1.1994 | 0.5554 | 0.312 |   |   |   |

… (more columns in the original file)

**Sheet: Betweenness**

| Betweenness, all ten roles, two-event cut-off |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Share of shortest directed paths between other pairs that pass through the role. Blue = calculated by the script, checked by two routines. Highest in each session shaded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Session | Crew | Layout | SS | RC | TOE | TOW | BA | GD | SWC | FDC | DOL | NTF | Centralization | Highest among the other nine |
| CT-01 | A | Current | 0.656 | 0.0074 | 0.0213 | 0.0208 | 0.05 | 0.1181 | 0.0097 | 0.0542 | 0.0069 | 0 | 0.624 | 0.1181 |
| CT-02 | B | Current | 0.7338 | 0 | 0.0324 | 0.0116 | 0 | 0 | 0.0208 | 0 | 0.0069 | 0 | 0.7258 | 0.0324 |
| CT-03 | C | Current | 0.5671 | 0.0255 | 0.044 | 0.0694 | 0.0532 | 0.0046 | 0.0069 | 0.0139 | 0.0069 | 0 | 0.5422 | 0.0694 |
| CT-04 | D | Current | 0.7292 | 0.0139 | 0.0208 | 0.0556 | 0.1181 | 0 | 0.0486 | 0.0139 | 0 | 0 | 0.6991 | 0.1181 |
| CT-05 | E | Current | 0.5301 | 0.0417 | 0.0231 | 0.0185 | 0.125 | 0 | 0.0208 | 0.0116 | 0.0208 | 0.0139 | 0.4995 | 0.125 |
| CT-06 | F | Current | 0.7083 | 0.0208 | 0.0208 | 0.0208 | 0.1181 | 0 | 0 | 0 | 0.0139 | 0 | 0.6867 | 0.1181 |
| CT-07 | B | Trial | 0.4641 | 0.0174 | 0.0544 | 0.0174 | 0.1181 | 0 | 0.0208 | 0.0891 | 0.1215 | 0 | 0.4154 | 0.1215 |
| CT-08 | A | Trial | 0.3752 | 0.0093 | 0.09 | 0.2463 | 0.1111 | 0.1111 | 0.0426 | 0.0289 | 0.0329 | 0.0081 | 0.2996 | 0.2463 |
| CT-09 | D | Trial | 0.419 | 0.2037 | 0.2245 | 0.0139 | 0.2222 | 0 | 0.0139 | 0.0139 | 0.0139 | 0 | 0.3405 | 0.2245 |
| CT-10 | C | Trial | 0.397 | 0.0074 | 0.0951 | 0.0972 | 0.0231 | 0.0046 | 0.0035 | 0.0852 | 0.0229 | 0 | 0.3593 | 0.0972 |
| CT-11 | F | Trial | 0.5394 | 0.0069 | 0.0741 | 0.0093 | 0.0139 | 0 | 0.0093 | 0.1319 | 0.0069 | 0 | 0.5113 | 0.1319 |
| CT-12 | E | Trial | 0.5579 | 0 | 0.0394 | 0.0162 | 0 | 0 | 0.0093 | 0.0093 | 0.0069 | 0 | 0.5489 | 0.0394 |
| Current, mean of six |   |   | 0.6541 | 0.0182 | 0.0271 | 0.0328 | 0.0774 | 0.0204 | 0.0178 | 0.0156 | 0.0093 | 0.0023 | 0.6295 |   |
| Trial, mean of six |   |   | 0.4588 | 0.0408 | 0.0963 | 0.0667 | 0.0814 | 0.0193 | 0.0166 | 0.0597 | 0.0342 | 0.0014 | 0.4125 |   |

**Sheet: Matrices**

| Session matrices: counted events, phone and face to face together |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rows = from, columns = to. One crew per row of blocks, current layout on the left. Shaded cells are ties (two or more events). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CT-01   Crew A   Current layout   R1 |   |   |   |   |   |   |   |   |   |   |   | CT-08   Crew A   Trial layout   R2 |   |   |   |
| From \\ To | SS | RC | TOE | TOW | BA | GD | SWC | FDC | DOL | NTF | Sent | From \\ To | SS | RC | TOE |
| SS |   | 7 | 14 | 5 | 4 | 1 | 11 | 3 | 6 | 5 | 56 | SS |   | 6 | 3 |
| RC | 5 |   | 2 | 2 | 3 | 0 | 1 | 0 | 0 | 0 | 13 | RC | 9 |   | 5 |
| TOE | 6 | 1 |   | 5 | 2 | 0 | 0 | 0 | 2 | 0 | 16 | TOE | 6 | 0 |   |
| TOW | 4 | 3 | 5 |   | 0 | 0 | 4 | 0 | 1 | 0 | 17 | TOW | 4 | 3 | 9 |
| BA | 1 | 1 | 1 | 0 |   | 4 | 0 | 0 | 0 | 0 | 7 | BA | 1 | 1 | 0 |
| GD | 2 | 0 | 0 | 0 | 8 |   | 0 | 0 | 0 | 0 | 10 | GD | 0 | 0 | 1 |
| SWC | 6 | 0 | 0 | 1 | 0 | 0 |   | 3 | 0 | 1 | 11 | SWC | 3 | 0 | 8 |
| FDC | 3 | 0 | 0 | 0 | 1 | 2 | 0 |   | 4 | 0 | 10 | FDC | 1 | 1 | 3 |
| DOL | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |   | 0 | 4 | DOL | 4 | 0 | 1 |
| NTF | 3 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |   | 5 | NTF | 4 | 1 | 0 |
| Received | 32 | 12 | 22 | 13 | 19 | 7 | 16 | 8 | 14 | 6 | 149 | Received | 32 | 12 | 30 |
| CT-02   Crew B   Current layout   R2 |   |   |   |   |   |   |   |   |   |   |   | CT-07   Crew B   Trial layout   R1 |   |   |   |
| From \\ To | SS | RC | TOE | TOW | BA | GD | SWC | FDC | DOL | NTF | Sent | From \\ To | SS | RC | TOE |
| SS |   | 5 | 6 | 3 | 6 | 3 | 13 | 7 | 2 | 3 | 48 | SS |   | 17 | 4 |
| RC | 9 |   | 1 | 3 | 1 | 0 | 0 | 0 | 1 | 0 | 15 | RC | 14 |   | 1 |
| TOE | 7 | 2 |   | 5 | 0 | 0 | 4 | 0 | 0 | 0 | 18 | TOE | 10 | 8 |   |
| TOW | 14 | 6 | 6 |   | 0 | 0 | 1 | 1 | 0 | 0 | 28 | TOW | 2 | 1 | 5 |
| BA | 5 | 1 | 1 | 0 |   | 11 | 0 | 0 | 0 | 0 | 18 | BA | 6 | 1 | 1 |
| GD | 3 | 0 | 0 | 0 | 18 |   | 0 | 0 | 0 | 0 | 21 | GD | 0 | 0 | 0 |
| SWC | 3 | 0 | 2 | 2 | 0 | 0 |   | 2 | 0 | 0 | 9 | SWC | 2 | 0 | 2 |
| FDC | 2 | 0 | 1 | 1 | 1 | 0 | 2 |   | 1 | 0 | 8 | FDC | 2 | 0 | 1 |
| DOL | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 |   | 1 | 7 | DOL | 8 | 1 | 4 |
| NTF | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |   | 6 | NTF | 0 | 0 | 0 |
| Received | 49 | 15 | 20 | 14 | 26 | 14 | 20 | 10 | 6 | 4 | 178 | Received | 44 | 28 | 18 |
| CT-03   Crew C   Current layout   R1 |   |   |   |   |   |   |   |   |   |   |   | CT-10   Crew C   Trial layout   R2 |   |   |   |
| From \\ To | SS | RC | TOE | TOW | BA | GD | SWC | FDC | DOL | NTF | Sent | From \\ To | SS | RC | TOE |
| SS |   | 9 | 9 | 12 | 9 | 2 | 7 | 8 | 3 | 2 | 61 | SS |   | 6 | 4 |
| RC | 10 |   | 3 | 2 | 3 | 1 | 0 | 0 | 0 | 0 | 19 | RC | 10 |   | 2 |
| TOE | 9 | 3 |   | 3 | 1 | 0 | 7 | 2 | 0 | 0 | 25 | TOE | 2 | 1 |   |
| TOW | 5 | 2 | 7 |   | 0 | 0 | 3 | 0 | 0 | 0 | 17 | TOW | 6 | 2 | 6 |
| BA | 5 | 3 | 1 | 0 |   | 7 | 0 | 0 | 0 | 0 | 16 | BA | 6 | 6 | 2 |
| GD | 0 | 0 | 0 | 2 | 10 |   | 0 | 0 | 0 | 0 | 12 | GD | 4 | 0 | 0 |
| SWC | 8 | 0 | 3 | 0 | 1 | 0 |   | 0 | 0 | 0 | 12 | SWC | 1 | 0 | 8 |
| FDC | 6 | 0 | 0 | 0 | 0 | 0 | 3 |   | 3 | 0 | 12 | FDC | 2 | 1 | 2 |
| DOL | 9 | 0 | 1 | 0 | 2 | 0 | 1 | 3 |   | 1 | 17 | DOL | 8 | 0 | 3 |
| NTF | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |   | 5 | NTF | 4 | 0 | 1 |
| Received | 56 | 17 | 24 | 19 | 26 | 10 | 21 | 13 | 7 | 3 | 196 | Received | 43 | 16 | 28 |
| CT-04   Crew D   Current layout   R2 |   |   |   |   |   |   |   |   |   |   |   | CT-09   Crew D   Trial layout   R1 |   |   |   |
| From \\ To | SS | RC | TOE | TOW | BA | GD | SWC | FDC | DOL | NTF | Sent | From \\ To | SS | RC | TOE |
| SS |   | 7 | 5 | 10 | 5 | 3 | 11 | 1 | 4 | 7 | 53 | SS |   | 6 | 4 |
| RC | 3 |   | 7 | 1 | 5 | 0 | 0 | 0 | 0 | 1 | 17 | RC | 5 |   | 2 |
| TOE | 2 | 1 |   | 5 | 1 | 0 | 4 | 1 | 1 | 0 | 15 | TOE | 2 | 2 |   |
| TOW | 7 | 1 | 6 |   | 1 | 0 | 5 | 2 | 1 | 0 | 23 | TOW | 5 | 3 | 9 |
| BA | 2 | 5 | 1 | 0 |   | 5 | 0 | 0 | 0 | 0 | 13 | BA | 1 | 4 | 1 |
| GD | 0 | 0 | 0 | 1 | 4 |   | 0 | 0 | 0 | 1 | 6 | GD | 1 | 0 | 0 |
| SWC | 5 | 0 | 0 | 4 | 0 | 0 |   | 2 | 0 | 1 | 12 | SWC | 1 | 0 | 12 |
| FDC | 3 | 0 | 0 | 0 | 0 | 1 | 0 |   | 2 | 0 | 6 | FDC | 0 | 1 | 4 |
| DOL | 5 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |   | 1 | 8 | DOL | 10 | 0 | 3 |
| NTF | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |   | 3 | NTF | 3 | 0 | 1 |
| Received | 29 | 14 | 20 | 21 | 16 | 10 | 20 | 7 | 8 | 11 | 156 | Received | 28 | 16 | 36 |
| CT-05   Crew E   Current layout   R1 |   |   |   |   |   |   |   |   |   |   |   | CT-12   Crew E   Trial layout   R2 |   |   |   |
| From \\ To | SS | RC | TOE | TOW | BA | GD | SWC | FDC | DOL | NTF | Sent | From \\ To | SS | RC | TOE |
| SS |   | 3 | 5 | 4 | 8 | 3 | 7 | 7 | 3 | 5 | 45 | SS |   | 10 | 2 |
| RC | 3 |   | 3 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 10 | RC | 14 |   | 0 |
| TOE | 6 | 3 |   | 12 | 0 | 1 | 2 | 1 | 1 | 1 | 27 | TOE | 7 | 2 |   |
| TOW | 9 | 3 | 10 |   | 0 | 0 | 4 | 0 | 0 | 0 | 26 | TOW | 9 | 3 | 8 |

… (20 more rows and more columns in the original file)

**Sheet: Screening summary**

| Screening summary: every record accounted for |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Formulas count the Events sheet. A record that breaks several rules is listed once, under the first that applies, left to right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Session | Source | Records in export | Before exercise start | At or after exercise end | During hold | Call not answered | Acknowledgement (ACK) | Exercise control (CTL), outside the ten roles | Unknown addressee (UNK) | Broadcast: in broadcast rate, not in network | Records counted | Extra: second addressee | Events in network | Check |
| CT-01 | Phone | 110 | 4 | 1 | 2 | 2 | 0 | 28 | 0 | 1 | 72 | 1 | 73 | OK |
| CT-01 | Face to face | 130 | 3 | 0 | 5 | 0 | 38 | 4 | 1 | 4 | 75 | 1 | 76 | OK |
| CT-02 | Phone | 121 | 6 | 2 | 0 | 5 | 0 | 26 | 0 | 3 | 79 | 4 | 83 | OK |
| CT-02 | Face to face | 156 | 3 | 0 | 0 | 0 | 49 | 4 | 0 | 5 | 95 | 0 | 95 | OK |
| CT-03 | Phone | 139 | 6 | 1 | 0 | 2 | 0 | 31 | 0 | 2 | 97 | 3 | 100 | OK |
| CT-03 | Face to face | 139 | 1 | 0 | 0 | 0 | 34 | 2 | 4 | 3 | 95 | 1 | 96 | OK |
| CT-04 | Phone | 118 | 4 | 2 | 2 | 5 | 0 | 20 | 0 | 3 | 82 | 1 | 83 | OK |
| CT-04 | Face to face | 117 | 1 | 0 | 3 | 0 | 37 | 1 | 1 | 2 | 72 | 1 | 73 | OK |
| CT-05 | Phone | 127 | 4 | 1 | 2 | 6 | 0 | 27 | 0 | 4 | 83 | 2 | 85 | OK |
| CT-05 | Face to face | 144 | 3 | 0 | 8 | 0 | 39 | 0 | 0 | 7 | 87 | 0 | 87 | OK |
| CT-06 | Phone | 114 | 6 | 2 | 0 | 7 | 0 | 20 | 0 | 1 | 78 | 2 | 80 | OK |
| CT-06 | Face to face | 101 | 1 | 1 | 0 | 0 | 21 | 0 | 1 | 1 | 76 | 1 | 77 | OK |
| CT-07 | Phone | 116 | 4 | 3 | 0 | 4 | 0 | 21 | 0 | 1 | 83 | 0 | 83 | OK |
| CT-07 | Face to face | 190 | 2 | 0 | 0 | 0 | 54 | 1 | 0 | 3 | 130 | 2 | 132 | OK |
| CT-08 | Phone | 99 | 3 | 1 | 0 | 3 | 0 | 21 | 0 | 2 | 69 | 1 | 70 | OK |
| CT-08 | Face to face | 194 | 3 | 0 | 0 | 0 | 59 | 7 | 3 | 4 | 118 | 2 | 120 | OK |
| CT-09 | Phone | 113 | 4 | 1 | 1 | 4 | 0 | 21 | 0 | 3 | 79 | 2 | 81 | OK |
| CT-09 | Face to face | 163 | 3 | 0 | 12 | 0 | 46 | 3 | 2 | 5 | 92 | 1 | 93 | OK |
| CT-10 | Phone | 122 | 5 | 1 | 0 | 4 | 0 | 16 | 0 | 3 | 93 | 2 | 95 | OK |
| CT-10 | Face to face | 169 | 1 | 0 | 0 | 0 | 46 | 3 | 2 | 1 | 116 | 2 | 118 | OK |
| CT-11 | Phone | 127 | 6 | 1 | 2 | 5 | 0 | 24 | 0 | 1 | 88 | 2 | 90 | OK |
| CT-11 | Face to face | 180 | 3 | 0 | 4 | 0 | 51 | 2 | 0 | 4 | 116 | 0 | 116 | OK |
| CT-12 | Phone | 124 | 4 | 3 | 0 | 8 | 0 | 28 | 0 | 1 | 80 | 2 | 82 | OK |
| CT-12 | Face to face | 175 | 1 | 0 | 0 | 0 | 49 | 2 | 1 | 0 | 122 | 2 | 124 | OK |
| Total | Phone | 1430 | 56 | 19 | 9 | 55 | 0 | 283 | 0 | 25 | 983 | 22 | 1005 | OK |
| Total | Face to face | 1858 | 25 | 1 | 32 | 0 | 523 | 29 | 15 | 39 | 1194 | 13 | 1207 | OK |
| Total | All | 3288 | 81 | 20 | 41 | 55 | 523 | 312 | 15 | 64 | 2177 | 35 | 2212 | OK |

**Sheet: Events**

| Screened event list |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per record and addressee: a record addressed to two roles has two rows. Reference = recorder CallID, or row number in the coding log. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Session | Crew | Layout | Source | Reference | Start | Lines (from &gt; to) | From | To | Disposition or code | Addressee no. | Result | Reason left out of the network | Other rules that also apply |
| 1 | CT-01 | A | Current | Phone | 780414 | 2025-11-04 08:10 | 4405 &gt; 4402 | BA | RC | ANSWERED | 1 | Excluded | Before exercise start |   |
| 2 | CT-01 | A | Current | Phone | 780416 | 2025-11-04 08:10 | 4407 &gt; 4403 | SWC | TOE | ANSWERED | 1 | Excluded | Before exercise start |   |
| 3 | CT-01 | A | Current | Phone | 780417 | 2025-11-04 08:13 | 4403 &gt; 4408 | TOE | FDC | ANSWERED | 1 | Excluded | Before exercise start |   |
| 4 | CT-01 | A | Current | Phone | 780420 | 2025-11-04 08:24 | 4402 &gt; 4409 | RC | DOL | ANSWERED | 1 | Excluded | Before exercise start |   |
| 5 | CT-01 | A | Current | Face to face | 2 | 2025-11-04 08:24 |   | BA | SWC | INF | 1 | Excluded | Before exercise start |   |
| 6 | CT-01 | A | Current | Face to face | 3 | 2025-11-04 08:26 |   | SWC | DOL | INF | 1 | Excluded | Before exercise start |   |
| 7 | CT-01 | A | Current | Face to face | 4 | 2025-11-04 08:26 |   | FDC | RC | INF | 1 | Excluded | Before exercise start |   |
| 8 | CT-01 | A | Current | Face to face | 5 | 2025-11-04 08:30 |   | TOE | ALL | INF | 1 | Broadcast | Broadcast: in broadcast rate, not in network |   |
| 9 | CT-01 | A | Current | Phone | 780421 | 2025-11-04 08:30 | 4401 &gt; 4407 | SS | SWC | ANSWERED | 1 | Counted |   |   |
| 10 | CT-01 | A | Current | Phone | 780423 | 2025-11-04 08:31 | 4401 &gt; 4405 | SS | BA | ANSWERED | 1 | Counted |   |   |
| 11 | CT-01 | A | Current | Phone | 780426 | 2025-11-04 08:31 | 4482 &gt; 4407 | CTL | SWC | ANSWERED | 1 | Excluded | Exercise control (CTL), outside the ten roles |   |
| 12 | CT-01 | A | Current | Phone | 780428 | 2025-11-04 08:31 | 4483 &gt; 4403 | CTL | TOE | ANSWERED | 1 | Excluded | Exercise control (CTL), outside the ten roles |   |
| 13 | CT-01 | A | Current | Face to face | 6 | 2025-11-04 08:31 |   | SS | NTF | INF | 1 | Counted |   |   |
| 14 | CT-01 | A | Current | Phone | 780430 | 2025-11-04 08:31 | 4483 &gt; 4408 | CTL | FDC | ANSWERED | 1 | Excluded | Exercise control (CTL), outside the ten roles |   |
| 15 | CT-01 | A | Current | Face to face | 7 | 2025-11-04 08:31 |   | NTF | SS | ACK | 1 | Excluded | Acknowledgement (ACK) |   |
| 16 | CT-01 | A | Current | Face to face | 8 | 2025-11-04 08:32 |   | GD | BA | REQ | 1 | Counted |   |   |
| 17 | CT-01 | A | Current | Face to face | 9 | 2025-11-04 08:32 |   | SS | TOE | INF | 1 | Counted |   |   |
| 18 | CT-01 | A | Current | Face to face | 10 | 2025-11-04 08:32 |   | TOE | SS | ACK | 1 | Excluded | Acknowledgement (ACK) |   |
| 19 | CT-01 | A | Current | Phone | 780432 | 2025-11-04 08:33 | 4407 &gt; 4401 | SWC | SS | ANSWERED | 1 | Counted |   |   |
| 20 | CT-01 | A | Current | Face to face | 11 | 2025-11-04 08:33 |   | TOE | SS | INF | 1 | Counted |   |   |
| 21 | CT-01 | A | Current | Face to face | 12 | 2025-11-04 08:33 |   | SS | TOE | ACK | 1 | Excluded | Acknowledgement (ACK) |   |
| 22 | CT-01 | A | Current | Face to face | 13 | 2025-11-04 08:34 |   | FDC | SS | INF | 1 | Counted |   |   |
| 23 | CT-01 | A | Current | Face to face | 14 | 2025-11-04 08:34 |   | SS | FDC | ACK | 1 | Excluded | Acknowledgement (ACK) |   |
| 24 | CT-01 | A | Current | Phone | 780434 | 2025-11-04 08:35 | 4401 &gt; 4407 | SS | SWC | ANSWERED | 1 | Counted |   |   |
| 25 | CT-01 | A | Current | Phone | 780435 | 2025-11-04 08:35 | 4404 &gt; 4480 | TOW | CTL | ANSWERED | 1 | Excluded | Exercise control (CTL), outside the ten roles |   |
| 26 | CT-01 | A | Current | Face to face | 15 | 2025-11-04 08:35 |   | RC | TOE | INF | 1 | Counted |   |   |
| 27 | CT-01 | A | Current | Phone | 780438 | 2025-11-04 08:36 | 4480 &gt; 4403 | CTL | TOE | ANSWERED | 1 | Excluded | Exercise control (CTL), outside the ten roles |   |
| 28 | CT-01 | A | Current | Face to face | 16 | 2025-11-04 08:37 |   | TOE | TOW | INF | 1 | Counted |   |   |
| 29 | CT-01 | A | Current | Face to face | 17 | 2025-11-04 08:37 |   | TOW | TOE | ACK | 1 | Excluded | Acknowledgement (ACK) |   |
| 30 | CT-01 | A | Current | Phone | 780439 | 2025-11-04 08:38 | 4407 &gt; 4401 | SWC | SS | ANSWERED | 1 | Counted |   |   |
| 31 | CT-01 | A | Current | Face to face | 18 | 2025-11-04 08:38 |   | TOW | TOE | REQ | 1 | Counted |   |   |
| 32 | CT-01 | A | Current | Face to face | 19 | 2025-11-04 08:39 |   | SWC | SS | INF | 1 | Counted |   |   |
| 33 | CT-01 | A | Current | Phone | 780442 | 2025-11-04 08:39 | 4403 &gt; 4401 | TOE | SS | ANSWERED | 1 | Counted |   |   |
| 34 | CT-01 | A | Current | Face to face | 20 | 2025-11-04 08:39 |   | GD | BA | INF | 1 | Counted |   |   |
| 35 | CT-01 | A | Current | Face to face | 21 | 2025-11-04 08:39 |   | BA | GD | ACK | 1 | Excluded | Acknowledgement (ACK) |   |
| 36 | CT-01 | A | Current | Face to face | 22 | 2025-11-04 08:40 |   | BA | GD | INF | 1 | Counted |   |   |
| 37 | CT-01 | A | Current | Face to face | 23 | 2025-11-04 08:40 |   | RC | ALL | INF | 1 | Broadcast | Broadcast: in broadcast rate, not in network |   |
| 38 | CT-01 | A | Current | Face to face | 24 | 2025-11-04 08:40 |   | GD | BA | ACK | 1 | Excluded | Acknowledgement (ACK) |   |
| 39 | CT-01 | A | Current | Face to face | 25 | 2025-11-04 08:40 |   | SS | TOE | REQ | 1 | Counted |   |   |
| 40 | CT-01 | A | Current | Face to face | 26 | 2025-11-04 08:40 |   | TOE | SS | ACK | 1 | Excluded | Acknowledgement (ACK) |   |
| 41 | CT-01 | A | Current | Phone | 780444 | 2025-11-04 08:40 | 4483 &gt; 4410 | CTL | NTF | ANSWERED | 1 | Excluded | Exercise control (CTL), outside the ten roles |   |
| 42 | CT-01 | A | Current | Face to face | 27 | 2025-11-04 08:41 |   | TOW | TOE | REQ | 1 | Counted |   |   |
| 43 | CT-01 | A | Current | Face to face | 28 | 2025-11-04 08:41 |   | SS | BA | DIR | 1 | Counted |   |   |
| 44 | CT-01 | A | Current | Phone | 780446 | 2025-11-04 08:42 | 4404 &gt; 4409 | TOW | DOL | ANSWERED | 1 | Counted |   |   |
| 45 | CT-01 | A | Current | Face to face | 29 | 2025-11-04 08:42 |   | BA | TOE | INF | 1 | Counted |   |   |
| 46 | CT-01 | A | Current | Phone | 780447 | 2025-11-04 08:42 | 4483 &gt; 4407 | CTL | SWC | ANSWERED | 1 | Excluded | Exercise control (CTL), outside the ten roles |   |
| 47 | CT-01 | A | Current | Phone | 780448 | 2025-11-04 08:42 | 4406 &gt; 4481 | GD | CTL | ANSWERED | 1 | Excluded | Exercise control (CTL), outside the ten roles |   |
| 48 | CT-01 | A | Current | Phone | 780449 | 2025-11-04 08:42 | 4410 &gt; 4405 | NTF | BA | ANSWERED | 1 | Counted |   |   |
| 49 | CT-01 | A | Current | Face to face | 30 | 2025-11-04 08:43 |   | TOW | TOE | INF | 1 | Counted |   |   |
| 50 | CT-01 | A | Current | Face to face | 31 | 2025-11-04 08:43 |   | TOE | TOW | ACK | 1 | Excluded | Acknowledgement (ACK) |   |
| 51 | CT-01 | A | Current | Face to face | 32 | 2025-11-04 08:43 |   | TOE | TOW | INF | 1 | Counted |   |   |
| 52 | CT-01 | A | Current | Face to face | 33 | 2025-11-04 08:43 |   | TOW | TOE | ACK | 1 | Excluded | Acknowledgement (ACK) |   |
| 53 | CT-01 | A | Current | Phone | 780450 | 2025-11-04 08:43 | 4404 &gt; 4401 | TOW | SS | ANSWERED | 1 | Counted |   |   |
| 54 | CT-01 | A | Current | Phone | 780451 | 2025-11-04 08:44 | 4409 &gt; 4408 | DOL | FDC | ANSWERED | 1 | Counted |   |   |
| 55 | CT-01 | A | Current | Phone | 780454 | 2025-11-04 08:44 | 4480 &gt; 4407 | CTL | SWC | ANSWERED | 1 | Excluded | Exercise control (CTL), outside the ten roles |   |
| 56 | CT-01 | A | Current | Face to face | 34 | 2025-11-04 08:44 |   | SS | DOL | DIR | 1 | Counted |   |   |
| 57 | CT-01 | A | Current | Face to face | 35 | 2025-11-04 08:45 |   | DOL | SS | ACK | 1 | Excluded | Acknowledgement (ACK) |   |

… (3,266 more rows in the original file)

**Sheet: Exact test**

| Exact sign-flip test: all 64 patterns |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| p = share of the 64 patterns whose mean is at least as far from zero as the observed mean. The first pattern is the observed one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Observed mean | Patterns as extreme | p, two-sided |   | Crew A | Crew B | Crew C | Crew D | Crew E | Crew F |   |   |   |   |
| SS betweenness, cut-off 2 (primary) | -0.1953 | 4 | 0.0625 |   | -0.2808 | -0.2697 | -0.1701 | -0.3102 | 0.0278 | -0.169 |   |   |   |   |
| SS betweenness, cut-off 1 | -0.0994 | 16 | 0.25 |   | -0.2921 | -0.2699 | -0.1741 | 0.1817 | 0.0829 | -0.125 |   |   |   |   |
| SS betweenness, cut-off 3 | -0.0909 | 2 | 0.0312 |   | -0.1528 | -0.081 | -0.1019 | -0.0903 | -0.0185 | -0.1007 |   |   |   |   |
| SS sociometric status | -0.6726 | 6 | 0.0938 |   | -1.4284 | -0.6086 | -1.6205 | -0.7505 | 0.4461 | -0.074 |   |   |   |   |
| Density | 0.0333 | 8 | 0.125 |   | 0.0222 | 0.0444 | 0.0556 | 0.0222 | -0.0222 | 0.0778 |   |   |   |   |
| Betweenness centralization | -0.217 | 4 | 0.0625 |   | -0.3243 | -0.3104 | -0.1829 | -0.3585 | 0.0494 | -0.1754 |   |   |   |   |
| Broadcast rate | -0.9189 | 38 | 0.5938 |   | 0.5566 | -2.8172 | -0.3993 | 1.9662 | -6.8333 | 2.0137 |   |   |   |   |
| Wilcoxon: signed ranks, primary | -3.1667 | 4 | 0.0625 |   | -5 | -4 | -3 | -6 | 1 | -2 |   |   |   |   |
| Shaded patterns are those counted for the primary measure. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pattern: sign for crews A to F | Crew A | Crew B | Crew C | Crew D | Crew E | Crew F | Primary | Cut-off 1 | Cut-off 3 | Status | Density | Central. | Broadcast | Ranks |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | -0.1953 | -0.0994 | -0.0909 | -0.6726 | 0.0333 | -0.217 | -0.9189 | -3.1667 |
| 2 | 1 | 1 | 1 | 1 | 1 | -1 | -0.139 | -0.0577 | -0.0573 | -0.648 | 0.0074 | -0.1586 | -1.5901 | -2.5 |
| 3 | 1 | 1 | 1 | 1 | -1 | 1 | -0.2046 | -0.127 | -0.0847 | -0.8214 | 0.0407 | -0.2335 | 1.3589 | -3.5 |
| 4 | 1 | 1 | 1 | 1 | -1 | -1 | -0.1483 | -0.0854 | -0.0511 | -0.7967 | 0.0148 | -0.175 | 0.6876 | -2.8333 |
| 5 | 1 | 1 | 1 | -1 | 1 | 1 | -0.0919 | -0.16 | -0.0608 | -0.4225 | 0.0259 | -0.0975 | -1.5743 | -1.1667 |
| 6 | 1 | 1 | 1 | -1 | 1 | -1 | -0.0356 | -0.1183 | -0.0272 | -0.3978 | 0 | -0.0391 | -2.2455 | -0.5 |
| 7 | 1 | 1 | 1 | -1 | -1 | 1 | -0.1012 | -0.1876 | -0.0546 | -0.5712 | 0.0333 | -0.114 | 0.7035 | -1.5 |
| 8 | 1 | 1 | 1 | -1 | -1 | -1 | -0.0449 | -0.1459 | -0.021 | -0.5465 | 0.0074 | -0.0555 | 0.0323 | -0.8333 |
| 9 | 1 | 1 | -1 | 1 | 1 | 1 | -0.1386 | -0.0414 | -0.0569 | -0.1325 | 0.0148 | -0.1561 | -0.7858 | -2.1667 |
| 10 | 1 | 1 | -1 | 1 | 1 | -1 | -0.0823 | 0.0003 | -0.0233 | -0.1078 | -0.0111 | -0.0976 | -1.457 | -1.5 |
| 11 | 1 | 1 | -1 | 1 | -1 | 1 | -0.1479 | -0.069 | -0.0507 | -0.2812 | 0.0222 | -0.1725 | 1.492 | -2.5 |
| 12 | 1 | 1 | -1 | 1 | -1 | -1 | -0.0916 | -0.0273 | -0.0172 | -0.2565 | -0.0037 | -0.1141 | 0.8207 | -1.8333 |
| 13 | 1 | 1 | -1 | -1 | 1 | 1 | -0.0352 | -0.102 | -0.0268 | 0.1177 | 0.0074 | -0.0366 | -1.4412 | -0.1667 |
| 14 | 1 | 1 | -1 | -1 | 1 | -1 | 0.0211 | -0.0603 | 0.0068 | 0.1424 | -0.0185 | 0.0219 | -2.1124 | 0.5 |
| 15 | 1 | 1 | -1 | -1 | -1 | 1 | -0.0445 | -0.1296 | -0.0206 | -0.031 | 0.0148 | -0.053 | 0.8366 | -0.5 |
| 16 | 1 | 1 | -1 | -1 | -1 | -1 | 0.0118 | -0.0879 | 0.0129 | -0.0064 | -0.0111 | 0.0054 | 0.1653 | 0.1667 |
| 17 | 1 | -1 | 1 | 1 | 1 | 1 | -0.1054 | -0.0095 | -0.0639 | -0.4698 | 0.0185 | -0.1136 | 0.0202 | -1.8333 |
| 18 | 1 | -1 | 1 | 1 | 1 | -1 | -0.0491 | 0.0322 | -0.0303 | -0.4451 | -0.0074 | -0.0551 | -0.6511 | -1.1667 |
| 19 | 1 | -1 | 1 | 1 | -1 | 1 | -0.1147 | -0.0371 | -0.0577 | -0.6185 | 0.0259 | -0.13 | 2.298 | -2.1667 |
| 20 | 1 | -1 | 1 | 1 | -1 | -1 | -0.0584 | 0.0046 | -0.0241 | -0.5938 | 0 | -0.0715 | 1.6267 | -1.5 |
| 21 | 1 | -1 | 1 | -1 | 1 | 1 | -0.002 | -0.07 | -0.0338 | -0.2196 | 0.0111 | 0.006 | -0.6352 | 0.1667 |
| 22 | 1 | -1 | 1 | -1 | 1 | -1 | 0.0543 | -0.0284 | -0.0002 | -0.195 | -0.0148 | 0.0644 | -1.3065 | 0.8333 |
| 23 | 1 | -1 | 1 | -1 | -1 | 1 | -0.0113 | -0.0977 | -0.0276 | -0.3683 | 0.0185 | -0.0105 | 1.6426 | -0.1667 |
| 24 | 1 | -1 | 1 | -1 | -1 | -1 | 0.045 | -0.056 | 0.006 | -0.3437 | -0.0074 | 0.048 | 0.9713 | 0.5 |
| 25 | 1 | -1 | -1 | 1 | 1 | 1 | -0.0487 | 0.0486 | -0.0299 | 0.0704 | 0 | -0.0526 | 0.1533 | -0.8333 |
| 26 | 1 | -1 | -1 | 1 | 1 | -1 | 0.0076 | 0.0902 | 0.0037 | 0.095 | -0.0259 | 0.0059 | -0.518 | -0.1667 |
| 27 | 1 | -1 | -1 | 1 | -1 | 1 | -0.058 | 0.0209 | -0.0237 | -0.0783 | 0.0074 | -0.0691 | 2.431 | -1.1667 |
| 28 | 1 | -1 | -1 | 1 | -1 | -1 | -0.0017 | 0.0626 | 0.0098 | -0.0537 | -0.0185 | -0.0106 | 1.7598 | -0.5 |
| 29 | 1 | -1 | -1 | -1 | 1 | 1 | 0.0547 | -0.012 | 0.0002 | 0.3205 | -0.0074 | 0.0669 | -0.5021 | 1.1667 |
| 30 | 1 | -1 | -1 | -1 | 1 | -1 | 0.111 | 0.0297 | 0.0338 | 0.3452 | -0.0333 | 0.1254 | -1.1734 | 1.8333 |
| 31 | 1 | -1 | -1 | -1 | -1 | 1 | 0.0454 | -0.0396 | 0.0064 | 0.1718 | 0 | 0.0505 | 1.7757 | 0.8333 |
| 32 | 1 | -1 | -1 | -1 | -1 | -1 | 0.1017 | 0.002 | 0.0399 | 0.1965 | -0.0259 | 0.1089 | 1.1044 | 1.5 |
| 33 | -1 | 1 | 1 | 1 | 1 | 1 | -0.1017 | -0.002 | -0.0399 | -0.1965 | 0.0259 | -0.1089 | -1.1044 | -1.5 |
| 34 | -1 | 1 | 1 | 1 | 1 | -1 | -0.0454 | 0.0396 | -0.0064 | -0.1718 | 0 | -0.0505 | -1.7757 | -0.8333 |
| 35 | -1 | 1 | 1 | 1 | -1 | 1 | -0.111 | -0.0297 | -0.0338 | -0.3452 | 0.0333 | -0.1254 | 1.1734 | -1.8333 |
| 36 | -1 | 1 | 1 | 1 | -1 | -1 | -0.0547 | 0.012 | -0.0002 | -0.3205 | 0.0074 | -0.0669 | 0.5021 | -1.1667 |
| 37 | -1 | 1 | 1 | -1 | 1 | 1 | 0.0017 | -0.0626 | -0.0098 | 0.0537 | 0.0185 | 0.0106 | -1.7598 | 0.5 |
| 38 | -1 | 1 | 1 | -1 | 1 | -1 | 0.058 | -0.0209 | 0.0237 | 0.0783 | -0.0074 | 0.0691 | -2.431 | 1.1667 |
| 39 | -1 | 1 | 1 | -1 | -1 | 1 | -0.0076 | -0.0902 | -0.0037 | -0.095 | 0.0259 | -0.0059 | 0.518 | 0.1667 |
| 40 | -1 | 1 | 1 | -1 | -1 | -1 | 0.0487 | -0.0486 | 0.0299 | -0.0704 | 0 | 0.0526 | -0.1533 | 0.8333 |
| 41 | -1 | 1 | -1 | 1 | 1 | 1 | -0.045 | 0.056 | -0.006 | 0.3437 | 0.0074 | -0.048 | -0.9713 | -0.5 |
| 42 | -1 | 1 | -1 | 1 | 1 | -1 | 0.0113 | 0.0977 | 0.0276 | 0.3683 | -0.0185 | 0.0105 | -1.6426 | 0.1667 |
| 43 | -1 | 1 | -1 | 1 | -1 | 1 | -0.0543 | 0.0284 | 0.0002 | 0.195 | 0.0148 | -0.0644 | 1.3065 | -0.8333 |
| 44 | -1 | 1 | -1 | 1 | -1 | -1 | 0.002 | 0.07 | 0.0338 | 0.2196 | -0.0111 | -0.006 | 0.6352 | -0.1667 |
| 45 | -1 | 1 | -1 | -1 | 1 | 1 | 0.0584 | -0.0046 | 0.0241 | 0.5938 | 0 | 0.0715 | -1.6267 | 1.5 |
| 46 | -1 | 1 | -1 | -1 | 1 | -1 | 0.1147 | 0.0371 | 0.0577 | 0.6185 | -0.0259 | 0.13 | -2.298 | 2.1667 |
| 47 | -1 | 1 | -1 | -1 | -1 | 1 | 0.0491 | -0.0322 | 0.0303 | 0.4451 | 0.0074 | 0.0551 | 0.6511 | 1.1667 |

… (17 more rows in the original file)

**Sheet: Notes**

| Method notes, assumptions and role codes |   |
|---|---|
| Notes |   |
| Guide | HF-GL-014 Rev 3, with no local variations. Added to what it asks for: the cut-off check agreed on 10 March, the thinning check on the Comparison sheet, and phone/face-to-face split and console distance on Link changes. |
| Line numbers | Read by layout. SWC, FDC and DOL moved from 4407, 4408, 4409 to 4421, 4422, 4423 for the trial. No call used a number missing from the register for its layout. |
| Two addressees | 35 records name two roles. Each is counted once to each role, so they add 35 events. |
| Broadcasts | Calls to 4500 and face-to-face entries to ALL. All came from TSOC roles. Those outside running time are excluded, not counted in the rate. |
| Boundary times | Start at exercise start or at hold end counts; start at exercise end or hold start does not. On the boundary and counted: a CT-10 call at 08:30:00, a CT-11 call at 09:30:00, a CT-12 face-to-face entry at 13:00:00. |
| Unknown addressee | 15 face-to-face entries in running time, left out of the network. |
| Duplicates | No record appears twice, and no two counted events between the same pair of roles start within eight seconds of each other, so nothing was removed as a duplicate. |
| Ties | The cut-off is a count per session, as the guide sets it, not a rate. Running time is close in the two layouts (mean 1.47 h and 1.48 h). |
| Betweenness | Calculated by networkx and by a separate path count in the script; the two agree for all sessions and cut-offs. |
| Sociogram page | Consoles sit in their plan positions, with spacing opened up around SS so that short links show. Links under 2 an hour are left off the drawing only; all 90 are on Link changes. |
| Formulas | Black figures are formulas back to the Events sheet. Blue figures are typed in or calculated by the script. Link order is fixed by the script and does not re-sort. |
| Observers | TOE, SWC, DOL and NTF changed half of the room, so the observer who logs what they start changed with the layout. The files hold no agreement figure between the two observers. |
| Code | Role |
| SS | Shift Supervisor |
| RC | Reliability Coordinator desk |
| TOE | Transmission Operator, East |
| TOW | Transmission Operator, West |
| BA | Balancing Authority desk |
| GD | Generation Dispatcher |
| SWC | Switching Coordinator |
| FDC | Field Dispatch Coordinator |
| DOL | Distribution Operations Liaison |
| NTF | Notifications desk |
| CTL | Exercise control (plays field crews, plants, neighboring utilities) |
| ALL | All-call page to the room |

## TSOC\_sociograms.pdf

[Open the file](output/TSOC_sociograms.pdf) · PDF, 294 KB

```
Trial layout: more switching traffic bypasses the Shift Supervisor (SS),
but SS is still the center of the network
Current layout
SS betweenness 0.65
Trial layout
SS betweenness 0.46
To or from SS
Among SWC, FDC, TOE, TOW
Other
2 an hour
6 an hour
Links under 2 an hour not drawn. Circle area: sociometric status. SS betweenness fell in five of six crews (p = 0.063).
TOW
TOE
RC
BA
GD
FDC
NTF
SS
DOL
SWC
TOW
SWC
TOE
BA
GD
DOL
FDC
SS
RC
NTF
```
