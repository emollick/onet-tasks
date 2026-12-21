# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## model/calibrate.py

[Open the file](output/model/calibrate.py) · Python code, 3 KB

```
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
```

## model/calibration.json

[Open the file](output/model/calibration.json) · JSON data, 1 KB

```
{
 "best": {
  "f_h": 0.830197101214686,
  "n_fan": 0.7523136892900576,
  "f_k": 1.04878386326689,
  "lnD60": -0.21230588416226742,
  "EcR": -2665.649361336401
 },
 "names": [
  "f_h",
  "n_fan",
  "f_k",
  "lnD60",
  "EcR"
 ],
 "cov": [
  [
   8.78950723103564e-05,
   0.0002436036406045788,
   -7.05556793816484e-05,
   -7.324592076276436e-06,
   0.007396942612297269
  ],
  [
   0.0002436036406045788,
   0.007502483204019604,
   0.000747276897241717,
   -5.419200061967176e-06,
   -0.057311333340074655
  ],
  [
   -7.055567938164845e-05,
   0.0007472768972417173,
   0.06035401084165741,
   -0.0004464731501647682,
   3.0197856345697174
  ],
  [
   -7.324592076276435e-06,
   -5.419200061967179e-06,
   -0.00044647315016476844,
   3.174178792356163e-05,
   0.01231647523713819
  ],
  [
   0.007396942612297264,
   -0.057311333340074655,
   3.0197856345697174,
   0.0123164752371382,
   1002.8340207955451
  ]
 ],
 "ssq": 17.622564825389553,
 "dof": 177
}
```

## model/cases.csv

[Open the file](output/model/cases.csv) · CSV table, 1 KB

| name | dry\_coat\_gsm | solids\_wt\_frac | speed\_m\_min | base\_um | coated\_width\_m | air1\_C | air2\_C | air3\_C | air4\_C | air5\_C | exh1\_acfm | exh2\_acfm | exh3\_acfm | exh4\_acfm | exh5\_acfm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PF-2240 draft recipe 36 m/min target coating | 25.0 | 0.32 | 36 | 178 | 1.524 | 45 | 60 | 80 | 95 | 95 | 1900 | 1600 | 1500 | 1450 | 1400 |
| PF-2240 draft recipe 36 m/min worst in-spec coating | 26.2 | 0.31 | 36 | 178 | 1.524 | 45 | 60 | 80 | 95 | 95 | 1900 | 1600 | 1500 | 1450 | 1400 |
| PF-2240 recommended 24 m/min target coating | 25.0 | 0.32 | 24 | 178 | 1.524 | 59 | 78 | 82 | 99 | 99 | 2750 | 1950 | 1200 | 1000 | 1000 |
| PF-2240 recommended 24 m/min worst in-spec coating | 26.2 | 0.31 | 24 | 178 | 1.524 | 59 | 78 | 82 | 99 | 99 | 2750 | 1950 | 1200 | 1000 | 1000 |
| PF-2240 recommended recipe 25 m/min worst in-spec coating | 26.2 | 0.31 | 25 | 178 | 1.524 | 59 | 78 | 82 | 99 | 99 | 2750 | 1950 | 1200 | 1000 | 1000 |
| PF-2240 36 m/min with 40 ft sixth zone and more exhaust target coating | 25.0 | 0.32 | 36 | 178 | 1.524 | 59 | 78 | 78 | 88 | 99 | 3150 | 2230 | 1500 | 1120 | 1050 |

… (more columns in the original file)

## model/data/L4\_historian\_2026-03-17\_18.csv

[Open the file](output/model/data/L4_historian_2026-03-17_18.csv) · CSV table, 95 KB

| Timestamp | L4\_LINE\_SPD | L4\_COAT\_WET | L4\_Z1\_SUP\_TT\_PV | L4\_Z1\_SUP\_TT\_SP | L4\_Z1\_SUP\_FAN\_PCT | L4\_Z1\_EXH\_FLOW | L4\_Z1\_IR\_A | L4\_Z1\_IR\_B | L4\_Z2\_SUP\_TT\_PV | L4\_Z2\_SUP\_TT\_SP | L4\_Z2\_SUP\_FAN\_PCT | L4\_Z2\_EXH\_FLOW | L4\_Z2\_IR\_A | L4\_Z2\_IR\_B | L4\_Z3\_SUP\_TT\_PV |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 03/17/2026 08:05 | 29.99 | 37.45 | 35.8 | 45 | 100 | 3598 | 21.8 | 31.9 | 40.1 | 55 | 100 | 2853 | 35.7 | 40.5 | 42.5 |
| 03/17/2026 08:06 | 41.95 | 37.41 | 37.7 | 45 | 100 | 3601 | 21.3 | 32.4 | 42.6 | 55 | 100 | 2890 | 36.9 | 42.0 | 46.4 |
| 03/17/2026 08:07 | 46.77 | 37.83 | 38.6 | 45 | 100 | 3657 | 21.8 | 33.0 | 44.9 | 55 | 100 | 2905 | 36.7 | 44.4 | 49.7 |
| 03/17/2026 08:08 | 48.76 | 37.45 | 40.2 | 45 | 100 | 3598 | 22.7 | 33.6 | 46.7 | 55 | 100 | 2901 | 38.6 | 44.4 | 52.1 |
| 03/17/2026 08:09 | 49.46 | 37.38 | 40.7 | 45 | 100 | 3604 | 22.9 | 33.9 | 48.0 | 55 | 100 | 2889 | 38.8 | 46.7 | 54.3 |
| 03/17/2026 08:10 | 49.78 | 37.42 | 41.3 | 45 | 100 | 3532 | 23.7 | 34.6 | 49.2 | 55 | 100 | 2910 | 40.2 | 48.0 | 56.2 |
| 03/17/2026 08:11 | 49.93 | 37.34 | 41.8 | 45 | 100 | 3616 | 23.1 | 35.6 | 49.9 | 55 | 100 | 2962 | 40.0 | 48.0 | 57.6 |
| 03/17/2026 08:12 | 50.01 | 37.53 | 42.6 | 45 | 100 | 3592 | 22.9 | 35.1 | 50.9 | 55 | 100 | 2890 | 41.2 | 50.3 | 58.8 |
| 03/17/2026 08:13 | 49.96 | 37.52 | 43.0 | 45 | 100 | 3584 | 23.1 | 36.4 | 51.4 | 55 | 100 | 2914 | 42.3 | 50.1 | 59.9 |
| 03/17/2026 08:14 | 49.9 | 37.56 | 43.4 | 45 | 100 | 3530 | 23.9 | 36.0 | 52.3 | 55 | 100 | 2869 | 42.0 | 51.4 | 60.8 |
| 03/17/2026 08:15 | 49.98 | 37.68 | 43.6 | 45 | 100 | 3603 | 23.6 | 37.0 | 52.8 | 55 | 100 | 2896 | 42.4 | 52.0 | 61.5 |
| 03/17/2026 08:16 | 50.0 | 37.19 | 43.7 | 45 | 100 | 3631 | 23.8 | 36.8 | 53.1 | 55 | 100 | 2960 | 42.9 | 51.7 | 62.1 |
| 03/17/2026 08:17 | 49.83 | 37.71 | 44.1 | 45 | 100 | 3586 | 22.6 | 37.5 | 53.3 | 55 | 100 | 2981 | 43.5 | 52.7 | 62.6 |
| 03/17/2026 08:18 | 49.91 | 37.48 | 44.3 | 45 | 100 | 3594 | 23.5 | 37.2 | 53.6 | 55 | 100 | 2960 | 43.4 | 52.9 | 63.1 |
| 03/17/2026 08:19 | 50.0 | 37.6 | 44.3 | 45 | 100 | 3588 | 23.5 | 36.2 | 54.0 | 55 | 100 | 2875 | 44.1 | 53.6 | 63.3 |
| 03/17/2026 08:20 | 49.98 | 37.25 | 44.6 | 45 | 100 | 3607 | 23.2 | 38.0 | 53.9 | 55 | 100 | 2913 | 43.5 | 52.9 | 63.7 |
| 03/17/2026 08:21 | 49.95 | 37.63 | 44.4 | 45 | 100 | 3618 | 24.0 | 37.8 | 54.3 | 55 | 100 | 2943 | 43.7 | 53.2 | 63.9 |
| 03/17/2026 08:22 | 49.97 | 37.29 | 44.6 | 45 | 100 | 3653 | 24.6 | 37.2 | 54.5 | 55 | 100 | 2913 | 43.9 | 53.3 | 64.3 |
| 03/17/2026 08:23 | 49.97 | 37.5 | 44.7 | 45 | 100 | 3627 | 23.7 | 37.0 | 54.3 | 55 | 100 | 2935 | 43.9 | 53.1 | 64.0 |
| 03/17/2026 08:24 | 49.98 | 37.45 | 44.8 | 45 | 100 | 3605 | 24.5 | 37.6 | 54.5 | 55 | 100 | 2920 | 43.8 | 52.7 | 64.2 |
| 03/17/2026 08:25 | 49.95 | 37.44 | 44.9 | 45 | 100 | 3634 | 24.8 | 38.3 | 54.5 | 55 | 100 | 2883 | 43.4 | 53.7 | 64.6 |
| 03/17/2026 08:26 | 50.07 | 37.53 | 45.0 | 45 | 100 | 3711 | 24.5 | 38.3 | 54.7 | 55 | 100 | 2873 | 44.7 | 53.4 | 64.4 |
| 03/17/2026 08:27 | 50.03 | 37.5 | 44.7 | 45 | 100 | 3635 | 24.7 | 37.3 | 54.8 | 55 | 100 | 2902 | 43.2 | 53.5 | 64.7 |
| 03/17/2026 08:28 | 50.0 | 37.41 | 44.7 | 45 | 100 | 3579 | 23.6 | 37.1 | 54.8 | 55 | 100 | 2876 | 44.0 | 55.2 | 64.9 |
| 03/17/2026 08:29 | 50.01 | 37.58 | 44.8 | 45 | 100 | 3613 | 24.2 | 36.7 | 54.8 | 55 | 100 | 2890 | 43.9 | 53.8 | 65.0 |
| 03/17/2026 08:30 | 50.03 | 37.59 | 45.0 | 45 | 100 | 3647 | 23.8 | 38.9 | 54.8 | 55 | 100 | 2862 | 44.5 | 53.7 | 64.7 |
| 03/17/2026 08:31 | 50.07 | 37.48 | 44.8 | 45 | 100 | 3584 | 24.1 | 38.2 | 54.7 | 55 | 100 | 2859 | 44.5 | 53.7 | 64.7 |
| 03/17/2026 08:32 | 50.1 | 37.54 | 45.1 | 45 | 100 | 3575 | 23.7 | 37.9 | 54.9 | 55 | 100 | 2858 | 45.6 | 53.6 | 65.0 |
| 03/17/2026 08:33 | 49.98 | 37.51 | 44.9 | 45 | 100 | 3607 | 24.0 | 37.7 | 55.2 | 55 | 100 | 2882 | 43.8 | 53.4 | 65.0 |
| 03/17/2026 08:34 | 50.01 | 37.6 | 44.9 | 45 | 100 | 3586 | 23.5 | 37.1 | 54.9 | 55 | 100 | 2893 | 44.1 | 53.5 | 64.8 |
| 03/17/2026 08:35 | 50.0 | 37.43 | 45.3 | 45 | 100 | 3576 | 24.2 | 38.2 | 54.9 | 55 | 100 | 2934 | 44.0 | 53.7 | 65.1 |
| 03/17/2026 08:36 | 49.99 | 37.32 | 45.0 | 45 | 100 | 3622 | 23.7 | 37.4 | 55.2 | 55 | 100 | 2864 | 43.8 | 54.0 | 64.9 |
| 03/17/2026 08:37 | 49.97 | 37.47 | 45.0 | 45 | 100 | 3632 | 23.9 | 37.4 | 54.8 | 55 | 100 | 2920 | 43.8 | 53.6 | 64.9 |
| 03/17/2026 08:38 | 49.99 | 37.45 | 44.9 | 45 | 100 | 3603 | 23.8 | 38.0 | 54.9 | 55 | 100 | 2841 | 44.2 | 53.7 | 65.0 |
| 03/17/2026 08:39 | 50.1 | 37.57 | 45.1 | 45 | 100 | 3667 | 24.7 | 37.3 | 54.8 | 55 | 100 | 2912 | 44.2 | 53.4 | 64.9 |
| 03/17/2026 08:40 | 49.97 | 37.25 | 45.1 | 45 | 100 | 3645 | 24.7 | 38.7 | 54.8 | 55 | 100 | 2936 | 44.5 | 54.5 | 65.0 |
| 03/17/2026 08:41 | 50.01 | 37.69 | 44.9 | 45 | 100 | 3553 | 24.5 | 38.5 | 55.1 | 55 | 100 | 2926 | 43.9 | 53.9 | 65.2 |
| 03/17/2026 08:42 | 50.03 | 37.51 | 45.1 | 45 | 100 | 3639 | 25.2 | 38.2 | 55.0 | 55 | 100 | 2904 | 44.7 | 54.3 | 65.0 |
| 03/17/2026 08:43 | 50.1 | 37.62 | 45.0 | 45 | 100 | 3651 | 24.4 | 38.3 | 55.0 | 55 | 100 | 2851 | 43.8 | 54.6 | 65.1 |
| 03/17/2026 08:44 | 49.92 | 37.76 | 44.9 | 45 | 100 | 3575 | 24.6 | 38.0 | 55.2 | 55 | 100 | 2882 | 43.9 | 54.3 | 65.2 |
| 03/17/2026 08:45 | 50.06 | 37.59 | 44.9 | 45 | 100 | 3580 | 23.8 | 37.4 | 55.0 | 55 | 100 | 2852 | 44.6 | 51.9 | 64.8 |
| 03/17/2026 08:46 | 49.84 | 37.46 | 45.1 | 45 | 100 | 3524 | 23.8 | 37.4 | 55.1 | 55 | 100 | 2880 | 44.8 | 53.8 | 65.0 |
| 03/17/2026 08:47 | 49.95 | 37.36 | 45.0 | 45 | 100 | 3585 | 24.4 | 37.7 | 54.9 | 55 | 100 | 2895 | 44.3 | 54.4 | 64.9 |
| 03/17/2026 08:48 | 49.97 | 37.59 | 45.2 | 45 | 100 | 3653 | 24.4 | 38.6 | 54.9 | 55 | 100 | 2895 | 44.2 | 53.4 | 64.9 |
| 03/17/2026 08:49 | 50.04 | 37.81 | 45.0 | 45 | 100 | 3623 | 24.2 | 38.3 | 54.9 | 55 | 100 | 2904 | 44.2 | 54.4 | 64.9 |
| 03/17/2026 08:50 | 50.08 | 37.51 | 45.1 | 45 | 100 | 3540 | 24.2 | 37.6 | 55.0 | 55 | 100 | 2885 | 44.0 | 54.0 | 64.9 |
| 03/17/2026 08:51 | 50.0 | 37.23 | 45.1 | 45 | 100 | 3581 | 24.1 | 37.9 | 55.0 | 55 | 100 | 2869 | 43.3 | 54.0 | 65.1 |
| 03/17/2026 08:52 | 50.0 | 37.44 | 45.0 | 45 | 100 | 3577 | 24.1 | 38.0 | 55.0 | 55 | 100 | 2930 | 44.3 | 54.7 | 64.9 |
| 03/17/2026 08:53 | 50.06 | 37.41 | 45.0 | 45 | 100 | 3630 | 24.2 | 38.4 | 54.9 | 55 | 100 | 2893 | 44.0 | 53.4 | 65.2 |
| 03/17/2026 08:54 | 50.02 | 37.55 | 45.0 | 45 | 100 | 3606 | 24.3 | 38.2 | 54.8 | 55 | 100 | 2893 | 43.8 | 53.1 | 64.9 |
| 03/17/2026 08:55 | 49.97 | 37.42 | 45.1 | 45 | 100 | 3576 | 23.8 | 39.1 | 55.0 | 55 | 100 | 2911 | 44.6 | 54.5 | 65.0 |
| 03/17/2026 08:56 | 49.93 | 37.44 | 44.9 | 45 | 100 | 3513 | 24.9 | 37.4 | 55.0 | 55 | 100 | 2913 | 44.9 | 53.6 | 64.9 |
| 03/17/2026 08:57 | 50.03 | 37.51 | 45.1 | 45 | 100 | 3545 | 24.6 | 38.2 | 55.0 | 55 | 100 | 2955 | 44.4 | 53.5 | 64.8 |
| 03/17/2026 08:58 | 50.01 | 37.4 | 44.9 | 45 | 100 | 3581 | 24.1 | 37.5 | 55.0 | 55 | 100 | 2979 | 43.0 | 54.5 | 65.0 |
| 03/17/2026 08:59 | 49.99 | 37.71 | 44.9 | 45 | 100 | 3601 | 23.0 | 37.6 | 55.2 | 55 | 100 | 2860 | 44.1 | 54.3 | 65.2 |
| 03/17/2026 09:00 | 50.15 | 37.42 | 44.8 | 45 | 100 | 3576 | 24.4 | 37.8 | 55.1 | 55 | 100 | 2953 | 43.8 | 54.0 | 64.9 |
| 03/17/2026 09:01 | 49.99 | 37.41 | 45.0 | 45 | 100 | 3625 | 23.4 | 38.5 | 54.9 | 55 | 100 | 2914 | 44.3 | 53.0 | 65.2 |
| 03/17/2026 09:02 | 50.01 | 37.28 | 44.9 | 45 | 100 | 3534 | 23.9 | 38.8 | 55.1 | 55 | 100 | 2928 | 43.7 | 53.9 | 64.8 |
| 03/17/2026 09:03 | 50.01 | 37.48 | 44.9 | 45 | 100 | 3576 | 24.7 | 38.5 | 55.0 | 55 | 100 | 2918 | 43.5 | 52.0 | 65.0 |

