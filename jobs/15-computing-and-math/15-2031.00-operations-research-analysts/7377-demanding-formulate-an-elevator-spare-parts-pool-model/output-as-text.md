# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## program/rider\_c\_model.py

[Open the file](output/program/rider_c_model.py) · Python code, 21 KB

```
"""Rider C spares pool: estimation, evaluation and optimisation.

Reads the records supplied with the request, estimates the inputs, and finds the stock of each part
at each location that minimises expected Loss-of-Service Hours subject to the appropriation (Resolution
paragraph 3) and to 99.3 % expected Parts Availability in every Region and contract year (paragraph 2).

Run:    python3 rider_c_model.py INPUT_FOLDER OUTPUT_FOLDER
Needs:  Python 3.10+, numpy, pandas, scipy 1.9+ (HiGHS solver), openpyxl.
Equation numbers in the comments are those of the written formulation.
"""
import sys, json, math
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix

# ------------------------------------------------------------------ fixed inputs
LOC = ['Maspeth', 'Mount Vernon', 'Hauppauge', 'Newburgh', 'Albany']   # location 0 is the Depot
HRS = 8760.0                       # hours in a 365-day year
BUDGET = 185_000.0                 # Resolution paragraph 3
AVAIL = 0.993                      # Rider C 3.1
FILL = 0.95                        # Resolution paragraph 4
K_MAKER = 4.0                      # weight of the maker's figure, in failures
MAKER_REJECTED = {'LC-1108'}       # own record contradicts the maker's figure (chance < 1 in 1,000)
PRICE_OVERRIDE = {'LC-1010': 7150.0}   # maker's notice ES-2026-03
BUY_LIMIT = {'LC-1010': 12}
DEPOT_ONLY = {'LC-3004', 'LC-3009'}    # OM-26-07 item 4
FINAL_BUY = 'LC-1010'
REC0, REC1 = pd.Timestamp('2023-05-01'), pd.Timestamp('2026-05-01')    # record window, end exclusive
YEARS = [(pd.Timestamp(y, 7, 1), pd.Timestamp(y + 1, 7, 1)) for y in (2026, 2027, 2028)]
QUARTERS = [(pd.Timestamp('2026-07-01') + pd.DateOffset(months=3 * q),
             pd.Timestamp('2026-07-01') + pd.DateOffset(months=3 * q + 3)) for q in range(12)]
CONVERTED = {'B13-1': '2024-09-16', 'B13-2': '2024-11-04', 'B28-1': '2025-02-10'}   # Schedule rev 6
LEAVE = {'B23-1': ('1', '2027-03-01'), 'B30-1': ('1', '2027-04-12'), 'B46-1': ('1', '2027-05-17'),
         'B10-1': ('1', '2027-06-14'), 'B10-2': ('1', '2027-09-13'), 'B22-1': ('2', '2027-11-01'),
         'B47-1': ('2', '2028-01-10'), 'B54-1': ('2', '2028-02-07'), 'B21-1': ('2', '2028-03-06'),
         'B21-2': ('2', '2028-05-15'), 'B01-1': ('3', '2028-08-14'), 'B05-1': ('3', '2028-09-11'),
         'B01-2': ('3', '2028-10-16'), 'B05-2': ('3', '2028-11-13')}
# van runs: (weekday, Monday = 0), departure 6:00, hour received at the stockroom (OM-26-07 item 3)
VAN = {'Mount Vernon': ([0, 1, 2, 3, 4], 8.0), 'Hauppauge': ([0, 2, 4], 8.5),
       'Newburgh': ([1, 4], 9.5), 'Albany': ([0, 3], 11.0)}


def van_wait(run_days, received):
    """Mean hours from a request at a random moment to receipt at the stockroom (eq. 3)."""
    gaps = [((run_days[(k + 1) % len(run_days)] - d) % 7 or 7) * 24 for k, d in enumerate(run_days)]
    return sum(g * g for g in gaps) / (2 * 168.0) + (received - 6.0)


T = np.array([0.0] + [van_wait(*VAN[l]) for l in LOC[1:]])


def floors(text):
    out = set()
    for tok in str(text).split(','):
        if '-' in tok:
            a, b = tok.split('-'); out |= set(range(int(a), int(b) + 1))
        elif tok.strip() != 'B':
            out.add(int(tok))
    return out


def uses(rule, ctrl, drive, mach, door):
    if rule == 'All cars':
        return True
    k, v = rule.split(': ')
    return {'Controller': ctrl == v, 'Drive': drive == v, 'Door operator': door == v,
            'Machine': mach in v.split(' or ')}[k]


# ------------------------------------------------------------------ data
def load(folder):
    f = Path(folder)
    cols = ['bldg', 'name', 'addr', 'region', 'apts', 'car', 'type', 'landings', 'ctrl', 'since', 'mach',
            'drive', 'door', 'cap', 'fpm', 'start', 'down']
    xs = []
    for sh in (0, 1):
        x = pd.read_excel(f / '02_Car_Register_2026-04-30.xlsx', sheet_name=sh, header=3); x.columns = cols
        x['joining'] = bool(sh); xs.append(x)
    cars = pd.concat(xs, ignore_index=True); cars['start'] = pd.to_datetime(cars['start'])
    parts = pd.read_excel(f / '03_Parts_Schedule.xlsx', header=3)
    parts.columns = ['part', 'desc', 'maker', 'used', 'price', 'repairable', 'lead_wk', 'maker_rate', 'status', 'remark']
    jobs = pd.read_csv(f / '04_Part_Replacement_Jobs_2023-05_to_2026-04.csv')
    jobs['job_date'] = pd.to_datetime(jobs['job_date'])
    ro = pd.read_csv(f / '05_Repair_Orders_2023-05_to_2026-04.csv')
    for c in ro.columns[ro.columns.str.startswith('date')]:
        ro[c] = pd.to_datetime(ro[c])
    stock = pd.read_excel(f / '06_Stock_Count_2026-04-30.xlsx', header=3)
    stock.columns = ['part', 'desc', 'location', 'bin', 'qty', 'condition', 'ro']
    return cars, parts, jobs, ro, stock


def share(start, end, w0, w1):
    """Share of the window [w0, w1) during which a car with service dates [start, end) is on contract."""
    a, b = max(start, w0), min(end, w1)
    return max((b - a).days, 0) / (w1 - w0).days


class Model:
    def __init__(self, folder, phase3_on_time=False, k_maker=K_MAKER, reject=MAKER_REJECTED, rate_mult=None,
                 time_mult=1.0, down_mult=1.0, p_final=None, rates=None, joining=True):
        self.cars, self.parts, self.jobs, self.ro, self.stock = cars, parts, jobs, ro, stock = load(folder)
        P = self.P = list(parts.part); nP = len(P); self.ix = {p: i for i, p in enumerate(P)}
        self.desc = list(parts.desc)
        self.price = np.array([PRICE_OVERRIDE.get(p, float(c)) for p, c in zip(P, parts.price)])
        self.oos = (parts.status == 'Out of service').values
        self.repairable = (parts.repairable == 'Yes').values

        # ---- demand: breakdown and vandalism jobs over car-years exposed (eq. 1)
        used = parts.used.tolist()
        expo = np.zeros(nP)
        for c in cars[~cars.joining].itertuples():
            s = REC0 if pd.isna(c.start) else max(REC0, c.start)
            segs = [(s, REC1, c.ctrl, c.drive)]
            if c.car in CONVERTED:
                d = pd.Timestamp(CONVERTED[c.car])
                segs = [(s, d, 'Halvorsen ML-84', 'DC SCR'), (d, REC1, c.ctrl, c.drive)]
            for a, b, ct, dr in segs:
                expo += np.array([uses(u, ct, dr, c.mach, c.door) for u in used]) * (b - a).days / 365.0
        self.exposure = expo
        self.n_fail = np.array([((jobs.part_no == p) & (jobs.job_type != 'PL')).sum() for p in P])
        self.n_plan = np.array([((jobs.part_no == p) & (jobs.job_type == 'PL')).sum() for p in P])
        self.maker = parts.maker_rate.values / 100.0
        lam = (self.n_fail + k_maker) / (expo + k_maker / self.maker)
        for p in reject:
            lam[self.ix[p]] = self.n_fail[self.ix[p]] / expo[self.ix[p]]
        if rates is not None:
            lam = rates(self)
        for p, m in (rate_mult or {}).items():
            lam[[self.ix[p]] if p != 'all' else slice(None)] *= m
        self.lam = lam                                                     # failures per car-year

        # ---- Depot replenishment time in days (eq. 2)
        done = ro[ro.outcome != 'Open'].copy()
        done['days'] = (done.date_closed - done.date_removed_from_car).dt.days
        oth = done[done.part_no != FINAL_BUY]
        self.p_other = (oth.outcome == 'Condemned').mean()
        fin = done[done.part_no == FINAL_BUY]
        self.p_final = (fin.outcome == 'Condemned').mean() if p_final is None else p_final
        self.repair_days = np.array([done[done.part_no == p].days.mean() if r else 0. for p, r in zip(P, self.repairable)])
        self.repair_n = np.array([(done.part_no == p).sum() for p in P])
        self.lead_days = np.nan_to_num(parts.lead_wk.values.astype(float)) * 7
        self.pc = np.where(self.repairable, self.p_other, 1.0); self.pc[self.ix[FINAL_BUY]] = self.p_final
        self.L = (self.repair_days + np.where(self.repairable, self.p_other, 1.0) * self.lead_days) * time_mult
        self.L[self.ix[FINAL_BUY]] = self.repair_days[self.ix[FINAL_BUY]] * time_mult   # no repurchase possible

        # ---- owned units: serviceable or at a shop; condemned units excluded
        good = stock[~stock.condition.str.startswith('Condemned')]
        self.owned = np.array([good[good.part == p].qty.sum() for p in P]).astype(int)
        self.owned_serviceable = np.array([good[(good.part == p) & (good.condition == 'Serviceable')].qty.sum() for p in P]).astype(int)

        # ---- cars over the term
        if not joining:
            cars = self.cars = cars[~cars.joining].reset_index(drop=True)
        C = len(cars); far = pd.Timestamp('2100-01-01'); t0 = YEARS[0][0]
        self.leave = [pd.Timestamp(LEAVE[c][1]) if c in LEAVE and (LEAVE[c][0] != '3' or phase3_on_time) else far
                      for c in cars.car]
        self.reg = cars.region.map(LOC.index).values
        self.U = np.array([[uses(u, c.ctrl, c.drive, c.mach, c.door) for u in used] for c in cars.itertuples()], float)
        self.down = cars.down.fillna(cars.down.mean()).values / HRS * down_mult
        self.phi = np.array([[share(t0, e, *w) for w in YEARS] for e in self.leave])
        self.phiq = np.array([[share(t0, e, *w) for w in QUARTERS] for e in self.leave])
        # exposure: s = share of year as the only passenger car for some residential floor; q = share with a partner
        self.sole = np.zeros((C, 3)); self.pair = np.zeros((C, 3)); self.partner = -np.ones(C, int)
        fl = [floors(x) for x in cars.landings]
        for c in range(C):
            if cars.type[c] != 'Passenger':
                continue
            mates = [d for d in range(C) if d != c and cars.bldg[d] == cars.bldg[c] and cars.type[d] == 'Passenger']
            redundant = [d for d in mates if fl[c] <= fl[d]]
            if not redundant:
                self.sole[c] = self.phi[c]; continue
            d = self.partner[c] = redundant[0]
            for y, w in enumerate(YEARS):
                both = share(t0, min(self.leave[c], self.leave[d]), *w)
                self.pair[c, y] = both; self.sole[c, y] = self.phi[c, y] - both
        self.N = np.array([[self.phi[self.reg == r, y].sum() for y in range(3)] for r in range(5)])
        # average cars using part i in region r, by year and (for the final-buy part) by quarter
        self.n = np.einsum('ci,cy,cr->iry', self.U, self.phi, np.eye(5)[self.reg])
        self.nq = np.einsum('c,cq,cr->rq', self.U[:, self.ix[FINAL_BUY]], self.phiq, np.eye(5)[self.reg])

        # ---- largest stock worth considering at each location
        self.cache = {}

    # -------------------------------------------------------------- waiting (eqs 5 to 10)
    @staticmethod
    def ebo(S, mu):
        """E[(X - S)+], X Poisson with mean mu (eq. 4)."""
        if mu <= 0: return 0.0
        term, cum, short = math.exp(-mu), 0.0, 0.0
        for k in range(S):                       # sum over k = 0 .. S-1 of (S - k) p(k)
            short += (S - k) * term; term *= mu / (k + 1)
        return mu - S + short

    def part_table(self, i, S0, smax):
        """Cars waiting: array [region, year, stock at the stockroom] for Depot stock S0."""
        key = (i, S0)
        if key in self.cache and self.cache[key].shape[2] > smax: return self.cache[key]
        B = np.zeros((5, 3, smax + 1)); lam = self.lam[i]
        if self.P[i] != FINAL_BUY:
            for y in range(3):
                d = lam * self.n[i, :, y]; tot = d.sum()
                if tot == 0: continue
                w0 = self.ebo(S0, tot * self.L[i] / 365) / tot                     # years
                B[0, y, :] = d[0] * w0
                for r in range(1, 5):
                    for s in range(smax + 1): B[r, y, s] = self.ebo(s, d[r] * (T[r] / HRS + w0))
        else:
            cum = 0.0; p = self.p_final
            for q in range(12):
                nq = self.nq[:, q]; tot = nq.sum(); A = cum + tot / 8; cum += tot / 4      # car-years to mid-quarter
                if tot == 0: continue
                mu0 = lam * ((1 - p) * tot * self.L[i] / 365 + p * A)                     # eq. 7
                w0 = self.ebo(S0, mu0) / (lam * tot)
                B[0, q // 4, :] += lam * nq[0] * w0 / 4
                for r in range(1, 5):
                    for s in range(smax + 1): B[r, q // 4, s] += self.ebo(s, lam * nq[r] * (T[r] / HRS + w0)) / 4
        self.cache[key] = B
        return B

    def waits(self, S):
        """Cars waiting B[i, r, y] and mean wait per request W[i, r, y] (years) for stock S[i, r]."""
        nP = len(self.P); B = np.zeros((nP, 5, 3))
        for i in range(nP):
            t = self.part_table(i, int(S[i, 0]), max(4, int(S[i, 1:].max())))
            for r in range(5): B[i, r] = t[r, :, int(S[i, r]) if r else 0]
        d = self.lam[:, None, None] * self.n
        return B, np.divide(B, d, out=np.zeros_like(B), where=d > 0)

    def evaluate(self, S):
        """Availability by region and year, Loss-of-Service Hours by car and year (eqs 11 to 13)."""
        B, W = self.waits(S); o = self.oos
        A = 1 - B[o].sum(0) / self.N
        u = np.einsum('ci,i,icy->cy', self.U[:, o], self.lam[o], W[o][:, self.reg, :])     # share of time waiting
        los = HRS * u * self.sole
        for c in np.where(self.partner >= 0)[0]:
            d = self.partner[c]; los[c] += HRS * u[c] * self.pair[c] * (self.down[d] + u[d] / 2)
        return dict(avail=A, los_car=los, los=los.sum(), los_year=los.sum(0), u=u, B=B, W=W,
                    los_region=np.array([los[self.reg == r].sum() for r in range(5)]))

    def buy(self, S): return np.maximum(S.sum(1) - self.owned, 0)
    def cost(self, S): return float((self.buy(S) * self.price).sum())

    # -------------------------------------------------------------- optimisation (eqs 14 to 17)
    def solve(self, budget=BUDGET, avail=AVAIL, smax0=9, smaxr=4, objective='los', need_avail=True, rounds=6, fixed=None,
              lower_bound=False):
        use = [i for i in range(len(self.P)) if self.oos[i]]
        upair = np.zeros((len(self.cars), 3)); best = None
        for it in range(rounds):
            wt = self.sole.copy()
            for c in np.where(self.partner >= 0)[0]:
                wt[c] += self.pair[c] * (self.down[self.partner[c]] + (0 if lower_bound else upair[self.partner[c]]))
            E = np.einsum('ci,cy,cr->iry', self.U, wt, np.eye(5)[self.reg]) * self.lam[:, None, None] * HRS
            var = []; cst = []; rows = []; cols = []; vals = []; lo = []; hi = []; buyv = {}
            def add(c, ub, integ=1): var.append((ub, integ)); cst.append(c); return len(var) - 1
            def con(terms, l, h):
                for v, a in terms: rows.append(len(lo)); cols.append(v); vals.append(a)
                lo.append(l); hi.append(h)
            av = {(r, y): [] for r in range(5) for y in range(3)}; bud = []; self.vars = []
            for i in use:
                d = self.lam[i] * self.n[i]; z = {}; st = []
                b = buyv[i] = add(0, BUY_LIMIT.get(self.P[i], 40)); bud.append((b, self.price[i]))
                if fixed and self.P[i] in fixed: con([(b, 1)], fixed[self.P[i]], fixed[self.P[i]])   # purchase fixed by the user
                cap = smaxr if self.P[i] not in DEPOT_ONLY else 0
                for k in range(smax0 + 1):
                    t = self.part_table(i, k, 4)
                    f = lambda r, s: sum(E[i, r, y] * t[r, y, s] / d[r, y] for y in range(3) if d[r, y] > 0)
                    g = lambda r, s: t[r, :, s]
                    z[k] = add(f(0, 0) if objective == 'los' else g(0, 0).sum(), 1); st.append((z[k], k))
                    self.vars.append((i, 0, k, z[k]))
                    for y in range(3): av[0, y].append((z[k], t[0, y, 0]))
                    for r in range(1, 5):
                        if self.n[i, r].sum() == 0: continue
                        xs = []
                        for s in range(cap + 1):
                            x = add(f(r, s) if objective == 'los' else g(r, s).sum(), 1); xs.append(x); st.append((x, s))
                            self.vars.append((i, r, s, x))
                            for y in range(3): av[r, y].append((x, t[r, y, s]))
                        con([(x, 1) for x in xs] + [(z[k], -1)], 0, 0)
                con([(v, 1) for v in z.values()], 1, 1)
                pool = [(v, a) for v, a in st if a]
                con(pool + [(b, -1)], -np.inf, self.owned[i])                                   # pool <= owned + bought
                if self.owned[i]: con(pool, self.owned[i], np.inf)                              # owned units stay in the pool
            con(bud, 0, budget)
            if need_avail:
                for (r, y), t in av.items(): con(t, -np.inf, (1 - avail) * self.N[r, y])
            M = coo_matrix((vals, (rows, cols)), shape=(len(lo), len(var)))
            res = milp(np.array(cst), constraints=LinearConstraint(M.tocsr(), lo, hi), integrality=[v[1] for v in var],
                       bounds=Bounds(0, [v[0] for v in var]), options=dict(mip_rel_gap=1e-6, time_limit=300))
            if res.x is None: return None
            S = np.zeros((len(self.P), 5), int)
            for i, r, s, v in self.vars:
                if res.x[v] > .5: S[i, r] = s
            for i in range(len(self.P)):
                if not self.oos[i]: S[i] = self.present(i)
            ev = self.evaluate(S)
            if lower_bound: return float(res.fun)
            if best is None or ev['los'] < best[1]['los'] - 1e-9: best = (S, ev)
            elif (S == best[0]).all(): break
            upair = ev['u']
        return best[0]

    def present(self, i):
        g = self.stock[(self.stock.part == self.P[i]) & (self.stock.condition == 'Serviceable')]
        row = np.zeros(5, int)
        for x in g.itertuples(): row[LOC.index(x.location)] += x.qty
        row[0] += self.owned[i] - row.sum()
        return row

    def present_stock(self): return np.array([self.present(i) for i in range(len(self.P))])

    # -------------------------------------------------------------- Resolution paragraph 4 (eq. 18)
    def fill_rates(self, S):
        """Share of requests filled at once from the shelf, lowest over the three contract years."""
        from scipy.stats import poisson
        F = np.full((len(self.P), 5), np.nan)
        for i in range(len(self.P)):
            res = []
            periods = [(self.n[i, :, y], None) for y in range(3)]
            if self.P[i] == FINAL_BUY:
                periods = []; cum = 0.
                for q in range(12):
                    tot = self.nq[:, q].sum(); periods.append((self.nq[:, q], cum + tot / 8)); cum += tot / 4
            for n, A in periods:
                d = self.lam[i] * n; tot = d.sum()
                if tot == 0: continue
                mu0 = tot * self.L[i] / 365 if A is None else self.lam[i] * ((1 - self.p_final) * n.sum() * self.L[i] / 365 + self.p_final * A)
                w0 = self.ebo(int(S[i, 0]), mu0) / tot
                row = np.full(5, np.nan)
                row[0] = poisson.cdf(S[i, 0] - 1, mu0)
                for r in range(1, 5):
                    if d[r] > 0: row[r] = poisson.cdf(S[i, r] - 1, d[r] * (T[r] / HRS + w0))
                res.append(row)
            F[i] = [min(v) if len(v := c[~np.isnan(c)]) else np.nan for c in np.array(res).T]
        return F

    def paragraph4(self, fill=FILL):
        """Smallest quantities that meet the 95 % test at every location whose cars use the part."""
        S = np.zeros((len(self.P), 5), int)
        for i in range(len(self.P)):
            while self.fill_rates(S)[i, 0] < fill: S[i, 0] += 1
            if self.P[i] in DEPOT_ONLY: continue
            for r in range(1, 5):
                while self.fill_rates(S)[i, r] < fill: S[i, r] += 1
        for i in range(len(self.P)): S[i, 0] += max(self.owned[i] - S[i].sum(), 0)
        return S


if __name__ == '__main__':
    inp = sys.argv[1] if len(sys.argv) > 1 else 'inputs'
    out = Path(sys.argv[2] if len(sys.argv) > 2 else '.'); out.mkdir(parents=True, exist_ok=True)
    m = Model(inp); summary = []
    cases = [('appropriation_185000', BUDGET, {}), ('reduced_135000', BUDGET - 50000, {}), ('raised_235000', BUDGET + 50000, {}),
             ('six_cpu_boards_185000', BUDGET, dict(fixed={FINAL_BUY: 6})), ('owned_only', None, m.present_stock),
             ('paragraph4_in_full', None, m.paragraph4)]
    for name, b, how in cases:
        S = how() if b is None else m.solve(b, **how)
        if S is None: S = m.solve(b, need_avail=False, **how)          # no plan meets paragraph 2 within this sum
        e = m.evaluate(S)
        df = pd.DataFrame(S, columns=LOC, index=pd.Index(m.P, name='Part no.')); df.insert(0, 'Description', m.desc)
        df['Pool total'] = S.sum(1); df['Owned'] = m.owned; df['Buy'] = m.buy(S); df['Cost'] = m.buy(S) * m.price
        df.to_csv(out / f'plan_{name}.csv')
        summary.append(dict(case=name, cost=m.cost(S), units=int(m.buy(S).sum()), los_hours_per_year=round(e['los'] / 3, 1),
                            paragraph2_met=bool(e['avail'].min() >= AVAIL),
                            **{f'lowest_availability_{l}': round(e['avail'][r].min(), 5) for r, l in enumerate(LOC)}))
    pd.DataFrame(summary).to_csv(out / 'summary.csv', index=False)
    print(pd.DataFrame(summary).T.to_string())
```

