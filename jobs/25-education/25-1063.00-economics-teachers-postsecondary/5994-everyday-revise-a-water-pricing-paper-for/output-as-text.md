# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## replication/analysis\_v2.py

[Open the file](output/replication/analysis_v2.py) · Python code, 13 KB

```
"""
analysis_v2.py
Drought surcharge paper, SAER-25-0218, revision (May 2026)
Every number and table in the revised manuscript, and Figure 2.

Run:   python analysis_v2.py hmwsc_billing_panel.csv [output folder]
Needs: numpy, pandas, scipy, matplotlib

Sample rules and Table 3 regressions follow analysis_v1.do. New here: standard
errors clustered by meter-reading route (48), wild cluster bootstrap, event
study, estimates by thirds of prior use, average-price elasticity with a
simulated-price instrument, accounts open all 24 months, Poisson and levels
with the zero months kept.
"""
import sys, json
import numpy as np, pandas as pd
from scipy import stats

CSV = sys.argv[1] if len(sys.argv) > 1 else "hmwsc_billing_panel.csv"
OUT = sys.argv[2] if len(sys.argv) > 2 else "."
BOOT_REPS, SEED = 9999, 20260520
RES = {}                                      # everything reported, by name


# ---- tariff (Sheets R-1.3 and R-1.4) -----------------------------------------
def charge(q, surcharge):
    q, s = np.asarray(q, float), np.asarray(surcharge).astype(bool)
    return (2.60*np.minimum(q, 5) + np.where(s, 5.85, 3.90)*np.clip(q - 5, 0, 7)
            + np.where(s, 9.86, 5.80)*np.clip(q - 12, 0, None))


# ---- data --------------------------------------------------------------------
raw = pd.read_csv(CSV)
yr, mo = raw.bill_month.str[:4].astype(int), raw.bill_month.str[5:].astype(int)
raw["t"] = (yr - 2022)*12 + mo - 6            # 0 = June 2022 ... 23 = May 2024
raw["mesa"] = (raw.system == "MESA").astype(int)
raw["post"] = (raw.t >= 12).astype(int)       # June 2023 on
raw["did"] = raw.mesa*raw.post
raw["summer"] = mo.between(6, 9).astype(int)
raw["period"] = raw.t//3                      # 0 = Jun-Aug 2022 ... 7 = Mar-May 2024
raw["nbills"] = raw.groupby("acct_id").t.transform("size")
assert np.abs(charge(raw.use_kgal, raw.did) - raw.vol_chg).max() < 0.0051

actual = raw[raw.read_type == "A"].copy()     # estimated reads out, zeros kept
est = actual[actual.use_kgal > 0].copy()      # estimation sample
assert len(raw) == 15379 and len(actual) == 15088 and len(est) == 14917
est["lnuse"] = np.log(est.use_kgal)
est["did_summer"], est["mesa_summer"] = est.did*est.summer, est.mesa*est.summer
est["preuse"] = est.acct_id.map(est[est.post == 0].groupby("acct_id").use_kgal.mean())
est["lnap"] = np.log(est.vol_chg/est.use_kgal)                        # average price
est["lnsp"] = np.log(charge(est.preuse, est.did)/est.preuse)          # simulated price
EV = []
for k in range(8):
    if k != 3:                                # Mar-May 2023 is the reference
        est[f"ev{k}"] = est.mesa*(est.period == k); EV.append(f"ev{k}")


# ---- estimators --------------------------------------------------------------
def within(d, cols):
    """Partial out household and month effects."""
    M = np.column_stack([d[cols].to_numpy(float),
                         pd.get_dummies(d.t).to_numpy(float)[:, 1:]])
    a = pd.factorize(d.acct_id)[0]; n = np.bincount(a)
    M = M - np.column_stack([np.bincount(a, m)/n for m in M.T])[a]
    A, T = M[:, :len(cols)], M[:, len(cols):]
    return A - T@np.linalg.lstsq(T, A, rcond=None)[0]


def pack(b, V, G, n, d):
    se = np.sqrt(np.diag(V)); c = stats.t.ppf(.975, G - 1)
    return dict(b=b, se=se, V=V, p=2*stats.t.sf(np.abs(b/se), G - 1), lo=b - c*se,
                hi=b + c*se, G=G, n=n, hh=d.acct_id.nunique())


def meat(X, u, d):
    g = pd.factorize(d.route)[0]; G = g.max() + 1
    s = np.column_stack([np.bincount(g, x*u) for x in X.T])
    return s.T@s, G


def fe(d, y, x):
    """Two-way fixed effects OLS, clustered by route."""
    W = within(d, [y] + x); Y, X = W[:, 0], W[:, 1:]; n, k = X.shape
    A = np.linalg.inv(X.T@X); b = A@X.T@Y; u = Y - X@b; B, G = meat(X, u, d)
    r = pack(b, A@B@A*G/(G - 1)*(n - 1)/(n - k - d.t.nunique()), G, n, d)
    r["r2"] = 1 - u@u/((d[y] - d[y].mean())**2).sum()
    return r


def ols(d, y, x):
    X = np.column_stack([d[x], np.ones(len(d))]).astype(float); Y = d[y].to_numpy()
    n, k = X.shape; A = np.linalg.inv(X.T@X); b = A@X.T@Y; u = Y - X@b; B, G = meat(X, u, d)
    r = pack(b, A@B@A*G/(G - 1)*(n - 1)/(n - k), G, n, d)
    r["r2"] = 1 - u@u/((Y - Y.mean())**2).sum()
    return r


def iv(d, y, x, z, w=()):
    """Just-identified 2SLS with two-way effects; w = included controls."""
    w = list(w); W = within(d, [y, x, z] + w)
    Y, X, Z = W[:, 0], np.delete(W, [0, 2], 1), W[:, 2:]; n, k = X.shape
    A = np.linalg.inv(Z.T@X); b = A@Z.T@Y; u = Y - X@b; B, G = meat(Z, u, d)
    r = pack(b, A@B@A.T*G/(G - 1)*(n - 1)/(n - k - d.t.nunique()), G, n, d)
    f = fe(d, x, [z] + w); r["F"] = (f["b"][0]/f["se"][0])**2
    return r


def poisson(d, y, x):
    """Poisson pseudo-ML with household and month effects (IRLS), clustered by route."""
    Y = d[y].to_numpy(float); a = pd.factorize(d.acct_id)[0]
    X = np.column_stack([d[x].to_numpy(float), pd.get_dummies(d.t).to_numpy(float)[:, 1:]])
    mu = (Y + Y.mean())/2; eta = np.log(mu); old = 0
    for _ in range(200):
        sw = np.bincount(a, mu); dev = lambda v: v - (np.bincount(a, mu*v)/sw)[a]
        Xt = np.column_stack([dev(c) for c in X.T]); z = eta + (Y - mu)/mu; zt = dev(z)
        H = np.linalg.inv((Xt*mu[:, None]).T@Xt); b = H@((Xt*mu[:, None]).T@zt)
        eta = z - (zt - Xt@b); mu = np.exp(eta)
        if np.abs(b - old).max() < 1e-11: break
        old = b
    B, G = meat(Xt, Y - mu, d); k = len(x)
    return pack(b[:k], (H@B@H*G/(G - 1))[:k, :k], G, len(d), d)


def wild(d, y, x):
    """Wild cluster bootstrap-t p-value: null imposed, Rademacher weights by route."""
    W = within(d, [y, x]); Y, X = W[:, 0], W[:, 1]
    g = pd.factorize(d.route)[0]; G = g.max() + 1; rng = np.random.default_rng(SEED)
    def t(Y):
        b = X@Y/(X@X); s = np.bincount(g, X*(Y - X*b)); return b*(X@X)/np.sqrt(s@s)
    mon = pd.get_dummies(d.t).to_numpy(float)[:, 1:]; a = pd.factorize(d.acct_id)[0]
    mon = mon - np.column_stack([np.bincount(a, m)/np.bincount(a) for m in mon.T])[a]
    P = np.linalg.pinv(mon); t0 = t(Y); ts = np.empty(BOOT_REPS)
    for r in range(BOOT_REPS):                # household effects are nested in routes
        Ys = Y*rng.choice([-1., 1.], G)[g]; ts[r] = t(Ys - mon@(P@Ys))
    return float((np.abs(ts) >= abs(t0)).mean())


def wald(r, L):
    L = np.atleast_2d(np.array(L, float)); m = L@r["b"]; V = L@r["V"]@L.T
    F = m@np.linalg.solve(V, m)/len(L); return F, stats.f.sf(F, len(L), r["G"] - 1)


def lin(r, c):
    c = np.array(c, float); e = c@r["b"]; s = np.sqrt(c@r["V"]@c)
    return e, s, 2*stats.t.sf(abs(e/s), r["G"] - 1)


def show(name, r, labels):
    RES[name] = {k: (v.tolist() if isinstance(v, np.ndarray) else float(v))
                 for k, v in r.items() if k != "V"}
    print(f"\n{name}   N={r['n']:,}  households={r['hh']}  routes={r['G']}"
          + (f"  R2={r['r2']:.3f}" if "r2" in r else "") + (f"  F={r['F']:.1f}" if "F" in r else ""))
    for i, l in enumerate(labels):
        print(f"   {l:26s}{r['b'][i]:9.4f} ({r['se'][i]:.4f})  p={r['p'][i]:.3f}"
              f"  [{r['lo'][i]:.3f}, {r['hi'][i]:.3f}]")


def note(name, *v):
    RES[name] = [float(x) for x in v]; print(f"   {name}: " + ", ".join(f"{x:.4f}" for x in v))


# ---- Table 3 -----------------------------------------------------------------
show("T3 col 1", ols(est, "lnuse", ["did", "mesa", "post"]), ["Mesa x Post", "Mesa", "Post"])
main = fe(est, "lnuse", ["did"]); show("T3 col 2", main, ["Mesa x Post"])
note("wild cluster bootstrap p", wild(est, "lnuse", "did"))
r = fe(est, "lnuse", ["did", "did_summer", "mesa_summer"])
show("T3 col 3", r, ["Mesa x Post", "Mesa x Post x Summer", "Mesa x Summer"])
note("summer total (est, se, p)", *lin(r, [1, 1, 0]))

# ---- gallons (Section 5.1) ---------------------------------------------------
m = est[(est.mesa == 1) & (est.post == 0)].use_kgal.mean()
note("Mesa pre mean, estimation sample", m)
note("main effect x mean, gallons (est, se, lo, hi)",
     *[1000*m*main[k][0] for k in ("b", "se", "lo", "hi")])
note("Mesa pre mean incl. zeros", actual[(actual.mesa == 1) & (actual.post == 0)].use_kgal.mean())

# ---- Figure 2 and event-study tests ------------------------------------------
ev = fe(est, "lnuse", EV)
PER = ["Jun-Aug 22", "Sep-Nov 22", "Dec-Feb 23", "Mar-May 23",
       "Jun-Aug 23", "Sep-Nov 23", "Dec-Feb 24", "Mar-May 24"]
show("Event study", ev, [p for i, p in enumerate(PER) if i != 3])
I = np.eye(7)
note("pre joint F, p", *wald(ev, I[:3])); note("post joint F, p", *wald(ev, I[3:]))
note("post equal F, p", *wald(ev, [I[3]-I[4], I[4]-I[5], I[5]-I[6]]))
note("mean of last three post (est, se, p)", *lin(ev, (I[4]+I[5]+I[6])/3))
note("first post minus mean of last three", *lin(ev, I[3]-(I[4]+I[5]+I[6])/3))

import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif"],
                     "font.size": 12})
x = np.array([0, 1, 2, 4, 5, 6, 7]); f, ax = plt.subplots(figsize=(6.2, 3.3), dpi=300)
ax.axhline(0, color="0.5", lw=.8); ax.axvline(3.5, color="k", ls=":", lw=1.1)
ax.errorbar(x, ev["b"], yerr=ev["hi"] - ev["b"], fmt="o", color="k", ms=5, capsize=3.5, lw=1.3)
ax.plot(3, 0, "o", mfc="white", mec="k", ms=5.5, zorder=5)
ax.set_xticks(range(8), [p.split(" ")[0].replace("-", "–") + "\n" + y for p, y in
              zip(PER, ["2022", "2022", "2022–23", "2023", "2023", "2023", "2023–24", "2024"])], fontsize=10.5)
ax.set_ylabel("Effect on log use"); ax.set_ylim(-.18, .12); ax.set_xlim(-.5, 7.5)
ax.set_yticks([-.15, -.10, -.05, 0, .05, .10], ["−0.15", "−0.10", "−0.05", "0", "0.05", "0.10"])
ax.text(3.58, .104, "Surcharge begins", fontsize=10.5, va="center")
ax.text(3, .012, "reference", fontsize=9.5, ha="center")
ax.spines[["top", "right"]].set_visible(False); f.tight_layout(); f.savefig(f"{OUT}/fig2.png"); plt.close(f)

# ---- Table 4: thirds of prior use --------------------------------------------
one = est.drop_duplicates("acct_id"); cuts = np.quantile(one.preuse, [1/3, 2/3])
note("cut points (kgal)", *cuts); est["third"] = np.digitize(est.preuse, cuts)
for k, l in enumerate(("lowest", "middle", "highest")):
    d = est[est.third == k]; o = d.drop_duplicates("acct_id"); mm = d[d.mesa == 1]
    show(f"T4 {l}", fe(d, "lnuse", ["did"]), ["Mesa x Post"])
    hh = mm.drop_duplicates("acct_id")
    note(f"T4 {l}: Mesa households, all households, mean prior use, change in log simulated price",
         o.mesa.sum(), len(o), o.preuse.mean(),
         np.log(charge(hh.preuse, np.ones(len(hh)))/charge(hh.preuse, np.zeros(len(hh)))).mean())
for k in range(3):                            # pooled, to test across thirds
    est[f"did{k}"] = est.did*(est.third == k)
TM = []
for k in (1, 2):
    for t in range(1, 24):
        est[f"tm{k}_{t}"] = ((est.third == k) & (est.t == t)).astype(float); TM.append(f"tm{k}_{t}")
r = fe(est, "lnuse", ["did0", "did1", "did2"] + TM); e = np.eye(len(r["b"]))
note("equal across thirds F, p", *wald(r, [e[0]-e[1], e[1]-e[2]]))
note("highest minus lowest", *lin(r, e[2]-e[0]))

# ---- Table 5: elasticity with respect to average price -----------------------
show("T5 col 1 first stage", fe(est, "lnap", ["lnsp"]), ["log simulated price"])
show("T5 col 2 2SLS", iv(est, "lnuse", "lnap", "lnsp"), ["log average price"])
show("T5 col 3 2SLS + Mesa x Post", iv(est, "lnuse", "lnap", "lnsp", ["did"]), ["log average price", "Mesa x Post"])
show("T5 col 4 2SLS + third x month", iv(est, "lnuse", "lnap", "lnsp", TM), ["log average price"])
show("Effect of surcharge on log average price", fe(est, "lnap", ["did"]), ["Mesa x Post"])

note("routes with households in each third", *est.groupby("third").route.nunique())

# ---- closed accounts and Table 6 ---------------------------------------------
acc = raw.groupby("acct_id").agg(mesa=("mesa", "first"), route=("route", "first"), last=("t", "max"))
acc["closed"] = (acc["last"] < 23).astype(int)
for s, l in ((1, "Mesa"), (0, "Valley")):
    a = acc[acc.mesa == s]; o = a[a["last"] >= 12]
    note(f"closed {l}: n, share, before June 2023, open in June 2023, closed after, share",
         a.closed.sum(), a.closed.mean(), (a["last"] < 12).sum(), len(o), o.closed.sum(), o.closed.mean())
show("closed on Mesa", ols(acc.reset_index(), "closed", ["mesa"]), ["Mesa"])
full = est[est.nbills == 24]
show("T6 col 1 open all 24 months", fe(full, "lnuse", ["did"]), ["Mesa x Post"])
show("   same accounts, 2SLS", iv(full, "lnuse", "lnap", "lnsp"), ["log average price"])
show("T6 col 2 Poisson, zeros kept", poisson(actual, "use_kgal", ["did"]), ["Mesa x Post"])
show("T6 col 3 levels (kgal), zeros kept", fe(actual, "use_kgal", ["did"]), ["Mesa x Post"])
show("   Poisson on estimation sample (no zeros)", poisson(est, "use_kgal", ["did"]), ["Mesa x Post"])
actual["zero"] = (actual.use_kgal == 0).astype(float)
show("   P(zero month)", fe(actual, "zero", ["did"]), ["Mesa x Post"])
json.dump(RES, open(f"{OUT}/results_v2.json", "w"), indent=1)
```

