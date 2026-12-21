"""
pooling.py  --  every number, table and figure in the revised version of
                JQS-26-0417 (Duncan, Rahman, Mendez)

J. Mendez wrote the June 2026 version; revised December 2026.

Run:  python pooling.py        (needs numpy, scipy, pandas, openpyxl, matplotlib;
                                takes ten to twenty seconds)
Reads   risk_scores.csv and assay_validation.xlsx from the script's own folder.
Writes  to the subfolder results/ :
        table1.csv ... table4.csv, figure1.png, figure1_data.csv,
        plan_lambda20.csv, numbers.txt (all other numbers quoted in the text)

Notation follows the paper: p = risk, q = 1 - p, S[n] = chance that a pool of
n holding at least one infected specimen reads positive, lam = weight on a
missed case, M = largest pool the assay is validated for.

What changed from the June version
  * best_plan() no longer forces pool sizes to fall along the list. The June
    version did, on the strength of the old Theorem 2, which is false. Its plans
    with dilution at small lam were therefore not optimal.
  * the main case is lam = 20, not lam = 1.
  * Corollary 2 (cut-off for individual tests) is available in best_plan().
  * missed cases and the share of infections found are reported throughout.
  * new: calibration, correlation within suites, simulation, uncertainty in the
    assay, and a brute-force check of Theorem 1.
"""
import os

import numpy as np
import pandas as pd
from scipy.optimize import minimize, minimize_scalar
from scipy.stats import norm

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results")
M = 10
LAMBDAS = [0, 1, 8, 20]
BASE = 20
STANDARD = 0.90          # share of infections a plan must be expected to find
SIM_ROUNDS = 100_000
SEED = 20261218
LOG = []


def say(text=""):
    print(text)
    LOG.append(text)


def load():
    d = pd.read_csv(os.path.join(HERE, "risk_scores.csv"))
    x = os.path.join(HERE, "assay_validation.xlsx")
    v = pd.read_excel(x, sheet_name="summary", header=3, nrows=M)
    S = np.ones(M + 1)
    for n, s in zip(v["pool size n"], v["S_n used"]):
        S[int(n)] = s
    return d, S, pd.read_excel(x, sheet_name="runs")


# ---------------------------------------------------------------- cost model
def pool_tests(p, S):
    """expected number of tests used by one pool, eq (1)"""
    n = len(p)
    return 1.0 if n == 1 else 1 + n * S[n] * (1 - np.prod(1 - p))


def detect(S):
    """detect[n] = chance that an infected member of a pool of n is reported"""
    g = S * S[1]
    g[1] = S[1]
    return g


def pool_missed(p, S):
    """expected number of infected people missed by one pool, eq (2)"""
    return (1 - detect(S)[len(p)]) * p.sum()


def evaluate(p, sizes, S):
    """tests and missed cases for consecutive pools of the given sizes"""
    i, t, f = 0, 0.0, 0.0
    for n in sizes:
        t += pool_tests(p[i:i + n], S)
        f += pool_missed(p[i:i + n], S)
        i += n
    assert i == len(p)
    return t, f


# ------------------------------------------------------- Corollary 2, Algorithm 1
def cutoff(S, lam):
    """
    Smallest risk c such that h_n(p) >= 1 for every n = 2..M and p >= c, with
    h_n(p) = min{n S_n p, n S_n - (n-1) S_(n-1)} + lam S_1 (1 - S_n) p
    and (n-1) S_(n-1) read as 0 when n = 2. Returns inf if there is none.
    """
    c = 0.0
    for n in range(2, M + 1):
        a = n * S[n]
        b = a - ((n - 1) * S[n - 1] if n > 2 else 0)
        s = lam * S[1] * (1 - S[n])
        assert b >= -1e-12                  # n S_n must not decrease
        need = 1 / (a + s)
        if a * need > b + 1e-12:            # the minimum is b at that point
            need = (1 - b) / s if s > 0 else np.inf
        c = max(c, need)
    return c if c < 1 else np.inf