… (483 more rows and more columns in the original file)

## model/data/TR-26-07\_Line4\_drying\_trials.xlsx

[Open the file](output/model/data/TR-26-07_Line4_drying_trials.xlsx) · Excel workbook, 9 KB

**Sheet: Runs**

| TR-26-07  Line 4 drying trials, PF-2215 coating solids on 5 mil (127 um) base |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trial lead: L. Jackson      Process: M. King      Lab: A. Powell      17-18 March 2026      Coated width 60 in (1.524 m) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Start | End | Sample pulled | Batch | Batch solids, wt frac | Target dry coat, g/m2 | Wet coat set, g/m2 | Speed set, m/min | Z1 air SP, C | Z2 air SP, C | Z3 air SP, C | Z4 air SP, C | Z5 air SP, C | Z1-Z2 supply fans, % |
| T01 | 2026-03-17 | 08:05 | 09:05 | 09:01 | MX-26-0311 | 0.3221 | 12 | 37.5 | 50 | 45 | 55 | 65 | 74 | 74 | 100 |
| T02 | 2026-03-17 | 09:06 | 09:48 | 09:44 | MX-26-0311 | 0.3221 | 12 | 37.5 | 60 | 45 | 55 | 70 | 82 | 82 | 100 |
| T03 | 2026-03-17 | 09:49 | 10:28 | 10:24 | MX-26-0311 | 0.3221 | 12 | 37.5 | 70 | 50 | 65 | 80 | 90 | 92 | 100 |
| T04 | 2026-03-17 | 10:29 | 11:06 | 11:02 | MX-26-0311 | 0.3221 | 16 | 50 | 40 | 45 | 55 | 70 | 80 | 80 | 100 |
| T05 | 2026-03-17 | 11:29 | 12:11 | 12:07 | MX-26-0313 | 0.3168 | 16 | 50 | 50 | 45 | 60 | 80 | 90 | 90 | 100 |
| T06 | 2026-03-17 | 12:12 | 12:50 | 12:46 | MX-26-0313 | 0.3168 | 16 | 50 | 58 | 50 | 70 | 86 | 95 | 95 | 100 |
| T07 | 2026-03-17 | 12:51 | 13:28 | 13:24 | MX-26-0313 | 0.3168 | 20 | 62.5 | 26 | 40 | 50 | 65 | 76 | 76 | 100 |
| T08 | 2026-03-18 | 08:20 | 09:17 | 09:13 | MX-26-0313 | 0.3168 | 20 | 62.5 | 33 | 45 | 60 | 75 | 88 | 88 | 100 |
| T09 | 2026-03-18 | 09:18 | 09:55 | 09:51 | MX-26-0317 | 0.3247 | 20 | 62.5 | 40 | 50 | 70 | 94 | 96 | 96 | 100 |
| T10 | 2026-03-18 | 09:56 | 10:39 | 10:35 | MX-26-0317 | 0.3247 | 20 | 62.5 | 45 | 55 | 72 | 84 | 94 | 95 | 100 |
| T11 | 2026-03-18 | 10:40 | 11:19 | 11:15 | MX-26-0317 | 0.3247 | 16 | 50 | 45 | 45 | 60 | 78 | 88 | 85 | 65 |
| T12 | 2026-03-18 | 11:20 | 11:57 | 11:53 | MX-26-0317 | 0.3247 | 22 | 68.8 | 38 | 50 | 68 | 88 | 95 | 95 | 100 |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. All exhaust dampers left in the positions set on the morning of 17 March for both days. Line 2 was down for its oxidizer tie-in, so Line 4 had the extra exhaust. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Trials run under deviation D-26-031: analyzer zones allowed to 50% LFL for the two days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Samples are full-width strips cut at the rewinder after the chill roll, sealed in foil within 30 s. Product is PF-2215 coating solids, same binder, filler and ratio as PF-2240. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Coating room 23 C both days. Web enters Zone 1 directly below the die, 14 in from the coating bead. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Residual MEK**

| Headspace GC, method QL-118. MEK retained in coating, mg per m2 of web. Reporting limit 20 mg/m2. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lab ID | Run | Drive side | Centre | Operator side | Dry coat by punch, g/m2 | Reported | Analyst |
| QL-26-1184 | T01 | 63 | 66 | 65 | 12 | 2026-03-18 | AP/RT |
| QL-26-1187 | T02 | 52 | 52 | 57 | 12.2 | 2026-03-18 | AP |
| QL-26-1190 | T03 | 28 | 31 | 30 | 12.1 | 2026-03-18 | AP |
| QL-26-1193 | T04 | 128 | 121 | 133 | 16.1 | 2026-03-18 | AP/RT |
| QL-26-1196 | T05 | 98 | 93 | 91 | 15.8 | 2026-03-18 | AP |
| QL-26-1199 | T06 | 121 | 126 | 125 | 15.9 | 2026-03-18 | AP |
| QL-26-1202 | T07 | 255 | 258 | 259 | 19.8 | 2026-03-18 | AP/RT |
| QL-26-1216 | T08 | 157 | 165 | 155 | 19.8 | 2026-03-19 | AP |
| QL-26-1219 | T09 | 161 | 158 | 155 | 20.3 | 2026-03-19 | AP |
| QL-26-1222 | T10 | 314 | 276 | 300 | 20.3 | 2026-03-19 | AP/RT |
| QL-26-1225 | T11 | 109 | 113 | 116 | 16.3 | 2026-03-19 | AP |
| QL-26-1228 | T12 | 306 | 340 | 339 | 22.2 | 2026-03-19 | AP |

## model/dryer\_model.py

[Open the file](output/model/dryer_model.py) · Python code, 14 KB

