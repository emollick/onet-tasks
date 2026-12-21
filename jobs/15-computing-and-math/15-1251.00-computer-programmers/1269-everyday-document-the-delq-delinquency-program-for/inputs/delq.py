#!/usr/bin/env python3
# delq.py - delinquency assessment
# Bay Counties Floor Coverers Trust Funds
#
# 1.0  04/08/2019  MB  original program
# 1.1  10/21/2019  MB  CR-1254 minimum LD
# 1.1.1 01/27/2020 MB  CR-1291 December work month
# 1.2  02/16/2021  MB  CR-1398 letter file for mailing vendor

import argparse
import configparser
import csv
import sys
from datetime import date, datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP

VER = '2.6'
FUNDS = ('HW', 'PN', 'VH', 'AP')
RL = 160
PFX = '47'
WARN = []
D0 = Decimal('0.00')


def pd(s):
    return datetime.strptime(s.strip(), '%m/%d/%Y').date()


def rnd(x):
    return x.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(8)


def warn(msg):
    WARN.append(msg)


def load_cfg(p):
    c = configparser.ConfigParser()
    if not c.read(p):
        die('DELQ-E01 config file not found: ' + p)
    return c


def load_hol(cfg):
    hol = set()
    for y, v in cfg['holidays'].items():
        for s in v.split(','):
            hol.add(pd(s.strip() + '/' + y))
    return hol


def load_rates(p):
    rt = {}
    with open(p, newline='') as f:
        for r in csv.DictReader(f):
            rt.setdefault((r['FUND'], r['CLASS']), []).append(
                (r['EFF'], Decimal(r['RATE'])))
    for v in rt.values():
        v.sort()
    return rt


def rate(rt, f, c, wm):
    x = None
    for eff, v in rt.get((f, c), []):
        if eff <= wm:
            x = v
    if x is None:
        die('DELQ-E03 no rate for %s.%s work month %s' % (f, c, wm))
    return x


def load_er(p):
    er = {}
    with open(p, newline='') as f:
        for r in csv.DictReader(f):
            r['HOLD'] = r['HOLD'].strip()
            er[r['ERNO']] = r
    return er


def load_hrs(p):
    h = {}
    with open(p, newline='') as f:
        for r in csv.DictReader(f):
            k = (r['ERNO'], r['WM'])
            s = int(r['SEQ'])
            if k not in h or s > h[k][0]:
                h[k] = (s, {})
            if s == h[k][0]:
                d = h[k][1]
                d[r['CLASS']] = d.get(r['CLASS'], D0) + Decimal(r['HOURS'])
    return h


def load_pay(p):
    py = {}
    with open(p, newline='') as f:
        rows = list(csv.DictReader(f))
    ok = set(r['RCPT'] for r in rows if r['TYPE'] == 'P')
    bad = set()
    for r in rows:
        if r['TYPE'] == 'R':
            if r['REF'] in ok:
                bad.add(r['REF'])
            else:
                warn('DELQ-W03 returned item %s, receipt %s not in extract'
                     % (r['RCPT'], r['REF']))
    for r in rows:
        if r['TYPE'] != 'P' or r['RCPT'] in bad:
            continue
        k = (r['ERNO'], r['WM'], r['FUND'])
        py.setdefault(k, []).append((pd(r['RDATE']), Decimal(r['AMT'])))
    return py


