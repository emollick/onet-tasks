"""Fit the model to the 1989-2025 record by ensemble MCMC (affine-invariant stretch move)."""
import numpy as np
from vk_model import hindcast, PN
from vk_data import YEARS

PRIOR = {"r": (0.24, 0.015), "phi": (0.72, 0.04), "b": (0.035, 0.004)}     # SWS-26-041
BOUND = {"s": (0.2, 3), "m": (25, 60), "q": (2, 20), "M0": (1, 6), "P0": (8, 22),
         "r": (.1, .4), "phi": (.4, 1), "b": (.005, .08), "g": (1.0, 2.0)}


def make_loglik(D, last=2025):
    t = D["t"][D["t"].index.get_level_values(0) <= last]
    ob = D["tp_month"][D["tp_month"].index.get_level_values(0) <= last]
    ix = np.array([(y - YEARS[0]) * 12 + m - 1 for y, m in ob.index])
    obs = np.log(ob.values)
    co = D["cores"][D["cores"].index <= last]
    iy = co.index.values - YEARS[0]
    gm, gs = D["li"]["ratio"], D["li"]["se"]

    def ll(th):
        """th [draw, 10]: PN then log sigma (log-scale month residual)."""
        p = {k: th[:, i] for i, k in enumerate(PN)}
        sig = np.exp(th[:, -1])
        bad = np.zeros(len(th), bool)
        for k, (lo, hi) in BOUND.items():
            bad |= (p[k] < lo) | (p[k] > hi)
        pp = {k: np.clip(v, *BOUND[k]) for k, v in p.items()}
        mod, Mj, _, _ = hindcast(pp, t, last=last)
        e = obs[:, None] - np.log(mod[ix])
        L = -0.5 * (e ** 2).sum(0) / sig ** 2 - len(obs) * np.log(sig) - np.log(p["s"].clip(1e-6))
        L += -0.5 * (((Mj[iy] - co.M.values[:, None]) / co.se.values[:, None]) ** 2).sum(0)
        for k, (mu, se) in PRIOR.items():
            L += -0.5 * ((p[k] - mu) / se) ** 2
        L += -0.5 * ((p["g"] - gm) / gs) ** 2
        return np.where(bad | ~np.isfinite(L), -1e300, L)
    return ll


def fit(D, last=2025, walkers=240, steps=1000, settle=250, burn=500, thin=10, seed=3, verbose=True):
    ll = make_loglik(D, last)
    rng = np.random.default_rng(seed)
    c = np.array([0.85, 38, 7, 2.9, .24, .72, .035, 14, D["li"]["ratio"], np.log(.08)])
    w = np.array([.08, 5, 2, .15, .01, .03, .003, .8, .05, .05])
    x = c + w * rng.normal(size=(walkers, 10))
    x[:, 1] = x[:, 1].clip(26, 59); x[:, 2] = x[:, 2].clip(2.5, 19)
    lp, h, keep, acc = ll(x), walkers // 2, [], 0
    for it in range(steps):
        if it == settle:                                             # restart stragglers from the main body
            top = np.argsort(lp)[-walkers // 2:]
            x = x[rng.choice(top, walkers)] + w * 0.05 * rng.normal(size=x.shape)
            lp = ll(x)
        for a, b in ((slice(0, h), slice(h, None)), (slice(h, None), slice(0, h))):
            z = (1 + rng.random(h)) ** 2 / 2                        # stretch on [1/2, 2]
            partner = x[b][rng.integers(0, h, h)]
            prop = partner + z[:, None] * (x[a] - partner)
            lpn = ll(prop)
            ok = np.log(rng.random(h)) < 9 * np.log(z) + lpn - lp[a]
            xa, la = x[a].copy(), lp[a].copy()
            xa[ok], la[ok] = prop[ok], lpn[ok]
            x[a], lp[a] = xa, la
            acc += ok.mean() / 2
        if it >= burn and (it - burn) % thin == 0:
            keep.append(np.c_[x, lp])
    ch = np.array(keep)                                              # [kept step, walker, 11]
    half = len(ch) // 2
    m1, m2 = ch[:half].mean((0, 1)), ch[half:].mean((0, 1))
    drift = (m1 - m2)[:10] / ch.std((0, 1))[:10]
    flat = ch.reshape(-1, 11)
    best = flat[flat[:, -1].argmax(), :10]
    if verbose:
        print(f"  MCMC to {last}: acceptance {acc/steps:.2f}, largest half-to-half drift {abs(drift).max():.2f} sd")
    return dict(draws=flat[:, :10], best=best, drift=drift, acc=acc / steps)


def as_params(th):
    th = np.atleast_2d(th)
    return {k: th[:, i] for i, k in enumerate(PN)}