```
"""
Line 4 coating dryer model.

Follows one square metre of web through the five zones (or more) and predicts web
temperature, MEK profile through the coating, residual MEK, zone exhaust
concentration and the blister index.

Physics
-------
  * Coating: one-dimensional diffusion of MEK through a shrinking film, written in
    solids-mass coordinates so that the grid moves with the film:
        du/dt = d/dm ( D * c2^2 * du/dm )      u  = kg MEK / kg solids
                                               c2 = kg solids / m3 of film
    D is the Vrentas-Duda free-volume correlation of RDM-26-011 multiplied by a
    calibrated temperature correction (see CALIBRATION below).
  * Coating surface: Flory-Huggins equilibrium, gas-film mass transfer from the
    heat-transfer coefficient by the Chilton-Colburn analogy.
  * Web: lumped temperature, heated from both sides, cooled by evaporation.
  * Zone air: well mixed. Exhaust composition = zone air composition.

All quantities inside this file are SI. Plant units are converted in Case.
Calibrated constants are read from calibration.json (written by calibrate.py).
"""
import json
import os
from dataclasses import dataclass, field, replace
from typing import List, Optional

import numpy as np
from scipy.linalg.lapack import dgtsv

R = 8.314462
FT = 0.3048
CFM = FT**3 / 60.0                     # ft3/min -> m3/s
BTU = 5.678263                         # BTU/(h ft2 F) -> W/(m2 K)
P_STD, T_STD = 101325.0, 294.2611      # 14.696 psia, 70 F (EE-26-019)

# ---- Site (L4-DRY-001) -----------------------------------------------------
ELEVATION_FT = 1310.0
P_SITE = P_STD * (1 - 2.25577e-5 * ELEVATION_FT * FT) ** 5.25588   # Pa

# ---- Materials (RDM-26-011) ------------------------------------------------
M1, RHO1, CP1, HVAP = 0.07211, 805.0, 2250.0, 455e3     # MEK
RHO2, CP2 = 1150.0, 1700.0                              # dry coating solids
RHOB, CPB = 1390.0, 1250.0                              # polyester base
CHI = 0.40
D0, V1S, V2S, XI = 4.29e-4, 0.917, 0.850, 0.60
K11, K21T, K12, K22T = 1.10e-3, -92.0, 5.10e-4, -233.0
LFL = 0.014                                             # mole fraction (EE-26-019)

# ---- Gas film (literature values; scaled by calibrated f_k) ----------------
CP_AIR_MOLAR = 29.2                                     # J/(mol K)
LEWIS = 2.4                                             # MEK in air

# ---- Dryer (L4-DRY-001 Rev. 6) ---------------------------------------------
ZONE_FT = [20.0, 25.0, 25.0, 25.0, 30.0]
H_MFR = [13.2, 15.5, 16.9, 16.9, 16.2]                  # BTU/(h ft2 F), 100% fan
LFL_LIMIT = [40.0, 40.0, 40.0, 25.0, 25.0]              # % LFL, recipe limits
DAMPER_MIN = [950.0] * 5                                # acfm
DAMPER_MAX = [3800.0, 3000.0, 2200.0, 1800.0, 1800.0]   # acfm
PORT_A_FT, PORT_B_FT = 3.0, 1.0                         # after entry / before exit

# ---- Calibration -----------------------------------------------------------
_here = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CAL = dict(f_h=1.0, n_fan=0.7, f_k=1.0, lnD60=0.0, EcR=0.0)


def load_calibration(path=None):
    path = path or os.path.join(_here, "calibration.json")
    cal = dict(DEFAULT_CAL)
    if os.path.exists(path):
        with open(path) as f:
            cal.update(json.load(f)["best"])
    return cal


@dataclass
class Case:
    """One operating condition, in plant units."""
    dry_gsm: float                     # dry coat weight, g/m2
    solids: float                      # weight fraction solids at the die
    speed: float                       # m/min
    air_C: List[float]                 # supply air temperature by zone
    exh_acfm: List[float]              # exhaust by zone, actual ft3/min at duct temperature
    fan_pct: Optional[List[float]] = None    # default 100 in every zone
    base_um: float = 178.0             # base thickness
    width_m: float = 1.524             # coated width
    web_in_C: float = 23.0
    zone_ft: List[float] = field(default_factory=lambda: list(ZONE_FT))
    h_mfr: List[float] = field(default_factory=lambda: list(H_MFR))
    name: str = ""

    def __post_init__(self):
        if self.fan_pct is None:
            self.fan_pct = [100.0] * len(self.zone_ft)
        n = len(self.zone_ft)
        for k in ("air_C", "exh_acfm", "fan_pct", "h_mfr"):
            if len(getattr(self, k)) != n:
                raise ValueError(f"{k} needs {n} values, one per zone")
        if not 0.05 < self.solids < 0.95:
            raise ValueError("solids is a weight fraction, e.g. 0.32")

    def but(self, **kw):
        return replace(self, **kw)


def acfm_to_scfm(q, t_C):
    return q * (T_STD / (t_C + 273.15)) * (P_SITE / P_STD)


def scfm_to_acfm(q, t_C):
    return q / ((T_STD / (t_C + 273.15)) * (P_SITE / P_STD))


def psat(T):
    """MEK vapour pressure, Pa; T in K."""
    return 133.322 * 10 ** (7.06356 - 1261.339 / (T - 273.15 + 221.969))


def activity(u):
    """Flory-Huggins activity of MEK; u = kg MEK / kg solids."""
    u = np.maximum(u, 0.0)
    v1 = u / RHO1
    phi = v1 / (v1 + 1 / RHO2)
    q = 1 - phi
    return phi * np.exp(q + CHI * q * q)


def diffusivity_corr(u, T):
    """Vrentas-Duda correlation exactly as published in RDM-26-011, m2/s."""
    u = np.maximum(u, 0.0)
    w1 = u / (1 + u)
    w2 = 1 - w1
    v1 = u / RHO1
    phi = v1 / (v1 + 1 / RHO2)
    vfh = w1 * K11 * (K21T + T) + w2 * K12 * (K22T + T)
    d1 = D0 * np.exp(-(w1 * V1S + w2 * XI * V2S) / vfh)
    return 1e-4 * d1 * (1 - phi) ** 2 * (1 - 2 * CHI * phi)


def _grid(n, total, r=1.18):
    """Node positions in solids-mass coordinate, fine at the drying surface (m=0)."""
    d = r ** np.arange(n - 1)
    return np.concatenate([[0], np.cumsum(d)]) / d.sum() * total


def _time_fractions(n, r=1.05):
    """Step ends within a zone, as fractions; short steps after the zone entry."""
    d = r ** np.arange(n)
    return np.concatenate([[0], np.cumsum(d)]) / d.sum()


def simulate_many(cases, cals=None, nodes=30, steps=60):
    """
    Run a list of cases (all with the same number of zones) together.

    cals: None (use calibration.json), one dict for all cases, or a list of dicts.
    Integration is by a two-stage, second-order, L-stable implicit Runge-Kutta method with
    Newton iteration. The cases are stacked into one tridiagonal system for speed.
    """
    B = len(cases)
    if cals is None:
        cals = load_calibration()
    if isinstance(cals, dict):
        cals = [cals] * B
    nz = len(cases[0].zone_ft)
    if any(len(c.zone_ft) != nz for c in cases):
        raise ValueError("all cases in one call need the same number of zones")
    col = lambda f: np.array([f(c) for c in cases], float)
    cp = lambda k: np.array([c[k] for c in cals], float)
    f_h, n_fan, f_k, lnD60, EcR = (cp(k) for k in
                                   ("f_h", "n_fan", "f_k", "lnD60", "EcR"))
    N = nodes
    ms = col(lambda c: c.dry_gsm) * 1e-3
    xi = _grid(N, 1.0)
    dm = np.diff(xi)[None, :] * ms[:, None]
    w = np.empty(N)
    w[0], w[-1] = np.diff(xi)[0] / 2, np.diff(xi)[-1] / 2
    w[1:-1] = (np.diff(xi)[1:] + np.diff(xi)[:-1]) / 2
    cv = w[None, :] * ms[:, None]
    cap_dry = RHOB * CPB * col(lambda c: c.base_um) * 1e-6 + ms * CP2
    v = col(lambda c: c.speed) / 60.0
    area = v * col(lambda c: c.width_m)                          # m2/s of coated web

    def gfun(u, T):
        c2 = 1 / (u / RHO1 + 1 / RHO2)
        fac = np.exp(lnD60 - EcR * (1 / T - 1 / 333.15))
        return diffusivity_corr(u, T[:, None]) * fac[:, None] * c2 * c2

    def flux(u0, T, yb, kmol):
        ys = activity(u0) * psat(T) / P_SITE
        # log-mean (Stefan flow) driving force, continued linearly above ys = 0.9
        lg = np.where(ys < 0.9, -np.log(1 - np.minimum(ys, 0.9)),
                      2.302585 + 10 * (ys - 0.9))
        return M1 * kmol * (np.log(1 - yb) + lg)

    def stage(bu, bT, a, u, T, h, Ta, yb, kmol):
        """Solve u = bu + a*f(u,T), T = bT + a*fT(u,T) by Newton iteration."""
        for it in range(10):
            eu = 1e-6 * np.maximum(u, 1e-4)
            g = gfun(u, T)
            gp = (gfun(u + eu, T) - g) / eu
            du = u[:, 1:] - u[:, :-1]
            gm = 0.5 * (g[:, 1:] + g[:, :-1]) / dm
            f = gm * du                                          # toward the surface
            fl = -gm + 0.5 * gp[:, :-1] * du / dm                # d f / d u_i
            fr = gm + 0.5 * gp[:, 1:] * du / dm                  # d f / d u_i+1
            j = flux(u[:, 0], T, yb, kmol)
            ju = (flux(u[:, 0] + eu[:, 0], T, yb, kmol) - j) / eu[:, 0]
            jT = (flux(u[:, 0], T + 1e-3, yb, kmol) - j) / 1e-3
            C = cap_dry + CP1 * (cv * u).sum(1)
            # temperature equation, linear in dT and du0
            rT = C * (bT - T) + a * (2 * h * (Ta - T) - HVAP * j)
            kT = C + a * (2 * h + HVAP * jT)
            # species equations
            r = cv * (bu - u)
            r[:, :-1] += a[:, None] * f
            r[:, 1:] -= a[:, None] * f
            r[:, 0] -= a * (j + jT * rT / kT)
            d = cv.copy()
            d[:, :-1] -= a[:, None] * fl
            d[:, 1:] += a[:, None] * fr
            d[:, 0] += a * (ju - jT * a * HVAP * ju / kT)
            up = np.zeros_like(d); lo = np.zeros_like(d)
            up[:, :-1] = -a[:, None] * fr
            lo[:, 1:] = a[:, None] * fl
            x = dgtsv(lo.ravel()[1:], d.ravel(), up.ravel()[:-1], r.ravel())[3]
            x = x.reshape(B, N)
            dT = (rT - a * HVAP * ju * x[:, 0]) / kT
            u = np.maximum(u + x, 0.1 * u)                       # damped
            T = T + np.clip(dT, -8, 8)
            if np.abs(x).max() < 1e-7 and np.abs(dT).max() < 1e-5:
                return u, T
        return None

    frac = _time_fractions(steps)
    gam = 1 - 1 / np.sqrt(2)

    def advance(u, T, dt, args, depth=0):
        """One time step; halves itself if the Newton iteration fails."""
        a = gam * dt
        s1 = stage(u, T, a, u, T, *args)
        if s1 is not None:
            bu = u + (1 - gam) / gam * (s1[0] - u)
            bT = T + (1 - gam) / gam * (s1[1] - T)
            s2 = stage(bu, bT, a, s1[0], s1[1], *args)
            if s2 is not None:
                return s2
        if depth > 8:
            raise RuntimeError("time step failed; check the inputs of the cases")
        u, T = advance(u, T, dt / 2, args, depth + 1)
        return advance(u, T, dt / 2, args, depth + 1)

    def march(u, T, L, h, Ta, yb, kmol):
        us, Ts = [u], [T]
        tz = L / v
        for k in range(steps):
            dt = tz * (frac[k + 1] - frac[k])
            u, T = advance(u, T, dt, (h, Ta, yb, kmol))
            us.append(u); Ts.append(T)
        return np.array(us), np.array(Ts)

    solids = col(lambda c: c.solids)
    u = np.repeat(((1 - solids) / solids)[:, None], N, axis=1)
    T = col(lambda c: c.web_in_C) + 273.15
    outs = [dict(case=c, portA=[], portB=[], lfl_pct=[], evap_g_s=[], h_W=[],
                 mek_exit_gsm=[], web_exit_C=[], blister_by_zone=[],
                 web_max_by_zone=[]) for c in cases]
    acc = [dict(x=[], T=[], mek=[], bl=[]) for _ in cases]
    x0 = np.zeros(B)
    yb = np.full(B, 0.005)
    for z in range(nz):
        L = col(lambda c: c.zone_ft[z]) * FT
        Ta = col(lambda c: c.air_C[z]) + 273.15
        h = f_h * col(lambda c: c.h_mfr[z]) * BTU * (
            col(lambda c: c.fan_pct[z]) / 100) ** n_fan
        kmol = f_k * h / (CP_AIR_MOLAR * LEWIS ** (2 / 3))       # mol/(m2 s)
        n_exh = P_SITE * col(lambda c: c.exh_acfm[z]) * CFM / (R * Ta)   # mol/s
        before = (cv * u).sum(1)

        # zone air balance: find the zone concentration that the evaporation supports
        a = yb.copy()
        for it in range(8):
            us, Ts = march(u, T, L, h, Ta, a, kmol)
            fa = (before - (cv * us[-1]).sum(1)) * area / M1 / n_exh - a
            if np.abs(fa).max() < 2e-6:
                break
            if it == 0:
                new = a + fa
            else:
                den = fa - fo
                slope = np.where(np.abs(den) > 1e-14, (a - ao) / np.where(
                    np.abs(den) > 1e-14, den, 1.0), -1.0)
                new = a - fa * np.clip(slope, -1.5, -0.05)
            ao, fo = a, fa
            a = np.clip(new, 0.0, 0.25)
        yb = a
        mek = (us * cv[None]).sum(2)                             # time, case
        bl = (activity(us) * psat(Ts)[:, :, None] / P_SITE).max(axis=2)
        for i in range(B):
            xs = frac * L[i]
            t_i = Ts[:, i] - 273.15
            o = outs[i]
            ev = (mek[0, i] - mek[-1, i]) * area[i]
            o["portA"].append(float(np.interp(PORT_A_FT * FT, xs, t_i)))
            o["portB"].append(float(np.interp(L[i] - PORT_B_FT * FT, xs, t_i)))
            o["evap_g_s"].append(1e3 * ev)
            o["lfl_pct"].append(100 * ev / M1 / n_exh[i] / LFL)
            o["h_W"].append(h[i])
            o["mek_exit_gsm"].append(1e3 * mek[-1, i])
            o["web_exit_C"].append(t_i[-1])
            o["blister_by_zone"].append(float(bl[:, i].max()))
            o["web_max_by_zone"].append(float(t_i.max()))
            q = acc[i]
            q["x"].append(x0[i] + xs); q["T"].append(t_i)
            q["mek"].append(1e3 * mek[:, i]); q["bl"].append(bl[:, i])
        u, T = us[-1], Ts[-1]
        x0 = x0 + L
    for i, (o, q, c) in enumerate(zip(outs, acc, cases)):
        o["x_m"] = np.concatenate(q["x"])
        o["web_C"] = np.concatenate(q["T"])
        o["mek_gsm"] = np.concatenate(q["mek"])
        o["blister_profile"] = np.concatenate(q["bl"])
        o["residual_mg"] = 1e3 * o["mek_exit_gsm"][-1]
        o["blister"] = max(o["blister_by_zone"])
        o["web_max_C"] = max(o["web_max_by_zone"])
        o["exh_scfm"] = [acfm_to_scfm(a, t) for a, t in zip(c.exh_acfm, c.air_C)]
        o["exh_scfm_total"] = float(sum(o["exh_scfm"]))
        o["fed_g_s"] = 1e3 * ms[i] * (1 - solids[i]) / solids[i] * area[i]
    return outs


def simulate(case, cal=None, **kw):
    """Run one case. Returns a dict of results in plant units."""
    return simulate_many([case], cal, **kw)[0]
```

## model/memo\_numbers.json

[Open the file](output/model/memo_numbers.json) · JSON data, 79 KB

