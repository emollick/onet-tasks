"""Shared functions: odometer stitching, truck identity, pump-life likelihood, value functions."""
import numpy as np, pandas as pd
import config as C

DUTIES = ["OTR", "REG", "LOC"]
day = lambda d: pd.Timestamp(d).toordinal()


# ---------------------------------------------------------------- loading
def load_trucks():
    parts = [pd.read_excel(C.UNIT_FILE, sheet_name=s, header=3) for s in ("Active", "Disposed")]
    u = pd.concat(parts, ignore_index=True)
    u.columns = ["unit", "vin", "engine", "model_year", "in_service", "status", "duty_now",
                 "domicile", "disp_date", "disp_reason", "disp_odo"]
    for c in ("in_service", "disp_date"):
        u[c] = pd.to_datetime(u[c])
    assert u.vin.is_unique
    return u


def attach_vin(df, u, date_col):
    """Unit numbers are reused; the truck is whichever VIN held the number on that date."""
    m = df.merge(u[["unit", "vin", "in_service", "disp_date"]], on="unit", how="left")
    m = m[(m[date_col] >= m.in_service) & (m.disp_date.isna() | (m[date_col] <= m.disp_date))]
    assert len(m) == len(df), "some rows matched no truck, or more than one"
    return m.drop(columns=["in_service", "disp_date"])


class Odometer:
    """Life-to-date miles for each VIN on any date. Monthly ECM readings, with resets after an
    ECM change put back, and the title mileage at disposal."""
    def __init__(self, u, wo):
        t = pd.read_csv(C.ODO_FILE, parse_dates=["read_date"]).rename(columns={"unit_no": "unit"})
        t = attach_vin(t, u, "read_date").sort_values(["vin", "read_date"])
        ecm = wo[wo.part_no.isin(C.ECM_PARTS)]
        ecm = {v: s[["opened", "odometer"]].values.tolist() for v, s in ecm.groupby("vin")}
        disp = u.set_index("vin")[["disp_date", "disp_odo"]]
        self.x, self.y, self.resets, self.ecm_jobs = {}, {}, [], sum(map(len, ecm.values()))
        for v, s in t.groupby("vin"):
            d = s.read_date.map(lambda z: z.toordinal()).values.astype(float)
            o = s.odometer_mi.values.astype(float)
            off = np.zeros(len(o))
            for i in np.where(np.diff(o) < 0)[0] + 1:
                hit = [k for dt, k in ecm.get(v, []) if d[i-1] < dt.toordinal() <= d[i]]
                assert hit, f"{v}: odometer fell with no ECM change on file"
                per_day = (hit[0] - o[i-1]) / (d[i] - d[i-1])
                assert 0 <= per_day < 600, f"{v}: ECM write-up odometer looks mis-keyed"
                off[i:] += hit[0]
                self.resets.append((v, hit[0]))
            y = o + off
            if pd.notna(disp.disp_date[v]) and disp.disp_date[v].toordinal() > d[-1]:
                d = np.append(d, disp.disp_date[v].toordinal())
                y = np.append(y, max(disp.disp_odo[v], y[-1]))
            self.x[v], self.y[v] = d, y

    def __call__(self, vin, date):
        x, y = self.x[vin], self.y[vin]
        t = date if isinstance(date, (int, float)) else date.toordinal()
        if t <= x[-1]:
            return float(np.interp(t, x, y))
        return float(y[-1] + self.pace(vin) * (t - x[-1]))

    def pace(self, vin, days=180, since=None):
        x, y = self.x[vin], self.y[vin]
        lo = x[-1] - days
        if since is not None:
            lo = max(lo, since)
        k = int(np.searchsorted(x, lo))
        if len(x) < 2:
            return np.nan
        k = min(k, len(x) - 2)
        return (y[-1] - y[k]) / (x[-1] - x[k])


def load_duty(u):
    q = pd.read_csv(C.DUTY_FILE, parse_dates=["effective_date"]).rename(columns={"unit_no": "unit"})
    return attach_vin(q, u, "effective_date").sort_values(["vin", "effective_date"])


