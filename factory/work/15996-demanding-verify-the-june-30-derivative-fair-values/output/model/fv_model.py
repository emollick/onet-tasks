"""
Independent fair value model for the quarterly derivative verification (TR-07 section 6).

What it does
------------
1. Reads the signed confirmations (PDF) and turns each into trade terms. Trade terms come from
   the confirmations only; the Stratum deal list is compared with them, never used as an input.
2. Reads futures, implied volatility, basis, SOFR OIS, spreads and NYMEX holidays from the market
   data workbook, and final settlements of expired contracts from the NYMEX history.
3. Values every Calculation Period leg (TR-07 section 3) and applies credit by ISDA agreement
   (section 4) and current / non-current presentation (section 5).
4. Re-creates StratumRM's own numbers leg by leg, then replaces one Stratum assumption at a time,
   so that each difference has a cause and an amount rather than a residual.

Conventions: Company's side, assets positive. Time is Act/365 from the balance sheet date.

Usage:  from fv_model import run;  res = run('2026-06-30', inputs_dir)
"""
import os
import re
import subprocess

import numpy as np
import pandas as pd
from scipy.stats import norm

N = norm.cdf
MONTH = pd.offsets.MonthEnd(0)

ISDA = {  # code: (register ref, legal entity)      source: ISDA_Register.xlsx
    'LKB': ('ISDA-01', 'Larkmoor Bank, N.A.'),
    'CNB': ('ISDA-02', 'Cordillera National Bank'),
    'HRE': ('ISDA-03', 'Hollis & Rhine Energy Trading LLC'),
    'HRB': ('ISDA-04', 'Hollis & Rhine Bank AG, New York Branch'),
    'OGC': ('ISDA-05', 'Ostrander Global Commodities, Inc.'),
    'UPB': ('ISDA-06', 'Union Prairie Bank, N.A.'),
}
OWN = 'Wray Mesa Resources, Inc.'
STRATUM_GROUP = {'LKB': 'Larkmoor', 'CNB': 'Cordillera', 'HRE': 'Hollis & Rhine',
                 'HRB': 'Hollis & Rhine', 'OGC': 'Ostrander', 'UPB': 'Union Prairie'}