def best_plan(p, S, lam, use_cutoff=True, steps_down=False):
    """
    Cheapest ordered plan by Algorithm 1; p must be sorted, lowest risk first.
    V[i] = least cost of dealing with people i, i+1, ..., N-1.
    steps_down=True adds the June restriction that sizes never rise along the
    list. It is kept only to show what that restriction costs.
    """
    full = len(p)
    if use_cutoff and not steps_down:
        p = p[p < cutoff(S, lam)]
    N = len(p)
    g = detect(S)
    cp = np.concatenate([[0], np.cumsum(p)])
    cq = np.concatenate([[0], np.cumsum(np.log1p(-p))])
    cost = np.full((N, M + 1), np.inf)
    for n in range(1, min(M, N) + 1):
        i = np.arange(N - n + 1)
        t = 1.0 if n == 1 else 1 + n * S[n] * -np.expm1(cq[i + n] - cq[i])
        cost[i, n] = t + lam * (1 - g[n]) * (cp[i + n] - cp[i])
    if steps_down:
        V = np.full((N + 1, M + 1), np.inf)
        V[N] = 0
        pick = np.zeros((N, M + 1), dtype=int)
        for i in range(N - 1, -1, -1):
            for m in range(1, M + 1):
                for n in range(1, min(m, N - i) + 1):
                    c = cost[i, n] + V[i + n, n]
                    if c < V[i, m] - 1e-12:
                        V[i, m], pick[i, m] = c, n
        sizes, i, m = [], 0, M
        while i < N:
            m = int(pick[i, m])
            sizes.append(m)
            i += m
        return sizes
    V = np.zeros(N + 1)
    pick = np.zeros(N, dtype=int)
    for i in range(N - 1, -1, -1):
        k = min(M, N - i)
        c = cost[i, 1:k + 1] + V[i + 1:i + k + 1]
        pick[i] = np.argmin(c) + 1
        V[i] = c[pick[i] - 1]
    sizes, i = [], 0
    while i < N:
        sizes.append(int(pick[i]))
        i += sizes[-1]
    return sizes + [1] * (full - N)


def describe(sizes):
    """e.g. [10, 10, 5, 1] -> '10x2, 5x1, 1x1', lowest-risk pools first"""
    out = []
    for n in sizes:
        if out and out[-1][0] == n:
            out[-1][1] += 1
        else:
            out.append([n, 1])
    return ", ".join(f"{n}x{k}" for n, k in out)


def no_dilution(S):
    flat = S.copy()
    flat[1:] = S[1]
    return flat


# ------------------------------------------------------------- correlated suites
X, W = np.polynomial.hermite_e.hermegauss(80)
W = W / W.sum()


def given_suite(p, rho):
    """P(infected | suite effect) at each quadrature node: Gaussian copula with
    latent correlation rho inside a suite; each person's own risk stays at p"""
    return norm.cdf((norm.ppf(p)[:, None] + np.sqrt(rho) * X) / np.sqrt(1 - rho))


def suite_loglik(rho, p, y, suite):
    c = given_suite(p, rho)
    f = np.where(y[:, None] == 1, c, 1 - c)
    return sum(np.log((f[suite == s].prod(0) * W).sum()) for s in np.unique(suite))


def tests_with_suites(p, suite, pools, S, rho):
    """expected tests when suite-mates' infections are correlated"""
    c = given_suite(p, rho)
    t = 0.0
    for b in pools:
        n = len(b)
        if n == 1:
            t += 1
            continue
        Q = 1.0
        for s in np.unique(suite[b]):
            Q *= ((1 - c[b[suite[b] == s]]).prod(0) * W).sum()
        t += 1 + n * S[n] * (1 - Q)
    return t


def as_pools(sizes):
    return np.split(np.arange(sum(sizes)), np.cumsum(sizes)[:-1])


# --------------------------------------------------------------------- simulation
def simulate(p, sizes, S, rng, suite=None, rho=0.0, rounds=SIM_ROUNDS):
    """run the whole two-stage protocol; returns tests and missed per round"""
    start = np.concatenate([[0], np.cumsum(sizes)[:-1]]).astype(int)
    sizes = np.asarray(sizes)
    pool = np.repeat(np.arange(len(sizes)), sizes)
    z = norm.ppf(p)
    T, F = [], []
    for k in range(0, rounds, 5000):
        m = min(5000, rounds - k)
        if suite is None:
            sick = rng.random((m, len(p))) < p
        else:
            codes = np.unique(suite, return_inverse=True)[1]
            u = rng.standard_normal((m, codes.max() + 1))[:, codes]
            e = rng.standard_normal((m, len(p)))
            sick = np.sqrt(rho) * u + np.sqrt(1 - rho) * e < z
        hit = np.add.reduceat(sick, start, axis=1) > 0
        first = hit & (rng.random(hit.shape) < S[sizes])
        again = rng.random(sick.shape) < S[1]
        found = sick & first[:, pool] & (again | (sizes[pool] == 1))
        T.append(len(sizes) + (first * np.where(sizes > 1, sizes, 0)).sum(1))
        F.append(sick.sum(1) - found.sum(1))
    return np.concatenate(T), np.concatenate(F)


