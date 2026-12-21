"""Step 2. Fit pump life by duty and pump type, with tractor-level bootstrap, checks and the reman comparison."""
import os, pickle, numpy as np, pandas as pd, config as C
from common import *
from scipy.stats import chi2

def mi(x): return x / 1e6
def band_table(F, by, edges):
    r = []
    for k, g in F.groupby(by):
        for lo, hi in zip(edges[:-1], edges[1:]):
            ex = (g.pump_mi_end.clip(lo, hi) - g.pump_mi_start.clip(lo, hi)).sum()
            q = g[(g.failed == 1) & (g.pump_mi_end > lo) & (g.pump_mi_end <= hi)]
            r.append((k, lo, hi, mi(ex), len(q), int(q.road_breakdown.sum())))
    return pd.DataFrame(r, columns=["group", "from_mi", "to_mi", "million_mi", "failures", "road"])

def nelson(g, weights=None):
    """Nelson-Aalen with late entry; returns miles, cumulative hazard, variance, number at risk."""
    t = np.sort(g.pump_mi_end[g.failed == 1].values); a = np.sort(g.pump_mi_start.values); b = np.sort(g.pump_mi_end.values)
    n = np.searchsorted(a, t, "left") - np.searchsorted(b, t, "left"); ok = n > 0
    return t[ok], np.cumsum(1 / n[ok]), np.cumsum(1 / n[ok] ** 2), n[ok]

def tractor_weights(F, rng):
    v = F.vin.unique(); return dict(zip(v, np.bincount(rng.integers(0, len(v), len(v)), minlength=len(v)).astype(float)))

def prior_check(D, odo, S, th, pr, cut, rng, nsim=150):
    """Tractors left out of the fit (pump history before 07/2020 unknown): simulate each from mile 0 and compare
    failures inside the observed window with what the work orders show."""
    S = S[S.seg_start_date < cut]; x = S[S.vin.isin(S[S.history == "UNKNOWN"].vin)].copy()
    firstd = D["duty"].groupby("vin"); h = 5000; n = 112; path = {}
    g = x.groupby("vin"); vins = list(g.groups); lo = g.tractor_mi_start.min().loc[vins].values; hi = g.tractor_mi_end.max().loc[vins].values
    open_d = g.seg_start_date.min()
    M = D["master"].set_index("vin"); duty = np.zeros((len(vins), n), int); rem = np.zeros((len(vins), n))
    for i, v in enumerate(vins):
        du = firstd.get_group(v); isd = M.in_service[v]; od = open_d[v]
        def milesat(d): return odo.at(v, d) if d >= od else lo[i] * max((d - isd).days, 0) / max((od - isd).days, 1)
        e = [milesat(d) for d in du.effective_date]; s = np.arange(n) * h
        j = np.clip(np.searchsorted(e, s, "right") - 1, 0, None); duty[i] = [DUTIES.index(du.duty_code.iloc[q]) for q in j]
        rem[i] = s >= (milesat(ts("2022-06-15")))
    prv = np.array([pr[d] for d in DUTIES]); age = np.zeros((nsim, len(vins))); ty = np.zeros_like(age, int); out = np.zeros((nsim, n)); outv = np.zeros(nsim)
    kn, kr = np.exp(th[4]), np.exp(th[5]); road = np.zeros(nsim)
    for s in range(n):
        e = th[duty[:, s]] + ty * th[3]; k = np.where(ty == 1, kr, kn)
        p = 1 - np.exp(-np.exp(e) * (((age + h) / 1e5) ** k - (age / 1e5) ** k)); fl = rng.random(p.shape) < p
        inw = np.clip((np.minimum(hi, (s + 1) * h) - np.maximum(lo, s * h)) / h, 0, 1)
        rd = rng.random(p.shape) < prv[duty[:, s]]
        out[:, s] = (fl * inw).sum(1); road += (fl * inw * rd).sum(1)
        new_t = ((~rd) & (rng.random(p.shape) < .85) & (rem[:, s] > 0)).astype(int)
        ty = np.where(fl, new_t, ty); age = np.where(fl, h / 2, age + h)
    obs = x[x.failed == 1]; e = np.arange(0, 600001, 100000)
    tab = [(e[i], e[i + 1], int(((obs.tractor_mi_end > e[i]) & (obs.tractor_mi_end <= e[i + 1])).sum()), out[:, (np.arange(n) * h >= e[i]) & (np.arange(n) * h < e[i + 1])].sum(1).mean()) for i in range(6)]
    return dict(n=len(vins), observed=len(obs), first_obs=int((obs.history == "UNKNOWN").sum()), predicted=out.sum(1).mean(), lo=np.quantile(out.sum(1), .025), hi=np.quantile(out.sum(1), .975),
                road_obs=int(obs.road_breakdown.sum()), road_pred=road.mean(), bands=pd.DataFrame(tab, columns=["from_mi", "to_mi", "observed", "predicted"]))