## SAER-25-0218\_manuscript\_R1.docx

[Open the file](output/SAER-25-0218_manuscript_R1.docx) · Word document, 213 KB

Karen Ramos and Aaron Banks

Chamizal Graduate School of Public Policy, El Paso, Texas

Manuscript SAER-25-0218. Submitted to the *Southwest Applied Economics Review*, November 18, 2025. Revised May 2026.

Corresponding author: Karen Ramos, kramos@chamizalgrad.edu. We thank Carmen Ross of Hueco Mesa Water Supply Corporation for the billing records, Samantha Rose for research assistance, and participants in the Chamizal faculty workshop for comments. The views here are ours and not those of the utility.

#### Abstract

We study how households respond to a drought surcharge on the upper blocks of an increasing-block water tariff. A water supply corporation in far West Texas raised its second- and third-block prices by 50 and 70 percent in June 2023 in one of its two systems, while rates in the other stayed frozen under an acquisition agreement. Using 24 months of billing records for 666 households and a difference-in-differences design, we find that the surcharge, together with the notice that announced it, reduced household water use by 5.2 percent (s.e. 2.1), or about 410 gallons a month at mean use. Households with high prior use cut back most; those with low prior use showed little response. The elasticity with respect to average price is −0.55 (s.e. 0.13), close to the mean of earlier estimates. The reduction is clear only in the first three months; later estimates are imprecise.

