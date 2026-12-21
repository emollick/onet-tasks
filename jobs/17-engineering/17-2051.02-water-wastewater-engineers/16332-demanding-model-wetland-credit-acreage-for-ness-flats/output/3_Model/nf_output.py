"""nf_output.py - figures and the results workbook, from results/ and the raw files."""
import json, os
import numpy as np, pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
import nf_data as D, nf_model as M, nf_cases as C, nf_calibrate as K, nf_figures

RES = os.path.join(D.HERE, "results")
XLSX = os.path.join(D.HERE, "..", "2_Results_Workbook.xlsx") if os.path.basename(D.HERE) == "3_Model" else os.path.join(D.HERE, "Results_Workbook.xlsx")
rd = lambda n: os.path.join(RES, n)
HEAD, SUB = PatternFill("solid", fgColor="1F3864"), PatternFill("solid", fgColor="D9E2F3")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(top=thin, bottom=thin, left=thin, right=thin)
CASES = [("plugs", "(b) Plugs, Sheet C-101 Rev. B"), ("backfill", "(c) Complete backfill of A and B"), ("recommended", "Requested: A filled, B filled to Sta 22+00")]
EXTRA = [("plugs_lower", "C-101 without plugs B-3 and B-4"), ("A_only", "Lateral A filled, B left open"), ("fillB_1800", "Requested, B fill ends Sta 18+00"), ("fillB_2600", "Requested, B fill ends Sta 26+00"),
         ("piped_4000", "Requested plus piped reach to Sta 40+00"), ("piped_4600", "Requested plus piped reach to Sta 46+00"),
         ("plugs_JD9today", "(b) with JD-9 not repaired"), ("backfill_JD9today", "(c) with JD-9 not repaired"), ("recommended_JD9today", "Requested, JD-9 not repaired")]
CL = ["1 Re-establishment", "2 Rehabilitation", "3 Existing functioning wetland", "4 Not creditable"]

class Sheet:
    def __init__(self, wb, name, title, notes=(), widths=()):
        self.ws = wb.create_sheet(name); self.r = 1
        self.ws["A1"] = title; self.ws["A1"].font = Font(bold=True, size=13)
        for n in notes: self.r += 1; self.ws.cell(self.r, 1, n).font = Font(italic=True, color="444444")
        self.r += 2; self.ws.sheet_view.showGridLines = False
        for i, w in enumerate(widths): self.ws.column_dimensions[L(i + 1)].width = w
    def sub(self, t): self.ws.cell(self.r, 1, t).font = Font(bold=True, size=11); self.r += 1
    def table(self, cols, rows, fmt=None, bold_last=False, wrap=False):
        top = self.r
        for j, c in enumerate(cols):
            x = self.ws.cell(self.r, j + 1, c); x.font = Font(bold=True, color="FFFFFF"); x.fill = HEAD; x.border = BOX
            x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if j == 0 else "center")
        self.r += 1
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                if isinstance(v, (np.floating, np.integer)): v = v.item()
                if isinstance(v, float) and not np.isfinite(v): v = None
                x = self.ws.cell(self.r, j + 1, v); x.border = BOX
                f = (fmt[j] if j < len(fmt) else None) if isinstance(fmt, (list, tuple)) else fmt
                if f and (isinstance(v, (int, float)) or (isinstance(v, str) and v.startswith("="))): x.number_format = f
                x.alignment = Alignment(wrap_text=wrap, vertical="top")
                if bold_last and i == len(rows) - 1: x.font = Font(bold=True); x.fill = SUB
            self.r += 1
        self.r += 1
        return top + 1                                  # first data row

def longest(d):
    run = best = 0
    for v in d <= 1.0:
        run = run + 1 if v else 0; best = max(best, run)
    return best

