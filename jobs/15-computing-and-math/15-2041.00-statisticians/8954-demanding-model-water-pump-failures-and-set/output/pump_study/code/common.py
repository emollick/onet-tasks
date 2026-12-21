"""Data loading, odometer repair, pump histories, and the life model."""
import os
import numpy as np, pandas as pd
from scipy.optimize import minimize
import config as C

DUTIES = ["OTR", "REG", "LOC"]
ts = pd.Timestamp
day = lambda d: float(np.datetime64(d, "D").astype(float))


# ------------------------------------------------------------------ load
def load(inp, asof=None):
    """Read the pulls. asof trims everything to what was visible on that date (for back-tests)."""
    asof = ts(asof or C.EXTRACT)
    w = pd.read_csv(os.path.join(inp, C.F_WO), dtype={"part_no": str})
    for c in ["opened", "completed", "posted"]:
        w[c] = pd.to_datetime(w[c], format="%m/%d/%Y")
    m = pd.concat(pd.read_excel(os.path.join(inp, C.F_MASTER), sheet_name=None, header=3).values())
    m.columns = ["unit_no", "vin", "engine", "model_year", "in_service", "status", "duty_now", "domicile",
                 "disp_date", "disp_reason", "disp_odo"]
    m["disp_date"] = pd.to_datetime(m.disp_date); m["disp_odo"] = m.disp_odo.astype(float)
    t = pd.read_csv(os.path.join(inp, C.F_TEL), parse_dates=["read_date"])
    d = pd.read_csv(os.path.join(inp, C.F_DUTY), parse_dates=["effective_date"])
    assert m.vin.is_unique
    w = w[w.posted <= asof]; t = t[t.read_date <= asof]; d = d[d.effective_date <= asof]
    m = m[m.in_service <= asof].copy()
    late = m.disp_date > asof
    m.loc[late, "disp_date"] = pd.NaT; m.loc[late, "disp_odo"] = np.nan; m.loc[late, "disp_reason"] = None

    # unit numbers are reused: attach the VIN in service on the date of each record
    key = m[["unit_no", "vin", "engine", "in_service", "disp_date"]].sort_values("in_service")
    def attach(df, col):
        x = pd.merge_asof(df.sort_values(col), key, left_on=col, right_on="in_service", by="unit_no")
        assert x.vin.notna().all(), "record with no tractor"
        assert not (x[col] > x.disp_date).any(), "record after disposal"
        return x
    w = attach(w, "opened").sort_values(["wo_no", "line_no"]); t = attach(t, "read_date"); d = attach(d, "effective_date")
    return dict(wo=w, master=m.reset_index(drop=True), tel=t.sort_values(["vin", "read_date"]).reset_index(drop=True),
                duty=d.sort_values(["vin", "effective_date"]).reset_index(drop=True), asof=asof)


# ------------------------------------------------------------------ odometer repair
class Odo:
    """Life-to-date miles by tractor and date. Adds back the miles lost when an engine control module was swapped."""
    def __init__(self, D):
        t = D["tel"].copy(); t["ltd"] = t.odometer_mi.astype(float)
        ecm = D["wo"][D["wo"].line_desc == "REPLACE ECM"][["vin", "opened", "odometer", "wo_no"]]
        self.resets = {}; self.ecm_wo = len(ecm)
        idx = t.groupby("vin").indices
        for e in ecm.sort_values("opened").itertuples():
            i = idx[e.vin]; g = t.iloc[i]
            a = g[g.read_date <= e.opened]; b = g[g.read_date > e.opened]
            if len(a) and len(b) and b.odometer_mi.iloc[0] < a.odometer_mi.iloc[-1]:
                t.loc[b.index, "ltd"] += e.odometer          # write-up reading on the swap order
                self.resets[e.vin] = (e.opened, float(e.odometer))
        assert (t.groupby("vin").ltd.diff().dropna() >= 0).all(), "odometer still runs backwards"
        self.tel = t; self.curve = {}
        mm = D["master"].set_index("vin")
        dd, do = mm.disp_date.to_dict(), mm.disp_odo.to_dict()
        for v, g in t.groupby("vin"):
            x = g.read_date.values.astype("datetime64[D]").astype(float); y = g.ltd.values
            if pd.notna(dd[v]) and day(dd[v]) > x[-1]:
                x = np.append(x, day(dd[v])); y = np.append(y, max(do[v], y[-1]))
            self.curve[v] = (x, y)
    def at(self, v, date):
        x, y = self.curve[v]; d = day(date)
        return float(np.interp(d, x, y)) if d <= x[-1] else float(y[-1] + self.rate(v) * (d - x[-1]))
    def rate(self, v, days=365, since=None, default=200.0):
        """Average miles a day over the last year (or since the last duty change, if at least 60 days ago)."""
        x, y = self.curve[v]; lo = max(x[-1] - days, x[0])
        if since is not None and x[-1] - day(since) >= 60: lo = max(lo, day(since))
        return float((y[-1] - np.interp(lo, x, y)) / (x[-1] - lo)) if x[-1] - lo >= 25 else default