## program/rider\_c\_sensitivity.py

[Open the file](output/program/rider_c_sensitivity.py) · Python code, 4 KB

```
"""Further runs of the Rider C model: range of appropriations, number of ML-84 CPU boards, and changed estimates.

These runs supply the fixed values on the Funds and Sensitivity sheets of the workbook.
Run:  python3 rider_c_sensitivity.py INPUT_FOLDER OUTPUT_FOLDER     (about three minutes)
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
from rider_c_model import Model, LOC, BUDGET, AVAIL, FINAL_BUY

inp, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
m = Model(inp)


def best(model, budget=BUDGET, **kw):
    S = model.solve(budget, **kw)
    return (S, True) if S is not None else (model.solve(budget, need_avail=False, **kw), False)


def row(model, S, **first):
    e = model.evaluate(S)
    return dict(first, cost=model.cost(S), units=int(model.buy(S).sum()), los_hours_per_year=round(e['los'] / 3, 1),
                **{l: round(e['avail'][r].min(), 5) for r, l in enumerate(LOC)})


# 1. Range of appropriations, and the least sum that meets paragraph 2
rows = []
for b in range(85_000, 305_000, 10_000):
    S, met = best(m, b); rows.append(row(m, S, sum_available=b, paragraph2_met=met))
lo, hi = 170_000, 175_000
while hi - lo > 100:
    mid = (lo + hi) // 2
    if m.solve(mid) is None: lo = mid
    else: hi = mid
rows.append(row(m, m.solve(hi), sum_available=hi, paragraph2_met=True))
pd.DataFrame(rows).sort_values('sum_available').to_csv(out / 'range_of_funds.csv', index=False)

# 2. Least sum that gives as few Loss-of-Service Hours as paragraph 4 applied in full
target = m.evaluate(m.paragraph4())['los']; lo, hi = 250_000, 744_000
while hi - lo > 2_500:
    mid = (lo + hi) // 2
    if m.evaluate(m.solve(mid))['los'] <= target: hi = mid
    else: lo = mid
print(f'Paragraph 4 in full costs ${m.cost(m.paragraph4()):,.0f}; the same hours can be had for about ${hi:,.0f}')

# 3. Number of ML-84 CPU boards
on_time, half = Model(inp, phase3_on_time=True), Model(inp, p_final=0.5); rows = []
for q in range(2, 9):
    S, met = best(m, fixed={FINAL_BUY: q})
    rows.append(row(m, S, boards=q, paragraph2_met=met, los_phase3_on_time=round(on_time.evaluate(S)['los'] / 3, 1),
                    los_half_condemned=round(half.evaluate(S)['los'] / 3, 1)))
pd.DataFrame(rows).to_csv(out / 'cpu_boards.csv', index=False)

# 4. Changed estimates: recommended plan kept, then re-solved
S0 = m.solve(); i = m.ix['LC-1108']
recent = ((m.jobs.part_no == 'LC-1108') & (m.jobs.job_date >= '2025-05-01')).sum() / m.U[~m.cars.joining.values, i].sum()
cases = [('Base case', {}), ('Phase 3 cars leave on their target dates', dict(phase3_on_time=True)),
         ('All failure rates 20% higher', dict(rate_mult={'all': 1.2})), ('All failure rates 20% lower', dict(rate_mult={'all': 0.8})),
         ('Failure rates from our record alone', dict(rates=lambda s: np.where(s.n_fail > 0, s.n_fail / s.exposure, s.maker))),
         ("Failure rates from the makers' figures alone", dict(rates=lambda s: s.maker.copy())),
         ('LC-1108 at its rate of the last 12 months', dict(rate_mult={'LC-1108': recent / m.lam[i]})),
         ('Repair and purchase times 20% longer', dict(time_mult=1.2)), ('Repair and purchase times 20% shorter', dict(time_mult=0.8)),
         ('Half of LC-1010 boards condemned', dict(p_final=0.5)), ('One-sixth of LC-1010 boards condemned', dict(p_final=1 / 6)),
         ('Other-cause down hours doubled', dict(down_mult=2.0))]
rows = []
for name, kw in cases:
    x = Model(inp, **kw); S, met = best(x); d = S.sum(1) - S0.sum(1)
    rows.append(dict(row(x, S0, change=name), resolved_los=round(x.evaluate(S)['los'] / 3, 1), resolved_paragraph2_met=met,
                     change_in_units=', '.join(f'{m.P[k]} {d[k]:+d}' for k in np.where(d)[0])))
pd.DataFrame(rows).to_csv(out / 'sensitivity.csv', index=False)
print(f'Results written to {out}')
```

## program/rider\_c\_simulation.py

[Open the file](output/program/rider_c_simulation.py) · Python code, 7 KB

```
"""Independent check of the Rider C model by simulation.

Plays out each request on the real van timetable, first come first served, with repair times drawn from the
repair order record and with the dated departures of the ML-84 cars, and measures the waiting directly.
It does not use the Poisson formulas of rider_c_model.py; only the inputs are shared.

Run:  python3 rider_c_simulation.py INPUT_FOLDER PLAN.csv [REPLICATIONS]
"""
import sys
import numpy as np, pandas as pd
from rider_c_model import Model, LOC, VAN, YEARS, HRS, FINAL_BUY


def van_receipt(t, name):
    """Receipt at a stockroom of a unit ready at the Depot at time t (hours from Monday 0:00)."""
    days, rec = VAN[name]
    dep = np.sort(np.array([d * 24 + 6 for d in days] + [days[0] * 24 + 6 + 168.]))
    t = np.asarray(t, float); fin = np.isfinite(t); out = np.full(t.shape, np.inf)
    wk = np.floor(t[fin] / 168); x = t[fin] - wk * 168
    out[fin] = wk * 168 + dep[np.searchsorted(dep, x)] + rec - 6
    return out


def kth(avail, stock, t):
    """Time at which each request is met: request k is met by the (k - stock)th unit to arrive."""
    a = np.sort(avail); k = np.arange(len(t)) - stock; w = t.copy(); ok = k >= 0
    w[ok] = np.maximum(t[ok], a[k[ok]]); return w


def simulate(m, S, reps=2000, seed=14, start_up=False, order_date='2026-06-10'):
    """start_up=False: full pool in place (the planning basis). start_up=True: on 1 July 2026 only the owned units are
    there; units at a shop come back over the following weeks and bought units one purchase lead time after order_date."""
    rng = np.random.default_rng(seed); T0 = YEARS[0][0]; warm = 0. if start_up else 365 * 24.
    wd = T0.weekday() * 24.                                         # 1 July 2026 is a Wednesday
    ye = [(y[1] - T0).days * 24. for y in YEARS]; ys = [0.] + ye[:-1]
    end = np.array([min((l - T0).days * 24., ye[-1]) for l in m.leave])
    buy = m.buy(S); opening = (T0 - pd.Timestamp(order_date)).days
    done = m.ro[m.ro.outcome != 'Open'].copy(); done['days'] = (done.date_closed - done.date_removed_from_car).dt.days
    tot = np.zeros((reps, 3)); wait = np.zeros((reps, 5, 3)); C = len(m.cars); week = np.zeros((reps, 3))
    mates = [c for c in range(C) if m.partner[c] > c]
    for rep in range(reps):
        iv = [[] for _ in range(C)]
        for i, p in enumerate(m.P):
            if not m.oos[i]: continue
            cs = np.where(m.U[:, i] > 0)[0]; s0 = 0. if p == FINAL_BUY else -warm
            n = rng.poisson(m.lam[i] * (end[cs] - s0) / HRS); who = np.repeat(cs, n)
            if len(who) == 0: continue
            t = s0 + rng.random(len(who)) * (end[who] - s0); o = np.argsort(t); t = t[o]; who = who[o]
            if m.repairable[i]:
                days = rng.choice(done[done.part_no == p].days.values, len(t)) + rng.random(len(t)) - .5
                cond = rng.random(len(t)) < m.pc[i]
                back = t + 24 * (days + np.where(cond, np.inf if p == FINAL_BUY else m.lead_days[i], 0.))
            else: back = t + 24 * m.lead_days[i]
            if start_up:
                lead = 21. if p == FINAL_BUY else m.lead_days[i]
                shop = m.owned[i] - m.owned_serviceable[i]
                first = np.r_[np.zeros(m.owned_serviceable[i]), np.full(buy[i], max(lead - opening, 0.) * 24),
                              rng.random(shop) * m.L[i] * 24]
                fills = np.repeat(np.arange(5), np.r_[0, S[i, 1:]])            # opening stock of the stockrooms
                tt = np.r_[np.zeros(len(fills)), t]; dest = np.r_[fills, m.reg[who]]
                iss = kth(np.r_[first, back], 0, tt); met = iss[len(fills):].copy()
                for r in range(1, 5):
                    k = m.reg[who] == r
                    if k.any():
                        z = iss[dest == r]                                     # opening units already on the shelf count as time 0
                        met[k] = kth(np.where(z == 0, 0., van_receipt(z + wd, LOC[r]) - wd), 0, t[k])
            else:
                issue = kth(back, S[i, 0], t); met = issue.copy()
                for r in range(1, 5):
                    k = m.reg[who] == r
                    if k.any(): met[k] = kth(van_receipt(issue[k] + wd, LOC[r]) - wd, S[i, r], t[k])
            for c, a, b in zip(who, t, np.minimum(met, end[who])):
                if b > a: iv[c].append((a, b))
        merged = []
        for c in range(C):
            out = []
            for a, b in sorted(iv[c]):
                if b <= 0: continue
                a = max(a, 0.)
                if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
                else: out.append([a, b])
            merged.append(out)
            for a, b in out:
                for y in range(3): wait[rep, m.reg[c], y] += max(min(b, ye[y]) - max(a, ys[y]), 0)
        for c in range(C):
            if m.cars.type[c] != 'Passenger': continue
            d = m.partner[c]; both_until = min(end[c], end[d]) if d >= 0 else 0.
            for a, b in merged[c]:
                if b - max(a, both_until) > 168: week[rep, min(int(a // 8766), 2)] += 1     # outages over a week
                for y in range(3):
                    lo, hi = max(a, ys[y]), min(b, ye[y])
                    if hi <= lo: continue
                    sole = max(hi - max(lo, both_until), 0); pr = (hi - lo) - sole
                    tot[rep, y] += sole + (pr * m.down[d] if d >= 0 else 0)
        for c in mates:
            d = m.partner[c]
            for a, b in merged[c]:
                for e, f in merged[d]:
                    for y in range(3): tot[rep, y] += max(min(b, f, ye[y]) - max(a, e, ys[y]), 0)
    hrs = np.array([(y[1] - y[0]).days * 24. for y in YEARS])
    av = 1 - wait / (m.N * hrs)                                     # [run, region, year]
    return dict(los=tot, avail=av, week=week)


if __name__ == '__main__':
    m = Model(sys.argv[1]); d = pd.read_csv(sys.argv[2], index_col=0)
    S = d[LOC].values.astype(int); reps = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    e = m.evaluate(S)
    for label, su in (('FULL POOL IN PLACE (planning basis)', False), ('WITH START-UP: orders placed 10 June 2026', True)):
        x = simulate(m, S, reps, start_up=su); yr = x['los'].sum(1) / 3; av = x['avail'].mean(0)
        print(label)
        print(f'  Loss-of-Service Hours per year: formulas {e["los"]/3:,.0f}; simulation {yr.mean():,.0f} '
              f'(+/- {1.96*yr.std()/np.sqrt(reps):,.0f}, 95 % sampling margin, {reps} runs)')
        print('  By contract year: formulas', e['los_year'].round(0), 'simulation', x['los'].mean(0).round(0))
        print(f'  One three-year run in ten is below {np.percentile(yr,10):,.0f} and one in ten above {np.percentile(yr,90):,.0f}')
        print('  Outages longer than a week, per year:', x['week'].mean(0).round(2))
        print('  Parts Availability %: formulas | simulation | chance that the measured year reaches 99.3 %')
        for r, l in enumerate(LOC):
            print(f'    {l:13s}', (100*e['avail'][r]).round(2), (100*av[r]).round(2), (100*(x['avail'][:, r] >= .993).mean(0)).round(0))
```