*JEL codes:* Q25, L95, D12

*Keywords:* residential water demand, increasing block rates, drought pricing, price elasticity

#### 1. Introduction

Utilities in arid regions face a recurring problem. Supplies fall short in dry years, and demand has to come down quickly. Many utilities restrict outdoor watering. A growing number also raise prices, often through a temporary or permanent surcharge on the higher blocks of an increasing-block tariff, which leaves the price of basic indoor use unchanged. Whether such surcharges work depends on how households respond to them.

A large literature estimates the price elasticity of residential water demand. The meta-analyses of Espey, Espey and Shaw (1997) and Dalhuisen et al. (2003) report mean elasticities of −0.51 and −0.41. Much of that evidence comes from settings where price and quantity are determined together, because under block pricing the household picks its own price when it picks its quantity. Recent work has used changes in rate structures to get around this problem. Nataraj and Hanemann (2011) study the introduction of a third price block in Santa Cruz, California, and find that a near-doubling of the marginal price reduced use by about 12 percent among high-use households. Wichman (2014) studies the move to increasing block rates in North Carolina. Olmstead, Hanemann and Stavins (2007) model the choice of block and quantity jointly. Ito (2014) shows that electricity customers on a nonlinear schedule respond to average rather than marginal price. That matters for how to measure an elasticity when only some blocks change.

This paper adds evidence from a natural experiment. Hueco Mesa Water Supply Corporation (HMWSC) serves two systems outside El Paso. In June 2023 its board adopted a drought surcharge on the second and third blocks of its residential tariff. The surcharge took effect at once in the Mesa system. It could not be applied in the Valley system, which HMWSC bought in 2021 under an agreement that froze Valley rates until June 2024. For twelve months, then, two neighboring groups of households with the same supplier, the same climate and the same starting tariff faced different prices.

We have four findings. First, the surcharge reduced household water use by 5.2 percent on average over its first year, or about 410 gallons per household per month at mean use. Second, the reduction was largest among households that used the most water before the surcharge, whose price rose most. Third, the elasticity of use with respect to average price is −0.55, close to the mean estimates in the two meta-analyses. Fourth, the reduction is clear only in the first three months. Later estimates are smaller and imprecise, so we cannot say whether the effect lasts. Mesa households were also sent a notice about the new rates, so these are effects of the price and the notice together.

Section 2 describes the setting and the tariff. Section 3 describes the data. Section 4 sets out the empirical strategy. Section 5 reports the results, and Section 6 concludes.

#### 2. Setting

HMWSC is a member-owned water supply corporation. Its Mesa system was built by the corporation. Its Valley system was a separate utility until HMWSC acquired it in 2021. Both systems draw on the same wellfield and are billed monthly from meters read on fixed routes. Until June 2023 both charged the same three-block residential tariff. A fixed base charge depends on meter size. Volumetric charges are \$2.60 per thousand gallons (kgal) for the first 5 kgal in a month, \$3.90 for the next 7 kgal, and \$5.80 for use above 12 kgal.

