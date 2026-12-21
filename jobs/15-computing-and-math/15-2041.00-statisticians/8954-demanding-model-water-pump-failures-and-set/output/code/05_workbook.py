"""Step 5. The Excel workbook."""
import json, numpy as np, pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
import config as C
import pumplib as P

W = C.WORK
M, R, log = (json.load(open(W / f)) for f in ("model.json", "policy.json", "log.json"))
pol, dec, rem, fl, vals, when, pmi = (pd.read_pickle(W / f"{n}.pkl") for n in ("policy", "decision", "reman", "fleet", "vals", "when", "pmi"))
g_ = pd.read_pickle(W / "installs.pkl"); cut_ = pd.Timestamp(log["cutoff"])
LAST12 = int(((g_["mode"] == "ROAD") & (g_.fail_date > cut_ - pd.DateOffset(years=1)) & (g_.fail_date <= cut_)).sum())
u_ = pd.read_pickle(W / "trucks.pkl"); TRADED12 = int(((u_.disp_reason == "TRADE") & (u_.disp_date > cut_ - pd.DateOffset(years=1)) & (u_.disp_date <= cut_)).sum())
DN = {"OTR": "Over the road", "REG": "Regional", "LOC": "Local", "FLEET": "Fleet mix"}
wb = Workbook(); wb.remove(wb.active)
HEAD = PatternFill("solid", fgColor="1F3A5F"); BAND = PatternFill("solid", fgColor="E3F1EF"); thin = Side(style="thin", color="D0D4DA")
INT, ONE, USD, PCT, TWO = "#,##0", "#,##0.0", '"$"#,##0;[Red]-"$"#,##0', "0%", "0.00"


def sheet(name, title, sub, widths):
    ws = wb.create_sheet(name); ws.sheet_view.showGridLines = False
    ws["A1"] = title; ws["A1"].font = Font(name='Calibri', size=15, bold=True, color="1F3A5F"); ws["A2"] = sub; ws["A2"].font = Font(name='Calibri', color="555555")
    for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws


def head(ws, r, cols, h=32):
    for i, c in enumerate(cols, 1):
        x = ws.cell(r, i, c); x.font = Font(name='Calibri', bold=True, color="FFFFFF"); x.fill = HEAD; x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 1 else "center")
    ws.row_dimensions[r].height = h


def row(ws, r, v, fmt=None, bold=False, fill=None):
    for i, c in enumerate(v, 1):
        if isinstance(c, float) and np.isnan(c): c = None
        x = ws.cell(r, i, c); x.border = Border(bottom=thin)
        if fmt and i <= len(fmt) and fmt[i-1]: x.number_format = fmt[i-1]
        x.font = Font(name="Calibri", size=11)
        if bold: x.font = Font(name='Calibri', bold=True)
        if fill: x.fill = fill
        if isinstance(c, str) and not c.startswith("="): x.alignment = Alignment(wrap_text=len(c) > 24, vertical="top", horizontal="center" if i > 1 and (len(c) <= 4 or (len(c) == 17 and c.startswith("1H"))) else None)
        elif not isinstance(c, str): x.alignment = Alignment(vertical="top")


def section(ws, r, t):
    ws.cell(r, 1, t).font = Font(name='Calibri', bold=True, size=12, color="1F3A5F")


def para(ws, r, t, span, h=None):
    ws.cell(r, 1, t).alignment = Alignment(wrap_text=True, vertical="top"); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=span)
    width = sum(ws.column_dimensions[L(i)].width for i in range(1, span + 1))
    ws.row_dimensions[r].height = h or 15.5 * int(np.ceil(len(t) / (width * 1.02)))