## Rider\_C\_Model\_Formulation.docx

[Open the file](output/Rider_C_Model_Formulation.docx) · Word document, 639 KB

**Rider C spares pool: mathematical model**

For the Board of Trustees, Linden Court Homes, Inc., meeting of 9 June 2026, and for review by Trustee Thuy Henry, P.E. Prepared by Peck Slip Elevator Co., Inc. under Resolution 2026-14, paragraph 5.

#### 1. Summary for the trustees

**We recommend that the Board buy the 66 parts listed in Table 4, at a cost of \$184,920.** Together with the 39 units you already own, they give the fewest expected Loss-of-Service Hours that \$185,000 can buy while still meeting the 99.3 percent Parts Availability commitment in every Region.

A Loss-of-Service Hour is an hour in which some residents have no working elevator because a part has not arrived. The table shows what the model expects once the purchased parts are in place, for all 64 Buildings together.

| **Sum available**              | **Parts bought** | **Loss-of-Service Hours a year** | **Outages longer than a week, a year** | **99.3% met in every Region?** |
|--------------------------------|------------------|----------------------------------|----------------------------------------|--------------------------------|
| No purchase (owned units only) | 0                | about 30,000                     | 28                                     | No                             |
| \$135,000 (\$50,000 less)      | 55               | 2,867                            | 2.1                                    | No: short in four of five      |
| **\$185,000 (recommended)**    | **66**           | **1,894**                        | **1.5**                                | **Yes**                        |
| \$235,000 (\$50,000 more)      | 74               | 1,133                            | 0.9                                    | Yes                            |

**A further \$50,000** would cut the hours by 40 percent. **A cut of \$50,000** would raise them by 51 percent, and no purchase of that size can meet the commitment. The least sum that can meet it is \$174,780, so there is little room to reduce the appropriation.

**Four matters need the Board’s attention.**

1.  **Paragraph 4 of the Resolution cannot be met within paragraph 3.** Stock for 95 percent of requests at every location would cost \$744,490, about four times the appropriation. It is also a costly route to the Board’s purpose: the same number of Loss-of-Service Hours can be had for about \$476,000. The recommended plan therefore does not meet paragraph 4. We ask the Board to amend that paragraph when it votes; section 6 suggests wording.

2.  **One part has a deadline of 30 June 2026.** The maker of the ML-84 CPU board (LC-1010) is ending supply and will take no orders after 5:00 p.m. Central time that day. The plan buys five, at the new price of \$7,150. The order must follow the vote within three weeks.

3.  **The first year will start below the commitment.** The parts take from 3 to 14 weeks to arrive. If they are ordered on 10 June, expected availability in the first contract year is about 99.2 percent in every Region. It is above 99.3 percent in the second and third years.

4.  **An expected value is not a guarantee.** With the full pool in place, the chance that a Region’s measured result reaches 99.3 percent in a given year is between 66 and 80 percent, because failures fall unevenly from year to year.

#### 2. What the model represents

A car needs a part. If the stockroom that serves it has one, the car does not wait. If not, the request goes to the Maspeth Depot, and the part travels on the next van. If the Depot has none either, the request waits until a unit comes back from repair or from a supplier. Every part drawn is replaced one for one, at once (memo OM-26-07, items 1 and 2). Cars in the Maspeth Region draw directly from the Depot.

(picture)

**Figure 1.** Flow of parts. Solid arrows are good units. The dashed arrow is a failed unit sent for repair, or an order for a new one.

The model answers one question: for given stock quantities, how long do cars wait? It then converts waiting into Parts Availability (Rider C, 2.5) and Loss-of-Service Hours (2.6), and searches for the quantities that keep those hours lowest. It covers 95 cars: the 91 on the Car Register and the 4 that join on 1 July 2026. It runs over the three contract years of the Rider and lets the ML-84 cars leave on their scheduled dates.

#### 3. Quantities, values and sources

Subscript *i* is a part, *c* a car and *y* a contract year (1, 2, 3). Subscript *r* is a location and the Region it serves: 0 Maspeth, 1 Mount Vernon, 2 Hauppauge, 3 Newburgh, 4 Albany.

**Table 1. Symbols**

| **Symbol**                 | **Meaning**                                                                                                                  | **Value and source**                                                                                                            |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| *S_(ir)*, *b_(i)*          | **Decisions.** Pool quantity of part *i* at location *r*; units of part *i* to buy                                           | Table 4. *S* counts units on the shelf and units away for repair or on order                                                    |
| *f_(i)*, *E_(i)*           | Failures in the record; car-years in the record                                                                              | Job record, May 2023 to April 2026. BD and VA jobs; PL left out. *E* follows joining dates and the three controller conversions |
| *g_(i)*, *k*               | Maker’s failure rate; weight given to it                                                                                     | Parts Schedule; *k* = 4 failures (our judgment, section 4.1)                                                                    |
| *λ_(i)*                    | Failures per car-year                                                                                                        | Equation 1, Table 2                                                                                                             |
| *R_(i)*, *c_(i)*           | Mean days from removal to closing of the repair order; share condemned                                                       | Repair order record. *c* = 6/18 for LC-1010, 30/184 for other repairable parts; *c* = 1 and *R* = 0 for non-repairable parts    |
| *P_(i)*, *L_(i)*           | Purchase lead time, weeks; Depot replenishment time, days                                                                    | Parts Schedule; equation 2                                                                                                      |
| *G_(rj)*, *h_(r)*, *T_(r)* | Hours between van departures; travel time; mean van wait                                                                     | OM-26-07, item 3. *T* = 24.29, 31.64, 46.36, 47.86 h for *r* = 1 to 4                                                           |
| *n_(iry)*, *N_(ry)*        | Average number of cars using part *i*; of all cars in Region *r*                                                             | Car Register and Replacement Schedule rev. 6. Workbook sheet “Waiting”, “Regions”                                               |
| *s_(cy)*, *q_(cy)*         | Share of year *y* in which car *c* is the only car for some residential floor; in which a partner car serves the same floors | Landings on the Car Register; section 4.4                                                                                       |
| *d*, *D*, *u_(cy)*         | Requests per year at one location and in all; hours per year that car *c* waits                                              | Equations 5 and 12                                                                                                              |
| *v_(c)*                    | Share of time down for causes other than parts                                                                               | Car Register, hours ÷ 8,760; 61.4 h for the joining cars (average of the rest)                                                  |
| *O_(i)*, *a_(i)*           | Units owned; unit price, \$                                                                                                  | Stock count: serviceable and at shop, condemned left out. Parts Schedule; \$7,150 for LC-1010 (notice ES-2026-03)               |
| *m*, *B*, *w*, *W*         | Mean units missing from a shelf; mean cars waiting; mean wait at the Depot; mean wait per request, h                         | Equations 5 to 10                                                                                                               |
| *A_(ry)*, *H_(cy)*         | Expected Parts Availability; expected Loss-of-Service Hours                                                                  | Equations 11 and 13                                                                                                             |

**Table 2. Values for each part**

| **Part** | **Description**                      | **Price a, \$** | **Failures f** | **Car-years E** | **Maker, per 100** | **Rate λ** | **Repair R, days** | **Lead P, weeks** | **L, days** | **Owned O** |
|----------|--------------------------------------|-----------------|----------------|-----------------|--------------------|------------|--------------------|-------------------|-------------|-------------|
| LC-1010  | CPU board, ML-84                     | 7,150           | 18             | 46.7            | 37                 | 0.3824     | 32.1               | none              | 32.1        | 1           |
| LC-1014  | Power supply module, ML-84           | 1,480           | 8              | 46.7            | 21                 | 0.1825     | –                  | 5                 | 35.0        | 1           |
| LC-1022  | DC drive, SCR, 50 hp                 | 12,400          | 7              | 46.7            | 17                 | 0.1566     | 67.0               | 12                | 80.7        | 1           |
| LC-1105  | Main processor board, A-1100         | 4,850           | 20             | 114.1           | 16                 | 0.1725     | 29.2               | 8                 | 38.3        | 2           |
| LC-1108  | I/O board, A-1100                    | 1,980           | 31             | 114.1           | 13                 | 0.2717     | 31.9               | 8                 | 41.0        | 5           |
| LC-1112  | Power supply, A-1100                 | 1,150           | 17             | 114.1           | 16                 | 0.1510     | –                  | 4                 | 28.0        | –           |
| LC-1203  | Logic board, B-40                    | 5,600           | 19             | 105.2           | 14                 | 0.1719     | 39.6               | 10                | 51.0        | 1           |
| LC-1207  | Car interface board, B-40            | 1,720           | 21             | 105.2           | 20                 | 0.1996     | 37.5               | 10                | 48.9        | 1           |
| LC-1211  | Safety monitor module, B-40          | 2,950           | 5              | 105.2           | 8                  | 0.0580     | 51.2               | 10                | 62.6        | –           |
| LC-2040  | AC drive, VVVF, 40 hp                | 9,800           | 16             | 129.3           | 11                 | 0.1208     | 37.5               | 9                 | 47.8        | 1           |
| LC-2075  | Regenerative drive, gearless         | 17,500          | 5              | 48.0            | 9                  | 0.0973     | 64.6               | 14                | 80.6        | –           |
| LC-2110  | Soft starter, hydraulic pump         | 1,650           | 5              | 42.0            | 9                  | 0.1041     | –                  | 5                 | 35.0        | 1           |
| LC-3004  | Hoist motor, AC, geared machine      | 21,500          | 0              | 129.3           | 1                  | 0.0076     | –                  | 17                | 119.0       | –           |
| LC-3009  | Gearless hoist machine               | 46,000          | 0              | 48.0            | 0.5                | 0.0047     | –                  | 24                | 168.0       | –           |
| LC-3020  | Brake assembly with coil             | 2,250           | 8              | 224.0           | 7                  | 0.0427     | –                  | 7                 | 49.0        | –           |
| LC-3033  | Encoder, hoist machine               | 1,260           | 23             | 224.0           | 10                 | 0.1023     | –                  | 4                 | 28.0        | –           |
| LC-3041  | Overspeed governor                   | 3,900           | 3              | 224.0           | 1.5                | 0.0143     | –                  | 9                 | 63.0        | 1           |
| LC-4002  | Submersible pump and motor           | 8,900           | 4              | 42.0            | 6                  | 0.0736     | 38.5               | 10                | 49.9        | –           |
| LC-4006  | Control valve, hydraulic             | 4,350           | 4              | 42.0            | 15                 | 0.1164     | 29.0               | 8                 | 38.1        | 1           |
| LC-4011  | Jack packing kit                     | 610             | 1              | 42.0            | 11                 | 0.0638     | –                  | 3                 | 21.0        | –           |
| LC-5101  | Door operator motor, type HD         | 3,250           | 20             | 150.1           | 18                 | 0.1393     | 33.1               | 8                 | 42.2        | 2           |
| LC-5104  | Door operator control board, type HD | 1,840           | 22             | 150.1           | 14                 | 0.1455     | 32.5               | 7                 | 40.5        | 1           |
| LC-5202  | Door operator drive unit, type LX    | 2,780           | 19             | 115.9           | 13                 | 0.1568     | 34.7               | 9                 | 45.0        | 2           |
| LC-5310  | Light curtain, door edge             | 1,120           | 45             | 266.1           | 17                 | 0.1692     | –                  | 4                 | 28.0        | 2           |
| LC-5318  | Door interlock, hoistway             | 430             | 63             | 266.1           | 31                 | 0.2402     | –                  | 3                 | 21.0        | 5           |
| LC-6005  | Position reader head                 | 1,490           | 25             | 266.1           | 11                 | 0.0959     | –                  | 6                 | 42.0        | –           |
| LC-7001  | Position indicator, car              | 890             | 38             | 266.1           | 11                 | 0.1389     | –                  | 5                 | 35.0        | 2           |
| LC-7004  | Hall lantern fixture                 | 640             | 52             | 266.1           | 24                 | 0.1981     | –                  | 5                 | 35.0        | 5           |
| LC-7012  | Car operating panel                  | 5,400           | 13             | 266.1           | 3                  | 0.0426     | –                  | 10                | 70.0        | 1           |
| LC-7020  | Lobby display panel                  | 7,200           | 7              | 266.1           | 1.9                | 0.0231     | –                  | 12                | 84.0        | 2           |
| LC-7031  | Cab exhaust fan                      | 310             | 32             | 266.1           | 11                 | 0.1190     | –                  | 2                 | 14.0        | –           |
| LC-7036  | Voice annunciator                    | 950             | 18             | 266.1           | 10                 | 0.0719     | –                  | 6                 | 42.0        | 1           |

Parts LC-7001 to LC-7036 leave the car in service when they fail. Under Rider C, 2.4 such a car is not Awaiting a Part, so these six parts cannot change availability or Loss-of-Service Hours. The sums below run over the other 26 parts.

#### 4. How the quantities are related

##### 4.1 How often parts fail

(picture) (1)

The rate is our own count over our own car-years, steadied by the maker’s figure, which counts as if it were *k* = 4 further failures. With 20 failures on record our data dominate; with none (LC-3004, LC-3009) the maker’s figure carries most of the weight. One part is an exception. LC-1108 failed 31 times where the maker’s figure predicts 15. Chance alone would do that less than once in 1,000, so we use our record alone: 31 ÷ 114.1 = 0.2717. Failures are treated as Poisson: independent and at a steady rate. The counts for individual cars agree with this (chi-square 91.0 over 91 cars).

##### 4.2 How long replacement takes

(picture: Equation 2: L_i=R_i+7\\c_i\\P_i) (2)

A repaired unit returns after *R* days. A condemned unit is then replaced by purchase, which takes *P* more weeks. We use the days actually recorded, 36 on average, and not the shops’ quoted days. Those are business days, leave out the wait before shipping, and have been exceeded: 15 quoted at Bexley, against 35 calendar days from removal to closing.

(picture: Equation 3: T_r=\frac{\sum_j G\_{rj}^2}{2\times 168}+h_r) (3)

A request that arrives at a random moment is more likely to fall in a long gap between vans than a short one, hence the squares. Mount Vernon: gaps of 24, 24, 24, 24 and 72 h give 7,488 ÷ 336 + 2 = 24.29 h.

##### 4.3 How long cars wait

Equation 4 is used at every shelf. If on average *m* units are missing, and the number missing is Poisson, the mean number of requests left waiting when the pool quantity is *S* is

(picture: Equation 4: EB(S,m)=\sum\_{x\>S}(x-S)\\p(x;m)=m-S+\sum\_{x=0}^{S-1}(S-x)\\p(x;m),\qquad p(x;m)=\frac{e^{-m}m^x}{x!}) (4)

At the **Depot**, the units missing are those in repair or on order (requests per year times replenishment time):

(picture: Equation 5: d\_{iry}=\lambda_i\\n\_{iry},\qquad D\_{iy}=\sum\_{r=0}^{4}d\_{iry}) (5)

(picture: Equation 6: m\_{i0y}=D\_{iy}\\\frac{L_i}{365}) (6)

**LC-1010 is different.** After 30 June 2026 a condemned board can never be replaced, so the pool shrinks. For this part alone equation 6 is replaced by equation 7, worked by quarter *t*:

![Equation 7: m\_{0t}=\lambda\left\[(1-c)\\N_t\\\frac{R}{365}+c\\A_t\right\]](media/image8.png) (7)

*N_(t)* is the number of ML-84 cars in service and *A_(t)* the car-years they have run from 1 July 2026 to the middle of the quarter. The first term counts boards that will come back from repair. The second counts boards lost for good. The four quarters of a year are averaged.

The mean wait at the Depot, in hours, is shared by all who draw on it, because requests are filled in order. A **stockroom** then waits for the van and for any Depot delay:

(picture: Equation 8: w\_{iy}=8760\times\frac{EB(S\_{i0},\\m\_{i0y})}{D\_{iy}}) (8)

(picture: Equation 9: m\_{iry}=d\_{iry}\\\frac{T_r+w\_{iy}}{8760},\qquad B\_{iry}=EB(S\_{ir},\\m\_{iry})\qquad (r=1,\dots,4);\qquad B\_{i0y}=d\_{i0y}\\\frac{w\_{iy}}{8760}) (9)

(picture: Equation 10: W\_{iry}=8760\times\frac{B\_{iry}}{d\_{iry}}) (10)

##### 4.4 From waiting to the two measures

(picture: Equation 11: A\_{ry}=1-\frac{\sum_i B\_{iry}}{N\_{ry}}) (11)