Table 1 shows the change. From the June 2023 bill, the second-block price in the Mesa system rose to \$5.85 and the third-block price to \$9.86. The first-block price and the base charge did not change. Valley rates did not change at all until June 2024, the month after our sample ends.

Table 1. Residential volumetric rates before and after the surcharge (\$ per kgal)

| Monthly use                | Valley, all months; Mesa, before June 2023 | Mesa, from June 2023 | Change |
|----------------------------|--------------------------------------------|----------------------|--------|
| First 5 kgal               | 2.60                                       | 2.60                 | 0%     |
| Next 7 kgal (over 5 to 12) | 3.90                                       | 5.85                 | 50%    |
| Over 12 kgal               | 5.80                                       | 9.86                 | 70%    |

Source: HMWSC residential rate schedules. A fixed base charge, which did not change, is billed in addition.

Mesa households were told about the change. A one-page insert titled “Your new water rates” went out with the May 2023 bill to every Mesa account, whatever its use. It listed the new block prices and said that they were due to the drought. Valley accounts received nothing. Meters are read in the last week of the month, so the insert arrived after almost all of the water on the May bill had been used. Our estimates are therefore for the price increase and the notice together.

HMWSC reports no difference between the systems in watering rules or conservation programs. The same two-day-a-week outdoor watering schedule applied in both from April 2022 through May 2024. Neither had a rebate, leak or meter replacement program during our 24 months. Billing software, bill layout and the meter-reading crew were the same.

#### 3. Data

HMWSC gave us monthly billing records for a random sample of single-family accounts that were active in June 2022, 360 in the Mesa system and 306 in the Valley system. The records run from June 2022 to May 2024, so we have twelve months before the surcharge and twelve months after it. Each record gives metered use to the nearest 100 gallons, the volumetric charge, the meter-reading route, and whether the meter was read or the reading was estimated. The utility matched the accounts to county appraisal records for lot size and year of construction.

The raw file has 15,379 account-months. We drop 291 estimated readings and then 171 months with zero use, for which the log of use is not defined. The estimation sample has 14,917 observations on 666 households. Some accounts closed before May 2024 and appear only until they closed.

In all, 59 accounts closed before May 2024: 35 of 360 in the Mesa system (9.7 percent) and 24 of 306 in the Valley system (7.8 percent). The difference is 1.9 percentage points (s.e. 2.4, clustered by meter-reading route; p = 0.44). Counting only closures after the surcharge began, the figures are 19 of the 344 Mesa accounts still open (5.5 percent) and 13 of the 295 Valley accounts (4.4 percent). HMWSC does not record why an account closed. The other 607 accounts were open for all 24 months, and Section 5.6 reports the main estimate for them alone.

Table 2 describes the two systems in the twelve months before the surcharge. Households in the Mesa system used 7.86 kgal a month on average and those in the Valley system 8.40. Lots are of similar size. Mesa houses are about four years newer. In both systems roughly one bill in six reaches the third block.

Table 2. Descriptive statistics, June 2022 to May 2023

|                                  | Mesa    | Valley  |
|----------------------------------|---------|---------|
| Water use (kgal per month)       | 7.86    | 8.40    |
|                                  | (4.95)  | (5.38)  |
| Share of bills over 5 kgal       | 0.677   | 0.730   |
| Share of bills over 12 kgal      | 0.157   | 0.173   |
| Volumetric charge (\$ per month) | 26.19   | 28.55   |
|                                  | (23.08) | (25.97) |
| Lot size (sq. ft.)               | 7,973   | 8,145   |
|                                  | (2,729) | (2,889) |
| Year built                       | 1991    | 1987    |
|                                  | \(12\)  | \(12\)  |
| Households                       | 360     | 306     |
| Meter-reading routes             | 26      | 22      |
| Household-months                 | 4,150   | 3,534   |

Notes: Means, with standard deviations in parentheses. Estimation sample. Lot size and year built are averaged over households, other rows over household-months.

#### 4. Empirical Strategy

We compare the change in water use in the Mesa system with the change in the Valley system. The estimating equation is

ln(*use_(it)*) = β(Mesa*_(i)* × Post*_(t)*) + *α_(i)* + *γ_(t)* + *ε_(it)* (1)

where *i* indexes households and *t* indexes months. Mesa equals one for households in the Mesa system, and Post equals one from June 2023 on. The household effects absorb fixed differences such as lot size and family size. The month effects absorb weather and season, which the two systems share. The coefficient β is the average effect of the surcharge on log water use. Following Bertrand, Duflo and Mullainathan (2004), we cluster standard errors by meter-reading route in every regression. This allows for correlation within a household over time and among neighbors. There are 48 routes, 26 in the Mesa system and 22 in the Valley system. For the main estimate we also report a p-value from a wild cluster bootstrap (Cameron, Gelbach and Miller 2008).

Clustering by route has a limit. There are only two systems, and it does not deal with a shock common to a whole system. If something other than the surcharge changed water use throughout the Mesa system after May 2023, we would attribute it to the surcharge, and our standard errors do not allow for that risk. Nothing in these data can remove it.

The design rests on the assumption that water use in the two systems would have moved in parallel without the surcharge. Figure 1 plots mean monthly use. The two lines follow the same seasonal pattern before June 2023, but a plot of two means is not a test. The event study in equation (3) provides one.

(picture: Line chart of mean monthly water use in the Mesa and Valley systems, June 2022 to May 2024)

Figure 1. Mean household water use by system, June 2022 to May 2024

To see whether the response differs by season, we also interact the treatment with an indicator for June through September:

ln(*use_(it)*) = *β₁*(Mesa*_(i)* × Post*_(t)*) + *β₂*(Mesa*_(i)* × Post*_(t)* × Summer*_(t)*) + δ(Mesa*_(i)* × Summer*_(t)*) + *α_(i)* + *γ_(t)* + *ε_(it)* (2)

To test for different trends before the surcharge, and to see whether the effect lasts, we estimate an event study:

ln(*use_(it)*) = Σ_(*k*≠4) *θ_(k)*(Mesa*_(i)* × *Q_(kt)*) + *α_(i)* + *γ_(t)* + *ε_(it)* (3)

where *Q_(kt)* equals one if month *t* falls in the *k*th three-month period of the sample. The periods run from June to August 2022 (*k* = 1) to March to May 2024 (*k* = 8). The last period before the surcharge, March to May 2023 (*k* = 4), is the reference.

The surcharge left the first-block price unchanged, so light users faced almost no increase and heavy users a large one. We divide the 666 households into thirds by mean use over the twelve pre-surcharge months, with one set of cut points for both systems (6.08 and 8.89 kgal), and estimate equation (1) for each third.

We estimate the price elasticity with respect to average price. Only about one bill in six reaches the third block, so the change in the third-block price is not the change that most households faced, and Ito (2014) finds that customers respond to average price. The equation is

ln(*use_(it)*) = *η* ln(*AP_(it)*) + *α_(i)* + *γ_(t)* + *ε_(it)* (4)