fc, df = R["fc"], R["diff"]
# ============ FY27 forecast (first, for the dollars)
ws = sheet("FY27 forecast", "FY27 forecast: pump failures and dollars", "April 1, 2026 to March 31, 2027, the 1,431 tractors owned on March 6, 2026. Trade at 600,000 miles.", [50, 15, 13, 13, 15, 13, 13, 15, 13, 13])
head(ws, 4, ["", "Carry on as we are", "Low", "High", "Recommended plan", "Low", "High", "Difference", "Low", "High"])
A, B, D = fc["carry_on"], fc["recommended"], df["recommended"]
NA = [None] * 3
row(ws, 5, ["Road breakdowns, coolant pump"] + A["road"] + B["road"] + ["=E5-B5"] + D["road"][1:], [None] + [ONE, INT, INT] * 3, True, BAND)
row(ws, 6, ["Failures caught in our shops"] + A["shop"] + B["shop"] + ["=E6-B6"] + D["shop"][1:], [None] + [ONE, INT, INT] * 3)
row(ws, 7, ["   of which repaired with a reman pump"] + A["reman_shop"] + B["reman_shop"] + ["=E7-B7"], [None] + [ONE, INT, INT] * 3)
row(ws, 8, ["Planned changes at a C service"] + A["planned"] + B["planned"] + ["=E8-B8"], [None] + [ONE, INT, INT] * 3)
row(ws, 10, ["Road breakdown cost", "=B5*Costs!E15", A["cost_road"][1], A["cost_road"][2], "=E5*Costs!E15", B["cost_road"][1], B["cost_road"][2], "=E10-B10"], [None] + [USD] * 9)
row(ws, 11, ["Shop repair cost", "=B6*Costs!D15-B7*Costs!B19", A["cost_shop"][1], A["cost_shop"][2], "=E6*Costs!D15-E7*Costs!B19", B["cost_shop"][1], B["cost_shop"][2], "=E11-B11"], [None] + [USD] * 9)
row(ws, 12, ["Planned change cost", "=B8*Costs!B15", A["cost_planned"][1], A["cost_planned"][2], "=E8*Costs!B15", B["cost_planned"][1], B["cost_planned"][2], "=E12-B12"], [None] + [USD] * 9)
row(ws, 13, ["Total pump cost, fully loaded", "=SUM(B10:B12)", A["cost_total"][1], A["cost_total"][2], "=SUM(E10:E12)", B["cost_total"][1], B["cost_total"][2], "=E13-B13"] + D["cost_total"][1:], [None] + [USD] * 9, True, BAND)
row(ws, 14, ["   of which contribution lost while out of service", "=B5*Costs!E12+B6*Costs!D12", A["lost_margin"][1], A["lost_margin"][2], "=E5*Costs!E12+E6*Costs!D12", B["lost_margin"][1], B["lost_margin"][2], "=E14-B14"], [None] + [USD] * 9)
row(ws, 15, ["   of which cash spent", "=B13-B14", A["cash"][1], A["cash"][2], "=E13-E14", B["cash"][1], B["cash"][2], "=E15-B15"] + D["cash"][1:], [None] + [USD] * 9, True)
r = 17
for t in ("Low and High are the 2.5th and 97.5th percentiles of 3,000 simulated years. They cover chance and uncertainty in the pump-life curves. They do not cover a change in fleet size, trade policy or cost rates. Lows and highs of separate lines do not add.",
          f"Why carry-on ({A['road'][0]:.0f}) is above last year: in the 12 months to October 2025 the ledger shows {LAST12} pump road breakdowns on every tractor we ran. In that year {TRADED12} worn tractors were traded and new ones came in. In FY27 only about {A['traded'][0]:.0f} of today's tractors reach 600,000 miles, so the same trucks keep running on older pumps. Tractors bought after March 6 are not in the number.",
          f"Planned changes come to {B['planned'][0]:.0f}, not 300, because some listed tractors lose their pump before their C service. A standby truck takes the slot when one is due that month.",
          f"The {R['scheduled']} planned changes are worth about ${R['plan_value']:,.0f} net from the day of the change through to trade, about ${R['plan_value']/R['scheduled']:,.0f} each, against leaving those pumps alone this year. Most of that falls after FY27."):
    para(ws, r, t, 10); r += 1
r += 1; section(ws, r, "Other cases run the same way"); r += 1
head(ws, r, ["Case", "Road breakdowns", "Low", "High", "Planned changes", "", "", "Total cost", "Low", "High"]); r += 1
for n, t in (("carry_on", "Carry on as we are"), ("new_only", "Stop fitting reman, no planned changes"), ("recommended", "Plan: 25 a month, new pumps only"), ("slots_50", "Same plan with 50 slots a month")):
    z = fc[n]; row(ws, r, [t] + z["road"] + [z["planned"][0], None, None] + z["cost_total"], [None, ONE, INT, INT, INT, None, None, USD, USD, USD]); r += 1
