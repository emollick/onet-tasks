#!/usr/bin/env python3
"""
Gypsum Creek Hybrids: dryland genomic prediction and the 2026 crossing list.

Run:   python gypsum_gs_2026.py --inputs inputs --output output
Needs: numpy, pandas, scipy (1.9 or later), openpyxl.  Takes a few minutes on a laptop.
Makes: GCH_2026_crossing_list.xlsx  and  model_run_log.txt  (every number quoted in the memo)

To run again when the 2026 trials are in
  1. Add the 2026 plots, hybrids, site-years, seed weights and any new marker data to the same
     files in the same layout (file names are in FILES below).
  2. Update SETTINGS (planting dates, limits, TEST_YEAR = 2026).
  3. Read the "CHECKS" part of the log BEFORE trusting the rest.  It looks for swapped marker
     samples and for trials whose plots do not match the map.  If it finds one, add it to
     MARKER_SWAPS or PLANTING_SHIFTS below.  Nothing is corrected silently.

Model (one per trait, dryland plots only)
  plot = trial and rep mean + seed-parent value + pollinator value + specific-cross value
         + left-over hybrid value + (hybrid x trial) + range + pass + plot error
  Seed-parent and pollinator values come from marker relationships (GBLUP), so a line that has never
  been crossed gets a value through its relatives.  Variances are estimated by REML.
"""
import argparse, itertools, os, sys
import numpy as np, pandas as pd, scipy.linalg as sl
from scipy.optimize import minimize, milp, LinearConstraint, Bounds
from scipy.stats import norm
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# ------------------------------------------------------------------ files and settings
FILES = dict(plots="yield_trial_plots_2022-2025.csv", hybrids="hybrid_list.csv", sites="site_years.xlsx",
             lines="parent_line_register.xlsx", kasp="KASP_trait_panel.xlsx", vcf="GBS_GCH26-01.vcf")
CHECK, TEST_YEAR = "GC 5210", 2025
COMMERCIAL = ["Meridian 6440", "Prairie Star 71"]           # no parents known: fitted as fixed entries
# product_target_2026.docx
MAX_BLOOM_LATE, MAX_HEIGHT, N_CROSS, MIN_NEW, MIN_FOOD = 2.0, 54.0, 24, 8, 6
# crossing_block_2026_ibrooks.eml
FEMALE_DATE = pd.Timestamp("2026-05-22")
MALE_DATES = [pd.Timestamp("2026-05-15"), pd.Timestamp("2026-05-25")]
NICK_LO, NICK_HI, MAX_PER_F, MAX_PER_M, MIN_SEED = -2, 4, 3, 4, 75

# Corrections to the data, with the evidence.  Each is tested in the CHECKS part of the log.
MARKER_SWAPS = [("GR227", "GR234")]     # neighbouring wells G06/H06; each sample fits the OTHER line's pedigree
PLANTING_SHIFTS = [dict(trial="24SAL", unsure=[1208, 1207], first_shifted=1206)]
#   Field log Jun 5 2024: two packets dropped together near the start of range 12, rest of rep one packet ahead.
#   From plot 1206 on (planting order) each plot holds the NEXT packet on the map.  The double drop is in
#   1208 or 1207, so both are left out.
KASP_FILL = {("GR222", "RMES1"): "G:G", ("GB105", "Dw1"): "T:T"}
#   GR222: no call, but both its parents are G:G.  GB105: no call, but all its progeny lines are T:T.

LOG = []
def log(*a):
    s = " ".join(str(x) for x in a); LOG.append(s); print(s, flush=True)

# ------------------------------------------------------------------ read the data
def read_all(d):
    p = {k: os.path.join(d, v) for k, v in FILES.items()}
    plots = pd.read_csv(p["plots"]); hyb = pd.read_csv(p["hybrids"]).set_index("hybrid")
    sites = pd.read_excel(p["sites"]).set_index("Trial ID")
    fem = pd.read_excel(p["lines"], sheet_name="Seed parents").rename(columns={"Line (A/B pair)": "Line"}).set_index("Line")
    mal = pd.read_excel(p["lines"], sheet_name="Pollinators").set_index("Line")
    kasp = pd.read_excel(p["kasp"], sheet_name="Calls").set_index("Line")
    rows = [l.rstrip("\n").split("\t") for l in open(p["vcf"]) if not l.startswith("##")]
    v = pd.DataFrame(rows[1:], columns=rows[0]); code = {"0/0": 0., "0/1": 1., "1/0": 1., "1/1": 2.}
    geno = v[v.columns[9:]].map(lambda s: code.get(s.split(":")[0], np.nan)).astype(float)
    return plots, hyb, sites, fem, mal, kasp, geno

def add_yield(d, sites):
    """bu/ac at 14 % moisture, 56 lb/bu, from harvested area (2 rows x row spacing x measured length)"""
    sp = d.trial_id.map(sites["Row spacing (in)"]); nr = d.trial_id.map(sites["Rows harvested"])
    d["water"] = d.trial_id.map(sites["Water"])
    d["yld"] = d.plot_wt_lb * (100 - d.moisture_pct) / 86 / 56 / (d.harvest_len_ft * nr * sp / 12 / 43560)
    d["order"] = (d["range"] - 1) * 10 + np.where(d["range"] % 2 == 1, d["pass"], 11 - d["pass"])
    return d

def apply_shifts(d):
    d["ent"] = d.entry
    for s in PLANTING_SHIFTS:
        t = d[d.trial_id == s["trial"]].sort_values("order"); nxt = t.entry.shift(-1).fillna("FILL")
        o1 = t.loc[t["plot"] == s["first_shifted"], "order"].iloc[0]; rep = t.loc[t["plot"] == s["first_shifted"], "rep"].iloc[0]
        ix = t.index[(t.order >= o1) & (t.rep == rep)]; d.loc[ix, "ent"] = nxt[ix]
        d.loc[t.index[t["plot"].isin(s["unsure"])], "ent"] = "MIXED"
    return d

# ------------------------------------------------------------------ checks on the data
def pedigree_conflict(G, c, a, b):
    """share of SNPs where both parents are fixed alike but the line differs"""
    x, p, q = G[c], G[a], G[b]; ok = (p == q) & p.isin([0, 2]) & x.isin([0, 2]); return float((x[ok] != p[ok]).mean())

def check_markers(G, ped, title):
    bad = []
    vals = {}
    for l in G:
        if "/" in ped[l]:
            vals[l] = pedigree_conflict(G, l, *ped[l].split(" / "))
    med = np.median(list(vals.values())); bad = [l for l, z in vals.items() if z > .05]
    log(f"{title}: {len(vals)} lines with recorded parents, median conflict {med:.1%}, over 5 %:", {l: f"{vals[l]:.1%}" for l in bad} or "none")
    for a, b in itertools.permutations(bad, 2):
        z = pedigree_conflict(G, a, *ped[b].split(" / "))
        if z < .05: log(f"   the sample labelled {a} fits the parents of {b} (conflict {z:.1%}): swap")

