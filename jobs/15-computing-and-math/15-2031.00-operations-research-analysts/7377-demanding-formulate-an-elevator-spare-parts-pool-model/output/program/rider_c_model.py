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