# ------------------------------------------------------------------ pump events
def pump_events(D, odo):
    """One row per coolant pump actually changed. Found by part number, whatever assembly code the line carries."""
    w = D["wo"]; pl = w[w.part_no.isin(C.NEW_OEM + C.REMAN)]
    g = pl.groupby("wo_no").agg(qty=("qty", "sum"), part_no=("part_no", "last"), vin=("vin", "first"), unit_no=("unit_no", "first"),
                                opened=("opened", "first"), posted=("posted", "first"), shop=("shop", "first"),
                                wo_odometer=("odometer", "first"), reason=("reason", "first"), line_desc=("line_desc", "first"))
    g = g[g.qty > 0].reset_index()                      # reversal and repost net to one
    assert (g.qty == 1).all()
    g["pump_type"] = np.where(g.part_no.isin(C.REMAN), "REMAN", "NEW")
    # vendor towed or diagnosed only, our shop did the repair: match to the next pump change on that tractor within 10 days
    dg = w[(w.shop == "VEND") & w.line_desc.str.contains("DIAG OVERHEAT, WATER PUMP|COOLANT LEAK AT WATER PUMP")
           & ~w.wo_no.isin(g.wo_no)].drop_duplicates("wo_no")
    g["tow_wo"] = ""; unl = 0
    gi = {v: x for v, x in g.sort_values("opened").groupby("vin")}
    for r in dg.itertuples():
        c = gi.get(r.vin); c = c[(c.opened >= r.opened) & (c.opened <= r.opened + pd.Timedelta(days=10))] if c is not None else []
        if len(c): g.loc[c.index[0], "tow_wo"] = r.wo_no
        else: unl += 1
    D["tow_unmatched"] = unl; D["tow_total"] = len(dg)
    hook = g.line_desc.str.contains("TOWED|ENGINE HOT") & (g.reason == "UR")   # hook wording; tow invoice may still be in AP
    g["road"] = (g.reason == "BD") | (g.tow_wo != "") | hook
    g["fail"] = g.reason.isin(["BD", "UR", "PF"])       # CM and WA pumps were good: not failures
    g["tractor_mi"] = [odo.at(v, d) for v, d in zip(g.vin, g.opened)]
    return g.sort_values(["vin", "opened"]).reset_index(drop=True)