def check_maps(d, col, title):
    out = []
    z = d[~d[col].isin(["FILL", "MIXED"])].copy()
    for c in ("height_in", "days_half_bloom"): z[c] -= z.groupby("trial_id")[c].transform("mean")
    for (t, r), g in z.groupby(["trial_id", "rep"]):
        m = z[z.trial_id != t].groupby(col)[["height_in", "days_half_bloom"]].mean()
        out.append((t, r, g.height_in.corr(g[col].map(m.height_in)), g.days_half_bloom.corr(g[col].map(m.days_half_bloom))))
    o = pd.DataFrame(out, columns=["trial", "rep", "height_r", "bloom_r"]); b = o[(o.height_r < .7) | (o.bloom_r < .7)]
    log(f"{title}: each rep's height and bloom against the same hybrids elsewhere; lowest good rep r = "
        f"{o.drop(b.index)[['height_r','bloom_r']].min().min():.2f}; reps that do not match the map:",
        "none" if b.empty else b.round(2).to_dict("records"))

# ------------------------------------------------------------------ the model
def kernel(G, lines):
    X = G[lines].T; X = X.fillna(X.mean()); X = X.loc[:, X.var() > 0]; Z = X.values - X.values.mean(0); K = Z @ Z.T
    return pd.DataFrame(K / np.diag(K).mean(), lines, lines)

def same(a, b): return (np.asarray(a)[:, None] == np.asarray(b)[None, :]).astype(float)

def genetic(Kf, Km, A, B):
    ia, ib = A.gen.values.astype(bool), B.gen.values.astype(bool); kf = np.zeros((len(A), len(B))); km = kf.copy()
    kf[np.ix_(ia, ib)] = Kf.loc[A.f[ia], B.f[ib]].values; km[np.ix_(ia, ib)] = Km.loc[A.m[ia], B.m[ib]].values
    return dict(seed_parent=kf, pollinator=km, specific_cross=kf * km, leftover_hybrid=same(A.ent, B.ent) * np.outer(ia, ib))

def reml(y, X, V, R):
    nm = list(V); n = len(y); vy = np.var(y - X @ np.linalg.lstsq(X, y, rcond=None)[0])
    def f(t):
        s = np.exp(t); S = np.diag(R * s[-1])
        for a, b in zip(s, V.values()): S += a * b
        L = sl.cho_factor(S, lower=True); Si = sl.cho_solve(L, np.eye(n)); SX = Si @ X; A = X.T @ SX + 1e-9 * np.eye(X.shape[1])
        P = Si - SX @ np.linalg.inv(A) @ SX.T; Py = P @ y
        ll = np.log(np.diag(L[0])).sum() + .5 * np.linalg.slogdet(A)[1] + .5 * y @ Py
        g = [.5 * a * ((P * b).sum() - Py @ b @ Py) for a, b in zip(s, V.values())]
        g.append(.5 * s[-1] * ((np.diag(P) * R).sum() - (Py ** 2 * R).sum())); return ll, np.array(g)
    r = minimize(f, np.log(np.r_[[vy * .1] * len(nm), 1.]), jac=True, method="L-BFGS-B", bounds=[(-8, 8)] * (len(nm) + 1), options=dict(maxiter=60, ftol=1e-7))
    return dict(zip(nm + ["plot_error_scale"], np.exp(r.x)))

def rep_error(x, trait):
    """plot error variance of each trial, from differences between reps of the same hybrid"""
    r = x[trait] - x.groupby(["trial_id", "rep"])[trait].transform("mean"); q = r - r.groupby([x.trial_id, x.ent]).transform("mean")
    g = x.groupby("trial_id"); df = g.size() - g.ent.nunique() - g.rep.nunique() + 1
    return (q ** 2).groupby(x.trial_id).sum() / df

class Model:
    def __init__(s, x, trait, Kf, Km, vc=None, tall=None):
        s.x, s.Kf, s.Km, s.tall = x, Kf, Km, tall; y = x[trait].values
        X = pd.get_dummies(x.trial_id + "_" + x.rep.astype(str)).astype(float)
        for c in COMMERCIAL: X[c] = (x.ent == c).astype(float)
        if tall is not None: X["tall"] = tall(x)
        X = X.loc[:, X.abs().sum() > 0]; s.cols = list(X); X = X.values; R = x.trial_id.map(rep_error(x, trait)).values
        V = genetic(Kf, Km, x, x); T = same(x.trial_id, x.trial_id)
        V["parents_x_trial"] = (V["seed_parent"] + V["pollinator"]) * T; V["hybrid_x_trial"] = same(x.ent, x.ent) * T
        V["range"] = T * same(x["range"], x["range"]); V["pass"] = T * same(x["pass"], x["pass"])
        s.vc = vc or reml(y, X, V, R)
        S = np.diag(R * s.vc["plot_error_scale"]) + sum(s.vc[k] * V[k] for k in V)
        s.Si = np.linalg.inv(S); s.SX = s.Si @ X; s.Ai = np.linalg.pinv(X.T @ s.SX); s.b = s.Ai @ s.SX.T @ y
        s.a = s.Si @ (y - X @ s.b); s.err = float(np.mean(R) * s.vc["plot_error_scale"])
    def predict(s, q, cov=False):
        q = q.reset_index(drop=True).assign(gen=True); c = genetic(s.Kf, s.Km, q, s.x); C = sum(s.vc[k] * c[k] for k in c)
        Xq = np.zeros((len(q), len(s.cols)))
        if s.tall is not None and "tall" in s.cols: Xq[:, s.cols.index("tall")] = s.tall(q)
        u = C @ s.a + Xq @ s.b
        if not cov: return u
        c0 = genetic(s.Kf, s.Km, q, q); W = Xq - C @ s.SX
        return u, sum(s.vc[k] * c0[k] for k in c0) - C @ s.Si @ C.T + W @ s.Ai @ W.T
    def line(s, l):
        """value of one parent line and its standard error, against the average of its side"""
        side, K, k = ("f", s.Kf, "seed_parent") if l in s.Kf.index else ("m", s.Km, "pollinator")
        g = s.x.gen.values.astype(bool); v = np.zeros(len(s.x)); v[g] = K.loc[l, s.x[side][g]].values; v *= s.vc[k]
        w = v @ s.SX; return v @ s.a, np.sqrt(max(0, s.vc[k] * K.loc[l, l] - v @ s.Si @ v + w @ s.Ai @ w))

def entry_means(x, trait="yld"):
    X = pd.get_dummies(x.trial_id + "_" + x.rep.astype(str)).astype(float); E = pd.get_dummies(x.ent).astype(float)
    w = 1 / np.sqrt(x.trial_id.map(rep_error(x, trait)).values)
    b = np.linalg.lstsq(np.c_[X.values, E.values] * w[:, None], x[trait].values * w, rcond=None)[0][X.shape[1]:]
    return pd.Series(b, E.columns)

# ------------------------------------------------------------------ choosing the list
def choose(E, food, new=MIN_NEW, n=N_CROSS):
    """best total predicted yield inside every limit, solved exactly (integer programme)"""
    e = len(E); males = list(E.m.unique()); k = len(males); A, lo, hi = [], [], []
    def add(a, z, l, h): A.append(np.r_[np.asarray(a, float), z]); lo.append(l); hi.append(h)
    O = np.zeros(k); add(np.ones(e), O, n, n); add(E.new, O, new, n); add(E.food, O, food, n)
    for q in E.f.unique(): add(E.f == q, O, 0, MAX_PER_F)
    for i, q in enumerate(males):
        z = np.zeros(k); z[i] = 1; add(E.m == q, O, 0, MAX_PER_M)
        add((E.m == q) & (E.mdate == MALE_DATES[0]), -MAX_PER_M * z, -MAX_PER_M, 0)            # date 1 only if switch on
        add((E.m == q) & (E.mdate == MALE_DATES[1]), MAX_PER_M * z, 0, MAX_PER_M)              # date 2 only if switch off
    r = milp(np.r_[-E.d_yld.values, np.zeros(k)], constraints=LinearConstraint(np.array(A), lo, hi), integrality=np.ones(e + k), bounds=Bounds(0, 1))
    return E[r.x[:e] > .5] if r.status == 0 else None