# ---------------------------------------------------------------- confirmations
def read_confirmations(pdf):
    """One dict of trade terms per signed confirmation (one page each)."""
    txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True,
                         check=True).stdout
    deals = []
    for page in txt.split('\f'):
        if not page.strip():
            continue
        s = re.sub(r'\s+', ' ', page)
        g = lambda p, f=str, d=None: (f(re.search(p, s).group(1)) if re.search(p, s) else d)
        num = lambda x: float(x.replace(',', ''))
        date = lambda x: pd.Timestamp(x)
        d = dict(deal=g(r'Your reference (WM-\d\d-\d{4})'), cpty_ref=g(r'Our reference (\S+?)\. Your'),
                 type=g(r'TRANSACTION CONFIRMATION: ([A-Z\- ]+?) Our reference'),
                 trade_date=g(r'Trade Date (\w+ \d+, \d{4}) Effective', date),
                 start=g(r'Effective Date (\w+ \d+, \d{4}) Termination', date),
                 end=g(r'Termination Date (\w+ \d+, \d{4})', date))
        name = g(r'returning this letter\. For (.+?) For Wray Mesa Resources')
        d['cp'] = [k for k, v in ISDA.items() if v[1] == name][0]
        assert s.count(ISDA[d['cp']][1]) >= 3, d['deal']
        d['unit'] = 'bbl' if 'Commodity Crude oil' in s else 'MMBtu'
        # volume: a single rate, or steps "3,500 barrels per day, Jan 2026 through Jun 2026; ..."
        q = re.search(r'Notional Quantity (.+?) Monthly quantity', s).group(1)
        st = re.findall(r'([\d,]+) (?:barrels|MMBtu) per day, (\w{3} \d{4}) through (\w{3} \d{4})', q)
        d['vol'] = [(num(a), pd.Timestamp('1 ' + b), pd.Timestamp('1 ' + c) + MONTH) for a, b, c in st] \
            or [(num(re.match(r'([\d,]+)', q).group(1)), d['start'], d['end'])]
        if 'Fixed Price Payer Counterparty' in s:
            m = re.search(r'Fixed Price (minus )?USD ([\d.]+) per', s)
            d['fixed'] = num(m.group(2)) * (-1 if m.group(1) else 1)
        # a strike belongs to the option whose label precedes "Seller ... Buyer ... Strike"
        for a, b, k in re.findall(r'Seller (Counterparty|Wray Mesa)\. Buyer (Counterparty|Wray Mesa)\. '
                                  r'Strike USD ([\d.]+)', s):
            pre = s[:s.index(f'Seller {a}. Buyer {b}. Strike USD {k}')].rstrip()
            lab = 'sold_put' if pre.endswith('Sold Put') else 'call' if pre.endswith('Call') else 'put'
            d[lab] = num(k)
            assert (lab == 'put') == (b == 'Wray Mesa'), (d['deal'], lab)
        if 'arithmetic average of the Settlement Price' in s:
            d['index'] = 'WTI average'
        elif "Light Sweet Crude Oil (CL) futures contract for delivery in the month" in s:
            d['index'] = 'WTI last day'
        elif 'Colorado Interstate Gas' in s:
            d['index'] = 'CIG basis'
        elif 'Northwest Pipeline' in s:
            d['index'] = 'NWPL basis'
        else:
            assert 'NYMEX Henry Hub Natural Gas (NG) futures contract' in s
            d['index'] = 'NG last day'
        m = re.search(r'extend the Termination Date to (\w+ \d+, \d{4}) by notice .*? on (\w+ \d+, \d{4})\. '
                      r'.*?from (\w+ \d+, \d{4}) through .*? at ([\d,]+) barrels per day and a .*?USD ([\d.]+)', s)
        if m:
            d.update(ext_end=date(m[1]), ext_expiry=date(m[2]), ext_start=date(m[3]),
                     ext_vol=num(m[4]), ext_price=num(m[5]))
        assert 'fifth NYMEX business day after the last day of the Calculation' in s
        assert 'Counterparty' in s and '/s/ Authorized Signatory' in s and '/s/ Guadalupe Hansen' in s
        deals.append(d)
    return pd.DataFrame(deals)


def make_legs(deals, asof):
    """Expand trades into Calculation Period legs still inside their period (TR-07 2.1)."""
    out = []
    for d in deals.to_dict('records'):
        comps = []
        if d.get('fixed') == d.get('fixed') and d.get('fixed') is not None:
            comps.append(('Receive fixed', d['fixed'], d['start'], d['end'], None))
        for key, lab in (('sold_put', 'Short put'), ('put', 'Long put'), ('call', 'Short call')):
            if d.get(key) == d.get(key) and d.get(key) is not None:
                comps.append((lab, d[key], d['start'], d['end'], None))
        if d.get('ext_price') == d.get('ext_price') and d.get('ext_price') is not None:
            comps.append(('Short call (extension)', d['ext_price'], d['ext_start'], d['ext_end'], d['ext_vol']))
        for pos, k, a, b, v in comps:
            for per in pd.date_range(a, b, freq='MS'):
                end = per + MONTH
                if end <= asof:
                    continue
                daily = v or [q for q, x, y in d['vol'] if x <= per <= y][0]
                out.append(dict(deal=d['deal'], cp=d['cp'], index=d['index'], pos=pos, per=per, end=end,
                                q=daily * end.day, k=k, ext_expiry=d.get('ext_expiry')))
    return pd.DataFrame(out)