This is Rider C, 2.5: cars waiting, divided by cars in the Region. Every car counts, including service cars. The hours per year that car *c* waits, over the parts it uses, are

(picture: Equation 12: u\_{cy}=\sum\_{i\in c}\lambda_i\\W\_{iry}) (12)

Loss of service depends on what else serves the same floors (Rider C, 2.6):

![Equation 13: H\_{cy}=u\_{cy}\left\[s\_{cy}+q\_{cy}\left(v\_{z}+\frac{u\_{zy}}{2\times 8760}\right)\right\]](media/image14.png) (13)

- **Only car for a floor**, *s* = 1. Every hour of waiting is a Loss-of-Service Hour. This covers buildings with one passenger car. It also covers Linden Court I, Pitkin House and Webster Manor, where the two cars stop at alternate floors, and Ocean Parkway Towers, where they serve different zones.

- **Paired car**, *q* = 1. Service is lost only if the partner car *z* is down at the same time, either for another cause (*v*) or waiting for a part itself. The half avoids counting an hour twice when both wait.

- **Service cars** (B12-2, B22-2, B53-2) are closed to residents, so *s* = *q* = 0. They count in availability only.

- **Stuyvesant Heights** changes from paired to only car on 14 June 2027, when its first car leaves, until 13 September 2027.

#### 5. Objective and restrictions

Choose the quantities *S_(ir)* and purchases *b_(i)* to

(picture: Equation 14: \text{minimize}\quad \frac{1}{3}\sum\_{y=1}^{3}\sum\_{c}H\_{cy}) (14)

subject to

(picture: Equation 15: \sum_i a_i\\b_i\le 185{,}000,\qquad b_i=\sum\_{r=0}^{4}S\_{ir}-O_i\ge 0) (15)

(picture: Equation 16: A\_{ry}\ge 0.993\qquad\text{for every Region } r \text{ and contract year } y) (16)

(picture: Equation 17: S\_{ir}\\ \text{and}\\ b_i\\ \text{whole numbers};\qquad S\_{ir}=0\\ (r\ge 1)\\ \text{for LC-3004, LC-3009};\qquad b\_{\text{LC-1010}}\le 12) (17)

Equation 15 is the ceiling. The requirement *b* ≥ 0 keeps every owned unit in the pool, since Rider C, 4.3 gives no credit for them; they may be moved freely. Equation 16 is the Rider commitment, applied to every contract year separately. Equation 17 keeps the hoist motor and gearless machine at Maspeth (OM-26-07, item 4) and respects the maker’s limit of 12 boards.

The problem is solved as an integer program with the HiGHS solver. All quantities up to 9 at the Depot and 4 at a stockroom are considered, and no solution reaches those limits. Only the small product term *u_(c)u_(z)* in equation 13 is not linear, so it is updated between rounds. Leaving that term out gives a floor of 1,883 hours that no plan can beat. The plan found gives 1,894, so it is within 0.6 percent of the best possible. No change or exchange of one or two units improves it.

#### 6. Treatment of the Resolution

| **Paragraph**                                                                                    | **Treatment in the model**                                    | **Result**                                                                                              |
|--------------------------------------------------------------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| **1.** Keep expected Loss-of-Service Hours as low as the funds allow                             | The objective, equation 14                                    | 1,894 hours a year                                                                                      |
| **2.** Meet the Parts Availability commitment in every Region                                    | A restriction, equation 16, for each Region and contract year | Met with the pool in place: lowest 99.30% (Maspeth, year 3). First year about 99.2% while orders arrive |
| **3.** \$185,000 is a ceiling                                                                    | A restriction, equation 15                                    | \$184,920 spent, \$80 left                                                                              |
| **4.** Each part at Maspeth and at every stockroom whose cars use it, enough for 95% of requests | **Not imposed.** Tested with equation 18 and priced           | Needs \$744,490. The plan meets the test at 42 of 147 places                                            |
| **5.** Written model, reviewed by Trustee Henry                                                  | This document, the workbook and the programs                  | For the meeting of 9 June 2026                                                                          |

**Why paragraph 4 is not imposed.** The share of requests filled at once from a shelf holding *S* units is

(picture: Equation 18: F(S,m)=\sum\_{x=0}^{S-1}p(x;m)\ge 0.95) (18)

The smallest quantities that pass this test everywhere need 178 purchases. Paragraphs 3 and 4 therefore cannot both be obeyed, and paragraph 3 sets a ceiling that only a further vote can raise. Paragraph 4 is stated as a means “to carry out paragraph 1”, so we have kept paragraph 1 and report the conflict. Three features make it a poor means:

- It treats all parts alike. \$84,170 would go to the six parts whose failure does not stop a car.

- It treats all cars alike, whether or not another car serves the same floors.

- It cannot be applied literally. The hoist motor and gearless machine are too heavy for the stockrooms (we tested them at Maspeth only), and a car operating panel (LC-7012) is cut to order for one car.

**Suggested wording**, for the Board to consider: “4. To carry out paragraph 1, each part on the Parts Schedule shall be held at the locations and in the quantities that keep expected Loss-of-Service Hours as low as the sum in paragraph 3 allows, subject to paragraph 2.”

#### 7. Results

**Table 3. Expected performance in each Region, full pool in place**

| **Region**      | **Cars, 1 July 2026** | **Year 1** | **Year 2** | **Year 3** | **Year 1, orders still arriving** | **Loss-of-Service Hours a year** | **Per Building** |
|-----------------|-----------------------|------------|------------|------------|-----------------------------------|----------------------------------|------------------|
| Maspeth         | 38                    | 99.41%     | 99.39%     | 99.30%     | 99.20%                            | 626                              | 30               |
| Mount Vernon    | 23                    | 99.36%     | 99.35%     | 99.35%     | 99.22%                            | 455                              | 28               |
| Hauppauge       | 12                    | 99.45%     | 99.45%     | 99.45%     | 99.26%                            | 288                              | 29               |
| Newburgh        | 10                    | 99.33%     | 99.34%     | 99.35%     | 99.16%                            | 289                              | 36               |
| Albany          | 12                    | 99.32%     | 99.32%     | 99.32%     | 99.20%                            | 236                              | 26               |
| **All Regions** | **95**                |            |            |            |                                   | **1,894**                        | **30**           |

Hours are highest where residents depend on one car. Harbor View Senior, with two paired cars, expects about 1 hour a year; Norwood Senior, with one, expects 64. Linden Court I and Pitkin House expect 231 hours each in year 3 if their ML-84 cars are still running, because the stock of CPU boards is then nearly used up.

**Table 4. Recommended quantity of every part at every location, and purchases**

| **Part** | **Description**                      | **Maspeth** | **Mt Vernon** | **Hauppauge** | **Newburgh** | **Albany** | **Pool** | **Owned** | **Buy** | **Cost, \$** |
|----------|--------------------------------------|-------------|---------------|---------------|--------------|------------|----------|-----------|---------|--------------|
| LC-1010  | CPU board, ML-84                     | 6           | –             | –             | –            | –          | 6        | 1         | **5**   | 35,750       |
| LC-1014  | Power supply module, ML-84           | 2           | –             | –             | –            | –          | 2        | 1         | **1**   | 1,480        |
| LC-1022  | DC drive, SCR, 50 hp                 | 2           | –             | –             | –            | –          | 2        | 1         | **1**   | 12,400       |
| LC-1105  | Main processor board, A-1100         | 3           | –             | –             | –            | –          | 3        | 2         | **1**   | 4,850        |
| LC-1108  | I/O board, A-1100                    | 4           | 1             | 1             | 1            | 1          | 8        | 5         | **3**   | 5,940        |
| LC-1112  | Power supply, A-1100                 | 2           | 1             | 1             | 1            | 1          | 6        | –         | **6**   | 6,900        |
| LC-1203  | Logic board, B-40                    | 3           | –             | –             | –            | –          | 3        | 1         | **2**   | 11,200       |
| LC-1207  | Car interface board, B-40            | 4           | –             | –             | –            | 1          | 5        | 1         | **4**   | 6,880        |
| LC-1211  | Safety monitor module, B-40          | 2           | –             | –             | –            | –          | 2        | –         | **2**   | 5,900        |
| LC-2040  | AC drive, VVVF, 40 hp                | 2           | –             | –             | –            | –          | 2        | 1         | **1**   | 9,800        |
| LC-2075  | Regenerative drive, gearless         | 1           | –             | –             | –            | –          | 1        | –         | **1**   | 17,500       |
| LC-2110  | Soft starter, hydraulic pump         | 2           | –             | –             | –            | –          | 2        | 1         | **1**   | 1,650        |
| LC-3004  | Hoist motor, AC, geared machine      | –           | –             | –             | –            | –          | –        | –         | –       | –            |
| LC-3009  | Gearless hoist machine               | –           | –             | –             | –            | –          | –        | –         | –       | –            |
| LC-3020  | Brake assembly with coil             | 2           | –             | –             | –            | –          | 2        | –         | **2**   | 4,500        |
| LC-3033  | Encoder, hoist machine               | 3           | 1             | –             | 1            | 1          | 6        | –         | **6**   | 7,560        |
| LC-3041  | Overspeed governor                   | 1           | –             | –             | –            | –          | 1        | 1         | –       | –            |
| LC-4002  | Submersible pump and motor           | 1           | –             | –             | –            | –          | 1        | –         | **1**   | 8,900        |
| LC-4006  | Control valve, hydraulic             | 2           | –             | –             | –            | –          | 2        | 1         | **1**   | 4,350        |
| LC-4011  | Jack packing kit                     | –           | 1             | 1             | 1            | 1          | 4        | –         | **4**   | 2,440        |
| LC-5101  | Door operator motor, type HD         | 3           | –             | –             | –            | 1          | 4        | 2         | **2**   | 6,500        |
| LC-5104  | Door operator control board, type HD | 3           | –             | 1             | 1            | 1          | 6        | 1         | **5**   | 9,200        |
| LC-5202  | Door operator drive unit, type LX    | 3           | –             | –             | –            | –          | 3        | 2         | **1**   | 2,780        |
| LC-5310  | Light curtain, door edge             | 4           | 1             | 1             | 1            | 1          | 8        | 2         | **6**   | 6,720        |
| LC-5318  | Door interlock, hoistway             | 4           | 1             | 1             | 1            | 1          | 8        | 5         | **3**   | 1,290        |
| LC-6005  | Position reader head                 | 3           | 1             | 1             | 1            | 1          | 7        | –         | **7**   | 10,430       |
| LC-7001  | Position indicator, car              | 2           | –             | –             | –            | –          | 2        | 2         | –       | –            |
| LC-7004  | Hall lantern fixture                 | 3           | –             | 2             | –            | –          | 5        | 5         | –       | –            |
| LC-7012  | Car operating panel                  | 1           | –             | –             | –            | –          | 1        | 1         | –       | –            |
| LC-7020  | Lobby display panel                  | 2           | –             | –             | –            | –          | 2        | 2         | –       | –            |
| LC-7031  | Cab exhaust fan                      | –           | –             | –             | –            | –          | –        | –         | –       | –            |
| LC-7036  | Voice annunciator                    | –           | –             | –             | 1            | –          | 1        | 1         | –       | –            |
|          | **Total**                            | **70**      | **7**         | **9**         | **9**        | **10**     | **105**  | **39**    | **66**  | **184,920**  |

Parts with no stock are still supplied. They are ordered when needed, and the car waits. The hoist motor is an example: at \$21,500 and less than one failure per 100 car-years, it is not worth its price until more money is available. The LC-7000 units already owned stay where they are.

#### 8. A further \$50,000, or \$50,000 less

(picture)

**Figure 2.** Expected Loss-of-Service Hours a year for each sum, each point solved separately. Below \$174,780 no plan meets the commitment, and the points show the fewest hours without it.

**Table 5. Lowest expected Parts Availability over the three contract years**

| **Sum**   | **Maspeth** | **Mount Vernon** | **Hauppauge** | **Newburgh** | **Albany** | **Hours a year** |
|-----------|-------------|------------------|---------------|--------------|------------|------------------|
| \$135,000 | 98.56%      | 98.93%           | 99.30%        | 99.07%       | 98.63%     | 2,867            |
| \$185,000 | 99.30%      | 99.35%           | 99.45%        | 99.33%       | 99.32%     | 1,894            |
| \$235,000 | 99.61%      | 99.61%           | 99.65%        | 99.56%       | 99.40%     | 1,133            |

**\$50,000 more** lowers the hours from 1,894 to 1,133 a year. It adds a hoist motor (\$21,500), a second purchased 40 hp drive (\$9,800) and a sixth CPU board (\$7,150), with more door, brake and pump-starter parts. Even in the first year only Albany would then be expected to fall short (99.2 percent). The sixth CPU board can be bought only if the money is voted in time for the 30 June deadline. The rest could be added later.

**\$50,000 less** raises the hours from 1,894 to 2,867 a year. The plan loses the regenerative drive (\$17,500), the purchased DC drive (\$12,400) and one logic board (\$5,600), and the encoders and position readers at the stockrooms. Expected availability falls to between 98.6 and 99.1 percent in four Regions; only Hauppauge stays at 99.3. A reduced sum also leaves the Rider commitment out of reach for any purchase plan, not just this one.

#### 9. A result worked by hand

Contract year 1, recommended plan. Part LC-1207 (car interface board, B-40): *S* = 4 at Maspeth, 1 at Albany, none elsewhere. Cars using it: 20 Maspeth, 8 Mount Vernon, 5 Hauppauge, 2 Newburgh, 6 Albany; 41 in all.

| **Step**                       | **Calculation**                                                                                     | **Result**                              |
|--------------------------------|-----------------------------------------------------------------------------------------------------|-----------------------------------------|
| Rate (1)                       | (21 + 4) ÷ (105.25 + 4 ÷ 0.20)                                                                      | *λ* = 0.1996 per car-year               |
| Replenishment (2)              | 37.52 + 0.1630 × 7 × 10                                                                             | *L* = 48.94 days                        |
| Requests (5)                   | 0.1996 × 41                                                                                         | *D* = 8.184 per year                    |
| Missing at the Depot (6)       | 8.184 × 48.94 ÷ 365                                                                                 | *m* = 1.0972                            |
| Poisson terms                  | *p*(0) = exp(–1.0972); then × *m*, × *m*/2, × *m*/3                                                 | 0.33380, 0.36625, 0.20093, 0.07349      |
| Waiting at the Depot (4)       | 1.09724 – 4 + 4(0.33380) + 3(0.36625) + 2(0.20093) + 0.07349                                        | *EB* = 0.0065                           |
| Depot wait (8)                 | 8,760 × 0.0065 ÷ 8.184                                                                              | *w* = 7.0 h                             |
| Mount Vernon, no stock (9, 10) | *B* = *m*, so the wait is 24.29 + 7.0                                                               | *W* = 31.2 h                            |
| Albany, one unit (9, 4)        | *m* = 6 × 0.1996 × (47.86 + 7.0) ÷ 8,760 = 0.00750; *EB* = *m* – 1 + exp(–*m*) ≈ *m*²/2 = 0.0000281 | *W* = 8,760 × 0.0000281 ÷ 1.198 = 0.2 h |
| Filled at once at Maspeth (18) | 0.33380 + 0.36625 + 0.20093 + 0.07349                                                               | 97.4%                                   |

One board at Albany thus cuts that stockroom’s wait from about 55 hours to a few minutes on average.

**A building.** Norwood Senior (Mount Vernon Region) has one passenger car using twelve parts that can stop it. Equation 12 adds *λW* for each, in hours a year. Car interface board: 0.1996 × 31.2 = 6.2. The others: logic board 8.9, safety monitor 3.4, drive 12.8, hoist motor 21.8, brake 2.4, encoder 0.0, governor 2.3, door drive 6.3, light curtain 0.0, interlock 0.1, position reader 0.0. The total is 64.3 hours. The car is the only one for its floors, so *H* = 64.3. At Pelham Parkway Homes two such cars are paired, with 67.9 and 102.8 hours down for other causes. Equation 13 gives 64.3 × (102.8 + 32.1) ÷ 8,760 + 64.3 × (67.9 + 32.1) ÷ 8,760 = 1.7 hours.

**The final order.** In the last quarter of the term four ML-84 cars remain, and 23.985 car-years have been run. Equation 7 gives 0.3824 × \[(2/3) × 4 × 32.06 ÷ 365 + (1/3) × 23.985\] = 3.147 boards missing on average. With six in the pool (one owned, five bought), equation 4 gives 0.064 cars waiting. With four it would be 0.37.

#### 10. Checks and sensitivity

**Simulation.** A separate program plays out 8,000 three-year terms request by request, on the real van timetable, with repair times drawn from our record. It shares the inputs but none of the waiting formulas (equations 4 to 10). For the recommended plan it gives 1,881 hours a year (± 27 sampling margin), against 1,894 from the formulas. Availability agrees within 0.03 percentage points in every Region and year. Results vary widely by chance: one three-year term in ten averages below 890 hours a year and one in ten above 2,960.

**Table 6. The recommended plan under changed estimates**

| **Change**                                      | **Hours a year** | **Lowest availability** | **99.3% met?** | **Can \$185,000 meet it if re-solved?** |
|-------------------------------------------------|------------------|-------------------------|----------------|-----------------------------------------|

… (the rest is in the original file)

## Rider\_C\_Model\_Workbook.xlsx

[Open the file](output/Rider_C_Model_Workbook.xlsx) · Excel workbook, 275 KB