def load_costs():
    """Bryan's sheet, rebuilt from its lines so a changed rate flows through."""
    import openpyxl
    ws = openpyxl.load_workbook(C.COST_FILE).active
    shop, vend, oos, lay = (ws[f"B{r}"].value for r in (5, 6, 7, 8))
    out = {}
    for name, col, rate in (("c_service", "B", shop), ("stand_alone", "C", shop),
                            ("shop", "D", shop), ("road", "E", vend)):
        g = lambda r: ws[f"{col}{r}"].value
        lost = g(16) * oos
        layover = g(16) * lay if name == "road" else 0
        cash = g(11) + g(12) + g(13) * rate + g(15) + layover + g(19)
        out[name] = {"cash": cash, "lost": lost, "total": cash + lost}
    out["reman_saving"] = ws["D11"].value - 338     # note in A22: $338 net of core
    assert out["reman_saving"] == 274
    return out


PACE = {"OTR": 312, "REG": 240, "LOC": 148}     # fleet average miles a day, splits pre-2020 miles by duty


def build_spells(cutoff, u, g, duty, odo):
    """One row per pump per duty spell, with follow-up stopped at the cutoff date."""
    inst = {v_: s.sort_values("opened").to_dict("records") for v_, s in g.groupby("vin")}
    dmap = {v_: list(zip(s.effective_date, s.duty_code)) for v_, s in duty.groupby("vin")}
    rows = []
    for t in u.itertuples():
        end = min(x for x in (t.disp_date, cutoff) if pd.notna(x))
        if max(t.in_service, C.SYSTEM_START) >= end:
            continue
        ev = [e for e in inst.get(t.vin, []) if e["fail_date"] <= end]
        new_era = t.in_service >= C.SYSTEM_START
        pumps = [dict(date=t.in_service if new_era else C.SYSTEM_START, supply="NEW", why="DELIVERY" if new_era else "UNKNOWN",
                      wo="", part="", known=int(new_era))]
        pumps += [dict(date=min(e["opened"], end), supply=e["supply"], why=e["mode"], wo=e["wo_no"], part=e["part_no"], known=1) for e in ev]
        ds = dmap[t.vin]
        pre = dict.fromkeys(DUTIES, 0.0)
        if not new_era:
            seg = [(max(a, t.in_service), min(b, C.SYSTEM_START), d) for (a, d), b in
                   zip(ds, [x[0] for x in ds[1:]] + [C.SYSTEM_START]) if a < C.SYSTEM_START]
            w = [(b - a).days * PACE[d] for a, b, d in seg]
            for (a, b, d), x in zip(seg, w):
                pre[d] += odo(t.vin, C.SYSTEM_START) * x / sum(w)
        for k, p in enumerate(pumps):
            e = ev[k] if k < len(ev) else None
            stop = e["fail_date"] if e else end
            out = e["mode"] if e else ("DISPOSED" if pd.notna(t.disp_date) and t.disp_date <= cutoff else "STILL_RUNNING")
            m0 = odo(t.vin, p["date"])
            marks = [p["date"]] + [a for a, _ in ds if p["date"] < a < stop] + [stop]
            for j in range(len(marks) - 1):
                a, b = marks[j], marks[j+1]
                d = [x for s, x in ds if s <= a][-1]
                last = j == len(marks) - 2
                rows.append(dict(
                    pump_id=f"{t.vin}-{k+1}", vin=t.vin, unit_no=t.unit, engine=t.engine, in_service=t.in_service,
                    pump_no=k+1, supply=p["supply"], installed_at=p["why"], install_date=p["date"], install_known=p["known"],
                    install_wo=p["wo"], install_part=p["part"], duty=d, seg_start=a, seg_end=b,
                    truck_mi_start=round(odo(t.vin, a)), truck_mi_end=round(odo(t.vin, b)),
                    pump_mi_start=round(odo(t.vin, a) - m0), pump_mi_end=round(odo(t.vin, b) - m0),
                    seg_miles=round(odo(t.vin, b)) - round(odo(t.vin, a)),
                    failed=int(last and out in ("ROAD", "SHOP")), removed_for=out if last else "DUTY_CHANGE",
                    removal_wo=(e["wo_no"] if e else "") if last else "", tow_wo=(e["tow_wo"] if e and pd.notna(e["tow_wo"]) else "") if last else "",
                    campaign_batch=int(k == 0 and t.engine == "E13" and pd.Timestamp("2022-02-01") <= t.in_service <= pd.Timestamp("2022-08-31")),
                    pre_mi_OTR=round(pre["OTR"]) if k == 0 else 0, pre_mi_REG=round(pre["REG"]) if k == 0 else 0,
                    pre_mi_LOC=round(pre["LOC"]) if k == 0 else 0))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- pump life model