```
{
 "fit": {
  "ratio": {
   "T01": 1.0234139396804145,
   "T02": 0.9946038792664176,
   "T03": 1.014611655600531,
   "T04": 1.0192468185305443,
   "T05": 1.0145484978194526,
   "T06": 1.005904805617221,
   "T07": 0.8912202615073243,
   "T08": 1.0012792911225872,
   "T09": 0.9773577711159641,
   "T10": 1.019362931310042,
   "T11": 0.9551749694781586,
   "T12": 0.9967413548090626
  },
  "res_rms_pct": 4.1373137060642105,
  "ir_rms": 0.21249918460931866,
  "ir_max": 0.6089459496580574,
  "lfl_rms": 0.1801170522094217,
  "lfl_max": 0.41886892357332073,
  "cal": {
   "f_h": 0.830197101214686,
   "n_fan": 0.7523136892900576,
   "f_k": 1.04878386326689,
   "lnD60": -0.21230588416226742,
   "EcR": -2665.649361336401
  },
  "blister": {
   "T01": 0.3098403204193997,
   "T02": 0.37828391675248424,
   "T03": 0.5152662270272891,
   "T04": 0.4497409644066021,
   "T05": 0.657634068545964,
   "T06": 0.8272472798786011,
   "T07": 0.4194262926203356,
   "T08": 0.6175175268209965,
   "T09": 1.1322620430424133,
   "T10": 0.9130645932938278,
   "T11": 0.6086393570644866,
   "T12": 1.048245542083718
  },
  "residual": {
   "T01": [
    66.18076809933348,
    64.66666666666667,
    66.0
   ],
   "T02": [
    53.37707485396441,
    53.666666666666664,
    57.0
   ],
   "T03": [
    30.10014578281575,
    29.666666666666668,
    31.0
   ],
   "T04": [
    129.7840948928893,
    127.33333333333333,
    133.0
   ],
   "T05": [
    95.36755879502854,
    94.0,
    98.0
   ],
   "T06": [
    124.73219589653542,
    124.0,
    126.0
   ],
   "T07": [
    229.34068062788475,
    257.3333333333333,
    259.0
   ],
   "T08": [
    159.20340728849138,
    159.0,
    165.0
   ],
   "T09": [
    154.42252783632233,
    158.0,
    161.0
   ],
   "T10": [
    302.4110029553125,
    296.6666666666667,
    314.0
   ],
   "T11": [
    107.61637989453921,
    112.66666666666667,
    116.0
   ],
   "T12": [
    327.2634114956422,
    328.3333333333333,
    340.0
   ]
  }
 },
 "as_supplied": {
  "ratio": {
   "T01": 0.2652777386105762,
   "T02": 0.09708376569203848,
   "T03": 0.013795645788518733,
   "T04": 0.17037714694416936,
   "T05": 0.03573892429519986,
   "T06": 0.025192039762802317,
   "T07": 0.26609484792540883,
   "T08": 0.06170514138969655,
   "T09": 0.008920769631431704,
   "T10": 0.03279408034042452,
   "T11": 0.05998613346267698,
   "T12": 0.02688281320867794
  },
  "res_rms_pct": 287.1183069017299,
  "ir_rms": 1.5458571865803827,
  "ir_max": 3.89368963119783,
  "lfl_rms": 5.74583870711372,
  "lfl_max": 10.748519293447483,
  "cal": {
   "f_h": 1.0,
   "n_fan": 0.7523136892900576,
   "f_k": 1.0,
   "lnD60": 0.0,
   "EcR": 0.0
  },
  "blister": {
   "T01": 0.3459247401486068,
   "T02": 0.41304364659581905,
   "T03": 0.4931674239076075,
   "T04": 0.4777645517104703,
   "T05": 0.6513110454350634,
   "T06": 0.7327436462762323,
   "T07": 0.4659671167433703,
   "T08": 0.6123126362126448,
   "T09": 0.9441366601458371,
   "T10": 0.7965705112353166,
   "T11": 0.6182851941273235,
   "T12": 0.9302744933153121
  },
  "residual": {
   "T01": [
    17.15462709681726,
    64.66666666666667,
    66.0
   ],
   "T02": [
    5.210162092139399,
    53.666666666666664,
    57.0
   ],
   "T03": [
    0.4092708250593891,
    29.666666666666668,
    31.0
   ],
   "T04": [
    21.69469004422423,
    127.33333333333333,
    133.0
   ],
   "T05": [
    3.359458883748787,
    94.0,
    98.0
   ],
   "T06": [
    3.1238129305874875,
    124.0,
    126.0
   ],
   "T07": [
    68.47507419947186,
    257.3333333333333,
    259.0
   ],
   "T08": [
    9.811117480961752,
    159.0,
    165.0
   ],
   "T09": [
    1.4094816017662093,
    158.0,
    161.0
   ],
   "T10": [
    9.728910500992608,
    296.6666666666667,
    314.0
   ],
   "T11": [
    6.758437703461606,
    112.66666666666667,
    116.0
   ],
   "T12": [
    8.82652367018259,
    328.3333333333333,
    340.0
   ]
  }
 },
 "fitted_to_light_coats_only": {
  "ratio": {
   "T01": 1.0155406404714449,
   "T02": 0.9862572090660361,
   "T03": 1.0044888785272497,
   "T04": 1.0114517119210262,
   "T05": 1.0054605402217076,
   "T06": 0.9968206890652128,
   "T07": 0.8850367713839623,
   "T08": 0.9927899185233846,
   "T09": 0.9679134263796573,
   "T10": 1.0108854399239176,
   "T11": 0.9472117854110991,
   "T12": 0.9881537787596013
  },
  "res_rms_pct": 4.317909915057871,
  "ir_rms": 0.21149915868219543,
  "ir_max": 0.6044281507711702,
  "lfl_rms": 0.19649573648842933,
  "lfl_max": 0.45997076557043215,
  "cal": {
   "f_h": 0.8294626652924099,
   "n_fan": 0.7525705616570255,
   "f_k": 1.019838681811309,
   "lnD60": -0.20933744930821033,
   "EcR": -2667.8185526672123
  },
  "blister": {
   "T01": 0.3094043916420389,
   "T02": 0.37737858177154,
   "T03": 0.513922432588789,
   "T04": 0.44868457775210296,
   "T05": 0.6561300084144224,
   "T06": 0.8254255210658048,
   "T07": 0.41852042719702726,
   "T08": 0.616217355650674,
   "T09": 1.1298876261100401,
   "T10": 0.9116857774424909,
   "T11": 0.6073395394874758,
   "T12": 1.046648627903179
  },
  "residual": {
   "T01": [
    65.67162808382011,
    64.66666666666667,
    66.0
   ],
   "T02": [
    52.92913688654394,
    53.666666666666664,
    57.0
   ],
   "T03": [
    29.79983672964174,
    29.666666666666668,
    31.0
   ],
   "T04": [
    128.79151798461066,
    127.33333333333333,
    133.0
   ],
   "T05": [
    94.5132907808405,
    94.0,
    98.0
   ],
   "T06": [
    123.60576544408639,
    124.0,
    126.0
   ],
   "T07": [
    227.7494625028063,
    257.3333333333333,
    259.0
   ],
   "T08": [
    157.85359704521815,
    159.0,
    165.0
   ],
   "T09": [
    152.93032136798584,
    158.0,
    161.0
   ],
   "T10": [
    299.8960138440956,
    296.6666666666667,
    314.0
   ],
   "T11": [
    106.7191944896505,
    112.66666666666667,
    116.0
   ],
   "T12": [
    324.4438240260691,
    328.3333333333333,
    340.0
   ]
  }
 },
 "sorption_trend_only": {
  "ratio": {
   "T01": 0.8928558784013476,
   "T02": 0.8343909668142067,
   "T03": 0.7885700609180629,
   "T04": 0.877985223769103,
   "T05": 0.8225319977503125,
   "T06": 0.8061925444929066,
   "T07": 0.7897767984298016,
   "T08": 0.8296884903899647,
   "T09": 0.7581872451671381,
   "T10": 0.8286752393803991,
   "T11": 0.7914133607803624,
   "T12": 0.8048745998285074
  },
  "res_rms_pct": 19.59994916162198,
  "ir_rms": 0.20938671594041708,
  "ir_max": 0.6091739397985876,
  "lfl_rms": 0.49392416575655246,
  "lfl_max": 1.2749438580790233,
  "cal": {
   "f_h": 0.830197101214686,
   "n_fan": 0.7523136892900576,
   "f_k": 1.04878386326689,
   "lnD60": -0.17107120091945752,
   "EcR": -2556.2741380692314
  },
  "blister": {
   "T01": 0.3073082324927327,
   "T02": 0.37026651281725415,
   "T03": 0.4999006977003283,
   "T04": 0.44025684159716255,
   "T05": 0.6415844883068007,
   "T06": 0.8036487484992985,
   "T07": 0.41254814687770025,
   "T08": 0.6039464283011334,
   "T09": 1.0985976653859646,
   "T10": 0.8928925927698047,
   "T11": 0.5952794277153767,
   "T12": 1.0257916318677893
  },
  "residual": {
   "T01": [
    57.73801346995381,
    64.66666666666667,
    66.0
   ],
   "T02": [
    44.77898188569576,
    53.666666666666664,
    57.0
   ],
   "T03": [
    23.3942451405692,
    29.666666666666668,
    31.0
   ],
   "T04": [
    111.79678515993245,
    127.33333333333333,
    133.0
   ],
   "T05": [
    77.31800778852937,
    94.0,
    98.0
   ],
   "T06": [
    99.96787551712042,
    124.0,
    126.0
   ],
   "T07": [
    203.23589612926895,
    257.3333333333333,
    259.0
   ],
   "T08": [
    131.92046997200438,
    159.0,
    165.0
   ],
   "T09": [
    119.79358473640782,
    158.0,
    161.0
   ],
   "T10": [
    245.84032101618507,
    296.6666666666667,
    314.0
   ],
   "T11": [
    89.1659053145875,
    112.66666666666667,
    116.0
   ],
   "T12": [
    264.26716027702656,
    328.3333333333333,
    340.0
   ]
  }
 },
 "draft36_nominal": {
  "speed": 36,
  "air": [
   45,
   60,
   80,
   95,
   95
  ],
  "exh": [
   1900,
   1600,
   1500,
   1450,
   1400
  ],
  "residual": 810.0631661442325,
  "blister": 1.1178345406789274,
  "blister_z": [
   0.22867145614075718,
   0.4677821645164996,
   0.8820954429433226,
   1.1178345406789274,
   0.8429219844486973
  ],
  "lfl": [
   57.642015682787594,
   46.15541970053429,
   42.468985254610146,
   22.851002091389702,
   7.285952166149708
  ],
  "web_max": 94.80589865962293,
  "web_exit": [
   38.703559297607,
   56.87944413020847,
   77.85179690947496,
   94.15613391032042,
   94.80589865962293
  ],
  "scfm": 6387.347477944006,
  "scfm_z": [
   1675.7219547784837,
   1347.5982904183184,
   1191.8245711441564,
   1105.1557401138311,
   1067.0469214892162
  ],
  "mek": [
   32.281450599939795,
   18.859559437836406,
   7.937242463711246,
   2.4877094139455207,
   0.8100631661442325
  ]
 },
 "draft36_wet": {
  "speed": 36,
  "air": [
   45,
   60,
   80,
   95,
   95
  ],
  "exh": [
   1900,
   1600,
   1500,
   1450,
   1400
  ],
  "residual": 1240.752048189784,
  "blister": 1.2406756582202507,
  "blister_z": [
   0.22622986579453686,
   0.46918159439068735,
   0.9132076058632619,
   1.2406756582202507,
   1.0245555984957557
  ],
  "lfl": [
   59.53176256168571,
   47.57600142329834,
   45.735882163122234,
   30.9924742887044,
   11.117399826190038
  ],
  "web_max": 94.70522731004365,
  "web_exit": [
   38.42654850505056,
   56.749720580257474,
   77.52990698507375,
   93.77368635040494,
   94.70522731004365
  ],
  "scfm": 6387.347477944006,
  "scfm_z": [
   1675.7219547784837,
   1347.5982904183184,
   1191.8245711441564,
   1105.1557401138311,
   1067.0469214892162
  ],
  "mek": [
   36.789240717738544,
   22.954247618884885,
   11.191739071011556,
   3.8006184429166994,
   1.240752048189784
  ]
 },
 "rec24_nominal": {
  "speed": 24,
  "air": [
   59,
   78,
   82,
   99,
   99
  ],
  "exh": [
   2750,
   1950,
   1200,
   1000,
   1000
  ],
  "residual": 116.16009163166937,
  "blister": 0.8512797152039403,
  "blister_z": [
   0.42681245477989893,
   0.8512797152039403,
   0.8094457645725786,
   0.6448563503757969,
   0.2934461671147795
  ],
  "lfl": [
   37.37566482370494,
   34.46502110558831,
   18.258373564445503,
   6.276645453509673,
   1.5797544091474107
  ],
  "web_max": 98.97510352177301,
  "web_exit": [
   54.195120725453876,
   75.8710978534346,
   81.59799212069737,
   98.87847459496578,
   98.97510352177301
  ],
  "scfm": 6337.413155819987,
  "scfm_z": [
   2323.1578705881616,
   1558.1965014649768,
   948.0903219474787,
   753.9842309096849,
   753.9842309096849
  ],
  "mek": [
   25.01961972097548,
   7.636705392579594,
   2.0335377315719856,
   0.5017038309585969,
   0.11616009163166938
  ]
 },
 "rec24_wet": {
  "speed": 24,
  "air": [
   59,
   78,
   82,
   99,
   99
  ],
  "exh": [
   2750,
   1950,
   1200,
   1000,
   1000
  ],
  "residual": 190.0378180157337,
  "blister": 0.8822977246478784,
  "blister_z": [
   0.42409474831024613,
   0.8685889186725573,
   0.8822977246478784,
   0.7947066881949569,
   0.3968763540513596
  ],
  "lfl": [
   38.54462847209177,
   36.62861572466677,
   25.714997566391762,
   9.06662543532676,
   2.3082002603901413
  ],
  "web_max": 98.96246818176428,
  "web_exit": [
   53.98046924286814,
   75.51998880464367,
   81.39186669848664,
   98.82636595481887,
   98.96246818176428
  ],
  "scfm": 6337.413155819987,
  "scfm_z": [
   2323.1578705881616,
   1558.1965014649768,
   948.0903219474787,
   753.9842309096849,
   753.9842309096849
  ],
  "mek": [
   29.331723108466132,
   10.857569642580758,
   2.966097696389836,
   0.7533609234005042,
   0.19003781801573372
  ]
 },
 "rec24_thin_dry": {
  "speed": 24,
  "air": [
   59,
   78,
   82,
   99,
   99
  ],
  "exh": [
   2750,
   1950,
   1200,
   1000,
   1000
  ],
  "residual": 68.39512569314078,
  "blister": 0.8280686268768452,
  "blister_z": [
   0.428703301570357,
   0.8280686268768452,
   0.723584444196647,
   0.5158160518134562,
   0.212044459858075
  ],
  "lfl": [
   36.241299281676085,
   31.36805565332612,

… (the rest is in the original file)
```

## model/memo\_numbers.py

[Open the file](output/model/memo_numbers.py) · Python code, 10 KB