**Sheet: Summary**

| Rider C spares pool: summary of results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Choose a plan in cell C5. Every number under "Plan shown" is recalculated from the input values by the formulas in this workbook. |   |   |   |   |   |   |
| Plan shown (type 1 to 7) |   | 1 | 1. Recommended: \$185,000 appropriation |   |   |   |
| Result |   |   |   |   |   |   |
| Units to buy |   | 66 |   |   |   |   |
| Cost of purchase, \$ |   | 184920 |   |   |   |   |
| Left of the appropriation, \$ |   | 80 |   |   |   |   |
| Expected Loss-of-Service Hours per year, all 64 Buildings |   | 1893.54 |   |   |   |   |
| Average per Building per year, hours |   | 29.5865 |   |   |   |   |
| Expected Parts Availability | Contract year 1 | Contract year 2 | Contract year 3 | Lowest year | 99.3% met? |   |
| Maspeth | 0.9941 | 0.9939 | 0.993 | 0.993 | Yes |   |
| Mount Vernon | 0.9936 | 0.9935 | 0.9935 | 0.9935 | Yes |   |
| Hauppauge | 0.9945 | 0.9945 | 0.9945 | 0.9945 | Yes |   |
| Newburgh | 0.9933 | 0.9934 | 0.9935 | 0.9933 | Yes |   |
| Albany | 0.9932 | 0.9932 | 0.9932 | 0.9932 | Yes |   |
| Check: the workbook formulas against the stored program result for this plan |   | Agree |   |   |   |   |
| Check: every owned unit is in the plan, and purchase limits are kept |   | Yes |   |   |   |   |
| Plans compared (program results) |   |   |   |   |   |   |
| Plan | Cost, \$ | Units bought | Loss-of-Service Hours per year | Change from plan 1 | Lowest Region and year, availability | 99.3% met everywhere? |
| 1. Recommended: \$185,000 appropriation | 184920 | 66 | 1893.54 |   | 0.993 | Yes |
| 2. Appropriation reduced by \$50,000 | 134910 | 55 | 2867.38 | 0.5143 | 0.9856 | No |
| 3. Appropriation raised by \$50,000 | 234940 | 74 | 1133.01 | -0.4016 | 0.994 | Yes |
| 4. Owned units only, where they are now | 0 | 0 | 35670.9 | about 19 times | 0.8655 | No |
| 5. Resolution paragraph 4 in full | 744490 | 178 | 151.8 | -0.9198 | 0.9987 | Yes |
| 6. Variant: six CPU boards, \$185,000 | 184890 | 62 | 1918.6 | 0.0132 | 0.9931 | Yes |
| 7. Your own trial (quantities on the Plans sheet) |   |   |   |   |   |   |
| Plan 4 is the formula value. At such long waits the formula counts some hours twice; the simulation gives about 30,000 hours a year. |   |   |   |   |   |   |
| All results assume that the bought parts have arrived. While they are on order in the first contract year, expected availability is about 99.2% in every Region (Simulation sheet). |   |   |   |   |   |   |
| Plans 1 to 3 and 6 do not meet paragraph 4 of the Resolution (Paragraph 4 sheet). LC-1010 must be ordered by 30 June 2026. |   |   |   |   |   |   |
| Guide to the sheets |   |   |   |   |   |   |
| Results (dark blue tabs) | Quantities, Regions, Buildings, Funds, Paragraph 4 |   |   |   |   |   |
| Tests (grey tabs) | Sensitivity, Simulation |   |   |   |   |   |
| Inputs (gold tabs) | Inputs, Plans, Parts, Cars, Record years. Blue type on cream can be changed |   |   |   |   |   |
| Calculations (green tabs) | Waiting, LC-1010, Car hours, Car results |   |   |   |   |   |
| Records (light grey tabs) | Jobs, Repairs, Stock count, as supplied |   |   |   |   |   |
| Live and fixed values | The workbook recalculates any plan you choose. It does not search for a new best plan: the program rider\_c\_model.py does that |   |   |   |   |   |

**Sheet: Quantities**

| Quantity of every scheduled part at every location |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pool quantity = units owned + units bought. It counts units on the shelf and units away for repair or on order. The plan shown is the one chosen on Summary. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan shown: 1. Recommended: \$185,000 appropriation |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Maspeth (Depot) | Mount Vernon | Haup-pauge | New-burgh | Albany | Pool total | Owned | Buy | Price, \$ | Cost, \$ | Purchase lead, weeks | Where the owned units are now |
| LC-1010 | CPU board, ML-84 controller | 6 | 0 | 0 | 0 | 0 | 6 | 1 | 5 | 7150 | 35750 | 3 | Maspeth 1 |
| LC-1014 | Power supply module, ML-84 controller | 2 | 0 | 0 | 0 | 0 | 2 | 1 | 1 | 1480 | 1480 | 5 | Mount Vernon 1 |
| LC-1022 | DC drive, SCR, 50 hp | 2 | 0 | 0 | 0 | 0 | 2 | 1 | 1 | 12400 | 12400 | 12 | Maspeth 1 |
| LC-1105 | Main processor board, A-1100 | 3 | 0 | 0 | 0 | 0 | 3 | 2 | 1 | 4850 | 4850 | 8 | Maspeth 1, at shop 1 |
| LC-1108 | I/O board, A-1100 | 4 | 1 | 1 | 1 | 1 | 8 | 5 | 3 | 1980 | 5940 | 8 | Albany 1, at shop 4 |
| LC-1112 | Power supply, A-1100 | 2 | 1 | 1 | 1 | 1 | 6 | 0 | 6 | 1150 | 6900 | 4 |   |
| LC-1203 | Logic board, B-40 | 3 | 0 | 0 | 0 | 0 | 3 | 1 | 2 | 5600 | 11200 | 10 | Maspeth 1 |
| LC-1207 | Car interface board, B-40 | 4 | 0 | 0 | 0 | 1 | 5 | 1 | 4 | 1720 | 6880 | 10 | Hauppauge 1 |
| LC-1211 | Safety monitor module, B-40 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 2 | 2950 | 5900 | 10 |   |
| LC-2040 | AC drive, VVVF, 40 hp | 2 | 0 | 0 | 0 | 0 | 2 | 1 | 1 | 9800 | 9800 | 9 | at shop 1 |
| LC-2075 | Regenerative drive, gearless | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 17500 | 17500 | 14 |   |
| LC-2110 | Soft starter, hydraulic pump | 2 | 0 | 0 | 0 | 0 | 2 | 1 | 1 | 1650 | 1650 | 5 | Hauppauge 1 |
| LC-3004 | Hoist motor, AC, geared machine | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21500 | 0 | 17 |   |
| LC-3009 | Gearless hoist machine, complete | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 46000 | 0 | 24 |   |
| LC-3020 | Brake assembly with coil | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 2 | 2250 | 4500 | 7 |   |
| LC-3033 | Encoder, hoist machine | 3 | 1 | 0 | 1 | 1 | 6 | 0 | 6 | 1260 | 7560 | 4 |   |
| LC-3041 | Overspeed governor | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 3900 | 0 | 9 | Maspeth 1 |
| LC-4002 | Submersible pump and motor | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 8900 | 8900 | 10 |   |
| LC-4006 | Control valve, hydraulic | 2 | 0 | 0 | 0 | 0 | 2 | 1 | 1 | 4350 | 4350 | 8 | at shop 1 |
| LC-4011 | Jack packing kit | 0 | 1 | 1 | 1 | 1 | 4 | 0 | 4 | 610 | 2440 | 3 |   |
| LC-5101 | Door operator motor, type HD | 3 | 0 | 0 | 0 | 1 | 4 | 2 | 2 | 3250 | 6500 | 8 | Newburgh 1, at shop 1 |
| LC-5104 | Door operator control board, type HD | 3 | 0 | 1 | 1 | 1 | 6 | 1 | 5 | 1840 | 9200 | 7 | at shop 1 |
| LC-5202 | Door operator drive unit, type LX | 3 | 0 | 0 | 0 | 0 | 3 | 2 | 1 | 2780 | 2780 | 9 | Maspeth 2 |
| LC-5310 | Light curtain, door edge | 4 | 1 | 1 | 1 | 1 | 8 | 2 | 6 | 1120 | 6720 | 4 | Maspeth 1, Albany 1 |
| LC-5318 | Door interlock, hoistway | 4 | 1 | 1 | 1 | 1 | 8 | 5 | 3 | 430 | 1290 | 3 | Maspeth 3, Mount Vernon 2 |
| LC-6005 | Position reader head | 3 | 1 | 1 | 1 | 1 | 7 | 0 | 7 | 1490 | 10430 | 6 |   |
| LC-7001 | Position indicator, car | 2 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 890 | 0 | 5 | Maspeth 2 |
| LC-7004 | Hall lantern fixture | 3 | 0 | 2 | 0 | 0 | 5 | 5 | 0 | 640 | 0 | 5 | Maspeth 3, Hauppauge 2 |
| LC-7012 | Car operating panel, complete | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 5400 | 0 | 10 | Maspeth 1 |
| LC-7020 | Lobby display panel | 2 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 7200 | 0 | 12 | Maspeth 2 |
| LC-7031 | Cab exhaust fan | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 310 | 0 | 2 |   |
| LC-7036 | Voice annunciator | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 950 | 0 | 6 | Newburgh 1 |
|   | Total | 70 | 7 | 9 | 9 | 10 | 105 | 39 | 66 |   | 184920 |   |   |
| LC-1010 must be ordered by 5:00 p.m. Central time on 30 June 2026. It ships within three weeks; no later order is possible. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LC-7001 to LC-7036 do not take a car out of service, so the plan buys none. The owned units stay where they are. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The plan may place an owned unit at another location; Rider C 4.3 allows the move without charge. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Regions**

| Expected performance in each Region |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Equations 11 to 13 of the written formulation. Plan shown: the one chosen on Summary. |   |   |   |   |   |   |   |   |   |
| Plan shown: 1. Recommended: \$185,000 appropriation |   |   |   |   |   |   |   |   |   |
| Expected Parts Availability (equation 11) |   |   |   |   |   |   |   |   |   |
| Region | Cars, yr 1 | Cars, yr 2 | Cars, yr 3 | Contract year 1 | Contract year 2 | Contract year 3 | Lowest year | Commitment | Met? |
| Maspeth | 37.9534 | 36.2022 | 36 | 0.9941 | 0.9939 | 0.993 | 0.993 | 0.993 | Yes |
| Mount Vernon | 22.4466 | 19.888 | 18 | 0.9936 | 0.9935 | 0.9935 | 0.9935 | 0.993 | Yes |
| Hauppauge | 12 | 12 | 12 | 0.9945 | 0.9945 | 0.9945 | 0.9945 | 0.993 | Yes |
| Newburgh | 9.8767 | 8.5273 | 8 | 0.9933 | 0.9934 | 0.9935 | 0.9933 | 0.993 | Yes |
| Albany | 12 | 11.6038 | 11 | 0.9932 | 0.9932 | 0.9932 | 0.9932 | 0.993 | Yes |
| Expected Loss-of-Service Hours (equation 13) |   |   |   |   |   |   |   |   |   |
| Region | Contract year 1 | Contract year 2 | Contract year 3 | Average per year | Buildings | Average per building per year |   |   |   |
| Maspeth | 491.224 | 545 | 842.684 | 626.303 | 21 | 29.8239 |   |   |   |
| Mount Vernon | 557.29 | 454.352 | 353.453 | 455.032 | 16 | 28.4395 |   |   |   |
| Hauppauge | 291.72 | 287.273 | 285.202 | 288.065 | 10 | 28.8065 |   |   |   |
| Newburgh | 353.912 | 272.842 | 238.758 | 288.504 | 8 | 36.063 |   |   |   |
| Albany | 259.092 | 241.334 | 206.476 | 235.634 | 9 | 26.1816 |   |   |   |
| All Regions | 1953.24 | 1800.8 | 1926.57 | 1893.54 | 64 | 29.5865 |   |   |   |
| Expected values describe the long-run average with the full pool in place. Measured results vary from year to year; see the Simulation sheet. |   |   |   |   |   |   |   |   |   |

**Sheet: Buildings**

| Expected Loss-of-Service Hours in each Building |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sum of the car results. Plan shown: the one chosen on Summary. |   |   |   |   |   |   |   |
| Plan shown: 1. Recommended: \$185,000 appropriation |   |   |   |   |   |   |   |
| Bldg | Building | Region | Contract year 1 | Contract year 2 | Contract year 3 | Average per year | How residents depend on the cars |
| B01 | Linden Court I | Maspeth | 46.1603 | 75.5783 | 230.987 | 117.575 | Two cars, each the only one for its floors; ML-84, Phase 3 |
| B02 | Lexington Gardens | Maspeth | 0.6533 | 0.6103 | 0.5901 | 0.6179 | Two cars serve the same floors |
| B03 | Alma Whitfield Residence | Maspeth | 49.2794 | 48.064 | 47.4608 | 48.2681 | One passenger car |
| B04 | Corona Plaza Senior | Maspeth | 0.7919 | 0.766 | 0.7533 | 0.7704 | Two cars serve the same floors |
| B05 | Pitkin House | Maspeth | 46.1603 | 75.5783 | 230.987 | 117.575 | Two cars, each the only one for its floors; ML-84, Phase 3 |
| B06 | Ocean Parkway Towers | Maspeth | 134.179 | 131.749 | 130.542 | 132.157 | Two cars, each the only one for its floors |
| B07 | Harbor View Senior | Maspeth | 1.2567 | 1.2248 | 1.2091 | 1.2302 | Two cars serve the same floors |
| B08 | Delancey Residence | Maspeth | 1.354 | 1.3203 | 1.3037 | 1.326 | Two cars serve the same floors |
| B09 | Jamaica Terrace | Maspeth | 1.5232 | 1.4865 | 1.4684 | 1.4927 | Two cars serve the same floors |
| B10 | Stuyvesant Heights | Maspeth | 1.4565 | 7.6404 | 0 | 3.0323 | Two cars serve the same floors; ML-84, being replaced |
| B11 | Rivington Court | Maspeth | 49.2794 | 48.064 | 47.4608 | 48.2681 | One passenger car |
| B12 | Flatlands Senior | Maspeth | 50.8793 | 48.5375 | 47.4154 | 48.9441 | One passenger car; service car not counted |
| B13 | Woodside Commons | Maspeth | 1.1221 | 1.0584 | 1.0283 | 1.0696 | Two cars serve the same floors |
| B14 | Amsterdam House Annex | Maspeth | 1.5332 | 1.4963 | 1.4781 | 1.5025 | Two cars serve the same floors |
| B15 | Sutter Avenue Senior | Maspeth | 0.8281 | 0.777 | 0.753 | 0.786 | Two cars serve the same floors |
| B16 | Astoria Landing | Maspeth | 49.2794 | 48.064 | 47.4608 | 48.2681 | One passenger car |
| B17 | Chelsea Senior Homes | Maspeth | 1.4114 | 1.3767 | 1.3596 | 1.3826 | Two cars serve the same floors |
| B18 | Bushwick Elder Homes | Maspeth | 50.8793 | 48.5375 | 47.4154 | 48.9441 | One passenger car |
| B19 | Kingsbridge Parkside | Maspeth | 1.1859 | 1.1505 | 1.1331 | 1.1565 | Two cars serve the same floors |
| B20 | Rockaway Shore | Maspeth | 1.0093 | 0.9499 | 0.9219 | 0.9604 | Two cars serve the same floors |
| B21 | Webster Manor | Mount Vernon | 87.4135 | 80.4093 | 0 | 55.9409 | Two cars, each the only one for its floors; ML-84, being replaced |
| B22 | Tremont Senior | Mount Vernon | 43.7067 | 17.4126 | 0 | 20.3731 | One passenger car; service car not counted; ML-84, being replaced |
| B23 | Gramatan House | Mount Vernon | 29.0979 | 0 | 0 | 9.6993 | One passenger car; ML-84, being replaced |
| B24 | Grand Concourse Residence | Mount Vernon | 0.8017 | 0.7714 | 0.7572 | 0.7768 | Two cars serve the same floors |
| B25 | Pelham Parkway Homes | Mount Vernon | 1.7248 | 1.7128 | 1.7065 | 1.7147 | Two cars serve the same floors |
| B26 | Yonkers Riverview | Mount Vernon | 1.6802 | 1.6696 | 1.6641 | 1.6713 | Two cars serve the same floors |
| B27 | Fordham Elder Homes | Mount Vernon | 51.6669 | 51.3156 | 51.1311 | 51.3712 | One passenger car |
| B28 | New Rochelle Senior | Mount Vernon | 69.0028 | 67.525 | 66.8216 | 67.7831 | One passenger car |
| B29 | Soundview Senior | Mount Vernon | 1.2091 | 1.1681 | 1.1488 | 1.1753 | Two cars serve the same floors |
| B30 | Crotona Terrace | Mount Vernon | 34.1272 | 0 | 0 | 11.3757 | One passenger car; ML-84, being replaced |
| B31 | White Plains Commons | Mount Vernon | 56.3748 | 54.897 | 54.1936 | 55.1551 | One passenger car |
| B32 | Morrisania House | Mount Vernon | 51.6669 | 51.3156 | 51.1311 | 51.3712 | One passenger car |
| B33 | Peekskill Elder Homes | Mount Vernon | 31.4932 | 30.3426 | 29.8099 | 30.5486 | One passenger car |
| B34 | Ossining Landing | Mount Vernon | 31.4932 | 30.3426 | 29.8099 | 30.5486 | One passenger car |
| B35 | Throgs Neck Senior | Mount Vernon | 1.5369 | 1.5259 | 1.5202 | 1.5277 | Two cars serve the same floors |
| B36 | Islip Commons | Hauppauge | 30.6878 | 30.1168 | 29.8537 | 30.2194 | One passenger car |
| B37 | Patchogue Senior | Hauppauge | 30.6878 | 30.1168 | 29.8537 | 30.2194 | One passenger car |
| B38 | Riverhead Elder Homes | Hauppauge | 30.6878 | 30.1168 | 29.8537 | 30.2194 | One passenger car |
| B39 | Huntington Station House | Hauppauge | 30.6878 | 30.1168 | 29.8537 | 30.2194 | One passenger car |
| B40 | Brentwood Senior | Hauppauge | 30.6878 | 30.1168 | 29.8537 | 30.2194 | One passenger car |
| B41 | Bay Shore Landing | Hauppauge | 30.6878 | 30.1168 | 29.8537 | 30.2194 | One passenger car |
| B42 | Freeport Residence | Hauppauge | 30.6878 | 30.1168 | 29.8537 | 30.2194 | One passenger car |
| B43 | Glen Cove Senior | Hauppauge | 73.6497 | 73.2262 | 73.0094 | 73.2951 | One passenger car |
| B44 | Hempstead Terrace | Hauppauge | 1.5962 | 1.5834 | 1.5769 | 1.5855 | Two cars serve the same floors |
| B45 | Long Beach Homes | Hauppauge | 1.6592 | 1.6461 | 1.6395 | 1.6483 | Two cars serve the same floors |
| B46 | Liberty Street House | Newburgh | 51.2845 | 0 | 0 | 17.0948 | One passenger car; ML-84, being replaced |
| B47 | Poughkeepsie Senior | Newburgh | 58.4964 | 32.373 | 0 | 30.2898 | One passenger car; ML-84, being replaced |
| B48 | Beacon Elder Homes | Newburgh | 39.4618 | 38.863 | 38.5902 | 38.9717 | One passenger car |
| B49 | Middletown Commons | Newburgh | 39.4618 | 38.863 | 38.5902 | 38.9717 | One passenger car |
| B50 | Kingston Landing | Newburgh | 39.4618 | 38.863 | 38.5902 | 38.9717 | One passenger car |
| B51 | Port Jervis House | Newburgh | 61.8607 | 60.9341 | 60.4908 | 61.0952 | One passenger car |
| B52 | Hyde Park Senior | Newburgh | 2.0241 | 2.012 | 2.0058 | 2.014 | Two cars serve the same floors |
| B53 | Monticello Residence | Newburgh | 61.8607 | 60.9341 | 60.4908 | 61.0952 | One passenger car; service car not counted |
| B54 | Clinton Avenue House | Albany | 51.3405 | 34.3949 | 0 | 28.5785 | One passenger car; ML-84, being replaced |
| B55 | Troy Riverside | Albany | 1.4017 | 1.3922 | 1.3871 | 1.3937 | Two cars serve the same floors |
| B56 | Cohoes Senior | Albany | 31.7174 | 31.6915 | 31.6705 | 31.6932 | One passenger car |