r += 1; section(ws, r, "Expected road breakdowns by duty today and by home shop"); r += 1
head(ws, r, ["Group", "Tractors", "", "", "Carry on", "", "", "Plan", "", ""]); r += 1
for lab, g in [(DN[d], fl[fl.duty == d]) for d in P.DUTIES] + [({"NSH": "Nashville", "ATL": "Atlanta", "DAL": "Dallas"}[s], fl[fl.domicile == s]) for s in ("NSH", "ATL", "DAL")]:
    row(ws, r, [lab, len(g), None, None, g.road_carry_on.sum(), None, None, g.road_recommended.sum()], [None, INT, None, None, ONE, None, None, ONE]); r += 1

# ============ mileage comparison
ws = sheet("Mileage comparison", "At what mileage should we change a pump?", "Expected cost per tractor, new to a 600,000-mile trade. Rule: change at the first C service with 200,000 or more miles on the pump, any duty. At the 550,000 C, only if it has 300,000 or more.", [17, 17, 13, 12, 12, 14, 14, 14, 13, 13, 13])
r = 4
cols = ["Duty", "Change at (pump miles)", "Road breakdowns", "Shop failures", "Planned changes", "Cost per tractor", "Low", "High", "Saving vs run to failure", "Low", "High"]
for d in ("FLEET", "OTR", "REG", "LOC"):
    section(ws, r, DN[d] + (f" ({R['weights']['OTR']:.0%} over-the-road, {R['weights']['REG']:.0%} regional, {R['weights']['LOC']:.0%} local miles)" if d == "FLEET" else ", held in that duty for life")); r += 1
    head(ws, r, cols); r += 1
    first = r + 1
    for t in pol[(pol.trade_mi == C.TRADE_MI) & (pol.duty == d) & (pol.rule_mi.isna() | (pol.rule_mi < 550_000))].itertuples():
        b = t.rule_mi == C.RULE_MI
        base = r if pd.isna(t.rule_mi) else base
        row(ws, r, [DN[d], "Run to failure" if pd.isna(t.rule_mi) else int(t.rule_mi), t.road, t.shop, t.planned,
                    f"=C{r}*Costs!$E$15+D{r}*Costs!$D$15+E{r}*Costs!$B$15", t.cost_lo, t.cost_hi, f"=F${base}-F{r}", t.saving_lo, t.saving_hi],
            [None, INT, "0.000", "0.000", "0.000"] + [USD] * 6, b, BAND if b else None); r += 1
    r += 1
para(ws, r, "All failures are priced with a new pump. Low and High are 95% ranges from 200 draws of the pump-life curves and road shares. 200,000 miles was the cheapest in every draw, for every duty.", 11); r += 2
section(ws, r, "Does the answer hold if the assumptions change? Cheapest mileage under each"); r += 1
head(ws, r, ["Case", "", "", "", "", "Fleet mix", "Over the road", "Regional", "Local", "Saving at 200,000", ""]); r += 1
for n, z in R["sens"].items():
    row(ws, r, [n, None, None, None, None, z["FLEET"], z["OTR"], z["REG"], z["LOC"], z["saving_at_200k"]], [None] * 5 + [INT] * 4 + [USD]); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5); r += 1
para(ws, r, "Saving is per tractor over its life for the fleet mix, 200,000-mile rule against run to failure, under that case's assumptions.", 11); r += 2
section(ws, r, "For the shops: lowest pump mileage at which a change pays, by odometer at the C service"); r += 1
head(ws, r, ["Odometer at C", "Over the road", "Regional", "Local"]); r += 1
for x in sorted(dec.odometer.unique()):
    if x < 200_000: continue
    z = dec[dec.odometer == x].set_index("duty").change_if_pump_mi_at_least; row(ws, r, [int(x)] + [z[d] for d in P.DUTIES], [INT] * 4); r += 1
para(ws, r, "Finer than the simple rule. Changing a pump that is already reman, before it fails, never pays in this model: its failure rate does not rise with miles as far as we can see.", 11)