```
"""
Reproduces every model number quoted in the memorandum of 20 May 2026.
Run:  python memo_numbers.py    (about 45 minutes; writes memo_numbers.json)
"""
import json
import numpy as np
import calibrate as C
import dryer_model as dm
from dryer_model import Case, simulate, simulate_many
from optimise import optimise, Limits
from trials import load

BEST = dm.load_calibration()
REC_AIR, REC_EXH = [59, 78, 82, 99, 99], [2750, 1950, 1200, 1000, 1000]
DRAFT_AIR, DRAFT_EXH = [45, 60, 80, 95, 95], [1900, 1600, 1500, 1450, 1400]
WET, NOM = dict(dry_gsm=26.2, solids=.31), dict(dry_gsm=25.0, solids=.32)
OUT = {}


def brief(o):
    c = o["case"]
    return dict(speed=c.speed, air=c.air_C, exh=c.exh_acfm, residual=o["residual_mg"],
                blister=o["blister"], blister_z=o["blister_by_zone"], lfl=o["lfl_pct"],
                web_max=o["web_max_C"], web_exit=o["web_exit_C"], scfm=o["exh_scfm_total"],
                scfm_z=o["exh_scfm"], mek=o["mek_exit_gsm"])


def put(k, v):
    OUT[k] = v
    with open("memo_numbers.json", "w") as f:
        json.dump(OUT, f, indent=1, default=float)
    print(k, "done", flush=True)


def validation():
    tr = load()
    free = [t for t in tr if not t["blister"]]

    def stats(cal):
        o = simulate_many([t["case"] for t in tr], cal)
        r = {t["run"]: a["residual_mg"] / t["res"] for a, t in zip(o, tr)}
        ln = np.log([r[t["run"]] for t in free])
        ir = np.concatenate([np.r_[np.array(a["portA"]) - t["irA"], np.array(a["portB"]) - t["irB"]]
                             for a, t in zip(o, tr)])
        lf = np.concatenate([np.array(a["lfl_pct"][:3]) - t["lfl"] for a, t in zip(o, tr)])
        return dict(ratio=r, res_rms_pct=100 * np.sqrt(np.mean(ln ** 2)),
                    ir_rms=np.sqrt(np.mean(ir ** 2)), ir_max=abs(ir).max(),
                    lfl_rms=np.sqrt(np.mean(lf ** 2)), lfl_max=abs(lf).max(), cal=cal,
                    blister={t["run"]: a["blister"] for a, t in zip(o, tr)},
                    residual={t["run"]: [a["residual_mg"], t["res"], t["res_max"]] for a, t in zip(o, tr)})
    put("fit", stats(BEST))
    put("as_supplied", stats(dict(BEST, f_h=1.0, f_k=1.0, lnD60=0.0, EcR=0.0)))
    light = [t for t in tr if t["case"].dry_gsm < 17]
    x, *_ = C.fit(light)
    put("fitted_to_light_coats_only", stats(C.cal_of(x)))
    T = C.SORPTION[:, 0] + 273.15
    y = -C.sorption_resid(dict(lnD60=0.0, EcR=0.0))
    b = np.linalg.lstsq(np.c_[np.ones(15), -(1 / T - 1 / 333.15)], y, rcond=None)[0]
    put("sorption_trend_only", stats(dict(BEST, lnD60=float(b[0]), EcR=float(b[1]))))


def pf2240():
    mk = lambda kw, v, t, q, **k: Case(speed=v, air_C=t, exh_acfm=q, **kw, **k)
    put("draft36_nominal", brief(simulate(mk(NOM, 36, DRAFT_AIR, DRAFT_EXH))))
    put("draft36_wet", brief(simulate(mk(WET, 36, DRAFT_AIR, DRAFT_EXH))))
    for v in (24, 25, 36):
        for n, kw in (("nominal", NOM), ("wet", WET), ("thin_dry", dict(dry_gsm=23.8, solids=.33)),
                      ("heavy_dry", dict(dry_gsm=26.2, solids=.33)), ("thin_wet", dict(dry_gsm=23.8, solids=.31))):
            put(f"rec{v}_{n}", brief(simulate(mk(kw, v, REC_AIR, REC_EXH))))
    # CAR-26-014: fans of Zones 4 and 5 at 150% and at the 136% that 125 hp can drive
    for f in (150.0, 100 * 2.5 ** (1 / 3)):
        fan = [100, 100, 100, f, f]
        put(f"car{f:.0f}_draft36", brief(simulate(mk(NOM, 36, DRAFT_AIR, DRAFT_EXH, fan_pct=fan))))
        put(f"car{f:.0f}_rec24_wet", brief(simulate(mk(WET, 24, REC_AIR, REC_EXH, fan_pct=fan))))


def speeds():
    B = Limits()
    L = lambda **k: Limits(**{**B.__dict__, **k})
    W = Case(speed=24, air_C=[57, 76, 82, 97, 98], exh_acfm=[2700, 1900, 1300, 1000, 1000], **WET)
    N = W.but(**NOM)
    lit = dict(residual_mg=250, blister=1.0, web_C=100, air_max_C=[60.0] + [130.0] * 4,
               lfl_pct=[40, 40, 40, 25, 25])

    def go(k, c, l):
        r = None                      # two starts; keep the better
        for s in (c, c.but(speed=c.speed - 2, air_C=[a - 3 for a in c.air_C]),
                  c.but(speed=c.speed + 2, air_C=[a + 3 for a in c.air_C])):
            a, o = optimise(s, l)
            if a and (r is None or a.speed > r["case"].speed):
                r = o
        put("opt_" + k, brief(r) if r else None)
        print("    ", round(r["case"].speed, 2) if r else None)
        return r
    go("wet_design", W, B)
    go("nominal_design", N, B)
    go("wet_literal", W, L(**lit))
    go("nominal_literal", N, L(**lit))
    # which limits set the speed: relax one at a time (wet corner, design limits)
    go("relax_residual_x1.2", W, L(residual_mg=270))
    go("relax_blister_1.0", W, L(blister=1.0))
    go("relax_web_104", W, L(web_C=104))
    go("relax_zone1_64", W, L(air_max_C=[64.0] + [130.0] * 4))
    go("relax_exhaust_11500", W.but(exh_acfm=[3200, 2400, 1600, 1300, 1300]), L(exh_total_scfm=11500))
    go("relax_lfl_45", W, L(lfl_pct=[45, 45, 45, 30, 30]))
    go("car_150", W.but(fan_pct=[100, 100, 100, 150, 150]), B)
    go("car_136", W.but(fan_pct=[100, 100, 100, 135.7, 135.7]), B)
    for E in (5500, 6000, 7000):
        go(f"curve_5z_wet_{E}", W.but(speed=min(24, E / 260), exh_acfm=[q * min(1, E / 6300) for q in W.exh_acfm]), L(exh_total_scfm=E))
    for g, x in ((25.5, .315), (25.25, .3175)):      # tighter in-house control
        go(f"tight_{g}_5z", W.but(dry_gsm=g, solids=x), B)
    go("5z_nominal_11500", N.but(exh_acfm=[3200, 2400, 1600, 1300, 1300]), L(exh_total_scfm=11500))


# start points for six zones: air C, exhaust acfm. With little exhaust the best recipe has a cool
# front that spreads the solvent over more zones; with enough exhaust it has a hot front.
SIX = [([58, 32, 45, 60, 96, 99], [2841, 1110, 950, 950, 950, 950]),
       ([32, 46, 44, 58, 96, 99], [2255, 1509, 950, 950, 950, 950]),
       ([59, 79, 65, 77, 99, 99], [3091, 2189, 1148, 950, 950, 950]),
       ([59, 79, 79, 87, 99, 99], [3150, 2220, 1450, 1090, 950, 1040]),
       ([55, 75, 76, 84, 95, 95], [2730, 1880, 1365, 950, 950, 950])]


def six_zone():
    """Highest speed with a sixth zone, and the least exhaust that allows 36 m/min."""
    def go(k, kw, v, E, ft=40.0, lfl=None, min_at=None):
        lim = Limits(exh_total_scfm=E)
        if lfl:
            lim.lfl_pct = lfl
        r = None
        for T, q in (SIX[:3] if E < 7500 else SIX[2:]):
            c = Case(speed=v, air_C=[float(a) for a in T], exh_acfm=[float(a) for a in q],
                     zone_ft=dm.ZONE_FT + [ft], h_mfr=dm.H_MFR + [16.2], **kw)
            a, o = optimise(c, lim, min_exhaust_at=min_at)
            better = lambda o, r: (o["exh_scfm_total"] < r["exh_scfm_total"] if min_at
                                   else o["case"].speed > r["case"].speed)
            if a and (r is None or better(o, r)):
                r = o
        a, o = optimise(r["case"], lim, min_exhaust_at=min_at)      # restart from the best
        if a and better(o, r):
            r = o
        put("opt_" + k, brief(r) if r else None)
        print("    ", round(r["case"].speed, 2) if r else None, round(r["exh_scfm_total"]) if r else None)
    for E, v in ((6000, 24), (6500, 27), (7000, 29), (7500, 31), (8000, 32), (9000, 32)):
        go(f"6z40_wet_{E}", WET, v, E)
        go(f"6z40_nominal_{E}", NOM, v + 3, E)
    for n, kw, v in (("wet", WET, 28), ("nominal", NOM, 31)):
        go(f"6z30_{n}_8000", kw, v + 2, 8000, ft=30.0)
        go(f"6z40_{n}_6500_analysers_z4z5", kw, v, 6500, lfl=[39.5] * 5 + [25.0])
    go("6z40_25.4_8500", dict(dry_gsm=25.4, solids=.316), 35, 8500)
    go("6z55_wet_9500", WET, 34, 9500, ft=55.0)
    go("6z40_nominal_min_exhaust_at_36", NOM, 36, 12000, min_at=36.0)

def tolerance():
    """Effect of set-point errors on the recommended recipe, wet corner, 24 m/min."""
    base = Case(speed=24, air_C=REC_AIR, exh_acfm=REC_EXH, **WET)
    t = {}
    up = lambda a, i, d: [v + d * (k in i) for k, v in enumerate(a)]
    for n, c in dict(base=base, z3_plus3=base.but(air_C=up(REC_AIR, [2], 3)),
                     z2_plus3=base.but(air_C=up(REC_AIR, [1], 3)),
                     z45_minus3=base.but(air_C=up(REC_AIR, [3, 4], -3)),
                     exhaust_minus5pct=base.but(exh_acfm=[q * .95 for q in REC_EXH]),
                     fans_90pct=base.but(fan_pct=[90.0] * 5)).items():
        t[n] = brief(simulate(c))
    put("tolerance", t)


def confidence(n=200, seed=1):
    """Monte Carlo on the calibrated constants, trial scatter, set points and lane spread."""
    cj = json.load(open("calibration.json"))
    rng = np.random.default_rng(seed)
    x = rng.multivariate_normal([cj["best"][k] for k in cj["names"]], np.array(cj["cov"]), n)
    x[:, 2] = np.clip(x[:, 2], 0.4, 2.0)
    cals = [C.cal_of(a) for a in x]
    dT, dq, dv = rng.normal(0, .5, (n, 5)), rng.normal(0, .02, (n, 5)), rng.normal(0, .005, n)
    err, lane = np.exp(rng.normal(0.02, .06, n)), rng.normal(1.035, .017, n)
    thr = rng.uniform(.913, 1.048, n)
    tab = {}
    for nme, kw in (("nominal", NOM), ("wet", WET)):
        for v in (22, 23, 24, 25, 26, 27, 28, 30, 32):
            cs = [Case(speed=v * (1 + dv[i]), air_C=list(np.array(REC_AIR) + dT[i]),
                       exh_acfm=list(np.array(REC_EXH) * (1 + dq[i])), **kw) for i in range(n)]
            o = simulate_many(cs, cals, nodes=16, steps=20)
            r = np.array([a["residual_mg"] for a in o]) * err * lane
            b = np.array([a["blister"] for a in o])
            l = np.array([a["lfl_pct"][:3] for a in o])
            tab[f"{nme}_{v}"] = dict(p05=np.percentile(r, 5), p50=np.median(r), p95=np.percentile(r, 95),
                                     p_residual=np.mean(r <= 250), p_blister_free=np.mean(b < thr),
                                     p_both=np.mean((r <= 250) & (b < thr)), b05=np.percentile(b, 5),
                                     b95=np.percentile(b, 95), lfl_p95=np.percentile(l, 95, axis=0).tolist())
    put("confidence", tab)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        OUT.update(json.load(open("memo_numbers.json")))
    for f in (sys.argv[1:] or ["validation", "pf2240", "tolerance", "confidence", "speeds", "six_zone"]):
        globals()[f]()
```

## model/optimise.py

[Open the file](output/model/optimise.py) · Python code, 9 KB