# ---------------------------------------------------------------- market data
class Market:
    def __init__(self, xlsx, history, asof):
        self.asof = pd.Timestamp(asof)
        rd = lambda n: pd.read_excel(xlsx, sheet_name=n)
        mon = lambda s: pd.to_datetime(s, format='%b-%y')
        self.fut, self.vol, self.grid = {}, {}, {}
        for c in ('WTI', 'NG'):
            f = rd(c + '_Futures'); f['m'] = mon(f.Contract); self.fut[c] = f.set_index('m')
            v = rd(c + '_OptVol'); v['m'] = mon(v.Contract); self.vol[c] = v.set_index('m')
            self.grid[c] = [float(x[:-1]) / 100 for x in v.columns if x.endswith('%')]
        b = rd('Basis'); b['m'] = mon(b.Month); self.basis = b.set_index('m')
        o = rd('OIS'); self.od, self.oz = o['Days'].astype(float).values, o['Zero rate'].values
        self.spread = rd('Credit').set_index('Entity')['Spread (bp)'].astype(float).to_dict()
        self.hol = set(rd('NYMEX_Holidays').iloc[:, 0])
        h = pd.read_csv(history, parse_dates=['trade_date', 'delivery_month'])
        h = h[(h.flag == 'FS') & (h.trade_date <= self.asof)]
        self.final = {(r['product'], r.delivery_month): (r.settle, r.trade_date) for _, r in h.iterrows()}
        self._fix = {}

    def is_bd(self, d):
        return d.weekday() < 5 and d not in self.hol

    def pay_date(self, end):
        d, n = end, 0
        while n < 5:
            d += pd.Timedelta(days=1); n += self.is_bd(d)
        return d

    def t(self, d):
        return (d - self.asof).days / 365

    def zero(self, d):
        return float(np.interp((d - self.asof).days, self.od, self.oz))   # np.interp is flat outside

    def df(self, d):
        return float(np.exp(-self.zero(d) * self.t(d)))

    def sigma(self, c, m, k):
        """Implied volatility at strike / that contract's own futures price (TR-07 3.2)."""
        row = self.vol[c].loc[m]
        v = row[[x for x in row.index if str(x).endswith('%')]].astype(float).values
        return float(np.interp(k / self.fut[c].Settle[m], self.grid[c], v))

    def fixings(self, per):
        """Pricing Dates of a WTI average and the First Nearby contract on each of them."""
        if per not in self._fix:
            w = self.fut['WTI']
            self._fix[per] = [(d, w.index[w['Last trade date'] >= d][0])
                              for d in pd.date_range(per, per + MONTH) if self.is_bd(d)]
        return self._fix[per]


# ---------------------------------------------------------------- formulas
def black(f, k, sd, cp):
    """Undiscounted Black (1976); sd is total standard deviation to expiry."""
    if sd <= 0:
        return max(f - k, 0.) if cp == 'c' else max(k - f, 0.)
    d1 = np.log(f / k) / sd + sd / 2
    d2 = d1 - sd
    return float(f * N(d1) - k * N(d2) if cp == 'c' else k * N(-d2) - f * N(-d1))


def average_moments(M, per, k, rho=1.0):
    """Forward and total standard deviation of the calendar month average, matching two moments over
    the actual Pricing Dates. Each date uses its own First Nearby contract and volatility.
    k=None returns the forward only."""
    fx = M.fixings(per)
    F = np.array([M.fut['WTI'].Settle[m] for _, m in fx])
    if k is None:
        return F.mean(), None
    t = np.array([M.t(d) for d, _ in fx])
    sg = {m: M.sigma('WTI', m, k) for m in {m for _, m in fx}}
    s = np.array([sg[m] for _, m in fx])
    same = np.equal.outer([m.value for _, m in fx], [m.value for _, m in fx])
    cov = np.where(same, 1.0, rho) * np.outer(s, s) * np.minimum.outer(t, t)
    m2 = (np.outer(F, F) * np.exp(cov)).mean()
    return F.mean(), float(np.sqrt(np.log(m2 / F.mean() ** 2)))


def average_single(M, per, k):
    """Averaging method of Stratum release 9.3.2 and earlier: correct averaging window, one contract."""
    m = per + pd.DateOffset(months=1)
    t = np.array([M.t(d) for d, _ in M.fixings(per)])
    m2 = np.exp(M.sigma('WTI', m, k) ** 2 * np.minimum.outer(t, t)).mean()
    return M.fut['WTI'].Settle[m], float(np.sqrt(np.log(m2)))


