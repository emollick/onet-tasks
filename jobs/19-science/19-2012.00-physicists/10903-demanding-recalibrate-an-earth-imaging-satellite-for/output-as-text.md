# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## calculation/check\_outputs.py

[Open the file](output/calculation/check_outputs.py) · Python code, 3 KB

```
#!/usr/bin/env python3
"""Check a CPF and reissue list against SEI-ICD-0042 Rev C. Shares no code with sr2_calibrate.py.

Run:  python3 check_outputs.py <inputs folder> <output folder> <cpf version, e.g. 2.0> <last second, e.g. 2026-12-31T23:59:59Z>
"""
import sys, json, csv, datetime as dt
from pathlib import Path
import openpyxl

inp, out, ver, last = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
P = lambda s: dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
old = json.loads((inp / "sr2_cpf_v1.2.json").read_text()); new = json.loads((out / f"sr2_cpf_v{ver}.json").read_text(encoding="utf-8"))
BN = ["B", "G", "R", "RE", "N"]; fails = 0
def check(name, ok, note=""):
    global fails; fails += not ok; print(("ok    " if ok else "FAIL  ") + name, note)

check("top-level fields", list(new) == ["sensor", "cpf_version", "issued", "author", "esun_W_m2_um", "epochs"])
check("version, ISO issue date", new["cpf_version"] == ver and bool(dt.date.fromisoformat(new["issued"])))
check("ESUN unchanged", new["esun_W_m2_um"] == old["esun_W_m2_um"])
E = new["epochs"]
check("1 to 8 epochs", 1 <= len(E) <= 8, f"({len(E)})")
check("coverage", E[0]["start"] == "2025-10-15T00:00:00Z" and E[-1]["end"] == last)
check("each epoch starts 1 s after the last ends", all((P(b["start"]) - P(a["end"])).total_seconds() == 1 for a, b in zip(E, E[1:])))
check("all bands, four numbers each", all(list(e["bands"]) == BN and all(set(v) == {"K0", "K1_per_day", "dark_bias", "dark_rate"} and all(isinstance(x, (int, float)) for x in v.values()) for v in e["bands"].values()) for e in E))
ws = openpyxl.load_workbook(inp / "sr2_ops_log.xlsx")["events"]
log = {str(r[0])[:16]: r[2] for r in ws.iter_rows(min_row=2, values_only=True)}
for a, b in zip(E, E[1:]):
    n = (P(b["start"]) - P(a["start"])).total_seconds() / 86400
    step = {k: 100 * (b["bands"][k]["K0"] / (a["bands"][k]["K0"] + a["bands"][k]["K1_per_day"] * n) - 1) for k in BN}
    ev = log.get(b["start"][:16].replace("T", " "))
    check(f"K step at {b['start']}", max(map(abs, step.values())) <= 0.3 or ev is not None, " ".join(f"{k} {v:+.2f}%" for k, v in step.items()) + (f" | log: {ev}" if ev else " | no event"))

def rho(cpf, r, k):       # reflectance without the factors common to both files
    t = P(r["acquired_utc"]); x = float(r["tdi"]) * float(r["t_line_ms"])
    e = next((e for e in cpf["epochs"] if P(e["start"]) <= t <= P(e["end"])), None); p = e["bands"][k]
    return (float(r["q_med_" + k]) - p["dark_bias"] - p["dark_rate"] * x) / (p["K0"] + p["K1_per_day"] * (t - P(e["start"])).total_seconds() / 86400)
arch = list(csv.DictReader(open(inp / "archive_deliveries.csv"))); lst = list(csv.DictReader(open(out / "reissue_list.csv"))); bad = []
for r, l in zip(arch, lst):
    ch = {k: 100 * (rho(new, r, k) / rho(old, r, k) - 1) for k in BN if r["q_med_" + k]}
    w = max(ch, key=lambda k: abs(ch[k]))
    if (l["order_id"], l["reissue"], l["band"]) != (r["order_id"], "Y" if abs(ch[w]) > 3 else "N", w) or abs(float(l["largest_change_pct"]) - ch[w]) > 0.0051: bad.append(r["order_id"])
check("every order listed once, in order", [r["order_id"] for r in arch] == [l["order_id"] for l in lst], f"({len(lst)})")
check("reissue list recomputed from the files", not bad, str(bad) if bad else f"({sum(l['reissue']=='Y' for l in lst)} Y, {sum(l['reissue']=='N' for l in lst)} N)")
print("ALL CHECKS PASSED" if not fails else f"{fails} FAILED"); sys.exit(bool(fails))
```

## calculation/fit\_summary.txt

[Open the file](output/calculation/fit_summary.txt) · text, 6 KB