# ------------------------------------------------------------ brute-force checks
def partitions(items):
    if not items:
        yield []
        return
    a, rest = items[0], items[1:]
    for part in partitions(rest):
        yield [[a]] + part
        for i in range(len(part)):
            yield part[:i] + [[a] + part[i]] + part[i + 1:]


def plan_cost(p, part, S, lam):
    return sum(pool_tests(p[b], S) + lam * pool_missed(p[b], S) for b in part)


def check_theorem1(rng):
    say("Referee 2's example (perfect test, lambda = 0)")
    p = np.array([.02, .20, .30, .55, .60, .65])
    one = np.ones(M + 1)
    for name, part in (("{1,2,3,4} {5,6}", [[0, 1, 2, 3], [4, 5]]),
                       ("{2,4,5,6} {1,3}", [[1, 3, 4, 5], [0, 2]]),
                       ("{3,4,5,6} {1,2}", [[2, 3, 4, 5], [0, 1]])):
        say(f"  {name}: {plan_cost(p, part, one, 0):.4f} tests")
    every = list(partitions(list(range(6))))
    best = min(every, key=lambda b: plan_cost(p, b, one, 0))
    say(f"  best of all {len(every)} partitions: "
        f"{[[i + 1 for i in b] for b in best]} {plan_cost(p, best, one, 0):.4f}")
    sizes = [b for b in every if sorted(map(len, b)) == [2, 4]]
    low = min(sizes, key=lambda b: plan_cost(p, b, one, 0))
    say(f"  best of the {len(sizes)} with sizes 4 and 2: "
        f"{[[i + 1 for i in b] for b in low]} {plan_cost(p, low, one, 0):.4f}")
    say(f"  risks 0.35 and 0.01, perfect test: {pool_tests(np.array([.35, .01]), one):.2f} "
        f"tests as a pair; cut-offs for equal risks {1 - 3 ** (-1 / 3):.3f} (Dorfman), "
        f"{(3 - 5 ** .5) / 2:.3f} (Ungar)")
    worst, trials = 0.0, 300
    every = list(partitions(list(range(7))))
    for _ in range(trials):
        p = np.sort(rng.uniform(0.005, 0.9, 7))
        S = np.ones(M + 1)
        S[1:] = np.sort(rng.uniform(0.2, 1, M))[::-1]
        if rng.random() < .5:                # half of them not even decreasing
            S[2:] = rng.permutation(S[2:])
        lam = rng.choice([0, 1, 5, 20])
        low = min(plan_cost(p, b, S, lam) for b in every)
        t, f = evaluate(p, best_plan(p, S, lam, use_cutoff=False), S)
        worst = max(worst, abs(t + lam * f - low))
    say(f"  {trials} random problems with 7 people: best ordered plan against best "
        f"of all {len(every)} partitions, largest gap {worst:.1e}")


# ---------------------------------------------------------------------- tables
def table1(runs, S):
    g = runs.groupby("pool size n")[["positives tested", "detected"]].sum()
    g["proportion"] = g["detected"] / g["positives tested"]
    g["S_n used"] = S[g.index]
    g["found, S_n S_1 (%)"] = (100 * detect(S)[g.index]).round(1)
    b, a = np.polyfit(g.index, g["proportion"], 1)
    say(f"Assay: fitted line {a:.4f} {b:+.4f} n")
    return g


