#!/usr/bin/env python3
"""SR-2 on-orbit calibration: matchups + dark collects -> CPF, reissue list, result tables, figure.

Run:   python3 sr2_calibrate.py <inputs folder> <output folder>
Needs: numpy, pandas, scipy, matplotlib, openpyxl

Next quarter: put the new extracts in the inputs folder, edit the SETTINGS block, rerun,
then run check_outputs.py on the result.
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import least_squares

# ------------------------------------------------------------------ SETTINGS
CPF_VERSION, ISSUED, AUTHOR = "2.0", "2026-09-25", "Image Quality, work order IQ-2291"
T_LAUNCH = "2025-10-15T00:00:00Z"
T_END    = "2026-12-31T23:59:59Z"          # last second of the quarter being issued (ICD 5.1)
BAKE_END = "2026-04-23T04:20:00Z"          # OUTGAS-1 end: contamination clock restarts
# Focal plane state from the ops log, checked against the fpa_temp sheet.
#   cold = table T-14A (-20 C), warm = table T-14C (-8 C)
WARM = [("2026-04-23T12:00:00Z", "2026-07-09T06:40:00Z"),
        ("2026-07-17T15:05:00Z", "2100-01-01T00:00:00Z")]
# Epoch starts: (time, state, basis). Boundaries marked * are ops-log events, where K may step.
EPOCHS = [
 (T_LAUNCH,               "cold", "Desert matchups L9 + S2B, in-flight dark. FPA -20 C. Start of contamination build-up"),
 ("2025-12-01T00:00:00Z", "cold", "As E1, slope change only (contamination curve)"),
 ("2026-02-01T00:00:00Z", "cold", "As E1, slope change only (contamination curve)"),
 ("2026-04-23T12:00:00Z", "warm", "After OUTGAS-1; FPA table T-14C loaded, -8 C (ops log 2026-04-23 12:00)"),       # *
 ("2026-07-09T06:40:00Z", "cold", "TCS reset to default table, FPA back at -20 C (ops log 2026-07-09 06:40)"),      # *
 ("2026-07-17T15:05:00Z", "warm", "T-14C reloaded, FPA -8 C (ops log 2026-07-17 15:05)"),                           # *
 ("2026-10-01T00:00:00Z", "warm", "2026 Q4 forecast from contamination model fitted to matchups through 2026-09-08. FPA -8 C assumed"),
]
DARK_MIN_SZA = 105.0    # deg. Collects at 93-97 deg carry twilight, worst in blue
MAX_REF_CV   = 3.0      # %, reference ROI (cloud / dust edge). Clear scenes are all < 1.6
MAX_SR2_CV   = 3.0      # %, SR-2 ROI. Clear scenes are all < 2.0
S2_OFFSET    = -1000    # RADIO_ADD_OFFSET, Level-1C processing baseline 04.00 and later (files are N0511)
REISSUE_PCT  = 3.0      # ICD 6.2
NO_STEP_BANDS = ["B", "G"]    # silicon response does not depend on temperature here; fitted 1.002(2), 1.003(2)
NO_LOSS_BANDS = ["RE", "N"]   # fitted contamination loss not different from zero (see fit_summary.txt)
# Systematic terms, percent, 1 sigma. Judgement except REF: OLI-2 and MSI published absolute
# reflectance figures, about 3 % for each mission. They are not in the work-order folder.
U_REF  = 3.0
U_SBAF = dict(B=0.5, G=0.5, R=0.5, RE=1.0, N=0.5)
U_BRDF = 0.5
U_TDI  = 0.5            # gain measured at 8-12 stages, used at 4-64
# ---------------------------------------------------------------------------

BANDS = ["B", "G", "R", "RE", "N"]
PAIRS = {"L9": ("OLI-2", {"B": ["B2"], "G": ["B3"], "R": ["B4"], "N": ["B5"]}),
         "S2B": ("MSI_S2B", {"B": ["B2"], "G": ["B3"], "R": ["B4"], "RE": ["B5"], "N": ["B8", "B8A"]})}
PWV = np.array([0.5, 1, 2, 4])
ts = lambda s: pd.Timestamp(s)
T0, TB = ts(T_LAUNCH), ts(BAKE_END)
days = lambda t: (t - T0).total_seconds() / 86400
state = lambda t: "warm" if any(ts(a) <= t < ts(b) for a, b in WARM) else "cold"

def sun_dist(t):
    g = np.radians(357.529 + 0.98560028 * (t - ts("2000-01-01T12:00:00Z")).total_seconds() / 86400)
    return 1.00014 - 0.01671 * np.cos(g) - 0.00014 * np.cos(2 * g)

def kernels(sza, vza, raa):
    """RossThick and LiSparse-Reciprocal, h/b = 2, b/r = 1. raa = 0: Sun and satellite on the same side."""
    s, v, p = np.radians([sza, vza, raa])
    cx = np.cos(s) * np.cos(v) + np.sin(s) * np.sin(v) * np.cos(p)
    xi = np.arccos(np.clip(cx, -1, 1))
    kvol = ((np.pi / 2 - xi) * cx + np.sin(xi)) / (np.cos(s) + np.cos(v)) - np.pi / 4
    D2 = np.tan(s) ** 2 + np.tan(v) ** 2 - 2 * np.tan(s) * np.tan(v) * np.cos(p)
    sec = 1 / np.cos(s) + 1 / np.cos(v)
    cost = np.clip(2 * np.sqrt(D2 + (np.tan(s) * np.tan(v) * np.sin(p)) ** 2) / sec, -1, 1)
    t = np.arccos(cost)
    kgeo = (t - np.sin(t) * cost) * sec / np.pi - sec + 0.5 * (1 + cx) / np.cos(s) / np.cos(v)
    return kvol, kgeo

# ---------------------------------------------------------------- dark
def fit_dark(inp):
    d = pd.read_csv(inp / "dark_collects.csv")
    d["state"] = [state(ts(u)) for u in d.utc]
    d["x"] = d.tdi * d.t_line_ms
    d["used"] = d.sun_zenith_deg >= DARK_MIN_SZA
    out = {}
    for (b, s), g in d[d.used].groupby(["band", "state"]):
        A = np.c_[np.ones(len(g)), g.x]
        c = np.linalg.lstsq(A, g.q_mean, rcond=None)[0]
        r = g.q_mean - A @ c
        cov = np.linalg.inv(A.T @ A) * (r @ r) / (len(g) - 2)
        out[b, s] = dict(bias=round(c[0], 2), rate=round(c[1], 3), cov=cov, rms=r.std(), n=len(g))
    return out

# ---------------------------------------------------------------- matchups -> K
def matchup_K(inp, dark, esun):
    srf = pd.read_excel(inp / "spectral_response.xlsx", sheet_name=None)
    wl, E0 = srf["solar_E0"].iloc[:, 0].values, srf["solar_E0"].iloc[:, 1].values
    prof = pd.read_excel(inp / "pics_site_data.xlsx", sheet_name="toa_profiles")
    brdf = pd.read_excel(inp / "pics_site_data.xlsx", sheet_name="brdf_weights").sort_values("centre_nm")
    bavg = lambda rho, s: (rho * s * E0).sum() / (s * E0).sum()
    tab = {(sh, b, site): np.array([bavg(prof[f"{site} | {p:g} cm"].values, srf[sh][b].values) for p in PWV])
           for sh in ("SR-2", "OLI-2", "MSI_S2B") for b in srf[sh].columns[1:] for site in brdf.site.unique()}
    for b in BANDS:     # the ICD ESUN values must be the ones these curves give
        s = srf["SR-2"][b].values
        assert abs((s * E0).sum() / s.sum() / esun[b] - 1) < 1e-3, f"ESUN mismatch {b}"
    at = lambda key, p: np.interp(np.sqrt(p), np.sqrt(PWV), tab[key])
    cwl = {b: (wl * srf["SR-2"][b] * E0).sum() / (srf["SR-2"][b] * E0).sum() for b in BANDS}
    def surf(site, b, sza, vza, raa):
        g = brdf[brdf.site == site]
        fi, fv, fg = (np.interp(cwl[b], g.centre_nm, g[c]) for c in ("f_iso", "f_vol", "f_geo"))
        kv, kg = kernels(sza, vza, raa)
        return fi + fv * kv + fg * kg
    rows = []
    for ref, (sheet, pairs) in PAIRS.items():
        for r in pd.read_csv(inp / f"matchups_{ref}.csv").itertuples():
            t = ts(r.sr2_utc); st = state(t); x = r.tdi * r.t_line_ms
            if ref == "L9": rs, ra = 90 - r.sun_elevation, r.sun_azimuth
            else:
                rs, ra = r.mean_solar_zenith, r.mean_solar_azimuth
                assert r.ref_product.split("_")[-1] >= "N0400", "pre-04.00 product: no offset applies"
            for b, refbands in pairs.items():
                q = getattr(r, f"q_{b}"); sr2cv = 100 * getattr(r, f"qsd_{b}") / q
                for rb in refbands:
                    dn = getattr(r, f"dn_{rb}")
                    rho = ((r.refl_mult * dn + r.refl_add) / np.sin(np.radians(r.sun_elevation)) if ref == "L9"
                           else (dn + S2_OFFSET) / r.quantification_value)
                    sbaf = at(("SR-2", b, r.site), r.pwv_cm) / at((sheet, rb, r.site), r.pwv_cm)
                    ang = surf(r.site, b, r.sr2_sza, r.sr2_vza, r.sr2_saa - r.sr2_vaa) / surf(r.site, b, rs, r.ref_vza, ra - r.ref_vaa)
                    L = rho * sbaf * ang * esun[b] * np.cos(np.radians(r.sr2_sza)) / (np.pi * sun_dist(t) ** 2)
                    K = (q - dark[b, st]["bias"] - dark[b, st]["rate"] * x) / (x * L)
                    rows.append(dict(match_id=r.match_id, scene=r.sr2_scene, ref=ref, ref_band=rb, band=b, site=r.site, t=t,
                        day=days(t), state=st, tdi=r.tdi, ref_rho=rho, sbaf=sbaf, angle_factor=ang, L_pred=L, K=K,
                        ref_cv=r.ref_roi_cv_pct, sr2_cv=sr2cv))
    m = pd.DataFrame(rows)
    bad = m.groupby("match_id").apply(lambda g: bool((g.ref_cv > MAX_REF_CV).any() or (g.sr2_cv > MAX_SR2_CV).any()), include_groups=False)
    m["used"] = ~m.match_id.map(bad)
    return m

# ---------------------------------------------------------------- model
# k_b(t) = k0_b * exp(-a_b * c(t)) * (F_b when warm).  c = deposited layer, 1 = what would build up before the bake.
#   before bake  c = 1 - exp(-d/tau)
#   after bake   c = c_res + growth, growth = amp*(1 - exp(-d'/tau)).  Alternatives tested: own tau after bake; straight line
class Model:
    names = [f"k0_{b}" for b in BANDS] + [f"a_{b}" for b in BANDS] + [f"F_{b}" for b in BANDS] + ["tau_days", "c_res", "amp", "tau_after"]
    def __init__(s, growth="exp", fixed=True):
        s.growth = growth      # "exp": one tau throughout (adopted); "tau2": own tau after bake; "lin": straight line after bake
        s.p = np.r_[np.ones(5), .06, .03, .01, 0, 0, np.ones(5), 75, .1, .004 if growth == "lin" else .5, 60]
        fix = [f"F_{b}" for b in NO_STEP_BANDS] + [f"a_{b}" for b in NO_LOSS_BANDS] if fixed else []
        if growth != "tau2": fix.append("tau_after")
        s.free = [i for i, n in enumerate(s.names) if n not in fix]
    def layer(s, d, p):
        tau, cr, amp, tau2 = p[15:]
        if s.growth == "exp": tau2 = tau
        db = days(TB); dd = np.clip(d - db, 0, None)
        g = amp * dd if s.growth == "lin" else amp * (1 - np.exp(-dd / tau2))
        return np.where(d > db, cr + g, 1 - np.exp(-d / tau))
    def rel(s, d, warm, p=None):
        p = s.p if p is None else p; d = np.atleast_1d(np.asarray(d, float))
        return p[:5] * np.exp(-np.outer(s.layer(d, p), p[5:10])) * np.where(np.broadcast_to(warm, d.shape)[:, None], p[10:15], 1)
    def fit(s, d, warm, Y, C=None):
        miss = np.isnan(Y); n = 1 if C is not None else 6; C = np.eye(5) * 0.0095 ** 2 if C is None else C
        for _ in range(n):                      # iterate the between-band covariance, or hold it at C to compare models
            W4 = np.zeros((5, 5)); i4 = [0, 1, 2, 4]
            W4[np.ix_(i4, i4)] = np.linalg.cholesky(np.linalg.inv(C[np.ix_(i4, i4)]))
            W5 = np.linalg.cholesky(np.linalg.inv(C)); nore = miss[:, 3]
            def res(x):
                p = s.p.copy(); p[s.free] = x; R = np.where(miss, 0, Y - s.rel(d, warm, p))
                return np.where(nore[:, None], R @ W4, R @ W5).ravel()
            sol = least_squares(res, s.p[s.free], x_scale=np.maximum(np.abs(s.p[s.free]), .01), xtol=1e-12, ftol=1e-12)
            s.p[s.free] = sol.x
            R = np.where(miss, np.nan, Y - s.rel(d, warm)); ok = ~miss.any(1); s.C = C; C = R[ok].T @ R[ok] / ok.sum()
        s.chi2 = 2 * sol.cost; s.dof = (~miss).sum() - len(s.free); s.rms = np.sqrt(np.nanmean(R ** 2, 0))
        s.cov = np.zeros((len(s.p),) * 2); s.cov[np.ix_(s.free, s.free)] = np.linalg.pinv(sol.jac.T @ sol.jac) * max(1, s.chi2 / s.dof)
        return s
    def se(s, d, warm):
        base, J = s.rel(d, warm), []
        for i in range(len(s.p)):
            q = s.p.copy(); h = 1e-4 * max(abs(q[i]), .01); q[i] += h; J.append((s.rel(d, warm, q) - base) / h)
        J = np.array(J); return np.sqrt(np.einsum("iab,ij,jab->ab", J, s.cov, J))

# ---------------------------------------------------------------- CPF
def build_cpf(model, dark, old):
    K12 = {b: old["epochs"][0]["bands"][b]["K0"] for b in BANDS}
    starts = [ts(e[0]) for e in EPOCHS]; stop = ts(T_END) + pd.Timedelta("1s")
    def nodes(knots, d):                        # continuous broken line closest to the fitted curve (state factor removed)
        A = np.array([np.interp(d, knots, np.eye(len(knots))[i]) for i in range(len(knots))]).T
        return np.linalg.lstsq(A, model.rel(d, False), rcond=None)[0]
    allk = [days(t) for t in starts + [stop]]
    pre = [k for k in allk if k < days(TB)] + [days(TB)]
    post = [k for k in allk if k > days(TB)]
    N1, N2 = nodes(pre, np.arange(0, days(TB), .25)), nodes(post, np.arange(post[0], post[-1], .25))
    eps = []
    for i, (s0, st, basis) in enumerate(EPOCHS):
        a = days(ts(s0)); e = starts[i + 1] if i + 1 < len(EPOCHS) else stop
        kn, N = (pre, N1) if a < days(TB) else (post, N2); j = kn.index(a)
        bands = {}
        for k, b in enumerate(BANDS):
            F = model.p[10 + k] if st == "warm" else 1.0
            bands[b] = dict(K0=round(float(N[j, k] * F * K12[b]), 4), K1_per_day=round(float((N[j + 1, k] - N[j, k]) / (kn[j + 1] - kn[j]) * F * K12[b]), 7) + 0.0,
                            dark_bias=float(dark[b, st]["bias"]), dark_rate=float(dark[b, st]["rate"]))
        eps.append(dict(id=f"E{i+1}", start=s0, end=(e - pd.Timedelta("1s")).strftime("%Y-%m-%dT%H:%M:%SZ"), basis=basis, bands=bands))
    return dict(sensor=old["sensor"], cpf_version=CPF_VERSION, issued=ISSUED, author=AUTHOR, esun_W_m2_um=old["esun_W_m2_um"], epochs=eps)

def terms(cpf, t, b):
    e = [e for e in cpf["epochs"] if ts(e["start"]) <= t < ts(e["end"]) + pd.Timedelta("1s")]
    assert len(e) == 1, t
    p = e[0]["bands"][b]
    return p["K0"] + p["K1_per_day"] * (t - ts(e[0]["start"])).total_seconds() / 86400, p["dark_bias"], p["dark_rate"], e[0]["id"]

def evaluate_orders(inp, new, old):
    rows = []
    for r in pd.read_csv(inp / "archive_deliveries.csv").itertuples():
        t, x = ts(r.acquired_utc), r.tdi * r.t_line_ms; row = dict(order_id=r.order_id, acquired_utc=r.acquired_utc, cover=r.cover, tdi=r.tdi); ch = {}
        for b in BANDS:
            q = getattr(r, f"q_med_{b}")
            if np.isnan(q): continue
            kn, bn, rn, ep = terms(new, t, b); ko, bo, ro, _ = terms(old, t, b)
            no, nn = q - bo - ro * x, q - bn - rn * x      # net counts; ESUN, d and SZA cancel in the ratio
            ch[b] = 100 * (nn / kn / (no / ko) - 1)
            row[f"chg_{b}"] = ch[b]; row[f"gain_only_{b}"] = 100 * (ko / kn - 1); row[f"dark_only_{b}"] = 100 * (nn / no - 1)
        w = max(ch, key=lambda b: abs(ch[b]))
        row.update(epoch=ep, band=w, largest_change_pct=ch[w], reissue="Y" if abs(ch[w]) > REISSUE_PCT else "N",
                   bands_over_3="/".join(b for b in ch if abs(ch[b]) > REISSUE_PCT)); rows.append(row)
    return pd.DataFrame(rows)

# ---------------------------------------------------------------- main
def main(inp, out):
    inp, out = Path(inp), Path(out); calc = out / "calculation"; calc.mkdir(parents=True, exist_ok=True)
    old = json.loads((inp / "sr2_cpf_v1.2.json").read_text()); esun = old["esun_W_m2_um"]
    K12 = {b: old["epochs"][0]["bands"][b]["K0"] for b in BANDS}
    log = []; say = lambda *a: (print(*a), log.append(" ".join(map(str, a))))
    dark = fit_dark(inp)
    say("DARK  bias counts, rate counts/stage/ms (1 sigma), rms, collects")
    for (b, s), v in dark.items(): say(f"  {b:2s} {s}  {v['bias']:6.2f} ({v['cov'][0,0]**.5:.2f})  {v['rate']:7.3f} ({v['cov'][1,1]**.5:.3f})  {v['rms']:.2f}  {v['n']}")
    m = matchup_K(inp, dark, esun); m["k"] = m.K / m.band.map(K12)
    say(f"\nMATCHUPS  {m.match_id.nunique()} pairs, {m[~m.used].match_id.nunique()} screened out:", ", ".join(sorted(m[~m.used].match_id.unique())))
    u = m[m.used]
    # One value per SR-2 scene and band (a scene can be in both files; S2B gives B8 and B8A for NIR)
    Y = u.groupby(["scene", "day", "state", "band"]).k.mean().unstack()[BANDS].reset_index()
    d, warm, y = Y.day.values, (Y.state == "warm").values, Y[BANDS].values
    say(f"  {len(Y)} SR-2 scenes used")
    mod = Model().fit(d, warm, y)
    fr, t2, lin = (Model(g, f).fit(d, warm, y, mod.C) for g, f in (("exp", False), ("tau2", True), ("lin", True)))
    for nm, q in [("ADOPTED FIT", mod), ("all bands free", fr), ("own time constant after bake", t2), ("straight-line growth after bake", lin)]:
        say(f"\n{nm}: chi2 {q.chi2:.1f} / {q.dof} dof;  rms % " + " ".join(f"{b} {v*100:.2f}" for b, v in zip(BANDS, q.rms)))
        for i, n in enumerate(q.names): say(f"  {n:9s} {q.p[i]:9.4f}  +/- {q.cov[i,i]**.5:.4f}" + ("" if i in q.free else "  (not used)" if n == "tau_after" else "  (fixed)"))
    # Sensor-to-sensor agreement
    ur = u.copy(); ur["resid_pct"] = 100 * (ur.k / [mod.rel(a, s == "warm")[0, BANDS.index(b)] for a, s, b in zip(ur.day, ur.state, ur.band)] - 1)
    m = m.join(ur.resid_pct)
    say("\nMEAN OFFSET of each reference from the fit, percent")
    for (b, r, rb), g in ur.groupby(["band", "ref", "ref_band"]): say(f"  {b:2s} {r:3s} {rb:3s} {g.resid_pct.mean():+.2f} +/- {g.resid_pct.std()/len(g)**.5:.2f}")
    say("  95th percentile |residual|, percent: " + " ".join(f"{b} {ur[ur.band==b].resid_pct.abs().quantile(.95):.1f}" for b in BANDS))
    # Hindcast: fit to end June, predict from 1 Aug
    cut, tst = days(ts("2026-07-01T00:00:00Z")), days(ts("2026-08-01T00:00:00Z"))
    h = Model(); h.fit(d[d < cut], warm[d < cut], y[d < cut]); R = 100 * (y[d > tst] / h.rel(d[d > tst], warm[d > tst]) - 1)
    say("\nHINDCAST  fit through 30 June, mean error 1 Aug - 8 Sep, percent: " + " ".join(f"{b} {np.nanmean(R[:,i]):+.2f}" for i, b in enumerate(BANDS)))
    # CPF
    cpf = build_cpf(mod, dark, old)
    (out / f"sr2_cpf_v{CPF_VERSION}.json").write_text(json.dumps(cpf, indent=1) + "\n", encoding="utf-8")
    say("\nCPF vs fitted curve: largest difference, percent")
    for e in cpf["epochs"]:
        tt = pd.date_range(ts(e["start"]), ts(e["end"]), periods=60); w = state(tt[0]) == "warm"
        if tt[0] < TB: tt = tt[tt < ts("2026-04-20T13:40:00Z")]
        say(f"  {e['id']} " + " ".join(f"{b} {max(abs(100*(terms(cpf,t,b)[0]/K12[b]/mod.rel(days(t),w)[0,i]-1)) for t in tt):.2f}" for i, b in enumerate(BANDS)))
    # History and uncertainty
    pts = {"launch 2025-10-15": ("2025-10-15T00:00:00Z", 0), "before bake 2026-04-20": ("2026-04-20T13:00:00Z", 0), "after bake 2026-04-25": ("2026-04-25T02:15:00Z", 1),
           "now 2026-09-25": ("2026-09-25T00:00:00Z", 1), "Q4 start 2026-10-01": ("2026-10-01T00:00:00Z", 1), "Q4 end 2026-12-31": (T_END, 1)}
    say("\nK RELATIVE TO CPF v1.2 (adopted fit) and statistical 1 sigma in percent")
    for n, (t, w) in pts.items():
        a = days(ts(t)); v, s = mod.rel(a, bool(w))[0], mod.se(a, bool(w))[0]
        say(f"  {n:23s}" + " ".join(f"{b} {v[i]:.4f}({s[i]/v[i]*100:.2f})" for i, b in enumerate(BANDS)))
    a = days(ts(T_END)); v, s = mod.rel(a, True)[0], mod.se(a, True)[0]; alt, al2 = t2.rel(a, True)[0], lin.rel(a, True)[0]
    say("  at T_END with the alternatives, percent from adopted: own tau " + " ".join(f"{b} {(alt[i]/v[i]-1)*100:+.2f}" for i, b in enumerate(BANDS))
        + " | straight line " + " ".join(f"{b} {(al2[i]/v[i]-1)*100:+.2f}" for i, b in enumerate(BANDS)))
    unc = []
    for i, b in enumerate(BANDS):
        st, ex = s[i] / v[i] * 100, abs(alt[i] / v[i] - 1) * 100
        tot = np.sqrt(U_REF ** 2 + U_SBAF[b] ** 2 + U_BRDF ** 2 + U_TDI ** 2 + st ** 2 + ex ** 2)
        unc.append(dict(band=b, reference=U_REF, spectral=U_SBAF[b], view_angle=U_BRDF, tdi=U_TDI, fit=st, forecast_shape=ex, total_1s=tot, total_95=2 * tot,
                        own_1s=np.sqrt(tot ** 2 - U_REF ** 2)))
    unc = pd.DataFrame(unc); say("\nUNCERTAINTY at 31 Dec 2026, percent\n" + unc.round(2).to_string(index=False))
    # Orders
    o = evaluate_orders(inp, cpf, old)
    l = o[["order_id", "reissue", "largest_change_pct", "band"]].copy()
    l["largest_change_pct"] = l.largest_change_pct.map("{:+.2f}".format); l.to_csv(out / "reissue_list.csv", index=False)
    say(f"\nORDERS  {len(o)}, reissue {(o.reissue=='Y').sum()}\n" + pd.crosstab(o.epoch, o.reissue).to_string())
    say("within 0.3 of the 3 % limit: " + ", ".join(f"{r.order_id} {r.largest_change_pct:+.2f} {r.band}" for r in o[(o.largest_change_pct.abs() - 3).abs() < .3].itertuples()))
    (calc / "fit_summary.txt").write_text("\n".join(log) + "\n")
    num = o.select_dtypes("number").columns; o[num] = o[num].round(3); o.to_csv(calc / "orders_all_bands.csv", index=False)
    m["t"] = m.t.dt.strftime("%Y-%m-%dT%H:%M:%SZ"); m.round(5).to_csv(calc / "matchup_gains.csv", index=False)
    figure(m, cpf, K12, calc / "gain_history.png")

def figure(m, cpf, K12, path):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.dates as md
    col = dict(B="#1f5fbf", G="#2e8b3d", R="#c0392b", RE="#a0522d", N="#555555"); nm = dict(B="Blue", G="Green", R="Red", RE="Red edge", N="Near infrared")
    plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans"})
    fig, ax = plt.subplots(1, 5, figsize=(10.2, 2.55), sharey=True)
    g = m[m.used].groupby(["band", "scene", "t"]).k.mean().reset_index(); g["t"] = pd.to_datetime(g.t)
    for a, b in zip(ax, BANDS):
        q = g[g.band == b]; a.plot(q.t, (q.k - 1) * 100, ".", ms=2.5, color=col[b], alpha=.35)
        for e in cpf["epochs"]:
            t = [ts(e["start"]), ts(e["end"])]; a.plot(t, [(terms(cpf, x, b)[0] / K12[b] - 1) * 100 for x in t], "k-", lw=1.4)
        a.axvspan(ts("2026-10-01T00:00:00Z"), ts(T_END), color="#dddddd", zorder=0); a.axvline(TB, color="k", lw=.6, ls=":")
        a.set_title(nm[b], fontsize=9, fontweight="bold"); a.grid(alpha=.25); a.set_ylim(-9, 6)
        a.xaxis.set_major_locator(md.MonthLocator(bymonth=(11, 2, 5, 8, 11))); a.xaxis.set_major_formatter(md.DateFormatter("%b")); a.spines[["top", "right"]].set_visible(False)
    ax[0].set_ylabel("Responsivity vs v1.2, %"); fig.tight_layout(pad=.5); fig.savefig(path, dpi=220); plt.close(fig)

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
