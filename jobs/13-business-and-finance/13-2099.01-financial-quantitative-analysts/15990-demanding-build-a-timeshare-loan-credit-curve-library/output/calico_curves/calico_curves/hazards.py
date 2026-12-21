"""Discrete-time hazard regressions and the roll-rate counts.

Each monthly hazard is a complementary log-log regression, the discrete-month form of a
proportional-hazards model: ``P(event in month) = 1 - exp(-exp(x'b))``. exp(b) is a
multiplier on the monthly rate. Fitted by Fisher scoring in numpy so that a 400,000-row
note-month table fits in laptop memory; tests check it against statsmodels.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

KNOTS = (1, 6, 12, 24, 48, 96)      # months on book; flat after the last knot


def spline_basis(mob, knots=KNOTS) -> np.ndarray:
    """Natural cubic spline in MOB (years), held flat beyond the last knot."""
    k = np.asarray(knots, float) / 12
    x = np.minimum(np.asarray(mob, float) / 12, k[-1])
    def d(j):
        return (np.clip(x - k[j], 0, None) ** 3 - np.clip(x - k[-1], 0, None) ** 3) / (k[-1] - k[j])
    last = d(len(k) - 2)
    return np.column_stack([x] + [d(j) - last for j in range(len(k) - 2)])


def cloglog(eta):
    """Monthly probability from a linear predictor."""
    return -np.expm1(-np.exp(np.minimum(eta, 3.0)))


@dataclass
class Hazard:
    """One fitted monthly hazard with obligor-clustered covariance."""
    name: str
    names: list
    coef: np.ndarray
    cov: np.ndarray
    events: int
    exposure: int
    loglik: float
    term_events: dict = field(default_factory=dict)

    @property
    def se(self):
        return np.sqrt(np.diag(self.cov))


def fit_cloglog(X: np.ndarray, y: np.ndarray, cluster=None, max_iter=50, tol=1e-9):
    """Maximum-likelihood cloglog regression.

    Returns coefficients, covariance (cluster-robust if ``cluster`` integer codes are
    given, because one household can hold several notes and each note contributes many
    months) and the log-likelihood.
    """
    y = np.asarray(y, float)
    if y.sum() == 0:
        raise ValueError("no events to fit")
    b = np.zeros(X.shape[1])
    b[0] = np.log(-np.log1p(-y.mean()))
    for _ in range(max_iter):
        m = np.exp(np.clip(X @ b, -30, 3))
        mu = np.clip(-np.expm1(-m), 1e-13, 1 - 1e-13)
        dmu = m * np.exp(-m)
        w = dmu / (mu * (1 - mu))
        H = (X * (w * dmu)[:, None]).T @ X
        score = X.T @ (w * (y - mu))
        step = np.linalg.solve(H, score)
        b = b + step
        if score @ step < tol:                 # twice the likelihood still to gain
            break
    else:
        raise RuntimeError("hazard regression did not converge")
    m = np.exp(np.clip(X @ b, -30, 3))
    mu = np.clip(-np.expm1(-m), 1e-13, 1 - 1e-13)
    dmu = m * np.exp(-m)
    w = dmu / (mu * (1 - mu))
    Hinv = np.linalg.inv((X * (w * dmu)[:, None]).T @ X)
    ll = float((y * np.log(mu) + (1 - y) * np.log1p(-mu)).sum())
    if cluster is None:
        return b, Hinv, ll
    resid = w * (y - mu)
    G = cluster.max() + 1
    U = np.column_stack([np.bincount(cluster, resid * X[:, j], minlength=G) for j in range(X.shape[1])])
    return b, Hinv @ (U.T @ U) @ Hinv * G / (G - 1), ll


def scan_statistic(obs, exp):
    """Largest likelihood-ratio statistic for one level change in a monthly count series.

    ``obs`` and ``exp`` are monthly observed and expected counts (last axis = month).
    For each split the Poisson likelihood with separate before/after levels is compared
    with one common level. Returns an array of statistics, one per split point j, where
    the "after" period starts at month j.
    """
    obs, exp = np.asarray(obs, float), np.asarray(exp, float)
    def part(o, e):
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(o > 0, o * np.log(o / e), 0.0)
    o0, e0 = np.cumsum(obs, -1), np.cumsum(exp, -1)
    O, E = o0[..., -1:], e0[..., -1:]
    before_o = np.concatenate([np.zeros_like(O), o0[..., :-1]], -1)
    before_e = np.concatenate([np.zeros_like(E), e0[..., :-1]], -1)
    return 2 * (part(before_o, np.maximum(before_e, 1e-12)) + part(O - before_o, E - before_e) - part(O, E))