# Miles are turned into "wear miles": over-the-road miles count 1, Regional miles count phiR and
# Local miles count phiL. Life in wear miles is Weibull for a new pump. Reman has its own curve.
# theta = [log beta, c, log phiL, log phiR, log beta_reman, c_reman];  H(w)=exp(c)*w**beta, w in 100k
H_STEP = 0.05


def renewals(b, e, top=9.0, h=H_STEP):
    """Expected pump changes in each wear-mile cell for a truck started with a new pump."""
    F = 1 - np.exp(-e * np.arange(0, top + h, h) ** b)
    dF = np.diff(F)
    m = np.zeros(len(dF))
    for i in range(len(dF)):
        m[i] = dF[i] + (m[:i] * dF[:i][::-1]).sum()
    return m


class PumpData:
    """Arrays for the likelihood, from the modeling file."""
    def __init__(self, f):
        f = f[f.seg_miles > 0].reset_index(drop=True)
        self.vins = np.array(sorted(f.vin.unique()))
        pos = {v: i for i, v in enumerate(self.vins)}
        k = f[f.install_known == 1].reset_index(drop=True)
        self.v = k.vin.map(pos).values
        self.mi = k.seg_miles.values / 1e5
        self.L, self.R = (k.duty == "LOC").values, (k.duty == "REG").values
        self.rem, self.f = (k.supply == "REMAN").values, (k.failed == 1).values
        first = (k.pump_id != k.pump_id.shift()).values
        self.start = np.repeat(np.where(first)[0], np.diff(np.r_[np.where(first)[0], len(k)]))
        g = f[f.install_known == 0]
        self.nleg = len(g)
        if self.nleg:
            p = g.pivot_table(index="vin", columns="duty", values="seg_miles", aggfunc="sum", fill_value=0) / 1e5
            p = p.reindex(columns=DUTIES, fill_value=0)
            last = g.groupby("vin").tail(1).set_index("vin").loc[p.index]
            self.lv = p.index.map(pos).values
            self.post = p[["OTR", "REG", "LOC"]].values
            self.pre = last[["pre_mi_OTR", "pre_mi_REG", "pre_mi_LOC"]].values / 1e5
            self.lf = (last.failed == 1).values
            self.lL, self.lR = (last.duty == "LOC").values, (last.duty == "REG").values

    def per_truck(self, th, known=True, legacy=True, parts=("new", "reman")):
        """Log likelihood contribution of each truck."""
        b, c, pl, pr, br, cr = np.exp(th[0]), th[1], np.exp(th[2]), np.exp(th[3]), np.exp(th[4]), th[5]
        out = np.zeros(len(self.vins))
        if known:
            ph = np.where(self.L, pl, np.where(self.R, pr, 1.0))
            inc = ph * self.mi
            cu = np.cumsum(inc)
            w1 = cu - (cu[self.start] - inc[self.start])
            w0 = np.maximum(w1 - inc, 0)
            B, K = np.where(self.rem, br, b), np.where(self.rem, cr, c)
            ll = -np.exp(K) * (w1 ** B - w0 ** B) + np.where(
                self.f, K + np.log(B) + np.log(ph) + (B - 1) * np.log(np.maximum(w1, 1e-6)), 0)
            use = np.where(self.rem, "reman" in parts, "new" in parts)
            np.add.at(out, self.v, ll * use)
        if legacy and self.nleg and "new" in parts:
            e = np.exp(c)
            phi = np.array([1, pr, pl])
            W0 = self.pre @ phi
            W1 = W0 + self.post @ phi
            m = renewals(b, e)
            lo = np.arange(len(m)) * H_STEP
            wt = np.clip((W0[:, None] - lo) / H_STEP, 0, 1) * m
            mid = lo + H_STEP / 2
            S = lambda x: np.exp(-e * x ** b)
            a0, a1 = np.maximum(W0[:, None] - mid, 0), np.maximum(W1[:, None] - mid, 1e-3)
            s0 = S(W0) + (wt * S(a0)).sum(1)
            s1 = S(W1) + (wt * S(a1)).sum(1)
            f1 = e * b * (W1 ** (b - 1) * S(W1) + (wt * a1 ** (b - 1) * S(a1)).sum(1))
            ph = np.where(self.lL, pl, np.where(self.lR, pr, 1.0))
            ll = np.where(self.lf, np.log(np.maximum(f1 * ph, 1e-300)), np.log(np.maximum(s1, 1e-300))) - np.log(s0)
            np.add.at(out, self.lv, ll)
        return out