```
DARK  bias counts, rate counts/stage/ms (1 sigma), rms, collects
  B  cold   61.93 (0.09)    4.297 (0.027)  0.34  39
  B  warm   67.81 (0.10)   13.023 (0.032)  0.31  29
  G  cold   59.13 (0.09)    4.447 (0.025)  0.32  39
  G  warm   64.25 (0.11)   13.334 (0.034)  0.33  29
  N  cold   66.03 (0.08)    4.681 (0.024)  0.30  39
  N  warm   72.48 (0.10)   14.382 (0.030)  0.29  29
  R  cold   63.41 (0.10)    4.510 (0.027)  0.35  39
  R  warm   70.20 (0.11)   13.780 (0.034)  0.33  29
  RE cold   60.08 (0.11)    4.445 (0.030)  0.38  39
  RE warm   65.87 (0.12)   13.321 (0.036)  0.35  29

MATCHUPS  273 pairs, 12 screened out: L0033, L0055, L0072, S0044, S0066, S0105, S0117, S0120, S0128, S0130, S0147, S0151
  254 SR-2 scenes used

ADOPTED FIT: chi2 1272.7 / 1167 dof;  rms % B 0.89 G 0.93 R 0.95 RE 1.05 N 0.89
  k0_B         0.9844  +/- 0.0022
  k0_G         1.0075  +/- 0.0015
  k0_R         0.9917  +/- 0.0015
  k0_RE        1.0124  +/- 0.0009
  k0_N         0.9821  +/- 0.0007
  a_B          0.0599  +/- 0.0024
  a_G          0.0321  +/- 0.0019
  a_R          0.0104  +/- 0.0021
  a_RE         0.0000  +/- 0.0000  (fixed)
  a_N          0.0000  +/- 0.0000  (fixed)
  F_B          1.0000  +/- 0.0000  (fixed)
  F_G          1.0000  +/- 0.0000  (fixed)
  F_R          1.0017  +/- 0.0011
  F_RE         1.0082  +/- 0.0014
  F_N          1.0213  +/- 0.0010
  tau_days    72.8674  +/- 8.6174
  c_res        0.1119  +/- 0.0398
  amp          0.5432  +/- 0.0479
  tau_after   60.0000  +/- 0.0000  (not used)

all bands free: chi2 1267.2 / 1163 dof;  rms % B 0.90 G 0.92 R 0.95 RE 1.04 N 0.89
  k0_B         0.9851  +/- 0.0025
  k0_G         1.0069  +/- 0.0021
  k0_R         0.9920  +/- 0.0021
  k0_RE        1.0141  +/- 0.0025
  k0_N         0.9824  +/- 0.0018
  a_B          0.0619  +/- 0.0033
  a_G          0.0325  +/- 0.0029
  a_R          0.0117  +/- 0.0031
  a_RE         0.0035  +/- 0.0036
  a_N          0.0013  +/- 0.0027
  F_B          1.0022  +/- 0.0025
  F_G          1.0028  +/- 0.0017
  F_R          1.0030  +/- 0.0015
  F_RE         1.0088  +/- 0.0017
  F_N          1.0222  +/- 0.0013
  tau_days    73.6129  +/- 8.7963
  c_res        0.1417  +/- 0.0514
  amp          0.5383  +/- 0.0482
  tau_after   60.0000  +/- 0.0000  (not used)

own time constant after bake: chi2 1270.6 / 1166 dof;  rms % B 0.89 G 0.93 R 0.95 RE 1.05 N 0.89
  k0_B         0.9837  +/- 0.0022
  k0_G         1.0071  +/- 0.0015
  k0_R         0.9916  +/- 0.0015
  k0_RE        1.0124  +/- 0.0009
  k0_N         0.9821  +/- 0.0007
  a_B          0.0604  +/- 0.0026
  a_G          0.0324  +/- 0.0020
  a_R          0.0105  +/- 0.0022
  a_RE         0.0000  +/- 0.0000  (fixed)
  a_N          0.0000  +/- 0.0000  (fixed)
  F_B          1.0000  +/- 0.0000  (fixed)
  F_G          1.0000  +/- 0.0000  (fixed)
  F_R          1.0018  +/- 0.0011
  F_RE         1.0083  +/- 0.0014
  F_N          1.0213  +/- 0.0010
  tau_days    77.2366  +/- 10.1324
  c_res        0.0594  +/- 0.0558
  amp          0.5053  +/- 0.0454
  tau_after   49.0132  +/- 12.7425

straight-line growth after bake: chi2 1290.3 / 1167 dof;  rms % B 0.91 G 0.93 R 0.95 RE 1.05 N 0.89
  k0_B         0.9838  +/- 0.0022
  k0_G         1.0071  +/- 0.0015
  k0_R         0.9916  +/- 0.0015
  k0_RE        1.0126  +/- 0.0009
  k0_N         0.9822  +/- 0.0007
  a_B          0.0604  +/- 0.0026
  a_G          0.0324  +/- 0.0020
  a_R          0.0105  +/- 0.0022
  a_RE         0.0000  +/- 0.0000  (fixed)
  a_N          0.0000  +/- 0.0000  (fixed)
  F_B          1.0000  +/- 0.0000  (fixed)
  F_G          1.0000  +/- 0.0000  (fixed)
  F_R          1.0015  +/- 0.0011
  F_RE         1.0079  +/- 0.0014
  F_N          1.0210  +/- 0.0010
  tau_days    77.2254  +/- 10.2039
  c_res        0.1894  +/- 0.0425
  amp          0.0030  +/- 0.0003
  tau_after   60.0000  +/- 0.0000  (not used)

MEAN OFFSET of each reference from the fit, percent
  B  L9  B2  +0.00 +/- 0.09
  B  S2B B2  -0.01 +/- 0.07
  G  L9  B3  +0.04 +/- 0.10
  G  S2B B3  -0.02 +/- 0.07
  N  L9  B5  -0.01 +/- 0.10
  N  S2B B8  -0.01 +/- 0.07
  N  S2B B8A +0.05 +/- 0.07
  R  L9  B4  +0.05 +/- 0.10
  R  S2B B4  -0.02 +/- 0.08
  RE S2B B5  -0.00 +/- 0.08
  95th percentile |residual|, percent: B 1.9 G 1.8 R 1.8 RE 1.9 N 1.7

HINDCAST  fit through 30 June, mean error 1 Aug - 8 Sep, percent: B +0.26 G +0.43 R +0.27 RE +0.09 N +0.11

CPF vs fitted curve: largest difference, percent
  E1 B 0.17 G 0.09 R 0.03 RE 0.00 N 0.00
  E2 B 0.15 G 0.08 R 0.03 RE 0.00 N 0.00
  E3 B 0.10 G 0.05 R 0.02 RE 0.00 N 0.00
  E4 B 0.21 G 0.11 R 0.04 RE 0.00 N 0.00
  E5 B 0.14 G 0.08 R 0.02 RE 0.00 N 0.00
  E6 B 0.05 G 0.03 R 0.01 RE 0.00 N 0.00
  E7 B 0.04 G 0.02 R 0.01 RE 0.00 N 0.00

K RELATIVE TO CPF v1.2 (adopted fit) and statistical 1 sigma in percent
  launch 2025-10-15      B 0.9844(0.22) G 1.0075(0.15) R 0.9917(0.16) RE 1.0124(0.09) N 0.9821(0.07)
  before bake 2026-04-20 B 0.9314(0.14) G 0.9780(0.11) R 0.9822(0.10) RE 1.0124(0.09) N 0.9821(0.07)
  after bake 2026-04-25  B 0.9770(0.17) G 1.0034(0.12) R 0.9921(0.11) RE 1.0207(0.11) N 1.0030(0.08)
  now 2026-09-25         B 0.9502(0.13) G 0.9886(0.09) R 0.9873(0.10) RE 1.0207(0.11) N 1.0030(0.08)
  Q4 start 2026-10-01    B 0.9499(0.14) G 0.9884(0.09) R 0.9872(0.10) RE 1.0207(0.11) N 1.0030(0.08)
  Q4 end 2026-12-31      B 0.9474(0.18) G 0.9870(0.11) R 0.9868(0.11) RE 1.0207(0.11) N 1.0030(0.08)
  at T_END with the alternatives, percent from adopted: own tau B +0.36 G +0.19 R +0.06 RE +0.00 N +0.00 | straight line B -2.01 G -1.08 R -0.37 RE -0.02 N -0.02

UNCERTAINTY at 31 Dec 2026, percent
band  reference  spectral  view_angle  tdi  fit  forecast_shape  total_1s  total_95  own_1s
   B        3.0       0.5         0.5  0.5 0.18            0.36      3.15      6.30    0.95
   G        3.0       0.5         0.5  0.5 0.11            0.19      3.13      6.26    0.89
   R        3.0       0.5         0.5  0.5 0.11            0.06      3.12      6.25    0.87
  RE        3.0       1.0         0.5  0.5 0.11            0.00      3.24      6.48    1.23
   N        3.0       0.5         0.5  0.5 0.08            0.00      3.12      6.25    0.87

ORDERS  194, reissue 123
reissue   N   Y
epoch          
E1       22  10
E2        4  27
E3        9  34
E4       30  26
E5        4   6
E6        2  20
within 0.3 of the 3 % limit: 
```

## calculation/gain\_history.png

[Open the file](output/calculation/gain_history.png) · picture, 156 KB

Picture, 2244 x 561 pixels (156 KB).

## calculation/matchup\_gains.csv

[Open the file](output/calculation/matchup_gains.csv) · CSV table, 223 KB