where *AP_(it)* is the volumetric charge divided by use, without the base charge. Average price depends on use, so we instrument it. The instrument is the log of the simulated price: the average price that the tariff in force for household *i* in month *t* would give at the household’s own mean use over the twelve pre-surcharge months. It changes only when the tariff changes. We estimate *η* by two-stage least squares.

#### 5. Results

##### 5.1 Main estimates

Table 3 reports the estimates. Column 1 is a simple difference-in-differences regression without fixed effects. Column 2 adds household and month effects and is our preferred specification. The surcharge reduced water use by 5.2 percent. The standard error is 2.1 percentage points and the 95 percent confidence interval runs from 0.9 to 9.5 percent. The p-value is 0.018, or 0.017 from the wild cluster bootstrap. The estimate is almost identical to the estimate without fixed effects. We read coefficients as percentage changes. The exact conversion of −0.052 is 5.1 percent.

Table 3. Effect of the surcharge on log water use

|                      | \(1\)   | \(2\)   | \(3\)   |
|----------------------|---------|---------|---------|
| Mesa × Post          | −0.052  | −0.052  | −0.032  |
|                      | (0.024) | (0.021) | (0.022) |
| Mesa × Post × Summer |         |         | −0.059  |
|                      |         |         | (0.047) |
| Mesa × Summer        |         |         | 0.012   |
|                      |         |         | (0.031) |
| Mesa                 | −0.069  |         |         |
|                      | (0.045) |         |         |
| Post                 | 0.023   |         |         |
|                      | (0.018) |         |         |
| Household effects    | No      | Yes     | Yes     |
| Month effects        | No      | Yes     | Yes     |
| Observations         | 14,917  | 14,917  | 14,917  |
| Households           | 666     | 666     | 666     |
| Route clusters       | 48      | 48      | 48      |
| Bootstrap p-value    |         | 0.017   |         |
| R²                   | 0.007   | 0.808   | 0.808   |

Notes: The dependent variable is the log of monthly water use in kgal. Standard errors in parentheses, clustered by meter-reading route (48 clusters). The bootstrap p-value is from a wild cluster bootstrap for Mesa × Post, with the null imposed, Rademacher weights drawn by route and 9,999 replications. Summer is June through September.

At the Mesa pre-surcharge mean of 7.86 kgal, 5.2 percent is about 410 gallons per household per month (95 percent confidence interval 75 to 750). This applies the average percentage response to a household with mean use. Because heavier users cut back by a larger percentage (Section 5.4), the average saving in gallons is larger. A regression in levels that keeps the months with no use puts it at about 610 gallons per household per month (s.e. 230; Table 6, column 3). The second figure is the better guide to the total water a system saves.

##### 5.2 Pre-surcharge trends and timing

Figure 2 shows the event-study estimates. The three pre-surcharge coefficients are 0.017, 0.015 and 0.009, and we do not reject that all three are zero (F(3, 47) = 0.12, p = 0.95). This supports the parallel-trends assumption but does not prove it. The 95 percent intervals extend 5 to 7 percentage points on either side, so they do not rule out a difference as large as the effect itself.

In June to August 2023, the first three months of the surcharge, use fell by 8.4 percent (s.e. 3.5). The next three coefficients are −0.025, −0.022 and −0.035, each with a standard error of about 0.03, and none can be distinguished from zero. Their average is −0.028 (s.e. 0.026). The response may have faded after the first summer, or it may have held steady at a level too small to detect in three months of data. We do not reject that the four post-surcharge coefficients are equal (p = 0.22). The data show a reduction in the first three months. They do not show whether it lasts.

(picture: Event-study coefficients with 95 percent confidence intervals for eight three-month periods, June 2022 to May 2024; March to May 2023 is the reference. The first post-surcharge coefficient is −0.084; the others are close to zero.)

Figure 2. Event-study estimates of the effect on log water use

Notes: Coefficients on Mesa × three-month period from equation (3), with 95 percent confidence intervals. Standard errors clustered by meter-reading route (48 clusters). 14,917 observations on 666 households.

##### 5.3 Summer and the rest of the year

Column 3 of Table 3 lets the effect differ between the summer and the rest of the year. Outside the summer the coefficient is −0.032 (s.e. 0.022). In June through September the reduction is larger by 5.9 percentage points, but the standard error of that difference is 4.7 (p = 0.21), so we cannot conclude that households respond more in summer. There is a second problem. The sample has one summer with the surcharge, and it was also the surcharge’s first four months. A larger response in summer cannot be told apart from an early response that later faded.

##### 5.4 Response by prior use

Table 4 reports the estimates for each third of prior use. In the lowest third, where the new tariff raises the simulated price by only 0.03 log points on average, the estimate is a reduction of 1.6 percent (s.e. 2.3), which cannot be distinguished from zero. In the middle third the price change is 0.18 log points and the reduction is 5.2 percent (s.e. 2.3). In the highest third the price change is 0.31 log points and the reduction is 10.4 percent (s.e. 3.0), or 9.8 percent by exact conversion. The gap between the highest and lowest thirds is 8.8 percentage points (s.e. 3.4, p = 0.012), and we reject equal effects across the thirds (p = 0.023).

This is the pattern one would expect if the price drives the response. It also says something about the notice. Mesa households in the lowest third received the same insert as everyone else but faced almost no price increase, and their use changed little. The notice alone therefore does not seem to have done much. The evidence is not conclusive, since the 95 percent interval for this group runs from a 6.3 percent reduction to a 3.2 percent increase, and a notice may matter more to households whose bills are about to rise.

Table 4. Effect of the surcharge by household’s mean use before the surcharge

|                                     | Lowest third | Middle third | Highest third |
|-------------------------------------|--------------|--------------|---------------|
| Mesa × Post                         | −0.016       | −0.052       | −0.104        |
|                                     | (0.023)      | (0.023)      | (0.030)       |
| Mean prior use (kgal per month)     | 4.59         | 7.31         | 12.44         |
| Change in log simulated price, Mesa | 0.028        | 0.181        | 0.308         |
| Observations                        | 4,967        | 4,968        | 4,982         |
| Households                          | 222          | 222          | 222           |
| Mesa households                     | 135          | 114          | 111           |
| Route clusters                      | 48           | 48           | 48            |

Notes: The dependent variable is the log of monthly water use in kgal. Each column is a separate regression with household and month effects. Standard errors in parentheses, clustered by meter-reading route (48 clusters). Households are ranked by mean use from June 2022 to May 2023, both systems together; the cut points are 6.08 and 8.89 kgal. The change in log simulated price is the mean over Mesa households at their own prior use.

##### 5.5 Price elasticity

Table 5 reports the elasticity with respect to average price. The first stage is strong: the coefficient on the log simulated price is 0.685 (s.e. 0.036), with an F statistic of 358. The two-stage least squares estimate in column 2 is −0.55 (s.e. 0.13), with a 95 percent confidence interval from −0.82 to −0.29. This is close to the mean estimates in the meta-analyses, −0.41 and −0.51, and the interval contains both. The surcharge raised the average price that Mesa households paid by 0.12 log points, much less than the rise in the upper-block prices, because the first 5 kgal of every bill still cost the same. Set against that change, the response is not small.

