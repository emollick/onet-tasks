"""Employer-stock reduction: solver.

Reads a household from the In_ sheets of the reduction workbook, finds the trades for each plan listed on
In_Scenarios, and writes them back to In_PlanLots and In_PlanTrades. The workbook does not need this script:
it recalculates tax, weights and active risk from whatever shares are on those two sheets.

    python reduction_solver.py <workbook.xlsx> [<output.xlsx>]

Needs numpy, pandas, scipy (HiGHS) and openpyxl. All money in dollars, variances in percent squared.

Method. Linear programme, solved repeatedly. Variables are shares sold from each lot in each year, purchases in the
taxable account on each trade date, and purchases and sales in the retirement accounts. Tax is piecewise linear and
convex. Active variance is a sum of 19 rotated factor terms and one specific term per stock; each squared term is
bounded below by tangent lines that are added until the variance is right to 0.002 percent squared.
Orders too small to raise are then dropped and the rest solved again. The figure printed as 'over bound' is how far the
result can be from the best possible: the bound is the first solve, which allows orders of any size.
"""
import sys, datetime as dt
import numpy as np, pandas as pd, openpyxl
import scipy.sparse as sp
from scipy.optimize import milp, LinearConstraint, Bounds
INF = np.inf
STYLES = ['BETA', 'SIZE', 'VALUE', 'MOMENTUM', 'GROWTH', 'QUALITY']


def table(ws, header_row, ncol):
    out = []
    for r in ws.iter_rows(min_row=header_row + 1, max_col=ncol, values_only=True):
        if r[0] is None or r[0] == '':
            break
        out.append(r)
    return out


def load(path):
    wb = openpyxl.load_workbook(path)
    h = {}
    for nm, dn in wb.defined_names.items():
        sh, ref = dn.attr_text.split('!')
        if ':' in ref:
            continue
        h[nm] = wb[sh.strip("'")][ref.replace('$', '')].value
    d = dict(h=h)
    d['accts'] = pd.DataFrame(table(wb['In_Accounts'], 5, 5), columns=['acct', 'title', 'type', 'cash', 'mincash'])
    d['lots'] = pd.DataFrame(table(wb['In_Lots'], 5, 6), columns=['lot', 'ticker', 'acq', 'source', 'shares', 'cost'])
    d['lots']['acq'] = pd.to_datetime(d['lots'].acq)
    d['ret'] = pd.DataFrame(table(wb['In_Retirement'], 5, 3), columns=['acct', 'ticker', 'shares'])
    d['rec'] = pd.DataFrame(table(wb['In_Recent'], 5, 4), columns=['date', 'acct', 'ticker', 'shares'])
    d['rec']['date'] = pd.to_datetime(d['rec'].date)
    d['real'] = pd.DataFrame(table(wb['In_Realized'], 5, 4), columns=['sold', 'ticker', 'gain', 'term'])
    S = pd.DataFrame(table(wb['In_Securities'], 5, 13), columns=['ticker', 'name', 'industry', 'price', 'bw', 'spec', *STYLES, 'bps']).set_index('ticker')
    d['S'] = S
    ws = wb['In_FactorCov']
    rows = table(ws, 5, 20)
    d['F'] = pd.DataFrame([r[1:] for r in rows], index=[r[0] for r in rows], columns=[c.value for c in ws[5][1:20]]).astype(float)
    d['excl'] = [r[0] for r in table(wb['In_Exclusions'], 5, 1)]
    d['hol'] = {r[0].date() for r in wb['In_Exclusions'].iter_rows(min_row=6, min_col=3, max_col=3, values_only=True) if r[0]}
    sc = table(wb['In_Scenarios'], 5, 9)
    d['scen'] = [dict(zip(['no', 'name', 'goal', 'conc_max', 'ar_max', 'tax_cap', 'defer', 'fill_only', 'note'], r)) for r in sc]
    return wb, d


def build_market(d):
    S, F = d['S'], d['F']
    X = pd.DataFrame(0.0, index=S.index, columns=F.columns)
    X['MARKET'] = 1.0
    for t in S.index:
        X.loc[t, 'IND_' + S.industry[t]] = 1.0
    for f in STYLES:
        X[f] = S[f].astype(float)
    ev, U = np.linalg.eigh(F.values)
    Fr = (X.values @ U) * np.sqrt(np.maximum(ev, 0))
    return X, Fr