def run(out, work):
    D, odo, ev, S, cut = pickle.load(open(os.path.join(work, "s1.pkl"), "rb")); rng = np.random.default_rng(C.SEED)
    F = S[S.use_in_fit == 1].reset_index(drop=True)
    th, ll = fit(F); se = hess_se(F, th); pr = road_share(S, cut)
    # bootstrap whole tractors
    boots, bpr, codes = [], [], F.vin.values
    allv = S.vin.unique()
    for _ in range(C.N_BOOT):
        w = dict(zip(allv, np.bincount(rng.integers(0, len(allv), len(allv)), minlength=len(allv)).astype(float)))
        boots.append(fit(F, pd.Series(codes).map(w).values, th0=th)[0]); bpr.append([road_share(S, cut, w)[d] for d in DUTIES])
    B = np.array(boots); BP = np.array(bpr); q = lambda x: np.quantile(x, [.025, .975], axis=0)

    # ---- model checks: does anything else matter? ----
    chk = []
    def lr(name, Z, ll0=ll, FF=F, extra=None):
        t2, l2 = fit(FF, Z=Z); s2 = hess_se(FF, t2, Z); j = 6
        chk.append((name, float(np.exp(t2[j])), float(np.exp(t2[j] - 1.96 * s2[j])), float(np.exp(t2[j] + 1.96 * s2[j])), float(chi2.sf(2 * (l2 - ll0), Z.shape[1]))))
    col = lambda c: np.asarray(c, float)[:, None]
    nw = F.pump_type != "REMAN"
    lr("Replacement new pump vs factory original", col((F.pump_type == "NEW")))
    lr("E15 engine vs E13", col(F.engine == "E15"))
    lr("Part 421310-WPA vs 421310-WP (E13, replacement)", col((F.part_no == "421310-WPA")))
    lr("New pump fitted by vendor vs by our shops", col(F.part_no.str.startswith("V-")))
    lr("Reman: E15 vs E13", col((F.pump_type == "REMAN") & (F.engine == "E15")))
    lr("Tractor miles when reman fitted, per 100,000", col((F.pump_type == "REMAN") * (F.install_tractor_mi - 3e5) / 1e5))
    F2 = S[(S.use_in_fit == 1) | ((S.exclusion == "campaign 23-118 original pump") & (S.seg_start_date < cut))].reset_index(drop=True)
    l0 = fit(F2)[1]; lr("Campaign 23-118 original pumps vs other originals", col((F2.exclusion != "")), l0, F2)
    # separate wear-out shape by duty
    from scipy.optimize import minimize
    G = F[nw].reset_index(drop=True); aa, bb, f, X, _ = arrays(G)
    def n3(p):
        e = X @ p[:3]; k = np.exp(X @ p[3:]); return -(f * (e + np.log(k) + (k - 1) * np.log(bb)) - np.exp(e) * (bb ** k - aa ** k)).sum()
    r3 = minimize(n3, np.r_[th[:3], [th[4]] * 3], method="BFGS"); g1 = fit(G)[1]
    chk.append(("Separate wear-out shape by duty (p-value only)", np.nan, np.nan, np.nan, float(chi2.sf(2 * (-r3.fun - g1), 2))))

    # ---- sensitivity of the life estimates to who is in the fit ----
    alt = []
    def life(t, d, reman=False, q_=.5): return 1e5 * (-np.log(1 - q_) / np.exp(t[DUTIES.index(d)] + (t[3] if reman else 0))) ** (1 / np.exp(t[5 if reman else 4]))
    base = S[(S.seg_start_date < cut) & (S.exclusion != "campaign 23-118 original pump")]
    sets = {"Main fit": F, "Only tractors delivered after 07/01/2020 and known installs": F[F.history == "FULL"].reset_index(drop=True),
            "WRONG: treat every older tractor's pump as original": base.assign(failed=base.failed).reset_index(drop=True)}
    for n_, G_ in sets.items():
        t_ = fit(G_)[0]; alt.append((n_, G_.pump_id.nunique(), int(G_.failed.sum()), np.exp(t_[4]), *[life(t_, d) for d in DUTIES]))
    print("step 2: prior check"); pc = prior_check(D, odo, S, th, pr, cut, rng)

    # ---- reman vs new: replacement pumps only, fitted since reman arrived ----
    R = F[(F.pump_no > 0) & (F.install_date >= "2022-06-01")]
    ng = []
    for nme, g in [("Reman, fitted by our shops", R[R.pump_type == "REMAN"]), ("New OEM, fitted by vendors", R[(R.pump_type == "NEW") & R.part_no.str.startswith("V-")]),
                   ("New OEM, fitted by our shops", R[(R.pump_type == "NEW") & ~R.part_no.str.startswith("V-")]), ("New OEM, all", R[R.pump_type == "NEW"])]:
        row = [nme, g.pump_id.nunique(), mi((g.pump_mi_end - g.pump_mi_start).sum()), int(g.failed.sum()), int(g.road_breakdown.sum())]
        t, H, V, n = nelson(g)
        for m in (50000, 100000, 150000):
            i = np.searchsorted(t, m, "right") - 1; h_, v_ = (H[i], V[i]) if i >= 0 else (0, 0)
            if i < 0: v_ = 0; up = 3.0 / max((g.pump_mi_end >= m).sum(), 1)       # no failures yet: 95% upper limit, rule of three
            else: up = h_ + 1.96 * v_ ** .5
            row += [1 - np.exp(-h_), 1 - np.exp(-max(h_ - 1.96 * v_ ** .5, 0)), 1 - np.exp(-up)]
        ng.append(row)
    rem = pd.DataFrame(ng, columns=["group", "pumps", "million_mi", "failures", "road"] + [f"{a}_{m}k" for m in (50, 100, 150) for a in ("p", "lo", "hi")])
    edges = list(range(0, 550001, 50000))
    res = dict(th=th, se=se, ll=ll, B=B, BP=BP, pr=pr, checks=pd.DataFrame(chk, columns=["check", "ratio", "lo", "hi", "p"]),
               alt=pd.DataFrame(alt, columns=["fit", "pumps", "failures", "shape", "OTR_median", "REG_median", "LOC_median"]), prior=pc, reman=rem,
               bands_new=band_table(F[F.pump_type != "REMAN"], "duty", edges), bands_type=band_table(F, np.where(F.pump_type == "REMAN", "REMAN", "NEW"), edges),
               NA={d: nelson(F[(F.pump_type != "REMAN") & (F.duty == d)]) for d in DUTIES},
               NAr={"REMAN": nelson(R[R.pump_type == "REMAN"]), "NEW": nelson(R[R.pump_type == "NEW"])}, life=life,
               n=dict(pumps=F.pump_id.nunique(), tractors=F.vin.nunique(), failures=int(F.failed.sum()), reman_pumps=F[F.pump_type == "REMAN"].pump_id.nunique(),
                      reman_fail=int(F[F.pump_type == "REMAN"].failed.sum()), maxmi_reman=F[F.pump_type == "REMAN"].pump_mi_end.max(),
                      maxmi_new=F[F.pump_type != "REMAN"].pump_mi_end.max()))
    res.pop("life"); pickle.dump(res, open(os.path.join(work, "s2.pkl"), "wb"))
    print("theta", dict(zip(NAMES, th.round(3))), "se", se.round(3), "boot sd", B.std(0).round(3)); print("road", pr, q(BP).round(3).tolist())
    print("shape new", np.exp(th[4]).round(2), np.exp(q(B[:, 4])).round(2), "reman", np.exp(th[5]).round(2), np.exp(q(B[:, 5])).round(2))
    print(res["checks"].round(3).to_string()); print(res["alt"].round(2).to_string()); print({k: v for k, v in pc.items() if k != "bands"}); print(pc["bands"].round(1)); print(rem.round(3).to_string()); print(res["n"])