| match\_id | scene | ref | ref\_band | band | site | t | day | state | tdi | ref\_rho | sbaf | angle\_factor | L\_pred | K | ref\_cv |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L0001 | SR2\_20251017T103056 | L9 | B2 | B | Algeria 3 | 2025-10-17T10:30:56Z | 2.43815 | cold | 8 | 0.22457 | 1.01873 | 0.9929 | 107.87356 | 8.89123 | 1.42 |
| L0001 | SR2\_20251017T103056 | L9 | B3 | G | Algeria 3 | 2025-10-17T10:30:56Z | 2.43815 | cold | 8 | 0.31009 | 0.9986 | 0.99309 | 136.42712 | 9.91278 | 1.42 |
| L0001 | SR2\_20251017T103056 | L9 | B4 | R | Algeria 3 | 2025-10-17T10:30:56Z | 2.43815 | cold | 8 | 0.41936 | 0.99984 | 0.9933 | 154.83425 | 10.84409 | 1.42 |
| L0001 | SR2\_20251017T103056 | L9 | B5 | N | Algeria 3 | 2025-10-17T10:30:56Z | 2.43815 | cold | 8 | 0.52949 | 0.92989 | 0.99347 | 125.92014 | 8.00046 | 1.42 |
| L0002 | SR2\_20251021T092547 | L9 | B2 | B | Libya 4 | 2025-10-21T09:25:47Z | 6.39291 | cold | 8 | 0.22601 | 1.01966 | 0.99798 | 109.82731 | 8.92842 | 0.86 |
| L0002 | SR2\_20251021T092547 | L9 | B3 | G | Libya 4 | 2025-10-21T09:25:47Z | 6.39291 | cold | 8 | 0.31478 | 0.99866 | 0.99808 | 139.96923 | 9.97 | 0.86 |
| L0002 | SR2\_20251021T092547 | L9 | B4 | R | Libya 4 | 2025-10-21T09:25:47Z | 6.39291 | cold | 8 | 0.42884 | 0.99996 | 0.9982 | 160.02605 | 11.07032 | 0.86 |
| L0002 | SR2\_20251021T092547 | L9 | B5 | N | Libya 4 | 2025-10-21T09:25:47Z | 6.39291 | cold | 8 | 0.55264 | 0.93074 | 0.99827 | 132.91872 | 8.07431 | 0.86 |
| L0003 | SR2\_20251021T104554 | L9 | B2 | B | Algeria 5 | 2025-10-21T10:45:54Z | 6.44854 | cold | 8 | 0.21992 | 1.01801 | 1.01623 | 104.14835 | 8.90971 | 1.13 |
| L0003 | SR2\_20251021T104554 | L9 | B3 | G | Algeria 5 | 2025-10-21T10:45:54Z | 6.44854 | cold | 8 | 0.29834 | 0.99832 | 1.01617 | 129.43012 | 10.02366 | 1.13 |
| L0003 | SR2\_20251021T104554 | L9 | B4 | R | Algeria 5 | 2025-10-21T10:45:54Z | 6.44854 | cold | 8 | 0.40155 | 1.00014 | 1.01602 | 146.22782 | 10.91259 | 1.13 |
| L0003 | SR2\_20251021T104554 | L9 | B5 | N | Algeria 5 | 2025-10-21T10:45:54Z | 6.44854 | cold | 8 | 0.51186 | 0.92685 | 1.01584 | 119.59179 | 8.0793 | 1.13 |
| L0004 | SR2\_20251029T095955 | L9 | B2 | B | Libya 1 | 2025-10-29T09:59:55Z | 14.41661 | cold | 8 | 0.21965 | 1.02076 | 1.00833 | 109.94292 | 8.86543 | 1.27 |
| L0004 | SR2\_20251029T095955 | L9 | B3 | G | Libya 1 | 2025-10-29T09:59:55Z | 14.41661 | cold | 8 | 0.32105 | 0.99898 | 1.00857 | 146.95767 | 9.78981 | 1.27 |
| L0004 | SR2\_20251029T095955 | L9 | B4 | R | Libya 1 | 2025-10-29T09:59:55Z | 14.41661 | cold | 8 | 0.4591 | 1.00046 | 1.00879 | 176.40434 | 10.8626 | 1.27 |
| L0004 | SR2\_20251029T095955 | L9 | B5 | N | Libya 1 | 2025-10-29T09:59:55Z | 14.41661 | cold | 8 | 0.58586 | 0.93145 | 1.0088 | 145.12496 | 7.98245 | 1.27 |
| L0005 | SR2\_20251102T113321 | L9 | B2 | B | Mauritania 2 | 2025-11-02T11:33:21Z | 18.48149 | cold | 8 | 0.20762 | 1.01985 | 0.99661 | 106.51949 | 8.83 | 1.2 |
| L0005 | SR2\_20251102T113321 | L9 | B3 | G | Mauritania 2 | 2025-11-02T11:33:21Z | 18.48149 | cold | 8 | 0.29753 | 0.9982 | 0.99677 | 139.59565 | 9.81313 | 1.2 |
| L0005 | SR2\_20251102T113321 | L9 | B4 | R | Mauritania 2 | 2025-11-02T11:33:21Z | 18.48149 | cold | 8 | 0.4213 | 1.00104 | 0.99695 | 166.14546 | 10.87221 | 1.2 |
| L0005 | SR2\_20251102T113321 | L9 | B5 | N | Mauritania 2 | 2025-11-02T11:33:21Z | 18.48149 | cold | 8 | 0.5389 | 0.93107 | 0.99707 | 136.89064 | 8.12263 | 1.2 |
| L0006 | SR2\_20251105T091844 | L9 | B2 | B | Libya 4 | 2025-11-05T09:18:44Z | 21.38801 | cold | 8 | 0.22962 | 1.01966 | 0.99167 | 102.59324 | 8.69085 | 1.35 |
| L0006 | SR2\_20251105T091844 | L9 | B3 | G | Libya 4 | 2025-11-05T09:18:44Z | 21.38801 | cold | 8 | 0.32007 | 0.99866 | 0.99182 | 130.86227 | 9.77998 | 1.35 |
| L0006 | SR2\_20251105T091844 | L9 | B4 | R | Libya 4 | 2025-11-05T09:18:44Z | 21.38801 | cold | 8 | 0.43764 | 0.99995 | 0.99199 | 150.1657 | 10.80922 | 1.35 |
| L0006 | SR2\_20251105T091844 | L9 | B5 | N | Libya 4 | 2025-11-05T09:18:44Z | 21.38801 | cold | 8 | 0.56065 | 0.92926 | 0.99216 | 123.81045 | 7.9665 | 1.35 |
| L0007 | SR2\_20251107T104424 | L9 | B2 | B | Algeria 5 | 2025-11-07T10:44:24Z | 23.4475 | cold | 8 | 0.22028 | 1.01801 | 0.99845 | 93.70505 | 8.79424 | 1.18 |
| L0007 | SR2\_20251107T104424 | L9 | B3 | G | Algeria 5 | 2025-11-07T10:44:24Z | 23.4475 | cold | 8 | 0.29926 | 0.99832 | 0.99865 | 116.64927 | 9.96637 | 1.18 |
| L0007 | SR2\_20251107T104424 | L9 | B4 | R | Algeria 5 | 2025-11-07T10:44:24Z | 23.4475 | cold | 8 | 0.39654 | 1.00017 | 0.99887 | 129.79841 | 10.91552 | 1.18 |
| L0007 | SR2\_20251107T104424 | L9 | B5 | N | Algeria 5 | 2025-11-07T10:44:24Z | 23.4475 | cold | 8 | 0.50894 | 0.92908 | 0.999 | 107.16723 | 8.06263 | 1.18 |
| L0008 | SR2\_20251118T111926 | L9 | B2 | B | Mauritania 1 | 2025-11-18T11:19:26Z | 34.47183 | cold | 8 | 0.20888 | 1.01914 | 0.99459 | 101.2788 | 8.7992 | 1.22 |
| L0008 | SR2\_20251118T111926 | L9 | B3 | G | Mauritania 1 | 2025-11-18T11:19:26Z | 34.47183 | cold | 8 | 0.29819 | 0.99789 | 0.99466 | 132.26222 | 9.83386 | 1.22 |
| L0008 | SR2\_20251118T111926 | L9 | B4 | R | Mauritania 1 | 2025-11-18T11:19:26Z | 34.47183 | cold | 8 | 0.4133 | 1.0008 | 0.99473 | 154.07807 | 10.71887 | 1.22 |
| L0008 | SR2\_20251118T111926 | L9 | B5 | N | Mauritania 1 | 2025-11-18T11:19:26Z | 34.47183 | cold | 8 | 0.53761 | 0.92621 | 0.99483 | 128.44986 | 7.93195 | 1.22 |
| L0009 | SR2\_20251119T101604 | L9 | B2 | B | Algeria 3 | 2025-11-19T10:16:04Z | 35.42782 | cold | 8 | 0.2277 | 1.01873 | 0.99033 | 90.97031 | 8.68736 | 1.13 |
| L0009 | SR2\_20251119T101604 | L9 | B3 | G | Algeria 3 | 2025-11-19T10:16:04Z | 35.42782 | cold | 8 | 0.31309 | 0.9986 | 0.99056 | 114.57182 | 9.76518 | 1.13 |
| L0009 | SR2\_20251119T101604 | L9 | B4 | R | Algeria 3 | 2025-11-19T10:16:04Z | 35.42782 | cold | 8 | 0.42223 | 0.99991 | 0.9908 | 129.68138 | 10.79589 | 1.13 |
| L0009 | SR2\_20251119T101604 | L9 | B5 | N | Algeria 3 | 2025-11-19T10:16:04Z | 35.42782 | cold | 8 | 0.53369 | 0.93512 | 0.99101 | 106.16835 | 7.98531 | 1.13 |
| L0010 | SR2\_20251121T092007 | L9 | B2 | B | Libya 4 | 2025-11-21T09:20:07Z | 37.38897 | cold | 8 | 0.23004 | 1.01966 | 1.012 | 97.54764 | 8.74469 | 1.34 |
| L0010 | SR2\_20251121T092007 | L9 | B3 | G | Libya 4 | 2025-11-21T09:20:07Z | 37.38897 | cold | 8 | 0.321 | 0.99866 | 1.01196 | 124.53866 | 9.74909 | 1.34 |
| L0010 | SR2\_20251121T092007 | L9 | B4 | R | Libya 4 | 2025-11-21T09:20:07Z | 37.38897 | cold | 8 | 0.44049 | 0.99996 | 1.0119 | 143.38977 | 10.87851 | 1.34 |
| L0010 | SR2\_20251121T092007 | L9 | B5 | N | Libya 4 | 2025-11-21T09:20:07Z | 37.38897 | cold | 8 | 0.55957 | 0.93028 | 1.01176 | 117.32212 | 8.01182 | 1.34 |
| L0011 | SR2\_20251123T105147 | L9 | B2 | B | Algeria 5 | 2025-11-23T10:51:47Z | 39.45263 | cold | 8 | 0.22352 | 1.01801 | 1.00815 | 89.4067 | 8.87647 | 1.32 |
| L0011 | SR2\_20251123T105147 | L9 | B3 | G | Algeria 5 | 2025-11-23T10:51:47Z | 39.45263 | cold | 8 | 0.30413 | 0.99832 | 1.00804 | 111.43184 | 9.9411 | 1.32 |
| L0011 | SR2\_20251123T105147 | L9 | B4 | R | Algeria 5 | 2025-11-23T10:51:47Z | 39.45263 | cold | 8 | 0.40806 | 1.00016 | 1.00788 | 125.50285 | 11.04249 | 1.32 |
| L0011 | SR2\_20251123T105147 | L9 | B5 | N | Algeria 5 | 2025-11-23T10:51:47Z | 39.45263 | cold | 8 | 0.52335 | 0.92809 | 1.00774 | 103.41081 | 8.22201 | 1.32 |
| L0012 | SR2\_20251201T095450 | L9 | B2 | B | Libya 1 | 2025-12-01T09:54:50Z | 47.41308 | cold | 8 | 0.21438 | 1.02076 | 1.00162 | 93.33519 | 8.76207 | 1.16 |
| L0012 | SR2\_20251201T095450 | L9 | B3 | G | Libya 1 | 2025-12-01T09:54:50Z | 47.41308 | cold | 8 | 0.31238 | 0.99898 | 1.00193 | 124.38182 | 9.72931 | 1.16 |
| L0012 | SR2\_20251201T095450 | L9 | B4 | R | Libya 1 | 2025-12-01T09:54:50Z | 47.41308 | cold | 8 | 0.44614 | 1.00051 | 1.00227 | 149.14237 | 10.98085 | 1.16 |
| L0012 | SR2\_20251201T095450 | L9 | B5 | N | Libya 1 | 2025-12-01T09:54:50Z | 47.41308 | cold | 8 | 0.57151 | 0.93551 | 1.00241 | 123.71588 | 8.11245 | 1.16 |
| L0013 | SR2\_20251203T111104 | L9 | B2 | B | Mauritania 2 | 2025-12-03T11:11:04Z | 49.46602 | cold | 8 | 0.21017 | 1.01985 | 1.00638 | 95.41089 | 8.62563 | 1.48 |
| L0013 | SR2\_20251203T111104 | L9 | B3 | G | Mauritania 2 | 2025-12-03T11:11:04Z | 49.46602 | cold | 8 | 0.30266 | 0.9982 | 1.00649 | 125.64256 | 9.60144 | 1.48 |
| L0013 | SR2\_20251203T111104 | L9 | B4 | R | Mauritania 2 | 2025-12-03T11:11:04Z | 49.46602 | cold | 8 | 0.42276 | 1.00106 | 1.00661 | 147.50922 | 10.77698 | 1.48 |
| L0013 | SR2\_20251203T111104 | L9 | B5 | N | Mauritania 2 | 2025-12-03T11:11:04Z | 49.46602 | cold | 8 | 0.54272 | 0.93292 | 1.00661 | 122.19976 | 8.01775 | 1.48 |
| L0014 | SR2\_20251203T113101 | L9 | B2 | B | Mauritania 1 | 2025-12-03T11:31:01Z | 49.47987 | cold | 8 | 0.20339 | 1.01914 | 0.99696 | 96.13428 | 8.7925 | 1.13 |
| L0014 | SR2\_20251203T113101 | L9 | B3 | G | Mauritania 1 | 2025-12-03T11:31:01Z | 49.47987 | cold | 8 | 0.28809 | 0.99789 | 0.99704 | 124.56855 | 9.86166 | 1.13 |
| L0014 | SR2\_20251203T113101 | L9 | B4 | R | Mauritania 1 | 2025-12-03T11:31:01Z | 49.47987 | cold | 8 | 0.40023 | 1.00082 | 0.99715 | 145.46581 | 10.91228 | 1.13 |
| L0014 | SR2\_20251203T113101 | L9 | B5 | N | Mauritania 1 | 2025-12-03T11:31:01Z | 49.47987 | cold | 8 | 0.51519 | 0.92814 | 0.99723 | 120.24966 | 8.14225 | 1.13 |
| L0015 | SR2\_20251204T102522 | L9 | B2 | B | Algeria 3 | 2025-12-04T10:25:22Z | 50.43428 | cold | 8 | 0.22801 | 1.01873 | 0.99884 | 87.45564 | 8.81379 | 1.3 |
| L0015 | SR2\_20251204T102522 | L9 | B3 | G | Algeria 3 | 2025-12-04T10:25:22Z | 50.43428 | cold | 8 | 0.31383 | 0.9986 | 0.99896 | 110.24432 | 9.84046 | 1.3 |
| L0015 | SR2\_20251204T102522 | L9 | B4 | R | Algeria 3 | 2025-12-04T10:25:22Z | 50.43428 | cold | 8 | 0.42367 | 0.99986 | 0.9991 | 124.8946 | 10.91797 | 1.3 |

