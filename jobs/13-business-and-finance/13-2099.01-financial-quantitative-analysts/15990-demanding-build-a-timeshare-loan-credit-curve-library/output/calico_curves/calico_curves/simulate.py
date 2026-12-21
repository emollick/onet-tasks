"""Prediction interval for gross defaults on a closed set of notes."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import tape as tp


def simulate(model, loans, asof, horizon=None, *, draws=1000, seed=817, **scenario):
    """Simulate gross default dollars and counts by note outcome.

    Each draw (1) takes new hazard coefficients from their estimated sampling
    distribution and new roll rates from a Dirichlet, (2) gives each developer and year
    a rate shock with the excess year-to-year spread seen in history, and (3) draws each
    note's outcome. Notes of one obligor share the same random number, so they tend to
    default together. The interval is conditional on the scenario: it does not cover a
    Lantern Mesa step ending or a recession worse than 2018-2026.

    Returns a dict: ``dollars`` (draws x months, cumulative), ``counts`` (draws x months,
    cumulative), ``dev_counts`` {developer: draws x months} and ``parameter_only``
    (expected lifetime dollars in each draw before steps 2 and 3).
    """
    rng = np.random.default_rng(seed)
    d = model.prepare(loans, asof)
    left = (d["TERM_MOS"] - d["MOB0"]).to_numpy()
    H = int(horizon if horizon is not None else left.max())
    engine = DefaultEngine(model, d, tp.asof_month(asof), H, scenario)
    b4 = model._paid_balance(d, H)[4]
    roots = {k: np.linalg.cholesky(h.cov + 1e-10 * np.diag(np.diag(h.cov))) for k, h in model.hazards.items()}
    ob = pd.factorize(d["OBLIGOR_ID"] if "OBLIGOR_ID" in d else d["LOAN_ID"])[0]
    dev_code, devs = pd.factorize(d["DEV_CD"])
    year = np.arange(H) // 12
    dollars, counts = np.zeros((draws, H)), np.zeros((draws, H))
    by_dev = {v: np.zeros((draws, H)) for v in devs}
    ponly = np.full(draws, np.nan)
    for i in range(draws):
        coefs = {k: h.coef + roots[k] @ rng.standard_normal(len(h.coef)) for k, h in model.hazards.items()}
        roll = {k: rng.dirichlet(v + 0.5) for k, v in model.roll.items()}
        shock = []
        for k in ("miss", "prepay", "upgrade"):
            s = model.wobble.get(k, 0.0)
            z = rng.standard_normal((len(devs), year[-1] + 1))
            shock.append(np.exp(s * z - s * s / 2).astype(np.float32)[dev_code][:, year])
        if i % 4 == 0:                          # parameter-only spread needs fewer draws
            ponly[i] = (engine(coefs, roll) * b4).sum()
        P = engine(coefs, roll, shock)
        u = rng.random(ob.max() + 1)[ob]
        when = (np.cumsum(P, 1) < u[:, None]).sum(1)
        hit = np.flatnonzero(when < H)
        dollars[i] = np.bincount(when[hit], b4[hit, when[hit]], H)
        counts[i] = np.bincount(when[hit], minlength=H)
        for j, v in enumerate(devs):
            w = hit[dev_code[hit] == j]
            by_dev[v][i] = np.bincount(when[w], minlength=H)
    return {"dollars": dollars.cumsum(1), "counts": counts.cumsum(1),
            "dev_counts": {k: v.cumsum(1) for k, v in by_dev.items()}, "parameter_only": ponly[~np.isnan(ponly)]}


class DefaultEngine:
    """Default probabilities only, for many coefficient draws on one set of notes.

    Same recursion as ``CurveModel._forward`` (a test holds the two together), without
    the dollar bookkeeping, in single precision and skipping notes past maturity.
    """

    def __init__(self, model, d, cal0, H, scenario):
        self.m, self.H, self.N = model, H, len(d)
        sc = dict(buyback=False, shift_path=None, miss_mult=1.0, prepay_mult=1.0)
        sc.update(scenario)
        self.sc, self.parts = sc, model._design(d, d["MOB0"].to_numpy(), cal0, H, sc["shift_path"])
        self.buy = model._buy_rate(d, sc["buyback"]).astype(np.float32)
        self.term, self.status = d["TERM_MOS"].to_numpy(), d["STATUS"].to_numpy()
        left = self.term - d["MOB0"].to_numpy()
        self.order = np.argsort(-left, kind="stable")
        # months after scheduled maturity that a late note can still take to default
        self.active = np.array([(left + 12 >= j).sum() for j in range(1, H + 1)])

    def _rate(self, key, coef, mult, shock):
        h, (cols, steps, grid, at) = self.m.hazards[key], self.parts
        c = dict(zip(h.names, coef))
        eta = sum(c[n] * v for n, v in cols.items() if n in c)
        g = np.exp(grid @ np.array([c[n] for n in h.names if n.startswith("MOB")])).astype(np.float32)
        lam = np.exp(eta).astype(np.float32)[:, None] * g[at]
        for lab, on, w in steps:
            if lab in c:
                use = on > 0
                lam[use] *= np.exp(c[lab] * w).astype(np.float32)[None, :]
        r = -np.expm1(-lam) * np.float32(mult)
        return np.minimum(r if shock is None else r * shock, np.float32(0.9))

    def __call__(self, coefs, roll, shock=None):
        o, at = self.order, self.parts[3][self.order]
        s = shock or (None, None, None)
        mult = (self.sc["miss_mult"], self.sc["prepay_mult"], self.sc["prepay_mult"])
        a1, ap, au = (self._rate(k, coefs[k], mu, x)[o] for k, mu, x in zip(("miss", "prepay", "upgrade"), mult, s))
        term, st, buy = self.term[o], self.status[o], self.buy[o]
        out_rate = a1 + (ap + au) * (at < term[:, None])
        r1, r2, r3 = (np.asarray(roll[k], float) / np.sum(roll[k]) for k in "123")
        S = [(st == k).astype(float) for k in range(4)]
        P = np.zeros((self.N, self.H))
        for j, n in enumerate(self.active):
            c, s1, s2, s3 = (x[:n] for x in S)
            m, tm = at[:n, j], term[:n]
            keep3 = s3 * (1 - buy[:n])
            P[:n, j] = keep3 * r3[0]
            new = [c * np.clip(1 - out_rate[:n, j], 0, 1) + s1 * r1[2] + s2 * r2[2] + keep3 * r3[1],
                   c * a1[:n, j] + s1 * r1[0], s1 * r1[1] + s2 * r2[0], s2 * r2[1]]
            S = [x * ((m - k) < tm) for k, x in enumerate(new)]
        res = np.empty_like(P)
        res[o] = P
        return res


def interval(x, level=0.90):
    """Central ``level`` range down the draws."""
    a = (1 - level) / 2
    return np.quantile(x, [a, 1 - a], axis=0)