# ============ unit list
fl["est_date"] = (C.PROGRAM_START + pd.to_timedelta(np.maximum(0, (fl.plan_c - fl.odo_start) / fl.pace), unit="D")).dt.normalize()
U = fl[fl.plan_month >= 0].sort_values(["plan_month", "value"], ascending=[True, False]).reset_index(drop=True)
assert len(U) == 300 and U.unit_no.is_unique
U["overall"] = U.value.rank(ascending=False).astype(int)
ws = sheet("Unit list year 1", "Who goes first: 300 planned pump changes, April 2026 to March 2027", "25 a month, done while the truck is in for its C service. Work down the list. Fit a new pump. If the pump was changed since March 6, skip the truck and use the Standby sheet.",
           [7, 11, 8, 9, 9, 8, 11, 12, 12, 12, 12, 13, 13, 24, 78])
head(ws, 4, ["Order", "Month", "Unit", "Home shop", "Duty", "Engine", "Odometer 3/6/26", "C service due at", "About when", "Pump miles 3/6/26", "Pump miles at C", "Chance it fails in FY27 if left", "Saving from the change", "VIN", "Note"], 48)
def note(t):
    n = []
    if not t.install_known: n.append("Pump age not on record; miles are since July 2020 at least")
    if t.unposted_p > .05: n.append("Check for an unposted road invoice")
    return "; ".join(n) or None
for i, t in enumerate(U.itertuples(), 1):
    row(ws, 4 + i, [i, (C.PROGRAM_START + pd.DateOffset(months=int(t.plan_month))).to_pydatetime(), t.unit_no, t.domicile, t.duty, t.engine, int(t.truck_mi_end), int(t.plan_c), t.est_date.to_pydatetime(),
                    int(t.pump_miles), int(round(t.plan_pump_mi)), t.pf_year, t.value, t.vin, note(t)], [None, "mmm yyyy", "0", None, None, None, INT, INT, "mmm d", INT, INT, PCT, USD, None, None], fill=BAND if int(t.plan_month) % 2 == 0 else None)
ws.freeze_panes = "D5"; ws.auto_filter.ref = f"A4:O{4+len(U)}"; ws.print_title_rows = "4:4"
U[["unit_no", "vin", "plan_month", "plan_c", "value"]].to_pickle(W / "unit_list.pkl")

# ============ standby
S = []
for j in np.where(fl.plan_month < 0)[0]:
    v = vals.iloc[j].values; ok = v > 0
    if ok.any():
        m = int(np.argmax(v)); S.append((j, m, v[m], ", ".join((C.PROGRAM_START + pd.DateOffset(months=int(when.iloc[j, q]))).strftime("%b") for q in np.where(ok)[0])))
S = sorted(S, key=lambda z: -z[2]); n_stand = len(S)
ws = sheet("Standby", "Standby trucks: use when a slot opens up", f"The best 150 of {n_stand} other tractors where a planned change also pays this year. Take the highest one whose C service falls in the month.", [7, 9, 10, 9, 9, 13, 18, 14, 14, 24])
head(ws, 4, ["Rank", "Unit", "Home shop", "Duty", "Engine", "Odometer 3/6/26", "C service month(s)", "Pump miles 3/6/26", "Saving from the change", "VIN"], 34)
for i, (j, m, v, mo) in enumerate(S[:150], 1):
    t = fl.iloc[j]; row(ws, 4 + i, [i, int(t.unit_no), t.domicile, t.duty, t.engine, int(t.truck_mi_end), mo, int(t.pump_miles), float(v), t.vin], [None, "0", None, None, None, INT, None, INT, USD])