def next_trading_day(d0, hol):
    x = d0
    while x.weekday() > 4 or x.date() in hol:
        x += dt.timedelta(days=1)
    return x


def solve(d, sc, order_penalty=25.0, hold_penalty=0.5, ar_margin=0.003, override=None):
    h = dict(d['h']); h.update(override or {})
    S = d['S']; TI = list(S.index); N = len(TI); ix = {t: i for i, t in enumerate(TI)}
    p = S.price.values.astype(float); c = S.bps.values.astype(float) / 1e4; B = S.bw.values.astype(float) / 100; sig = S.spec.values.astype(float)
    X, Fr = build_market(d); conc = h['ConcTicker']
    D1, D2, DV = (pd.Timestamp(h[k]) for k in ('D_First', 'D_Second', 'D_VestSale'))
    L = d['lots'].copy(); L['price'] = L.ticker.map(S.price).astype(float); L['bps'] = L.ticker.map(S.bps).astype(float) / 1e4
    asof = pd.Timestamp(h['AsOf']); L['future'] = L.acq > asof
    L['cost'] = np.where(L.future & L.cost.isna(), L.price, L.cost).astype(float); L['g'] = L.price - L.cost
    gift_cash = h['GiftAmt'] if h['GiftMethod'] == 'Cash' else 0.0
    gift = np.where((L.lot == h['GiftLot']) & (h['GiftMethod'] == 'Shares'), h['GiftShares'] or 0, 0)
    L['avail'] = L.shares - gift; gift_val = float((gift * L.price).sum()) + gift_cash
    taxacct = d['accts'][d['accts'].type == 'Taxable'].iloc[0]; rets = d['accts'][d['accts'].type != 'Taxable']
    # ---- sale dates: a loss must clear purchases of the same stock in the retirement accounts by 31 days
    L['d1'] = D1; L['d2'] = D2; L.loc[L.future, 'd2'] = DV; L['ok1'] = ~L.future
    L['taxgain'] = L.g                                # gain for tax: less any loss disallowed by a small recent purchase
    R = d['rec'][d['rec'].acct != taxacct.acct]
    for t, g in L[(L.g < 0) & ~L.future].groupby('ticker'):
        q = R[(R.ticker == t) & (R.date >= D1 - pd.Timedelta(days=30))]
        if len(q) and q.shares.sum() > 0.02 * g.shares.sum():
            clear = next_trading_day(q.date.max() + pd.Timedelta(days=31), d['hol'])
            if clear.year == D1.year:
                L.loc[g.index, 'd1'] = clear
            else:
                L.loc[g.index, 'ok1'] = False; L.loc[g.index, 'd2'] = clear
        elif len(q): L.loc[g.index, 'taxgain'] = g.g * (1 - q.shares.sum() / g.shares.sum())
    Y1end = pd.Timestamp(D1.year, 12, 31)
    dates = sorted(set(L.d1[L.ok1]) | {D2, DV} | set(L.d2[(L.g < 0) & ~L.future & (L.ticker != conc) & ~L.ok1]))
    # the buy dates after the first are only those with cash to spend
    lb, ub = [], []; rows = []
    def var(l=0.0, u=INF):
        lb.append(l); ub.append(u); return len(lb) - 1
    def con(lo, hi, dd): rows.append((lo, hi, dd))
    s1 = {}; s2 = {}; defer = sc['defer'] != 'None'
    for k, r in L.iterrows():
        u1 = r.avail if r.ok1 else 0
        u2 = r.avail
        if r.ticker == conc and not r.future:
            if not defer: u2 = 0
            if r.g < 0: u2 = 0            # the vest inside the second window would catch these losses
        elif not r.future:
            if r.ok1: u2 = 0              # nothing is gained by holding other stocks' lots to the second year
        s1[k] = var(0, u1); s2[k] = var(0, u2); con(-INF, r.avail, {s1[k]: 1, s2[k]: 1})
    nobuy = set(d['excl']) | {conc}
    buy = {dd: [var(0, 0 if t in nobuy else INF) for t in TI] for dd in dates}
    rs = {}; rb = {}
    held = {a.acct: d['ret'][d['ret'].acct == a.acct].groupby('ticker').shares.sum() for a in rets.itertuples()}
    for a in rets.itertuples():
        rs[a.acct] = [var(0, float(held[a.acct].get(t, 0))) for t in TI]; rb[a.acct] = [var(0, 0 if t in nobuy else INF) for t in TI]
    losses = {}; mo = h['MinOrder']; orders = []          # (variables, dollars per unit, full size if it can close a position, penalised)
    for i, t in enumerate(TI):
        if t not in nobuy:
            for dd in dates: orders.append(([buy[dd][i]], p[i], None, True))
            for a in rb: orders.append(([rb[a][i]], p[i], None, True))
        for a in rs:
            f = float(held[a].get(t, 0))
            if f: orders.append(([rs[a][i]], p[i], f * p[i], True))
    for t, g in L[L.ticker != conc].groupby('ticker'):
        losing = g[(g.g < 0) & ~g.future]
        if len(losing) and float(-(losing.g * losing.shares).sum()) > 1000:
            k = losing.index[0]; when = L.d1[k] if L.ok1[k] else L.d2[k]     # no purchase within 30 days either side of the sale
            barred = [buy[dd][ix[t]] for dd in dates if abs((dd - when).days) <= 30] + ([rb[a][ix[t]] for a in rb] if abs((D1 - when).days) <= 30 else [])
            losses[t] = ([s1[q] for q in losing.index] + [s2[q] for q in losing.index], barred)
        else:
            for k in losing.index: ub[s1[k]] = ub[s2[k]] = 0
        full = float((g.shares * g.price).sum())
        for s in (s1, s2): orders.append(([s[k] for k in g.index], float(g.price.iloc[0]), full, False))
    for t, g in L[~L.future].groupby('ticker'):                          # shares bought in the last 30 days go first
        rec = [k for k in g.index if g.acq[k] >= D1 - pd.Timedelta(days=30)]
        for k in rec:
            for q in g.index[(g.g < 0)]:
                if q != k: con(-INF, 0, {s1[q]: 1 / g.shares[q], s1[k]: -1 / g.shares[k]})
    # ---- cash
    prev = None; jc = {}; nbuy1 = None
    for dd in dates:
        e = {}
        for k in L.index:
            if L.ok1[k] and L.d1[k] == dd: e[s1[k]] = L.price[k] * (1 - L.bps[k])
            if L.d2[k] == dd: e[s2[k]] = e.get(s2[k], 0) + L.price[k] * (1 - L.bps[k])
        for i in range(N): e[buy[dd][i]] = -p[i] * (1 + c[i])
        x = var(float(taxacct.mincash), INF); jc[dd] = x; e[x] = -1
        if prev is None: k0 = -float(taxacct.cash) + gift_cash
        else: e[prev] = 1; k0 = 0
        con(k0, k0, e); prev = x
    rc = {}
    for a in rets.itertuples():
        e = {}
        for i in range(N): e[rs[a.acct][i]] = p[i] * (1 - c[i]); e[rb[a.acct][i]] = -p[i] * (1 + c[i])
        x = var(float(a.mincash) + 300, INF); rc[a.acct] = x; e[x] = -1; con(-float(a.cash), -float(a.cash), e)
    H0 = L[~L.future].groupby('ticker').shares.sum().reindex(TI).fillna(0).values + d['ret'].groupby('ticker').shares.sum().reindex(TI).fillna(0).values
    fut = L[L.future].groupby('ticker').shares.sum().reindex(TI).fillna(0).values
    giftv = pd.Series(gift * 1.0).groupby(L.ticker.values).sum().reindex(TI).fillna(0).values
    T0 = float(H0 @ p + d['accts'].cash.sum()); T1 = T0 - gift_val - 6500; T2 = T1 + float(fut @ p)
    by = {t: list(g.index) for t, g in L.groupby('ticker')}
    W = {}; slack = []
    for fin, T in ((0, T1), (1, T2)):
        W[fin] = []
        for i, t in enumerate(TI):
            e = {}
            for k in by.get(t, []):
                e[s1[k]] = -p[i] / T
                if fin: e[s2[k]] = -p[i] / T
            for dd in dates:
                if fin or dd <= Y1end: e[buy[dd][i]] = p[i] / T
            for a in rs: e[rs[a][i]] = -p[i] / T; e[rb[a][i]] = p[i] / T
            cap = B[i] + h['LimOther'] - 0.0002 if t != conc else (sc['conc_max'] - 0.0001 if fin and sc['conc_max'] else 1)
            x = var(0, min(1, cap))
            if not fin and t != conc:             # at year end the limit may be missed at a price, if a loss has to wait
                ub[x] = 1; y = var(0, INF); slack.append(y); con(-INF, cap, {x: 1, y: -1})
            e[x] = -1; b0 = -((H0[i] - giftv[i] + (fut[i] if fin else 0)) * p[i]) / T
            con(b0, b0, e); W[fin].append(x)
    d1last = max(x for x in dates if x <= Y1end)
    for j in jc.values(): con((h['CashMin'] + 0.001) * T2, INF, {j: 1, **{x: 1 for x in rc.values()}})     # the cash floor holds on every date
    for T, j in ((T1, jc[d1last]), (T2, jc[dates[-1]])):
        con((h['CashMin'] + 0.001) * T, (h['CashMax'] - 0.001) * T, {j: 1, **{x: 1 for x in rc.values()}})
    # ---- tax
    lt = lambda a, s: s > a + pd.DateOffset(years=1)
    E = {1: {'S': {}, 'L': {}}, 2: {'S': {}, 'L': {}}}
    for k, r in L.iterrows():
        E[1]['L' if lt(r.acq, r.d1) else 'S'][s1[k]] = r.taxgain; E[2]['L' if lt(r.acq, r.d2) else 'S'][s2[k]] = r.taxgain
    ytd = d['real'].groupby(d['real'].term.str.upper()).gain.sum() if len(d['real']) else {}
    S0 = -h['CarryST'] + h['Other_ST_Y1'] + ytd.get('SHORT', 0); L0 = -h['CarryLT'] + h['Other_LT_Y1'] + ytd.get('LONG', 0)
    rl = h['r_LT'] + h['r_NIIT']; rx = h['r_ST'] - h['r_LT']; tax = {}
    def ge(v, dd, k): con(k, INF, {v: 1, **{q: -g for q, g in dd.items()}})
    for y, s0, l0, ded in ((1, S0, L0, h['WA_ded_Y1']), (2, h['Other_ST_Y2'], h['Other_LT_Y2'], h['WA_ded_Y2'])):
        f = var(); v = var(); w = var(); q = var(); ge(f, {**E[y]['S'], **E[y]['L']}, s0 + l0); ge(v, E[y]['S'], s0)
        ge(w, E[y]['L'], l0 - ded + (h['CarryLT'] if y == 1 else 0)); con(-h['WA_brk'], INF, {q: 1, w: -1})
        tax.update({f: rl, v: rx, w: h['WA_r1'], q: h['WA_r2'] - h['WA_r1']})
        if y == 2 and sc['fill_only'] == 'Yes': con(-INF, ded - h['Other_LT_Y2'], dict(E[2]['L']))
    cst = {}; late = {}
    for k in L.index: cst[s1[k]] = L.price[k] * L.bps[k]; cst[s2[k]] = L.price[k] * L.bps[k]
    for i in range(N):
        for v in [buy[dd][i] for dd in dates] + [x[a][i] for x in (rs, rb) for a in x]: cst[v] = p[i] * c[i]
        for j, dd in enumerate(dates): late[buy[dd][i]] = 2e-4 * j * p[i]      # a nudge to invest proceeds at once
    if sc['tax_cap']: con(-INF, float(sc['tax_cap']) - 15, tax)
    obj = {}
    scale = 1.0 if sc['goal'] == 'Lowest cost' else 1e-2
    for dd in (tax, cst, late):
        for k, v in dd.items(): obj[k] = obj.get(k, 0) + v * scale
    for y in slack: obj[y] = 5e6 * scale
    for k in L.index[(L.ticker == conc) & ~L.future]: obj[s2[k]] += hold_penalty * scale
    for k in L.index[L.ticker != conc]: obj[s2[k]] += 0.02 * scale
    # ---- active variance
    armax = (sc['ar_max'] * 100 - ar_margin) if sc['ar_max'] else None
    zk = []; tk = []; V = var(0, armax ** 2 if armax else INF)
    for k in range(19):
        z = var(-INF, INF); t = var(0, INF); zk.append(z); tk.append(t); k0 = float(-Fr[:, k] @ B); con(k0, k0, {z: 1, **{W[1][i]: -Fr[i, k] for i in range(N)}})
        for z0 in (-3, -2, -1, -.5, -.2, .2, .5, 1, 2, 3): con(-INF, z0 * z0, {z: 2 * z0, t: -1})
    ta = []
    for i in range(N):
        t = var(0, INF); ta.append(t); s2_ = sig[i] ** 2
        for a0 in (-.02, -.01, -.005, -.002, .002, .005, .01, .02): con(-INF, s2_ * (a0 * a0 + 2 * a0 * B[i]), {W[1][i]: 2 * a0 * s2_, t: -1})
    con(-INF, 0, {**{t: 1 for t in tk + ta}, V: -1})
    if sc['goal'] == 'Lowest active risk': obj[V] = 1e4
    n = len(lb); cv = np.zeros(n)
    for k, v in obj.items(): cv[k] = v
    lo_b, up_b = np.array(lb), np.array(ub)
    def run(extra=None):
        ri, ci, va, lo, hi = [], [], [], [], []
        for m, (a, b, e) in enumerate(rows):
            for k, v in e.items():
                if v: ri.append(m); ci.append(k); va.append(v)
            lo.append(a); hi.append(b)
        r = milp(cv + (extra if extra is not None else 0), constraints=LinearConstraint(sp.csr_matrix((va, (ri, ci)), shape=(len(rows), n)), lo, hi), bounds=Bounds(lo_b, up_b))
        if r.x is None: raise RuntimeError(f"Plan '{sc['name']}': no solution. {r.message}")
        return r
    def cuts(x):
        tot = 0
        for k in range(19):
            z0 = x[zk[k]]; tot += z0 * z0
            if z0 * z0 - x[tk[k]] > 1e-5: con(-INF, z0 * z0, {zk[k]: 2 * z0, tk[k]: -1})
        for i in range(N):
            a0 = x[W[1][i]] - B[i]; s2_ = sig[i] ** 2; tot += s2_ * a0 * a0
            if s2_ * a0 * a0 - x[ta[i]] > 1e-5: con(-INF, s2_ * (a0 * a0 + 2 * a0 * B[i]), {W[1][i]: 2 * a0 * s2_, ta[i]: -1})
        return tot - x[V]
    def settle(extra=None):
        for _ in range(60):
            r = run(extra)
            if cuts(r.x) < 2e-3: break
        return r
    r = settle(); relaxed = float(cv @ r.x)      # losses and repurchases both allowed, any order size: no real set of orders can beat this
    state = {}
    def setloss(t, harvest):                     # a stock is either sold at a loss or open to purchase, never both
        state[t] = harvest; sell, barred = losses[t]
        for v in sell: up_b[v] = ub[v] if harvest else 0
        for v in barred: up_b[v] = 0 if harvest else ub[v]
    for t in losses: setloss(t, True)
    r = settle(); best = float(cv @ r.x)
    for t in losses:
        setloss(t, False)
        try: q = settle(); v = float(cv @ q.x)
        except RuntimeError: v = INF             # some limits can only be met with this loss
        if v < best - 5 * scale: best = v; r = q
        else: setloss(t, True)
    # few, sensible orders: penalise each order by its size in the last pass, then drop what is still too small
    for _ in range(6):
        e = np.zeros(n)
        for vs, pr, full, pen in orders:
            if pen: e[vs[0]] = order_penalty * scale * pr / (max(r.x[vs[0]], 0) * pr + 600)
        r = settle(e)
    for _ in range(12):
        small = []
        for j, (vs, pr, full, pen) in enumerate(orders):
            q = sum(r.x[v] for v in vs) * pr; need = min(mo, full) if full else mo
            if 1e-3 < q < need - 1: small.append((q, j, need))
        if not small: break
        small.sort()
        for q, j, need in small[:max(1, len(small) // 2)]:
            vs, pr, full, pen = orders[j]
            if q > 0.7 * need and len(vs) == 1: lo_b[vs[0]] = min(need / pr + 0.5, up_b[vs[0]])
            else:
                for v in vs: up_b[v] = lo_b[v] if lo_b[v] > 0 else 0
        r = settle()
    x = r.x
    # ---- whole shares
    rd = lambda v: int(np.floor(v + 1e-6))
    PL = pd.DataFrame({'lot': L.lot, 'ticker': L.ticker, 'y1': [int(round(x[s1[k]])) for k in L.index], 'y2': [int(round(x[s2[k]])) for k in L.index],
                       'd1': L.d1, 'd2': L.d2, 'taxgain': L.taxgain})
    TR = []
    for dd in dates:
        for i, t in enumerate(TI):
            q = rd(x[buy[dd][i]])
            if q > 0: TR.append((taxacct.acct, t, 'BUY', q, dd))
    for a in rs:
        for i, t in enumerate(TI):
            f = float(held[a].get(t, 0)); v = x[rs[a][i]]
            if v > 1e-6:
                q = f if f - v < 0.5 else rd(v)
                if q > 0: TR.append((a, t, 'SELL', q, D1))
            q = rd(x[rb[a][i]])
            if q > 0: TR.append((a, t, 'BUY', q, D1))
    TR = pd.DataFrame(TR, columns=['acct', 'ticker', 'action', 'shares', 'date'])
    return dict(lots=PL, trades=TR, relaxed=relaxed, objective=float(cv @ r.x), sc=sc, harvested=state)


def evaluate(d, sol, override=None):
    """Independent arithmetic on the rounded trades (no optimiser quantities)."""
    h = dict(d['h']); h.update(override or {}); S = d['S']; L = d['lots'].copy(); P = S.price.astype(float); c = S.bps / 1e4
    PL = sol['lots']; TR = sol['trades']; asof = pd.Timestamp(h['AsOf']); L['future'] = L.acq > asof
    price = L.ticker.map(P); cost = L.cost.astype(float).where(~(L.future & L.cost.isna()), price); g = price - cost
    gift = np.where((L.lot == h['GiftLot']) & (h['GiftMethod'] == 'Shares'), h['GiftShares'] or 0, 0); gc = h['GiftAmt'] if h['GiftMethod'] == 'Cash' else 0
    t1 = PL.d1 > L.acq + pd.DateOffset(years=1); t2 = PL.d2 > L.acq + pd.DateOffset(years=1)
    y = d['real'].groupby(d['real'].term.str.upper()).gain.sum() if len(d['real']) else {}
    rl = h['r_LT'] + h['r_NIIT']; rx = h['r_ST'] - h['r_LT']; o = {}
    g = PL['taxgain']; s = -h['CarryST'] + h['Other_ST_Y1'] + y.get('SHORT', 0) + (PL.y1 * g)[~t1].sum(); lcf = h['CarryLT']; l = h['Other_LT_Y1'] + y.get('LONG', 0) + (PL.y1 * g)[t1].sum()
    o['ST1'] = s; o['LT1'] = l
    def wa(v, ded): v = max(0, v - ded); return h['WA_r1'] * min(v, h['WA_brk']) + h['WA_r2'] * max(0, v - h['WA_brk'])
    fed = lambda s, l: rl * max(0, s + l) + rx * max(0, min(s, s + l))
    o['fed1'] = fed(s, l - lcf); o['wa1'] = wa(l, h['WA_ded_Y1'])
    s = h['Other_ST_Y2'] + (PL.y2 * g)[~t2].sum(); l = h['Other_LT_Y2'] + (PL.y2 * g)[t2].sum(); o['ST2'] = s; o['LT2'] = l; o['fed2'] = fed(s, l); o['wa2'] = wa(l, h['WA_ded_Y2'])
    o['tax'] = o['fed1'] + o['wa1'] + o['fed2'] + o['wa2']
    o['tcost'] = float(((PL.y1 + PL.y2) * price * L.ticker.map(c)).sum() + (TR.shares * TR.ticker.map(P) * TR.ticker.map(c)).sum())
    X, Fr = build_market(d); B = S.bw.astype(float) / 100; Y1 = pd.Timestamp(pd.Timestamp(h['D_First']).year, 12, 31)
    R = d['ret'].groupby('ticker').shares.sum(); sg = TR.shares * np.where(TR.action == 'BUY', 1, -1)
    def state(n):
        use = L.shares - gift - PL.y1 - (PL.y2 if n == 2 else 0)
        if n == 0: use = L.shares * 1.0
        if n < 2: use = use.where(~L.future, 0)
        H = use.groupby(L.ticker).sum().reindex(S.index).fillna(0) + R.reindex(S.index).fillna(0); cash = d['accts'].cash.sum()
        if n:
            m = (TR.date <= Y1) | (n == 2); H = H + sg[m].groupby(TR.ticker[m]).sum().reindex(S.index).fillna(0); pv = TR.shares * TR.ticker.map(P); cc = TR.ticker.map(c)
            cash += -gc + ((PL.y1 + (PL.y2 if n == 2 else 0)) * price * (1 - L.ticker.map(c))).sum() - (sg * TR.ticker.map(P) + pv * cc)[m].sum()
        T = (H * P).sum() + cash; w = H * P / T; a = (w - B)
        return dict(T=T, conc=w[h['ConcTicker']], cshares=H[h['ConcTicker']], cash=cash / T, cashusd=cash, maxo=a.drop(h['ConcTicker']).max(), ar=float(np.sqrt(((Fr.T @ a.values) ** 2).sum() + ((S.spec * a) ** 2).sum())), w=w, H=H)
    o['st'] = [state(i) for i in range(3)]
    k = L.ticker == h['ConcTicker']; o['conc1'] = int(PL.y1[k].sum()); o['conc2'] = int(PL.y2[k & ~L.future].sum()); o['vest'] = int(PL.y2[L.future].sum())
    return o


def main():
    src = sys.argv[1]; dst = sys.argv[2] if len(sys.argv) > 2 else src
    wb, d = load(src); sols = []
    for sc in d['scen']:
        try: s = solve(d, sc)
        except RuntimeError as x: print(x); sols.append((None, sc)); continue
        e = evaluate(d, s); sols.append((s, e))
        print(f"{sc['name']}: tax ${e['tax']:,.0f}, trading cost ${e['tcost']:,.0f}, {d['h']['ConcTicker']} {e['st'][2]['conc']:.2%}, active risk {e['st'][2]['ar']:.3f}%; over bound {s['objective'] - s['relaxed']:,.0f}; trades {len(s['trades'])}")
    write(wb, d, sols); wb.save(dst)
    print('Written to', dst, '- open and recalculate (F9) before use.')


def write(wb, d, sols):
    first = next(s for s, e in sols if s)
    ws = wb['In_PlanLots']
    for r in ws.iter_rows(min_row=6, max_col=12):
        for c in r: c.value = None
    for i in range(len(d['lots'])):
        r = 6 + i; ws.cell(r, 1, d['lots'].lot[i])
        for j, (s, e) in enumerate(sols):
            if s is None: continue
            ws.cell(r, 4 + 2 * j, int(s['lots'].y1[i])); ws.cell(r, 5 + 2 * j, int(s['lots'].y2[i]))
        ws.cell(r, 2, first['lots'].d1[i].to_pydatetime()).number_format = 'mmm d, yyyy'; ws.cell(r, 3, first['lots'].d2[i].to_pydatetime()).number_format = 'mmm d, yyyy'
    ws = wb['In_PlanTrades']
    for r in ws.iter_rows(min_row=6, max_col=6):
        for c in r: c.value = None
    r = 6
    for s, e in sols:
        if s is None: continue
        for t in s['trades'].itertuples():
            for j, v in enumerate((s['sc']['no'], t.acct, t.ticker, t.action, t.shares, t.date.to_pydatetime()), 1): ws.cell(r, j, v)
            ws.cell(r, 6).number_format = 'mmm d, yyyy'; r += 1
    ws = wb['In_Scenarios']
    for j, (s, e) in enumerate(sols):
        if s is None:
            for k in range(11): ws.cell(16 + k, 2 + j, 'No solution')
            continue
        for k, v in enumerate((e['fed1'], e['wa1'], e['fed2'], e['wa2'], e['tax'], e['tcost'], e['conc2'], e['st'][1]['conc'], e['st'][1]['ar'] / 100, e['st'][2]['conc'], e['st'][2]['ar'] / 100)):
            ws.cell(16 + k, 2 + j, v)
    wb[wb.defined_names['PlanGift'].attr_text.split('!')[0].strip("'")]['B28'] = d['h']['GiftMethod']


if __name__ == '__main__':
    main()