The instrument is valid only if the surcharge affected use through price. The notice is the main concern. Column 3 adds Mesa × Post, which absorbs any effect of the notice that was common to all Mesa households. The elasticity becomes −0.69 (s.e. 0.14), and the coefficient on Mesa × Post is small and positive, 0.033 (s.e. 0.028), so there is no sign of a separate notice effect. An effect that grew with use would still be counted as a price response. Column 4 replaces the common month effects with month effects for each third of prior use, in case heavy and light users were on different paths for other reasons. The elasticity is then −0.47 (s.e. 0.15).

Table 5. Elasticity of water use with respect to average price

|                         | \(1\)       | \(2\)   | \(3\)   | \(4\)    |
|-------------------------|-------------|---------|---------|----------|
|                         | First stage | 2SLS    | 2SLS    | 2SLS     |
| Log simulated price     | 0.685       |         |         |          |
|                         | (0.036)     |         |         |          |
| Log average price       |             | −0.552  | −0.685  | −0.467   |
|                         |             | (0.131) | (0.137) | (0.153)  |
| Mesa × Post             |             |         | 0.033   |          |
|                         |             |         | (0.028) |          |
| Household effects       | Yes         | Yes     | Yes     | Yes      |
| Month effects           | Yes         | Yes     | Yes     | By third |
| First-stage F statistic |             | 358     | 324     | 312      |
| Observations            | 14,917      | 14,917  | 14,917  | 14,917   |
| Households              | 666         | 666     | 666     | 666      |
| Route clusters          | 48          | 48      | 48      | 48       |

Notes: The dependent variable is the log of average price in column 1 and the log of monthly water use in columns 2 to 4. Average price is the volumetric charge divided by use, without the base charge. The instrument is the log simulated price. Standard errors in parentheses, clustered by meter-reading route (48 clusters). “By third” means separate month effects for each third of prior use.

##### 5.6 Closed accounts and months with no use

Table 6 reports three checks. Column 1 keeps only the 607 accounts that were open for all 24 months. The estimate is −0.049 (s.e. 0.021), close to −0.052 in the full sample. The average-price elasticity for these accounts is −0.54 (s.e. 0.13). Closed accounts do not drive the results.

Columns 2 and 3 keep the 171 months with no use that the log drops. HMWSC describes these as vacant houses with the service left on, so they are real zeros. The Poisson estimate is −0.078 (s.e. 0.028). The estimate in levels is −0.61 kgal (s.e. 0.23), or 7.9 percent of the Mesa pre-surcharge mean of 7.80 kgal with the zeros included. Both are larger than the estimate in logs because they give more weight to households that use more water, and those households responded more. The zeros are not the reason: without them the Poisson estimate is −0.086 (s.e. 0.027).

Table 6. Closed accounts and months with no use

|                    | \(1\)              | \(2\)        | \(3\)            |
|--------------------|--------------------|--------------|------------------|
|                    | Open all 24 months | Zeros kept   | Zeros kept       |
|                    | Log use, OLS       | Use, Poisson | Use in kgal, OLS |
| Mesa × Post        | −0.049             | −0.078       | −0.613           |
|                    | (0.021)            | (0.028)      | (0.231)          |
| Observations       | 14,124             | 15,088       | 15,088           |
| Months with no use | 0                  | 171          | 171              |
| Households         | 607                | 666          | 666              |
| Route clusters     | 48                 | 48           | 48               |

Notes: All columns include household and month effects and exclude estimated readings. Standard errors in parentheses, clustered by meter-reading route (48 clusters).

#### 6. Conclusion

A surcharge that raised second- and third-block water prices by 50 and 70 percent, together with the notice that announced it, reduced household use by 5.2 percent in its first year, or about 410 gallons per household per month at mean use. Households with high prior use, whose price rose most, responded most. The elasticity with respect to average price is −0.55, in line with earlier estimates.

These results have limits. The reduction is clear in the first three months. Later estimates are smaller and imprecise, so we cannot say whether the effect lasts, or whether it is larger in summer. The comparison is between two systems of one small supplier, so we cannot rule out a shock that hit only one of them, and the results may not carry over to other utilities. We observe a single rate change with a single notice. Our data do not say what a larger increase would do, or what the same increase would have done without the notice. What they do show is that households in this system, heavy users in particular, used less water in the year after the upper blocks became more expensive.

#### Data Availability

The billing records come from HMWSC under data use agreement DUA-2025-03. The agreement allows the de-identified billing file and our code to be posted in a public archive once the paper is accepted, and we will deposit both at that point. Addresses and actual account numbers stay with HMWSC and cannot be shared.

#### References

Bertrand, M., E. Duflo, and S. Mullainathan. 2004. How much should we trust differences-in-differences estimates? *Quarterly Journal of Economics* 119(1): 249–275.

Cameron, A. C., J. B. Gelbach, and D. L. Miller. 2008. Bootstrap-based improvements for inference with clustered errors. *Review of Economics and Statistics* 90(3): 414–427.

Dalhuisen, J. M., R. J. G. M. Florax, H. L. F. de Groot, and P. Nijkamp. 2003. Price and income elasticities of residential water demand: A meta-analysis. *Land Economics* 79(2): 292–308.

Espey, M., J. Espey, and W. D. Shaw. 1997. Price elasticity of residential demand for water: A meta-analysis. *Water Resources Research* 33(6): 1369–1374.

Ito, K. 2014. Do consumers respond to marginal or average price? Evidence from nonlinear electricity pricing. *American Economic Review* 104(2): 537–563.

Nataraj, S., and W. M. Hanemann. 2011. Does marginal price matter? A regression discontinuity approach to estimating water demand. *Journal of Environmental Economics and Management* 61(2): 198–212.

Olmstead, S. M., W. M. Hanemann, and R. N. Stavins. 2007. Water demand under alternative price structures. *Journal of Environmental Economics and Management* 54(2): 181–198.

Wichman, C. J. 2014. Perceived price in residential water demand: Evidence from a natural experiment. *Journal of Economic Behavior & Organization* 107: 308–323.

## SAER-25-0218\_response\_to\_reviewers.docx

[Open the file](output/SAER-25-0218_response_to_reviewers.docx) · Word document, 44 KB

SAER-25-0218, “Drought Surcharges and Household Water Use: Evidence from a Staggered Rate Change in Far West Texas”  
Karen Ramos and Aaron Banks  
May 2026

Dear Dr. Reid,

Thank you for the chance to revise the paper, and please thank both reviewers. Their comments changed what the paper concludes. The main effect holds: the surcharge reduced use by 5.2 percent, with a standard error of 2.1 points instead of 0.9. Three of our earlier claims did not hold, and we have removed them:

- **The elasticity of −0.10 is gone.** The elasticity with respect to average price is −0.55 (s.e. 0.13). We no longer describe household demand as unresponsive.