ws.freeze_panes = "C5"; ws.print_title_rows = "4:4"
# ============ before April
mc = fl[fl.march_c.notna() & (fl.supply == "NEW")].copy()
mc["dt"] = (C.EXTRACT + pd.to_timedelta(np.maximum(0, (mc.march_c - mc.truck_mi_end) / mc.pace), unit="D")).dt.normalize()
mc = mc[(np.round((mc.pump_miles + np.maximum(mc.march_c - mc.truck_mi_end, 0)) / 5000) * 5000 >= np.where(mc.march_c > C.LAST_SWAP_ODO, C.LATE_RULE_MI, C.RULE_MI))]
mc = mc[mc.march_c < C.TRADE_MI].sort_values("pump_miles", ascending=False)
onlist = set(U.unit_no)
ws = sheet("Due before April", "C services due before the program opens", f"{len(mc)} tractors that meet the rule reach a C service between March 6 and March 31. Some may be done by now. Any the shops can still take early are worth doing; none are counted in the forecast.", [9, 11, 9, 9, 14, 15, 13, 15, 24, 24])
head(ws, 4, ["Unit", "Home shop", "Duty", "Engine", "Odometer 3/6/26", "C service due at", "About when", "Pump miles 3/6/26", "Also on the year 1 list, at its next C", "VIN"], 34)
for i, t in enumerate(mc.itertuples(), 1):
    row(ws, 4 + i, [t.unit_no, t.domicile, t.duty, t.engine, int(t.truck_mi_end), int(t.march_c), "Now" if t.march_c <= t.truck_mi_end else t.dt.to_pydatetime(), int(t.pump_miles), "Yes" if t.unit_no in onlist else "No", t.vin], ["0", None, None, None, INT, INT, "mmm d", INT])
ws.freeze_panes = "B5"

# ============ reman
ws = sheet("Reman vs new", "Reman or new at the next repair?", "Replacement pumps fitted since reman was first stocked in June 2022, followed to October 31, 2025.", [44, 14, 14, 14, 14, 16, 16, 14])
head(ws, 4, ["Supply", "Pumps fitted", "Failures", "Miles run (millions)", "Failures per million miles", "Failed in first 100,000 miles", "Pumps past 200,000 miles", "Longest run (miles)"], 48)
for i, z in enumerate(M["reman_compare"]):
    row(ws, 5 + i, ["New" if z["supply"] == "NEW" else "Reman", z["pumps"], z["failures"], z["miles_m"], f"=C{5+i}/D{5+i}", z["fail_first_100k"], z["reached_200k"], z["max_miles"]], [None, INT, INT, ONE, TWO, INT, INT, INT])
r = 8; section(ws, r, "Same comparison inside each duty: first 100,000 miles of every replacement pump since July 2020"); r += 1
head(ws, r, ["Duty", "New: failures", "New: miles (millions)", "New: per million", "Reman: failures", "Reman: miles (millions)", "Reman: per million"]); r += 1
E = pd.DataFrame(M["reman_early"])
for d in P.DUTIES:
    n_, m_ = (E[(E.duty == d) & (E.supply == s)].iloc[0] for s in ("NEW", "REMAN")); row(ws, r, [DN[d], n_.failures, n_.miles_m, f"=B{r}/C{r}", m_.failures, m_.miles_m, f"=E{r}/F{r}"], [None, INT, ONE, TWO, INT, ONE, TWO]); r += 1
r += 1; section(ws, r, "Net gain from fitting new at a shop repair, through to trade, after paying $274 more for the pump"); r += 1
head(ws, r, ["Truck odometer at the repair", "Over the road", "Regional", "Local"]); r += 1
for x in sorted(rem.odometer.unique()):
    z = rem[rem.odometer == x].set_index("duty").net_gain_from_new; row(ws, r, [int(x)] + [z[d] for d in P.DUTIES], [INT] + [USD] * 3); ws.cell(r, 1).alignment = Alignment(horizontal="left"); r += 1
g3 = R["gain_rep"]; r += 1
for t in (f"Averaged over the {R['n_rep']} pump repairs our shops made in the last two years, new would have been ahead by ${g3[0]:,.0f} a repair (95% range ${g3[1]:,.0f} to ${g3[2]:,.0f}). This assumes the 200,000-mile program is running.",
          "The gain is close to zero in the last 50,000 miles before trade, so leftover reman stock can go there.",
          f"If we keep running pumps to failure, the dollars are nearly a wash over a 600,000-mile life (reman costs ${R['rtf_reman']['OTR']:,.0f} more over the road, ${R['rtf_reman']['REG']:,.0f} regional, and about the same local). Reman fails early but shows no wear-out so far, while new pumps wear out. Only 26 reman pumps have passed 200,000 miles, so that flat rate is unproven beyond there.",
          f"Reman pumps already on trucks ({int((fl.supply=='REMAN').sum())} today) should stay until they fail. Their risk does not climb with miles, so changing one early costs more than it saves."):
    para(ws, r, t, 8); r += 1