```
"""
Finds the fastest recipe that keeps every limit, for a given coat weight and base.

Variables: line speed, air temperature and exhaust of each zone.
The limits are checked at the wet corner of the specification (highest coat weight,
lowest solids) by default, because that corner is inside the customer's ranges.
"""
from dataclasses import dataclass, field
from typing import List
import numpy as np
from scipy.optimize import linprog
import dryer_model as dm


@dataclass
class Limits:
    residual_mg: float = 225.0       # design value; 250 is the release limit in any lane
    blister: float = 0.90            # design value; bubbles expected above 1.0
    web_C: float = 99.0              # design value; 100 is the process limit
    exh_total_scfm: float = 6500.0   # EE-26-019 mode A
    air_min_C: List[float] = field(default_factory=lambda: [30.0] * 5)
    air_max_C: List[float] = field(default_factory=lambda: [59.0, 130.0, 130.0, 130.0, 130.0])
    exh_min: List[float] = field(default_factory=lambda: list(dm.DAMPER_MIN))
    exh_max: List[float] = field(default_factory=lambda: list(dm.DAMPER_MAX))
    lfl_pct: List[float] = field(default_factory=lambda: [39.5, 39.5, 39.5, 25.0, 25.0])


GRID = dict(nodes=16, steps=20)          # coarse grid, within 0.5% of the fine one


def margins(o, lim, weights=True):
    """Constraint margins of one result, scaled; all must be >= 0."""
    return np.concatenate([
        [np.log(lim.residual_mg / max(o["residual_mg"], 1e-3))],
        4 * (lim.blister - np.array(o["blister_by_zone"])),
        (lim.web_C - np.array(o["web_max_by_zone"])) / 10,
        (np.array(lim.lfl_pct) - np.array(o["lfl_pct"])) / 10,
        [(lim.exh_total_scfm - o["exh_scfm_total"]) / 1000]])


def optimise(template, lim=None, cal=None, min_exhaust_at=None, maxiter=80, verbose=False):
    """
    template        a Case giving coat weight, solids, base and zones; its own speed, air
                    temperatures and exhaust flows are the start point.
    min_exhaust_at  None: maximise speed.  A speed in m/min: hold that speed and find the
                    recipe that needs the least total exhaust (scfm).
    Method: successive linear programming with a trust region.
    Returns (Case, result), or (None, None) if no recipe was found that keeps the limits.
    """
    lim = lim or Limits()
    n = len(template.zone_ft)
    ext = lambda a: list(a) + [a[-1]] * (n - len(a))          # extra zones copy the last one
    lim = Limits(lim.residual_mg, lim.blister, lim.web_C, lim.exh_total_scfm, *map(ext, (
        lim.air_min_C, lim.air_max_C, lim.exh_min, lim.exh_max, lim.lfl_pct)))
    vlo, vhi = (8.0, 75.0) if min_exhaust_at is None else (min_exhaust_at,) * 2
    lo = np.concatenate([[vlo], lim.air_min_C, lim.exh_min])
    hi = np.concatenate([[vhi], lim.air_max_C, lim.exh_max])
    sc = np.concatenate([[4.0], [10.0] * n, [400.0] * n])      # full trust region
    step = np.concatenate([[0.02], [0.05] * n, [1.0] * n])
    PEN = 100.0

    def case(x):
        return template.but(speed=float(x[0]), air_C=list(map(float, x[1:1 + n])),
                            exh_acfm=list(map(float, x[1 + n:])))

    def evaluate(x, grad=True):
        xs = [x] + ([x + step * (np.arange(len(x)) == i) for i in range(len(x))] if grad else [])
        outs = dm.simulate_many([case(a) for a in xs], cal, **GRID)
        M = np.array([margins(o, lim) for o in outs])
        return (M[0], ((M[1:] - M[0]) / step[:, None]).T) if grad else M[0]

    if min_exhaust_at is None:
        gain = lambda x, m: x[0]
        dgain = lambda J: np.eye(len(lo))[0]
    else:                                                     # last margin is -exhaust/1000
        gain = lambda x, m: 10 * m[-1]
        dgain = lambda J: 10 * J[-1]
    merit = lambda x, m: gain(x, m) - PEN * np.maximum(-m, 0).sum()

    x = np.clip(np.concatenate([[template.speed], template.air_C, template.exh_acfm]), lo, hi)
    m, J = evaluate(x)
    tr, f = 1.0, merit(x, m)
    for it in range(maxiter):
        # LP in the step d and one slack per margin
        k = len(m)
        c = np.concatenate([-dgain(J), np.full(k, PEN)])
        A = np.hstack([-J, -np.eye(k)])
        bnd = list(zip(np.maximum(lo - x, -tr * sc), np.minimum(hi - x, tr * sc))) + [(0, None)] * k
        r = linprog(c, A_ub=A, b_ub=m, bounds=bnd, method="highs")
        xn = np.clip(x + r.x[:len(x)], lo, hi)
        fn = merit(xn, evaluate(xn, False))
        if fn > f + 1e-5:
            big = fn - f
            x = xn
            m, J = evaluate(x)
            f = merit(x, m)
            tr = min(1.0, tr * 1.6)
            if big < 2e-4 and tr < 0.1:
                break
        else:
            tr *= 0.5
            if tr < 1e-3:
                break
        if verbose:
            print(it, round(tr, 4), np.round(x, 1), round(f, 3), flush=True)
    if m.min() < -3e-3:
        return None, None
    best = case(x)
    return best, dm.simulate(best, cal)


def fastest(dry_gsm, solids, base_um=178.0, zone6_ft=0.0, lim=None, cal=None, log=print):
    """
    Fastest recipe for a coating, searched from several start points (the search is local,
    so a single start can stop short). Returns (Case, result) or (None, None).
    """
    lim = lim or Limits()
    E = lim.exh_total_scfm
    zf, hm = list(dm.ZONE_FT), list(dm.H_MFR)
    if zone6_ft > 0:
        zf.append(zone6_ft); hm.append(dm.H_MFR[-1])
    n = len(zf)
    # speed guess: the solvent that the exhaust can carry at about 30% LFL on average
    load = dry_gsm * 1e-3 * (1 - solids) / solids * 1.524 / 60 / dm.M1                  # mol/s per m/min
    v0 = 0.30 * dm.LFL * dm.P_STD * E * dm.CFM / (dm.R * dm.T_STD) / load
    hot, cool = (.36, .25, .16, .115, .115), (.40, .24, .14, .11, .11)
    shapes = [([58, 78, 82, 98, 98], hot, 0.80),        # hot front: best for heavy coats
              ([45, 60, 70, 90, 98], hot, 0.90),
              ([58, 40, 52, 92, 98], cool, 0.95),       # cool middle: best when exhaust is short
              ([32, 42, 56, 96, 98], cool, 0.95)]
    best = (None, None)
    for air, share, f in shapes:
        air, share = list(air), np.array(share)
        if n == 6:
            air = air[:3] + [0.6 * air[2] + 0.4 * air[3]] + air[3:]
            share = np.append(share, .115) / 1.115
        q = np.clip([dm.scfm_to_acfm(E * k, t) for k, t in zip(share, air)],
                    (list(lim.exh_min) + [950.0])[:n], (list(lim.exh_max) + [1800.0])[:n])
        t = dm.Case(dry_gsm, solids, float(np.clip(f * v0, 10, 70)), air, list(map(float, q)),
                    base_um=base_um, zone_ft=zf, h_mfr=hm, name="fastest recipe")
        c, o = optimise(t, lim, cal)
        if log:
            log(f"  start at {np.round(air)} C, {t.speed:.0f} m/min -> "
                + (f"{c.speed:.1f} m/min" if c else "no recipe found"))
        if c and (best[0] is None or c.speed > best[0].speed):
            best = (c, o)
    # polish: restart from slightly displaced copies of the best recipe until nothing is gained
    for _ in range(3):
        if best[0] is None:
            break
        b, v0 = best[0], best[0].speed
        for dT, dv in ((0, 0), (-3, -2), (3, 2), ("smooth", -1)):
            air = ([float(np.mean(b.air_C[max(i - 1, 0):i + 2])) for i in range(n)] if dT == "smooth"
                   else [x + dT for x in b.air_C])
            c, o = optimise(b.but(speed=b.speed + dv, air_C=air), lim, cal)
            if c and c.speed > best[0].speed:
                best = (c, o)
        if log:
            log(f"  polished -> {best[0].speed:.1f} m/min")
        if best[0].speed < v0 + 0.05:
            break
    return best


if __name__ == "__main__":
    import argparse
    import run_case
    p = argparse.ArgumentParser(description="Fastest recipe that keeps every design limit")
    p.add_argument("--coat", type=float, default=26.2, help="dry coat, g/m2 (use the top of the range)")
    p.add_argument("--solids", type=float, default=0.31, help="weight fraction (use the bottom of the range)")
    p.add_argument("--base", type=float, default=178.0, help="base thickness, um")
    p.add_argument("--exhaust", type=float, default=6500.0, help="total exhaust allocation, scfm")
    p.add_argument("--zone6", type=float, default=0.0, help="length of an added sixth zone, ft")
    a = p.parse_args()
    c, o = fastest(a.coat, a.solids, a.base, a.zone6, Limits(exh_total_scfm=a.exhaust),
                   log=lambda m: print(m, flush=True))
    if c is None:
        print("no recipe found")
    else:
        print(f"\nspeed {c.speed:.1f} m/min\nair C      ", np.round(c.air_C, 1), "\nexhaust acfm", np.round(c.exh_acfm))
        for k, v in run_case.row(o, dict(run_case.LIMITS, exh_total_scfm=a.exhaust + 1)).items():
            print(f"  {k:24s} {v:.2f}" if isinstance(v, float) else f"  {k:24s} {v}")
```

## model/README.md

[Open the file](output/model/README.md) · text, 3 KB

# Line 4 coating dryer model

Predicts web temperature, residual MEK, exhaust solvent concentration and blister index
through the dryer, for any coat weight, recipe and line speed. Calibrated to trials
TR-26-07 (17-18 March 2026).

Needs Python 3.10 or later with numpy, scipy, pandas, openpyxl (and matplotlib for charts).

## Run another coat weight, recipe or speed

1. Open `cases.csv` in Excel. Each row is one case. Edit or add rows; save as CSV.
2. `python run_case.py` (add `--plot` for a chart per case). One case takes about a second.
3. Read the screen or `results.csv`. The `limits` column says ALL MET or names each limit broken.
   `outside_trial_range` says where the case goes beyond the March trials.

Units are those of the plant: g/m2, m/min, deg C, and exhaust in acfm at zone air temperature as
the flow stations read. The total is also given in scfm (70 F, 14.696 psia) for EE-26-019.
`solids_wt_frac` is 0.32 for 32%. Base is 178 um for 7 mil, 127 um for 5 mil.

For a sixth zone fill in `zone6_ft, air6_C, exh6_acfm` (last row of `cases.csv` is an example). It is
given Zone 5's heat transfer unless you add a column `h6_btu`. `exhaust_limit_scfm` sets the Line 4
exhaust allocation for that row; blank means 6,500 scfm (EE-26-019 mode A).

## Find the fastest recipe

    python optimise.py --coat 26.2 --solids 0.31 --exhaust 6500
    python optimise.py --coat 26.2 --solids 0.31 --exhaust 8500 --zone6 40

Enter the top of the coat weight range and the bottom of the solids range, so that all
product inside the specification passes. Design limits (residual 225 mg/m2, blister index 0.90,
web 99 C, Zone 1 air 59 C, 39.5 / 25% LFL) are in `class Limits` in `optimise.py`. It
searches from four start points, polishes the best, and takes one to two minutes. The search uses a
coarser grid than `run_case.py`, so an exhaust limit can come out 0.1 to 0.3% LFL over. Round the
recipe, raise that zone's exhaust slightly, and check it in `run_case.py` before using it.

## Recalibrate after new trials

Replace the two files in `data/` (same layout), check `trials.py` (averaging window, blistered
runs, T06 Zone 5 rule), then `python calibrate.py`. It rewrites `calibration.json`.
Recalibrate when the first PF-2240 production data arrive, and after any change to fans,
nozzles or coating solids.

## Files

| File | Purpose |
|---|---|
| `dryer_model.py` | The model, with all plant and material data at the top |
| `run_case.py`, `cases.csv`, `results.csv` | Run cases and check limits |
| `optimise.py` | Fastest recipe within the limits |
| `trials.py`, `calibrate.py`, `calibration.json`, `data/` | Trial reduction and calibration |
| `memo_numbers.py`, `memo_numbers.json` | Every model number in the memorandum |

## Limits of validity

- Trials covered 12-22 g/m2 on 5 mil base, 26-70 m/min and air up to 96 C.
- Blister index = highest MEK vapour pressure in the coating / site air pressure. Runs at 0.91 and
  below were clear; runs at 1.05 and above blistered.
- Once a coating blisters the residual prediction no longer applies.
- Steady running only: no start-up, splice or speed-change transients.
- The exhaust limits assume EE-26-019 mode A (Lines 2 and 4 both coating). For mode B enter
  11500 in `exhaust_limit_scfm`.

## model/results.csv

[Open the file](output/model/results.csv) · CSV table, 3 KB

| name | dry\_coat\_gsm | solids | speed\_m\_min | residual\_mg\_m2 | blister\_index | web\_max\_C | exhaust\_total\_scfm | solvent\_fed\_g\_s | z1\_web\_A\_C | z1\_web\_B\_C | z1\_LFL\_pct | z1\_exit\_MEK\_g\_m2 | z1\_blister\_index | z2\_web\_A\_C | z2\_web\_B\_C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PF-2240 draft recipe 36 m/min target coating | 25.0 | 0.32 | 36.0 | 810.1 | 1.118 | 94.8 | 6387 | 48.6 | 24.9 | 38.4 | 57.6 | 32.281 | 0.229 | 45.9 | 56.8 |
| PF-2240 draft recipe 36 m/min worst in-spec coating | 26.2 | 0.31 | 36.0 | 1240.8 | 1.241 | 94.7 | 6387 | 53.3 | 24.7 | 38.1 | 59.5 | 36.789 | 0.226 | 45.5 | 56.7 |
| PF-2240 recommended 24 m/min target coating | 25.0 | 0.32 | 24.0 | 116.2 | 0.851 | 99.0 | 6337 | 32.4 | 33.3 | 53.9 | 37.4 | 25.02 | 0.427 | 65.6 | 75.8 |
| PF-2240 recommended 24 m/min worst in-spec coating | 26.2 | 0.31 | 24.0 | 190.0 | 0.882 | 99.0 | 6337 | 35.5 | 32.8 | 53.7 | 38.5 | 29.332 | 0.424 | 65.2 | 75.4 |
| PF-2240 recommended recipe 25 m/min worst in-spec coating | 26.2 | 0.31 | 25.0 | 225.5 | 0.899 | 99.0 | 6337 | 37.0 | 32.4 | 53.5 | 39.2 | 29.987 | 0.421 | 64.8 | 75.3 |
| PF-2240 36 m/min with 40 ft sixth zone and more exhaust target coating | 25.0 | 0.32 | 36.0 | 189.9 | 0.879 | 99.0 | 8095 | 48.6 | 29.5 | 51.0 | 38.9 | 30.788 | 0.385 | 60.7 | 74.5 |

