"""Run slates of works forward 2026-2066 and cost them on the FS-14 basis."""
import numpy as np
import statsmodels.api as sm
from vk_data import V, A, A1, A2, FARM_SHARE
from vk_model import month_step
from vk_fit import as_params

Y0, Y1, YEND = 2026, 2027, 2066
FY = np.arange(Y0, YEND + 1)

# every price and rule, with its source file
ASSUME = dict(
    nominal=0.073, escalation=0.0235,                      # 11
    limit=35.0,                                            # 02
    daf_capital=58.0, daf_interim=2.4, daf_running=3.1,    # 02, $M
    output_ML=11000.0,                                     # 07
    til_grant=7.7, til_full=14.0, til_om=0.12,             # 09, $M
    til_cap_mgd=0.44, til_new_mgl=0.15,                    # 09
    alum_mob=0.35, alum_base=27.0, alum_buffered=44.0,     # 08, $M and $/kg Al
    dose=15.0, bound_lo=0.70, bound_hi=0.90,               # 08 (mean 80%)
    oxy_capital=6.8, oxy_om=0.45, oxy_cut=0.60,            # 10
    farm_cost={"core": 0.33, "full": 0.62}, farm_share={"core": 0.45, "full": 0.80},  # 06
    farm_start=2028, surplus_now=8.1, surplus_enrolled=-1.8, kg_per_stp=18.0, buffer_cut=0.22,  # 06
    product="buffered",
)


def slate(name, label="", til=None, alum=(), oxy=False, farm=None, react=None):
    """til: None, ('grant',2030) or ('full',year in service). alum: ((year,'both'|'z1'|'z2'),...).
    react: (threshold, lead years) calls in both-zone alum after a year whose mean passes the threshold."""
    return dict(name=name, label=label, til=til, alum=tuple(alum), oxy=oxy, farm=farm, react=react)


def cost_line(costs):
    """Treatment $ per ML (2026 $) = a + b*TP, month effects averaged by output."""
    d = costs[~costs.storm]
    X = np.c_[np.ones(len(d)), d.TP.values]
    wk = np.array([(d.m == k).values for k in range(2, 13)]).T.astype(float)
    r = sm.OLS(d.unit.values, np.c_[X, wk]).fit()
    w = costs.groupby("m").ML.sum(); w = w / w.sum()
    a = r.params[0] + (r.params[2:] * w.loc[2:].values).sum()
    sq = sm.OLS(d.unit.values, np.c_[X, wk, (d.TP.values - 20) ** 2]).fit()
    return dict(a=a, b=r.params[1], se_b=r.bse[1], r2=r.rsquared, n=len(d), t_square=sq.tvalues[-1])


def load_rule(t, soil):
    """ln(annual tributary load / soil factor) = a + b ln(annual flow) + e."""
    an = t.groupby("y")[["Q", "Ltrib"]].sum()
    sf = soil["factor"](an.index.values)
    r = sm.OLS(np.log(an.Ltrib.values / sf), sm.add_constant(np.log(an.Q.values))).fit()
    lq = np.log(an.Q.values)
    return dict(coef=r.params, cov=r.cov_params(), sd=np.sqrt(r.scale), mu=lq.mean(), sdq=lq.std(ddof=1),
                n=len(lq), annual=an.assign(soil=sf), se=r.bse)