# ============ model results
ws = sheet("Model results", "Pump-life model", "Weibull life in wear miles, fitted by maximum likelihood; ranges allow for repeat pumps on the same truck.", [58, 16, 14, 14, 14, 14, 14, 14])
th, se = np.array(M["theta"]), np.sqrt(np.diag(M["cov"])); rng = np.random.default_rng(1); T = rng.multivariate_normal(th, M["cov"], 20000); kn = np.array(M["theta_known"])
eta = lambda t, d: 1e5 * np.exp(-t[..., 1] / np.exp(t[..., 0])) / (np.exp(t[..., 3]) if d == "REG" else np.exp(t[..., 2]) if d == "LOC" else 1)
Q = [("New pump: shape (1 = no wear-out, above 1 = wears out)", lambda t: np.exp(t[..., 0]), TWO), ("Wear factor, regional mile vs over-the-road mile", lambda t: np.exp(t[..., 3]), TWO), ("Wear factor, local mile vs over-the-road mile", lambda t: np.exp(t[..., 2]), TWO)] + \
    [(f"New pump: miles by which 63% have failed, {DN[d].lower()}", lambda t, d=d: eta(t, d), INT) for d in P.DUTIES] + \
    [("Reman pump: shape", lambda t: np.exp(t[..., 4]), TWO), ("Reman pump: failures per million over-the-road miles at 100,000 miles", lambda t: 10 * np.exp(t[..., 5] + t[..., 4]), TWO)]
head(ws, 4, ["Quantity", "Estimate", "Low", "High", "Visible installs only"])
r = 5
for n, f_, fm in Q:
    z = f_(T); row(ws, r, [n, float(f_(th)), float(np.percentile(z, 2.5)), float(np.percentile(z, 97.5)), float(f_(kn))], [None, fm, fm, fm, fm]); r += 1
row(ws, r, ["Fitted parameters (log shape, constant, log local, log regional, log reman shape, reman constant)", ", ".join(f"{z:.4f}" for z in th)]); ws.cell(r, 2).alignment = Alignment(wrap_text=False); ws.row_dimensions[r].height = 31; r += 2
section(ws, r, "Share of pumps failed by mileage"); r += 1
sv = pd.read_pickle(W / "surv.pkl"); head(ws, r, ["Pump miles", "New, over the road", "New, regional", "New, local", "Reman, over the road", "Reman, regional", "Reman, local"]); r += 1
for x in range(50_000, 400_001, 50_000):
    z = sv[sv.miles == x].iloc[0]; row(ws, r, [x] + [z.get(f"{k}_{d}") for k in ("new", "reman") for d in P.DUTIES], [INT] + ["0.0%"] * 6); ws.cell(r, 1).alignment = Alignment(horizontal="left"); r += 1