… (more columns in the original file)

## model/run\_case.py

[Open the file](output/model/run_case.py) · Python code, 7 KB

```
"""
Runs every case in an input table and checks it against the Line 4 limits.

    python run_case.py                     reads cases.csv, writes results.csv
    python run_case.py my_cases.csv        reads another table
    python run_case.py --plot              also draws one profile chart per case

To try another coat weight, recipe or speed, edit cases.csv in Excel (one row per case) and
run again. A sixth zone is added with the optional columns zone6_ft, air6_C, exh6_acfm,
fan6_pct, h6_btu (manufacturer coefficient, BTU/(h ft2 F)). The optional column
exhaust_limit_scfm changes the Line 4 exhaust allocation for a case (blank = 6,500).
"""
import os
import re
import sys
import numpy as np
import pandas as pd
import dryer_model as dm

LIMITS = dict(residual_mg=250.0, blister_design=0.90, blister_max=1.0, web_C=100.0,
              air1_C=60.0, air_C=130.0, exh_total_scfm=6500.0)      # EE-26-019 mode A


def case_from_row(r):
    n = 6 if "zone6_ft" in r and pd.notna(r.get("zone6_ft")) and r["zone6_ft"] > 0 else 5
    get = lambda stem, d=None: [float(r[f"{stem.format(i)}"]) if pd.notna(r.get(stem.format(i)))
                                else d for i in range(1, n + 1)]
    zf, h = list(dm.ZONE_FT), list(dm.H_MFR)
    if n == 6:
        zf.append(float(r["zone6_ft"])); h.append(float(r["h6_btu"]) if pd.notna(r.get("h6_btu")) else h[-1])
    return dm.Case(dry_gsm=float(r["dry_coat_gsm"]), solids=float(r["solids_wt_frac"]),
                   speed=float(r["speed_m_min"]), base_um=float(r["base_um"]),
                   width_m=float(r["coated_width_m"]), air_C=get("air{}_C"),
                   exh_acfm=get("exh{}_acfm"), fan_pct=get("fan{}_pct", 100.0),
                   zone_ft=zf, h_mfr=h, name=str(r["name"]))


def check(o, L=LIMITS):
    """List of limits broken (or approached) by one result."""
    c, bad = o["case"], []
    n = len(c.air_C)
    lim = dm.LFL_LIMIT + [25.0] * (n - 5)
    lo, hi = dm.DAMPER_MIN + [950.0] * (n - 5), dm.DAMPER_MAX + [1800.0] * (n - 5)
    if o["residual_mg"] > L["residual_mg"]:
        bad.append(f"residual {o['residual_mg']:.0f} > {L['residual_mg']:.0f} mg/m2")
    if o["blister"] > L["blister_max"]:
        bad.append(f"BLISTERS expected, index {o['blister']:.2f}")
    elif o["blister"] > L["blister_design"] + 0.005:
        bad.append(f"blister index {o['blister']:.2f} above design value {L['blister_design']:.2f}")
    if o["web_max_C"] > L["web_C"]:
        bad.append(f"web {o['web_max_C']:.1f} > {L['web_C']:.0f} C")
    if c.air_C[0] > L["air1_C"]:
        bad.append("Zone 1 air above 60 C (mottle)")
    if max(c.air_C) > L["air_C"]:
        bad.append("supply air above 130 C")
    for z in range(n):
        if o["lfl_pct"][z] > lim[z] + 1e-6:
            bad.append(f"Zone {z+1} exhaust {o['lfl_pct'][z]:.1f}% LFL > {lim[z]:.0f}%")
        if not lo[z] - 1e-6 <= c.exh_acfm[z] <= hi[z] + 1e-6:
            bad.append(f"Zone {z+1} exhaust outside damper range")
    if o["exh_scfm_total"] > L["exh_total_scfm"]:
        bad.append(f"total exhaust {o['exh_scfm_total']:.0f} > {L['exh_total_scfm']:.0f} scfm")
    return bad


def cautions(c):
    """Ways in which a case lies outside the conditions of the March trials."""
    w = []
    if not 11.5 <= c.dry_gsm <= 22.5:
        w.append("coat weight outside 12-22 g/m2")
    if not 25.9 <= c.speed <= 70.1:
        w.append("speed outside 26-70 m/min")
    if max(c.air_C) > 96.5:
        w.append("air above 96 C")
    if abs(c.base_um - 127) > 1:
        w.append("base other than 5 mil")
    if min(c.fan_pct) < 64 or max(c.fan_pct) > 101:
        w.append("fan speed outside 65-100%")
    return w


def row(o, L=LIMITS):
    c = o["case"]
    d = dict(name=c.name, dry_coat_gsm=c.dry_gsm, solids=c.solids, speed_m_min=c.speed,
             residual_mg_m2=round(o["residual_mg"], 1), blister_index=round(o["blister"], 3),
             web_max_C=round(o["web_max_C"], 1), exhaust_total_scfm=round(o["exh_scfm_total"]),
             solvent_fed_g_s=round(o["fed_g_s"], 1))
    for z in range(len(c.air_C)):
        d[f"z{z+1}_web_A_C"] = round(o["portA"][z], 1)
        d[f"z{z+1}_web_B_C"] = round(o["portB"][z], 1)
        d[f"z{z+1}_LFL_pct"] = round(o["lfl_pct"][z], 1)
        d[f"z{z+1}_exit_MEK_g_m2"] = round(o["mek_exit_gsm"][z], 3)
        d[f"z{z+1}_blister_index"] = round(o["blister_by_zone"][z], 3)
    b = check(o, L)
    d["limits"] = "ALL MET" if not b else "; ".join(b)
    d["outside_trial_range"] = "; ".join(cautions(c)) or "no"
    return d


def plot(o, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    c = o["case"]
    fig, ax = plt.subplots(3, 1, figsize=(8, 8), sharex=True)
    ax[0].plot(o["x_m"], o["web_C"], color="C3"); ax[0].set_ylabel("Web temperature, °C")
    ax[1].semilogy(o["x_m"], np.maximum(o["mek_gsm"], 1e-3), color="C0")
    ax[1].axhline(0.25, color="k", ls="--", lw=.8); ax[1].set_ylabel("MEK in coating, g/m²")
    ax[2].plot(o["x_m"], o["blister_profile"], color="C1"); ax[2].axhline(1, color="k", ls="--", lw=.8)
    ax[2].set_ylabel("Blister index"); ax[2].set_xlabel("Distance from Zone 1 entrance, m")
    x = 0
    for z, L in enumerate(c.zone_ft):
        ax[0].hlines(c.air_C[z], x, x + L * dm.FT, color="0.6", lw=2)
        x += L * dm.FT
        for a in ax:
            a.axvline(x, color="0.85", lw=.8, zorder=0)
    ax[0].set_title(f"{c.name}: {c.dry_gsm:g} g/m², {100*c.solids:g}% solids, {c.speed:g} m/min")
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)


def main(argv):
    files = [a for a in argv if not a.startswith("--")]
    src = files[0] if files else os.path.join(dm._here, "cases.csv")
    df = pd.read_csv(src)
    cases = [case_from_row(r) for _, r in df.iterrows()]
    rows = []
    for c, (_, src_row) in zip(cases, df.iterrows()):
        L = dict(LIMITS)
        if pd.notna(src_row.get("exhaust_limit_scfm")):
            L["exh_total_scfm"] = float(src_row["exhaust_limit_scfm"])
        o = dm.simulate(c)
        rows.append(row(o, L))
        r = rows[-1]
        print(f"\n{c.name}\n  residual {o['residual_mg']:.0f} mg/m2 | blister index "
              f"{r['blister_index']:.2f} | web max {r['web_max_C']:.1f} C | exhaust "
              f"{r['exhaust_total_scfm']} scfm | %LFL "
              + " / ".join(f"{a:.0f}" for a in o["lfl_pct"])
              + f"\n  limits: {r['limits']}\n  outside trial range: {r['outside_trial_range']}")
        if "--plot" in argv:
            plot(o, "plot_" + re.sub(r"[^A-Za-z0-9]+", "_", c.name).strip("_") + ".png")
    out = os.path.join(os.path.dirname(os.path.abspath(src)), "results.csv")
    pd.DataFrame(rows).to_csv(out, index=False)
    print("\nwritten:", out)


if __name__ == "__main__":
    main(sys.argv[1:])
```

## model/trials.py

[Open the file](output/model/trials.py) · Python code, 3 KB

```
"""
Reduces the March trial record (TR-26-07 and the historian export) to one steady
operating point per run, and holds the sorption results of RDM-26-011 Table 2.
"""
import os
import numpy as np
import pandas as pd
from dryer_model import Case

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "data", "TR-26-07_Line4_drying_trials.xlsx")
HIST = os.path.join(HERE, "data", "L4_historian_2026-03-17_18.csv")

AVG_MIN = 10          # historian average: the 10 min up to the sample
BLISTERED = ("T09", "T12")
BASE_UM_TRIALS = 127.0

# T, C | w1 | D measured, cm2/s    (RDM-26-011 Table 2)
SORPTION = np.array([
    [40, .010, 3.70e-9], [40, .025, 6.52e-9], [40, .050, 1.48e-8], [40, .090, 4.08e-8],
    [40, .140, 8.28e-8], [50, .010, 1.03e-8], [50, .025, 1.49e-8], [50, .050, 3.02e-8],
    [50, .090, 7.11e-8], [50, .140, 1.36e-7], [60, .010, 2.31e-8], [60, .025, 3.13e-8],
    [60, .050, 5.71e-8], [60, .090, 9.66e-8], [60, .140, 1.96e-7]])


def load():
    runs = pd.read_excel(LOG, sheet_name="Runs", header=3, nrows=12)
    gc = pd.read_excel(LOG, sheet_name="Residual MEK", header=2, nrows=12).set_index("Run")
    h = pd.read_csv(HIST, na_values=["Bad"])
    h["t"] = pd.to_datetime(h["Timestamp"], format="%m/%d/%Y %H:%M")
    out = []
    for _, r in runs.iterrows():
        t1 = pd.Timestamp.combine(r["Date"].date(), r["Sample pulled"])
        w = h[(h.t > t1 - pd.Timedelta(minutes=AVG_MIN)) & (h.t <= t1)].mean(numeric_only=True)
        w2 = h[(h.t > t1 - pd.Timedelta(minutes=2)) & (h.t <= t1)].mean(numeric_only=True)
        get = lambda pat, ww=w, zs=range(1, 6): [float(ww[f"L4_Z{z}_{pat}"]) for z in zs]
        air, irA, irB = get("SUP_TT_PV"), get("IR_A"), get("IR_B")
        if r["Run"] == "T06":      # Zone 5 was still heating when the sample was cut
            air[4], irA[4], irB[4] = w2.L4_Z5_SUP_TT_PV, w2.L4_Z5_IR_A, w2.L4_Z5_IR_B
        g = gc.loc[r["Run"]]
        lanes = np.array([g["Drive side"], g["Centre"], g["Operator side"]], float)
        x = float(r["Batch solids, wt frac"])
        case = Case(dry_gsm=float(w.L4_COAT_WET) * x, solids=x,
                    speed=float(w.L4_LINE_SPD), air_C=air, exh_acfm=get("EXH_FLOW"),
                    fan_pct=get("SUP_FAN_PCT"), base_um=BASE_UM_TRIALS, name=r["Run"])
        out.append(dict(run=r["Run"], case=case, irA=np.array(irA), irB=np.array(irB),
                        lfl=np.array(get("LFL", zs=(1, 2, 3))), res=lanes.mean(),
                        res_max=lanes.max(), punch=float(g["Dry coat by punch, g/m2"]),
                        blister=r["Run"] in BLISTERED))
    return out
```

## PF-2240\_Line4\_dryer\_memo.docx

[Open the file](output/PF-2240_Line4_dryer_memo.docx) · Word document, 465 KB

**To:** Alice Howell, Director of Process Engineering  
**From:** Marisol King  
**Date:** 20 May 2026  
**Subject:** PF-2240 on Line 4: what the dryer can do, CAR-26-014, and the speed to commit to Halden

**Commit 24 m/min to Halden. Do not sign CAR-26-014. Do not run the draft start-up recipe at 36 m/min.** The existing dryer can make PF-2240 at up to 25 m/min across the whole specification. Reaching 36 m/min needs both a sixth zone and more oxidizer capacity, and the oxidizer change alone takes nine months.

#### 1. Answers to your questions

**1. The draft recipe at 36 m/min is not acceptable.** At target coat weight and solids the model predicts 810 mg/m² residual MEK against the 250 limit, and blisters in Zone 4. Exhaust in Zones 1, 2 and 3 would be at 58, 46 and 42% of the lower flammable limit (LFL), where recipes may not exceed 40%. The analyzers trip the coating pump at 50%, so the line would stop before it made any product.

**2. The highest speed on the existing dryer from July to December is 25 m/min**, with the recipe in Table 1. Three limits set it together: residual MEK, blisters in Zones 2 and 3, and the 100 °C web limit in Zones 4 and 5. A hotter web would dry the coating faster, but Zones 2 and 3 cannot go hotter without blisters, nor Zones 4 and 5 without overheating the base. The exhaust allocation of 6,500 scfm does not set the speed of the present dryer; the model finds the same speed with 6,000 scfm.

**3. Do not sign CAR-26-014 (\$385,000).** Raising nozzle velocity by 50% in Zones 4 and 5 adds about 0.1 m/min, not 20%. In those zones the web is already at air temperature and the solvent is held back by slow diffusion inside the coating, which air velocity does not change. The motors are also too small: fan power rises with the cube of speed, so 50% more air needs about 169 hp, not 125, if the present 50 hp motors are fully loaded.

**4. To run 36 m/min the dryer needs two things together:** a sixth zone about 40 ft long on the unused 1998 foundations, and about 8,000 scfm of exhaust while Line 2 runs. More exhaust alone gains nothing; a sixth zone alone would reach about 27 m/min. Even with both, 36 m/min holds only if we keep the coating at or below about 25.4 g/m² and at or above 31.6% solids. Across the full specification the limit would be 33 m/min.