… (1,381 more rows and more columns in the original file)

## calculation/orders\_all\_bands.csv

[Open the file](output/calculation/orders_all_bands.csv) · CSV table, 25 KB

| order\_id | acquired\_utc | cover | tdi | chg\_B | gain\_only\_B | dark\_only\_B | chg\_G | gain\_only\_G | dark\_only\_G | chg\_R | gain\_only\_R | dark\_only\_R | chg\_N | gain\_only\_N | dark\_only\_N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SO-26002 | 2025-10-17T17:39:51Z | rangeland | 24 | 1.909 | 1.921 | -0.011 | -0.58 | -0.567 | -0.013 | 0.898 | 0.897 | 0.001 | 1.818 | 1.823 | -0.005 |
| SO-26004 | 2025-10-20T17:23:51Z | bare soil | 24 |   |   |   |   |   |   | 0.929 | 0.928 | 0.001 | 1.818 | 1.823 | -0.005 |
| SO-26006 | 2025-10-21T17:36:10Z | reservoir | 64 | 2.162 | 2.164 | -0.002 | -0.44 | -0.439 | -0.001 |   |   |   |   |   |   |
| SO-26009 | 2025-10-24T17:30:03Z | reservoir | 64 | 2.344 | 2.346 | -0.003 | -0.345 | -0.343 | -0.001 |   |   |   |   |   |   |
| SO-26014 | 2025-10-25T16:59:49Z | bare soil | 24 | 2.393 | 2.406 | -0.013 | -0.329 | -0.312 | -0.017 | 0.982 | 0.981 | 0.001 | 1.817 | 1.823 | -0.006 |
| SO-26016 | 2025-10-26T17:20:08Z | alfalfa | 32 | 2.455 | 2.468 | -0.013 | -0.298 | -0.28 | -0.018 | 0.996 | 0.991 | 0.005 | 1.82 | 1.823 | -0.004 |
| SO-26020 | 2025-10-26T17:25:31Z | reservoir | 64 | 2.466 | 2.469 | -0.003 | -0.281 | -0.279 | -0.002 | 0.999 | 0.991 | 0.008 | 1.761 | 1.823 | -0.061 |
| SO-26021 | 2025-10-27T17:13:41Z | alfalfa | 32 |   |   |   |   |   |   | 1.005 | 1.002 | 0.003 | 1.821 | 1.823 | -0.003 |
| SO-26026 | 2025-10-27T17:51:14Z | rangeland | 16 | 2.511 | 2.531 | -0.02 | -0.275 | -0.247 | -0.028 | 1.003 | 1.002 | 0.001 | 1.817 | 1.823 | -0.007 |
| SO-26028 | 2025-10-28T17:28:50Z | alfalfa | 32 | 2.581 | 2.591 | -0.01 | -0.227 | -0.215 | -0.012 | 1.016 | 1.013 | 0.004 | 1.82 | 1.823 | -0.003 |
| SO-26032 | 2025-10-28T17:32:35Z | alfalfa | 32 | 2.581 | 2.592 | -0.011 | -0.227 | -0.215 | -0.012 | 1.017 | 1.013 | 0.004 | 1.82 | 1.823 | -0.003 |
| SO-26033 | 2025-10-28T17:33:46Z | bare soil | 16 | 2.572 | 2.592 | -0.019 | -0.24 | -0.215 | -0.025 | 1.013 | 1.013 | 0.001 |   |   |   |
| SO-26037 | 2025-10-29T17:25:48Z | alfalfa | 32 | 2.643 | 2.653 | -0.01 | -0.194 | -0.183 | -0.011 | 1.027 | 1.023 | 0.004 | 1.82 | 1.823 | -0.003 |
| SO-26040 | 2025-10-30T17:06:28Z | bare soil | 16 | 2.693 | 2.713 | -0.019 | -0.179 | -0.151 | -0.028 | 1.034 | 1.034 | 0.001 |   |   |   |
| SO-26044 | 2025-10-31T17:15:08Z | alfalfa | 32 |   |   |   |   |   |   | 1.049 | 1.044 | 0.004 | 1.82 | 1.823 | -0.003 |
| SO-26047 | 2025-11-10T15:14:58Z | soybean | 24 |   |   |   |   |   |   | 1.151 | 1.149 | 0.002 | 1.822 | 1.823 | -0.002 |
| SO-26049 | 2025-11-11T17:41:11Z | alfalfa | 32 |   |   |   |   |   |   | 1.164 | 1.161 | 0.004 | 1.82 | 1.823 | -0.003 |
| SO-26052 | 2025-11-12T14:28:46Z | rangeland | 16 | 3.502 | 3.513 | -0.011 | 0.251 | 0.265 | -0.014 | 1.17 | 1.17 | 0.001 | 1.819 | 1.823 | -0.004 |
| SO-26055 | 2025-11-12T14:48:25Z | rangeland | 16 |   |   |   |   |   |   | 1.17 | 1.17 | 0.001 | 1.82 | 1.823 | -0.004 |
| SO-26057 | 2025-11-15T17:23:49Z | urban | 16 | 3.688 | 3.709 | -0.02 | 0.337 | 0.366 | -0.029 | 1.204 | 1.203 | 0.001 |   |   |   |
| SO-26060 | 2025-11-16T15:15:44Z | soybean | 24 |   |   |   |   |   |   | 1.214 | 1.213 | 0.002 | 1.822 | 1.823 | -0.001 |
| SO-26063 | 2025-11-16T15:20:19Z | bare soil | 16 |   |   |   |   |   |   | 1.213 | 1.213 | 0.0 | 1.819 | 1.823 | -0.004 |
| SO-26067 | 2025-11-17T14:57:01Z | corn | 32 | 3.822 | 3.828 | -0.006 | 0.42 | 0.427 | -0.008 | 1.225 | 1.223 | 0.002 | 1.821 | 1.823 | -0.002 |
| SO-26070 | 2025-11-20T17:39:09Z | bare soil | 16 | 4.001 | 4.024 | -0.022 | 0.498 | 0.529 | -0.031 | 1.257 | 1.256 | 0.001 |   |   |   |
| SO-26072 | 2025-11-22T17:28:15Z | alfalfa | 32 |   |   |   |   |   |   | 1.281 | 1.277 | 0.004 | 1.819 | 1.823 | -0.004 |
| SO-26077 | 2025-11-23T17:24:43Z | urban | 16 | 4.195 | 4.213 | -0.018 | 0.593 | 0.626 | -0.033 | 1.289 | 1.288 | 0.001 | 1.811 | 1.823 | -0.012 |
| SO-26078 | 2025-11-26T17:27:22Z | bare soil | 24 | 4.384 | 4.404 | -0.019 | 0.701 | 0.724 | -0.023 | 1.321 | 1.32 | 0.002 |   |   |   |
| SO-26082 | 2025-11-27T14:33:28Z | soybean | 24 |   |   |   |   |   |   | 1.33 | 1.329 | 0.002 | 1.822 | 1.823 | -0.002 |
| SO-26086 | 2025-11-27T17:27:29Z | bare soil | 16 | 4.446 | 4.468 | -0.02 | 0.727 | 0.757 | -0.03 | 1.331 | 1.33 | 0.001 | 1.813 | 1.823 | -0.01 |
| SO-26087 | 2025-11-27T17:29:33Z | reservoir | 64 | 4.464 | 4.468 | -0.003 | 0.755 | 0.757 | -0.002 | 1.34 | 1.33 | 0.01 |   |   |   |
| SO-26090 | 2025-11-27T17:35:12Z | reservoir | 64 | 4.466 | 4.468 | -0.002 | 0.757 | 0.757 | 0.0 | 1.338 | 1.33 | 0.008 |   |   |   |
| SO-26093 | 2025-11-28T14:41:42Z | soybean | 32 | 4.517 | 4.524 | -0.006 | 0.778 | 0.786 | -0.008 | 1.342 | 1.34 | 0.003 | 1.821 | 1.823 | -0.002 |
| SO-26098 | 2025-12-07T17:08:07Z | stubble/snow | 4 | 4.842 | 4.874 | -0.03 | 0.914 | 0.967 | -0.052 | 1.397 | 1.399 | -0.001 |   |   |   |
| SO-26099 | 2025-12-09T14:47:45Z | bare soil | 24 |   |   |   |   |   |   | 1.409 | 1.408 | 0.001 | 1.82 | 1.823 | -0.003 |
| SO-26102 | 2025-12-10T17:25:46Z | urban | 16 | 4.938 | 4.963 | -0.023 | 0.979 | 1.013 | -0.034 | 1.415 | 1.414 | 0.001 | 1.81 | 1.823 | -0.013 |
| SO-26106 | 2025-12-11T14:21:37Z | rangeland | 24 | 4.981 | 4.988 | -0.007 | 1.018 | 1.026 | -0.008 | 1.419 | 1.418 | 0.001 | 1.82 | 1.823 | -0.003 |
| SO-26108 | 2025-12-12T17:26:31Z | stubble/snow | 4 | 4.994 | 5.022 | -0.026 | 1.003 | 1.044 | -0.04 | 1.422 | 1.424 | -0.001 |   |   |   |
| SO-26112 | 2025-12-14T15:09:16Z | soybean | 32 | 5.072 | 5.078 | -0.006 | 1.065 | 1.073 | -0.008 | 1.436 | 1.433 | 0.002 | 1.821 | 1.823 | -0.002 |
| SO-26116 | 2025-12-15T17:17:45Z | stubble/snow | 4 | 5.083 | 5.111 | -0.026 | 1.044 | 1.089 | -0.045 | 1.437 | 1.439 | -0.001 | 1.807 | 1.823 | -0.016 |
| SO-26119 | 2025-12-15T17:26:20Z | stubble/snow | 4 | 5.084 | 5.111 | -0.025 | 1.051 | 1.089 | -0.038 | 1.438 | 1.439 | -0.001 |   |   |   |
| SO-26121 | 2025-12-19T17:16:58Z | stubble/snow | 4 | 5.199 | 5.229 | -0.029 | 1.108 | 1.151 | -0.043 | 1.457 | 1.459 | -0.001 |   |   |   |
| SO-26123 | 2025-12-21T17:44:02Z | bare soil | 24 | 5.275 | 5.289 | -0.014 | 1.164 | 1.182 | -0.017 | 1.47 | 1.469 | 0.002 | 1.816 | 1.823 | -0.008 |
| SO-26126 | 2025-12-22T17:09:25Z | stubble/snow | 4 | 5.295 | 5.318 | -0.022 | 1.158 | 1.197 | -0.038 | 1.473 | 1.474 | -0.001 |   |   |   |
| SO-26130 | 2025-12-24T17:26:12Z | stubble/snow | 4 | 5.352 | 5.378 | -0.025 | 1.184 | 1.227 | -0.043 | 1.483 | 1.484 | -0.001 | 1.81 | 1.823 | -0.013 |
| SO-26134 | 2025-12-27T14:39:06Z | bare soil | 24 | 5.458 | 5.464 | -0.006 | 1.264 | 1.272 | -0.008 | 1.499 | 1.498 | 0.001 |   |   |   |
| SO-26135 | 2025-12-31T15:03:05Z | rangeland | 16 |   |   |   |   |   |   | 1.519 | 1.518 | 0.0 | 1.819 | 1.823 | -0.004 |
| SO-26140 | 2025-12-31T15:27:45Z | bare soil | 24 | 5.577 | 5.585 | -0.007 | 1.324 | 1.334 | -0.009 | 1.519 | 1.518 | 0.001 |   |   |   |
| SO-26142 | 2025-12-31T17:13:19Z | urban | 16 | 5.564 | 5.587 | -0.022 | 1.298 | 1.335 | -0.037 | 1.52 | 1.519 | 0.001 | 1.808 | 1.823 | -0.015 |
| SO-26145 | 2026-01-01T14:20:19Z | corn | 32 | 5.607 | 5.613 | -0.006 | 1.342 | 1.348 | -0.007 | 1.525 | 1.523 | 0.002 | 1.822 | 1.823 | -0.002 |
| SO-26149 | 2026-01-03T17:41:47Z | stubble/snow | 4 | 5.653 | 5.677 | -0.023 | 1.343 | 1.381 | -0.038 | 1.533 | 1.534 | -0.001 | 1.81 | 1.823 | -0.013 |
| SO-26152 | 2026-01-04T14:28:21Z | rangeland | 24 |   |   |   |   |   |   | 1.539 | 1.538 | 0.001 | 1.82 | 1.823 | -0.003 |
| SO-26153 | 2026-01-07T14:54:41Z | bare soil | 16 | 5.783 | 5.794 | -0.01 | 1.427 | 1.441 | -0.014 | 1.554 | 1.553 | 0.0 |   |   |   |
| SO-26158 | 2026-01-08T14:34:24Z | soybean | 24 | 5.814 | 5.823 | -0.009 | 1.445 | 1.457 | -0.011 | 1.56 | 1.558 | 0.002 | 1.821 | 1.823 | -0.002 |
| SO-26159 | 2026-01-08T17:35:16Z | urban | 16 | 5.805 | 5.827 | -0.021 | 1.43 | 1.458 | -0.028 | 1.56 | 1.559 | 0.001 |   |   |   |
| SO-26163 | 2026-01-16T14:23:31Z | soybean | 32 | 6.057 | 6.064 | -0.006 | 1.572 | 1.58 | -0.008 | 1.601 | 1.598 | 0.002 | 1.822 | 1.823 | -0.002 |
| SO-26167 | 2026-01-18T17:14:03Z | stubble/snow | 4 | 6.102 | 6.128 | -0.024 | 1.574 | 1.613 | -0.039 | 1.608 | 1.609 | -0.001 | 1.811 | 1.823 | -0.012 |
| SO-26169 | 2026-01-24T17:35:19Z | stubble/snow | 4 | 6.287 | 6.31 | -0.021 | 1.672 | 1.706 | -0.033 | 1.638 | 1.639 | -0.001 |   |   |   |
| SO-26171 | 2026-01-25T14:28:08Z | bare soil | 24 | 6.33 | 6.336 | -0.006 | 1.712 | 1.719 | -0.008 | 1.644 | 1.643 | 0.001 | 1.82 | 1.823 | -0.004 |
| SO-26175 | 2026-01-26T15:00:54Z | bare soil | 16 | 6.356 | 6.367 | -0.011 | 1.717 | 1.735 | -0.018 | 1.649 | 1.648 | 0.0 |   |   |   |

