"""Step 4. Pump state of every tractor today, FY forecast under each scenario, the unit list, and back-tests."""
import os, pickle, numpy as np, pandas as pd, config as C
from common import *
from step3_interval import life_cost, rule_mask, move_rates, H
from scipy.optimize import linear_sum_assignment


def unseen_road_jobs(U, th, pr, ev, odo, asof):
    """Chance each tractor has had a road pump change whose vendor invoice has not posted yet."""
    v = ev[ev.reason == "BD"]; lag = np.sort((v.posted - v.opened).dt.days.values); vs = len(v) / max(ev.road.sum(), 1)
    days = np.arange(3, C.MAX_LAG, 7); out = np.zeros(len(U))
    for j in days:
        late = 1 - np.searchsorted(lag, j, "right") / len(lag)
        b = U.pump_mi.values - U.mi_day.values * (j - 3.5); a = np.maximum(b - 7 * U.mi_day.values, 0); b = np.maximum(b, 0)
        for d in DUTIES:
            for r in (False, True):
                m = (U.duty == d).values & ((U.pump_type == "REMAN").values == r)
                out[m] += (cumhaz(th, d, a[m], b[m], r) * pr[d] * vs * late)
    return np.clip(out, 0, .5)


def old_pump_posterior(D, odo, U, th):
    """Tractors older than the system with no pump change on file: probability for each possible install mileage."""
    P = {}; h = 5000
    for r in U[U.history == "UNKNOWN"].itertuples():
        du = D["duty"][D["duty"].vin == r.vin]; go = ts(C.SYSTEM_GO); o0 = odo.at(r.vin, go); now = r.odo
        mi = lambda d: odo.at(r.vin, d) if d >= go else o0 * max((d - r.in_service).days, 0) / max((go - r.in_service).days, 1)
        e = [mi(d) for d in du.effective_date]; n = int(now // h) + 1; n0 = int(o0 // h); s = np.arange(n) * h
        dix = [DUTIES.index(du.duty_code.iloc[max(np.searchsorted(e, q, "right") - 1, 0)]) for q in s]; k = np.exp(th[4])
        w = np.zeros(n + 1); w[0] = 1.0                           # w[j] = chance current pump went in at bin j
        for i in range(n):
            j = np.arange(i + 1); t0 = (i - j) * h / 1e5
            p = 1 - np.exp(-np.exp(th[dix[i]]) * ((t0 + h / 1e5) ** k - t0 ** k)); lost = (w[: i + 1] * p).sum(); w[: i + 1] *= 1 - p
            if i < n0: w[i + 1] += lost                           # replaced before the records start; afterwards we would have seen it
        w = w[:n] / w[:n].sum(); P[r.vin] = (np.maximum(now - s, 0), w)
    return P


def fleet_state(D, odo, S, ev, th, pr):
    """One row per active tractor: miles, pump miles, type, duty, miles a day, next C service."""
    asof = D["asof"]; M = D["master"]; act = M[M.disp_date.isna()].set_index("vin")
    cur = S.sort_values(["vin", "seg_end_date", "pump_no"]).groupby("vin").tail(1).set_index("vin").loc[act.index]
    last = D["duty"].groupby("vin").tail(1).set_index("vin").loc[act.index]
    U = act[["unit_no", "engine", "model_year", "in_service"]].copy(); U["duty"] = last.duty_code; U["domicile"] = last.domicile
    U["odo"] = [odo.at(v, asof) for v in U.index]
    raw = np.array([odo.rate(v, since=last.effective_date[v], default=np.nan) for v in U.index]); span = np.array([min(365, (asof - max(last.effective_date[v], U.in_service[v])).days) for v in U.index])
    U["raw"] = raw; mean = U.groupby("duty").raw.transform("mean"); U["mi_day"] = np.where(np.isnan(raw), mean, (raw * span + mean * 60) / (span + 60)); U = U.drop(columns="raw")
    U["pump_type"] = cur.pump_type; U["pump_no"] = cur.pump_no; U["history"] = cur.history; U["install_date"] = cur.install_date; U["install_wo"] = cur.install_wo
    U["install_odo"] = cur.install_tractor_mi; U["pump_mi"] = U.odo - cur.install_tractor_mi
    U["since"] = [odo.at(v, ts(C.SYSTEM_GO)) if h == "UNKNOWN" else np.nan for v, h in zip(U.index, U.history)]
    U["dash_low_by"] = [odo.resets[v][1] if v in odo.resets else 0 for v in U.index]
    c = D["wo"][D["wo"].line_desc == "PM-C SERVICE"].groupby("vin").opened.max()
    lastc = np.array([round(odo.at(v, c[v]) / C.C_INTERVAL) * C.C_INTERVAL if v in c.index else 0 for v in U.index])
    U["next_c"] = np.maximum(lastc + C.C_INTERVAL, (U.odo // C.C_INTERVAL) * C.C_INTERVAL)
    U.loc[U.next_c < U.odo - 5000, "next_c"] += C.C_INTERVAL
    U = U.reset_index(); U["p_unseen"] = unseen_road_jobs(U, th, pr, ev, odo, asof)
    return U


def simulate(U, post, B, BP, rng_seed, start, months, trade, reman_share, plan=None, cap=None, wa_rate=0.0, loss_rate=0.0, nsim=None, moves=None, fixed=None):
    """Month-by-month simulation of the fleet from the extract date. plan = one entry per month: (row numbers in priority order, C mileage). Each month the first `cap` tractors on
    the list that still have their old pump get the job, so a reserve steps in when a listed pump has already failed."""
    nsim = nsim or C.N_SIM; n = len(U); chunk = 250; nm = len(months)
    road = np.zeros((nsim, nm)); shop = np.zeros((nsim, nm)); shopr = np.zeros((nsim, nm)); done = np.zeros((nsim, nm)); unit_road = np.zeros(n); exits = np.zeros(nsim)
    dix0 = U.duty.map({d: i for i, d in enumerate(DUTIES)}).values; dm = np.array([U.mi_day[U.duty == d].mean() for d in DUTIES])
    cap = cap or C.SLOTS_PER_MONTH; unk = [i for i, v in enumerate(U.vin) if v in post]
    for s0 in range(0, nsim, chunk):
        rng = np.random.default_rng([rng_seed, s0]); k = min(chunk, nsim - s0)
        ix = rng.integers(0, len(B), k); T = B[ix] if fixed is None else np.tile(fixed[0], (k, 1)); Pq = BP[ix] if fixed is None else np.tile(fixed[1], (k, 1))
        kn, kr = np.exp(T[:, 4])[:, None], np.exp(T[:, 5])[:, None]
        od = np.tile(U.odo.values, (k, 1)); age = np.tile(U.pump_mi.values, (k, 1)); ty = np.tile((U.pump_type == "REMAN").values, (k, 1)); dx = np.tile(dix0, (k, 1))
        for i in unk: a, w = post[U.vin[i]]; age[:, i] = rng.choice(a, k, p=w)
        un = rng.random((k, n)) < U.p_unseen.values; age = np.where(un, np.minimum(rng.random((k, n)) * 60, U.mi_day.values * 60 * rng.random((k, n))) , age); ty &= ~un
        fresh = un.copy()
        tp = np.maximum(trade + C.TRADE_SD * rng.standard_normal((k, n)), od + rng.random((k, n)) * 8000); alive = np.ones((k, n), bool); rows = np.arange(k)[:, None]
        for m, (d0, d1) in enumerate([(start, months[0][0])] + months):
            days = (d1 - d0).days; mm = m - 1
            if days <= 0: continue
            mult = 1.0 if moves is None else dm[dx] / dm[dix0]
            mi_ = U.mi_day.values * days * mult; mi_ = np.broadcast_to(mi_, (k, n))
            isp = np.zeros(n, bool); pc = np.zeros(n)
            if plan is not None and mm >= 0: isp[plan[mm][0]] = True; pc[plan[mm][0]] = plan[mm][1]
            frac = np.where(isp, np.clip((pc - od) / np.maximum(mi_, 1), 0, 1), 1.0)
            for sub in (0, 1):
                if sub == 1 and not isp.any(): break
                cols = slice(None) if sub == 0 else np.where(isp)[0]
                st = (mi_ * frac if sub == 0 else mi_ * (1 - frac))[:, cols]; a0 = age[:, cols]; t_ = ty[:, cols]; dd = dx[:, cols]
                kk = np.where(t_, kr, kn); e = T[rows, dd] + t_ * T[:, 3][:, None]
                haz = np.exp(e) * (((a0 + st) / 1e5) ** kk - (a0 / 1e5) ** kk); u1, u2, u3, u4 = (rng.random(a0.shape) for _ in range(4))
                live = alive[:, cols] & (od[:, cols] + st * .5 < tp[:, cols])
                f = live & (u1 < 1 - np.exp(-haz)); rd = f & (u2 < Pq[rows, dd]); sh = f & ~rd
                wa = live & ~f & (u4 < wa_rate * st); newr = (sh | wa) & (u3 < reman_share)
                if mm >= 0:
                    road[s0:s0 + k, mm] += rd.sum(1); shop[s0:s0 + k, mm] += sh.sum(1); shopr[s0:s0 + k, mm] += (sh & newr).sum(1)
                    unit_road[cols] += rd.sum(0)
                ch = f | wa; age[:, cols] = np.where(ch, st * u3, a0 + st); ty[:, cols] = np.where(ch, newr, t_); fresh[:, cols] |= ch; od[:, cols] = od[:, cols] + st
                if sub == 0 and isp.any():
                    c = plan[mm][0]; do = alive[:, c] & (od[:, c] < tp[:, c]) & ~fresh[:, c]; do &= np.cumsum(do, 1) <= cap
                    age[:, c] = np.where(do, 0, age[:, c]); ty[:, c] &= ~do; done[s0:s0 + k, mm] += do.sum(1); fresh[:, c] |= do
            alive &= (od < tp) & (rng.random((k, n)) > loss_rate * days / 365)
            if moves is not None:
                o = U.odo.values; bd = [moves(float(b) * 50000) for b in range(12)]
                q = np.minimum(od // 50000, 11).astype(int); z = rng.random((k, n)); nd = dx.copy()
                for x, dn in enumerate(DUTIES):
                    acc = np.zeros((k, n))
                    for y, en in enumerate(DUTIES):
                        if x == y: continue
                        r_ = np.array([bd[b][dn][en] for b in range(12)])[q] * mi_ / H; nd = np.where((dx == x) & (z >= acc) & (z < acc + r_), y, nd); acc += r_
                dx = nd
        exits[s0:s0 + k] = (~alive).sum(1)
    return dict(road=road, shop=shop, shop_reman=shopr, planned=done, unit_road=unit_road / nsim, exits=exits)


def make_list(U, post, th, pr, K, fy0, asof):
    """Every C service each due pump passes in the budget year, the saving from changing it there, and the best use of the slots."""
    U = U.copy(); d0 = (fy0 - asof).days; fy1 = fy0 + pd.DateOffset(years=1); cand = []; cache = {}
    U["odo_fy"] = U.odo + U.mi_day * d0; U["pump_fy"] = U.pump_mi + U.mi_day * d0
    def table(d, ov):
        key = (d, tuple(sorted(ov.items())))
        if key not in cache: cache[key] = life_cost(th, pr, K, d, C.RULE[d], override=ov, store=True)[2]
        return cache[key]
    def val(tab, o, a, ty): s = int(min(round(o / H), C.TRADE_MI / H - 1)); return np.interp(a, np.arange(len(tab[s][ty])) * H, tab[s][ty])
    for i, r in U.iterrows():
        vis = []; c = r.next_c
        while c < C.TRADE_MI - 5000:
            dt = asof + pd.Timedelta(days=max((c - r.odo) / r.mi_day, 0))
            if dt >= fy1: break
            if dt >= fy0: vis.append((int(c), dt))
            c += C.C_INTERVAL
        if not vis: continue
        none = {c: "skip" for c, _ in vis}; ty = int(r.pump_type == "REMAN")
        ages, wts = (post[r.vin][0] + r.mi_day * d0, post[r.vin][1]) if r.vin in post else (np.array([r.pump_fy]), np.array([1.0]))
        for c, dt in vis:
            am = ages + c - r.odo_fy; due = bool((wts * rule_mask(am, c, C.RULE[r.duty], C.TRADE_MI)).sum() >= .5) and not ty
            ov = {**none, c: "force"} if (due or ty) else {**none, c: "force"}
            # after a failure the new pump is not due, so 'force' only bites on the pump in place now: handle by weighting with survival
            W0 = (wts * val(table(r.duty, none), r.odo_fy, ages, ty)).sum()
            W1 = (wts * job_value(th, pr, K, r.duty, r.odo_fy, ages, ty, c, none, table, val)).sum()
            cand.append(dict(i=i, c_mi=c, visit=dt, month=(dt.year - fy0.year) * 12 + dt.month - fy0.month, due=due, reman=bool(ty), saving=W0 - W1, pump_at_visit=float((wts * am).sum()),
                             p_fail_before_next=float((wts * (1 - np.exp(-cumhaz(th, r.duty, am, am + min(C.C_INTERVAL, C.TRADE_MI - c), bool(ty))))).sum())))
    X = pd.DataFrame(cand); E = X[X.due & (X.saving > 0)]
    cost = np.zeros((len(E.i.unique()), 12 * C.SLOTS_PER_MONTH)); ui = {u: k for k, u in enumerate(E.i.unique())}
    for r in E.itertuples(): cost[ui[r.i], r.month * C.SLOTS_PER_MONTH:(r.month + 1) * C.SLOTS_PER_MONTH] = r.saving
    a, b = linear_sum_assignment(-cost); inv = {k: u for u, k in ui.items()}; pick = {(inv[x], y // C.SLOTS_PER_MONTH) for x, y in zip(a, b) if cost[x, y] > 0}
    X["scheduled"] = [(r.i, r.month) in pick and r.due for r in X.itertuples()]
    return U, X


def job_value(th, pr, K, d, o0, ages, ty, c, none, table, val):
    """Expected cost from now if the pump in place is changed at tractor mileage c, unless it fails first."""
    base = table(d, none); out = np.zeros(len(ages)); n = max(int(round((c - o0) / H)), 1); st = (c - o0) / n
    surv = np.ones(len(ages)); fc = pr[d] * K["road"]["total"] + (1 - pr[d]) * K["shop_unplanned"]["total"]
    for j in range(n):
        p = 1 - np.exp(-cumhaz(th, d, ages + j * st, ages + (j + 1) * st, bool(ty))); om = o0 + (j + 1) * st
        out += surv * p * (fc + val(base, om, 0.0, 0)); surv *= 1 - p
    return out + surv * (K["planned_C"]["total"] + val(base, c, 0.0, 0))


def plan_months(X):
    """Per month: scheduled tractors by saving, then reserves by saving."""
    on = set(X[X.scheduled].i); P = []
    for m in range(12):
        g = X[(X.month == m) & X.due & (X.saving > 0)]; a = g[g.scheduled].sort_values("saving", ascending=False); b = g[~g.i.isin(on)].sort_values("saving", ascending=False)
        z = pd.concat([a, b]).drop_duplicates("i"); P.append((z.i.values.astype(int), z.c_mi.values.astype(float)))
    return P


def months_from(start, n=12):
    e = [start + pd.DateOffset(months=i) for i in range(n + 1)]; return list(zip(e[:-1], e[1:]))


def rates(D, S, ev, cut):
    mi_all = (S.tractor_mi_end - S.tractor_mi_start).sum(); m = D["master"]
    yrs = (S.seg_end_date - S.seg_start_date).dt.days.sum() / 365
    return float((ev.reason == "WA").sum() / mi_all), float((m.disp_reason == "TOTAL LOSS").sum() / yrs)


def backtest(inp, asof, full_ev, full_D, seed):
    """Rebuild everything as it looked on a past date, forecast the next 12 months, compare with what happened."""
    D = load(inp, asof); odo = Odo(D); ev = pump_events(D, odo); cut = D["asof"] - pd.Timedelta(days=C.MAX_LAG); S = build_segments(D, odo, ev, cut)
    F = S[S.use_in_fit == 1].reset_index(drop=True); rng = np.random.default_rng(seed); th = fit(F)[0]; pr = road_share(S, cut); vs = S.vin.unique(); B, BP = [], []
    for _ in range(60):
        w = dict(zip(vs, np.bincount(rng.integers(0, len(vs), len(vs)), minlength=len(vs)).astype(float)))
        B.append(fit(F, F.vin.map(w).values, th0=th)[0]); BP.append([road_share(S, cut, w)[d] for d in DUTIES])
    U = fleet_state(D, odo, S, ev, th, pr); post = old_pump_posterior(D, odo, U, th); wa, tl = rates(D, S, ev, cut)
    ih = ev[(ev.shop != "VEND") & ev.reason.isin(["PF", "UR", "WA"]) & (ev.opened > D["asof"] - pd.Timedelta(days=365))]; rs = float((ih.pump_type == "REMAN").mean())
    st = D["asof"] + pd.Timedelta(days=1); r = simulate(U, post, np.array(B), np.array(BP), seed, D["asof"], months_from(st), 500_000, rs, wa_rate=wa, loss_rate=tl, nsim=1000)
    y = full_ev[full_ev.vin.isin(U.vin) & full_ev.fail & (full_ev.opened >= st) & (full_ev.opened < st + pd.DateOffset(years=1))]; q = lambda x: [float(x.mean()), *np.quantile(x, [.025, .975])]
    return dict(asof=str(D["asof"].date()), tractors=len(U), failures_fit=int(F.failed.sum()), road_actual=int(y.road.sum()), road=q(r["road"].sum(1)), shop_actual=int((~y.road).sum()), shop=q(r["shop"].sum(1)))


def run(inp, out, work):
    D, odo, ev, S, cut = pickle.load(open(os.path.join(work, "s1.pkl"), "rb")); R = pickle.load(open(os.path.join(work, "s2.pkl"), "rb")); R3 = pickle.load(open(os.path.join(work, "s3.pkl"), "rb"))
    K, th, pr, B, BP, rs = R3["K"], R["th"], R["pr"], R["B"], R["BP"], R3["reman_share"]; fy0 = ts(C.FY_START); asof = D["asof"]
    U = fleet_state(D, odo, S, ev, th, pr); post = old_pump_posterior(D, odo, U, th); wa, tl = rates(D, S, ev, cut)
    U, X = make_list(U, post, th, pr, K, fy0, asof)
    plan = plan_months(X); anyplan = plan_months(X.assign(scheduled=False))
    mo = months_from(fy0); kw = dict(wa_rate=wa, loss_rate=tl); sc = {}
    sc["as_is"] = simulate(U, post, B, BP, 11, asof, mo, C.TRADE_MI, rs, **kw)
    sc["recommended"] = simulate(U, post, B, BP, 11, asof, mo, C.TRADE_MI, 0.0, plan=plan, **kw)
    sc["new_only"] = simulate(U, post, B, BP, 11, asof, mo, C.TRADE_MI, 0.0, **kw)
    sc["as_is_moves"] = simulate(U, post, B, BP, 12, asof, mo, C.TRADE_MI, rs, moves=move_rates(S[S.seg_start_date < cut]), nsim=1000, **kw)
    sc["all_due"] = simulate(U, post, B, BP, 11, asof, mo, C.TRADE_MI, 0.0, plan=anyplan, cap=10_000, nsim=1000, **kw)
    sc["trade500"] = simulate(U, post, B, BP, 13, asof, mo, 500_000, rs, nsim=1000, **kw)
    bt = [backtest(inp, a, ev, D, 50 + i) for i, a in enumerate(["2022-11-05", "2023-11-05", "2024-11-05"])]
    U["p_road_fy"] = sc["as_is"]["unit_road"]
    pickle.dump(dict(U=U, X=X, sc=sc, bt=bt, post=post, wa=wa, tl=tl), open(os.path.join(work, "s4.pkl"), "wb"))
    q = lambda x: (round(x.mean(), 1), np.quantile(x, [.025, .1, .9, .975]).round(1))
    for k, r in sc.items():
        sh = r["shop"].sum(1); sr = r["shop_reman"].sum(1); usd = r["road"].sum(1) * K["road"]["total"] + sh * K["shop_unplanned"]["total"] - sr * K["reman_saving"] + r["planned"].sum(1) * K["planned_C"]["total"]
        print(k, "road", q(r["road"].sum(1)), "shop", q(sh), "planned", q(r["planned"].sum(1)), "$", q(usd), "exits", r["exits"].mean())
    print("unseen", U.p_unseen.sum(), "unknown", len(post), "wa/M", wa * 1e6, "loss/yr", tl); print("due units", X[X.due].i.nunique(), "scheduled", X.scheduled.sum(), X[X.scheduled].groupby("month").size().tolist()); print(X[X.scheduled].groupby(X.i.map(U.duty)).agg(n=("saving", "size"), s=("saving", "mean"), t=("saving", "sum"), a=("pump_at_visit", "mean")))
    print("reman saving if changed", X[X.reman].saving.describe()); print(*bt, sep="\n")
