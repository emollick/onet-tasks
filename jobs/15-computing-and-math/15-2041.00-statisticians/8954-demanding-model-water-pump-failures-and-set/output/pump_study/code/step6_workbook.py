"""Step 6. The Excel workbook."""
import os, pickle, shutil, subprocess, tempfile, textwrap, numpy as np, pandas as pd, config as C
from openpyxl import Workbook
from openpyxl.styles import Font as Font_, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L_
from common import *

Font = lambda **k: Font_(**{"name": "Calibri", "size": 11, **k})
HEAD = PatternFill("solid", fgColor="22313F"); INP = Font(name="Calibri", size=11, color="1F4FBF"); BAND = PatternFill("solid", fgColor="E8F0F8"); thin = Side(style="thin", color="C5CDD5")

class Sheet:
    def __init__(s, wb, name, title, note=None, widths=()):
        s.ws = wb.create_sheet(name); s.ws.sheet_view.showGridLines = False; s.ws["A1"] = title; s.ws["A1"].font = Font(size=15, bold=True); s.r = 2
        for n in ([note] if isinstance(note, str) else note or []): s.ws.cell(s.r, 1, n).font = Font(color="52606D"); s.r += 1
        s.r += 1
        for i, w in enumerate(widths): s.ws.column_dimensions[L_(i + 1)].width = w
    def head(s, t): s.ws.cell(s.r, 1, t).font = Font(size=12, bold=True); s.r += 1
    def text(s, t):
        for q in textwrap.wrap(t, 150): s.ws.cell(s.r, 1, q).font = Font(); s.r += 1
    def table(s, cols, rows, fmt=None, bold=(), inputs=()):
        for j, c in enumerate(cols):
            x = s.ws.cell(s.r, j + 1, c); x.font = Font(bold=True, color="FFFFFF"); x.fill = HEAD; x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if j == 0 else "center")
        s.ws.row_dimensions[s.r].height = 15 * max(1 + len(str(c)) // max(int((s.ws.column_dimensions[L_(j + 1)].width or 10)) - 1, 1) for j, c in enumerate(cols)) + 4
        s.r += 1; first = s.r
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                if isinstance(v, (np.integer,)): v = int(v)
                if isinstance(v, (float, np.floating)) and np.isnan(v): v = None
                elif isinstance(v, np.floating): v = float(v)
                if isinstance(v, pd.Timestamp): v = v.normalize().to_pydatetime()
                x = s.ws.cell(s.r, j + 1, v); f = fmt[j] if fmt else None
                if f: x.number_format = f
                x.border = Border(bottom=thin)
                if not j: x.alignment = Alignment(horizontal="left")
                if j: x.alignment = Alignment(horizontal="left" if isinstance(v, str) and not v.startswith("=") and len(v) > 14 else "center")
                if i in bold: x.font = Font(bold=True); x.fill = BAND
                if j in inputs: x.font = INP
            s.r += 1
        s.r += 1; return first
    def freeze(s, cell, flt=None):
        s.ws.freeze_panes = cell
        if flt: s.ws.auto_filter.ref = flt

def run(out, work):
    D, odo, ev, S, cut = pickle.load(open(os.path.join(work, "s1.pkl"), "rb")); R, R3, R4 = (pickle.load(open(os.path.join(work, f"s{i}.pkl"), "rb")) for i in (2, 3, 4))
    th, B, K, U, X, sc, bt = R["th"], R["B"], R3["K"], R4["U"], R4["X"], R4["sc"], R4["bt"]; fy0 = ts(C.FY_START); fy = f"FY{(fy0.year+1)%100}"; q = lambda x, p=(.025, .975): [float(v) for v in np.quantile(x, p)]
    wb = Workbook(); wb.remove(wb.active); usd, n0, n1, pc, dt, n2 = "$#,##0", "#,##0", "#,##0.0", "0%", "mm/dd/yyyy", "0.00"
    s0 = Sheet(wb, "Summary", "Coolant pumps: change schedule, reman, FY27 forecast", None, (62, 18, 18, 18, 18, 18))

    # ---------- costs (built first so other sheets can point at it) ----------
    c = Sheet(wb, "Costs", "Cost per pump event, FY27 rates", "From pump_event_cost_FY27.xlsx, rev. 02/20/2026. Blue cells are inputs: change one and the dollar columns in this workbook follow.", (44, 20, 20, 24, 20))
    ki = ["planned_C", "planned_alone", "shop_unplanned", "road"]; f0 = c.r + 1
    items = [("Pump, new OEM, net of core", "pump"), ("Gaskets and coolant", "gasket"), ("Labor hours", "labor_hr"), ("Labor rate, $/hr", "rate"), ("Tow or service call", "tow"), ("Days out of service", "days"), ("Out of service, $/day", "oos"), ("Driver layover, $/day", "layover"), ("Late load or repower", "late")]
    c.table(["Line", "Planned, during a C service", "Planned, stand-alone visit", "Unplanned, caught in our shop", "Road breakdown"], [[a] + [K[k][b] for k in ki] for a, b in items], [None] + ["#,##0.0#"] * 4, inputs=(1, 2, 3, 4)); c.r -= 1
    for lab, fm in (("Total per event", "={0}%d+{0}%d+{0}%d*{0}%d+{0}%d+{0}%d*({0}%d+{0}%d)+{0}%d" % (f0, f0+1, f0+2, f0+3, f0+4, f0+5, f0+6, f0+7, f0+8)), ("Of which cash (no out-of-service charge)", "={0}%d-{0}%d*{0}%d" % (f0+9, f0+5, f0+6))):
        c.ws.cell(c.r, 1, lab).font = Font(bold=True)
        for j in range(4): x = c.ws.cell(c.r, j + 2, fm.format(L_(j + 2))); x.number_format = "$#,##0.00"; x.font = Font(bold=True); x.alignment = Alignment(horizontal="center")
        c.r += 1
    c.r += 1; c.ws.cell(c.r, 1, "Reman saving per in-house job"); x = c.ws.cell(c.r, 2, K["reman_saving"]); x.number_format = usd; x.font = INP; x.alignment = Alignment(horizontal="center")
    CP_, CS_, CR_ = f"Costs!$B${f0+10}", f"Costs!$D${f0+10}", f"Costs!$E${f0+10}"; PC, PS, PR_, RM = f"Costs!$B${f0+9}", f"Costs!$D${f0+9}", f"Costs!$E${f0+9}", f"Costs!$B${c.r}"; c.r += 2
    c.text("Road breakdown covers both a vendor repair and a tow to our terminal, per the Finance note.")

    # ---------- unit list ----------
    names = {"E13": "421310-WPA", "E15": "421510-WP"}; M = X.merge(U, left_on="i", right_index=True); camp = set(S[(S.exclusion == "campaign 23-118 original pump")].vin)
    def note(r):
        t = []
        if r.vin in camp and r.pump_no == 0: t.append("Missed campaign 23-118")
        if r.dash_low_by: t.append(f"ECM swapped: dash should show about {max(r.c_mi - r.dash_low_by, 0):,.0f} at this C")
        if r.history == "UNKNOWN": t.append("Pump history before 07/2020 unknown; check its age first")
        if r.history == "ASSUMED_ORIGINAL": t.append("Taken as the factory pump")
        return ". ".join(t)
    Lx = M[M.scheduled].sort_values(["month", "saving"], ascending=[True, False]).reset_index(drop=True); Rv = M[M.due & ~M.i.isin(Lx.i) & (M.saving > 0)].sort_values(["month", "saving"], ascending=[True, False]).reset_index(drop=True)
    cols = ["No.", "Month", "Unit no.", "Home shop", "Duty", "Engine", "Do it at this C (tractor miles)", "Expected date", "Miles on pump then", "Pump installed", "Tractor miles 03/06/26", "Chance of a pump road breakdown in FY27 if left", "Saving over the tractor's remaining life", "Part to fit (new OEM)", "Note", "VIN"]
    W = (6, 10, 9, 9, 8, 8, 16, 13, 13, 13, 13, 18, 16, 15, 64, 22); fm = ["0", "mmm yyyy", "0", None, None, None, n0, dt, n0, dt, n0, pc, usd, None, None, None]
    def rows(G, num=True): return [[i + 1, fy0 + pd.DateOffset(months=int(r.month)), r.unit_no, r.domicile, r.duty, r.engine, r.c_mi, r.visit, round(r.pump_at_visit, -2), None if r.history == "UNKNOWN" else r.install_date, round(r.odo, -2), r.p_road_fy, r.saving, names[r.engine], note(r), r.vin] for i, r in enumerate(G.itertuples())]
    u = Sheet(wb, "Unit list", f"First-year unit list: {len(Lx)} tractors, {C.SLOTS_PER_MONTH} a month", ["In order: month, then dollars saved. Each job rides on the C service shown. Miles are life-to-date; where the ECM was swapped the dash reads low (see Note).",
              f"Before pulling a unit, check Accounts Payable for an open pump invoice: about {U.p_unseen.sum():.0f} tractors fleet-wide have had a road pump change that has not posted yet."], W)
    h = u.r; u.table(cols, rows(Lx), fm); u.freeze(f"D{h+1}", f"A{h}:P{h+len(Lx)}")
    v = Sheet(wb, "Reserves", f"Reserve list: {len(Rv)} more tractor visits due in FY27 but outside the {12*C.SLOTS_PER_MONTH} slots", ["When a listed unit has already failed, been traded or does not show, take the next reserve for that month.", "A tractor with two C services in the year appears at each one that is due."], W)
    h = v.r; v.table(cols, rows(Rv), fm); v.freeze(f"D{h+1}", f"A{h}:P{h+len(Rv)}")

    # ---------- forecast ----------
    f = Sheet(wb, f"{fy} forecast", f"{fy} pump forecast, {fy0:%B %Y} through {fy0+pd.DateOffset(months=11):%B %Y}", f"The {len(U):,} tractors in service on {D['asof']:%m/%d/%Y}. Tractors leave at 600,000 miles. New tractors bought during the year are not counted.", (46, 14, 14, 14, 14, 14, 14, 16))
    def summ(r):
        rd, sh, sr, pl = (r[k].sum(1) for k in ("road", "shop", "shop_reman", "planned")); rc = rd * K["road"]["total"]; tot = rc + sh * K["shop_unplanned"]["total"] - sr * K["reman_saving"] + pl * K["planned_C"]["total"]
        return rd, sh, sr, pl, rc, tot, rd * K["road"]["cash"] + sh * K["shop_unplanned"]["cash"] - sr * K["reman_saving"] + pl * K["planned_C"]["cash"]
    A, Bq = summ(sc["as_is"]), summ(sc["recommended"]); rowsf = []; f.head("Events and dollars"); h = hf = f.r + 1
    spec = [("Pump road breakdowns", 0, None), ("Pump repairs caught in our shops", 1, None), ("   of which fitted with reman", 2, None), ("Planned pump jobs", 3, None)]
    for lab, k, _ in spec: rowsf.append([lab, A[k].mean(), *q(A[k]), Bq[k].mean(), *q(Bq[k]), None])
    rowsf += [["Road breakdown cost", f"=B{h}*{PR_}", *q(A[4]), f"=E{h}*{PR_}", *q(Bq[4]), None], ["Shop repair cost", f"=B{h+1}*{PS}-B{h+2}*{RM}", None, None, f"=E{h+1}*{PS}-E{h+2}*{RM}", None, None, None], ["Planned job cost", f"=B{h+3}*{PC}", None, None, f"=E{h+3}*{PC}", None, None, None], ["All pump costs", f"=SUM(B{h+4}:B{h+6})", *q(A[5]), f"=SUM(E{h+4}:E{h+6})", *q(Bq[5]), None],
              ["   of which cash (no out-of-service charge)", f"=B{h}*{CR_}+B{h+1}*{CS_}-B{h+2}*{RM}", *q(A[6]), f"=E{h}*{CR_}+E{h+1}*{CS_}+E{h+3}*{CP_}", *q(Bq[6]), None]]
    for i, r in enumerate(rowsf): r[7] = f"=E{h+i}-B{h+i}"
    cs_ = ["", "As we are: expected", "As we are: low", "As we are: high", "With the plan: expected", "With the plan: low", "With the plan: high", "Change"]
    f.table(cs_, rowsf[:4], [None] + [n0] * 7, bold=(0,)); f.r -= 2
    for i, r in enumerate(rowsf[4:]):
        for j, val in enumerate(r): x = f.ws.cell(f.r + 1 + i - 0, j + 1, val); x.number_format = usd; x.border = Border(bottom=thin); x.alignment = Alignment(horizontal="center" if j else "left"); x.font = Font(bold=i in (0, 3)); 
    f.r += 7; assert f.ws.cell(h + 4, 1).value == "Road breakdown cost"
    f.text("Low and high are the 95% range: the year should land inside it 19 times in 20. It covers both chance and the uncertainty in the pump life estimates."); lo8 = [q(x, (.1, .9)) for x in (A[0], Bq[0], A[5], Bq[5])]
    f.text(f"80% range, road breakdowns: {lo8[0][0]:.0f} to {lo8[0][1]:.0f} as we are, {lo8[1][0]:.0f} to {lo8[1][1]:.0f} with the plan. All pump costs: ${lo8[2][0]:,.0f} to ${lo8[2][1]:,.0f} and ${lo8[3][0]:,.0f} to ${lo8[3][1]:,.0f}.")
    f.text("Range dollars do not move with the Costs sheet; rerun the code for those."); f.r += 1
    f.head("By month, expected"); mo = [fy0 + pd.DateOffset(months=i) for i in range(12)]; a_, b_ = sc["as_is"], sc["recommended"]
    h2 = f.r + 1; f.table(["Month", "Road, as we are", "Shop, as we are", "Road, with the plan", "Shop, with the plan", "Planned jobs"], [[m, a_["road"][:, i].mean(), a_["shop"][:, i].mean(), b_["road"][:, i].mean(), b_["shop"][:, i].mean(), b_["planned"][:, i].mean()] for i, m in enumerate(mo)], ["mmm yyyy"] + [n1] * 5); f.r -= 1
    f.ws.cell(f.r, 1, "Year").font = Font(bold=True)
    for j in range(2, 7): x = f.ws.cell(f.r, j, f"=SUM({L_(j)}{h2}:{L_(j)}{h2+11})"); x.number_format = n0; x.font = Font(bold=True); x.alignment = Alignment(horizontal="center")
    f.r += 2; f.head("What drives it"); oth = [("As we are", "as_is"), ("Stop reman, no schedule", "new_only"), ("With the plan", "recommended"), ("Every due pump changed at its C, ignoring the 25-a-month limit", "all_due"), ("As we are, if the trade point had stayed at 500,000 miles", "trade500"), ("As we are, letting tractors move between duties during the year", "as_is_moves")]
    f.table(["Scenario", "Road breakdowns", "Low", "High", "Shop repairs", "Planned jobs", "All pump costs"], [[n_, summ(sc[k])[0].mean(), *q(summ(sc[k])[0]), summ(sc[k])[1].mean(), summ(sc[k])[3].mean(), summ(sc[k])[5].mean()] for n_, k in oth], [None] + [n0] * 5 + [usd])

    # ---------- mileage comparison ----------
    g = Sheet(wb, "Mileage comparison", "Pump cost per tractor by change interval", ["Expected events and dollars for one tractor from delivery to trade at 600,000 miles, if it stays in one duty. Planned jobs happen at C services.",
              "Near trade, pumps are changed only at 250,000 miles or more (500,000 C) or 300,000 or more (550,000 C)."], (48, 14, 14, 14, 14, 14, 14, 14, 16))
    tb = R3["table"]; rec = {}
    for d in DUTIES:
        g.head(f"{d}"); t = tb[tb.duty == d].reset_index(drop=True); base = g.r + 1; rw = []
        for i, r in t.iterrows():
            k = g.r + 1 + i; lab = {"as": "As we are: no schedule, reman in the shops", "no": "No schedule, new pumps only", "sc": f"Change at {0 if pd.isna(r.interval) else r.interval:,.0f} miles"}[r.policy[:2]]; is_r = r.interval == C.RULE[d]
            if is_r: rec[d] = k
            rw.append([lab + ("  (recommended)" if is_r else ""), r.road, r.shop, r.planned, f"=B{k}*{PR_}+C{k}*({PS}-{r.reman_share:.3f}*{RM})+D{k}*{PC}", r.lo, r.hi, f"=E{base}-E{k}", R3["best"][d].get(str(None if pd.isna(r.interval) else int(r.interval)), 0) if r.policy[:2] != "as" else None])
        g.table(["Policy", "Road breakdowns", "Shop repairs", "Planned jobs", "Cost per tractor", "Low (95%)", "High (95%)", "Saved vs. as we are", "Chance it is the cheapest"], rw, [None, n2, n2, n2, usd, usd, usd, usd, pc], bold=[i for i, r in t.iterrows() if r.interval == C.RULE[d]])
    dd = R3["diff"]["OTR"]; g.text(f"OTR at 300,000 costs about ${dd[0]:,.0f} more per tractor than at 200,000 (95% range ${dd[1]:,.0f} to ${dd[2]:,.0f}), and takes about half as many planned jobs."); g.r += 1
    g.head("Whole fleet, long run, and shop load"); g.text(f"Once the backlog is cleared. {R3['lives']:.0f} tractors reach trade a year at today's miles. Tractors move between duties as they have since 2020, so a tractor can pass through more than one rule."); ld = R3["load"]
    rw = []
    for i, r in ld.iterrows(): k = g.r + 1 + i; sh = R3["reman_share"] if i == 0 else 0; rw.append([r.policy, r.road_year, r.shop_year, r.planned_year, r.planned_month, f"=B{k}*{PR_}+C{k}*({PS}-{sh:.3f}*{RM})+D{k}*{PC}", r.lo, r.hi, f"=B{k}*{CR_}+C{k}*({CS_}-{sh:.3f}*{RM})+D{k}*{CP_}"])
    g.table(["Policy", "Road breakdowns a year", "Shop repairs a year", "Planned jobs a year", "Planned jobs a month", "Cost a year", "Low (95%)", "High (95%)", "Of which cash"], rw, [None, n0, n0, n0, n1, usd, usd, usd, usd], bold=(len(ld) - 1,)); g.text("Shop limit: 25 planned jobs a month.")
    g.r += 1; g.head("Does the answer hold if the assumptions move?"); sn = R3["sens"]; rw = []
    for r in sn.itertuples():
        z = [r.case]
        for d in DUTIES:
            bst = getattr(r, f"{d}_best"); z += [bst if bst else "none", getattr(r, f"{d}_rule_cost") - getattr(r, f"{d}_best_cost"), getattr(r, f"{d}_none_cost") - getattr(r, f"{d}_rule_cost")]
        rw.append(z)
    g.ws.column_dimensions["J"].width = 16; g.table(["Case"] + [f"{d}: {t}" for d in DUTIES for t in ("cheapest interval", "extra cost of our rule", "saved vs. no schedule")], rw, [None] + [n0, usd, usd] * 3)

    # ---------- model results ----------
    m = Sheet(wb, "Model results", "How long pumps last", [f"Weibull life model on pump miles. {R['n']['failures']} failures on {R['n']['pumps']:,} pumps in {R['n']['tractors']:,} tractors, {C.SYSTEM_GO} to {cut:%m/%d/%Y}. Ranges are 95%, from {C.N_BOOT} refits on resampled tractors."], (58, 15, 20, 15, 20, 15, 20, 15))
    def ci(fn): return [float(fn(th)), *q(np.array([fn(b) for b in B]))]
    m.head("New OEM pumps: share failed by pump miles"); rw = []
    for mi_ in (100_000, 200_000, 300_000, 400_000, 500_000): rw.append([f"{mi_:,} miles"] + [x for d in DUTIES for x in (lambda z: [z[0], f"{z[1]:.0%} to {z[2]:.0%}"])(ci(lambda t: 1 - np.exp(-cumhaz(t, d, 0, mi_))))])
    m.table(["By"] + [z for d in DUTIES for z in (d, f"{d} range")], rw, [None] + [pc, None] * 3)
    m.head("Life summary"); ty_ = lambda t, d, p, r=0: 1e5 * (-np.log(1 - p) / np.exp(t[DUTIES.index(d)] + r * t[3])) ** (1 / np.exp(t[5 if r else 4])); rr = lambda v_: f"{round(v_[1],-3):,.0f} to {round(v_[2],-3):,.0f}"
    m.table(["New OEM pump"] + [z for d in DUTIES for z in (d, f"{d} range")], [[lab] + [x for d in DUTIES for x in (lambda z: [round(z[0], -3), rr(z)])(ci(lambda t: ty_(t, d, p)))] for lab, p in (("Miles by which 10% have failed", .1), ("Miles by which half have failed", .5))], [None] + [n0, None] * 3)
    m.head("Model coefficients"); se = R["se"]; bs = B.std(0); lab = ["OTR, log rate", "REG, log rate", "LOC, log rate", "Reman, added to log rate", "Log shape, new", "Log shape, reman"]
    m.table(["Term", "Estimate", "Std. error", "Std. error, resampled"], [[l, th[i], se[i], bs[i]] for i, l in enumerate(lab)], [None, "0.000", "0.000", "0.000"])
    m.text("Hazard = exp(log rate) x shape x t^(shape-1), t = pump miles / 100,000. Where a tractor changed duty, the rate changes with it.")
    k1, k2 = ci(lambda t: np.exp(t[4])), ci(lambda t: np.exp(t[5])); m.text(f"Shape, new pumps {k1[0]:.2f} ({k1[1]:.2f} to {k1[2]:.2f}): well above 1, so they wear out and a schedule pays. Shape, reman {k2[0]:.2f} ({k2[1]:.2f} to {k2[2]:.2f}): about 1, so they fail at any mileage and a schedule does not help them.")
    hr = [ci(lambda t: np.exp(t[i] - t[0])) for i in (1, 2)]; m.text(f"At the same pump miles, REG pumps fail {hr[0][0]:.2f} times as often as OTR ({hr[0][1]:.2f} to {hr[0][2]:.2f}) and LOC pumps {hr[1][0]:.2f} times ({hr[1][1]:.2f} to {hr[1][2]:.2f})."); m.r += 1
    m.head("Share of failures that happen on the road"); n_f = S[(S.failed == 1) & (S.seg_end_date <= cut)].groupby("duty").size()
    m.table(["Duty", "Failures", "On the road", "Low (95%)", "High (95%)"], [[d, n_f[d], R["pr"][d], *q(R["BP"][:, i])] for i, d in enumerate(DUTIES)], [None, n0, pc, pc, pc])
    m.head("Observed failures by pump miles, new OEM pumps"); bn = R["bands_new"]
    m.table(["Pump miles"] + [z for d in DUTIES for z in (f"{d} million miles", f"{d} failures")], [[f"{a:,} to {a+50000:,}"] + [x for d in DUTIES for x in bn[(bn.group == d) & (bn.from_mi == a)][["million_mi", "failures"]].iloc[0]] for a in range(0, 500000, 50000)], [None] + [n2, n0] * 3)

    # ---------- reman ----------
    e = Sheet(wb, "Reman vs new", "Reman against new OEM pumps", "Replacement pumps fitted from 06/01/2022. Failed = replaced on a breakdown, shop repair or PM write-up. Straight counts, no model.", (34, 11, 13, 11, 11, 13, 14, 13, 14, 13, 14)); rm = R["reman"]
    z = lambda r, k: [r[f"p_{k}k"], f"{r[f'lo_{k}k']:.0%} to {r[f'hi_{k}k']:.0%}"]
    e.table(["Group", "Pumps", "Million miles", "Failures", "On the road"] + [x for k in (50, 100, 150) for x in (f"Failed by {k},000", "95% range")], [[r.group_, r.pumps, r.million_mi, r.failures, r.road, *z(r._asdict(), 50), *z(r._asdict(), 100), *z(r._asdict(), 150)] for r in rm.rename(columns={"group": "group_"}).itertuples()], [None, n0, n1, n0, n0, pc, None, pc, None, pc, None])
    e.head("Cost of fitting a reman instead of a new pump"); e.text("Extra expected failure cost from the life model, against the $274 saved on the part."); ex = R3["excess"]
    e.table(["Duty", "Extra cost by 50,000", "Extra cost by 100,000", "Extra cost by 150,000", "", "Miles where the $274 is used up"], [[d] + [ex[d][k][0] for k in (50000, 100000, 150000)] + [None, R3["breakeven"][d]] for d in DUTIES], [None, usd, usd, usd, None, n0])
    nr = U[U.pump_type == "REMAN"]; e.text(f"{len(nr)} reman pumps are on the road today. The oldest failure evidence stops near 200,000 miles; {int((nr.pump_mi >= 2e5).sum())} are past that. Pulling a working reman early costs more than it saves, so they stay until they fail.")
    e.text("Vendors always fit new OEM and our shops fit reman about 85% of the time, so the groups differ in who did the work. New pumps fitted by our own shops do as well as vendor-fitted ones, so it is the pump and not the shop.")

    # ---------- checks ----------
    k = Sheet(wb, "Checks", "Can these numbers be trusted?", None, (62, 15, 15, 15, 15, 15, 15, 15)); p = R["prior"]
    k.head("1. Forecasts made as if standing on a past date, against what happened in the next 12 months")
    k.table(["Forecast made on", "Failures it had to learn from", "Road: forecast", "Low", "High", "Road: actual", "Shop: forecast", "Shop: actual"], [[ts(b["asof"]), b["failures_fit"], *b["road"], b["road_actual"], b["shop"][0], b["shop_actual"]] for b in bt], [dt] + [n0] * 7)
    k.text("All three actuals fall inside the range. The 2022 forecast had little history and ran low. The last two ran 10% to 15% high, so if the FY27 number is off, it may be high.")
    k.r += 1; k.head("2. Tractors left out of the fit"); k.text(f"{p['n']:,} older tractors had unknown pump history before July 2020 and {p['first_obs']} of their failures were kept out of the fit for that reason. Simulating each one from delivery is a fair test: {p['predicted']:.0f} failures predicted ({p['lo']:.0f} to {p['hi']:.0f}), {p['observed']} happened; {p['road_pred']:.0f} on the road predicted, {p['road_obs']} happened.")
    k.table(["Tractor miles", "Predicted", "Happened"], [[f"{int(r.from_mi):,} to {int(r.to_mi):,}", r.predicted, r.observed] for r in p["bands"].itertuples()], [None, n0, n0])
    k.head("3. Does anything else change pump life?"); k.table(["Comparison (failure rate ratio)", "Ratio", "Low (95%)", "High (95%)", "p-value"], [list(r)[1:] for r in R["checks"].itertuples()], [None, n2, n2, n2, "0.000"]); k.text("Nothing here is strong enough to change the rule. Reman on E15 engines may be worse still.")
    k.r += 1; k.head("4. Who is in the fit"); al = R["alt"]; k.table(["Fit", "Pumps", "Failures", "Shape", "OTR half-life, mi", "REG half-life, mi", "LOC half-life, mi"], [[str(r.fit).replace("WRONG: treat", "For contrast, not used: treat"), r.pumps, r.failures, r.shape, *[round(x, -3) for x in (r.OTR_median, r.REG_median, r.LOC_median)]] for r in al.itertuples()], [None, n0, n0, n2, n0, n0, n0])

    # ---------- all tractors ----------
    w = Sheet(wb, "All tractors", f"Every tractor in service on {D['asof']:%m/%d/%Y} and the pump on it", "Use this to look up pump miles at any C service. Miles are life-to-date, with lost ECM miles added back.", (9, 22, 8, 10, 8, 10, 13, 12, 12, 13, 14, 14, 15, 13, 20, 34)); h = w.r; on = {r.i: r.month for r in Lx.itertuples()}
    w.table(["Unit no.", "VIN", "Engine", "In service", "Duty", "Home shop", "Tractor miles", "Miles a day", "Next C due at", "Pump type", "Pump installed", "Miles on pump", "Dash reads low by", "Pump WO", "Chance of pump road breakdown in FY27", "FY27 plan"],
            [[r.unit_no, r.vin, r.engine, r.in_service, r.duty, r.domicile, round(r.odo, -2), r.mi_day, r.next_c, {"ORIGINAL": "Factory", "NEW": "New OEM", "REMAN": "Reman"}[r.pump_type], None if r.history == "UNKNOWN" else r.install_date, round(r.pump_mi, -2), r.dash_low_by or None, r.install_wo or None, r.p_road_fy,
              f"Scheduled, {mo[on[r.Index]]:%b %Y}" if r.Index in on else "Reserve" if r.Index in set(Rv.i) else "Pump before 07/2020 unknown" if r.history == "UNKNOWN" else None] for r in U.itertuples()],
            ["0", None, None, dt, None, None, n0, n0, n0, None, dt, n0, n0, None, pc, None]); w.freeze(f"B{h+1}", f"A{h}:P{h+len(U)}")

    # ---------- assumptions ----------
    y = Sheet(wb, "Method and assumptions", "How the numbers were built", None, (150,)); ih = ev[ev.reason.isin(["CM", "WA"])]
    for t in [f"Pump changes were found by part number: {len(ev):,} of them, including {int((ev.wo_no.isin(D['wo'][D['wo'].part_no.isin(C.NEW_OEM+C.REMAN) & ~D['wo'].assy_code.eq('042-WP')].wo_no)).sum())} filed under another assembly code. Booster pumps, flange reseals and core charges are not pump changes. A reversal and repost count once.",
              f"A failure is a change on reason BD, UR or PF. Campaign and while-apart changes ({len(ih)}) took out good pumps, so they end the pump's record without a failure.",
              f"A road breakdown is a BD repair by a vendor, or a unit towed in and repaired by us. {D['tow_total']} tow or roadside orders were matched to our repair order, so each counts once. Four more repairs say the unit came in on a hook but the tow bill has not posted; they count as road.",
              "Unit numbers get reused. Every record was tied to the VIN in service on its date.",
              f"{odo.ecm_wo} tractors had an ECM swap and {len(odo.resets)} restarted from zero. The lost miles were added back and the result agrees with the title odometer on disposed units. Keyed work order odometers were not used for pump miles.",
              f"Vendor work orders take up to {C.MAX_LAG} days to post, so the fit stops at {cut:%m/%d/%Y}. The forecast allows for about {U.p_unseen.sum():.0f} road pump changes since then that we cannot see yet.",
              f"Tractors with more than {C.MAX_OPEN_MI:,} miles on 07/01/2020 have unknown pump history and are out of the fit until their first recorded change. The {len(R4['post'])} still in service without one are handled as a range of possible pump ages.",
              "Original pumps on the campaign 23-118 tractors are out of the fit. Their replacements are in.",
              "Duty is what the tractor was running at the time, from the duty file, not today's duty.",
              "Trade is at 600,000 miles for every tractor (FIN-2025-41). No pump has yet run past about 516,000 miles in the fit, so costs in the last 100,000 miles lean on the fitted curve.",
              f"As we are: no schedule, and reman goes in {R3['reman_share']:.0%} of in-house repairs, as in the last 12 months. With the plan: new OEM only, {C.SLOTS_PER_MONTH} planned jobs a month from {fy0:%B} {fy0.day}, reserves filling any gap.",
              "The list picks the visits that save the most money over each tractor's remaining life, given the monthly limit. Dates assume the last 12 months' miles a day continue.",
              "The 25 a month is for all three shops together. The list does not cap any one shop.",
              "Work order dates, unit master and duty file are taken as correct. Dollars are not discounted."]:
        y.ws.cell(y.r, 1, t).alignment = Alignment(wrap_text=True, vertical="top"); y.ws.row_dimensions[y.r].height = 34 if len(t) > 150 else 18; y.r += 1

    # ---------- summary ----------
    s0.head("The answer"); s0.table(["Question", "Answer"], [["Change pumps on a schedule at C services?", "Yes"], ["OTR: at how many pump miles", C.RULE["OTR"]], ["REG: at how many pump miles", C.RULE["REG"]], ["LOC: at how many pump miles", C.RULE["LOC"]], ["At the 500,000 C: only if the pump has at least", 250_000], ["At the 550,000 C: only if the pump has at least", 300_000], ["Keep fitting reman?", "No"]], [None, n0])
    ff = f"'{fy} forecast'!"; s0.head(f"{fy}, tractors owned today")
    for lab_, cols_ in (("As we are", "BCD"), ("With the plan", "EFGH")):
        s0.table([lab_, "Expected", "Low", "High"] + (["Change"] if len(cols_) == 4 else []), [[t_] + [f"={ff}{c_}{r_}" for c_ in cols_] for t_, r_ in (("Pump road breakdowns", hf), ("Road breakdown cost", hf + 4), ("All pump costs", hf + 7), ("   of which cash (no out-of-service charge)", hf + 8))], [None] + [None] * 4)
        for j in range(2, 6):
            for i_, nf in ((5, n0), (4, usd), (3, usd), (2, usd)): s0.ws.cell(s0.r - i_, j).number_format = nf
    s0.text("Low and high are 95% ranges."); s0.r += 1; s0.head("Long run, cost a year"); lr_ = ld.set_index("policy").cost_year; s0.table(["", "Dollars a year"], [["As we are", lr_.iloc[0]], ["Recommended rule", lr_.iloc[-1]]], [None, usd]); s0.head("Sheets")
    for a, b in [("Unit list", "300 tractors by month, who goes first"), ("Reserves", "Who steps in"), (f"{fy} forecast", "Counts, ranges, dollars, by month"), ("Mileage comparison", "Cost by interval and duty, shop load, what-ifs"), ("Model results", "Pump life by duty"), ("Reman vs new", "Failure and cost"), ("Checks", "Back-tests and other factors"), ("Costs", "Cost inputs"), ("All tractors", "Pump on every tractor today"), ("Method and assumptions", "How it was built")]:
        x = s0.ws.cell(s0.r, 1, a); x.hyperlink = f"#'{a}'!A1"; x.font = Font(color="1F4FBF", underline="single"); s0.ws.cell(s0.r, 2, b); s0.r += 1
    order = ["Summary", "Unit list", "Reserves", f"{fy} forecast", "Mileage comparison", "Model results", "Reman vs new", "Checks", "Costs", "All tractors", "Method and assumptions"]; wb._sheets = [wb[n_] for n_ in order]
    for ws in wb: ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    dest = os.path.join(out, "pump_analysis.xlsx"); wb.save(dest)
    if shutil.which("soffice"):                           # store calculated values so previewers show the dollars (optional)
        with tempfile.TemporaryDirectory() as td:
            subprocess.run(["soffice", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", td, dest], capture_output=True)
            if os.path.exists(os.path.join(td, "pump_analysis.xlsx")): shutil.copy(os.path.join(td, "pump_analysis.xlsx"), dest)
    d_ = A[0] - Bq[0]
    print("step 6: workbook done; reserves", len(Rv), Rv.i.nunique(), "res saving", Rv.drop_duplicates("i").saving.sum(), "avoid", d_.mean(), q(d_), "due tractors", X[X.due].i.nunique(), "list saving", Lx.saving.sum(), "hook no tow", int(((ev.reason == "UR") & ev.road & (ev.tow_wo == "")).sum()), [(u_, int(U.index[U.unit_no == u_][0]) in on, int(U.index[U.unit_no == u_][0]) in set(Rv.i)) for u_ in (5257, 5280)], bt)