… (135 more rows and more columns in the original file)

## calculation/README.txt

[Open the file](output/calculation/README.txt) · text, 2 KB

```
SR-2 CPF v2.0 CALCULATION (IQ-2291)

Run
  python3 sr2_calibrate.py <inputs folder> <output folder>
  python3 check_outputs.py <inputs folder> <output folder> 2.0 2026-12-31T23:59:59Z
Python 3 with numpy, pandas, scipy, matplotlib, openpyxl. Takes about a minute.

Files
  sr2_calibrate.py      dark fit, matchup gains, fit over time, CPF, reissue list, figure
  check_outputs.py      checks the CPF against the ICD and recomputes the reissue list with separate code
  fit_summary.txt       every number quoted in the memo: dark terms, fit, alternatives, hindcast, uncertainty
  matchup_gains.csv     one row per matchup and band: correction factors, K, residual, used True/False
  orders_all_bands.csv  change in every delivered band, split into gain part and dark part
  gain_history.png      memo figure

Method, one line each
  Dark      straight line in stages x line time, cold (-20 C) and warm (-8 C) separately, Sun zenith 105 deg or more
  Reference L9: (mult*DN + add) / sin(sun elevation).  S2B: (DN - 1000) / 10000 (baseline 05.11 carries the offset)
  Spectral  band ratio SR-2/reference per site from toa_profiles, at the water vapour of the day
  Angles    RossThick / LiSparse-R ratio between the two Sun-view geometries
  Gain      K = (Q - dark) / (stages x line time x predicted radiance), averaged per SR-2 scene
  Time      k(t) = k0 * exp(-a * layer(t)) * F(warm).  Layer saturates with one time constant and restarts at the bake-out

Next quarter
  1. Drop in the new extracts. Read the ops log and the fpa_temp sheet for any change of focal plane state.
  2. In SETTINGS, change CPF_VERSION, ISSUED, T_END and EPOCHS, and WARM if the state changed.
     v2.0 uses 7 of the 8 epochs the ICD allows. Adding one for Q1 2027 fills the file, so merge E1 and E2 after that
     (blue then departs from the fitted curve by a few tenths of a percent) or ask for an ICD change.
  3. A second bake-out needs a second restart in Model.layer. The script handles one.
  4. The reissue test compares with v1.2. For orders already reissued on v2.0, compare with v2.0 instead.
```