def fit(data, **kw):
    """Maximum likelihood with a truck-clustered (sandwich) covariance."""
    from scipy.optimize import minimize
    x0 = np.array([1.2, -5.0, 0.2, 0.1, 0.0, -1.7])
    nll = lambda p: -data.per_truck(p, **kw).sum()
    r = minimize(nll, x0, method="BFGS", options=dict(gtol=1e-3))
    p, k, h = r.x, len(r.x), 1e-3
    I = np.eye(k) * h
    G = np.column_stack([(data.per_truck(p + I[i], **kw) - data.per_truck(p - I[i], **kw)) / (2*h) for i in range(k)])
    Hs = np.array([[(nll(p+I[i]+I[j]) - nll(p+I[i]-I[j]) - nll(p-I[i]+I[j]) + nll(p-I[i]-I[j])) / (4*h*h)
                    for j in range(k)] for i in range(k)])
    Hi = np.linalg.inv(Hs)
    return dict(theta=p, ll=-r.fun, cov_model=Hi, cov=Hi @ (G.T @ G) @ Hi)


def curves(th):
    """Cumulative hazard functions of wear miles (in 100k) for new and reman, and wear factors."""
    b, e, br, er = np.exp(th[0]), np.exp(th[1]), np.exp(th[4]), np.exp(th[5])
    return (lambda w: e * np.maximum(w, 0) ** b), (lambda w: er * np.maximum(w, 0) ** br), \
        {"OTR": 1.0, "REG": float(np.exp(th[3])), "LOC": float(np.exp(th[2]))}


# ---------------------------------------------------------------- value functions
DX = 2500  # mile step


def policy_cost(th, duty, share_road, costs, rule=None, trade=C.TRADE_MI, last_swap=None, reman=False, planned="c_service"):
    """Expected cost, road failures, shop failures and planned swaps for one tractor from new to
    trade, held in one duty, swapping at the first C service where the pump has >= rule miles.
    rule=None is run to failure. reman=True puts a reman in at every shop repair."""
    Hn, Hr, phi = curves(th)
    n = int(trade / DX)
    a = np.arange(n + 2) * DX / 1e5 * phi[duty]
    p = 1 - np.exp(-np.diff(np.stack([Hn(a), Hr(a)]), axis=1))        # [kind, age step]
    cs = costs["c_service"]["total"]
    cf_road, cf_shop = costs["road"]["total"], costs["shop"]["total"] - (costs["reman_saving"] if reman else 0)
    cf = share_road * cf_road + (1 - share_road) * cf_shop
    prem = (1 - share_road) if reman else 0.0
    V = np.zeros((2, n + 1, 4))                                        # cost, road, shop, swaps
    last = trade - 1 if last_swap is None else last_swap
    for i in range(n - 1, -1, -1):
        fresh = (1 - prem) * V[0, 0] + prem * V[1, 0]
        f = np.array([cf, share_road, 1 - share_road, 0]) + fresh
        W = np.zeros_like(V)
        W[:, :n] = p[:, :n, None] * f + (1 - p[:, :n, None]) * V[:, 1:n+1]
        x = i * DX
        if rule and x and x % C.C_INTERVAL == 0 and x <= last:
            k = int(rule / DX)
            W[:, k:] = np.array([cs, 0, 0, 1]) + W[0, 0]
        V = W
    return V[0, 0]