def table2(d):
    cuts = [0, .02, .05, .10, .20, .307, 1]
    lab = ["<=0.020", "0.021-0.050", "0.051-0.100", "0.101-0.200",
           "0.201-0.307", ">0.307"]
    b = pd.cut(d.risk_score, cuts, labels=lab)
    g = d.groupby(b, observed=False)
    v = g.risk_score.apply(lambda x: (x * (1 - x)).sum())
    t = pd.DataFrame({"residents": g.size(), "mean risk": g.risk_score.mean().round(3),
                      "expected infections": g.risk_score.sum().round(1),
                      "standard error": np.sqrt(v).round(1),
                      "observed infections": g.status_ref.sum()})
    t.loc["all"] = [len(d), round(d.risk_score.mean(), 3), round(d.risk_score.sum(), 1),
                    round(np.sqrt(v.sum()), 1), d.status_ref.sum()]
    return t


def table3(p, suite, S, rho):
    rows, plans = [], {}
    for lam in LAMBDAS:
        for name, s in (("none", no_dilution(S)), ("as measured", S)):
            z = best_plan(p, s, lam)
            t, f = evaluate(p, z, s)
            plans[lam, name] = z
            rows.append([lam, name, t, tests_with_suites(p, suite, as_pools(z), s, rho),
                         f, 100 * (1 - f / p.sum()), t + lam * f, describe(z)])
    t = pd.DataFrame(rows, columns=["lambda", "dilution", "expected tests",
                                    "expected tests, suites correlated", "missed",
                                    "found (%)", "objective", "pool sizes"])
    return t, plans


def table4(d, p, S):
    arrival = d.risk_score.to_numpy()    # file is in order of collection
    rows, N = [], len(p)
    for n in (2, 3, 4, 5, 6, 8, 10):
        sizes = [n] * (N // n) + ([N % n] if N % n else [])
        a, o = evaluate(arrival, sizes, S), evaluate(p, sizes, S)
        rows.append([n, a[0], o[0], 100 * (1 - o[1] / p.sum()),
                     a[0] + BASE * a[1], o[0] + BASE * o[1]])
    return pd.DataFrame(rows, columns=[
        "pool size", "tests, arrival order", "tests, risk order",
        "found, risk order (%)", "objective, arrival order", "objective, risk order"])


def figure1(p, S, plans, t4):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    flat = no_dilution(S)
    grid = np.concatenate([np.arange(0, 10, .1), np.arange(10, 60.1, .5)])
    front = []
    for lam in grid:
        for name, s in (("none", flat), ("as measured", S)):
            t, f = evaluate(p, best_plan(p, s, lam), s)
            front.append([lam, name, t, 100 * (1 - f / p.sum()), t + lam * f])
    front = pd.DataFrame(front, columns=["lambda", "dilution", "tests", "found", "objective"])
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 3.0), dpi=220,
                               gridspec_kw={"width_ratios": [1.05, 1]})
    plt.rcParams["font.size"] = 8
    r = np.arange(1, len(p) + 1)
    a.step(r, np.repeat(plans[1, "as measured"], plans[1, "as measured"]), where="mid",
           color="#c0504d", lw=1.2, ls=":", label="dilution as measured, $\\lambda=1$")
    a.step(r, np.repeat(plans[BASE, "none"], plans[BASE, "none"]), where="mid",
           color="0.45", ls="--", lw=1.2, label="no dilution, $\\lambda=20$")
    a.step(r, np.repeat(plans[BASE, "as measured"], plans[BASE, "as measured"]),
           where="mid", color="#1f4e79", lw=1.7, label="dilution as measured, $\\lambda=20$")
    a.set_xlabel("resident, sorted from lowest risk score to highest", fontsize=8)
    a.set_ylabel("size of the resident's pool", fontsize=8)
    a.set_ylim(0, 14.5)
    a.set_yticks(range(0, 11, 2))
    a.legend(frameon=False, loc="upper left", fontsize=7)
    a.set_title("(a)", loc="left", fontsize=9)
    for name, c, ls, lw in (("none", "0.45", "--", 1.2), ("as measured", "#1f4e79", "-", 1.7)):
        g = front[front.dilution == name]
        b.plot(g.tests, g.found, color=c, ls=ls, lw=lw)
    b.plot(t4["tests, risk order"], t4["found, risk order (%)"], "s", ms=3.5,
           mfc="white", mec="#1f4e79")
    for _, w in t4.iterrows():
        b.annotate(f"{w['pool size']:.0f}", (w["tests, risk order"],
                   w["found, risk order (%)"]), xytext=(5, -3),
                   textcoords="offset points", fontsize=7)
    for lam in LAMBDAS:
        t, f = evaluate(p, plans[lam, "as measured"], S)
        g = 100 * (1 - f / p.sum())
        b.plot(t, g, "o", ms=4, color="#1f4e79")
        b.annotate(f"$\\lambda={lam}$", (t, g), fontsize=7, ha="right",
                   xytext=(-4, 2), textcoords="offset points")
    b.axhline(100 * STANDARD, color="0.7", lw=.8, zorder=0)
    b.text(129, 90.4, "90%", fontsize=7, color="0.4")
    b.text(168, 96.2, "no dilution", fontsize=7, color="0.35")
    b.text(177, 92.5, "dilution as measured", fontsize=7, color="#1f4e79")
    b.text(175, 79, "equal pools, risk order\n(label is pool size)", fontsize=7)
    b.set_xlim(128, 218)
    b.set_ylim(66, 99)
    b.set_xlabel("expected number of tests", fontsize=8)
    b.set_ylabel("infections found (%)", fontsize=8)
    b.set_title("(b)", loc="left", fontsize=9)
    for x in (a, b):
        x.tick_params(labelsize=8)
        for side in ("top", "right"):
            x.spines[side].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "figure1.png"), metadata={"Software": None})
    return front