def due(wm, dom):
    y, m = int(wm[:4]), int(wm[5:7])
    return date(y + m // 12, m % 12 + 1, dom)


def grace(wm, cfg, hol):
    d = due(wm, cfg.getint('dates', 'grace_day'))
    while d.weekday() > 4 or d in hol:
        d += timedelta(days=1)
    return d


def policy(cfg, wm):
    s = None
    for x in sorted(cfg.sections()):
        if x.startswith('terms ') and x[6:] <= wm:
            s = x
    if s is None:
        die('DELQ-E04 no terms for work month ' + wm)
    return cfg[s]


def assess(k, hold, hrs, py, rt, cfg, hol, asof):
    er, wm = k
    dd = due(wm, cfg.getint('dates', 'due_day'))
    gd = grace(wm, cfg, hol)
    if asof <= gd:
        return None
    # LD is 10% with a $50 floor, interest is 7% a year
    t = policy(cfg, wm)
    lp = Decimal(t['ld_pct']) / 100
    ip = Decimal(t['int_pct']) / 100
    nold = t['ld_exempt'].split(',')
    owed = paid = late = unpd = sh = ldb = intr = D0
    for f in FUNDS:
        o = D0
        for c, h in hrs.items():
            o += rnd(h * rate(rt, f, c, wm))
        p = sorted(py.get((er, wm, f), []))
        ot = sum((a for d, a in p if d <= gd), D0)
        short = max(o - ot, D0)
        bal = short
        i = D0
        for d, a in p:
            if d <= gd or bal <= 0:
                continue
            x = min(a, bal)
            # interest runs from the due date, not the grace date
            i += x * ip * (d - dd).days / 365
            bal -= x
            late += x
        i += bal * ip * (asof - dd).days / 365
        owed += o
        paid += ot
        unpd += bal
        sh += short
        if f not in nold:
            ldb += short
        intr += rnd(i)
    if sh == 0 or sh < Decimal(cfg['limits']['tolerance']):
        return None
    ld = D0
    if ldb > 0 and hold != 'P':
        ld = max(rnd(ldb * lp), Decimal(t['ld_min']))
    return {'ERNO': er, 'WM': wm, 'DUE': dd, 'GRACE': gd,
            'OWED': owed, 'PAID': paid, 'LATE': late, 'UNPAID': unpd,
            'LDBASE': ldb, 'LD': ld, 'INT': intr, 'TOTAL': unpd + ld + intr,
            'DAYS': (asof - dd).days, 'HOLD': hold}


COLS = ['ERNO', 'NAME', 'WM', 'DUE', 'GRACE', 'OWED', 'PAID', 'LATE',
        'UNPAID', 'LDBASE', 'LD', 'INT', 'TOTAL', 'DAYS', 'HOLD']
MONEY = ('OWED', 'PAID', 'LATE', 'UNPAID', 'LDBASE', 'LD', 'INT',
         'TOTAL')


def write_assess(p, out, er):
    with open(p, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for r in out:
            d = dict(r, NAME=er[r['ERNO']]['NAME'],
                     DUE=r['DUE'].strftime('%m/%d/%Y'),
                     GRACE=r['GRACE'].strftime('%m/%d/%Y'))
            for c in MONEY:
                d[c] = '%.2f' % d[c]
            w.writerow([d[c] for c in COLS])


def amt(x, n):
    return str(int(x * 100)).zfill(n)


def txt(s, n):
    return s.strip().upper()[:n].ljust(n)


def ckd(s):
    t = 0
    for i, ch in enumerate(reversed(s)):
        n = int(ch)
        if i % 2 == 0:
            n *= 2
            if n > 9:
                n -= 9
        t += n
    return str((10 - t % 10) % 10)


def write_ltr(p, out, er, asof):
    g = {}
    for r in out:
        g.setdefault(r['ERNO'], []).append(r)
    rec = ['H' + 'DELQ' + 'BCFC' + asof.strftime('%Y%m%d')]
    nn = nd = 0
    tot = held = D0
    for no in sorted(g):
        ms = g[no]
        if er[no]['HOLD']:
            held += sum(r['TOTAL'] for r in ms)
            continue
        od = [r['DUE'] for r in ms if r['UNPAID'] > 0]
        if not od:
            lc = 'D'
        else:
            n = (asof - min(od)).days
            lc = 'A' if n <= 30 else 'B' if n <= 60 else 'C'
        e = er[no]
        ac = PFX + no
        ac += ckd(ac)
        t = sum(r['TOTAL'] for r in ms)
        tot += t
        rec.append('N' + ac + lc + txt(e['NAME'], 35) + txt(e['ADDR'], 30)
                   + txt(e['CITY'], 20) + txt(e['ST'], 2)
                   + txt(e['ZIP'].replace('-', ''), 9) + str(len(ms)).zfill(2)
                   + amt(sum(r['UNPAID'] for r in ms), 11)
                   + amt(sum(r['LD'] for r in ms), 11)
                   + amt(sum(r['INT'] for r in ms), 11) + amt(t, 11))
        nn += 1
        for r in ms:
            rec.append('D' + ac + r['WM'].replace('-', '')
                       + r['DUE'].strftime('%Y%m%d') + amt(r['UNPAID'], 11)
                       + amt(r['LD'], 11) + amt(r['INT'], 11)
                       + amt(r['TOTAL'], 11))
            nd += 1
    rec.append('T' + str(nn).zfill(6) + str(nd).zfill(6) + amt(tot, 13))
    # 120 byte records
    with open(p, 'w', newline='') as f:
        for s in rec:
            f.write(s.ljust(RL) + '\r\n')
    return nn, tot, held


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', default='delq.ini')
    ap.add_argument('--asof')
    a = ap.parse_args()
    cfg = load_cfg(a.config)
    # run on the 26th or later
    asof = pd(a.asof) if a.asof else date.today()
    hol = load_hol(cfg)
    if str(asof.year) not in cfg['holidays']:
        warn('DELQ-W04 no holidays in config for %d' % asof.year)
    fl = cfg['files']
    er = load_er(fl['employers'])
    hrs = load_hrs(fl['hours'])
    py = load_pay(fl['payments'])
    rt = load_rates(fl['rates'])
    for k in sorted(set(k[:2] for k in py) - set(hrs)):
        warn('DELQ-W02 payment with no report: %s %s' % k)
    out = []
    for k in sorted(hrs):
        if k[0] not in er:
            warn('DELQ-W01 employer not on file, report skipped: %s %s' % k)
            continue
        r = assess(k, er[k[0]]['HOLD'], hrs[k][1], py, rt, cfg, hol, asof)
        if r:
            out.append(r)
    write_assess(fl['assess'], out, er)
    nn, lt, held = write_ltr(fl['letters'], out, er, asof)
    lg = ['DELQ %s  as of %s' % (VER, asof.strftime('%m/%d/%Y')),
          'employers read    %8d' % len(er),
          'reports read      %8d' % len(hrs),
          'months assessed   %8d' % len(out),
          'letters written   %8d' % nn]
    for c in ('UNPAID', 'LD', 'INT', 'TOTAL'):
        lg.append('%-8s %17.2f' % (c, sum(r[c] for r in out)))
    lg.append('%-8s %17.2f' % ('LETTERS', lt))
    lg.append('%-8s %17.2f' % ('HELD', held))
    lg += WARN
    rc = 4 if WARN else 0
    if lt + held != sum(r['TOTAL'] for r in out):
        lg.append('DELQ-E08 letter file does not balance to assessments')
        rc = 8
    lg.append('return code %d' % rc)
    with open(fl['log'], 'w') as f:
        f.write('\n'.join(lg) + '\n')
    print('\n'.join(lg))
    return rc


if __name__ == '__main__':
    sys.exit(main())