def count_winners(S, C, u, i5, draws=40000, margin=0., extra=None):
    i = list(S.index) + [i5]; rng = np.random.default_rng(2026); z = rng.multivariate_normal(u[i], C[np.ix_(i, i)], draws)
    if extra is not None: z = z + rng.normal(0, np.sqrt(extra), z.shape)
    return (z[:, :-1] > z[:, -1:] + margin).sum(1)

# ------------------------------------------------------------------ main
def main(inp, out):
    plots, hyb, sites, fem, mal, kasp, geno = read_all(inp); ped = pd.concat([fem, mal]).Pedigree
    d = apply_shifts(add_yield(plots, sites))
    log("=== CHECKS ==="); check_markers(geno, ped, "Marker samples as labelled")
    for a, b in MARKER_SWAPS: geno[[a, b]] = geno[[b, a]].values
    check_markers(geno, ped, "Marker samples after correction")
    check_maps(d, "entry", "Plots as mapped"); check_maps(d, "ent", "Plots after correction")
    for (l, a), g in KASP_FILL.items():
        assert kasp.loc[l, a] == "no call"; kasp.loc[l, a] = g
        fam = [z for z in ped.index if l in ped[z]]; log(f"Trait panel {l} {a}: no call, taken as {g}; parents {ped[l]}:", [kasp[a].get(z) for z in ped[l].split(" / ")], "progeny:", sorted(set(kasp.loc[fam, a])))
    for l in kasp.index:
        if "/" in ped[l]:
            a, b = ped[l].split(" / ")
            for c in kasp.columns[1:]:
                if kasp.loc[a, c] == kasp.loc[b, c] != kasp.loc[l, c]: log("Trait panel conflicts with pedigree:", l, c)
    Kf, Km = kernel(geno, [l for l in geno if l in fem.index]), kernel(geno, [l for l in geno if l in mal.index])

    def prep(trait, water="dryland", years=None, dd=d):
        x = dd[~dd.ent.isin(["FILL", "MIXED"]) & dd[trait].notna()]
        if water: x = x[x.water == water]
        if years: x = x[x.year.isin(years)]
        if trait == "yld": x = x[x.note.isna()]          # damaged, lodged, skipped or one-row plots are not yield
        x = x.reset_index(drop=True); x["f"], x["m"] = x.ent.map(hyb.female), x.ent.map(hyb.male); return x.assign(gen=x.f.notna())
    genes = {l: kasp.loc[l] for l in kasp.index}
    has = lambda f, m, a, c: c in genes[f][a] or c in genes[m][a]
    is_tall = lambda q: np.array([float(isinstance(f, str) and has(f, m, "Dw2", "G") and has(f, m, "Dw3", "C")) for f, m in zip(q.f, q.m)])
    X = prep("yld"); trials = list(X.trial_id.unique())
    log("\n=== MODEL ==="); log(f"Dryland: {len(trials)} trials, {X.ent.nunique()} entries, {len(X)} usable yield plots;", f"{int((d.note.notna()).sum())} plots in all trials set aside for field notes")
    My = Model(X, "yld", Kf, Km); Mb = Model(prep("days_half_bloom"), "days_half_bloom", Kf, Km); Mh = Model(prep("height_in"), "height_in", Kf, Km, tall=is_tall)
    for n_, M in (("yield", My), ("bloom", Mb), ("height", Mh)): log(n_, "variances:", {k: round(float(v), 2) for k, v in M.vc.items()}, "mean plot error variance", round(M.err, 1))

    # ---- every possible cross
    used = set(hyb.female.dropna()) | set(hyb.male.dropna()); tested = {(f, m): e for e, f, m in zip(hyb.index, hyb.female, hyb.male) if isinstance(f, str)}
    Q = pd.DataFrame([(f, m) for f in fem.index for m in mal.index], columns=["f", "m"]); Q["ent"] = [tested.get((f, m), f + "x" + m) for f, m in zip(Q.f, Q.m)]
    i5 = Q.index[Q.ent == CHECK][0]
    for nm, M in (("yld", My), ("bloom", Mb), ("height", Mh)):
        u, C = M.predict(Q, cov=True); Q["d_" + nm] = u - u[i5]; Q["se_" + nm] = np.sqrt(np.maximum(0, np.diag(C) + C[i5, i5] - 2 * C[:, i5]))
        if nm == "yld": U, CV = u, C
    h5 = prep("height_in"); h5 = h5[h5.ent == CHECK].groupby("trial_id")[["height_in", "days_half_bloom"]].mean().mean(); y5 = X[X.ent == CHECK].groupby("trial_id").yld.mean().mean()
    g2 = pd.Series({l: genes[l]["Dw2"] + genes[l]["Dw3"] for l in genes}); ht = pd.concat([fem, mal])["Height (in)"]
    short_fx = ht[g2 == "C:CG:G"].mean() - ht[g2 == "G:GG:G"].mean()           # extra-dwarf lines against standard lines, nursery
    Q["short"] = [not has(f, m, "Dw2", "G") and not has(f, m, "Dw3", "C") for f, m in zip(Q.f, Q.m)]
    Q["height"] = h5.height_in + Q.d_height + short_fx * Q.short; Q["tall"] = is_tall(Q)
    log(f"{CHECK} dryland means: yield {y5:.1f} bu/ac, bloom {h5.days_half_bloom:.1f} d, height {h5.height_in:.1f} in; double-dwarf height adjustment {short_fx:.1f} in, {sum(Q.short & Q.ent.str.startswith('GX'))} such hybrids ever tested")
    Q["p_beat"] = np.where(Q.index == i5, np.nan, norm.cdf(Q.d_yld / Q.se_yld.clip(lower=1e-6))); Q["p_bloom"] = norm.cdf((MAX_BLOOM_LATE - Q.d_bloom) / Q.se_bloom.clip(lower=1e-6))
    Q["new"] = ~(Q.f.isin(used) & Q.m.isin(used))
    Q["food"] = [(fem.Grain[f] == mal.Grain[m] == "white") and (fem["Plant color"][f] == mal["Plant color"][m] == "tan") for f, m in zip(Q.f, Q.m)]
    Q["tannin"] = [has(f, m, "Tan1", "A") and has(f, m, "Tan2", "C") for f, m in zip(Q.f, Q.m)]
    Q["rmes"] = [has(f, m, "RMES1", "G") for f, m in zip(Q.f, Q.m)]; rest = {"A1": "Restores A1", "A2": "Restores A2"}
    Q["restore"] = [mal.loc[m, rest[fem.Cytoplasm[f]]] for f, m in zip(Q.f, Q.m)]
    fb = fem["Days to half bloom"]; mb = mal["Days to half bloom"]
    def gap(f, m, dt): return int((dt - FEMALE_DATE).days + mb[m] - fb[f])
    Q["gap1"] = [gap(f, m, MALE_DATES[0]) for f, m in zip(Q.f, Q.m)]; Q["gap2"] = [gap(f, m, MALE_DATES[1]) for f, m in zip(Q.f, Q.m)]
    Q["mdate"] = pd.NaT
    for g, dt in (("gap1", MALE_DATES[0]), ("gap2", MALE_DATES[1])): Q.loc[Q[g].between(NICK_LO, NICK_HI), "mdate"] = dt
    Q["gap"] = np.where(Q.mdate == MALE_DATES[0], Q.gap1, Q.gap2)
    def why(r):
        o = []
        if (r.f, r.m) in tested: o.append(f"Already in trials ({r.ent})")
        for l, t in ((r.f, fem), (r.m, mal)):
            if t["Seed on hand (g)"][l] < MIN_SEED: o.append(f"Seed short: {l} has {t['Seed on hand (g)'][l]} g")
        if r.restore == "no": o.append(f"Sterile: {r.m} does not restore {fem.Cytoplasm[r.f]}")
        if r.restore == "not tested": o.append(f"Fertility unknown: {r.m} not tested on {fem.Cytoplasm[r.f]}")
        if r.tannin: o.append("Tannin")
        if not r.rmes: o.append("No RMES1 from either parent")
        if pd.isna(r.mdate): o.append(f"No nick: pollinator {r.gap1:+d} d ({MALE_DATES[0]:%b} {MALE_DATES[0].day}) or {r.gap2:+d} d ({MALE_DATES[1]:%b} {MALE_DATES[1].day})")
        if r.d_bloom > MAX_BLOOM_LATE: o.append(f"Too late: {r.d_bloom:+.1f} d against {CHECK}" if round(r.d_bloom, 1) > MAX_BLOOM_LATE else f"Too late: {r.d_bloom:+.2f} d against {CHECK}")
        if r.height > MAX_HEIGHT: o.append(f"Too tall: {r.height:.0f} in")
        return "; ".join(o)
    Q["why"] = Q.apply(why, axis=1); Q["ok"] = Q.why == ""
    log("\n=== CROSSES ==="); log(f"{len(Q)} possible, {Q.ok.sum()} pass every rule ({(Q.ok & Q.new).sum()} with a never-crossed line, {(Q.ok & Q.food).sum()} food grade)")
    for lab, s in (("already tested", Q.ent.isin(tested.values())), ("seed short", Q.why.str.contains("Seed short")), ("fertility", Q.restore != "yes"), ("tannin", Q.tannin), ("no RMES1", ~Q.rmes), ("no nick", Q.mdate.isna()), ("too late", Q.d_bloom > MAX_BLOOM_LATE), ("too tall", Q.height > MAX_HEIGHT)): log(f"   fail {lab}: {int(s.sum())}")
    log("Food-grade parents pairs with RMES1 and no tannin:"); log(Q[Q.food & Q.rmes & ~Q.tannin][["f", "m", "ent", "d_yld", "se_yld", "d_bloom", "height", "gap1", "gap2", "why"]].round(1).to_string())
    food = min(MIN_FOOD, int((Q.ok & Q.food).sum())); S = None
    while S is None: S = choose(Q[Q.ok], food); food -= S is None
    log(f"List: food-grade minimum asked {MIN_FOOD}, possible {food}; never-crossed lines {S.new.sum()}; mean {S.d_yld.mean():+.1f} bu/ac against {CHECK}")
    cnt = count_winners(S, CV, U, i5); c5 = count_winners(S, CV, U, i5, margin=5.)
    noise = (My.vc["parents_x_trial"] * 2 + My.vc["hybrid_x_trial"] + My.err / 2) / 3; cobs = count_winners(S, CV, U, i5, extra=noise)
    N = dict(exp=S.p_beat.sum(), lo=np.percentile(cnt, 10), hi=np.percentile(cnt, 90), lo95=np.percentile(cnt, 5), hi95=np.percentile(cnt, 95), by5=c5.mean(), obs=cobs.mean(), obslo=np.percentile(cobs, 10), obshi=np.percentile(cobs, 90), odds80=int((S.p_beat >= .8).sum()), mid=int(S.p_beat.between(.35, .8).sum()), low=int((S.p_beat < .35).sum()))
    log(f"Expected to beat {CHECK} on dryland: {N['exp']:.1f} of {len(S)}; 80 % range {N['lo']:.0f}-{N['hi']:.0f}, 90 % range {N['lo95']:.0f}-{N['hi95']:.0f}; by 5 bu or more: {N['by5']:.1f}; showing above it in a 3-site 2-rep trial: {N['obs']:.1f} ({N['obslo']:.0f}-{N['obshi']:.0f})")
    log(f"   chance 80 % or better: {N['odds80']} crosses; 35-80 %: {N['mid']}; under 35 %: {N['low']}; never-crossed-line crosses: expect {S[S.new].p_beat.sum():.1f} of {S.new.sum()}")
    for k in (0, 2): log(f"   mean if food-grade minimum were {k}:", round(choose(Q[Q.ok], k).d_yld.mean(), 2))
    E2 = Q[Q.ok | ((Q.why.str.startswith("No nick")) & ~Q.why.str.contains(";") & Q.gap2.eq(NICK_HI + 1))].copy(); E2.loc[E2.mdate.isna(), "mdate"] = MALE_DATES[1]
    one = E2[E2.food]; B = choose(E2[Q.ok.reindex(E2.index) | E2.food], len(one))
    log("If food-grade crosses one day outside the bloom window were allowed:", len(one), "food grade,", list(zip(one.f, one.m, one.d_yld.round(1))), "list mean", None if B is None else round(B.d_yld.mean(), 1))
    if B is not None: log("   in:", [f"{a}x{b}" for a, b in zip(B.f, B.m) if (a, b) not in set(zip(S.f, S.m))], "out:", [f"{a}x{b}" for a, b in zip(S.f, S.m) if (a, b) not in set(zip(B.f, B.m))])
    nl = [l for l in ped.index if l not in used]; log(f"Never-crossed lines on the list: {sorted((set(S.f) | set(S.m)) & set(nl))} of {len(nl)} in the register")
    log("Crosses on the list with the marker swap partners:", [f"{a}x{b}" for a, b in zip(S.f, S.m) if b in sum(MARKER_SWAPS, ())])
    log(S.sort_values("d_yld", ascending=False)[["f", "m", "new", "food", "mdate", "gap", "d_yld", "se_yld", "p_beat", "d_bloom", "p_bloom", "height", "short"]].assign(mdate=S.mdate.dt.strftime("%b %d")).round(2).to_string())

    # ---- how well does it predict
    log("\n=== HOW WELL IT PREDICTS ==="); hh = hyb[hyb.female.notna()].reset_index().rename(columns=dict(hybrid="ent", female="f", male="m"))
    past = sorted(int(y) for y in d.year.unique() if y < TEST_YEAR); xt = prep("yld", years=[TEST_YEAR]); ob = entry_means(xt); tr = prep("yld", years=past); Mp = Model(tr, "yld", Kf, Km)
    seen = set(d[d.year.isin(past)].ent); T = hh[hh.ent.isin(ob.index)].copy(); T["o"] = T.ent.map(ob); T["p"] = Mp.predict(T); T5 = T[T.ent == CHECK].iloc[0]
    T["old"] = T.ent.isin(seen); F = T[~T.old].copy(); V = {}
    rv = rep_error(xt, "yld"); cnts = xt.groupby(["ent", "trial_id"]).size().unstack().reindex(columns=rv.index)
    ev = lambda e: np.nansum([rv[t] / cnts.loc[e, t] for t in rv.index if cnts.loc[e, t] > 0]) / cnts.loc[e].notna().sum() ** 2 + (2 * Mp.vc["parents_x_trial"] + Mp.vc["hybrid_x_trial"]) / cnts.loc[e].notna().sum()
    F["ev"] = [ev(e) for e in F.ent]; ue = set(hh[hh.ent.isin(seen)].f) | set(hh[hh.ent.isin(seen)].m)
    V["n_new"], V["r_new"], V["r_old"], V["n_old"] = len(F), F.p.corr(F.o), T[T.old].p.corr(T[T.old].o), int(T.old.sum()); V["n_newline"] = int((~(F.f.isin(ue) & F.m.isin(ue))).sum())
    V["ceil"] = np.sqrt(1 - F.ev.mean() / F.o.var()); V["slope"] = np.polyfit(F.p, F.o, 1)[0]; V["rmse"] = np.sqrt(np.mean(((F.o - F.o.mean()) - (F.p - F.p.mean())) ** 2))
    uq, Cq = Mp.predict(pd.concat([F, T[T.ent == CHECK]]), cov=True); n = len(F); dp = uq[:n] - uq[n]; dv = np.diag(Cq)[:n] + Cq[n, n] - 2 * Cq[:n, n]; do = F.o.values - T5.o; tot = dv + F.ev.values + ev(CHECK); po = norm.cdf(dp / np.sqrt(tot))
    V["exp_beat"], V["obs_beat"], V["cover80"] = po.sum(), int((do > 0).sum()), np.mean(np.abs(do - dp) < 1.2816 * np.sqrt(tot)); top = np.argsort(-dp)[:10]; V["top10_beat"], V["top10_mean"], V["top10_pred"] = int((do[top] > 0).sum()), do[top].mean(), dp[top].mean()
    V["all_beat_rate"] = (do > 0).mean(); V["all_mean"] = do.mean()
    for lab, w in (("avg_dry", "dryland"), ("avg_all", None)):     # picking on plain parent averages, for comparison
        m_ = entry_means(prep("yld", water=w, years=past)); z = hh[hh.ent.isin(m_.index)].copy(); z["o"] = z.ent.map(m_); V["r_" + lab] = (F.f.map(z.groupby("f").o.mean()) + F.m.map(z.groupby("m").o.mean())).corr(F.o)
    log(f"Trained on {past[0]}-{past[-1]}, tested on {TEST_YEAR} dryland: {V['n_new']} hybrids new that year, r = {V['r_new']:.2f} (best possible with trial noise about {V['ceil']:.2f}); {V['n_old']} already-tested hybrids r = {V['r_old']:.2f}; only {V['n_newline']} of the new ones had a first-time line")
    log(f"   typical miss {V['rmse']:.1f} bu/ac, slope {V['slope']:.2f}; plain parent averages: dryland only r = {V['r_avg_dry']:.2f}, all trials mixed r = {V['r_avg_all']:.2f}")
    log(f"   beat {CHECK}: expected {V['exp_beat']:.1f}, seen {V['obs_beat']} of {V['n_new']}; top 10 by model: {V['top10_beat']} beat it, mean {V['top10_mean']:+.1f} (predicted {V['top10_pred']:+.1f}); 80 % ranges held {V['cover80']:.0%}")
    for tr_, nm, tl in (("days_half_bloom", "bloom", None), ("height_in", "height", is_tall)):
        m_ = Model(prep(tr_, years=past), tr_, Kf, Km, tall=tl); o_ = F.ent.map(entry_means(prep(tr_, years=[TEST_YEAR]), tr_)); p_ = m_.predict(F); V["r_" + nm] = np.corrcoef(o_, p_)[0, 1]; V["miss_" + nm] = np.std(o_ - p_); log(f"   {nm}: r = {V['r_' + nm]:.2f}, typical miss {V['miss_' + nm]:.1f}")
    # pretend each derived line had never been crossed: drop it (and lines bred from it) and predict it
    allm = entry_means(X); hh["o"] = hh.ent.map(allm); L = []; hold = {}
    for l in [z for z in ped.index if z in used and "/" in ped[z]]:
        ds = {l} | {z for z in ped.index if l in ped[z]}; cut = lambda x: x[~(x.f.isin(ds) | x.m.isin(ds))].reset_index(drop=True)
        M = Model(cut(X), "yld", Kf, Km, vc=My.vc); a, b = ped[l].split(" / "); side, oth = ("f", "m") if l in fem.index else ("m", "f")
        t = hh[(hh[side] == l) & hh.o.notna()]; ov = {z: M.line(z)[0] for z in t[oth].unique()}
        L.append((l, side, len(t), M.line(l)[0], (M.line(a)[0] + M.line(b)[0]) / 2, (t.o - t[oth].map(ov)).mean()))
        M2 = Model(cut(tr), "yld", Kf, Km, vc=Mp.vc); k = F[F[side] == l]
        if len(k): hold.setdefault(side, {}).update(zip(k.ent, M2.predict(k)))
    L = pd.DataFrame(L, columns=["line", "side", "n", "pred", "famavg", "obs"]); c = lambda s: s - s.groupby(L.side).transform("mean"); V["n_loo"] = len(L)
    V["r_line"] = c(L.pred).corr(c(L.obs)); V["r_line_f"], V["r_line_m"] = [L[L.side == s].pred.corr(L[L.side == s].obs) for s in "fm"]; V["r_fam"] = c(L.famavg).corr(c(L.obs))
    L["wi_p"], L["wi_o"] = c(L.pred) - c(L.famavg), c(L.obs) - c(L.famavg); V["r_within"] = L.wi_p.corr(L.wi_o)
    pr = []                                                                                         # full-sib pairs: does the model pick the better one?
    for a, b in itertools.combinations(L.line, 2):
        if ped[a] == ped[b]: x_, y_ = L.set_index("line").loc[a], L.set_index("line").loc[b]; pr.append((x_.pred - y_.pred) * (x_.obs - y_.obs) > 0)
    V["sib_n"], V["sib_ok"] = len(pr), int(sum(pr)); V["sd_within"] = np.sqrt((L.wi_o ** 2).mean())
    log(f"Pretending each of {V['n_loo']} bred lines had never been crossed: predicted against actual line value r = {V['r_line']:.2f} (seed parents {V['r_line_f']:.2f}, pollinators {V['r_line_m']:.2f})")
    log(f"   average of its two parents alone r = {V['r_fam']:.2f}; differences from that family average r = {V['r_within']:.2f}; better of two full sisters picked {V['sib_ok']} of {V['sib_n']} times")
    h1 = {s: F[F.ent.isin(hold[s])] for s in hold}; a_ = pd.concat([pd.DataFrame(dict(p=[hold[s][e] for e in h1[s].ent], o=h1[s].o.values)) for s in hold]); V["r_2025_held"] = np.mean([np.corrcoef([hold[s][e] for e in h1[s].ent], h1[s].o)[0, 1] for s in hold])
    log(f"   {TEST_YEAR} new hybrids with one parent's records removed: r = {V['r_2025_held']:.2f} (seed parent or pollinator removed, averaged; {len(a_)} predictions)")
    V["se_new"], V["se_old"] = Q[Q.ok & Q.new].se_yld.mean(), Q[Q.ok & ~Q.new].se_yld.mean(); log(f"   typical uncertainty of a usable cross against {CHECK}: +/-{V['se_new']:.1f} with a never-crossed line, +/-{V['se_old']:.1f} without")

    # ---- named hybrids
    log("\n=== NAMED HYBRIDS ==="); pv = d[~d.ent.isin(["FILL", "MIXED"]) & (d.yld.notna())]; gm = pv.pivot_table(index="trial_id", columns="entry", values="yld"); w = sites.Water.reindex(gm.index)
    log("GX22-041 and check, all plots as recorded:", gm[["GX22-041", CHECK]].mean().round(1).to_dict(), "wins", int((gm["GX22-041"] > gm[CHECK]).sum()), "of", len(gm))
    cl = pv[pv.note.isna()].pivot_table(index="trial_id", columns="ent", values="yld"); H = []
    best = Q[Q.ent.isin(tested.values()) & Q.why.str.fullmatch(r"Already in trials \([^)]*\)") | Q.ent.isin(["GX22-041"])]
    for e in best.ent:
        if e not in cl or e == CHECK: continue
        for wt in ("dryland", "sprinkler"):
            z = (cl[e] - cl[CHECK])[w == wt].dropna()
            if len(z): H.append((e, wt, len(z), int((z > 0).sum()), cl.loc[z.index, e].mean(), cl.loc[z.index, CHECK].mean(), z.mean()))
    H = pd.DataFrame(H, columns=["hybrid", "water", "trials", "wins", "yield", "check", "diff"]).merge(Q[["ent", "f", "m", "food", "d_yld", "se_yld", "d_bloom", "height"]], left_on="hybrid", right_on="ent").drop(columns="ent").sort_values("d_yld", ascending=False)
    log(H.round(1).to_string()); bf = prep("days_half_bloom"); log("GX22-041 dryland bloom against check, observed:", round((bf[bf.ent == "GX22-041"].groupby("trial_id").days_half_bloom.mean() - bf[bf.ent == CHECK].groupby("trial_id").days_half_bloom.mean()).mean(), 1), "seed on hand g:", {l: int(pd.concat([fem, mal])["Seed on hand (g)"][l]) for l in hyb.loc["GX22-041", ["female", "male"]]})
    write_book(out, Q, S, fem, mal, kasp, My, Mb, Mh, V, N, used, X, h5, y5, food, ped, H)
    open(os.path.join(out, "model_run_log.txt"), "w").write("\n".join(LOG) + "\n")