def build_segments(D, odo, ev, cut):
    """Start/stop file: one row per pump per duty period, split at the fitting cut-off date."""
    go = ts(C.SYSTEM_GO); asof = D["asof"]; cut = ts(cut)
    evg = {v: x for v, x in ev.groupby("vin")}; dug = {v: x for v, x in D["duty"].groupby("vin")}
    rows = []
    for r in D["master"].itertuples():
        born = r.in_service >= go; st = max(r.in_service, go)
        end = r.disp_date if pd.notna(r.disp_date) else asof
        o_open = odo.at(r.vin, st)
        camp = r.engine == C.CAMPAIGN["engine"] and ts(C.CAMPAIGN["start"]) <= r.in_service <= ts(C.CAMPAIGN["end"])
        hist = "FULL" if born else ("ASSUMED_ORIGINAL" if o_open <= C.MAX_OPEN_MI else "UNKNOWN")
        cur = dict(no=0, typ="ORIGINAL", part="", inst=r.in_service, wo="", why="DELIVERED", mi0=0.0, a=st, hist=hist)
        sp = []
        for e in (evg[r.vin].itertuples() if r.vin in evg else []):
            sp.append((cur, e.opened, e.reason, e.road, e.fail, e.wo_no))
            cur = dict(no=cur["no"] + 1, typ=e.pump_type, part=e.part_no, inst=e.opened, wo=e.wo_no, why=e.reason, mi0=e.tractor_mi, a=e.opened, hist="FULL")
        sp.append((cur, end, "TRADE" if r.disp_reason == "TRADE" else "TOTAL_LOSS" if pd.notna(r.disp_date) else "IN_SERVICE", False, False, ""))
        du = dug[r.vin]; eff = list(du.effective_date); code = list(du.duty_code)
        for s, b, why, road, fail, wo in sp:
            pts = sorted({s["a"], b} | {x for x in eff + [cut] if s["a"] < x < b})
            if len(pts) == 1: pts = pts * 2
            for x0, x1 in zip(pts[:-1], pts[1:]):
                last = x1 == b
                dc = [c for c, e0 in zip(code, eff) if e0 <= x0][-1]
                t0, t1 = odo.at(r.vin, x0), odo.at(r.vin, x1)
                f = bool(fail and last)
                reason = ""
                if s["hist"] == "UNKNOWN": reason = "pump history before 07/2020 unknown"
                elif camp and s["no"] == 0: reason = "campaign 23-118 original pump"
                elif x0 >= cut: reason = "after cut-off, vendor invoices still arriving"
                rows.append((f"{r.vin[-6:]}-{s['no']}", r.vin, r.unit_no, r.engine, r.model_year, r.in_service, s["no"], s["typ"], s["part"],
                             s["inst"], s["wo"], s["why"], s["mi0"], s["hist"], dc, x0, x1, t0, t1, t0 - s["mi0"], t1 - s["mi0"],
                             int(f), why if last else "CONTINUES", int(road and last), wo if last else "", int(r.vin in odo.resets), int(reason == ""), reason))
    S = pd.DataFrame(rows, columns="pump_id vin unit_no engine model_year in_service_date pump_no pump_type part_no install_date install_wo install_reason "
                     "install_tractor_mi history duty seg_start_date seg_end_date tractor_mi_start tractor_mi_end pump_mi_start pump_mi_end "
                     "failed end_reason road_breakdown end_wo odometer_repaired use_in_fit exclusion".split())
    return S


# ------------------------------------------------------------------ life model
# New pumps:   hazard = exp(b_duty) * k * t^(k-1)                 t = pump miles / 100,000
# Reman pumps: hazard = exp(b_duty + b_reman) * k_r * t^(k_r-1)
NAMES = ["OTR", "REG", "LOC", "reman", "log_k_new", "log_k_reman"]

def arrays(F):
    a = F.pump_mi_start.values / 1e5; b = np.maximum(F.pump_mi_end.values, F.pump_mi_start.values + 1) / 1e5
    X = np.column_stack([(F.duty == d).values for d in DUTIES]).astype(float)
    return a, b, F.failed.values.astype(float), X, (F.pump_type == "REMAN").values.astype(float)

def nll(th, a, b, f, X, re, wt, Z=None):
    e = X @ th[:3] + re * th[3]; k = np.exp(np.where(re > 0, th[5], th[4]))
    if Z is not None: e = e + Z @ th[6:]
    return -(wt * (f * (e + np.log(k) + (k - 1) * np.log(b)) - np.exp(e) * (b ** k - a ** k))).sum()