def main():
    nf_figures.main()
    cal, acr, ver = (json.load(open(rd(n))) for n in ("calibration.json", "acres.json", "verify.json"))
    fit, flow, dur = pd.read_csv(rd("fit_by_well.csv"), index_col=0), pd.read_csv(rd("ditch_flow_check.csv"), index_col=0), pd.read_csv(rd("wells_duration_check.csv"))
    sens, ens, off = pd.read_csv(rd("sensitivity.csv")), pd.read_csv(rd("ensemble.csv")), pd.read_csv(rd("offsite_rise.csv"))
    z = np.load(rd("cases.npz")); names = list(z["names"]); W = D.sheet("Wells").set_index("Well")
    wb = Workbook(); wb.remove(wb.active); YR = list(range(1996, 2026))

    # ------------------------------------------------ Summary (formulas only)
    S = Sheet(wb, "Summary", "Ness Flats: acres and credits by class", ["Elevations NAVD 88 (ft), distances ft, areas acres.  Cells below are formulas on sheet Acres_by_ditch.",
        "With-project cases assume the county repairs Judicial Ditch 9 to its 1919 grade.  Existing conditions use the ditch as surveyed in 2025.",
        "Credits use unrounded acres (Class 1 x 1.0 + Class 2 x 0.5), then round to the nearest whole credit."], [44, 18, 18, 18, 18, 12, 16, 16])
    # ------------------------------------------------ Acres by ditch
    A = Sheet(wb, "Acres_by_ditch", "Acres and credits by class, by ditch and by case", ["Acres are model output (5-ft map cells).  Credits are formulas.  Each acre is assigned to its nearest ditch."], [46, 12, 16, 16, 16, 16, 12, 12])
    rowtot = {}
    for group, label in ((CASES, "Cases reported to the review team"), (EXTRA, "Other layouts and conditions run")):
        A.sub(label); rows = []; top = A.r + 1
        for key, nm in group:
            a = np.array(acr["cases"][key])
            for j, dn in enumerate(("Lateral A", "Lateral B", "JD-9")):
                r = top + len(rows); rows.append([nm, dn, *[round(float(v), 2) for v in a[:, j]], f"=SUM(C{r}:F{r})", f"=C{r}*1+D{r}*0.5"])
            r = top + len(rows); rowtot[key] = r
            rows.append([nm, "Total", *[f"=SUM({c}{r-3}:{c}{r-1})" for c in "CDEFGH"]])
        A.table(["Case", "Ditch", *CL, "Total acres", "Credits"], rows, "0.0")
        for r in [v for k, v in rowtot.items() if k in dict(group)]:
            for c in range(1, 9): A.ws.cell(r, c).font = Font(bold=True); A.ws.cell(r, c).fill = SUB
    A.sub("Existing conditions (2024-2025 ditches)"); ex = np.array(acr["existing"]); t = A.r + 1
    A.table(["Case", "Ditch", "Neither test met", "Technical standard only", "PS-1 met", "Total acres"], [["(a) Existing", dn, *ex[:, j].round(2).tolist(), f"=SUM(C{t+j}:E{t+j})"] for j, dn in enumerate(("Lateral A", "Lateral B", "JD-9"))]
            + [["(a) Existing", "Total", *[f"=SUM({c}{t}:{c}{t+2})" for c in "CDEF"]]], "0.0", True); et = t + 3
    S.sub("Existing conditions"); S.table(["", "Neither test met", "Technical standard only", "PS-1 met", "Total acres"], [["(a) Existing conditions", *[f"=Acres_by_ditch!{c}{et}" for c in "CDEF"]]], "0")
    S.sub("With project"); rows = []; t = S.r + 1
    for i, (k, nm) in enumerate(CASES):
        r = rowtot[k]; rows.append([nm, *[f"=Acres_by_ditch!{c}{r}" for c in "CDEFG"], f"=ROUND(Acres_by_ditch!H{r},0)", f"=Acres_by_ditch!H{r}"])
    S.table(["Case", *CL, "Total acres", "Credits (rounded)", "Credits (unrounded)"], rows, ["@", "0", "0", "0", "0", "0", "0", "0.0"])
    x_, y_, me = z["x"], z["y"], z["mean"]; ar = np.diff(z["ex"])[:, None] * np.diff(z["ey"])[None, :] / 43560
    ins = ((x_ > 0) & (x_ < D.SIDE))[:, None] & ((y_ > 0) & (y_ < D.SIDE))[None, :]; n0 = names.index("no_project")
    S.sub("Other totals used in the report"); ra = rowtot["recommended"]
    S.table(["Item", "Value"], [*[[f"Acres where the mean growing-season water table rises 0.1 ft or more: {nm}", float((ar * (ins & (me[..., n0] - me[..., names.index(k)] >= .1))).sum())] for k, nm in CASES],
        ["Requested layout: acres that change from failing to meeting PS-1", f"=Acres_by_ditch!C{ra}+Acres_by_ditch!D{ra}"], ["Requested layout without Lateral A: credits", f"=Acres_by_ditch!H{ra}-Acres_by_ditch!H{ra-3}"],
        ["Plugs on C-101: credits that depend on plugs B-3 and B-4", f"=Acres_by_ditch!H{rowtot['plugs']}-Acres_by_ditch!H{rowtot['plugs_lower']}"]], ["@", "0"], wrap=True)
    S.sub("Why cases (b) and (c) cannot be built as drawn")
    for tx in ("Plugs B-3 (crest 1274.48) and B-4 (1276.17) and any full fill of Lateral B stand above the normal water surface at the north line (1273.3).",
               "They back water onto the Hayes parcel and over its 8-inch tile outlet (invert 1273.66).  The sponsor has no flowage easement.  See sheets Offsite_rise and Backwater."):
        S.ws.cell(S.r, 1, tx); S.r += 1
    S.r += 1; S.sub("Prospectus, March 2023, for comparison"); S.table(["", "Re-establishment", "Rehabilitation", "Section", "Credits"], [["Prospectus Appendix D", 44.9, 595.1, 640.0, 342.5]], "0.0")

    # ------------------------------------------------ Inputs
    I = Sheet(wb, "Inputs", "Inputs the model was run with", ["Fitted values come from the 2024-2025 wells and ditch flows, starting from the test values shown."], [50, 14, 14, 14, 16, 80])
    lab = {"Kfib": "K, fibric peat 0-1.0 ft (ft/day)", "Khem": "K, hemic peat 1.0-2.25 ft (ft/day)", "Ksap": "K, sapric peat (ft/day)", "Ksand": "K, sand (ft/day)", "Sfib": "Drainable porosity, fibric", "Shem": "Drainable porosity, hemic", "Ssap": "Drainable porosity, sapric", "Ssand": "Drainable porosity, sand",
           "kc": "ET factor on grass reference ET", "dET": "Depth at which ET stops (ft)", "cA": "Ditch-face conductance, peat/clay side (ft/day)", "cB": "Ditch-face conductance, peat/sand side (ft/day)", "pond": "Surface storage before runoff (ft)"}
    I.sub("Fitted parameters"); I.table(["Parameter", "Starting value", "Fitted", "Fitted, low (-2 sd)", "Fitted, high (+2 sd)", "Source of starting value"],
        [[lab[n], cal["prior"][n], cal["par"][i], cal["par"][i] * np.exp(-2 * cal["sd_ln"][i]), cal["par"][i] * np.exp(2 * cal["sd_ln"][i]), cal["source"][n]] for i, n in enumerate(cal["names"])], "0.000")
    st, ws_, tr = cal["stage"], cal["ws_lines"], cal["transects"]; q = cal["q"]
    I.sub("Fixed inputs"); fixed = [
        ["Thickness of peat, west of E 2640 (ft)", M.PEAT_W, "Mean of 72 probes; clay below, no flow"], ["Thickness of peat, east of E 2640 (ft)", M.PEAT_E, "Mean of 72 probes; sand below"], ["Base of sand (ft below surface)", M.BASE_E, "Mean of 18 east-half auger holes"],
        ["Base of fibric peat (ft)", M.Z1, "Cores C-1 to C-4"], ["Base of hemic peat (ft)", M.Z2, "Cores C-1 to C-4"], ["Clay / sand line, easting (ft)", D.XSAND, "Midway between probe columns E 2420 (all clay) and E 2860 (all sand)"],
        ["Peat surface at origin (ft)", q[0], "Surface = origin + east slope*E/1000 + north slope*N/1000 - drop*exp(-distance to nearest ditch/length)"], ["East slope (ft per 1,000 ft)", q[1], f"Fitted to {cal['surface_n']} survey shots; scatter about the surface {cal['surface_sd']:.2f} ft (1 sd)"], ["North slope (ft per 1,000 ft)", q[2], "Same fit"],
        ["Drop at ditch bank (ft)", q[3], "Transects 1 and 2"], ["Length of drop (ft)", q[4], "Transects 1 and 2"],
        ["Base water surface, Lateral A Sta 26+00", st["table"]["base_ws"]["SG-A"], "Staff gauge SG-A, dry-weather level"], ["Base water surface, Lateral B Sta 26+00", st["table"]["base_ws"]["SG-B"], "Staff gauge SG-B"], ["Base water surface, Lateral B north line", st["table"]["base_ws"]["SG-BN"], "Staff gauge SG-BN"], ["Median water surface, Lateral B north line", st["table"]["median_ws"]["SG-BN"], "Staff gauge SG-BN, all 56 readings"],
        ["Base water surface, JD-9 at Lateral A", st["table"]["base_ws"]["SG-J1"], "Staff gauge SG-J1"], ["Base water surface, JD-9 at Lateral B", st["table"]["base_ws"]["SG-J2"], "Staff gauge SG-J2"],
        ["Stage rise per inch of antecedent rain, laterals (ft)", np.mean([st["table"]["coef"][g] for g in ("SG-A", "SG-B", "SG-BN")]), f"Rain over the last {st['n']} days above {st['R0']:.1f} in; gauges fitted to within {max(st['table']['resid_sd'].values()):.2f} ft (1 sd)"],
        ["JD-9 lowering if repaired (ft)", float(np.mean(acr["jd9_lowering"])), "2025 surveyed bed less 1919 plan bed (county Table 2 + 0.47 ft datum shift); same water depth kept"], ["1919 county datum to NAVD 88 (ft)", D.DATUM_1919, "Survey data book, Notes"],
        ["Snowmelt (in per deg F-day)", D.DDF, "Fitted: whole calibration repeated at seven rates, best at 0.04 (results/snowmelt_profile.csv)"], ["Hayes dry-weather flow at north line (ft3/day)", 7200, "Mean of 13 readings, 0.083 cfs"], ["Growing season", "May 12 - Sep 30", f"Draft plan 4.2; recomputed from the station record: {cal['growing_season'][0]} to {cal['growing_season'][1]}"],
        ["Rain, site gauge, 2024-25 logging seasons (in)", cal["rain_site"], f"Used for the fit. Stony Flats over the same days: {cal['rain_station']:.1f} in. Stony Flats used for 1996-2025"]]
    r1 = I.table(["Input", "Value", "Source or note"], fixed, "#,##0.000") - 1
    for r in range(r1, r1 + len(fixed) + 1): I.ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=6)

    I.sub("Plug schedule, Sheet C-101 Rev. B"); I.table(["Plug", "Station (ft)", "Crest El."], [[f"A-{i+1}", *p] for i, p in enumerate(D.PLUGS_A)] + [[f"B-{i+1}", *p] for i, p in enumerate(D.PLUGS_B)], ["@", "#,##0", "0.00"])

    # ------------------------------------------------ Fit
    F = Sheet(wb, "Fit_by_well", "Fit at each well, 2024 and 2025", ["Model minus logged depth to water, ft.  Negative bias = model wetter than logged.", "Split-sample columns: the model fitted to one year only, tested on the other."], [12] + [13] * 14)
    F.table(["Well", "Dist. from ditch (ft)", "Days", "Mean error", "RMSE", "Mean abs. error", "R2", "Mean error 2024", "RMSE 2024", "Mean error 2025", "RMSE 2025", "RMSE 2024 predicted from 2025", "RMSE 2025 predicted from 2024"],
            [[w, W.loc[w, "Dist. from ditch edge (ft)"], r.days, r.bias, r.rmse, r.mae, r.r2, r.bias_2024, r.rmse_2024, r.bias_2025, r.rmse_2025, r.rmse_2024_predicted_from_2025, r.rmse_2025_predicted_from_2024] for w, r in fit.iterrows()], ["@", "0", "0"] + ["0.00"] * 10)
    F.sub("Duration test at each well, logged and modeled"); F.ws.cell(F.r, 1, "Shallowest depth (ft) held for the PS-1 duration and for 14 days.  Passes when 1.0 or less.").font = Font(italic=True); F.r += 1; t = F.r + 1
    F.table(["Year", "Well", "PS-1, logged", "PS-1, model", "14-day, logged", "14-day, model", "PS-1 logged result", "PS-1 model result"], [[r.year, r.well, r.ps1_logged, r.ps1_model, r.tech_logged, r.tech_model, f'=IF(C{t+i}<=1,"meets","fails")', f'=IF(D{t+i}<=1,"meets","fails")'] for i, r in enumerate(dur.itertuples())], ["0", "@"] + ["0.00"] * 4)
    F.sub("Dry-weather ditch gain within the section, cfs"); F.table(["Date", "A measured", "A model", "B measured (mouth less north line)", "B model"], [[d[:10], r.A, r.A_model, r.B, r.B_model] for d, r in flow.iterrows()], "0.000")

    # ------------------------------------------------ 70 percent test
    def year_test(sh, title, cols, data, n, rule):
        sh.sub(title); t = sh.r + 1
        sh.table(["Year", *cols], [[y, *[float(v) for v in data[i]]] for i, y in enumerate(YR)], ["0"] + ["0.00"] * len(cols)); sh.r -= 1; b = t + 29
        for lab_, fm in (("Years passing", '=COUNTIF({c}%d:{c}%d,"<=1")' % (t, b)), ("Share of 30 years", "={c}%d/30" % (b + 1)), ("Result", '=IF({c}%d>=%d,"meets","fails")' % (b + 1, n))):
            sh.ws.cell(sh.r, 1, lab_).font = Font(bold=True)
            for j in range(len(cols)):
                x = sh.ws.cell(sh.r, j + 2, fm.format(c=L(j + 2))); x.font = Font(bold=True); x.fill = SUB; x.border = BOX
                if "Share" in lab_: x.number_format = "0%"
            sh.r += 1
        sh.r += 1
    dates = pd.date_range("1996-01-01", "2025-12-31"); md = dates.month * 100 + dates.day; gs = (md >= 512) & (md <= 930); dw = z["wells"]; WN = [w for w in D.WELLS if w != "T2-3D"]
    def wm(k):
        o = [C.year_metrics(dw[gs & (dates.year == y)][:, :, k]) for y in YR]; return np.array([v[0] for v in o]), np.array([v[1] for v in o])
    Y = Sheet(wb, "Test_70pct_wells", "Year-by-year PS-1 test at the well locations", ["Value = shallowest depth to water (ft) held for 28 consecutive days, or for two separate 14-day periods, in that growing season.",
        "A year passes when the value is 1.00 ft (12 inches) or less.  PS-1 needs 21 of 30 years (70 percent); the Corps technical standard needs 15 of 30 (14 consecutive days)."], [20] + [10] * 10)
    for key, nm in [("existing", "(a) Existing conditions")] + CASES: year_test(Y, f"PS-1: {nm}", WN, wm(names.index(key))[0], 21, "")
    year_test(Y, "Technical standard (14 consecutive days): existing conditions", WN, wm(0)[1], 15, "")
    Y.sub("Longest run of consecutive days at 12 inches or less, existing conditions"); Y.table(["Year", *WN], [[y, *[longest(dw[gs & (dates.year == y)][:, j, 0]) for j in range(len(WN))]] for y in YR], "0")
    x, y = z["x"], z["y"]; iy = int(np.argmin(abs(y - 2600))); dist = [25, 50, 75, 100, 125, 150, 200, 300, 400, 500, 600, 800]
    X = Sheet(wb, "Test_70pct_distance", "Year-by-year PS-1 test by distance from each lateral, existing conditions", ["Line N 2600.  Same measure as Test_70pct_wells.  West side of Lateral A (peat over clay), east side of Lateral B (peat over sand)."], [20] + [9] * 12)
    for nm, x0, sg in (("Lateral A", D.XA, -1), ("Lateral B", D.XB, 1)):
        for lab_, arr, n in (("PS-1", z["ps1"], 21), ("Technical standard", z["tech"], 15)):
            o = np.argsort(x); v = np.array([[np.interp(x0 + sg * d, x[o], arr[i, o, iy, 0]) for d in dist] for i in range(30)]); year_test(X, f"{nm}: {lab_}", [f"{d} ft" for d in dist], v, n, "")
    G = Sheet(wb, "Acres_by_year", "Acres meeting the PS-1 duration in each year", ["Acres that pass in a single year.  Credit acres use the 21-of-30-year test at each point, so they are not an average of these columns."], [10] + [20] * 6)
    ks = [("existing", "(a) Existing"), ("no_project", "No project, JD-9 repaired")] + [(k, n) for k, n in CASES]
    st_ = D.load_station(); m_ = st_.index.month * 100 + st_.index.day; gr = st_.precip_in[(m_ >= 512) & (m_ <= 930)]
    G.table(["Year", *[n for _, n in ks], "Growing-season rain, Stony Flats (in)"], [[yy, *[acr["by_year"][k][i] for k, _ in ks], float(gr[gr.index.year == yy].sum())] for i, yy in enumerate(YR)], ["0"] + ["0"] * len(ks) + ["0.0"])

    # ------------------------------------------------ Sensitivity / uncertainty
    N = Sheet(wb, "Sensitivity", "What moves the acreage, one change at a time", ["Run on a coarser grid; read the change columns, which compare with the first row.  Reported totals come from the finer reported grid."], [58] + [12] * 9)
    t = N.r + 1; rows = []
    for i, r in enumerate(sens.itertuples(index=False)):
        rr = t + i; rows.append([r.change, r.recommended_class1, r.recommended_class2, r.recommended_credits, f"=D{rr}-D${t}", r.plugs_credits, f"=F{rr}-F${t}", r.backfill_credits, f"=H{rr}-H${t}"])
    N.table(["Change", "Requested: Class 1 ac", "Requested: Class 2 ac", "Requested: credits", "Change in credits", "Plugs C-101: credits", "Change", "Complete backfill: credits", "Change"], rows, ["@", "0.0", "0.0", "0.0", "+0.0;-0.0;0.0", "0.0", "+0.0;-0.0;0.0", "0.0", "+0.0;-0.0;0.0"])
    e = Sheet(wb, "Ensemble", "60 runs with all uncertain inputs varied together", ["Fitted parameters drawn from the calibration covariance, then section-wide factors: conductivity (sd 20 %), porosity (sd 8 %), peat surface (sd 0.06 ft), clay/sand line E 2420 to 2860, snowmelt rate (sd 25 %, one draw per six runs).", "Run on the coarser grid of sheet Sensitivity; sheet Uncertainty shifts the results to the reported grid."], [8] + [12] * 34)
    t = e.r + 1; e.table(list(ens.columns), ens.values.tolist(), "0.000"); b = t + len(ens) - 1
    U = Sheet(wb, "Uncertainty", "Range on acres and credits", ["Percentiles of the 60 runs on sheet Ensemble (formulas), shifted by the difference between the reported grid and the coarse grid with the base inputs."], [50] + [13] * 7)
    rows = []; base = sens.iloc[0]
    for k, nm in CASES:
        for c, cn, col, sc in (("class1", "Class 1 acres", "C", None), ("class2", "Class 2 acres", "D", None), ("credits", "Credits", "H", None)):
            cc = L(list(ens.columns).index(f"{k}_{c}") + 1); r = U.r + 1 + len(rows)
            rows.append([f"{nm}: {cn}", f"=Acres_by_ditch!{col}{rowtot[k]}-{base[f'{k}_{c}']:.3f}", *[f"=PERCENTILE(Ensemble!{cc}{t}:{cc}{b},{p})+$B{r}" for p in (.05, .1, .5, .9, .95)]])
    U.table(["Quantity", "Grid shift", "5 %", "10 %", "50 %", "90 %", "95 %"], rows, ["@", "0.0", "0", "0", "0", "0", "0"])
    # ------------------------------------------------ off site, backwater, checks, log
    O = Sheet(wb, "Offsite_rise", "Water-table rise outside the section", ["Growing-season mean rise over no project, 1996-2025, ft.  Largest value along the line at each distance north of the section."], [40] + [13] * 12)
    nm = dict(CASES + EXTRA); O.table(["Case", *[f"County land, {d} ft north" for d in (10, 50, 100, 420)], *[f"Hayes, {d} ft north" for d in (10, 50, 100, 420)], "County, worst single day, 10 ft north", "Hayes, worst single day, 10 ft north", "East line"],
        [[nm[r.case], *list(r)[2:12 + 1]] for r in off.itertuples() if r.case in nm], "0.00")
    B = Sheet(wb, "Backwater", "Rise of the Lateral B water surface at the north line", ["Standard-step profile from each crest.  Largest rise over three channel roughness values (0.95 fits the recorded dry-weather depth and flow; 0.15; 0.05)."], [36, 12, 12, 12, 16])
    B.table(["Structure", "Crest El.", "Station (ft)", "Flow (cfs)", "Rise at north line (ft)"], ver["backwater"], ["@", "0.00", "#,##0", "0.00", "0.00"])
    Q_ = Sheet(wb, "Lateral_effect", "Prospectus equation and model distances (comment 4)", ["Van Schilfgaarde equation, 1 ft drop in 14 days.  The prospectus printed 75 ft; small differences come from the equivalent-depth formula."], [34] + [16] * 5)
    Q_.table(["Inputs", "K (ft/day)", "Drainable porosity", "Ditch depth (ft)", "Depth to restrictive layer (ft)", "Lateral effect (ft)"], ver["lateral_effect"], ["@", "0.0", "0.00", "0.0", "0.0", "0"])
    Q_.sub("Model: distance within which each test fails, existing conditions (ft)")
    Q_.table(["Test", "Lateral A", "Lateral B", "JD-9, clay side", "JD-9, sand side"], [[n, *[acr["reach"][k][j] for j in ("A", "B", "JD9_west", "JD9_east")]] for k, n in (("ps1", "PS-1"), ("tech", "Corps technical standard"))], "0")
    V_ = Sheet(wb, "Solver_checks", "Solver checks", (), [70, 16, 40]); V_.table(["Check", "Result", "Note"], [["Steady flow between two ditches with recharge, largest error (ft)", ver["steady"][0], f"on a mound {ver['steady'][1]:.2f} ft high (Dupuit solution)"], ["Same test, ditch outflow less recharge (fraction)", ver["steady"][2], "water balance"],
        ["Sudden drop at a ditch, largest error after 14 days (fraction of drop)", ver["transient"][0], "erfc solution"], ["Same, after 60 days", ver["transient"][1], ""], ["Split solver against fully coupled solve, 120 days, RMS difference (ft)", ver["split"][0], "section grid, existing ditches"]], "0.0000")
    gc = pd.read_csv(rd("grid_check.csv")); V_.ws.column_dimensions["D"].width = 14
    V_.sub("Requested layout on three grids"); V_.table(["Grid", "Columns", "Rows", "Class 1", "Class 2", "Class 3", "Class 4", "Credits"], gc.values.tolist(), ["@", "0", "0", "0.0", "0.0", "0.0", "0.0", "0.0"])
    ws25 = D.sheet("JD-9")
    void = {}
    for n in ("Lateral_A", "Lateral_B"):
        T = D.sheet(n).dropna(subset=["Bank El."]); T = T[T["Dist. from JD-9 (ft)"] <= 5280]; void[n] = np.trapezoid(T["Top width (ft)"] * (T["Bank El."] - T["Ditch bed El."]), T["Dist. from JD-9 (ft)"]) / 27
    Lg = Sheet(wb, "Data_log", "What was found in the file and what was done", (), [34, 70, 70])
    Lg.table(["Item", "Finding", "Treatment"], [
        ["Casing T1-3", "Frost lifted the casing 0.16 ft between seasons (1274.44 to 1274.60).", "2024 casing elevation used for 2024, 2025 for 2025, at every well."],
        ["Logger T2-2", f"From 2025-06-25 the logger reads {cal['t22_slip']:.2f} ft deeper than tape (cap off, logger re-hung).", "Constant offset removed from that date on; later tape readings then agree within 0.03 ft."],
        ["Logger gaps", "T1-2 Aug 6-19, 2024; T2-1 Sep 21-29, 2024; T2-5 Apr 18-May 1, 2025.", "Left blank. Not filled, not used in the fit."],
        ["JD-9 datum", "County Table 2 is on the 1919 datum.", "0.47 ft added. Existing bottoms then match the 2025 survey within 0.04 ft on average."],
        ["September 2025 water-surface shots", "Data book says no rain in the six days before. The site gauge logged 2.31 in on September 9 and SG-A read high on September 11.", "Shots used for ditch slope only. Water levels come from the 56 weekly staff readings."],
        ["Hayes water", "8-inch tile outlet, invert 1273.66, 155 ft north of the line. About 0.08 cfs crosses the line in every dry-weather reading.", "Lateral B treated as a flowing ditch that must stay open at the line."],
        ["Plugs B-3 and B-4", "Crests 1274.48 and 1276.17 against a normal water surface of 1273.3 at the line.", "Run as drawn to answer comment 2(b); not in the requested layout."],
        ["Lateral A head", f"Filling A to Sta 51+00 lifts the mean water table {off.set_index('case').loc['recommended','county_10ft']:.2f} ft at the county line, {off.set_index('case').loc['recommended','county_100ft']:.2f} ft at 100 ft north.", "Reported. County consent or a stated tolerance is needed before signing."],
        ["Draft plan section 7 volumes", f"14,000 and 16,000 cu yd. The surveyed channels hold at most {void['Lateral_A']:,.0f} (A) and {void['Lateral_B']:,.0f} (B) cu yd even as full rectangles.", "No effect on acres. Volumes should be re-run before they are priced."],
        ["Prospectus Appendix D", "Same soil inputs for the whole section; no sand. All land beyond 75 ft taken as rehabilitation.", f"Replaced. {np.array(acr['existing'])[2].sum():.0f} acres already meet PS-1 and carry no credit."]], None, wrap=True)
    order = ["Summary", "Acres_by_ditch", "Inputs", "Fit_by_well", "Test_70pct_wells", "Test_70pct_distance", "Acres_by_year", "Sensitivity", "Uncertainty", "Ensemble", "Offsite_rise", "Backwater", "Lateral_effect", "Solver_checks", "Data_log"]
    wb._sheets = [wb[n] for n in order]
    for s in wb: s.page_setup.orientation = "landscape"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0; s.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(XLSX); print("wrote", os.path.abspath(XLSX))

if __name__ == "__main__": main()