# ------------------------------------------------------------------ the workbook
HEAD, INKF = PatternFill("solid", fgColor="1F3D2B"), Font(name="Calibri", size=10, bold=True, color="FFFFFF")
BODY, BOLD = Font(name="Calibri", size=10), Font(name="Calibri", size=10, bold=True); LINE = Border(bottom=Side(style="thin", color="D0D0D0"))
LATE, EARLY, PICK = PatternFill("solid", fgColor="FCE9D3"), PatternFill("solid", fgColor="DDEBF7"), PatternFill("solid", fgColor="E2F0D9")
def put(ws, r, vals, font=BODY, fill=None, fmt=None, wrap=False, center=()):
    for j, v in enumerate(vals, 1):
        if isinstance(v, (np.floating, float)): v = None if pd.isna(v) else float(v)
        elif isinstance(v, np.integer): v = int(v)
        c = ws.cell(r, j, v); c.font = font; c.border = LINE; c.alignment = Alignment(vertical="center" if not wrap else "top", wrap_text=wrap, horizontal="center" if j in center else None)
        if fill: c.fill = fill
        if fmt and j in fmt: c.number_format = fmt[j]
def header(ws, r, vals):
    put(ws, r, vals, INKF, HEAD, wrap=True)
    for j in range(1, len(vals) + 1): ws.cell(r, j).alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    ws.row_dimensions[r].height = 46