class Future:
    """Common random draws used for every slate: parameters, end-2025 state, weather, sampling error."""
    def __init__(s, D, F, rule, cost, n=10000, seed=2026, annual_sd=0.02, boot=False,
                 dmu=0.0, sdscale=1.0):
        from vk_model import hindcast
        rng = np.random.default_rng(seed)
        th = F["draws"][rng.choice(len(F["draws"]), n, replace=n > len(F["draws"]))]
        s.n, s.p = n, as_params(th)
        _, _, s.P0, s.M0 = hindcast(s.p, D["t"])
        s.share1 = D["cores"].share1.mean()
        T, nY = D["t"], len(FY)
        sig = rule["sdq"] * np.sqrt((rule["n"] - 1) / rng.chisquare(rule["n"] - 1, n))
        mu = rule["mu"] + sig / np.sqrt(rule["n"]) * rng.standard_normal(n)
        mu = mu + dmu; sig = sig * sdscale                             # sensitivity cases only
        lq = mu + sig * rng.standard_normal((nY, n))
        co = rng.multivariate_normal(rule["coef"], rule["cov"], n)
        ll = co[:, 0] + co[:, 1] * lq + rule["sd"] * rng.standard_normal((nY, n))
        hist = rng.integers(0, rule["n"], (nY, n))                    # a recorded year gives the monthly pattern
        Qm = T.Q.values.reshape(-1, 12); Lm = T.Ltrib.values.reshape(-1, 12)
        if boot:                                                       # recorded years replayed as they were
            an = rule["annual"]
            lq = np.log(an.Q.values)[hist]; ll = np.log(an.Ltrib.values / an.soil.values)[hist]
        s.Q, s.L = np.exp(lq), np.exp(ll)                              # load at 2025 soils
        s.shQ = (Qm / Qm.sum(1, keepdims=True))[hist]; s.shL = (Lm / Lm.sum(1, keepdims=True))[hist]
        s.err = np.exp(annual_sd * rng.standard_normal((nY, n)))
        s.eff = rng.random(n)
        s.cost, s.soil = cost, D["soil"]
        s.mgd25, s.mgl = D["li"]["mgd2025"], D["li"]["mgl"]


def field_factor(y, farm, a, today):
    """Farm-field runoff P relative to 2025: soil test P drift, enrolment in thirds, buffers."""
    up, dn = a["surplus_now"] / a["kg_per_stp"], a["surplus_enrolled"] / a["kg_per_stp"]
    base = (today + up * (y - 2025)) / today
    if farm is None:
        return base
    tot, sh = 0.0, a["farm_share"][farm]
    for k in range(3):
        e = a["farm_start"] + k
        if y >= e:
            stp = today + up * (e - 2025) + dn * (y - e)
            tot += sh / 3 * (1 - a["buffer_cut"]) * stp / today
        else:
            tot += sh / 3 * base
    return tot + (1 - sh) * base


def tilford_load(y, upgraded, a, fut):
    mgd = min(fut.mgd25 + (a["til_cap_mgd"] - fut.mgd25) * (y - 2025) / 5, a["til_cap_mgd"])
    return mgd * 3.785412 * 365.25 * (a["til_new_mgl"] if upgraded else fut.mgl)