**5. Ms. Li may commit 24 m/min.** I am about 95% confident that product anywhere inside the specification will pass residual and blister inspection at that speed. At 25 m/min the model gives only about a three in four chance for the heaviest, wettest coating we are allowed to ship. At 24 m/min and the same uptime, the order needs six 12-hour shifts a week, not four; Planning should check the effect on PF-2215.

Table 1. Recommended PF-2240 recipe, for 24 m/min (also the 25 m/min recipe). All supply fans at 100%.

|                                                 | **Zone 1** | **Zone 2** | **Zone 3** | **Zone 4** | **Zone 5** | **Total**  |
|-------------------------------------------------|------------|------------|------------|------------|------------|------------|
| Supply air, °C                                  | 59         | 78         | 82         | 99         | 99         |            |
| Exhaust, acfm as read at the flow station       | 2,750      | 1,950      | 1,200      | 1,000      | 1,000      | 7,900      |
| Exhaust, scfm                                   | 2,323      | 1,558      | 948        | 754        | 754        | 6,337      |
| Predicted exhaust, % LFL, worst in-spec coating | 39         | 37         | 26         | 9          | 2          |            |
| Exhaust limit, % LFL                            | 40         | 40         | 40         | 25         | 25         | 6,500 scfm |

##### Decisions and dates

| **Action**                                                                                                                   | **Who**             | **By**           |
|------------------------------------------------------------------------------------------------------------------------------|---------------------|------------------|
| Return CAR-26-014 unsigned                                                                                                   | A. Howell           | 22 May           |
| Commit 24 m/min to Halden and re-plan Line 4 at six shifts a week                                                            | K. Li               | 29 May           |
| Replace the draft recipe and the 36 m/min target in PS-2240 with Table 1 and 24 m/min                                        | K. Li, M. King      | Before first run |
| Decide whether 36 m/min is worth pursuing. If so, request 8,500 scfm for Line 4 (9 months) and a vendor quotation for Zone 6 | A. Howell           | June             |
| First production: sample three lanes and inspect at 10x before release (section 5)                                           | L. Jackson, M. King | First run, July  |

#### 2. What the model predicts for PF-2240

The customer accepts any product from 23.8 to 26.2 g/m² made from 31 to 33% solids. The hardest case to dry is 26.2 g/m² at 31%, which carries 10% more solvent than the target. I call it the **worst in-spec coating** and have set the recipe on it, because a recipe set on the target would fail on lots we are entitled to ship.

Table 2. Draft and recommended recipes. Values in red break a limit.

|                                 | **Limit** | **Draft recipe, 36 m/min, target** | **Draft recipe, 36 m/min, worst** | **Table 1 recipe, 24 m/min, target** | **Table 1 recipe, 24 m/min, worst** | **Table 1 recipe, 25 m/min, worst** |
|---------------------------------|-----------|------------------------------------|-----------------------------------|--------------------------------------|-------------------------------------|-------------------------------------|
| Residual MEK, mg/m²             | 250       | **810**                            | **1,241**                         | 116                                  | 190                                 | 225                                 |
| Blister index                   | 1.0       | **1.12**                           | **1.24**                          | 0.85                                 | 0.88                                | 0.90                                |
| Highest web temperature, °C     | 100       | 95                                 | 95                                | 99                                   | 99                                  | 99                                  |
| Exhaust, Zones 1 / 2 / 3, % LFL | 40        | **58 / 46 / 42**                   | **60 / 48 / 46**                  | 37 / 34 / 18                         | 39 / 37 / 26                        | 39 / 38 / 29                        |
| Exhaust, Zones 4 / 5, % LFL     | 25        | 23 / 7                             | **31 / 11**                       | 6 / 2                                | 9 / 2                               | 11 / 3                              |
| Total exhaust, scfm             | 6,500     | 6,387                              | 6,387                             | 6,337                                | 6,337                               | 6,337                               |

The blister index is the highest MEK vapour pressure anywhere in the coating divided by the air pressure at the site (14.0 psia at 1,310 ft). Above 1.0 the solvent can boil inside the film. The exhaust limits are 40% LFL in zones with an analyzer and controller, and 25%, the general limit in NFPA 86, in Zones 4 and 5, which have none.

(picture: Three charts of web temperature, MEK in coating and blister index against distance for the draft and recommended recipes)

Figure 1. PF-2240 through the dryer. The draft recipe reaches Zone 4 with too much solvent still in the film, and blisters there.

##### What sets the speed

I searched for the fastest recipe that keeps every limit with a small design margin: residual 225 mg/m², blister index 0.90, web 99 °C, Zone 1 air 59 °C and exhaust 39.5% LFL. The answer is 25.1 m/min for the worst in-spec coating (26.5 with no margins). I then relaxed one limit at a time (Table 3). At target coat weight and solids the same search gives 28.2 m/min, and 29.8 with no margin at all. Neither is a speed to quote, because heavier or wetter in-spec lots would fail.

Table 3. Highest speed for the worst in-spec coating when one limit or one piece of equipment is changed

| **Change**                           | **m/min** | **Change**                               | **m/min** |
|--------------------------------------|-----------|------------------------------------------|-----------|
| None: existing dryer, design margins | 25.1      | Zone 4 and 5 fans +50% (CAR-26-014)      | 25.1      |
| Residual design limit raised 20%     | 26.1      | Zone 1 air limit raised 5 °C             | 25.2      |
| Web limit raised 5 °C                | 26.0      | All exhaust limits raised 5% LFL         | 25.1      |
| Blister design index raised to 1.0   | 25.5      | Exhaust allocation raised to 11,500 scfm | 25.1      |

##### CAR-26-014

At 24 m/min the web is within 1 °C of air temperature for the last 60% of Zone 4 and all of Zone 5. Fans 50% faster would lower the residual of the worst in-spec coating from 190 to 187 mg/m². On the draft recipe at 36 m/min they would lower it from 810 to 796 and raise the blister index from 1.12 to 1.17. The 2014 gain on PF-1800 came from Zones 1 and 2, where the coating is still wet and drying depends on heat from the air. That does not carry over to Zones 4 and 5. With 125 hp motors the velocity gain would be about 36%, not 50%, unless the present motors run below their rating; their load is not in the records I have.

(picture: Charts of residual MEK and blister index against line speed, and of highest speed against exhaust allocation)

Figure 2. Left and centre: Table 1 recipe at different speeds; bands hold 90% of outcomes. Right: highest speed against Line 4 exhaust, with five zones and with a 40 ft sixth zone.

##### Reaching 36 m/min

At 36 m/min the web brings in 44% more solvent than at 25 m/min, so exhaust becomes a limit as well as drying time. Table 4 shows that neither change reaches 36 m/min without the other.

Table 4. Highest speed with added equipment, all design margins kept, m/min

| **Equipment**                                       | **Line 4 exhaust, scfm** | **Worst in-spec coating** | **Target coating** |
|-----------------------------------------------------|--------------------------|---------------------------|--------------------|
| Existing five zones                                 | 6,500                    | 25.1                      | 28.2               |
| Existing five zones, more exhaust                   | 11,500                   | 25.1                      | 28.2               |
| Sixth zone, 40 ft, present exhaust                  | 6,500                    | 27.5                      | 30.4               |
| The same, with LFL analyzers added in Zones 4 and 5 | 6,500                    | 28.8                      | 31.9               |
| Sixth zone, 30 ft, more exhaust                     | 8,000                    | 31.2                      | 35.1               |
| Sixth zone, 40 ft, more exhaust                     | 8,000                    | 33.4                      | 37.6               |

With the 40 ft zone, the target coating needs at least 7,600 scfm at 36 m/min. I would request 8,500 to leave room for control. If the request went in on 1 June, the exhaust would be ready in March 2027 at the earliest. To cover the full specification at 36 m/min would take a zone of about 55 ft, and there are 42 ft of clear floor. The vendor must confirm that 40 ft fits. I have no cost for any of these items. If the permit change were refused, a sixth zone with analyzers in Zones 4 and 5 would still give about 29 m/min. When Line 2 is down, Line 4 already has 11,500 scfm (mode B), so the sixth zone alone would allow 36 m/min in those periods, on the same coating control. None is planned from July to December.

#### 3. Basis of the model

The model follows a square metre of web through the dryer. It solves for MEK diffusing through a coating that shrinks as it dries, evaporation at the surface, the heat balance on the web with air on both sides, and the solvent balance on the air in each zone. Plant, material and limit data come from L4-DRY-001, RDM-26-011, PS-2240 and EE-26-019. Two supplied data sets could not be used as they stood:

- **Heat transfer.** The manufacturer’s coefficients come from a dry heated plate. The trials show 83% of those values on the line.

- **Diffusion.** The correlation in RDM-26-011 was fitted at 40 to 60 °C. Its average error is small, but the error has a trend: measured values are 1.38 times the correlation at 40 °C and 0.85 times at 60 °C. Carried up to 95 °C it overstates diffusion 2.6 times. With both data sets as supplied, the model predicts 4 to 100 times too little residual MEK. I corrected the temperature dependence using the sorption data and the trials together. Ms. Santos should know of this.

Five constants were fitted: the two above (the diffusion correction has two constants), the effect of fan speed from run T11, and a mass transfer factor that has little influence. Exhaust readings were converted from actual to standard conditions at site pressure. I used historian averages for the 10 minutes before each sample, and measured batch solids, not set points. For T06 I used the true Zone 5 air temperature of 89 °C, because the zone was still heating to 95 °C when the sample was cut.

#### 4. How well it reproduces the March trials

Table 5. Trial runs: measured and predicted

| **Run**                   | **T01** | **T02** | **T03** | **T04** | **T05** | **T06** | **T07** | **T08** | **T09**     | **T10** | **T11** | **T12**     |
|---------------------------|---------|---------|---------|---------|---------|---------|---------|---------|-------------|---------|---------|-------------|
| Target coat, g/m²         | 12      | 12      | 12      | 16      | 16      | 16      | 20      | 20      | 20          | 20      | 16      | 22          |
| Speed, m/min              | 50      | 60      | 70      | 40      | 50      | 58      | 26      | 33      | 40          | 45      | 45      | 38          |
| Residual measured, mg/m²  | 65      | 54      | 30      | 127     | 94      | 124     | 257     | 159     | 158         | 297     | 113     | 328         |
| Residual predicted, mg/m² | 66      | 53      | 30      | 130     | 95      | 125     | 229     | 159     | 154         | 302     | 108     | 327         |
| Blister index             | 0.31    | 0.38    | 0.52    | 0.45    | 0.66    | 0.83    | 0.42    | 0.62    | 1.13        | 0.91    | 0.61    | 1.05        |
| Seen at rewinder          | clear   | clear   | clear   | clear   | clear   | clear   | clear   | clear   | **blister** | clear   | clear   | **blister** |

On the ten clear runs the model matches residual MEK to 4% (root mean square); the worst is T07, predicted 11% low. Web temperatures agree to 0.2 °C and exhaust readings to 0.2% LFL. The index separates the runs correctly: every run at 0.91 or below was clear, and both runs at 1.05 or above blistered. The model puts the peak in Zone 3 in both. Blisters were first seen at the Zone 3 exit in T09 and at about the Zone 3 to 4 transfer in T12, just downstream of that peak. The blistered runs were left out of the residual fit because bubbles change how solvent escapes.

The best test of a heavier coat is to predict one. Calibrated only on the 12 and 16 g/m² runs, the model predicts the five 20 and 22 g/m² runs within 12%, and four of the five within 4%.

(picture: Parity charts of residual MEK, web temperature and exhaust concentration)

Figure 3. Predicted against measured. Crosses show the model with the manufacturer’s coefficients and the RDM-26-011 correlation uncorrected.

#### 5. Confidence, and what could prove this wrong

I ran 200 cases at each speed with random errors in the fitted constants, the trial scatter, air set points (±0.5 °C), exhaust (±2%) and lane-to-lane spread. For the worst in-spec coating at 24 m/min the highest lane came out between 178 and 226 mg/m² in 90% of cases, and none failed. At 25 m/min 26% failed. The nearest trial to PF-2240 in speed, T07, came out 12% above the prediction. The same error would give 213 mg/m² at 24 m/min, inside the limit, but 253 at 25 m/min, outside it. My 95% figure for 24 m/min is lower than the calculation because it cannot count what we have not seen:

- PF-2240 is outside the trials in coat weight (22 g/m² was the heaviest), base (7 mil against 5 mil), and slightly in air temperature (99 against 96 °C) and speed.

- The blister limit rests on three runs: T10 clear at 0.91, T12 at 1.05 and T09 at 1.13. The recipe stays at or below 0.90.

- The recipe needs good control. Zone 2 or 3 air 3 °C high takes the blister index to about 0.95. Zones 4 and 5 both 3 °C low takes the worst in-spec coating to 229 mg/m². I suggest alarms at ±2 °C.

**Check on the first run.** At target coat weight and solids at 24 m/min, the highest lane should read 108 to 139 mg/m², with Zones 1 to 3 at about 37, 34 and 18% LFL. If the residual is above 150 mg/m², or any blister is seen, stop, and recalibrate the model before going on. I would not offer Halden a higher speed until several lots have confirmed these figures. If they show that we hold the coating within 25.5 g/m² and above 31.5% solids, the model allows about 26.8 m/min with no change to the customer’s ranges.

**Assumptions.** Lines 2 and 4 both coat throughout (EE-26-019 mode A). LFL limits apply to the worst in-spec coating. A new zone would perform like Zone 5 and have the same minimum exhaust. Start-ups, splices and speed changes are not modelled.

**The model** is Python source in the folder “model”. To run another coat weight, recipe or speed, edit cases.csv in Excel and run run_case.py; optimise.py finds the fastest recipe. README.md gives the steps.