- **We no longer claim a larger response in summer.** With clustered standard errors the summer difference is not distinguishable from zero (p = 0.21).

- **The closing policy claims are gone,** including those about all Texas utilities and about tripling or quadrupling prices.

We did everything the reviewers asked except comment 1.4, a structural model, where we give our reasons. Each comment is quoted in full below with our answer under it. New and rewritten text in the manuscript is in blue. Section, table and figure numbers refer to the revised manuscript.

#### Editor

> *Two reviewers have now read your paper, and I have read it too. We all like the setting. A rate freeze written into a purchase agreement is a believable source of variation, and the billing data are clean. Both reviewers think the paper could be published, and so do I, but the inference and the elasticity need work before I can say yes.*
>
> *The three points I care about most are Reviewer 1's first and third comments and Reviewer 2's first. The abstract, introduction and conclusion will need to follow the revised estimates. I will probably send the revision to Reviewer 1 only.*

**Response.** On inference, see 1.1 and 1.2. On the elasticity, see 1.3. On who responds, see 2.1. The abstract, introduction (Section 1) and conclusion (Section 6) are rewritten to follow the new estimates. The manuscript is about 3,800 words without tables, and the abstract is under 150. Significance stars are removed, and a data availability statement comes before the references.

#### Reviewer 1

> *The paper uses a staggered rate change at a Texas water utility to estimate how households respond to higher upper-block prices. The question matters and the design is sensible. My comments are mostly about how the estimates are computed and read.*

**Response.** Thank you. The comments on computation and reading led to most of the changes in the paper.

##### Comment 1.1

> *1.1 Standard errors. The treatment varies by system and month, and water use is correlated within a household over time and among neighbors. Robust standard errors treat the 14,917 observations as independent and will be too small (Bertrand, Duflo and Mullainathan 2004, Quarterly Journal of Economics 119(1): 249–275). Please cluster by meter-reading route in every column of Table 3 and in everything you add. With 48 routes I would also like to see a wild cluster bootstrap p-value for the main estimate (Cameron, Gelbach and Miller 2008, Review of Economics and Statistics 90(3): 414–427). I know that there are only two systems, and that clustering by route does not deal with a shock common to a whole system. Nothing can be done about that with these data, but the paper should say it.*

**Response.** Done. Every regression in the paper now clusters by meter-reading route (48 clusters). The main estimate is −0.052 with a standard error of 0.021 (p = 0.018; 95 percent interval −0.095 to −0.009). The wild cluster bootstrap p-value is 0.017, with the null imposed, Rademacher weights and 9,999 replications. The standard errors in Table 3 change as follows.

| Table 3                        | Estimate | Robust s.e. (original) | Clustered s.e. (revised) |
|--------------------------------|----------|------------------------|--------------------------|
| Column 1, Mesa × Post          | −0.052   | 0.019                  | 0.024                    |
| Column 1, Mesa                 | −0.069   | 0.013                  | 0.045                    |
| Column 1, Post                 | 0.023    | 0.014                  | 0.018                    |
| Column 2, Mesa × Post          | −0.052   | 0.009                  | 0.021                    |
| Column 3, Mesa × Post          | −0.032   | 0.010                  | 0.022                    |
| Column 3, Mesa × Post × Summer | −0.059   | 0.018                  | 0.047                    |
| Column 3, Mesa × Summer        | 0.012    | 0.013                  | 0.031                    |

The summer result does not survive. The additional summer effect has a p-value of 0.21. It also rests on one post-surcharge summer, which was the surcharge’s first four months, so season and timing cannot be separated. We have withdrawn the claim from the abstract, the introduction, Section 5.3 and the conclusion. Column 3 stays in Table 3 so that readers can see the estimate.

Section 4 now says that there are only two systems, that clustering by route does not deal with a shock common to a whole system, and that nothing in these data can remove that risk. Section 6 repeats the point. Both papers you mention are cited in Section 4.

##### Comment 1.2

> *1.2 Pre-trends. A plot of two means does not "confirm" parallel trends. Please estimate an event study with household and month effects, interacting Mesa with three-month periods (June to August 2022, and so on), and leave out March to May 2023 as the reference period. Show the coefficients and 95 percent intervals in a figure and report a joint test of the three pre-surcharge coefficients. Please also tell the reader what the post-surcharge coefficients say about whether the effect lasts.*

**Response.** Done. We have removed the claim that Figure 1 confirms parallel trends. Section 4 adds the event study as equation (3), and Section 5.2 and Figure 2 report it. The coefficients, with March to May 2023 as the reference, are:

| Period                         | Estimate      | s.e.  | 95 percent interval |
|--------------------------------|---------------|-------|---------------------|
| June to August 2022            | 0.017         | 0.034 | −0.052 to 0.085     |
| September to November 2022     | 0.015         | 0.027 | −0.038 to 0.068     |
| December 2022 to February 2023 | 0.009         | 0.024 | −0.039 to 0.056     |
| March to May 2023              | 0 (reference) |       |                     |
| June to August 2023            | −0.084        | 0.035 | −0.154 to −0.014    |
| September to November 2023     | −0.025        | 0.030 | −0.085 to 0.035     |
| December 2023 to February 2024 | −0.022        | 0.027 | −0.076 to 0.032     |
| March to May 2024              | −0.035        | 0.032 | −0.100 to 0.029     |

The joint test of the three pre-surcharge coefficients gives F(3, 47) = 0.12, p = 0.95. We say that this supports the assumption but does not prove it, because the intervals are wide enough to include a difference as large as the effect.

On whether the effect lasts: the reduction is clear in the first three months, at 8.4 percent. The three later coefficients average −0.028 (s.e. 0.026), and none can be distinguished from zero. We also cannot reject that all four post-surcharge coefficients are equal (p = 0.22). The response may have faded, or it may have continued at a level these data cannot detect. The paper now says that we cannot tell whether it lasts, in Sections 1, 5.2 and 6. The abstract says that the reduction is clear only in the first three months.

##### Comment 1.3

> *1.3 The elasticity. I do not believe the elasticity of −0.10. It divides an average response over all households by the change in the third-block price, yet by your own Table 2 only about one bill in six reaches the third block. There is good evidence that households respond to average rather than marginal price when the schedule is complicated (Ito 2014, American Economic Review 104(2): 537–563). Please regress log use on the log of average price, where average price is the volumetric charge divided by use, without the fixed charge. Average price depends on use, so it needs an instrument. The usual one is the simulated price: the log average price that the tariff in force for that household in that month would give at the household's own mean use over the twelve pre-surcharge months. It then changes only when the tariff changes. Report the first stage.*

**Response.** We agree, and the −0.10 figure is removed throughout. We followed your specification. Equation (4) in Section 4 describes it, and Section 5.5 and the new Table 5 report it.

- **First stage** (Table 5, column 1): the coefficient on the log simulated price is 0.685 (s.e. 0.036), and the F statistic is 358.

- **Elasticity** (column 2): −0.55 (s.e. 0.13), with a 95 percent interval from −0.82 to −0.29.