def average_from_today(sig, T):
    """Averaging method of Stratum release 9.4: Turnbull-Wakeman moments for an average that starts on the
    valuation date and ends at T. Right for a month that starts now, wrong for any later month."""
    x = sig * sig * T
    return float(np.sqrt(np.log(2 * (np.exp(x) - 1 - x) / x ** 2)))


def extension(M, deal, rho=1.0, vol_mode='listed', bump=0.0):
    """One European option on the whole extension swap, exercised once on the notice date."""
    W, A, pers = {}, 0.0, []
    for per in pd.date_range(deal.ext_start, deal.ext_end, freq='MS'):
        end = per + MONTH
        q = deal.ext_vol * end.day
        d = M.df(M.pay_date(end))
        fx = M.fixings(per)
        pers.append(dict(per=per, q=q, df=d, f=average_moments(M, per, None)[0]))
        A += q * d
        for _, m in fx:
            W[m] = W.get(m, 0.) + q * d / len(fx)
    ms = sorted(W)
    w = np.array([W[m] / A for m in ms]); F = np.array([M.fut['WTI'].Settle[m] for m in ms])
    T = M.t(deal.ext_expiry)
    s = np.array([M.sigma('WTI', m, deal.ext_price) for m in ms]) + bump
    if vol_mode == 'decay':
        # sensitivity: futures volatility rises as delivery nears, so a contract uses less than its listed
        # variance before the notice date. Forward variance is stripped from the at-the-money term structure.
        v = M.vol['WTI']; X = np.array([M.t(x) for x in v['Option expiry']]); atm = v['100%'].astype(float).values
        tv = lambda x: np.interp(x, np.r_[0, X], np.r_[0, atm ** 2 * X])
        s = np.array([si / atm[v.index.get_loc(m)] * np.sqrt((tv(M.t(v['Option expiry'][m])) -
                      tv(M.t(v['Option expiry'][m]) - T)) / T) for si, m in zip(s, ms)])
    R = np.full((len(ms),) * 2, rho); np.fill_diagonal(R, 1.0)
    f = float(w @ F)
    sd = float(np.sqrt(np.log((np.outer(w * F, w * F) * np.exp(R * np.outer(s, s) * T)).sum() / f ** 2)))
    u = black(f, deal.ext_price, sd, 'c')
    return dict(f=f, sd=sd, T=T, u=u, A=A, value=-A * u, months=ms, w=w, F=F, s=s, periods=pers)