## calculation/sr2\_calibrate.py

[Open the file](output/calculation/sr2_calibrate.py) · Python code, 21 KB

```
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

… (the rest is in the original file)
```

## reissue\_list.csv

[Open the file](output/reissue_list.csv) · CSV table, 4 KB

| order\_id | reissue | largest\_change\_pct | band |
|---|---|---|---|
| SO-26002 | N | +1.91 | B |
| SO-26004 | N | +1.82 | N |
| SO-26006 | N | +2.16 | B |
| SO-26009 | N | +2.34 | B |
| SO-26014 | N | +2.39 | B |
| SO-26016 | N | +2.45 | B |
| SO-26020 | N | +2.47 | B |
| SO-26021 | N | +1.82 | N |
| SO-26026 | N | +2.51 | B |
| SO-26028 | N | +2.58 | B |
| SO-26032 | N | +2.58 | B |
| SO-26033 | N | +2.57 | B |
| SO-26037 | N | +2.64 | B |
| SO-26040 | N | +2.69 | B |
| SO-26044 | N | +1.82 | N |
| SO-26047 | N | +1.82 | N |
| SO-26049 | N | +1.82 | N |
| SO-26052 | Y | +3.50 | B |
| SO-26055 | N | +1.82 | N |
| SO-26057 | Y | +3.69 | B |
| SO-26060 | N | +1.82 | N |
| SO-26063 | N | +1.82 | N |
| SO-26067 | Y | +3.82 | B |
| SO-26070 | Y | +4.00 | B |
| SO-26072 | N | +1.82 | N |
| SO-26077 | Y | +4.19 | B |
| SO-26078 | Y | +4.38 | B |
| SO-26082 | N | +1.82 | N |
| SO-26086 | Y | +4.45 | B |
| SO-26087 | Y | +4.46 | B |
| SO-26090 | Y | +4.47 | B |
| SO-26093 | Y | +4.52 | B |
| SO-26098 | Y | +4.84 | B |
| SO-26099 | N | +1.82 | N |
| SO-26102 | Y | +4.94 | B |
| SO-26106 | Y | +4.98 | B |
| SO-26108 | Y | +4.99 | B |
| SO-26112 | Y | +5.07 | B |
| SO-26116 | Y | +5.08 | B |
| SO-26119 | Y | +5.08 | B |
| SO-26121 | Y | +5.20 | B |
| SO-26123 | Y | +5.27 | B |
| SO-26126 | Y | +5.29 | B |
| SO-26130 | Y | +5.35 | B |
| SO-26134 | Y | +5.46 | B |
| SO-26135 | N | +1.82 | N |
| SO-26140 | Y | +5.58 | B |
| SO-26142 | Y | +5.56 | B |
| SO-26145 | Y | +5.61 | B |
| SO-26149 | Y | +5.65 | B |
| SO-26152 | N | +1.82 | N |
| SO-26153 | Y | +5.78 | B |
| SO-26158 | Y | +5.81 | B |
| SO-26159 | Y | +5.80 | B |
| SO-26163 | Y | +6.06 | B |
| SO-26167 | Y | +6.10 | B |
| SO-26169 | Y | +6.29 | B |
| SO-26171 | Y | +6.33 | B |
| SO-26175 | Y | +6.36 | B |