# ------------------------------------------------------------------------- main
def main():
    os.makedirs(OUT, exist_ok=True)
    rng = np.random.default_rng(SEED)
    d, S, runs = load()
    o = d.sort_values("risk_score", kind="stable").reset_index(drop=True)
    p, y, suite = o.risk_score.to_numpy(), o.status_ref.to_numpy(), o.suite_code.to_numpy()
    N, flat = len(p), no_dilution(S)
    say(f"N = {N}, expected infections = {p.sum():.1f}, observed = {y.sum()}")
    say(f"Individual tests: {N} tests, {(1 - S[1]) * p.sum():.1f} missed, "
        f"objective at lambda = {BASE}: {N + BASE * (1 - S[1]) * p.sum():.1f}")

    say("\n--- Section 3: checks on Theorem 1")
    check_theorem1(rng)

    say("\n--- Table 1")
    t1 = table1(runs, S)
    say(t1.to_string())

    say("\n--- Table 2 and calibration")
    t2 = table2(d)
    say(t2.to_string())
    k = p <= .10
    say(f"Scores up to 0.100: expected {p[k].sum():.1f}, observed {y[k].sum()}; "
        f"above 0.307: expected {p[p > .307].sum():.1f}, observed {y[p > .307].sum()}")
    lo = np.log(p / (1 - p))

    def nll(a):
        e = a[0] + a[1] * lo
        return -(y * e - np.log1p(np.exp(e))).sum()
    fit = minimize(nll, [0, 1], method="BFGS")
    e = 1 / (1 + np.exp(-fit.x[0] - fit.x[1] * lo))
    H = np.array([[(e * (1 - e) * u * v).sum() for v in (1 + 0 * lo, lo)]
                  for u in (1 + 0 * lo, lo)])
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    recal = e
    say(f"Logistic recalibration: intercept {fit.x[0]:.2f} (SE {se[0]:.2f}), "
        f"slope {fit.x[1]:.2f} (SE {se[1]:.2f})")

    say("\n--- Suites")
    pair = [(i, j) for s in np.unique(suite) for i in np.where(suite == s)[0]
            for j in np.where(suite == s)[0] if i < j]
    i, j = np.array(pair).T
    sd = np.sqrt(p * (1 - p))

    def corr(v):
        r = v - p
        return (r[..., i] * r[..., j]).sum(-1) / (sd[i] * sd[j]).sum()
    null = corr(rng.random((20000, N)) < p)
    r_obs = corr(y)
    say(f"{len(np.unique(suite))} suites, {len(pair)} pairs of suite-mates; both infected in "
        f"{(y[i] * y[j]).sum()} pairs, expected under independence {(p[i] * p[j]).sum():.1f}")
    say(f"Correlation of infection within suites {r_obs:.2f}; as large in "
        f"{(null >= r_obs).sum()} of {len(null)} simulated independent rounds")
    rho = minimize_scalar(lambda r: -suite_loglik(r, p, y, suite), bounds=(0, .95),
                          method="bounded").x
    say(f"Latent correlation (Gaussian copula, maximum likelihood) {rho:.2f}")

    say("\n--- Table 3")
    t3, plans = table3(p, suite, S, rho)
    say(t3.round(1).to_string(index=False))
    main_plan = plans[BASE, "as measured"]
    pool_of = np.repeat(np.arange(len(main_plan)), main_plan)
    size_of = np.repeat(main_plan, main_plan)
    for lam in LAMBDAS:
        z = plans[lam, "as measured"]
        q = np.repeat(np.arange(len(z)), z)
        w = np.repeat(z, z)
        c = cutoff(S, lam)
        say(f"lambda {lam}: cut-off {c:.3f}, {(p >= c).sum()} residents at or above it; "
            f"largest pooled score {p[w > 1].max():.3f}; tested singly {(w == 1).sum()}; "
            f"{(q[i] == q[j]).sum()} of {len(pair)} pairs of suite-mates share a pool; "
            f"tests at latent correlation 0.9: "
            f"{tests_with_suites(p, suite, as_pools(z), S, .9):.1f}")
        alt, _ = evaluate(p, best_plan(p, S, lam, use_cutoff=False), S)
        assert abs(alt - evaluate(p, z, S)[0]) < 1e-9       # cut-off changes nothing
    say(f"Cut-off for a perfect test at lambda = 0: {cutoff(np.ones(M + 1), 0):.3f}")
    say(f"Main plan (lambda = {BASE}): {describe(main_plan)}; {len(main_plan)} first-stage "
        f"tests; saving on individual tests "
        f"{100 * (1 - evaluate(p, main_plan, S)[0] / N):.0f}%")

    say("\nWhat the old restriction to falling sizes costs (dilution as measured)")
    for lam in LAMBDAS:
        z = best_plan(p, S, lam, steps_down=True)
        t, f = evaluate(p, z, S)
        u, g = evaluate(p, plans[lam, "as measured"], S)
        say(f"  lambda {lam}: objective {t + lam * f:.1f} against {u + lam * g:.1f}; found "
            f"{100 * (1 - f / p.sum()):.1f}%; {describe(z)}")

    say("\nReferee 1's cut-off: everyone above 0.307 tested singly")
    for lam in (1, BASE):
        low = p[p <= .307]
        z = best_plan(low, S, lam) + [1] * int((p > .307).sum())
        t, f = evaluate(p, z, S)
        say(f"  lambda {lam}: tests {t:.1f}, objective {t + lam * f:.1f}, "
            f"found {100 * (1 - f / p.sum()):.1f}%")

    say("\nWhat dilution changes (as measured, less none)")
    for lam in LAMBDAS:
        t, f = evaluate(p, plans[lam, "as measured"], S)
        u, g = evaluate(p, plans[lam, "none"], flat)
        say(f"  lambda {lam}: tests {t - u:+.1f}, missed {f - g:+.1f}, "
            f"tests saved per further missed infection {(u - t) / (f - g):.1f}")
    say(f"Residents in pools of ten in the main plan: {(size_of == 10).sum()}; "
        f"individual testing finds {100 * S[1]:.0f}%")

    whole = next(m for m in range(1, 100) if evaluate(
        p, best_plan(p, S, m), S)[1] <= (1 - STANDARD) * p.sum())
    say(f"\nSmallest whole lambda whose plan is expected to find 90%: {whole}")
    gap = lambda m: (lambda a, b: a[0] + m * a[1] - b[0] - m * b[1])(
        evaluate(p, best_plan(p, S, m), S), evaluate(p, best_plan(p, flat, m), flat))
    a, b = 1.0, 8.0
    for _ in range(40):
        a, b = ((a + b) / 2, b) if gap((a + b) / 2) < 0 else (a, (a + b) / 2)
    say(f"Dilution raises the least cost once lambda exceeds {a:.2f}; "
        f"Proposition 3 guarantees it from {M / S[1]:.1f}")

    say("\n--- Other ways of judging the plans")
    g = detect(S)
    for lam in (1, 8, 10, 20):
        z = best_plan(p, S, lam)
        w = np.repeat(z, z)
        t, f = evaluate(recal, z, S)
        say(f"lambda {lam}: found on scores {100 * (p * g[w]).sum() / p.sum():.1f}%, "
            f"of the {y.sum()} observed infections {100 * (y * g[w]).sum() / y.sum():.1f}%, "
            f"on recalibrated scores {100 * (1 - f / recal.sum()):.1f}% with {t:.1f} tests")
    any_sick = np.array([y[b].any() for b in as_pools(main_plan)])
    z = np.array(main_plan)
    say(f"Main plan applied to the observed infections: "
        f"{len(z) + (any_sick * np.where(z > 1, z * S[z], 0)).sum():.1f} expected tests")
    # ties in the scores are broken by order of arrival; does that matter?
    tie = []
    for _ in range(2000):
        k = np.lexsort((rng.random(N), p))
        tie.append(100 * (y[k] * g[size_of]).sum() / y.sum())
    say(f"  share of observed infections found, ties broken at random: "
        f"{min(tie):.1f}% to {max(tie):.1f}%")
    # uncertainty in the assay: resample the 8 runs at each pool size, refit line
    R = runs.pivot_table(index="pool size n", values="detected", aggfunc=list)
    R = np.array(R.iloc[:, 0].tolist()) / 25
    boot = []
    for _ in range(5000):
        m = np.take_along_axis(R, rng.integers(0, 8, R.shape), 1).mean(1)
        b, a = np.polyfit(np.arange(1, M + 1), m, 1)
        s = np.concatenate([[1], np.minimum(a + b * np.arange(1, M + 1), 1)])
        boot.append(100 * (p * detect(s)[size_of]).sum() / p.sum())
    say(f"Standard error of the share found, from the assay validation: "
        f"{np.std(boot):.1f} points")

    say("\n--- Suites as pools")
    by = [np.where(suite == s)[0] for s in np.unique(suite)]
    miss = sum(pool_missed(p[b], S) for b in by)
    say(f"tests {tests_with_suites(p, suite, by, S, 0):.1f} if independent, "
        f"{tests_with_suites(p, suite, by, S, rho):.1f} with correlated suites; "
        f"found {100 * (1 - miss / p.sum()):.1f}%")
    z = best_plan(p, S, 3)
    say(f"ordered plan at lambda = 3: {tests_with_suites(p, suite, as_pools(z), S, rho):.1f} "
        f"tests with correlated suites, found {100 * (1 - evaluate(p, z, S)[1] / p.sum()):.1f}%")

    say("\n--- Table 4")
    t4 = table4(d, p, S)
    say(t4.round(1).to_string(index=False))

    say(f"\n--- Simulation, {SIM_ROUNDS} rounds of each plan in Table 3")
    worst = [0, 0]
    for lam in LAMBDAS:
        for name, s in (("none", flat), ("as measured", S)):
            z = plans[lam, name]
            T, F = simulate(p, z, s, rng)
            t, f = evaluate(p, z, s)
            worst = [max(worst[0], abs(T.mean() - t)), max(worst[1], abs(F.mean() - f))]
            say(f"lambda {lam}, {name}: tests {T.mean():.2f} (formula {t:.2f}), "
                f"missed {F.mean():.3f} (formula {f:.3f}); SD of tests in one round {T.std():.1f}")
            if (lam, name) == (BASE, "as measured"):
                q = np.percentile(T, [5, 95])
                say(f"   90% of rounds use {q[0]:.0f} to {q[1]:.0f} tests")
    say(f"largest difference: tests {worst[0]:.2f}, missed {worst[1]:.3f}")
    T, F = simulate(p, main_plan, S, rng, suite, rho)
    say(f"main plan with correlated suites: tests {T.mean():.2f} (formula "
        f"{tests_with_suites(p, suite, as_pools(main_plan), S, rho):.2f}), missed "
        f"{F.mean():.3f}; SD of tests {T.std():.1f}")

    front = figure1(p, S, plans, t4)
    front.round(3).to_csv(os.path.join(OUT, "figure1_data.csv"), index=False)
    t1.round(3).to_csv(os.path.join(OUT, "table1.csv"))
    t2.to_csv(os.path.join(OUT, "table2.csv"), index_label="risk score")
    t3.round(1).to_csv(os.path.join(OUT, "table3.csv"), index=False)
    t4.round(1).to_csv(os.path.join(OUT, "table4.csv"), index=False)
    pd.DataFrame({"specimen_id": o.specimen_id, "risk_score": p, "pool": pool_of + 1,
                  "pool_size": size_of}).to_csv(
        os.path.join(OUT, f"plan_lambda{BASE}.csv"), index=False)
    with open(os.path.join(OUT, "numbers.txt"), "w") as h:
        h.write("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