def optimal_values(th, duty, share_road, costs, trade=C.TRADE_MI, extra=0.0):
    """Best achievable expected cost-to-trade V[kind][odometer step][pump age step] and the C-service
    decision. extra = shadow price on a shop slot."""
    Hn, Hr, phi = curves(th)
    n = int(trade / DX)
    a = np.arange(n + 2) * DX / 1e5 * phi[duty]
    p = 1 - np.exp(-np.diff(np.stack([Hn(a), Hr(a)]), axis=1))
    cf = share_road * costs["road"]["total"] + (1 - share_road) * costs["shop"]["total"]
    cs = costs["c_service"]["total"] + extra
    V = np.zeros((n + 1, 2, n + 1))
    adv = {}
    for i in range(n - 1, -1, -1):
        W = np.zeros((2, n + 1))
        W[:, :n] = p[:, :n] * (cf + V[i+1, 0, 0]) + (1 - p[:, :n]) * V[i+1][:, 1:n+1]
        W[:, n] = W[:, n-1]
        x = i * DX
        if x and x % C.C_INTERVAL == 0:
            adv[x] = W - cs - W[0, 0]          # dollars gained by swapping now rather than waiting
            W = np.minimum(W, cs + W[0, 0])
        V[i] = W
    return V, adv


# ---------------------------------------------------------------- fleet simulation
def transition_hazard(duty, u, upto):
    """Daily chance of moving duty, by duty and 180-day band of time in that duty."""
    q = duty.sort_values(["vin", "effective_date"]).copy()
    q["next_date"] = q.groupby("vin").effective_date.shift(-1)
    q["next_duty"] = q.groupby("vin").duty_code.shift(-1)
    q["end"] = q.next_date.fillna(q.vin.map(u.set_index("vin").disp_date)).fillna(upto).clip(upper=upto)
    q = q[q.effective_date < upto]
    q.loc[q.next_date > upto, "next_duty"] = np.nan
    dur = (q.end - q.effective_date).dt.days
    out = {}
    for d in ("OTR", "REG"):
        s, t = q[q.duty_code == d], dur[q.duty_code == d]
        lo = np.arange(0, 1980, 180)
        expo = np.array([(t.clip(upper=a + 180) - a).clip(lower=0).sum() for a in lo])
        moved = t[s.next_duty.notna()]
        n = np.histogram(moved, np.r_[lo, 1e9])[0]
        out[d] = n / np.maximum(expo, 1)
    otr = q[(q.duty_code == "OTR") & q.next_duty.notna()].next_duty
    out["OTR_to_REG"] = float((otr == "REG").mean())
    return out                                   # moves out of Local are rare (28 of 1,042) and are ignored