… (135 more rows in the original file)

## sr2\_cpf\_v2.0.json

[Open the file](output/sr2_cpf_v2.0.json) · JSON data, 5 KB

```
{
 "sensor": "SR-2",
 "cpf_version": "2.0",
 "issued": "2026-09-25",
 "author": "Image Quality, work order IQ-2291",
 "esun_W_m2_um": {
  "B": 1966.5,
  "G": 1837.1,
  "R": 1539.5,
  "RE": 1366.9,
  "N": 1066.0
 },
 "epochs": [
  {
   "id": "E1",
   "start": "2025-10-15T00:00:00Z",
   "end": "2025-11-30T23:59:59Z",
   "basis": "Desert matchups L9 + S2B, in-flight dark. FPA -20 C. Start of contamination build-up",
   "bands": {
    "B": {
     "K0": 8.9627,
     "K1_per_day": -0.005322,
     "dark_bias": 61.93,
     "dark_rate": 4.297
    },
    "G": {
     "K0": 9.9249,
     "K1_per_day": -0.0031785,
     "dark_bias": 59.13,
     "dark_rate": 4.447
    },
    "R": {
     "K0": 10.945,
     "K1_per_day": -0.0011416,
     "dark_bias": 63.41,
     "dark_rate": 4.51
    },
    "RE": {
     "K0": 12.5235,
     "K1_per_day": 0.0,
     "dark_bias": 60.08,
     "dark_rate": 4.445
    },
    "N": {
     "K0": 8.0679,
     "K1_per_day": 0.0,
     "dark_bias": 66.03,
     "dark_rate": 4.681
    }
   }
  },
  {
   "id": "E2",
   "start": "2025-12-01T00:00:00Z",
   "end": "2026-01-31T23:59:59Z",
   "basis": "As E1, slope change only (contamination curve)",
   "bands": {
    "B": {
     "K0": 8.7126,
     "K1_per_day": -0.0024467,
     "dark_bias": 61.93,
     "dark_rate": 4.297
    },
    "G": {
     "K0": 9.7755,
     "K1_per_day": -0.0014777,
     "dark_bias": 59.13,
     "dark_rate": 4.447
    },
    "R": {
     "K0": 10.8913,
     "K1_per_day": -0.0005354,
     "dark_bias": 63.41,
     "dark_rate": 4.51
    },
    "RE": {
     "K0": 12.5235,
     "K1_per_day": 0.0,
     "dark_bias": 60.08,
     "dark_rate": 4.445
    },
    "N": {
     "K0": 8.0679,
     "K1_per_day": 0.0,
     "dark_bias": 66.03,
     "dark_rate": 4.681
    }
   }
  },
  {
   "id": "E3",
   "start": "2026-02-01T00:00:00Z",
   "end": "2026-04-23T11:59:59Z",
   "basis": "As E1, slope change only (contamination curve)",
   "bands": {
    "B": {
     "K0": 8.5609,
     "K1_per_day": -0.000911,
     "dark_bias": 61.93,
     "dark_rate": 4.297
    },
    "G": {
     "K0": 9.6839,
     "K1_per_day": -0.0005533,
     "dark_bias": 59.13,
     "dark_rate": 4.447
    },
    "R": {
     "K0": 10.8581,
     "K1_per_day": -0.0002013,
     "dark_bias": 63.41,
     "dark_rate": 4.51
    },
    "RE": {
     "K0": 12.5235,
     "K1_per_day": 0.0,
     "dark_bias": 60.08,
     "dark_rate": 4.445
    },
    "N": {
     "K0": 8.0679,
     "K1_per_day": 0.0,
     "dark_bias": 66.03,
     "dark_rate": 4.681
    }
   }
  },
  {
   "id": "E4",
   "start": "2026-04-23T12:00:00Z",
   "end": "2026-07-09T06:39:59Z",
   "basis": "After OUTGAS-1; FPA table T-14C loaded, -8 C (ops log 2026-04-23 12:00)",
   "bands": {
    "B": {
     "K0": 8.8973,
     "K1_per_day": -0.0023412,
     "dark_bias": 67.81,
     "dark_rate": 13.023
    },
    "G": {
     "K0": 9.8859,
     "K1_per_day": -0.0013996,
     "dark_bias": 64.25,
     "dark_rate": 13.334
    },
    "R": {
     "K0": 10.9498,
     "K1_per_day": -0.0005039,
     "dark_bias": 70.2,
     "dark_rate": 13.78
    },
    "RE": {
     "K0": 12.6263,
     "K1_per_day": 0.0,
     "dark_bias": 65.87,
     "dark_rate": 13.321
    },
    "N": {
     "K0": 8.2394,
     "K1_per_day": 0.0,
     "dark_bias": 72.48,
     "dark_rate": 14.382
    }
   }
  },
  {
   "id": "E5",
   "start": "2026-07-09T06:40:00Z",
   "end": "2026-07-17T15:04:59Z",
   "basis": "TCS reset to default table, FPA back at -20 C (ops log 2026-07-09 06:40)",
   "bands": {
    "B": {
     "K0": 8.7176,
     "K1_per_day": -0.0003091,
     "dark_bias": 61.93,
     "dark_rate": 4.297
    },
    "G": {
     "K0": 9.7785,
     "K1_per_day": -0.0001966,
     "dark_bias": 59.13,
     "dark_rate": 4.447
    },
    "R": {
     "K0": 10.8924,
     "K1_per_day": -7.4e-05,
     "dark_bias": 63.41,
     "dark_rate": 4.51
    },
    "RE": {
     "K0": 12.5235,
     "K1_per_day": 0.0,
     "dark_bias": 60.08,
     "dark_rate": 4.445
    },
    "N": {
     "K0": 8.0679,
     "K1_per_day": 0.0,
     "dark_bias": 66.03,
     "dark_rate": 4.681
    }
   }
  },
  {
   "id": "E6",
   "start": "2026-07-17T15:05:00Z",
   "end": "2026-09-30T23:59:59Z",
   "basis": "T-14C reloaded, FPA -8 C (ops log 2026-07-17 15:05)",
   "bands": {
    "B": {
     "K0": 8.715,
     "K1_per_day": -0.0007393,
     "dark_bias": 67.81,
     "dark_rate": 13.023
    },
    "G": {
     "K0": 9.7768,
     "K1_per_day": -0.0004448,
     "dark_bias": 64.25,
     "dark_rate": 13.334
    },
    "R": {
     "K0": 10.9105,
     "K1_per_day": -0.0001609,
     "dark_bias": 70.2,
     "dark_rate": 13.78
    },
    "RE": {
     "K0": 12.6263,
     "K1_per_day": 0.0,
     "dark_bias": 65.87,
     "dark_rate": 13.321
    },
    "N": {
     "K0": 8.2394,
     "K1_per_day": 0.0,
     "dark_bias": 72.48,
     "dark_rate": 14.382
    }
   }
  },
  {
   "id": "E7",
   "start": "2026-10-01T00:00:00Z",
   "end": "2026-12-31T23:59:59Z",
   "basis": "2026 Q4 forecast from contamination model fitted to matchups through 2026-09-08. FPA -8 C assumed",
   "bands": {
    "B": {
     "K0": 8.6593,
     "K1_per_day": -0.000217,
     "dark_bias": 67.81,
     "dark_rate": 13.023
    },
    "G": {
     "K0": 9.7433,
     "K1_per_day": -0.0001309,
     "dark_bias": 64.25,
     "dark_rate": 13.334
    },
    "R": {
     "K0": 10.8983,
     "K1_per_day": -4.75e-05,
     "dark_bias": 70.2,
     "dark_rate": 13.78
    },
    "RE": {
     "K0": 12.6263,
     "K1_per_day": 0.0,
     "dark_bias": 65.87,
     "dark_rate": 13.321
    },
    "N": {
     "K0": 8.2394,
     "K1_per_day": 0.0,
     "dark_bias": 72.48,
     "dark_rate": 14.382
    }
   }
  }
 ]
}
```

