"""
Fits the model constants to the March trials and the sorption data, and writes
calibration.json. Run:  python calibrate.py      (about one minute)

Constants fitted
  f_h     multiplier on the manufacturer heat transfer coefficients
  n_fan   exponent of heat transfer on fan speed (from run T11, 65% fans in Z1-Z2)
  f_k     multiplier on the Chilton-Colburn mass transfer coefficient
  lnD60   ln of the multiplier on the RDM-26-011 diffusion coefficient at 60 C
  EcR     temperature correction to the same coefficient, K (Arrhenius form)
"""
import json
import os
import sys
import numpy as np
from scipy.optimize import least_squares
import dryer_model as dm
from trials import load, SORPTION

NAMES = ["f_h", "n_fan", "f_k", "lnD60", "EcR"]
X0 = np.array([0.8, 0.7, 1.0, 0.0, -3000.0])
STEP = np.array([0.01, 0.02, 0.02, 0.02, 100.0])
# weighting standard deviations: instrument scatter plus model error
SD_IR, SD_LFL_REL, SD_LFL_ABS, SD_RES, SD_SORP = 0.8, 0.03, 0.4, 0.08, 0.10
GRID = dict(nodes=24, steps=30)


def cal_of(x):
    return dict(zip(NAMES, map(float, x)))


def resid_parts(out, t):
    s_ir = np.concatenate([np.array(out["portA"]) - t["irA"], np.array(out["portB"]) - t["irB"]])
    s_l = np.array(out["lfl_pct"][:3]) - t["lfl"]
    return s_ir, s_l, np.log(out["residual_mg"] / t["res"])


def sorption_resid(cal):
    T, w1, D = SORPTION[:, 0] + 273.15, SORPTION[:, 1], SORPTION[:, 2] * 1e-4
    mod = dm.diffusivity_corr(w1 / (1 - w1), T) * np.exp(
        cal["lnD60"] - cal["EcR"] * (1 / T - 1 / 333.15))
    return np.log(mod / D)


def vector(outs, trials, cal, use_res=True):
    v = []
    for o, t in zip(outs, trials):
        a, l, r = resid_parts(o, t)
        v += list(a / SD_IR) + list(l / np.hypot(SD_LFL_ABS, SD_LFL_REL * t["lfl"]))
        if use_res and not t["blister"]:      # bubbles add area, so blistered runs are not used
            v.append(r / SD_RES)
    # weak prior: the Chilton-Colburn analogy is good to about 30%
    return np.array(v + list(sorption_resid(cal) / SD_SORP) + [(cal["f_k"] - 1) / 0.3])


def fit(trials, use_res=True, x0=X0, log=False):
    cases = [t["case"] for t in trials]
    n = len(cases)

    def both(x):
        cals = [cal_of(x)] * n
        for i, s in enumerate(STEP):
            y = x.copy(); y[i] += s
            cals += [cal_of(y)] * n
        outs = dm.simulate_many(cases * (len(STEP) + 1), cals, **GRID)
        V = [vector(outs[k * n:(k + 1) * n], trials, cals[k * n], use_res)
             for k in range(len(STEP) + 1)]
        return V[0], np.array([(V[k + 1] - V[0]) / STEP[k] for k in range(len(STEP))]).T

    cache = {}

    def get(x):
        k = tuple(x)
        if k not in cache:
            cache[k] = both(np.array(x))
            if log:
                print(np.round(x, 4), "SSQ", round(float(cache[k][0] @ cache[k][0]), 2), flush=True)
        return cache[k]

    s = least_squares(lambda x: get(x)[0], x0, jac=lambda x: get(x)[1], x_scale=[.1, .1, .1, .1, 1000], xtol=1e-5, ftol=1e-6)
    J = s.jac
    dof = len(s.fun) - len(x0)
    s2 = max(1.0, float(s.fun @ s.fun) / dof)
    return s.x, np.linalg.inv(J.T @ J) * s2, float(s.fun @ s.fun), dof


if __name__ == "__main__":
    tr = load()
    x, cov, ssq, dof = fit(tr, log=True)
    print("dof", dof, "ssq", ssq)
    for n, a, s in zip(NAMES, x, np.sqrt(np.diag(cov))):
        print(f"{n:7s} {a:10.4f} +/- {s:.4f}")
    with open(os.path.join(dm._here, "calibration.json"), "w") as f:
        json.dump(dict(best=cal_of(x), names=NAMES, cov=cov.tolist(), ssq=ssq, dof=dof), f, indent=1)
