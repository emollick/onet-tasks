"""
stock_calc_2025.py    J. Ortega    last touched 6/2025
Stock levels for the pool. Reads the parameters workbook + asset register,
spends the budget, prints the list.

    python stock_calc_2025.py <parameters workbook> <asset register csv> <budget>

Method (short version, proper write-up still to come):
  * METRIC. Units out for repair are Poisson with mean = removals x turnaround.
    Only the average turnaround matters, not how it is spread (Palm's theorem).
    Turnaround comes from the TAT columns in the workbook, plus the core return.
  * Units owed to each member = member's share of the pool's backorders, Poisson too.
  * Buy whichever single unit takes the most backorders off per dollar. Repeat
    until nothing else fits in the budget.
"""
import sys, csv
from math import exp
from collections import Counter
from openpyxl import load_workbook

CORE = 3        # days, bus to shop / dock
NMAX = 60

def pois(m):
    p = [exp(-m)]
    for n in range(1, NMAX):
        p.append(p[-1] * m / n)
    return p

def ebo(m, s):
    return sum((n - s) * p for n, p in enumerate(pois(m)) if n > s)

book, register, budget = sys.argv[1], sys.argv[2], float(sys.argv[3])
wb = load_workbook(book, data_only=True)
units, rem = {}, {}
for r in wb["Units"].iter_rows(min_row=5, values_only=True):
    if r[0]:
        units[r[0]] = dict(cost=r[3], tat=r[6] if r[2] == "Shop" else r[7])
head = [c.value for c in wb["Removals"][4]]
members = [h for h in head[2:] if h]
for r in wb["Removals"].iter_rows(min_row=5, values_only=True):
    if r[0] in units:
        rem[r[0]] = dict(zip(members, r[2:2 + len(members)]))
ship = {r[0]: r[4] for r in wb["Members"].iter_rows(min_row=5, values_only=True) if r[0]}
own = Counter(r["Unit_Code"] for r in csv.DictReader(open(register)) if r["Status"] == "ACTIVE")

def backorders(u, s):
    lam = sum(rem[u].values())
    owed = ebo(lam * (units[u]["tat"] + CORE) / 365, s["POOL"])
    return {m: ebo(l / lam * owed + l * ship[m] / 365, s[m]) if l else 0
            for m, l in rem[u].items()}

def total(u, s):
    return sum(backorders(u, s).values())

def best_add(u, s):
    """where does the next one do the most good"""
    now, best = total(u, s), None
    for place in ["POOL"] + [m for m in members if rem[u][m]]:
        t = dict(s); t[place] += 1
        gain = now - total(u, t)
        if best is None or gain > best[0]:
            best = (gain, place)
    return best

stock = {u: dict.fromkeys(["POOL"] + members, 0) for u in units}
for u in units:                          # place what we already own
    for _ in range(own[u]):
        stock[u][best_add(u, stock[u])[1]] += 1

left, bought = budget, Counter()
while True:
    opts = [(best_add(u, stock[u]), u) for u in units if units[u]["cost"] <= left]
    if not opts:
        break
    (gain, place), u = max(opts, key=lambda o: o[0][0] / units[o[1]]["cost"])
    stock[u][place] += 1; bought[u] += 1; left -= units[u]["cost"]

print(f"{'unit':5}{'POOL':>5}" + "".join(f"{m:>5}" for m in members) + f"{'own':>6}{'buy':>5}")
for u in units:
    print(f"{u:5}" + "".join(f"{stock[u][p]:5d}" for p in ["POOL"] + members) + f"{own[u]:6d}{bought[u]:5d}")
print(f"spent ${budget - left:,.0f} of ${budget:,.0f}")
bym = Counter()
for u in units:
    bym.update(backorders(u, stock[u]))
print("buses waiting, average:", round(sum(bym.values()), 2))
print({m: round(bym[m], 3) for m in members})