def simulate(fleet, TH, SH, rng, start, steps, count_from, paths=None, trans=None, duty_pace=None,
             reman_share=0.85, own_shop_road=0.26, plan=None, lag=None, step=7):
    """Simulation in steps of a few days. One row of TH (pump-life draw) and SH (road share draw) per run.
    fleet: dict of arrays per truck. plan: dict(month, value, slots) for planned changes, or None.
    Returns counts per run: road, shop, reman fitted at a shop-finished repair, planned, road by month."""
    S, U = len(TH), len(fleet["odo"])
    b, e = np.exp(TH[:, [0]]), np.exp(TH[:, [1]])
    br, er = np.exp(TH[:, [4]]), np.exp(TH[:, [5]])
    PHI = np.column_stack([np.ones(S), np.exp(TH[:, 3]), np.exp(TH[:, 2])])     # OTR REG LOC
    r0 = np.arange(S)[:, None]
    odo = np.broadcast_to(fleet["odo"], (S, U)).copy()
    duty = np.broadcast_to(fleet["duty"], (S, U)).copy()
    tind = np.broadcast_to(fleet["days_in_duty"], (S, U)).copy()
    pace = np.broadcast_to(fleet["pace"], (S, U)).copy()
    # wear on the pump now fitted
    w = fleet["wear_OTR"] + PHI[:, [1]] * fleet["wear_REG"] + PHI[:, [2]] * fleet["wear_LOC"]
    rem = np.broadcast_to(fleet["reman"], (S, U)).copy()
    for j, (wt, ages) in fleet.get("unknown", {}).items():                       # pump age not on record
        pick = rng.choice(len(wt), S, p=wt)
        w[:, j] = ages[pick]
    orig = np.ones((S, U), bool)                                                 # pump on the truck at the start
    if lag is not None:                                                          # failures not yet in the ledger
        hit = rng.random((S, U), dtype=np.float32) < lag
        w = np.where(hit, 0.1 * rng.random((S, U), dtype=np.float32), w); rem &= ~hit; orig &= ~hit
    nextC = np.broadcast_to(fleet["next_c"], (S, U)).copy() if "next_c" in fleet else None
    out = dict(road=np.zeros(S), shop=np.zeros(S), reman_shop=np.zeros(S), planned=np.zeros(S),
               traded=np.zeros(S), unit_road=np.zeros(U), unit_shop=np.zeros(U), road_over_500k=np.zeros(S), road_m=np.zeros((S, 12)), miles=np.zeros(S))
    live = np.ones((S, U), bool)
    if plan is not None:
        order = np.argsort(-plan["reserve_value"].max(1))
        used_res = np.zeros(S)
        cur_month = -1
    for k in range(steps):
        d0 = start + pd.Timedelta(days=step * k)
        on = d0 >= count_from
        mth = (d0.year - count_from.year) * 12 + d0.month - count_from.month
        if paths is not None:
            mi, duty = np.broadcast_to(paths["miles"][k], (S, U)), np.broadcast_to(paths["duty"][k], (S, U))
        else:
            for code, d in ((0, "OTR"), (1, "REG")):
                h = 1 - np.exp(-step * trans[d][np.minimum(tind // 180, len(trans[d]) - 1).astype(int)])
                mv = (duty == code) & (rng.random((S, U), dtype=np.float32) < h) & live
                new = np.where(rng.random((S, U), dtype=np.float32) < trans["OTR_to_REG"], 1, 2) if code == 0 else np.full((S, U), 2)
                pace = np.where(mv, pace * duty_pace[new] / duty_pace[code], pace)
                duty = np.where(mv, new, duty); tind = np.where(mv, 0, tind)
            tind += step
            mi = pace * step * live
        odo = odo + mi
        inc = PHI[r0, duty] * mi / 1e5
        H = np.where(rem, er * ((w + inc) ** br - w ** br), e * ((w + inc) ** b - w ** b))
        w = w + inc
        fail = (rng.random((S, U), dtype=np.float32) < 1 - np.exp(-H)) & live
        isroad = fail & (rng.random((S, U), dtype=np.float32) < SH[r0, duty])
        ours = fail & (~isroad | (rng.random((S, U), dtype=np.float32) < own_shop_road))
        rfit = ours & (rng.random((S, U), dtype=np.float32) < reman_share)
        w[fail] = 0; rem = np.where(fail, rfit, rem); orig &= ~fail
        if on:
            nr = isroad.sum(1)
            out["road"] += nr; out["shop"] += (fail & ~isroad).sum(1)
            out["reman_shop"] += (rfit & ~isroad).sum(1); out["miles"] += mi.sum(1)
            out["unit_road"] += isroad.sum(0); out["unit_shop"] += (fail & ~isroad).sum(0)
            out["road_over_500k"] += (isroad & (odo > C.OLD_TRADE_MI)).sum(1)
            if mth < 12: out["road_m"][:, mth] += nr
        if plan is not None and on and mth < 12:
            if mth != cur_month:                                                 # slots left for standby trucks
                due = (plan["month"] == mth) & orig & live
                cap_res = np.maximum(plan["slots"] - due.sum(1), 0); used_res[:] = 0; cur_month = mth
            c = (odo >= nextC) & live
            sched = c & orig & (plan["month"] >= 0) & (nextC == plan["at_odo"])
            stand = c & orig & (plan["month"] < 0)
            idx = np.clip(((nextC - fleet["next_c"]) / C.C_INTERVAL).astype(int), 0, plan["reserve_value"].shape[1] - 1)
            stand &= plan["reserve_value"][np.arange(U), idx] > 0
            so = stand[:, order]
            take = so & (np.cumsum(so, 1) <= (cap_res - used_res)[:, None])
            used_res += take.sum(1)
            res = np.zeros_like(stand); res[:, order] = take
            sw = sched | res
            out["planned"] += sw.sum(1)
            w[sw] = 0; rem &= ~sw; orig &= ~sw
            nextC = np.where(c, nextC + C.C_INTERVAL, nextC)
        if paths is None:
            gone = live & (odo >= C.TRADE_MI)
            if on: out["traded"] += gone.sum(1)
            live &= ~gone
        else:
            live = np.broadcast_to(paths["live"][k], (S, U)) if k + 1 < steps else live
    return out