def nll_grad(th, a, b, f, X, re, wt, Z=None):
    e = X @ th[:3] + re * th[3]; k = np.exp(np.where(re > 0, th[5], th[4]))
    if Z is not None: e = e + Z @ th[6:]
    la = np.log(np.where(a > 0, a, 1.0)); lb = np.log(b); ak = np.where(a > 0, a ** k, 0); bk = b ** k; E = np.exp(e)
    ll = wt * (f * (e + np.log(k) + (k - 1) * lb) - E * (bk - ak))
    ge = wt * (f - E * (bk - ak)); gk = wt * (f * (1 + k * lb) - E * k * (bk * lb - ak * la))
    g = [X.T @ ge, [(ge * re).sum(), (gk * (1 - re)).sum(), (gk * re).sum()]]
    if Z is not None: g.append(Z.T @ ge)
    return -ll.sum(), -np.concatenate(g)

TH0 = np.array([-5.0, -4.7, -4.3, 3.0, 1.2, 0.0])
def fit(F, wt=None, Z=None, th0=None):
    A = arrays(F); wt = np.ones(len(F)) if wt is None else wt
    x0 = np.r_[TH0 if th0 is None else th0, np.zeros(0 if Z is None else Z.shape[1])]
    r = minimize(nll_grad, x0, args=(*A, wt, Z), jac=True, method="BFGS", options=dict(gtol=1e-3))
    return r.x, -r.fun

def hess_se(F, th, Z=None):
    A = arrays(F); n = len(th); H = np.zeros((n, n)); w = np.ones(len(F))
    for i in range(n):
        s = np.zeros(n); s[i] = 1e-4
        H[i] = (nll_grad(th + s, *A, w, Z)[1] - nll_grad(th - s, *A, w, Z)[1]) / 2e-4
    return np.sqrt(np.diag(np.linalg.inv((H + H.T) / 2)))

def road_share(S, cut, wt=None):
    """Share of failures that happened on the road, by duty. Uses every failure before the cut-off."""
    x = S[(S.failed == 1) & (S.seg_end_date <= ts(cut))]; w = np.ones(len(x)) if wt is None else x.vin.map(wt).fillna(0).values
    return {d: float((w * x.road_breakdown)[x.duty == d].sum() / w[(x.duty == d).values].sum()) for d in DUTIES}

def cumhaz(th, duty, a, b, reman=False):
    """Cumulative hazard from a to b pump miles."""
    e = th[DUTIES.index(duty)] + (th[3] if reman else 0); k = np.exp(th[5 if reman else 4])
    return np.exp(e) * ((np.asarray(b) / 1e5) ** k - (np.asarray(a) / 1e5) ** k)

def costs(inp):
    """Standard cost per event from the Finance sheet, recomputed from its lines."""
    import openpyxl
    ws = openpyxl.load_workbook(os.path.join(inp, C.F_COST)).active
    v = {str(r[0].value): [c.value for c in r[1:5]] for r in ws.iter_rows() if r[0].value}
    lab, ven, oos, lay = (v[[k for k in v if k.startswith(s)][0]][0] for s in ("Shop labor", "Outside vendor", "Tractor out", "Driver layover, $"))
    cols = ["planned_C", "planned_alone", "shop_unplanned", "road"]; T = {}
    for i, c in enumerate(cols):
        hrs, days = v["Labor hours"][i], v["Days out of service"][i]
        T[c] = dict(pump=v["Pump, new OEM, net of core"][i], gasket=v["Gaskets and coolant"][i], labor_hr=hrs, rate=ven if c == "road" else lab,
                    tow=v["Tow / service call"][i], days=days, oos=oos, layover=lay if c == "road" else 0, late=v["Late load / repower"][i])
        x = T[c]; x["total"] = x["pump"] + x["gasket"] + hrs * x["rate"] + x["tow"] + days * oos + days * x["layover"] + x["late"]
        x["cash"] = x["total"] - days * oos
    T["reman_saving"] = 274.0
    return T