# ---------------------------------------------------------------- valuation
def value_legs(M, deals, legs, release):
    """Adds the independent value, the Stratum re-creation and the step values. release is '9.3' or '9.4'."""
    L = legs.copy()
    D = deals.set_index('deal')
    ext_pay = {d: extension(M, D.loc[d]) for d in L[L.pos.str.contains('extension')].deal.unique()}
    first_listed = M.fut['NG'].index[0]
    rows = []
    for r in L.itertuples():
        sgn = -1 if r.pos.startswith('Short') else 1
        cp = 'c' if 'call' in r.pos else 'p'
        swap = r.pos == 'Receive fixed'
        pay = M.pay_date(r.end)
        o = dict(pay=pay, t_pay=M.t(pay), df=M.df(pay), df_end=M.df(r.end),
                 c1='', n1=np.nan, p1=np.nan, v1=np.nan, c2='', n2=np.nan, p2=np.nan, v2=np.nan,
                 f=np.nan, sd=np.nan, T=np.nan)
        val = lambda f, sd: (r.k - f) if swap else sgn * black(f, r.k, sd, cp)
        # u0..u4: unit value after each correction. u0 = Stratum's method, u4 = independent
        if r.index == 'WTI average':
            fx = M.fixings(r.per); ms = sorted({m for _, m in fx})
            for i, m in enumerate(ms, 1):
                o[f'c{i}'] = M.fut['WTI'].Code[m]; o[f'n{i}'] = sum(x == m for _, x in fx)
                o[f'p{i}'] = M.fut['WTI'].Settle[m]
                if not swap:
                    o[f'v{i}'] = M.sigma('WTI', m, r.k)
            m1 = r.per + pd.DateOffset(months=1)
            fs = M.fut['WTI'].Settle[m1]
            if swap:
                o['f'] = average_moments(M, r.per, None)[0]
                u0 = u1 = u2 = val(fs, 0); u3 = u4 = val(o['f'], 0)
            else:
                f, sd = average_moments(M, r.per, r.k)
                f2, sd2 = average_single(M, r.per, r.k)
                sd0 = average_from_today(M.sigma('WTI', m1, r.k), M.t(r.end)) if release == '9.4' else sd2
                o.update(f=f, sd=sd, T=M.t(fx[-1][0]))
                u0 = u1 = val(f2, sd0); u2 = val(f2, sd2); u3 = u4 = val(f, sd)
                if 'extension' in r.pos:
                    x = ext_pay[r.deal]
                    o.update(f=x['f'], sd=x['sd'], T=x['T'], c1='Strip', c2='', n1=np.nan, n2=np.nan,
                             p1=np.nan, p2=np.nan, v1=np.nan, v2=np.nan)
                    u4 = -x['u']
        elif r.index == 'WTI last day':
            o.update(c1=M.fut['WTI'].Code[r.per], n1=1, p1=M.fut['WTI'].Settle[r.per], f=M.fut['WTI'].Settle[r.per])
            u0 = u1 = u2 = u3 = u4 = val(o['f'], 0)
        elif r.index in ('CIG basis', 'NWPL basis'):
            f = float(M.basis[r.index.replace('basis', 'Rockies')][r.per])
            o.update(c1=r.index, n1=1, p1=f, f=f)
            u0 = u1 = u2 = u3 = u4 = val(f, 0)
        else:
            def ng(m):
                f = M.fut['NG'].Settle[m]
                if swap:
                    return f, 0., np.nan, np.nan
                T = M.t(M.fut['NG']['Last trade date'][m]); s = M.sigma('NG', m, r.k)
                return f, s * np.sqrt(T), T, s
            f0, s0, _, _ = ng(max(r.per, first_listed))
            if r.per < first_listed:                       # contract expired before the balance sheet date
                f, _ = M.final[('NG', r.per)]
                o.update(c1='NG' + 'FGHJKMNQUVXZ'[r.per.month - 1] + str(r.per.year % 10), n1=1, p1=f, f=f,
                         sd=np.nan if swap else 0., T=np.nan if swap else 0.)
                u1 = val(f, 0)
            else:
                o.update(c1=M.fut['NG'].Code[r.per], n1=1, p1=f0, f=f0)
                if not swap:
                    o.update(sd=s0, T=ng(r.per)[2], v1=ng(r.per)[3])
                u1 = val(f0, s0)
            u0 = val(f0, s0); u2 = u3 = u4 = u1
        o.update(u_str=u0, u=u4)
        qd = r.q * o['df_end']
        o['v_str'] = qd * u0
        o['x_expired'] = qd * (u1 - u0)
        o['x_average'] = qd * (u2 - u1)
        o['x_roll'] = qd * (u3 - u2)
        o['x_ext'] = qd * (u4 - u3)
        o['value'] = r.q * o['df'] * u4
        o['x_pay'] = o['value'] - qd * u4
        o['current'] = r.end <= M.asof + pd.DateOffset(months=12) + MONTH
        rows.append(o)
    return pd.concat([L.reset_index(drop=True), pd.DataFrame(rows)], axis=1), ext_pay


def credit(M, L, col, group='isda'):
    """Adjustment per leg. group='isda' is TR-07 section 4; group='stratum' re-creates FV-215."""
    key = L.cp if group == 'isda' else L.cp.map(STRATUM_GROUP)
    out = pd.Series(0.0, index=L.index); used = {}
    for g, ix in L.groupby(key).groups.items():
        net = L.loc[ix, col].sum()
        s = max(M.spread[ISDA[c][1]] for c in L.loc[ix, 'cp'].unique()) if net >= 0 else M.spread[OWN]
        used[g] = s
        out[ix] = L.loc[ix, col] * (np.exp(-s / 1e4 * L.loc[ix, 't_pay']) - 1)
    return out, used