… (9 more rows in the original file)

**Sheet: Funds**

| What more or less money does |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Every row is a separate solution of the model (program results, fixed values). |   |   |   |   |   |   |   |   |   |
| Sum available, \$ | Spent, \$ | Units bought | Loss-of-Service Hours per year | Commitment of 99.3% met? | Lowest availability, Maspeth | Lowest availability, Mount Vernon | Lowest availability, Hauppauge | Lowest availability, Newburgh | Lowest availability, Albany |
| 85000 | 84740 | 35 | 4805.89 | No | 0.9791 | 0.984 | 0.9875 | 0.9849 | 0.9812 |
| 95000 | 94970 | 37 | 4280.69 | No | 0.9813 | 0.9868 | 0.9891 | 0.9868 | 0.9832 |
| 105000 | 104890 | 37 | 3810.11 | No | 0.9837 | 0.9874 | 0.9892 | 0.9872 | 0.9835 |
| 115000 | 114860 | 43 | 3415.78 | No | 0.9842 | 0.9885 | 0.9908 | 0.9887 | 0.9846 |
| 125000 | 124650 | 48 | 3113.56 | No | 0.9843 | 0.9888 | 0.9919 | 0.9903 | 0.9849 |
| 135000 | 134910 | 55 | 2867.39 | No | 0.9856 | 0.9893 | 0.993 | 0.9907 | 0.9863 |
| 145000 | 144900 | 54 | 2620.25 | No | 0.9854 | 0.9897 | 0.993 | 0.9918 | 0.9864 |
| 155000 | 154980 | 51 | 2423.9 | No | 0.9907 | 0.991 | 0.9919 | 0.9914 | 0.9883 |
| 165000 | 164810 | 57 | 2191.44 | No | 0.9919 | 0.9917 | 0.993 | 0.9919 | 0.9897 |
| 175000 | 174870 | 55 | 2363.93 | Yes | 0.9933 | 0.993 | 0.9931 | 0.9931 | 0.993 |
| 185000 | 184920 | 66 | 1893.54 | Yes | 0.993 | 0.9935 | 0.9945 | 0.9933 | 0.9932 |
| 195000 | 195000 | 68 | 1714.85 | Yes | 0.9936 | 0.9932 | 0.9944 | 0.9936 | 0.9932 |
| 205000 | 204860 | 62 | 1556.23 | Yes | 0.9952 | 0.9948 | 0.9954 | 0.994 | 0.9931 |
| 215000 | 214850 | 68 | 1391.43 | Yes | 0.9953 | 0.9955 | 0.9954 | 0.9949 | 0.9933 |
| 225000 | 224750 | 73 | 1261.41 | Yes | 0.9956 | 0.9956 | 0.9961 | 0.9954 | 0.9934 |
| 235000 | 234940 | 74 | 1133.01 | Yes | 0.9961 | 0.9961 | 0.9965 | 0.9956 | 0.994 |
| 245000 | 244950 | 77 | 1024.85 | Yes | 0.9963 | 0.9963 | 0.9971 | 0.9962 | 0.9942 |
| 255000 | 255000 | 79 | 921.252 | Yes | 0.9964 | 0.9964 | 0.9975 | 0.9964 | 0.9943 |
| 265000 | 264970 | 83 | 822.312 | Yes | 0.9964 | 0.9968 | 0.9975 | 0.9964 | 0.9953 |
| 275000 | 274670 | 87 | 732.407 | Yes | 0.9964 | 0.9972 | 0.9975 | 0.9971 | 0.9953 |
| 285000 | 284830 | 92 | 665.799 | Yes | 0.9966 | 0.9973 | 0.9979 | 0.9973 | 0.9954 |
| 295000 | 294920 | 92 | 602.459 | Yes | 0.9968 | 0.9976 | 0.9979 | 0.9971 | 0.9954 |
| Least spending that meets the commitment in every Region: \$174,780, with 2,398 Loss-of-Service Hours per year. Below that sum the program drops the commitment and minimises Loss-of-Service Hours alone. |   |   |   |   |   |   |   |   |   |
| Meeting the commitment takes money away from paragraph 1 when funds are tight. That is why the hours at \$175,000 (commitment met) are higher than at \$165,000 (not met). |   |   |   |   |   |   |   |   |   |
| Pool quantities under the three sums, where they differ (Maspeth / Mount Vernon / Hauppauge / Newburgh / Albany) |   |   |   |   |   |   |   |   |   |
| Part no. | Description |   | \$135,000 |   | \$185,000 |   | \$235,000 |   |   |
| LC-1010 | CPU board, ML-84 controller |   | 6 / 0 / 0 / 0 / 0 | buy 5 | 6 / 0 / 0 / 0 / 0 | buy 5 | 7 / 0 / 0 / 0 / 0 | buy 6 |   |
| LC-1022 | DC drive, SCR, 50 hp |   | 1 / 0 / 0 / 0 / 0 | buy 0 | 2 / 0 / 0 / 0 / 0 | buy 1 | 2 / 0 / 0 / 0 / 0 | buy 1 |   |
| LC-1203 | Logic board, B-40 |   | 2 / 0 / 0 / 0 / 0 | buy 1 | 3 / 0 / 0 / 0 / 0 | buy 2 | 3 / 0 / 0 / 0 / 0 | buy 2 |   |
| LC-1207 | Car interface board, B-40 |   | 3 / 0 / 0 / 0 / 0 | buy 2 | 4 / 0 / 0 / 0 / 1 | buy 4 | 4 / 0 / 0 / 0 / 0 | buy 3 |   |
| LC-2040 | AC drive, VVVF, 40 hp |   | 2 / 0 / 0 / 0 / 0 | buy 1 | 2 / 0 / 0 / 0 / 0 | buy 1 | 3 / 0 / 0 / 0 / 0 | buy 2 |   |
| LC-2075 | Regenerative drive, gearless |   | 0 / 0 / 0 / 0 / 0 | buy 0 | 1 / 0 / 0 / 0 / 0 | buy 1 | 1 / 0 / 0 / 0 / 0 | buy 1 |   |
| LC-2110 | Soft starter, hydraulic pump |   | 2 / 0 / 0 / 0 / 0 | buy 1 | 2 / 0 / 0 / 0 / 0 | buy 1 | 1 / 0 / 1 / 1 / 1 | buy 3 |   |
| LC-3004 | Hoist motor, AC, geared machine |   | 0 / 0 / 0 / 0 / 0 | buy 0 | 0 / 0 / 0 / 0 / 0 | buy 0 | 1 / 0 / 0 / 0 / 0 | buy 1 |   |
| LC-3020 | Brake assembly with coil |   | 2 / 0 / 0 / 0 / 0 | buy 2 | 2 / 0 / 0 / 0 / 0 | buy 2 | 3 / 0 / 0 / 0 / 0 | buy 3 |   |
| LC-3033 | Encoder, hoist machine |   | 3 / 0 / 0 / 0 / 0 | buy 3 | 3 / 1 / 0 / 1 / 1 | buy 6 | 3 / 1 / 0 / 0 / 0 | buy 4 |   |
| LC-5101 | Door operator motor, type HD |   | 3 / 0 / 0 / 0 / 0 | buy 1 | 3 / 0 / 0 / 0 / 1 | buy 2 | 3 / 0 / 1 / 1 / 1 | buy 4 |   |
| LC-5104 | Door operator control board, type HD |   | 3 / 0 / 1 / 1 / 1 | buy 5 | 3 / 0 / 1 / 1 / 1 | buy 5 | 3 / 1 / 1 / 1 / 1 | buy 6 |   |
| LC-5318 | Door interlock, hoistway |   | 5 / 1 / 1 / 1 / 1 | buy 4 | 4 / 1 / 1 / 1 / 1 | buy 3 | 5 / 1 / 1 / 1 / 1 | buy 4 |   |
| LC-6005 | Position reader head |   | 4 / 0 / 0 / 0 / 0 | buy 4 | 3 / 1 / 1 / 1 / 1 | buy 7 | 4 / 1 / 1 / 1 / 1 | buy 8 |   |

(1 chart on this sheet)

**Sheet: Paragraph 4**