r += 1; section(ws, r, "Share of failures that happen on the road"); r += 1; head(ws, r, ["Duty", "Road", "All failures", "Share"]); r += 1
for d in P.DUTIES: row(ws, r, [DN[d], M["share"][d][0], M["share"][d][1], f"=B{r}/C{r}"], [None, INT, INT, PCT]); r += 1
r += 1; section(ws, r, "Things that could have mattered, tested one at a time (failure-rate ratio; 1.00 = no difference)"); r += 1; head(ws, r, ["Comparison", "Ratio", "Low", "High", "Failures, first group", "Failures, second group"]); r += 1
for n, z in M["factors"].items(): row(ws, r, [n] + z, [None, TWO, TWO, TWO, INT, INT]); r += 1
para(ws, r, "None is clearly different from 1, so none is in the model. Every range includes 1.00.", 8); r += 2
section(ws, r, "Back-test: model fitted on data up to the start date only"); r += 1; head(ws, r, ["Year", "Tractors", "Road forecast", "Low", "High", "Road actual", "Shop forecast", "Shop actual"]); r += 1; r0 = r
for z in M["backtest"]: row(ws, r, [f"{z['start']} to {z['end']}", z["tractors"]] + z["road_pred"] + [z["road_actual"], z["shop_pred"][0], z["shop_actual"]], [None, INT, ONE, INT, INT, INT, ONE, INT]); r += 1
row(ws, r, ["Three years", None, f"=SUM(C{r0}:C{r-1})", None, None, f"=SUM(F{r0}:F{r-1})", f"=SUM(G{r0}:G{r-1})", f"=SUM(H{r0}:H{r-1})"], [None, INT, ONE, INT, INT, INT, ONE, INT], True); r += 1
bt = M["backtest"]; pr, ac = sum(z["road_pred"][0] for z in bt), sum(z["road_actual"] for z in bt)
para(ws, r, f"Every year fell inside its range. The forecasts ran {pr/ac-1:.0%} high in total on road breakdowns, which is within chance; no correction was made. Covers tractors owned at the start of each year.", 8); r += 2
section(ws, r, "Trucks from before July 2020"); r += 1
para(ws, r, f"We cannot see whether a tractor that came over from the old system still had its first pump. The model treats that age as unknown and averages over the possibilities. Checked against trucks bought since, both groups follow the same curve (chi-square {M['tests'][0][1]:.1f} on 4 df, p = {M['tests'][0][3]:.2f}). Treating those pumps as original instead would give a flatter wear-out curve (shape {M['naive_beta']:.1f} instead of {np.exp(th[0]):.1f}).", 8)

# ============ costs
ws = sheet("Costs", "Cost per event, FY27 rates", "From B. Sullivan's sheet, rev. 02/20/2026, new OEM pump, core returned. Other sheets read this one.", [46, 18, 18, 20, 20])
head(ws, 4, ["Line", "Planned, during a C service", "Planned, stand-alone visit", "Caught in our shop", "Road breakdown"], 34)
for i, v in enumerate([["Pump, new OEM, net of core", 612, 612, 612, 745], ["Gaskets and coolant", 74, 96, 118, 142], ["Labor hours", 2.4, 3.6, 4.2, 5.1], ["Labor $", "=B7*$B$17", "=C7*$B$17", "=D7*$B$17", "=E7*$B$18"],
                       ["Tow, driver layover, late load", 0, 0, 0, "=1240+E11*150+310"], ["Cash cost", "=B5+B6+B8+B9", "=C5+C6+C8+C9", "=D5+D6+D8+D9", "=E5+E6+E8+E9"], ["Days out of service", 0, .8, .6, 1.9],
                       ["Contribution lost, at $780 a day", "=B11*780", "=C11*780", "=D11*780", "=E11*780"]]):
    row(ws, 5 + i, v, [None] + (["0.0"] * 4 if i in (2, 6) else [USD] * 4), i == 5)
row(ws, 15, ["Fully loaded cost per event", "=B10+B12", "=C10+C12", "=D10+D12", "=E10+E12"], [None] + [USD] * 4, True, BAND)
row(ws, 17, ["Shop labor, $/hr", 124], [None, USD]); row(ws, 18, ["Vendor labor, $/hr", 189], [None, USD]); row(ws, 19, ["Saving if a reman goes in at a shop repair", 274], [None, USD])
para(ws, 21, "Change a rate here and the averages on the FY27 forecast and Mileage comparison sheets follow. The ranges, the cheapest mileage and the unit list do not; rerun the code for those.", 5)
para(ws, 22, "A road breakdown towed to our terminal is priced at the full road cost, per the sheet's note, whichever pump went in.", 5)