def lines(L, col, key):
    """Balance sheet lines: current and non-current offset separately inside each agreement (TR-07 5.1)."""
    g = L.assign(g=key).groupby(['g', 'current'])[col].sum()
    f = lambda cur, sg: float(sum(v for (a, c), v in g.items() if c == cur and v * sg > 0))
    return {'Current derivative assets': f(True, 1), 'Non-current derivative assets': f(False, 1),
            'Current derivative liabilities': f(True, -1), 'Non-current derivative liabilities': f(False, -1)}


def settlements(deals, inputs, first, last, quotes):
    """Estimated cash settlements for Calculation Periods first..last that have already ended. Oil averages and
    gas final settlements come from the NYMEX history. The Rockies index is not in the folder, so basis swaps
    use the broker quote in `quotes` (a Market) and are flagged as an indication. Quarter-end fair value excludes
    these amounts (TR-07 2.1)."""
    h = pd.read_csv(os.path.join(inputs, 'NYMEX_Settlements_2026H1.csv'), parse_dates=['trade_date', 'delivery_month'])
    # First Nearby on each Pricing Date = earliest delivery month still listed that day
    near = h[h['product'] == 'CL'].sort_values('delivery_month').groupby('trade_date').settle.first()
    final = h[(h['product'] == 'NG') & (h.flag == 'FS')].set_index('delivery_month').settle
    L = make_legs(deals, pd.Timestamp(first) - pd.Timedelta(days=1))
    L = L[(L.per <= pd.Timestamp(last)) & ~L.pos.str.contains('extension')].reset_index(drop=True)
    out = []
    for r in L.itertuples():
        days = near[(near.index >= r.per) & (near.index <= r.end)]
        f = (round(days.mean(), 4) if r.index == 'WTI average' else float(final[r.per]) if r.index == 'NG last day'
             else float(quotes.basis[r.index.replace('basis', 'Rockies')][r.per]))
        u = (r.k - f if r.pos == 'Receive fixed' else
             (-1 if r.pos.startswith('Short') else 1) * (max(f - r.k, 0.) if 'call' in r.pos else max(r.k - f, 0.)))
        out.append(dict(f=f, u=u, amount=r.q * u, days=len(days), pay=quotes.pay_date(r.end), known='basis' not in r.index))
    return pd.concat([L, pd.DataFrame(out)], axis=1)


CAUSES = ['x_expired', 'x_average', 'x_roll', 'x_ext', 'x_pay']


def run(asof, inputs):
    asof = pd.Timestamp(asof)
    M = Market(os.path.join(inputs, f'MktData_{asof:%Y%m%d}.xlsx'),
               os.path.join(inputs, 'NYMEX_Settlements_2026H1.csv'), asof)
    deals = read_confirmations(os.path.join(inputs, 'Confirmations_Open_20260630.pdf'))
    deals = deals[deals.trade_date <= asof].reset_index(drop=True)
    legs = make_legs(deals, asof)
    L, ext = value_legs(M, deals, legs, '9.4' if asof >= pd.Timestamp('2026-05-16') else '9.3')
    L['cr'], spreads = credit(M, L, 'value')
    L['cr_str'], spreads_str = credit(M, L, 'v_str', 'stratum')
    L['fv'] = L.value + L.cr
    L['fv_str'] = L.v_str + L.cr_str
    return dict(M=M, deals=deals, L=L, ext=ext, spreads=spreads, spreads_str=spreads_str)


if __name__ == '__main__':
    import sys
    r = run(sys.argv[1] if len(sys.argv) > 1 else '2026-06-30', sys.argv[2] if len(sys.argv) > 2 else 'inputs')
    L = r['L']
    print(len(r['deals']), 'deals', len(L), 'legs')
    print(L.groupby('cp')[['v_str', 'value', 'cr', 'fv']].sum().round(0))
    print(L[['v_str'] + CAUSES + ['value', 'cr_str', 'cr', 'fv_str', 'fv']].sum().round(0))