This reverses our earlier reading. The estimate is close to the mean elasticities in the two meta-analyses we cite (−0.41 and −0.51), and the abstract, introduction and conclusion now say so. The surcharge raised the average price Mesa households paid by only 0.12 log points, so dividing by the third-block price change greatly understated the response.

We added two checks. Column 3 adds Mesa × Post, to absorb any effect of the rate notice common to all Mesa households (see 2.4); the elasticity is −0.69 (s.e. 0.14). Column 4 allows separate month effects for each third of prior use; it is −0.47 (s.e. 0.15). Ito (2014) is cited in Sections 1 and 4.

##### Comment 1.4

> *1.4 A structural model. The authors might consider a discrete-continuous choice model in the manner of Hewitt and Hanemann (1995, Land Economics 71(2): 173–192) or Olmstead, Hanemann and Stavins (2007), which would let them separate the choice of block from the choice of quantity.*

**Response.** Thank you for the suggestion. We have thought about it and decided not to estimate a structural model in this paper. A discrete-continuous choice model has to separate price from income effects, because a block tariff changes both the price at the margin and the household’s effective income. We have no data on household income, and we observe only one rate change. The estimates would rest mainly on functional form, not on the variation in our data. It would also be a different paper from this one, which is a short evaluation of a single surcharge.

We have not changed the manuscript in response to this comment. The introduction still points readers to Olmstead, Hanemann and Stavins (2007) for this approach. The estimates by prior use (Table 4) and the average-price elasticity (Table 5) go some way toward showing how the response varies with a household’s place on the schedule.

##### Comment 1.5

> *1.5 Magnitudes. Please give the main effect in gallons per household per month as well as in percent, so that water managers can use it.*

**Response.** Done, in the abstract and in Sections 1, 5.1 and 6. At the Mesa pre-surcharge mean of 7.86 kgal, the 5.2 percent effect is about 410 gallons per household per month (95 percent interval 75 to 750).

Section 5.1 also gives a second figure for managers who need the total. Heavier users cut back by a larger percentage, so the average saving in gallons is more than 5.2 percent of mean use. Estimated directly in levels, with zero months kept, it is about 610 gallons per household per month (s.e. 230; Table 6, column 3).

#### Reviewer 2

> *This is a short and clear paper on a policy that many utilities in dry regions are considering. I have a few requests, and one concern about the ending.*

**Response.** Thank you. The concern about the ending is answered under 2.5.

##### Comment 2.1

> *2.1 Who responds? The tariff did not change for the first 5 kgal, so light users faced almost no price increase and heavy users a large one. The paper never looks at this. Please split the sample into thirds by households' mean use in the twelve pre-surcharge months (one set of cut points for both systems together) and report the estimate for each third. If the price is what matters, the lowest third should show little.*

**Response.** Done. Section 5.4 and the new Table 4 report the split. The cut points are 6.08 and 8.89 kgal for both systems together, with 222 households in each third.

|                                     | Lowest third | Middle third | Highest third |
|-------------------------------------|--------------|--------------|---------------|
| Effect on log use                   | −0.016       | −0.052       | −0.104        |
| Standard error                      | 0.023        | 0.023        | 0.030         |
| Change in log simulated price, Mesa | 0.028        | 0.181        | 0.308         |

The lowest third shows little, as you expected, and the response rises with the size of the price change. The highest and lowest thirds differ by 8.8 percentage points (s.e. 3.4, p = 0.012), and we reject equal effects across the three (p = 0.023). This is now one of the paper’s main findings and appears in the abstract, introduction and conclusion.

##### Comment 2.2

> *2.2 Closed accounts. Section 3 says that some accounts closed before May 2024. How many, and was it more common in the Mesa system? Please show that the main result holds for the accounts that were open for all 24 months.*

**Response.** Fifty-nine of the 666 accounts closed before May 2024: 35 of 360 in the Mesa system (9.7 percent) and 24 of 306 in the Valley system (7.8 percent). Closure was slightly more common in Mesa, but the difference of 1.9 percentage points has a standard error of 2.4 (p = 0.44). Counting only closures after the surcharge began, the figures are 19 of 344 (5.5 percent) and 13 of 295 (4.4 percent). These are in Section 3. The utility does not record why accounts close, and we say so.

For the 607 accounts open for all 24 months the main estimate is −0.049 (s.e. 0.021), against −0.052 in the full sample (Table 6, column 1). Their average-price elasticity is −0.54 (s.e. 0.13). See Section 5.6.

##### Comment 2.3

> *2.3 Zeros. Months with no use are dropped because of the log. Please show a specification that keeps them, either in levels or by Poisson regression.*

**Response.** Done both ways, in Section 5.6 and Table 6. Keeping the 171 months with no use, the Poisson estimate is −0.078 (s.e. 0.028) and the estimate in levels is −0.61 kgal per month (s.e. 0.23), which is 7.9 percent of the Mesa pre-surcharge mean. The utility confirms that these are vacant houses with the service left on, so they are real zeros.

Both estimates are larger than the 5.2 percent from the log regression. The reason is weighting, not the zeros. These regressions give more weight to households that use more water, and those households responded more (Table 4). Without the zero months the Poisson estimate is −0.086 (s.e. 0.027).

##### Comment 2.4

> *2.4 What else changed? Were Mesa households told about the surcharge, and did watering rules or conservation programs differ between the systems? If households received a notice, the estimate is for the price and the notice together.*

**Response.** Yes, Mesa households were told, and the paper should have said so. A one-page insert, “Your new water rates,” went out with the May 2023 bill to every Mesa account. It listed the new block prices and said they were due to the drought. Valley accounts received nothing. We agree that the estimate is for the price and the notice together, and the abstract, introduction, Section 2 and conclusion now say this.

Nothing else that we asked the utility about differed. The same two-day-a-week watering schedule applied in both systems from April 2022 through May 2024. Neither had a rebate, leak or meter replacement program in our 24 months, and billing software, bill layout and reading crew were the same. This is in Section 2.

Two results suggest that the notice alone did little. Mesa households in the lowest third of prior use got the same insert but faced almost no price increase, and their estimate is −0.016 (s.e. 0.023; Table 4). When Mesa × Post is added to the elasticity regression, its coefficient is 0.033 (s.e. 0.028; Table 5, column 3). Neither result is conclusive, since a notice may matter more to households whose bills are about to rise, and Sections 5.4 and 5.5 say so.

##### Comment 2.5

> *2.5 The conclusion. The last paragraph goes far beyond the evidence. One small supplier cannot tell us what would happen in every utility in Texas, and nothing in the paper supports the claim about tripling or quadrupling prices. "Prove" is also too strong. Please cut this back to what you can show.*

**Response.** We agree. The last paragraph is replaced (Section 6). The statements about every utility in Texas, about tripling or quadrupling prices, and about relying on restrictions instead of price are deleted, and so is “prove.” The new paragraph states the limits: the effect is clear only in the first three months, the comparison is between two systems of one small supplier, and we observe one rate change with one notice. It then says only that households in this system, heavy users in particular, used less water in the year after the upper blocks became more expensive. The last sentence of the abstract, which made a similar claim, is also gone.