| Test of Resolution paragraph 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantities needed for 95% of requests to be filled at once at every location whose cars use the part, and the rate reached by the plan shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Right-hand block: 1. Recommended: \$185,000 appropriation. A blank means that no car in that Region uses the part. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Quantity that meets paragraph 4 |   |   |   |   |   |   |   | Filled at once by the plan shown (lowest year) |   |   |   |   |
| Part no. | Description | Stops the car | Masp. | Mt V. | Haup. | Newb. | Albany | Owned | To buy | Cost, \$ | Masp. | Mt V. | Haup. | Newb. | Albany |
| LC-1010 | CPU board, ML-84 controller | Yes | 7 | 1 | 0 | 1 | 1 | 1 | 9 | 64350 | 0.9005 | 0 |   | 0 | 0 |
| LC-1014 | Power supply module, ML-84 controller | Yes | 2 | 1 | 0 | 1 | 1 | 1 | 4 | 5920 | 0.9769 | 0 |   | 0 | 0 |
| LC-1022 | DC drive, SCR, 50 hp | Yes | 3 | 1 | 0 | 1 | 1 | 1 | 5 | 62000 | 0.9218 | 0 |   | 0 | 0 |
| LC-1105 | Main processor board, A-1100 | Yes | 3 | 1 | 1 | 1 | 1 | 2 | 5 | 24250 | 0.9627 | 0 | 0 | 0 | 0 |
| LC-1108 | I/O board, A-1100 | Yes | 4 | 1 | 1 | 1 | 1 | 5 | 3 | 5940 | 0.9644 | 0.99 | 0.9914 | 0.9899 | 0.9913 |
| LC-1112 | Power supply, A-1100 | Yes | 3 | 1 | 1 | 1 | 1 | 0 | 7 | 8050 | 0.9207 | 0.9925 | 0.9939 | 0.9932 | 0.9942 |
| LC-1203 | Logic board, B-40 | Yes | 4 | 1 | 1 | 1 | 1 | 1 | 7 | 39200 | 0.9224 | 0 | 0 | 0 | 0 |
| LC-1207 | Car interface board, B-40 | Yes | 4 | 1 | 1 | 1 | 1 | 1 | 7 | 12040 | 0.9745 | 0 | 0 | 0 | 0.9925 |
| LC-1211 | Safety monitor module, B-40 | Yes | 3 | 1 | 1 | 1 | 1 | 0 | 7 | 20650 | 0.9364 | 0 | 0 | 0 | 0 |
| LC-2040 | AC drive, VVVF, 40 hp | Yes | 3 | 1 | 1 | 1 | 1 | 1 | 6 | 58800 | 0.8121 | 0 | 0 | 0 | 0 |
| LC-2075 | Regenerative drive, gearless | Yes | 2 | 1 | 0 | 0 | 1 | 0 | 4 | 70000 | 0.7091 | 0 |   |   | 0 |
| LC-2110 | Soft starter, hydraulic pump | Yes | 2 | 1 | 1 | 1 | 1 | 1 | 5 | 8250 | 0.9899 | 0 | 0 | 0 | 0 |
| LC-3004 | Hoist motor, AC, geared machine | Yes | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 43000 | 0 |   |   |   |   |
| LC-3009 | Gearless hoist machine, complete | Yes | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 46000 | 0 |   |   |   |   |
| LC-3020 | Brake assembly with coil | Yes | 3 | 1 | 1 | 1 | 1 | 0 | 7 | 15750 | 0.9233 | 0 | 0 | 0 | 0 |
| LC-3033 | Encoder, hoist machine | Yes | 3 | 1 | 1 | 1 | 1 | 0 | 7 | 8820 | 0.9747 | 0.9931 | 0 | 0.9959 | 0.9945 |
| LC-3041 | Overspeed governor | Yes | 2 | 1 | 1 | 1 | 1 | 1 | 5 | 19500 | 0.8227 | 0 | 0 | 0 | 0 |
| LC-4002 | Submersible pump and motor | Yes | 2 | 1 | 1 | 1 | 1 | 0 | 6 | 53400 | 0.8599 | 0 | 0 | 0 | 0 |
| LC-4006 | Control valve, hydraulic | Yes | 2 | 1 | 1 | 1 | 1 | 1 | 5 | 21750 | 0.9852 | 0 | 0 | 0 | 0 |
| LC-4011 | Jack packing kit | Yes | 2 | 1 | 1 | 1 | 1 | 0 | 6 | 3660 | 0 | 0.9923 | 0.9731 | 0.9881 | 0.988 |
| LC-5101 | Door operator motor, type HD | Yes | 4 | 1 | 1 | 1 | 1 | 2 | 6 | 19500 | 0.9489 | 0 | 0 | 0 | 0.9941 |
| LC-5104 | Door operator control board, type HD | Yes | 4 | 1 | 1 | 1 | 1 | 1 | 7 | 12880 | 0.9486 | 0 | 0.9947 | 0.9921 | 0.9938 |
| LC-5202 | Door operator drive unit, type LX | Yes | 4 | 1 | 1 | 1 | 1 | 2 | 6 | 16680 | 0.948 | 0 | 0 | 0 | 0 |
| LC-5310 | Light curtain, door edge | Yes | 4 | 1 | 1 | 1 | 1 | 2 | 6 | 6720 | 0.9641 | 0.9871 | 0.9914 | 0.9901 | 0.9877 |
| LC-5318 | Door interlock, hoistway | Yes | 4 | 1 | 1 | 1 | 1 | 5 | 3 | 1290 | 0.9566 | 0.982 | 0.9879 | 0.9861 | 0.9827 |
| LC-6005 | Position reader head | Yes | 4 | 1 | 1 | 1 | 1 | 0 | 8 | 11920 | 0.9121 | 0.9877 | 0.9925 | 0.9922 | 0.9904 |
| LC-7001 | Position indicator, car | No | 4 | 1 | 1 | 1 | 1 | 2 | 6 | 5340 | 0.6427 | 0 | 0 | 0 | 0 |
| LC-7004 | Hall lantern fixture | No | 5 | 1 | 1 | 1 | 1 | 5 | 4 | 2560 | 0.7331 | 0 | 0.9996 | 0 | 0 |
| LC-7012 | Car operating panel, complete | No | 3 | 1 | 1 | 1 | 1 | 1 | 6 | 32400 | 0.4632 | 0 | 0 | 0 | 0 |
| LC-7020 | Lobby display panel | No | 3 | 1 | 1 | 1 | 1 | 2 | 5 | 36000 | 0.9096 | 0 | 0 | 0 | 0 |
| LC-7031 | Cab exhaust fan | No | 3 | 1 | 1 | 1 | 1 | 0 | 7 | 2170 | 0 | 0 | 0 | 0 | 0 |
| LC-7036 | Voice annunciator | No | 3 | 1 | 1 | 1 | 1 | 1 | 6 | 5700 | 0 | 0 | 0 | 0.9181 | 0 |
|   | Total |   |   |   |   |   |   | 39 | 178 | 744490 |   |   |   |   |   |
|   | of which parts that do not stop a car |   |   |   |   |   |   |   |   | 84170 |   |   |   |   |   |
| LC-3004 (hoist motor) and LC-3009 (gearless machine) are tested at Maspeth only: the Depot cannot place them elsewhere because of their weight (OM-26-07, item 4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LC-7012 (car operating panel) is cut to order for each car, so a stocked panel fits only the car it was made for. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Sensitivity**

| How far the results depend on the estimates |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Program results, fixed values. "Plan kept" applies the changed assumption to the recommended quantities. "Re-solved" lets the model choose again. |   |   |   |   |   |   |   |   |   |   |
| Change in assumption | Plan kept: hours per year | Maspeth | Mount Vernon | Hauppauge | Newburgh | Albany | Commitment met? | Re-solved: hours per year | Commitment can be met? | Change in units bought when re-solved |
| Base case | 1893.54 | 0.993 | 0.9935 | 0.9945 | 0.9933 | 0.9932 | Yes | 1893.54 | Yes | None |
| Phase 3 cars leave on their target dates | 1785.25 | 0.9935 | 0.9935 | 0.9945 | 0.9933 | 0.9932 | Yes | 1785.25 | Yes | None |
| All failure rates 20% higher | 2847.4 | 0.9883 | 0.9908 | 0.9924 | 0.9911 | 0.9908 | No | 2625.45 | No, not with \$185,000 | LC-1010 +1, LC-1207 -1, LC-3033 -3, LC-4011 -1, LC-5101 -1, LC-5104 +1, LC-5318 +1 |
| All failure rates 20% lower | 1235.66 | 0.996 | 0.9954 | 0.9961 | 0.9952 | 0.9951 | Yes | 1199.45 | Yes | LC-1108 -1, LC-1203 -1, LC-1207 -2, LC-3004 +1, LC-3033 -3, LC-4011 -1, LC-5101 -1, LC-5104 -1, LC-5310 -1 |
| Failure rates from our record alone | 2065.09 | 0.9924 | 0.9927 | 0.9938 | 0.9928 | 0.9924 | No | 2046.55 | Yes | LC-1108 -1, LC-1112 -1, LC-1207 -1, LC-3004 +1, LC-3033 -2, LC-4006 -1, LC-4011 -3, LC-5101 -1, LC-5104 -1, LC-6005 -2 |
| Failure rates from the makers' figures alone | 2120.59 | 0.9924 | 0.9926 | 0.9939 | 0.9923 | 0.9927 | No | 1923.1 | Yes | LC-1108 -3, LC-1112 -1, LC-1203 -1, LC-1207 -1, LC-3004 +1, LC-3020 +1, LC-3033 -3, LC-5104 -1, LC-5310 -1, LC-5318 +1, LC-6005 -2 |
| LC-1108 at its rate of the last 12 months | 1965.98 | 0.9925 | 0.9934 | 0.9944 | 0.9933 | 0.9931 | No | 1941.29 | Yes | LC-1108 +1, LC-3033 -1, LC-4011 -2, LC-5318 +1 |
| Repair and purchase times 20% longer | 2449.56 | 0.9902 | 0.9914 | 0.993 | 0.9919 | 0.9914 | No | 2347.66 | No, not with \$185,000 | LC-1207 -1, LC-3020 +1, LC-3033 -3, LC-4011 -1, LC-5104 +1, LC-5318 +1, LC-6005 +1 |
| Repair and purchase times 20% shorter | 1487.42 | 0.9951 | 0.9949 | 0.9955 | 0.9944 | 0.9945 | Yes | 1392.48 | Yes | LC-1010 +1, LC-1108 -1, LC-1203 -1, LC-1207 -2, LC-2110 +2, LC-3033 -1, LC-5104 +1 |
| Half of LC-1010 boards condemned (estimate: one-third) | 2876.12 | 0.9863 | 0.9925 | 0.9945 | 0.993 | 0.9927 | No | 2106.35 | No, not with \$185,000 | LC-1010 +2, LC-1203 -1, LC-1207 -2, LC-3033 -3, LC-5101 -1, LC-5104 +1 |
| One-sixth of LC-1010 boards condemned | 1707.29 | 0.9941 | 0.9935 | 0.9945 | 0.9933 | 0.9932 | Yes | 1598.96 | Yes | LC-1010 -2, LC-1108 -1, LC-1207 -1, LC-3004 +1, LC-3033 -2, LC-5101 -1, LC-5104 +1, LC-5318 +1 |
| Other-cause down hours doubled | 1912.89 | 0.993 | 0.9935 | 0.9945 | 0.9933 | 0.9932 | Yes | 1912.89 | Yes | None |
| How many ML-84 CPU boards (LC-1010) to buy within \$185,000 |   |   |   |   |   |   |   |   |   |   |
| Boards bought (the rest of the money re-optimised) | Hours per year, base case | Lowest availability | Commitment met? | Hours, Phase 3 on target dates | Hours, half condemned |   |   |   |   |   |
| 2 | 4475.71 | 0.9777 | No | 3338.92 | 9358.57 |   |   |   |   |   |
| 3 | 2831.4 | 0.9869 | No | 2265.6 | 6050.33 |   |   |   |   |   |
| 4 | 2378.33 | 0.993 | Yes | 2104.25 | 4258.84 |   |   |   |   |   |
| 5 | 1893.54 | 0.993 | Yes | 1785.25 | 2876.12 |   |   |   |   |   |
| 6 | 1918.6 | 0.9931 | Yes | 1872.37 | 2382.26 |   |   |   |   |   |
| 7 | 1906.99 | 0.9903 | No | 1881.8 | 2106.35 |   |   |   |   |   |
| 8 | 2029.56 | 0.9897 | No | 2006.72 | 2220.05 |   |   |   |   |   |

**Sheet: Simulation**

| Check by simulation, and the start-up period |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Program rider\_c\_simulation.py: 8,000 runs of the three-year term for each case, on the real van timetable. Fixed values. |   |   |   |   |   |   |   |   |   |
| Loss-of-Service Hours | Formulas, per year | Simulation, per year | 95% sampling margin, +/- | Contract year 1 | Contract year 2 | Contract year 3 | One term in ten is below | One term in ten is above | Outages over a week, per year |
| Owned units only: full pool in place | 35671 | 30344.3 | 128.831 | 28882.6 | 31238.5 | 30911.7 | 23169.8 | 38310.2 | 27.5863 |
| Appropriation reduced by \$50,000: full pool in place | 2867.39 | 2856.06 | 30.7596 | 3206.75 | 2776.71 | 2584.73 | 1474.15 | 4324.82 | 2.1038 |
| Recommended plan, \$185,000: full pool in place | 1893.54 | 1880.86 | 26.606 | 1939.36 | 1837.98 | 1865.23 | 888.425 | 2962.64 | 1.4919 |
| Appropriation raised by \$50,000: full pool in place | 1133.01 | 1143.58 | 15.8495 | 1270.57 | 1112.96 | 1047.2 | 589.818 | 1773.74 | 0.9429 |
| Owned units only: with start-up | 35671 | 29778.1 | 128.728 | 27278.5 | 31178.7 | 30877.2 | 22613.1 | 37729.2 | 26.8015 |
| Appropriation reduced by \$50,000: with start-up | 2867.39 | 2923.36 | 30.1116 | 3456.87 | 2731.65 | 2581.57 | 1578.94 | 4433.74 | 2.3759 |
| Recommended plan, \$185,000: with start-up | 1893.54 | 2081.18 | 26.3031 | 2565.35 | 1810.24 | 1867.96 | 1050.58 | 3235.87 | 1.9291 |
| Appropriation raised by \$50,000: with start-up | 1133.01 | 1371.53 | 16.0183 | 2007.69 | 1080.5 | 1026.41 | 738.501 | 2070.01 | 1.4185 |
| Recommended plan: Parts Availability |   |   |   |   |   |   |   |   |   |
| Region | Formulas, yr 1 | Simulation, full pool, yr 1 | yr 2 | yr 3 | With start-up, yr 1 | yr 2 | yr 3 | Chance a measured year reaches 99.3%, full pool | Same, first year with start-up |
| Maspeth | 0.9941 | 0.9941 | 0.994 | 0.9932 | 0.992 | 0.9939 | 0.9932 | 0.6705 | 0.5308 |
| Mount Vernon | 0.9936 | 0.9938 | 0.9935 | 0.9935 | 0.9922 | 0.9934 | 0.9935 | 0.7135 | 0.5754 |
| Hauppauge | 0.9945 | 0.9945 | 0.9946 | 0.9946 | 0.9926 | 0.9945 | 0.9945 | 0.7886 | 0.6179 |
| Newburgh | 0.9933 | 0.9934 | 0.9933 | 0.9935 | 0.9916 | 0.9935 | 0.9933 | 0.757 | 0.578 |
| Albany | 0.9932 | 0.9933 | 0.9931 | 0.9932 | 0.992 | 0.9931 | 0.9931 | 0.7288 | 0.6142 |
| Full pool in place: the planning basis. All bought units have arrived before 1 July 2026. |   |   |   |   |   |   |   |   |   |
| With start-up: orders are placed on 10 June 2026 and each bought unit arrives after its purchase lead time (LC-1010 after three weeks). |   |   |   |   |   |   |   |   |   |
| Owned units at a repair shop return during the first weeks. No car is waiting for a part on 1 July 2026. |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| General input values |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue cells on cream are inputs and can be changed. Black cells are formulas. |   |   |   |   |   |
| Quantity | Value | Source or note |   |   |   |
| Appropriation, \$ | 185000 | Resolution 2026-14, paragraph 3. Used for the check on Summary; the stored plans do not re-solve. |   |   |   |
| Parts Availability commitment | 0.993 | Rider C, 3.1 |   |   |   |
| Requests to be filled at once (paragraph 4) | 0.95 | Resolution 2026-14, paragraph 4 |   |   |   |
| Hours in a year | 8760 | 24 x 365. Rider C, 8.2: calendar days, around the clock |   |   |   |
| Weight of the maker's figure, in failures | 4 | Judgment: equal to an uncertainty of half the maker's figure either way (1/square root of 4) |   |   |   |
| Phase 3 cars leave on target dates? (1 yes, 0 no) | 0 | 0: the four Phase 3 cars stay to 30 June 2029. Their contract is not signed and no closing date is set |   |   |   |
| Multiplier on every failure rate | 1 | For trials. 1 = as estimated |   |   |   |
| Multiplier on every replenishment time | 1 | For trials. 1 = as estimated |   |   |   |
| Condemned share, LC-1010 | 0.3333 | 6 of 18 closed repair orders. May be overtyped for a trial |   |   |   |
| Condemned share, all other repairable parts | 0.163 | 30 of 184 closed repair orders. Rates for single parts do not differ by more than chance |   |   |   |
| Hours down for other causes, joining cars | 61.4242 | No record for the four joining cars; average of the other 91 |   |   |   |
| Contract years |   |   |   |   |   |
| Contract year | 1 | 2 | 3 | End |   |
| Starts on | 2026-07-01 | 2027-07-01 | 2028-07-01 | 2029-07-01 | Rider C, 7.1: 1 July 2026 to 30 June 2029 |
| Van runs (equation 3) |   |   |   |   |   |
| Stockroom | Sum of squared gaps, h² | Travel, h (6:00 to receipt) | Mean wait T, h |   | Gaps between departures |
| Mount Vernon | 7488 | 2 | 24.2857 |   | Mon to Fri: 24, 24, 24, 24, 72 h. OM-26-07, item 3 |
| Hauppauge | 9792 | 2.5 | 31.6429 |   | Mon, Wed, Fri: 48, 48, 72 h. OM-26-07, item 3 |
| Newburgh | 14400 | 3.5 | 46.3571 |   | Tue, Fri: 72, 96 h. OM-26-07, item 3 |
| Albany | 14400 | 5 | 47.8571 |   | Mon, Thu: 72, 96 h. OM-26-07, item 3 |

**Sheet: Plans**

| Stored plans |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plans 1 to 6 are the program's solutions. Plan 7 is yours to change: type quantities in the blue cells, then choose plan 7 on Summary. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1. Recommended: \$185,000 appropriation |   |   |   |   | 2. Appropriation reduced by \$50,000 |   |   |   |   | 3. Appropriation raised by \$50,000 |   |   |   |
| Part no. | Description | Maspeth | Mt Vernon | Haupp. | Newb. | Albany | Maspeth | Mt Vernon | Haupp. | Newb. | Albany | Maspeth | Mt Vernon | Haupp. | Newb. |
| LC-1010 | CPU board, ML-84 controller | 6 | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 |
| LC-1014 | Power supply module, ML-84 controller | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| LC-1022 | DC drive, SCR, 50 hp | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| LC-1105 | Main processor board, A-1100 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| LC-1108 | I/O board, A-1100 | 4 | 1 | 1 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 4 | 1 | 1 | 1 |
| LC-1112 | Power supply, A-1100 | 2 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 |
| LC-1203 | Logic board, B-40 | 3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| LC-1207 | Car interface board, B-40 | 4 | 0 | 0 | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| LC-1211 | Safety monitor module, B-40 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| LC-2040 | AC drive, VVVF, 40 hp | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| LC-2075 | Regenerative drive, gearless | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| LC-2110 | Soft starter, hydraulic pump | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 |
| LC-3004 | Hoist motor, AC, geared machine | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| LC-3009 | Gearless hoist machine, complete | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| LC-3020 | Brake assembly with coil | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| LC-3033 | Encoder, hoist machine | 3 | 1 | 0 | 1 | 1 | 3 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | 0 |
| LC-3041 | Overspeed governor | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| LC-4002 | Submersible pump and motor | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| LC-4006 | Control valve, hydraulic | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| LC-4011 | Jack packing kit | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| LC-5101 | Door operator motor, type HD | 3 | 0 | 0 | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 1 | 1 |
| LC-5104 | Door operator control board, type HD | 3 | 0 | 1 | 1 | 1 | 3 | 0 | 1 | 1 | 1 | 3 | 1 | 1 | 1 |
| LC-5202 | Door operator drive unit, type LX | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| LC-5310 | Light curtain, door edge | 4 | 1 | 1 | 1 | 1 | 4 | 1 | 1 | 1 | 1 | 4 | 1 | 1 | 1 |
| LC-5318 | Door interlock, hoistway | 4 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 1 |
| LC-6005 | Position reader head | 3 | 1 | 1 | 1 | 1 | 4 | 0 | 0 | 0 | 0 | 4 | 1 | 1 | 1 |
| LC-7001 | Position indicator, car | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| LC-7004 | Hall lantern fixture | 3 | 0 | 2 | 0 | 0 | 3 | 0 | 2 | 0 | 0 | 3 | 0 | 2 | 0 |
| LC-7012 | Car operating panel, complete | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| LC-7020 | Lobby display panel | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| LC-7031 | Cab exhaust fan | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| LC-7036 | Voice annunciator | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |

… (more columns in the original file)

**Sheet: Parts**

| Input values for each part |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Failure rate: equation 1. Depot replenishment time: equation 2. Counts come from the Jobs, Repairs and Stock count sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LC-1010: the \$6,400 list price is out of date; the maker's notice of 14 April 2026 sets \$7,150. LC-1108: 31 failures against 14.8 expected at the maker's figure, a result with less than 1 chance in 1,000, so the maker's figure is not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Used on | List price, \$ | Price used, \$ | Repair-able | Purchase lead time, weeks | Maker: per 100 car-years | Car status when it fails | Stops the car | Failures in record | Planned jobs (left out) | Car-years in record | Own rate per 100 | Use maker's figure | Failure rate used, per car-year |
| LC-1010 | CPU board, ML-84 controller | Controller: Halvorsen ML-84 | 6400 | 7150 | Yes |   | 37 | Out of service | 1 | 18 | 0 | 46.7178 | 38.5292 | 1 | 0.3824 |
| LC-1014 | Power supply module, ML-84 controller | Controller: Halvorsen ML-84 | 1480 | 1480 | No | 5 | 21 | Out of service | 1 | 8 | 1 | 46.7178 | 17.1241 | 1 | 0.1825 |
| LC-1022 | DC drive, SCR, 50 hp | Drive: DC SCR | 12400 | 12400 | Yes | 12 | 17 | Out of service | 1 | 7 | 0 | 46.7178 | 14.9836 | 1 | 0.1566 |
| LC-1105 | Main processor board, A-1100 | Controller: Ascendon A-1100 | 4850 | 4850 | Yes | 8 | 16 | Out of service | 1 | 20 | 0 | 114.093 | 17.5295 | 1 | 0.1725 |
| LC-1108 | I/O board, A-1100 | Controller: Ascendon A-1100 | 1980 | 1980 | Yes | 8 | 13 | Out of service | 1 | 31 | 0 | 114.093 | 27.1708 | 0 | 0.2717 |
| LC-1112 | Power supply, A-1100 | Controller: Ascendon A-1100 | 1150 | 1150 | No | 4 | 16 | Out of service | 1 | 17 | 1 | 114.093 | 14.9001 | 1 | 0.151 |
| LC-1203 | Logic board, B-40 | Controller: Brightwell B-40 | 5600 | 5600 | Yes | 10 | 14 | Out of service | 1 | 19 | 0 | 105.249 | 18.0524 | 1 | 0.1719 |
| LC-1207 | Car interface board, B-40 | Controller: Brightwell B-40 | 1720 | 1720 | Yes | 10 | 20 | Out of service | 1 | 21 | 0 | 105.249 | 19.9526 | 1 | 0.1996 |
| LC-1211 | Safety monitor module, B-40 | Controller: Brightwell B-40 | 2950 | 2950 | Yes | 10 | 8 | Out of service | 1 | 5 | 0 | 105.249 | 4.7506 | 1 | 0.058 |
| LC-2040 | AC drive, VVVF, 40 hp | Drive: VVVF 40 hp | 9800 | 9800 | Yes | 9 | 11 | Out of service | 1 | 16 | 0 | 129.26 | 12.3781 | 1 | 0.1208 |
| LC-2075 | Regenerative drive, gearless | Drive: Regenerative | 17500 | 17500 | Yes | 14 | 9 | Out of service | 1 | 5 | 0 | 48.0438 | 10.4072 | 1 | 0.0973 |
| LC-2110 | Soft starter, hydraulic pump | Machine: Hydraulic | 1650 | 1650 | No | 5 | 9 | Out of service | 1 | 5 | 0 | 42.0384 | 11.8939 | 1 | 0.1041 |
| LC-3004 | Hoist motor, AC, geared machine | Drive: VVVF 40 hp | 21500 | 21500 | No | 17 | 1 | Out of service | 1 | 0 | 0 | 129.26 | 0 | 1 | 0.0076 |
| LC-3009 | Gearless hoist machine, complete | Machine: Gearless | 46000 | 46000 | No | 24 | 0.5 | Out of service | 1 | 0 | 0 | 48.0438 | 0 | 1 | 0.0047 |
| LC-3020 | Brake assembly with coil | Machine: Geared or Gearless | 2250 | 2250 | No | 7 | 7 | Out of service | 1 | 8 | 6 | 224.022 | 3.5711 | 1 | 0.0427 |
| LC-3033 | Encoder, hoist machine | Machine: Geared or Gearless | 1260 | 1260 | No | 4 | 10 | Out of service | 1 | 23 | 7 | 224.022 | 10.2669 | 1 | 0.1023 |
| LC-3041 | Overspeed governor | Machine: Geared or Gearless | 3900 | 3900 | No | 9 | 1.5 | Out of service | 1 | 3 | 0 | 224.022 | 1.3392 | 1 | 0.0143 |
| LC-4002 | Submersible pump and motor | Machine: Hydraulic | 8900 | 8900 | Yes | 10 | 6 | Out of service | 1 | 4 | 0 | 42.0384 | 9.5151 | 1 | 0.0736 |
| LC-4006 | Control valve, hydraulic | Machine: Hydraulic | 4350 | 4350 | Yes | 8 | 15 | Out of service | 1 | 4 | 0 | 42.0384 | 9.5151 | 1 | 0.1164 |
| LC-4011 | Jack packing kit | Machine: Hydraulic | 610 | 610 | No | 3 | 11 | Out of service | 1 | 1 | 4 | 42.0384 | 2.3788 | 1 | 0.0638 |
| LC-5101 | Door operator motor, type HD | Door operator: Marchetti HD | 3250 | 3250 | Yes | 8 | 18 | Out of service | 1 | 20 | 3 | 150.126 | 13.3221 | 1 | 0.1393 |
| LC-5104 | Door operator control board, type HD | Door operator: Marchetti HD | 1840 | 1840 | Yes | 7 | 14 | Out of service | 1 | 22 | 0 | 150.126 | 14.6544 | 1 | 0.1455 |
| LC-5202 | Door operator drive unit, type LX | Door operator: Marchetti LX | 2780 | 2780 | Yes | 9 | 13 | Out of service | 1 | 19 | 0 | 115.934 | 16.3886 | 1 | 0.1568 |
| LC-5310 | Light curtain, door edge | All cars | 1120 | 1120 | No | 4 | 17 | Out of service | 1 | 45 | 12 | 266.06 | 16.9135 | 1 | 0.1692 |
| LC-5318 | Door interlock, hoistway | All cars | 430 | 430 | No | 3 | 31 | Out of service | 1 | 63 | 16 | 266.06 | 23.6788 | 1 | 0.2402 |
| LC-6005 | Position reader head | All cars | 1490 | 1490 | No | 6 | 11 | Out of service | 1 | 25 | 0 | 266.06 | 9.3964 | 1 | 0.0959 |
| LC-7001 | Position indicator, car | All cars | 890 | 890 | No | 5 | 11 | Stays in service | 0 | 38 | 0 | 266.06 | 14.2825 | 1 | 0.1389 |
| LC-7004 | Hall lantern fixture | All cars | 640 | 640 | No | 5 | 24 | Stays in service | 0 | 52 | 8 | 266.06 | 19.5444 | 1 | 0.1981 |
| LC-7012 | Car operating panel, complete | All cars | 5400 | 5400 | No | 10 | 3 | Stays in service | 0 | 13 | 0 | 266.06 | 4.8861 | 1 | 0.0426 |
| LC-7020 | Lobby display panel | All cars | 7200 | 7200 | No | 12 | 1.9 | Stays in service | 0 | 7 | 0 | 266.06 | 2.631 | 1 | 0.0231 |
| LC-7031 | Cab exhaust fan | All cars | 310 | 310 | No | 2 | 11 | Stays in service | 0 | 32 | 19 | 266.06 | 12.0273 | 1 | 0.119 |
| LC-7036 | Voice annunciator | All cars | 950 | 950 | No | 6 | 10 | Stays in service | 0 | 18 | 0 | 266.06 | 6.7654 | 1 | 0.0719 |

… (more columns in the original file)

**Sheet: Cars**

| Cars covered, with service dates, exposure and parts used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 95 cars. "Only car" = the only passenger car for some residential floor. "Paired" = another passenger car in service covers the same floors. A 1 under a part number means the car uses that part. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Partner car: a passenger car that stops at every residential floor this car serves. Skip-stop buildings (B01, B05, B21) and the split-zone building (B06) have no partners: each car alone serves some floors. Service cars are not open to residents. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bldg | Building | Region | Car | Type | Landings | Controller | Drive | Machine | Door operator | Joins pool | Phase | Scheduled to leave | Leaves (as used) | Partner car | Down for other causes, h/yr |
| B01 | Linden Court I | Maspeth | B01-1 | Passenger | 1,3,5,7,9,11,13,15 | Halvorsen ML-84 | DC SCR | Geared | Marchetti HD | 2026-07-01 | 3 | 2028-08-14 | 73051 |   | 60.7 |
| B01 | Linden Court I | Maspeth | B01-2 | Passenger | 1,2,4,6,8,10,12,14 | Halvorsen ML-84 | DC SCR | Geared | Marchetti HD | 2026-07-01 | 3 | 2028-10-16 | 73051 |   | 45.4 |
| B02 | Lexington Gardens | Maspeth | B02-1 | Passenger | 1-11 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B02-2 | 35.9 |
| B02 | Lexington Gardens | Maspeth | B02-2 | Passenger | 1-11 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B02-1 | 25.7 |
| B03 | Alma Whitfield Residence | Maspeth | B03-1 | Passenger | 1-8 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti LX | 2026-07-01 |   |   | 73051 |   | 89.9 |
| B04 | Corona Plaza Senior | Maspeth | B04-1 | Passenger | 1-9 | Brightwell B-40 | VVVF 40 hp | Geared | Marchetti LX | 2026-07-01 |   |   | 73051 | B04-2 | 47.1 |
| B04 | Corona Plaza Senior | Maspeth | B04-2 | Passenger | 1-9 | Brightwell B-40 | VVVF 40 hp | Geared | Marchetti LX | 2026-07-01 |   |   | 73051 | B04-1 | 39.4 |
| B05 | Pitkin House | Maspeth | B05-1 | Passenger | 1,3,5,7,9,11,13,15,17 | Halvorsen ML-84 | DC SCR | Geared | Marchetti HD | 2026-07-01 | 3 | 2028-09-11 | 73051 |   | 53.3 |
| B05 | Pitkin House | Maspeth | B05-2 | Passenger | 1,2,4,6,8,10,12,14,16 | Halvorsen ML-84 | DC SCR | Geared | Marchetti HD | 2026-07-01 | 3 | 2028-11-13 | 73051 |   | 36.6 |
| B06 | Ocean Parkway Towers | Maspeth | B06-1 | Passenger | 1-12 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 |   | 30.7 |
| B06 | Ocean Parkway Towers | Maspeth | B06-2 | Passenger | 1,13-23 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 |   | 73 |
| B07 | Harbor View Senior | Maspeth | B07-1 | Passenger | 1-16 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B07-2 | 39.7 |
| B07 | Harbor View Senior | Maspeth | B07-2 | Passenger | 1-16 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B07-1 | 57.3 |
| B08 | Delancey Residence | Maspeth | B08-1 | Passenger | 1-14 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B08-2 | 64.7 |
| B08 | Delancey Residence | Maspeth | B08-2 | Passenger | 1-14 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B08-1 | 45 |
| B09 | Jamaica Terrace | Maspeth | B09-1 | Passenger | 1-15 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B09-2 | 50.1 |
| B09 | Jamaica Terrace | Maspeth | B09-2 | Passenger | 1-15 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B09-1 | 81.7 |
| B10 | Stuyvesant Heights | Maspeth | B10-1 | Passenger | 1-10 | Halvorsen ML-84 | DC SCR | Geared | Marchetti HD | 2026-07-01 | 1 | 2027-06-14 | 46552 | B10-2 | 74.6 |
| B10 | Stuyvesant Heights | Maspeth | B10-2 | Passenger | 1-10 | Halvorsen ML-84 | DC SCR | Geared | Marchetti HD | 2026-07-01 | 1 | 2027-09-13 | 46643 | B10-1 | 54.2 |
| B11 | Rivington Court | Maspeth | B11-1 | Passenger | 1-9 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti LX | 2026-07-01 |   |   | 73051 |   | 62.7 |
| B12 | Flatlands Senior | Maspeth | B12-1 | Passenger | 1-7 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 |   | 23.8 |
| B12 | Flatlands Senior | Maspeth | B12-2 | Service | B,1-7 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 |   | 51.6 |
| B13 | Woodside Commons | Maspeth | B13-1 | Passenger | 1-10 | Brightwell B-40 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B13-2 | 48.7 |
| B13 | Woodside Commons | Maspeth | B13-2 | Passenger | 1-10 | Brightwell B-40 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B13-1 | 87.4 |
| B14 | Amsterdam House Annex | Maspeth | B14-1 | Passenger | 1-17 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B14-2 | 71.8 |
| B14 | Amsterdam House Annex | Maspeth | B14-2 | Passenger | 1-17 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B14-1 | 61.3 |
| B15 | Sutter Avenue Senior | Maspeth | B15-1 | Passenger | 1-8 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B15-2 | 40.5 |
| B15 | Sutter Avenue Senior | Maspeth | B15-2 | Passenger | 1-8 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B15-1 | 51.2 |
| B16 | Astoria Landing | Maspeth | B16-1 | Passenger | 1-7 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti LX | 2026-07-01 |   |   | 73051 |   | 53.8 |
| B17 | Chelsea Senior Homes | Maspeth | B17-1 | Passenger | 1-18 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B17-2 | 79.1 |
| B17 | Chelsea Senior Homes | Maspeth | B17-2 | Passenger | 1-18 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B17-1 | 38.1 |
| B18 | Bushwick Elder Homes | Maspeth | B18-1 | Passenger | 1-6 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 |   | 49.4 |
| B19 | Kingsbridge Parkside | Maspeth | B19-1 | Passenger | 1-12 | Brightwell B-40 | VVVF 40 hp | Geared | Marchetti LX | 2026-07-01 |   |   | 73051 | B19-2 | 33 |
| B19 | Kingsbridge Parkside | Maspeth | B19-2 | Passenger | 1-12 | Brightwell B-40 | VVVF 40 hp | Geared | Marchetti LX | 2026-07-01 |   |   | 73051 | B19-1 | 121.7 |
| B20 | Rockaway Shore | Maspeth | B20-1 | Passenger | 1-9 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B20-2 | 37.3 |
| B20 | Rockaway Shore | Maspeth | B20-2 | Passenger | 1-9 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B20-1 | 85.6 |
| B21 | Webster Manor | Mount Vernon | B21-1 | Passenger | 1,3,5,7,9,11,13 | Halvorsen ML-84 | DC SCR | Geared | Marchetti HD | 2026-07-01 | 2 | 2028-03-06 | 46818 |   | 41.9 |
| B21 | Webster Manor | Mount Vernon | B21-2 | Passenger | 1,2,4,6,8,10,12 | Halvorsen ML-84 | DC SCR | Geared | Marchetti HD | 2026-07-01 | 2 | 2028-05-15 | 46888 |   | 59.7 |
| B22 | Tremont Senior | Mount Vernon | B22-1 | Passenger | 1-8 | Halvorsen ML-84 | DC SCR | Geared | Marchetti HD | 2026-07-01 | 2 | 2027-11-01 | 46692 |   | 90.7 |
| B22 | Tremont Senior | Mount Vernon | B22-2 | Service | B,1-8 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 |   | 58.9 |
| B23 | Gramatan House | Mount Vernon | B23-1 | Passenger | 1-7 | Halvorsen ML-84 | DC SCR | Geared | Marchetti HD | 2026-07-01 | 1 | 2027-03-01 | 46447 |   | 85.8 |
| B24 | Grand Concourse Residence | Mount Vernon | B24-1 | Passenger | 1-10 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B24-2 | 37.6 |
| B24 | Grand Concourse Residence | Mount Vernon | B24-2 | Passenger | 1-10 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B24-1 | 30.6 |
| B25 | Pelham Parkway Homes | Mount Vernon | B25-1 | Passenger | 1-11 | Brightwell B-40 | VVVF 40 hp | Geared | Marchetti LX | 2026-07-01 |   |   | 73051 | B25-2 | 67.9 |
| B25 | Pelham Parkway Homes | Mount Vernon | B25-2 | Passenger | 1-11 | Brightwell B-40 | VVVF 40 hp | Geared | Marchetti LX | 2026-07-01 |   |   | 73051 | B25-1 | 102.8 |
| B26 | Yonkers Riverview | Mount Vernon | B26-1 | Passenger | 1-14 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B26-2 | 54.4 |
| B26 | Yonkers Riverview | Mount Vernon | B26-2 | Passenger | 1-14 | Brightwell B-40 | Regenerative | Gearless | Marchetti LX | 2026-07-01 |   |   | 73051 | B26-1 | 49.1 |
| B27 | Fordham Elder Homes | Mount Vernon | B27-1 | Passenger | 1-7 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti LX | 2026-07-01 |   |   | 73051 |   | 142.4 |
| B28 | New Rochelle Senior | Mount Vernon | B28-1 | Passenger | 1-8 | Brightwell B-40 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 |   | 53.7 |
| B29 | Soundview Senior | Mount Vernon | B29-1 | Passenger | 1-12 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B29-2 | 39.8 |
| B29 | Soundview Senior | Mount Vernon | B29-2 | Passenger | 1-12 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 | B29-1 | 91.7 |
| B30 | Crotona Terrace | Mount Vernon | B30-1 | Passenger | 1-6 | Halvorsen ML-84 | DC SCR | Geared | Marchetti HD | 2026-07-01 | 1 | 2027-04-12 | 46489 |   | 95.9 |
| B31 | White Plains Commons | Mount Vernon | B31-1 | Passenger | 1-6 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti HD | 2026-07-01 |   |   | 73051 |   | 64.8 |
| B32 | Morrisania House | Mount Vernon | B32-1 | Passenger | 1-8 | Ascendon A-1100 | VVVF 40 hp | Geared | Marchetti LX | 2026-07-01 |   |   | 73051 |   | 78.3 |
| B33 | Peekskill Elder Homes | Mount Vernon | B33-1 | Passenger | 1-4 | Ascendon A-1100 | None (pump) | Hydraulic | Marchetti HD | 2026-07-01 |   |   | 73051 |   | 71.4 |
| B34 | Ossining Landing | Mount Vernon | B34-1 | Passenger | 1-4 | Ascendon A-1100 | None (pump) | Hydraulic | Marchetti HD | 2026-07-01 |   |   | 73051 |   | 78.2 |

… (39 more rows and more columns in the original file)

… (8 more sheets in the original file: Record years, Waiting, LC-1010, Car hours, Car results, Jobs, Repairs, Stock count)
