"""nf_calibrate.py - fit the model to the 2024-2025 wells (E-W row at N 2600) with slug- and ring-test priors."""
import json, os
import numpy as np, pandas as pd
import nf_data as D, nf_model as M

# prior mean, prior sd in ln units (K, conductance) or relative units, source
PRIOR = {
 "Kfib":  (np.sqrt(19 * 11), 0.8, "slug tests S-1, S-7 (geometric mean)"),
 "Khem":  (np.exp(np.mean(np.log([3.1, 7.4, 4.2]))), 0.8, "slug tests S-2, S-5, S-8"),
 "Ksap":  (np.exp(np.mean(np.log([.62, 1.4, .35, 1.9, 1.1]))), 0.8, "slug tests S-3, S-4, S-6, S-9, S-12"),
 "Ksand": (np.exp(np.mean(np.log([22, 31, 17]))), 0.6, "slug tests S-10, S-11, S-13"),
 "Sfib":  (0.36, 0.20, "5 ring tests"), "Shem": (0.19, 0.20, "5 ring tests"),
 "Ssap":  (0.11, 0.20, "6 ring tests"), "Ssand": (0.20, 0.15, "3 ring tests"),
 "kc":    (0.90, 0.25, "wetland sedge, literature range 0.6 to 1.2 x grass reference ET"),
 "dET":   (4.0, 0.50, "rooting and capillary reach, literature"),
 "cA":    (2.0, 1.0, "ditch face in peat, no direct test"), "cB": (10.0, 1.0, "ditch face in sand, no direct test"),
 "pond":  (0.12, 0.40, "highest logged water levels 0.10 to 0.17 ft above surface"),
}
SD_OBS = 0.12       # weight on a daily head: surface roughness, survey and model error together, ft
CORR_DAYS = 10.0    # daily residuals are serially correlated; weight each day as 1/CORR_DAYS of an observation
SD_FLOW = 0.15      # ln units: flume/wading-rod error plus scaling the N 2600 row to the full ditch length
WN = [w for w in D.WELLS if w != "T2-3D"]

def forcing(site_rain=True):
    st = D.load_station(); H, w, rg, diff, slip = D.load_heads()
    p = st.precip_in.copy()
    if site_rain:
        p.loc[rg.index] = rg.values
    win, eto = D.water_input(st, p)
    sf = D.fit_stage(p)
    return st, p, win, eto, sf, H, w

def observed_depth(H, w):
    """Depth to water below the surveyed peat surface at each well, ft (PS-1 is written on this depth)."""
    return pd.DataFrame({c: w.loc[c, "Ground El."] - H[c] for c in D.WELLS})

def run_row(par, F, q, start="2023-04-01", end="2025-10-30", nsub=1, flows=False, **grid):
    st, p, win, eto, sf, H, w = F
    ex, ey = M.row_grid(**grid)
    m = M.Model(ex, ey, q, sf, par, [M.Layout("existing")] * len(par), nsub=nsub)
    m.init(0.3)
    i0, i1 = st.index.get_loc(start), st.index.get_loc(end)
    rise = D.rise_index(p, sf["n"], sf["R0"])
    xw = np.array([w.loc[c, "E"] for c in D.WELLS], float)
    out = np.zeros((i1 - i0 + 1, len(xw), len(par))); Q = np.zeros((i1 - i0 + 1, 2, len(par)))
    j = np.clip(np.searchsorted(m.x, xw) - 1, 0, m.nx - 2); f = ((xw - m.x[j]) / (m.x[j + 1] - m.x[j]))[:, None]
    for t in range(i0, i1 + 1):
        d = m.step(win[t], eto[t], rise[t]); h = d[:, 0, :]
        out[t - i0] = h[j] * (1 - f) + h[j + 1] * f
        if flows:
            Q[t - i0, 0] = m.ditch_gain(0, 0, 9e9); Q[t - i0, 1] = m.ditch_gain(1, 0, 9e9)
    return st.index[i0:i1 + 1], out, Q

def to_par(u):
    """u are offsets from the prior in prior-sd units; all parameters treated as log-normal."""
    u = np.atleast_2d(u)
    mu = np.array([np.log(PRIOR[n][0]) for n in M.PNAMES]); sd = np.array([PRIOR[n][1] for n in M.PNAMES])
    return np.exp(mu + u * sd)

def observed_flow():
    """Dry-weather gain of each lateral inside the section, cfs.  B = mouth minus north line (Hayes water removed)."""
    fl = pd.read_excel(D.FIELD, sheet_name="Ditch_flows", header=2).set_index("Date").iloc[:, :3].astype(float)
    return pd.DataFrame({"A": fl.iloc[:, 0], "B": fl.iloc[:, 2] - fl.iloc[:, 1]})

LEN = np.array([D.YA_HEAD, D.SIDE])      # gaining length of A and B in the section

def calibrate(verbose=True, iters=12, year=None, H=None, use_flow=True):
    q, qsd, nq = D.fit_surface(); F = forcing(); H = observed_depth(F[5], F[6]) if H is None else H
    obs = H[WN].values; ok = np.isfinite(obs)
    if year: ok &= (H.index.year == year)[:, None]
    cols = [D.WELLS.index(c) for c in WN]
    wt = 1.0 / (SD_OBS * np.sqrt(CORR_DAYS))
    fl = observed_flow(); fo = np.log(fl.values)
    fk = np.ones(len(fl), bool) if not year else (fl.index.year == year)
    def resid(U):
        idx, out, Q = run_row(to_par(U), F, q, flows=True)
        Qm = np.log(np.maximum(Q[idx.get_indexer(fl.index)] * LEN[None, :, None] / 86400, 1e-3))
        rf = ((Qm - fo[:, :, None])[fk] / (SD_FLOW if use_flow else 1e3)).reshape(-1, Qm.shape[2])
        s = out[idx.get_indexer(H.index)][:, cols, :]
        r = (s - obs[:, :, None])[ok] * wt
        return np.vstack([r, rf, np.atleast_2d(U).T])
    n = len(M.PNAMES); u = np.zeros(n); lam = 1.0
    best = None
    for it in range(iters):
        U = np.vstack([u] + [u + 0.1 * e for e in np.eye(n)])
        R = resid(U); r0 = R[:, 0]; J = (R[:, 1:] - r0[:, None]) / 0.1
        c0 = r0 @ r0
        lams = lam * np.array([0.01, 0.1, 1, 10, 100])
        A = J.T @ J; g = J.T @ r0
        tr = np.array([u - np.linalg.solve(A + l * np.eye(n), g) for l in lams])
        tr = np.clip(tr, -4, 4)
        C = (resid(tr) ** 2).sum(0); b = int(np.argmin(C))
        if verbose: print(it, round(c0, 2), "->", round(C[b], 2), "lam", lams[b], flush=True)
        if C[b] < c0: u = tr[b]; lam = lams[b]
        if c0 - C[b] < 0.01 * 1: break
    U = np.vstack([u] + [u + 0.1 * e for e in np.eye(n)])
    R = resid(U); J = (R[:, 1:] - R[:, [0]]) / 0.1
    cov = np.linalg.inv(J.T @ J)
    return dict(u=u, cov=cov, par=to_par(u)[0], q=q, qsd=qsd, nq=nq, cost=float(R[:, 0] @ R[:, 0]))