# ============ notes
ws = sheet("Data and assumptions", "What was done with the data, and what was assumed", "", [34, 12, 100])
head(ws, 4, ["Item", "Count", "What was done"]); r = 5
for z in [
    ("Tractors", log["trucks"], f"1,431 active and 1,374 disposed. {log['units_reused']} unit numbers have been used twice, so every record is tied to a VIN by date."),
    ("Pump installs", log["pump_installs"], f"Counted by part number, after netting {log['wo_with_reversal']} reversals and reposts. {log['installs_coded_off_042WP']} had the pump line coded outside 042-WP. Seal kits and the sleeper booster pump are not coolant pump changes."),
    ("Road breakdowns", log["road_total"], f"{log['road_coded_BD']} finished by the vendor, plus {log['road_finished_in_our_shop']} towed in and finished in our shops. Those {log['road_finished_in_our_shop']} are coded UR; {log['tow_wo_linked']} were matched to a vendor tow or diagnosis work order 1 to 4 days earlier and {log['towed_no_vendor_wo_yet']} recent ones say towed or engine hot and have no vendor paper yet."),
    ("Failures caught in our shops", log["shop_total"], "Reason PF, and UR with no sign of a road event."),
    ("Good pumps changed", log["campaign"] + log["while_apart"], f"{log['campaign']} campaign 23-118 and {log['while_apart']} while apart. Not counted as failures; the pump's miles up to then still count."),
    ("Invoice lag", log["lag_max"], f"Vendor work orders take {log['lag_median']:.0f} days to post at the median and up to {log['lag_max']}. The model stops at {pd.Timestamp(log['cutoff']):%B %d, %Y}, the last month end when the ledger is complete. About {R['unposted']:.0f} road pump changes since then are probably still unposted; the forecast allows for them truck by truck."),
    ("ECM changes", log["ecm_jobs"], f"{log['odometer_resets']} reset the odometer to zero. Old miles were added back. Stitched miles never exceed the title mileage at disposal."),
    ("Keyed odometers", log["keyed_odo_off_3000"], "Pump work orders whose typed odometer is more than 3,000 miles from telematics, including those after a reset. Pump miles come from telematics, not the typed figure."),
    ("Pumps in the model", log["pumps"], f"{log['failures_fit']:,} failures over {log['miles_fit']/1e6:,.0f} million miles. {log['pumps_known']:,} have an install date on record; the rest were on trucks when the system started."),
    ("Pump age unknown today", R["n_unknown"], "Active tractors from before July 2020 with no pump change on record. Age is averaged over the possibilities."),
    ("Trade", None, "All tractors leave at 600,000 miles (FIN-2025-41). No total losses assumed; they run about 1% of the fleet a year."),
    ("Pace and duty", None, "Each tractor keeps its last-12-month pace. Moves from over the road to regional and local continue at the past rate."),
    ("Carry on as we are", None, f"Run to failure. Our shops fit reman {R['reman_share']:.0%} of the time, as in the last two years; vendors fit new. About {R['own_shop_road']:.0%} of road breakdowns are towed in and finished by us."),
    ("Recommended plan", None, f"New pumps everywhere. 25 planned changes a month at C services. While-apart changes (about 13 a year) are left out of both cases."),
    ("Choosing the 300", None, f"{R['rule_met']} tractors meet the rule at a C service during the year. The list is the set of 300, at most 25 a month, with the largest total saving against leaving the pump alone this year. If slots stay scarce in later years, {R['overlap']:.0%} of the same trucks are still picked."),
    ("Steady need", None, f"Once running, the rule needs about {pol[(pol.trade_mi==C.TRADE_MI)&(pol.duty=='FLEET')&(pol.rule_mi==C.RULE_MI)].planned.iloc[0]*A['miles'][0]/C.TRADE_MI/12:.0f} changes a month at today's fleet miles, against 25 slots."),
    ("Home shop", None, "Taken from the unit master. The 25 a month is for the three shops together; the split by shop is not capped, so some months lean on one shop.")]:
    row(ws, r, list(z), [None, INT]); ws.cell(r, 2).alignment = Alignment(vertical="top", horizontal="center"); ws.row_dimensions[r].height = 15.5 * int(np.ceil(len(z[2]) / 98)); r += 1

wb.move_sheet("Unit list year 1", offset=-1)
wb.save(C.OUT / "coolant_pump_workbook.xlsx")
print("standby", n_stand, "mean of top 150", np.mean([s[2] for s in S[:150]]), "before april", len(mc), "of which on list", mc.unit_no.isin(onlist).sum(), [ws.title for ws in wb])

# store calculated values so previews that do not calculate still show numbers (needs LibreOffice; skipped if absent)
import shutil, subprocess, tempfile
if shutil.which("soffice"):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["soffice", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", tmp, str(C.OUT / "coolant_pump_workbook.xlsx")], check=True, capture_output=True)
        shutil.copy(f"{tmp}/coolant_pump_workbook.xlsx", C.OUT / "coolant_pump_workbook.xlsx")