def title(ws, t, subs):
    ws["A1"] = t; ws["A1"].font = Font(name="Calibri", size=14, bold=True, color="1F3D2B")
    for i, s in enumerate(subs, 2): ws.cell(i, 1, s).font = BODY
    return len(subs) + 3
def widths(ws, w):
    for i, x in enumerate(w, 1): ws.column_dimensions[get_column_letter(i)].width = x
def page(ws, rep=None, tall=0):
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = tall; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = .4; ws.page_margins.top = ws.page_margins.bottom = .5; ws.sheet_view.showGridLines = False
    if rep: ws.print_title_rows = rep

def write_book(out, Q, S, fem, mal, kasp, My, Mb, Mh, V, N, used, X, h5, y5, food, ped, H):
    wb = Workbook(); ws = wb.active; ws.title = "Crossing list"; 
    S = S.sort_values(["mdate", "m", "f"]).copy(); S["no"] = range(1, len(S) + 1)
    swap = sum(MARKER_SWAPS, ())
    def note(r):
        o = []
        if r.m in swap: o.append("Check seed color before planting, see below the list")
        if r.short: o.append("Short: both parents extra-dwarf, no such hybrid tested yet")
        if r.p_bloom < .8: o.append(f"Near the bloom limit ({r.p_bloom:.0%} chance of making it)")
        if r.food and r.p_beat < .2: o.append("On the list for the mill, not for yield")
        if r.m == "GR222": o.append("GR222 RMES1 taken from its parents")
        return ". ".join(o)
    r = title(ws, "2026 crossing list", [f"All seed parents go in {FEMALE_DATE:%B} {FEMALE_DATE.day}. One row and one planting date per pollinator. Blue = pollinator planted {MALE_DATES[0]:%B} {MALE_DATES[0].day}, orange = {MALE_DATES[1]:%B} {MALE_DATES[1].day}.",
        f"Yield, bloom and height are model predictions for dryland, against {CHECK} ({y5:.0f} bu/ac, {h5.days_half_bloom:.0f} days and {h5.height_in:.0f} in over our {X.trial_id.nunique()} dryland trials). Yield range is the 80 % range."])
    header(ws, r, ["Cross no.", "Seed parent", "Pollinator", "Pollinator planting date", "Seed parent half bloom", "Pollinator half bloom", "Pollinator days after seed parent", f"Yield against {CHECK} (bu/ac)", "Low end", "High end", f"Chance it beats {CHECK}", f"Bloom against {CHECK} (days)", "Height (in)", "Never-crossed line", "Food grade", "Note"]); r0 = r + 1
    for t in S.itertuples():
        r += 1; z = 1.2816 * t.se_yld
        nl = ", ".join(l for l in (t.f, t.m) if l not in used)
        put(ws, r, [t.no, t.f, t.m, t.mdate.to_pydatetime(), (FEMALE_DATE + pd.Timedelta(days=int(fem["Days to half bloom"][t.f]))).to_pydatetime(), (t.mdate + pd.Timedelta(days=int(mal["Days to half bloom"][t.m]))).to_pydatetime(), int(t.gap), round(t.d_yld, 1), round(t.d_yld - z, 1), round(t.d_yld + z, 1), round(t.p_beat, 2), round(t.d_bloom, 1), round(t.height), nl, "yes" if t.food else "", note(t)],
            fmt={4: "mmm d", 5: "mmm d", 6: "mmm d", 7: "+0;-0;0", 8: "+0.0;-0.0;0.0", 9: "+0.0;-0.0;0.0", 10: "+0.0;-0.0;0.0", 11: '[>=0.985]">98%";0%', 12: "+0.0;-0.0;0.0", 13: "0"}, center=range(1, 16), wrap=True)
        for j in (2, 3, 4): ws.cell(r, j).font = BOLD; ws.cell(r, j).fill = EARLY if t.mdate == MALE_DATES[0] else LATE
    r += 1; put(ws, r, ["", "All 24", "", "", "", "", "", round(S.d_yld.mean(), 1), "", "", round(S.p_beat.sum(), 1), "", "", int(S.new.sum()), int(S.food.sum()), f"Yield is the average. Chance adds up to the number expected to beat {CHECK}. Last two are counts."], BOLD, PICK, {8: "+0.0;-0.0;0.0", 11: "0.0"}, center=range(1, 16), wrap=True)
    r += 2; ws.cell(r, 1, "Before planting").font = BOLD
    r += 1; ws.cell(r, 1, "GR227: open the GR227 and GR234 packets and look at the seed. GR227 is WHITE and GR234 is RED. The marker results for these two came back switched, most likely at the lab bench, but the packets could be switched instead. If the GR227 packet holds red seed, plant nothing from either packet until Julie has been told: the white seed is the line these crosses need.").font = BODY; ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=16); ws.cell(r, 1).alignment = Alignment(wrap_text=True, vertical="top"); ws.row_dimensions[r].height = 30
    r += 2
    def rows_table(col, name, groups, grams):
        ws.cell(r, col, name + " rows").font = BOLD
        for k, v in enumerate(["Row", name, "Plant on", "Crosses", "Seed on hand (g)", "Cross nos."]): c = ws.cell(r + 1, col + k, v); c.font, c.fill, c.alignment = INKF, HEAD, Alignment(wrap_text=True, horizontal="center", vertical="center")
        for i, (l, dt, g) in enumerate(groups, 1):
            for k, v in enumerate([i, l, dt.to_pydatetime(), len(g), int(grams[l]), ", ".join(map(str, g.no))]):
                c = ws.cell(r + 1 + i, col + k, v); c.font, c.border, c.alignment = BODY, LINE, Alignment(horizontal="center"); c.number_format = "mmm d" if k == 2 else "General"
    rows_table(1, "Pollinator", [(m, dt, g) for (dt, m), g in S.groupby(["mdate", "m"])], mal["Seed on hand (g)"])
    rows_table(9, "Seed parent", [(f, FEMALE_DATE, g) for f, g in S.groupby("f")], fem["Seed on hand (g)"]); ws.row_dimensions[r + 1].height = 32
    widths(ws, [7, 11, 11, 11, 11, 13, 12, 13, 8, 9, 10, 13, 10, 13, 8, 46]); page(ws, tall=1); ws.freeze_panes = ws.cell(r0, 4)

    ws = wb.create_sheet("All crosses"); on = set(zip(S.f, S.m)); no = dict(zip(zip(S.f, S.m), S.no))
    r = title(ws, "Every seed parent by pollinator cross", [f"{len(Q):,} crosses, best predicted dryland yield first. {int(Q.ok.sum())} pass every rule. Use the filter arrows. 'Can be used' = passes all of the 2026 product target and Ingrid's block limits.", f"Crosses already in trials are shown with the model's estimate of them. No nick = days the pollinator reaches half bloom after (+) or before (-) the seed parent, for each planting date; it has to be {NICK_LO} to +{NICK_HI}."])
    header(ws, r, ["Seed parent", "Pollinator", "Can be used", "If not, why not", "On 2026 list (cross no.)", "Yield against GC 5210 (bu/ac)", "Plus or minus (80 %)", "Chance it beats GC 5210", "Bloom against GC 5210 (days)", "Height (in)", "Pollinator planting date", "Never-crossed line", "Food grade", "Hybrid name if tested"]); r0 = r
    for t in Q.sort_values("d_yld", ascending=False).itertuples():
        r += 1; me = t.ent == CHECK
        put(ws, r, [t.f, t.m, "yes" if t.ok else "no", t.why, no.get((t.f, t.m)), round(t.d_yld, 1) + 0., round(1.2816 * t.se_yld, 1), None if me else round(t.p_beat, 2), round(t.d_bloom, 1) + 0., round(t.height), None if pd.isna(t.mdate) else t.mdate.to_pydatetime(), "yes" if t.new else "", "yes" if t.food else "", "" if t.ent == f"{t.f}x{t.m}" else t.ent],
            fill=PICK if (t.f, t.m) in on else None, fmt={6: "+0.0;-0.0;0.0", 7: "0.0", 8: '[>=0.985]">98%";[<0.015]"<2%";0%', 9: "+0.0;-0.0;0.0", 11: "mmm d"}, center=(1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14))
    ws.auto_filter.ref = f"A{r0}:N{r}"; ws.freeze_panes = ws.cell(r0 + 1, 3); widths(ws, [10, 10, 9, 92, 11, 13, 10, 11, 13, 8, 11, 11, 8, 13]); page(ws, f"{r0}:{r0}")

    ws = wb.create_sheet("Model"); r = title(ws, "How well the model predicts, and its main estimates", [f"Dryland plots only: {X.trial_id.nunique()} trials, {len(X):,} plots. r = 1 is perfect ranking, 0 is no better than a guess."])
    P = lambda x: round(float(x), 2)
    def block(t, rows, hd):
        nonlocal r; ws.cell(r, 1, t).font = Font(name="Calibri", size=11, bold=True, color="1F3D2B"); r += 1; header(ws, r, hd); ws.row_dimensions[r].height = 30
        for q in rows: r += 1; put(ws, r, q, wrap=True, center=(2,), fmt={2: "0" if isinstance(q[1], (int, np.integer)) else "0.00" if hd[0] == "Test" and abs(q[1] if isinstance(q[1], float) else 0) <= 1 else "0.0"})
        r += 2
    ny = TEST_YEAR
    block(f"1. If we had had it at the end of {ny - 1}", [
        [f"{ny} dryland, {V['n_new']} hybrids new that year", P(V["r_new"]), f"Trained only on earlier years. Only {V['n_newline']} of these had a first-time line, so this is the score for new crosses between lines already used."],
        ["Best score trial noise allows", P(V["ceil"]), f"Three 2-rep trials do not rank hybrids perfectly either."],
        [f"{ny} dryland, {V['n_old']} hybrids already in trials", P(V["r_old"]), "Not a fair test: the model had their own records."],
        ["Same new hybrids, from parents' plain dryland averages", P(V["r_avg_dry"]), "What averages alone would have given."],
        ["Same new hybrids, from parents' averages over all trials", P(V["r_avg_all"]), "Irrigated and dryland mixed."],
        ["Typical miss on a hybrid (bu/ac)", P(V["rmse"]), "Includes the noise in the trials."],
        ["Model's top 10 new hybrids: how many beat GC 5210", V["top10_beat"], f"Average {V['top10_mean']:+.1f} bu/ac, predicted {V['top10_pred']:+.1f}. Over all {V['n_new']}, {V['obs_beat']} beat it; the model expected {V['exp_beat']:.0f}."],
        ["Share of 80 % ranges that held", P(V["cover80"]), "Should be about 0.80."],
        ["Bloom, same test", P(V["r_bloom"]), f"Typical miss {V['miss_bloom']:.1f} days."], ["Height, same test", P(V["r_height"]), f"Typical miss {V['miss_height']:.1f} in."]], ["Test", "Result", "What it means"])
    block("2. Lines that have never been in a hybrid", [
        [f"Line value, each of {V['n_loo']} bred lines hidden in turn", P(V["r_line"]), f"Seed parents {V['r_line_f']:.2f}, pollinators {V['r_line_m']:.2f}. The line, its hybrids and lines bred from it were all taken out."],
        ["Same, using only the average of its two parents", P(V["r_fam"]), "Nearly all the skill comes from knowing the family."],
        ["Differences from the family average", P(V["r_within"]), "How well it sorts lines inside a family."],
        ["Better of two full sisters picked", f"{V['sib_ok']} of {V['sib_n']}", "A coin would get half. The pairs share lines, so treat this as rough."],
        [f"{ny} new hybrids, one parent's records hidden", P(V["r_2025_held"]), f"Compare with {V['r_new']:.2f} when both parents had records."]], ["Test", "Result", "What it means"])
    block("3. The 24 crosses against GC 5210 on dryland", [
        ["Expected number better than GC 5210", round(N["exp"], 1), f"80 % range {N['lo']:.0f} to {N['hi']:.0f}. Long-run dryland average, by any margin."], ["Expected number better by 5 bu/ac or more", round(N["by5"], 1), ""],
        ["Expected number that will show above it in the 2027 trials", round(N["obs"], 1), f"80 % range {N['obslo']:.0f} to {N['obshi']:.0f}. Includes trial noise."],
        ["Crosses with at least an 80 % chance", N["odds80"], f"{N['mid']} are between 35 and 80 %, {N['low']} are under 35 %."]], ["Item", "Result", "What it means"])
    vn = dict(seed_parent="Seed parent", pollinator="Pollinator", specific_cross="Specific cross of the two", leftover_hybrid="Left-over hybrid effect", parents_x_trial="Parents by trial", hybrid_x_trial="Hybrid by trial", range="Range in the field", **{"pass": "Pass in the field"})
    block("4. Where the differences come from (standard deviation, bu/ac)", [[b, round(np.sqrt(My.vc[a]), 1), "Same scale as yield. Bigger means it matters more." if a == "seed_parent" else ""] for a, b in vn.items()] + [["Plot to plot error", round(np.sqrt(My.err), 1), ""]], ["Source", "Size", "Note"])
    ws.cell(r, 1, "5. Value of every parent line in dryland hybrids").font = Font(name="Calibri", size=11, bold=True, color="1F3D2B"); r += 1
    ws.cell(r, 1, "Yield added to its hybrids (bu/ac), against the average line on the same side. Standard error is how uncertain that is. RMES1 'yes' = carries resistance.").font = BODY; r += 1
    header(ws, r, ["Line", "Yield added", "Pedigree", "Standard error", "Dryland hybrids tested", "Bloom added (days)", "Height added (in)", "RMES1", "Working Tan1", "Working Tan2", "Grain / plant"]); reg = pd.concat([fem, mal]); nt = pd.concat([X.groupby("f").ent.nunique(), X.groupby("m").ent.nunique()])
    for side in (fem.index, mal.index):
        for l in sorted(side, key=lambda z: -My.line(z)[0]):
            r += 1; k = kasp.loc[l]; put(ws, r, [l + (" (seed parent)" if l in fem.index else " (pollinator)"), round(My.line(l)[0], 1), ped[l], round(My.line(l)[1], 1), int(nt.get(l, 0)), round(Mb.line(l)[0], 1), round(Mh.line(l)[0], 1), "yes" if "G" in k.RMES1 else "", "yes" if "A" in k.Tan1 else "", "yes" if "C" in k.Tan2 else "", f"{reg.Grain[l]} / {reg['Plant color'][l]}"], fmt={2: "+0.0;-0.0;0.0", 4: "0.0", 6: "+0.0;-0.0;0.0", 7: "+0.0;-0.0;0.0"}, center=(2, 4, 5, 6, 7, 8, 9, 10))
    widths(ws, [52, 12, 66, 10, 10, 10, 10, 8, 9, 9, 15]); page(ws)

    ws = wb.create_sheet("Data decisions"); r = title(ws, "What was corrected, left out or assumed", []); header(ws, r, ["Item", "What was found", "What was done"])
    for q in [
        ["GR227 and GR234 marker samples", "Each sample disagrees with its own pedigree at 29 % of markers and fits the other's (under 1 %). They were in neighboring wells, G06 and H06. Trait panel and register agree with the pedigrees.", "Marker results switched back. Seed packets still to be checked by color: GR227 white, GR234 red."],
        ["24SAL rep 2", "Field log: two packets dropped together near the start of range 12. Heights and bloom match the map up to plot 1208, then match the next packet on the map to the end of the rep.", "Plots 1206 through 1801 moved to the hybrid really in them. Plots 1208 and 1207 left out: the double drop is in one of them."],
        ["Plots with field notes", "54 plots: bird or deer damage, lodged, plugged header, skips, one-row stands, lost weights.", "Not used for yield. Their bloom and height were kept."],
        ["Yield", "File holds plot weight and moisture, not bushels.", "Bushels at 14 % moisture and 56 lb, from two harvested rows at the real row spacing. McPherson was 20-inch rows in 2024 and 2025; using 30 inches would understate it by a third."],
        ["Irrigated trials", "Ranking under sprinklers has little to do with ranking on dryland. Later hybrids win under water and lose without it.", "Model uses the dryland trials only. A version that also used the irrigated ones (tried separately, not in the script) scored the same in the 2025 test."],
        ["23MCP", "Drought trial, 20 to 60 bu.", "Kept. It is dryland. With it left out (tried separately) 21 of the 24 crosses are the same."],
        ["FILL plots", "Border seed, not one hybrid.", "Not used."],
        ["Tannin", "Register says no testa on every line, but two clean lines can make a tannin hybrid when one brings working Tan1 and the other working Tan2. The December 2024 bleach test agrees with the genes: GX24-027 and GX24-031 black, GX24-015 white.", "Judged from the trait panel, for the hybrid."],
        ["Height", "Hybrids with working Dw2 from one parent and working Dw3 from the other run about 60 inches on dryland, from two short parents.", "Such crosses are ruled out on predicted height."],
        ["Double-dwarf crosses", "No hybrid with both parents carrying dw2 and dw3 has been tested.", "Height lowered by the difference seen between such lines and standard lines in the nursery. Yield prediction has no allowance for it."],
        ["GR222 RMES1", "No call on the trait panel.", "Taken as resistant: both its parents are resistant and its markers fit its pedigree."],
        ["GB105 Dw1", "No call on the trait panel.", "Taken as short: all lines bred from it are, and its hybrids are of normal height."],
        ["A2 seed parents", "GB102, GB107, GB119, GB136 and GB138 are A2. Not every pollinator restores A2, and some are untested.", "Used only with pollinators marked 'yes' for A2. 'Not tested' counts as no."],
        ["Food grade", "White grain and tan plant are both recessive.", "Both parents must be white and tan."],
        ["Bloom and height limits", "Predictions have some error.", "Judged on the predicted value. Crosses near the limit are noted on the list."]]: r += 1; put(ws, r, q, wrap=True)
    widths(ws, [30, 80, 70]); page(ws); wb.save(os.path.join(out, "GCH_2026_crossing_list.xlsx"))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--inputs", default="inputs"); ap.add_argument("--output", default="output"); a = ap.parse_args()
    os.makedirs(a.output, exist_ok=True); main(a.inputs, a.output)