## SR2\_CPF\_v2.0\_memo.docx

[Open the file](output/SR2_CPF_v2.0_memo.docx) · Word document, 184 KB

**SR-2 calibration parameter file v2.0, fourth quarter 2026**

To: Donna Wang, Image Quality From: Calibration physicist Work order: IQ-2291 Date: 25 September 2026

**CPF v2.0 is ready to load. 123 of the 194 delivered orders need reissuing.** We cannot print “better than 2%”. The number we can print is **7% (95% confidence)**. One thing needs Flight Operations: the file is only right while the focal plane stays at −8 °C, and the July processor reset showed that it can drop back to −20 °C without Image Quality being told.

#### How each band has changed, and why

| **Responsivity vs launch** | **20 Apr, pre-bake** | **25 Apr, after** | **Now** | **31 Dec, forecast** | **Cause**                     |
|----------------------------|----------------------|-------------------|---------|----------------------|-------------------------------|
| Blue                       | −5.4%                | −0.8%             | −3.5%   | −3.8%                | Contamination film, returning |
| Green                      | −2.9%                | −0.4%             | −1.9%   | −2.0%                | Same film                     |
| Red                        | −1.0%                | 0.0%              | −0.4%   | −0.5%                | Same film, weak               |
| Red edge                   | none seen            | +0.8%             | +0.8%   | +0.8%                | Warmer detector               |
| Near infrared              | none seen            | +2.1%             | +2.1%   | +2.1%                | Warmer detector               |

Changes since launch are good to ±0.5% in blue and ±0.4% or better in the other bands (95%).

(picture)

Dots: one SR-2 desert scene each. Line: v2.0. Dotted: OUTGAS-1 bake-out. Grey: fourth quarter. Curves do not start at zero because the first on-orbit values differ from v1.2 by −1.8% to +1.2%, within the uncertainty of the references.

- **Contamination.** The loss is strongest in blue, fades toward red, slows with time, and mostly cleared when the window and focal plane were baked on 20–23 April. That is how a film on cold optics behaves. It is building again, by about half as much.

- **Temperature.** On 23 April the focal plane setpoint went from −20 to −8 °C to save cooler power. Warmer silicon responds more at long wavelengths. It also tripled the dark signal, which v1.2 does not know: at 32 stages the dark level rose from about 76 to 110 counts in blue, and by similar amounts in the other bands.

- **July.** The processor reset on 9 July put the focal plane back at −20 °C until 17 July. The log says imaging was not affected, but dark signal and near-infrared response both fell back to their earlier values for those eight days.

#### What is in the file

There are seven epochs. Three follow the film before the bake-out. The others are warm (23 April), cold (9 July), warm (17 July) and the fourth quarter (1 October). Responsivity steps only at the three logged events. ESUN is unchanged. Fourth-quarter values:

| **Band**      | **K at 1 Oct** | **Slope per day** | **Dark bias** | **Dark rate** | **Fit + forecast, 95%** | **Absolute, 95%** |
|---------------|----------------|-------------------|---------------|---------------|-------------------------|-------------------|
| Blue          | 8.6593         | −0.0002170        | 67.81         | 13.023        | ±0.8%                   | ±6.3%             |
| Green         | 9.7433         | −0.0001309        | 64.25         | 13.334        | ±0.4%                   | ±6.3%             |
| Red           | 10.8983        | −0.0000475        | 70.20         | 13.780        | ±0.3%                   | ±6.3%             |
| Red edge      | 12.6263        | 0                 | 65.87         | 13.321        | ±0.2%                   | ±6.5%             |
| Near infrared | 8.2394         | 0                 | 72.48         | 14.382        | ±0.2%                   | ±6.3%             |

K is in counts per stage·ms per W m⁻² sr⁻¹ µm⁻¹, dark bias in counts, dark rate in counts per stage·ms.

#### How well we know it

The fit uses 254 SR-2 desert scenes. Landsat 9 and Sentinel-2B agree with each other to 0.1% in the four bands they share. Red edge rests on Sentinel-2B alone. The last matchup is 8 September, so the fourth quarter is a forecast. A fit that stopped at the end of June predicted August and September to within 0.5% in every band. If the film grew in a straight line instead of levelling off, blue would end the year 2% lower than the file says. The data argue firmly against that, but I recommend a check with new matchups in mid-November.

The absolute figure is much wider because SR-2 can be no better than its references, each good to about 3% (one sigma). To that I added 0.5% each for spectral match (1% in red edge), view angle and stage setting, which are my judgement, and the fit and forecast terms above.

#### Orders to reissue: 123 of 194

- **77 for lost blue response.** All have blue: 71 from 12 November to 18 April and 6 from the cold week in July. Blue was delivered 3.5% to 7.4% too dark.

- **46 after 23 April, for dark signal.** v1.2 subtracts too little, so dark targets came out too bright. Red over crops and water falls 3% to 5%. In 7 of the 46 only red edge is over the limit (3.4% to 3.6%), and there about half the change is responsivity. **Near infrared over reservoirs falls 15% to 19% in seven orders**, and those customers (James River WDD) deserve a call before the notice.

The closest orders to the 3% limit are at 2.7% and 3.4%, so small revisions to the file would not move any of them. The archive list stops at 7 September. **Anything shipped on v1.2 since then needs the same test.**

#### The data sheet claim

No, we cannot stand behind 2%. At 95% confidence the references alone contribute 6%. Even with perfect references, our own steps (spectral match, view angle, stage setting, fit) come to about 2%, and 2.5% in red edge. Adam can print:

> **“Absolute radiometric accuracy better than 7% (95% confidence), top-of-atmosphere reflectance, all bands.”**

It holds for products made with v2.0, not for the 71 orders left on v1.2. The 3% is the published figure for both missions as I know it. It is not in the folder, so please have someone confirm it against the mission documents before printing. If it were 2%, our number would be about 4.5%, still not 2%.

#### What we need from Flight Operations

Please make T-14C the table the thermal processor loads after a reset, and tell Image Quality the same day if the focal plane temperature changes or another bake-out is planned. Either one ends the validity of this file. If July’s reset happened again unnoticed, red over crops would read 4% to 6% low and near infrared over reservoirs about 23% low.

#### Calls I made

- I left out 12 matchup pairs with cloud or dust in the scene, and 15 of 83 dark collects taken in twilight (Sun less than 98° from zenith), which read high.

- I corrected for Sun and view angle. Desert collects moved to look-east on 28 April, and without the correction every band shows a false step of about 1.4%.

- Red edge and near infrared carry no film loss, because none is measurable. Blue and green carry no temperature step.

- The matchups were taken at 8 or 12 stages. I assume the same responsivity holds up to 64, which nothing in the folder tests.

- The file uses seven of the eight epochs the ICD allows. The first quarter of 2027 will take the last one.

- I did not use Alexander’s draft. It has one straight line, no angle correction and predates the bake-out. It would put blue at 0.856 of v1.2 on 31 December. I get 0.947, so his file would make blue about 11% too bright.

- The file’s issue date is 25 September and its author field reads “Image Quality, work order IQ-2291”. Change either if you prefer.