def run(sl, fut, over=None, trace=False):
    """Simulate one slate. Money in $M of 2026, present value at 2026."""
    a = dict(ASSUME); a.update(over or {})
    n = fut.n
    rr = a.get("real", (1 + a["nominal"]) / (1 + a["escalation"]) - 1)
    price = a["alum_buffered"] if a["product"] == "buffered" else a["alum_base"]
    eff = a["bound_lo"] + (a["bound_hi"] - a["bound_lo"]) * fut.eff
    p = dict(fut.p)
    sh = fut.share1
    c = np.array([sh * A / A1, (1 - sh) * A / A2])[:, None]
    p["c"], p["wz"] = c, np.array([A1, A2])[:, None] / A
    P, M = fut.P0.copy(), fut.M0 * c
    order = np.full(n, 9999)
    prev = np.zeros(n, bool)
    nY = len(FY)
    items = ["treatment", "tilford", "alum", "oxygenation", "farm", "daf_capital", "interim", "daf_running"]
    C = {k: np.zeros((nY, n)) for k in items}
    cap = np.zeros((nY, n)); Pa = np.zeros((nY, n)); Ma = np.zeros((nY, n)); Lx = np.zeros((nY, n))
    alum = {}
    for y, z in sl["alum"]:
        alum.setdefault(y, []).append(z)
    callyr = np.full(n, 9999)
    started = np.zeros(n, bool)      # Tilford
    for k, y in enumerate(FY):
        free = order >= y                                    # no order before this year: new works may start
        til_on = np.zeros(n, bool)
        if sl["til"]:
            kind, ys = sl["til"]
            full = a["til_grant"] if kind == "grant" else a["til_full"]
            if y == ys - 2:
                started = free.copy()
            if y in (ys - 2, ys - 1):
                C["tilford"][k] += started * full / 2; cap[k] += started * full / 2
            if y >= ys:
                til_on = started; C["tilford"][k] += started * a["til_om"]
        farm_on = None
        if sl["farm"] and y >= a["farm_start"]:
            if y == a["farm_start"]:
                fut_farm = free.copy()
            farm_on = fut_farm; C["farm"][k] += farm_on * a["farm_cost"][sl["farm"]]
        oxy_on = np.zeros(n, bool)
        if sl["oxy"]:
            if y == 2028:
                oxy_s = free.copy(); C["oxygenation"][k] += oxy_s * a["oxy_capital"]; cap[k] += oxy_s * a["oxy_capital"]
            if y >= 2029:
                oxy_on = oxy_s; C["oxygenation"][k] += oxy_on * a["oxy_om"]
        ff = field_factor(y, None, a, fut.soil["today"])
        if farm_on is not None:
            ff = np.where(farm_on, field_factor(y, sl["farm"], a, fut.soil["today"]), ff)
        La = fut.L[k] * ((1 - FARM_SHARE) + FARM_SHARE * ff)
        Lt = np.where(til_on, tilford_load(y, True, a, fut), tilford_load(y, False, a, fut))
        Lx[k] = La + Lt
        cut = 1 - a["oxy_cut"] * oxy_on
        tot = np.zeros(n)
        doz = [np.zeros(n, bool), np.zeros(n, bool)]
        for z in alum.get(y, []):
            for i, nm in enumerate(("z1", "z2")):
                if z in (nm, "both"):
                    doz[i] |= free
        if sl["react"]:
            hit = (callyr == y) & free
            doz[0] |= hit; doz[1] |= hit
        for i in range(12):
            if i == 4 and (doz[0].any() or doz[1].any()):    # placed April to early June
                kg = np.zeros(n)
                for z, area in ((0, A1), (1, A2)):
                    kg += doz[z] * M[z] * area * a["dose"] * 1000
                    M[z] = np.where(doz[z], M[z] * (1 - eff), M[z])
                cst = (doz[0] | doz[1]) * a["alum_mob"] + kg * price / 1e6
                C["alum"][k] += cst; cap[k] += cst
            P, M, mean = month_step(P, M, La * 12 * fut.shL[k, :, i] + Lt, fut.Q[k] * 12 * fut.shQ[k, :, i], p, cut)
            tot += mean / 12
        Pa[k] = tot; Ma[k] = (p["wz"] * M).sum(0)
        meas = tot * fut.err[k]
        if sl["react"]:
            thr, lead = sl["react"]
            new = (meas > thr) & (callyr == 9999)
            callyr[new] = y + lead
        # ordinary treatment and DAF
        since = y - order                                    # 1-4 construction, 5+ running
        con, done = (since >= 1) & (since <= 4), since >= 5
        pt = np.where(con, np.minimum(tot, a["limit"]), tot)
        C["treatment"][k] = np.where(done, 0, a["output_ML"] * (fut.cost["a"] + fut.cost["b"] * pt) / 1e6)
        C["daf_capital"][k] = con * a["daf_capital"] / 4
        C["interim"][k] = con * a["daf_interim"]
        C["daf_running"][k] = done * a["daf_running"]
        over_ = meas > a["limit"]
        order = np.where((order == 9999) & over_ & prev, y, order)
        prev = over_
    df = (1 + rr) ** -(FY - 2026.0); df[FY < Y1] = 0
    pv = {k: (v * df[:, None]).sum(0) for k, v in C.items()}
    tot = sum(pv.values())
    w = (FY >= 2028) & (FY <= 2032)
    ok = order >= 2032
    out = dict(name=sl["name"], label=sl["label"], p2035=(order <= 2035).mean(), p2066=(order <= 2066).mean(),
               epv=tot.mean(), epv_se=tot.std() / np.sqrt(n), pv5=np.quantile(tot, .05), pv50=np.median(tot), pv95=np.quantile(tot, .95),
               parts={k: v.mean() for k, v in pv.items()},
               cap2832=cap[w][:, ok].sum(0).mean(), cap2832_p95=np.quantile(cap[w][:, ok].sum(0), .95),
               cap2832_exp=cap[w].sum(0).mean(),
               cap3337=cap[(FY >= 2033) & (FY <= 2037)][:, order >= 2037].sum(0).mean(),
               capyr={int(y): cap[FY == y][0][ok].mean() for y in range(2028, 2038)}, spec=sl)
    if trace:
        out.update(order=order, P=Pa, M=Ma, L=Lx, pv=tot, cap=cap, C=C)
    return out
