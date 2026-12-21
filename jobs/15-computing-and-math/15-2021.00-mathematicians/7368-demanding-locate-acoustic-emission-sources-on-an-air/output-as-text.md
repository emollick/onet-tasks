# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## aeloc/aeloc.py

[Open the file](output/aeloc/aeloc.py) · Python code, 45 KB

```
#!/usr/bin/env python3
"""
aeloc.py - acoustic emission source location on horizontal tanks with dished heads.

    python aeloc.py V1104.ini            full run: breaks, sensor check, test file, groups, map
    python aeloc.py V1104.ini --breaks   lead breaks and sensor check only (use before pressurizing)

Needs Python 3.8 or later with numpy, scipy, matplotlib. No internet. See README.txt.

How it works
  1. The OD surface of the tank (shell, straight flange, curved heads, holes cut for nozzles)
     is covered with points about 1 in apart and joined into a net. The shortest path through the
     net from each sensor to every point is the distance the wave really has to travel: around the
     back of the shell, up over a head, and around the edge of a manway hole.
  2. A plate carries two waves, a fast weak one and a slow strong one. Either can be the one that
     trips the threshold. Each hit is allowed to be either wave; nothing has to be decided ahead.
  3. For each event every point on the tank is scored on arrival times, on which sensors did and
     did not hear it, and on rise time. The best point is the fix, and the spread of points that fit
     nearly as well is the fix radius.
"""
import sys, os, re, csv, time, configparser
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra, connected_components

ZN = {'shell': 0, 'west': 1, 'east': 2}
ZNAME = ['shell', 'west head', 'east head']


# ----------------------------------------------------------------------------- settings
def num(s):
    return float(s.strip())


def clock_s(s):
    h, m, sec = s.split(':')
    return int(h) * 3600 + int(m) * 60 + float(sec)


def clock_str(s):
    s = s % 86400
    return '%02d:%02d:%06.3f' % (s // 3600, s % 3600 // 60, s % 60)


class Config:
    def __init__(self, fn):
        cp = configparser.ConfigParser(inline_comment_prefixes=('#',), delimiters=('=',), strict=True)
        cp.optionxform = str
        if not cp.read(fn):
            sys.exit('Cannot open settings file %s' % fn)
        self.cp = cp
        self.dir = os.path.dirname(os.path.abspath(fn))
        f = cp['files']
        self.files = {k: self.path(f[k]) for k in ('breaks_pre', 'breaks_post', 'test') if f.get(k, '').strip()}
        for k, p in self.files.items():
            if not os.path.exists(p):
                sys.exit('File not found for "%s" in [files]: %s' % (k, p))
        self.out = self.path(f.get('output', 'results'))
        v = cp['vessel']
        self.title = v.get('title', os.path.basename(fn))
        self.OD = num(v['od'])
        self.L = num(v['length'])
        self.R = self.OD / 2
        self.C = np.pi * self.OD
        self.SF = num(v.get('straight_flange', '0'))
        self.headspec = {1: v.get('head_west', v.get('head', 'ellipsoidal 2')),
                         2: v.get('head_east', v.get('head', 'ellipsoidal 2'))}
        self.psi_per_volt = num(v.get('psi_per_volt', '1'))
        self.prior_max = num(v['prior_max_psi']) if v.get('prior_max_psi') else None
        self.holes = []
        for k, s in self.items('holes'):
            p = s.split()
            self.holes.append((k, num(p[0]), num(p[1]) / 360 * self.C, num(p[2]) / 2))
        # sensors: one or more positions per channel, each with a time span in the TEST file
        self.sens = []
        for k, s in self.items('sensors'):
            p = s.split()
            ch = int(re.match(r'\d+', k).group())
            lo, hi = -np.inf, np.inf
            if 'from' in p:
                lo = num(p[p.index('from') + 1])
            if 'until' in p:
                hi = num(p[p.index('until') + 1])
            z, a, b = self.place(p)
            self.sens.append(dict(key=k, ch=ch, zone=z, a=a, arc=b, lo=lo, hi=hi))
        self.breaks = {k: self.read_breaks(k) for k in ('breaks_pre', 'breaks_post', 'breaks_test')}
        self.names = [(k,) + self.place(s.split()) for k, s in self.items('names')]
        self.patches = [(k,) + self.place(s.split()) for k, s in self.items('patches')]
        o = cp['options'] if cp.has_section('options') else {}
        g = lambda k, d: num(o.get(k, str(d)))
        self.vfast, self.vslow = g('fast_wave', .2), g('slow_wave', .125)
        self.min_hits = int(g('min_hits', 4))
        self.spacing = g('grid', 1.0)
        self.link = g('group_gap', 6.0)
        self.min_group = int(g('group_min', 8))
        self.noise_ch, self.noise_us = int(g('noise_channels', 6)), g('noise_us', 5)

    def path(self, p):
        p = p.strip()
        return p if os.path.isabs(p) else os.path.join(self.dir, p)

    def items(self, sec):
        return list(self.cp[sec].items()) if self.cp.has_section(sec) else []

    def place(self, p):
        """'shell X ARC' or 'west UP ARC' or 'east UP ARC'"""
        if p[0].lower() not in ZN:
            sys.exit('Expected shell, west or east, got: %s' % ' '.join(p))
        return ZN[p[0].lower()], num(p[1]), num(p[2]) % self.C

    def read_breaks(self, sec):
        out = []
        for k, s in self.items(sec):
            p = s.split()
            c = clock_s(p[0])
            if p[1] == 'sensor':      # sensor KEY dX dARC  (dUP dARC on a head)
                m = [q for q in self.sens if q['key'] == p[2]]
                if not m:
                    sys.exit('[%s] %s: no sensor called %s' % (sec, k, p[2]))
                out.append(dict(name=k, clock=c, zone=m[0]['zone'], a=m[0]['a'] + num(p[3]),
                                arc=(m[0]['arc'] + num(p[4])) % self.C, own=m[0]['ch']))
            else:
                z, a, b = self.place(p[1:])
                out.append(dict(name=k, clock=c, zone=z, a=a, arc=b, own=0))
        return out

    def warn_layout(self):
        for q in self.sens:
            if q['zone'] == 0 and not 0 <= q['a'] <= self.L:
                sys.exit('Sensor %s: X = %g is off the shell' % (q['key'], q['a']))


# ----------------------------------------------------------------------------- hit files
def read_hits(fn):
    """Returns hits [time s, channel, rise, counts, energy, duration, amp, para1] and header info."""
    rows, info = [], dict(start=0.0, pdt=200.0)
    for line in open(fn, errors='replace'):
        p = line.split()
        if len(p) == 9 and p[0].isdigit() and re.fullmatch(r'\d+\.\d+', p[1]):
            rows.append([float(x) for x in p[1:]])
        elif line.startswith('TEST START'):
            info['start'] = clock_s(p[-1])
        elif line.startswith('TIMING'):
            m = re.search(r'PDT\s+(\d+)', line)
            info['pdt'] = float(m.group(1)) if m else 200.0
        elif 'END OF LISTING' in line:
            m = re.search(r'(\d+) HITS', line)
            if m and int(m.group(1)) != len(rows):
                print('WARNING %s: footer says %s hits, read %d' % (os.path.basename(fn), m.group(1), len(rows)))
    if not rows:
        sys.exit('No hits read from %s' % fn)
    h = np.array(rows)
    return h[np.argsort(h[:, 0], kind='stable')], info


# ----------------------------------------------------------------------------- tank surface
class Head:
    """Profile of a head of revolution: radius and height against distance from the tangent line."""
    def __init__(self, spec, R, SF):
        p = spec.lower().split()
        if p[0].startswith('ell'):                           # ellipsoidal RATIO
            ratio = num(p[1]) if len(p) > 1 else 2.0
            u = np.linspace(0, np.pi / 2, 4001)
            r, z = R * np.cos(u), R / ratio * np.sin(u)
        elif p[0].startswith('hem'):
            u = np.linspace(0, np.pi / 2, 4001)
            r, z = R * np.cos(u), R * np.sin(u)
        elif p[0].startswith('tor'):                         # torispherical CROWN_RADIUS KNUCKLE_RADIUS
            Rc, rk = num(p[1]), num(p[2])
            c = R - rk
            if not (rk < R < Rc or np.isclose(R, Rc)) or Rc - rk <= c:
                sys.exit('Head "%s" does not fit a %.2f in radius shell' % (spec, R))
            ang = np.arccos(c / (Rc - rk))                   # where the knuckle meets the crown
            u = np.linspace(0, ang, 1500)
            r1, z1 = c + rk * np.cos(u), rk * np.sin(u)
            zc = -np.sqrt((Rc - rk) ** 2 - c ** 2)
            w = np.linspace(ang, np.pi / 2, 2500)
            r, z = np.r_[r1, Rc * np.cos(w[1:])], np.r_[z1, zc + Rc * np.sin(w[1:])]
        else:
            sys.exit('Head type "%s" not known. Use ellipsoidal, torispherical or hemispherical.' % spec)
        self.R, self.SF = R, SF
        self.s = np.r_[0, np.cumsum(np.hypot(np.diff(r), np.diff(z)))]
        self.r, self.z = np.maximum(r, 0), z
        self.top = SF + self.s[-1]                           # UP at the center of the head
        self.slope = np.arctan2(np.gradient(self.z, self.s), -np.gradient(self.r, self.s))

    def rz(self, up):
        s = np.asarray(up, float) - self.SF
        return (np.where(s < 0, self.R, np.interp(s, self.s, self.r)),
                np.where(s < 0, s + self.SF, self.SF + np.interp(s, self.s, self.z)))

    def lean(self, up):                                      # angle of the surface normal toward the end
        s = np.asarray(up, float) - self.SF
        return np.where(s < 0, 0, np.pi / 2 - np.interp(s, self.s, self.slope))


class Tank:
    """Net of points over the whole outside surface, with wave path lengths along it."""
    def __init__(self, cfg, extra):
        self.c = cfg
        self.heads = {z: Head(cfg.headspec[z], cfg.R, cfg.SF) for z in (1, 2)}
        area = cfg.C * (cfg.L + self.heads[1].top + self.heads[2].top)
        self.h = h = max(cfg.spacing, np.sqrt(area / 90000))
        P = [np.array(extra, float).reshape(-1, 3)]
        n = round(cfg.C / h)
        x, a = np.meshgrid(np.linspace(0, cfg.L, round(cfg.L / h) + 1), np.arange(n) * cfg.C / n, indexing='ij')
        P.append(np.c_[np.zeros(x.size), x.ravel(), a.ravel()])
        for z in (1, 2):
            top = self.heads[z].top
            for up in np.r_[np.arange(h, top - .3 * h, h), top]:
                m = max(1, round(2 * np.pi * float(self.heads[z].rz(up)[0]) / h))
                P.append(np.c_[np.full(m, z), np.full(m, up), np.arange(m) * cfg.C / m])
        for _, hx, ha, hr in cfg.holes:                       # rim points so a wave can hug the edge
            m = max(12, round(4 * np.pi * hr / h))
            t = np.arange(m) * 2 * np.pi / m
            P.append(np.c_[np.zeros(m), hx + 1.0005 * hr * np.cos(t), (ha + 1.0005 * hr * np.sin(t)) % cfg.C])
        self.nx = len(P[0])
        P = np.vstack(P)
        keep = np.ones(len(P), bool)
        for _, hx, ha, hr in cfg.holes:
            keep &= ~((P[:, 0] == 0) & (np.hypot(P[:, 1] - hx, self.wrap(P[:, 2] - ha)) < hr))
        if not keep[:self.nx].all():
            sys.exit('A sensor, break or name is placed inside a nozzle hole: %s' % P[:self.nx][~keep[:self.nx]])
        self.P = P[keep]
        self.X, self.N = self.xyz(self.P)
        self.tree = cKDTree(self.X)
        self.graph = self.net(6.5 * h)
        self.free = np.arange(len(self.P)) >= self.nx         # net points proper

    def wrap(self, d):
        C = self.c.C
        return (d + C / 2) % C - C / 2

    def xyz(self, P):
        P = np.atleast_2d(P)
        th = P[:, 2] / self.c.R
        r, x, lean = np.full(len(P), self.c.R), P[:, 1].astype(float), np.zeros(len(P))
        for z, sg, x0 in ((1, -1, 0), (2, 1, self.c.L)):
            k = P[:, 0] == z
            if k.any():
                rr, zz = self.heads[z].rz(P[k, 1])
                r[k], x[k], lean[k] = rr, x0 + sg * zz, sg * self.heads[z].lean(P[k, 1])
        X = np.c_[x, r * np.sin(th), r * np.cos(th)]
        N = np.c_[np.sin(lean), np.cos(lean) * np.sin(th), np.cos(lean) * np.cos(th)]
        return X, N

    def net(self, reach):
        ij = self.tree.query_pairs(reach, output_type='ndarray')
        i, j = ij[:, 0], ij[:, 1]
        d = np.linalg.norm(self.X[i] - self.X[j], axis=1)
        d *= 1 + ((self.N[i] - self.N[j]) ** 2).sum(1) / 24   # chord to arc
        ok = np.ones(len(d), bool)
        P = self.P
        for _, hx, ha, hr in self.c.holes:                    # no links across a hole
            near = (P[:, 0] == 0) & (np.hypot(P[:, 1] - hx, self.wrap(P[:, 2] - ha)) < hr + reach)
            k = np.where(near[i] & near[j])[0]
            x1, y1 = P[i[k], 1] - hx, self.wrap(P[i[k], 2] - ha)
            dx, dy = P[j[k], 1] - hx - x1, self.wrap(P[j[k], 2] - ha) - y1
            t = np.clip(-(x1 * dx + y1 * dy) / (dx * dx + dy * dy + 1e-12), 0, 1)
            ok[k] &= np.hypot(x1 + t * dx, y1 + t * dy) >= .985 * hr
        n = len(P)
        return csr_matrix((d[ok].astype(np.float32), (i[ok], j[ok])), shape=(n, n))

    def paths(self, idx):
        return dijkstra(self.graph, directed=False, indices=idx).astype(np.float32)


# ----------------------------------------------------------------------------- locating
class Locator:
    def __init__(self, tank, D, pdt, vf, vs):
        self.t, self.pdt = tank, pdt
        self.set_speed(vf, vs)
        self.D = D[:, tank.free]                              # sensor position x net point
        self.P, self.X = tank.P[tank.free], tank.X[tank.free]
        self.tree = cKDTree(self.X)
        rng, left, coarse = np.random.default_rng(1), np.ones(len(self.P), bool), []
        for i in rng.permutation(len(self.P)):
            if left[i]:
                coarse.append(i)
                left[self.tree.query_ball_point(self.X[i], 2.5 * tank.h)] = False
        self.coarse = np.array(coarse)
        self.ranges = np.arange(20, np.nanmax(D[np.isfinite(D)]) + 60, 15)

    def set_speed(self, vf, vs):
        self.vf, self.vs = vf, vs

    # timing scatter in microseconds, from the V-1104 breaks; grows with distance
    @staticmethod
    def sf(d):
        return 6 + .015 * d

    @staticmethod
    def ss(d):
        return 7 + .04 * d

    def score(self, use, t, rise, dur, quiet, k):
        """Log score and origin time at net points k. use: rows of D that were hit, quiet: rows not hit."""
        D = self.D[np.ix_(use, k)]
        sf, ss = self.sf(D), self.ss(D)
        lag = D * (1 / self.vs - 1 / self.vf)
        # Rise time. If the fast wave trips the channel and the slow one peaks within PDT, rise time is
        # the lag between them. Long scraping or hissing hits (friction, air) carry no such information.
        short = (dur < 600) | (rise < 60)
        r = rise[:, None]
        g = lambda m, s: np.exp(-.5 * ((r - m) / s) ** 2) / s
        pf = np.where(lag < self.pdt - 10, .88, np.where(lag < self.pdt + 10, .5, .02))
        rf = pf * g(30 + lag, 15) + (1 - pf) * g(27, 10) + 3e-4
        rs = .95 * g(31, 11) + 3e-4
        rf, rs = np.where(short[:, None], rf, 5e-3), np.where(short[:, None], rs, 5e-3)
        wf, ws = np.log(.5 * rf / sf), np.log(.5 * rs / ss)
        tf, tsl = t[:, None] - D / self.vf, t[:, None] - D / self.vs
        best, t0 = np.full(len(k), -1e9), np.zeros(len(k))
        floor = np.log(2e-7)                                  # a hit that belongs to something else
        for c in np.concatenate([tf, tsl]):
            a, b = wf - .5 * ((tf - c) / sf) ** 2, ws - .5 * ((tsl - c) / ss) ** 2
            s = np.logaddexp(np.logaddexp(a, b), floor).sum(0)
            m = s > best
            best[m], t0[m] = s[m], c[m]
        # Which sensors heard it. One unknown loudness per event, sets a hearing range.
        Q = self.D[np.ix_(quiet, k)]
        aud = np.full(len(k), -1e9)
        for R in self.ranges:
            s = -np.logaddexp(0, (D - R) / 18).sum(0)
            if len(quiet):
                s = s - np.logaddexp(0, (R - Q) / 18).sum(0)
            aud = np.maximum(aud, s)
        return best + aud, t0

    def locate(self, use, t, rise, dur, quiet):
        L, _ = self.score(use, t, rise, dur, quiet, self.coarse)
        top = self.coarse[L > L.max() - 8]
        k = np.unique(np.concatenate(self.tree.query_ball_point(self.X[top], 3.8 * self.t.h))).astype(int)
        L, t0 = self.score(use, t, rise, dur, quiet, k)
        b = int(np.argmax(L))
        p = np.exp(L - L[b])
        p /= p.sum()
        # fix = weighted center of the good points next to the best one
        near = np.linalg.norm(self.X[k] - self.X[k[b]], axis=1) < 4 * self.t.h
        near &= self.P[k, 0] == self.P[k[b], 0]
        w = p[near] / p[near].sum()
        q = self.P[k[b]].copy()
        q[1] = (w * self.P[k[near], 1]).sum()
        q[2] = (q[2] + (w * self.t.wrap(self.P[k[near], 2] - q[2])).sum()) % self.t.c.C
        x = self.t.xyz(q)[0][0]
        r = np.linalg.norm(self.X[k] - x, axis=1)
        o = np.argsort(r)
        r90 = float(np.interp(.9, np.cumsum(p[o]), r[o]))
        d = self.D[use, k[b]]
        ef, es = t - t0[b] - d / self.vf, t - t0[b] - d / self.vs
        slow = abs(es) / self.ss(d) < abs(ef) / self.sf(d)
        res = np.where(slow, es, ef)
        fit = abs(res) < 4 * np.where(slow, self.ss(d), self.sf(d))
        rms = float(np.sqrt((res[fit] ** 2).mean())) if fit.any() else np.nan
        return dict(zone=int(q[0]), a=q[1], arc=q[2], xyz=x, r90=max(r90, 1.0), used=int(fit.sum()), rms=rms,
                    t0=t0[b], slow=slow, best=k[b], area=(k, L))


def grade(r):
    return 'A' if r <= 3 else 'B' if r <= 6 else 'C'


def first_hits(h):
    h = h[np.argsort(h[:, 0], kind='stable')]
    _, i = np.unique(h[:, 1], return_index=True)
    return h[np.sort(i)]


def split_bursts(h, window):
    """Group hits: an event opens on a hit and stays open for the longest travel time on the tank."""
    t, out, i = h[:, 0], [], 0
    while i < len(t):
        j = int(np.searchsorted(t, t[i] + window))
        out.append(h[i:j])
        i = j
    return out


def drop_noise(h, nch, us):
    """Hits on many channels within a few microseconds cannot be a wave in steel: electrical noise."""
    t, bad, i, n = h[:, 0], np.zeros(len(h), bool), 0, 0
    while i < len(t):
        j = int(np.searchsorted(t, t[i] + us * 1e-6, side='right'))
        if len(set(h[i:j, 1])) >= nch:
            bad[i:j] = True
            n += 1
        i = j
    return h[~bad], n, int(bad.sum())


# ----------------------------------------------------------------------------- the job
class Job:
    def __init__(self, cfg):
        self.c = cfg
        os.makedirs(cfg.out, exist_ok=True)
        self.log = open(os.path.join(cfg.out, 'report.txt'), 'w')
        self.say('%s\nsettings: %s' % (cfg.title, sys.argv[1]))
        cfg.warn_layout()
        self.nch = len(set(s['ch'] for s in cfg.sens))
        pts = [(s['zone'], s['a'], s['arc']) for s in cfg.sens]
        self.ns = len(pts)
        self.brk = []
        for sec in ('breaks_pre', 'breaks_post', 'breaks_test'):
            for b in cfg.breaks[sec]:
                b['row'] = len(pts)
                pts.append((b['zone'], b['a'], b['arc']))
        t = time.time()
        self.tank = Tank(cfg, pts)
        self.Dall = self.tank.paths(np.arange(len(pts)))
        self.D = self.Dall[:self.ns]
        self.loc = Locator(self.tank, self.D, 200., cfg.vfast, cfg.vslow)
        for z in (1, 2):
            self.say('%-9s: %s, center of head is at UP = %.1f in' %
                     (ZNAME[z], cfg.headspec[z], self.tank.heads[z].top))
        self.say('wrap %.2f in, net of %d points %.2f in apart, built in %.0f s\n' %
                 (cfg.C, len(self.tank.P), self.tank.h, time.time() - t))
        self.window = np.nanmax(self.D[:, self.tank.free][np.isfinite(self.D[:, self.tank.free])]) / .125 * 1e-6

    def say(self, s=''):
        print(s, flush=True)
        self.log.write(s + '\n')
        self.log.flush()

    def rows(self, ch, when):
        """Sensor position in use for each channel at a time in the test file (None: before, inf: after)."""
        out = []
        for c in ch:
            m = [i for i, s in enumerate(self.c.sens) if s['ch'] == c and s['lo'] <= when <= s['hi']]
            out.append(m[0] if m else -1)

… (the rest is in the original file)
```

## aeloc/data\_V1104/V1104\_plb\_post.txt

[Open the file](output/aeloc/data_V1104/V1104_plb_post.txt) · text, 32 KB

```
KAT AE DATA LISTING                          ASCII EXPORT  REV 4.2
FILE      : V1104_20261205_PLB2
TEST START: 12/05/2026 11:06:05
THRESHOLD : 40 dB (FIXED) ALL CH     PREAMP: 40 dB    FILTER: 100-200 kHz
TIMING    : PDT 200 us   HDT 800 us   HLT 1000 us
SENSOR    : R15 (150 kHz)  CH 1-12
PARAM 1   : PRESSURE XDCR 0-10 V = 0-200 psig
NOTE      : POST-TEST LEAD BREAKS
  ID        SSSSSSSS.mmmuuun CH   RISE  COUN   ENER  DURATION AMP    PARA1
   1           27.4746304    2     36   671  54169      5402  89    6.096
   1           27.4749676   11    228    69    596       432  69    6.095
   1           27.4750627    1     16    21     24       343  44    6.089
   1           27.4750686    3     21    10     11       133  47    6.094
   1           27.4750944    5     24    11     11       187  44    6.096
   1           27.4751149    6     25     6      8       106  48    6.096
   1           27.4752969    7     22    13     13       247  43    6.092
   1           27.4753334    4     29     3      2        55  41    6.092
   1           27.4755547    8     31     7      6       114  41    6.093
   1           27.4760208    9     31    44    110       509  57    6.092
   1           27.4763190   10     36    13     24       172  51    6.093
   1           27.4805686   11     12    21     28       264  49    6.096
   1           35.8257584    3     17    11     10       240  41    6.090
   1           37.6213067    2     45   272  11257      1870  84    6.091
   1           37.6216477   11    228   189   1576      1364  69    6.088
   1           37.6217366    1     33     7      7       113  45    6.091
   1           37.6217387    3     20     7     11       122  46    6.090
   1           37.6217907    6     21    21     20       226  49    6.090
   1           37.6219697    7     15    19     11       261  43    6.093
   1           37.6220030    4     27     5      3        84  41    6.092
   1           37.6220243    5     42    19     92       201  61    6.090
   1           37.6227033    8     21    72    144       648  55    6.087
   1           37.6227052    9     33    37     60       406  53    6.092
   1           37.6229874   10     44    26     43       277  53    6.092
   1           37.6250759    5     81     7      8       126  44    6.094
   1           44.5521246    2     53   755  55671      4521  90    6.088
   1           44.5524562   11    206   159   1595      1021  70    6.091
   1           44.5525525    3     21     9      9       131  44    6.092
   1           44.5525624    1     19     4      3        90  41    6.089
   1           44.5525967    5     31    17     13       230  43    6.090
   1           44.5526092    6     35     7      7       109  47    6.085
   1           44.5530390    8     28    13      7       184  42    6.091
   1           44.5531349    7     31    75    241       712  58    6.086
   1           44.5531953    4     32    51    153       406  59    6.090
   1           44.5535083    9     31    26     64       279  56    6.087
   1           44.5538191   10     21    32     57       416  52    6.087
   1           44.5576261   11     35     7      8        84  51    6.089
   1           44.5595074    2     32    32    275       257  67    6.088
   1           57.9647840    7     63    13     10       186  43    6.088
   1           77.9256559    4     57   368  12027      3178  80    6.081
   1           77.9259079    7    185   148    994       949  70    6.080
   1           77.9260917    1     21     8      8       125  44    6.079
   1           77.9261396   10     30     5      5        75  43    6.080
   1           77.9261904    6     20     5      3        92  41    6.083
   1           77.9262032    3     20    12     12       203  44    6.081
   1           77.9262428    8     21     4      6        67  46    6.083
   1           77.9263646    2     26    12     13       216  43    6.080
   1           77.9265165    5     32    18     43       208  53    6.080
   1           77.9267832    9     29    44    113       415  56    6.080
   1           77.9270059   11     26    14     23       168  50    6.083
   1           77.9299599    7     63     4      5        63  48    6.077
   1           86.8443862    4     40   416  17099      2582  85    6.077
   1           86.8446246    7    182   160   1753      1181  71    6.074
   1           86.8448195    1     33    13     12       202  45    6.075
   1           86.8448769   10     29     5      5        77  43    6.081
   1           86.8448980    6     20    15     22       175  49    6.078
   1           86.8449199    3     27     6      8       122  43    6.080
   1           86.8449634    8     17    15     16       252  46    6.075
   1           86.8450826    2     25     7      6       118  42    6.074
   1           86.8451157    9     17     4      3       100  40    6.079
   1           86.8452379    5     26    44    153       378  60    6.081
   1           86.8457149   11     23    62    125       559  56    6.075
   1           86.8498539    4     33    33     98       234  62    6.079
   1           86.8502753    5     73    14      9       265  40    6.079
   1           96.3450591    4     47   530  21935      3411  83    6.074
   1           96.3452959    7    162   169   1622      1094  72    6.076
   1           96.3454813    1     36    19     19       196  50    6.075
   1           96.3455384   10     25    21     35       231  54    6.079
   1           96.3455794    6     20    37     70       322  56    6.075
   1           96.3455870    3     16    11     16       129  50    6.075
   1           96.3456121    5     22    10     11       125  47    6.074
   1           96.3456336    8     18    17     43       228  53    6.078
   1           96.3457517    2     23    23     37       260  50    6.082
   1           96.3457905    9     34    19     28       295  47    6.074
   1           96.3459281   11     23     4      3        70  41    6.080
   1           96.3524390    4     63    40    172       283  65    6.075
   1          118.5247060    4      9     9      6       206  40    6.071
   1          134.7702176    5     61   645  35472      4670  86    6.067
   1          134.7704447    6    172   224   3890      1973  74    6.068
   1          134.7706735    2     21    16     15       193  45    6.071
   1          134.7706962    9     22     8      8       143  42    6.070
   1          134.7706995    8     35    23     22       301  46    6.068
   1          134.7710026    7     19    56    218       481  63    6.068
   1          134.7710078   10     26     2      2        52  40    6.067
   1          134.7710688    4     35    18     50       197  55    6.066
   1          134.7712075    3     40    41    161       453  59    6.067
   1          134.7712195    1     38    45    173       496  59    6.067
   1          134.7713827   11     28    29     72       269  57    6.067
   1          134.7756436    1     73     6      3       106  40    6.066
   1          134.7756648    6     14    23     65       297  53    6.067
   1          145.4107757    5     52   510  33244      4083  88    6.064
   1          145.4109937    6    172   332   3997      2287  74    6.062
   1          145.4112319    2     24    15     14       197  44    6.065
   1          145.4112526    9     34     9      7       177  42    6.061
   1          145.4115172    8     25    46    312       444  63    6.067
   1          145.4115445    7     35   110    470       857  61    6.064
   1          145.4115656   10     34     5      5        94  43    6.062
   1          145.4116381    4     21    18     53       209  56    6.065
   1          145.4117625    3     31    86    236       809  59    6.065
   1          145.4117672    1     40    50    169       410  59    6.064
   1          145.4119430   11     20    35    112       396  56    6.062
   1          145.4150640    1     79    11      7       236  40    6.062
   1          145.4162097    8     70     4      2        70  40    6.064
   1          145.4187750    5     25    19    250       173  71    6.061
   1          150.4107789    5     56   685  39827      5510  84    6.061
   1          150.4109965    6    154   193   2377      1232  74    6.065
   1          150.4112343    2     33    11     13       131  49    6.066
   1          150.4112549    8     35    17     25       228  47    6.063
   1          150.4112651    9     27    10     12       198  43    6.065
   1          150.4112822    7     21    17     15       214  45    6.066
   1          150.4114232    3     35     9      6       145  42    6.064
   1          150.4116393    4     23    21     29       199  53    6.063
   1          150.4117605    1     31    53    181       429  59    6.063
   1          150.4119368   11     22    20     62       219  56    6.062
   1          150.4119875   10     39    32     84       327  58    6.064
   1          150.4168865    6     23    14     28       131  53    6.063
   1          150.4191289    5     43     6     22        55  61    6.064
   1          195.8145229    6     52   277  24045      1920  90    6.054
   1          195.8147518    5    174    94    571       703  66    6.050
   1          195.8147783    7    177    99    663       780  68    6.055
   1          195.8149329    9     27     2      1        53  40    6.045
   1          195.8150449    3     35     5      5        83  44    6.052
   1          195.8150525    4     24     6      3        94  41    6.049
   1          195.8151093   10     24     4      4        74  42    6.054
   1          195.8153315    1     36     6      4       110  40    6.051
   1          195.8153453    2     45    81    308       617  61    6.054
   1          195.8154703    8     36    60    287       539  61    6.052
   1          195.8156839   11     22    30     91       350  55    6.052
   1          195.8186144    7     40     2      2        40  44    6.046
   1          195.8201804    8     12     3      2        62  40    6.048
   1          195.8209611    2     29     7      6       133  40    6.053
   1          203.5123100    6     47   281  14052      1921  87    6.049
   1          203.5125398    5    169   214   1900      1775  70    6.046
   1          203.5125640    7    192    82    646       676  69    6.052
   1          203.5127240    9     14    11      8       183  43    6.046
   1          203.5128301    3     27    10     13       151  45    6.051
   1          203.5128468    2     17     5      5        89  42    6.048
   1          203.5128985   10     19     4      3        73  41    6.049
   1          203.5129365    8     16     4      2        70  40    6.047
   1          203.5130680   11     34     5      5       107  41    6.049
   1          203.5131228    4     33    79    187       594  60    6.050
   1          203.5135456    1     20    22     29       239  52    6.050
   1          203.5188169    4     43     2      1        43  40    6.049
   1          205.3318141    3     59    15     11       212  42    6.051
   1          212.9672822    6     60   637  54033      4645  89    6.048
   1          212.9675059    5    167   142   1411       871  71    6.050
   1          212.9675380    7    168    90    601       557  68    6.045
   1          212.9676817    9     23    18     21       203  49    6.047
   1          212.9678052    4     15     2      3        48  44    6.047
   1          212.9678062    3     26     9      7       141  41    6.049
   1          212.9678213    2     18    11     10       164  45    6.045
   1          212.9678736   10     24     8      7       100  45    6.047
   1          212.9679147    8     23     5      5       102  41    6.048
   1          212.9684193   11     44    45    117       475  57    6.046
   1          212.9685257    1     43    50    118       454  57    6.048
   1          212.9709246    5     20     5      8        48  53    6.047
   1          212.9733324    7     26     1      1        26  45    6.047
   1          246.5171139    8     47   562  75456      3824  92    6.040
   1          246.5175388    9     26    20     25       284  47    6.040
   1          246.5175431   10     23    19     26       224  48    6.038
   1          246.5175947    5     17    10     17       118  50    6.037
   1          246.5177080    4     15     8      6       155  40    6.040
   1          246.5177746    6     27    16     11       184  46    6.037
   1          246.5180863    2     16     4      4        91  41    6.037
   1          246.5182896    7     23    17     40       216  54    6.037
   1          246.5186191    1     30    15     18       192  50    6.038
   1          246.5189026    3     22     8     10       101  50    6.038
   1          246.5190892   11     44     3      2        57  40    6.037
   1          254.7598187    8     54  1151 105083      8230  92    6.040
   1          254.7602380    9     24    10      8       141  45    6.040
   1          254.7602384   10     18    10     10       142  46    6.032
   1          254.7602910    5     25    12     10       133  48    6.035
   1          254.7603994    4     31     3      2        63  41    6.035
   1          254.7604820    6     32    11      8       160  43    6.031
   1          254.7607761    2     30    15     17       196  46    6.038
   1          254.7609743    7     39    29     63       296  53    6.035
   1          254.7613047    1     43    24     29       254  51    6.034
   1          254.7615918    3     41    17     25       182  49    6.034
   1          254.7617838   11     30     8      5       127  41    6.035
   1          254.7719425    8     61    31    626       265  76    6.038
   1          258.4848678    5    103     6      5       103  42    6.031
   1          267.1307575    8     50   542  27722      3882  84    6.033
   1          267.1311757   10     28    20     25       260  50    6.027
   1          267.1311858    9     22    10      6       162  41    6.033
   1          267.1312372    5     19     4      4        68  45    6.030
   1          267.1313470    4     17     6      5        95  42    6.031
   1          267.1314242    6     17     6      6        98  44    6.032
   1          267.1315252    7     26     5      3       119  40    6.035
   1          267.1322514    2     21    23     35       248  52    6.034
   1          267.1322604    1     41    22     30       257  50    6.030
   1          267.1325589    3     36     9      7       118  45    6.038
   1          267.1327238   11     24    12     12       144  46    6.034
   1          308.9326915    6     51     3      2        57  40    6.022
   1          315.6806080    9     38   464  36986      3790  87    6.024
   1          315.6810267    8     33    19     29       267  48    6.022
   1          315.6810302   10     15    27     63       319  53    6.019
   1          315.6810740    6     27    19     32       261  48    6.020
   1          315.6810845    5     34    11     19       190  47    6.024
   1          315.6811710    7     19     7      5       129  42    6.021
   1          315.6817465    4     35    46    192       416  60    6.020
   1          315.6820788    2     23    41    124       395  57    6.021
   1          315.6820981    3     31    19     27       177  53    6.020
   1          315.6823998    1     28    17     18       186  49    6.019
   1          315.6824715   11     28     4      4        64  45    6.020
   1          315.6840339    4     16     4      2        86  40    6.018
   1          316.2028953    6     60     4      3        60  43    6.022
   1          321.1085561   10     51     7      5       152  41    6.018
   1          322.4289826    9     40   312  15443      2438  84    6.021
   1          322.4293976    8     29    23     39       209  54    6.017
   1          322.4294127   10     26    16     19       220  48    6.022
   1          322.4294531    6     17    12     14       140  49    6.019
   1          322.4294615    5     28     8      8       114  44    6.020
   1          322.4295460    7     19     6      5        95  42    6.019
   1          322.4297261    4     28     2      2        54  40    6.020
   1          322.4299718    3     33     8      7       157  41    6.021
   1          322.4304524    2     33    22     38       233  52    6.020
   1          322.4307651    1     23     2      2        37  43    6.017
   1          322.4308134   11     40     7      8       111  47    6.020
   1          322.4350213    9     43    34    244       293  67    6.017
   1          327.3544543    5     42     9      8       169  42    6.017
   1          327.7091893    9     54   508  28279      3240  86    6.023
   1          327.7096166    8     16    13     17       150  49    6.018
   1          327.7096270   10     20    15     17       224  46    6.021
   1          327.7096608    6     27     9      8       166  45    6.020
   1          327.7096727    5     34    29     46       337  49    6.018
   1          327.7099277    4     18     2      2        56  41    6.016
   1          327.7100683    7     28    19     34       167  56    6.020
   1          327.7106683    2     30    17     35       170  53    6.014
   1          327.7106830    3     20    19     36       236  51    6.016
   1          327.7109631    1     31    17     30       243  49    6.019
   1          327.7110392   11     35    22     21       283  46    6.018
   1          331.6243027    7    106    12      6       187  41    6.019
   1          355.2570186    2     70     4      3        70  40    6.011
   1          359.9831962   11     39   169   8051      1355  85    6.009
   1          359.9834903    2    209   210   2171      1324  71    6.008
   1          359.9834931    3    191   282   3291      1885  71    6.012
   1          359.9837757    1     33     6      6       107  42    6.011
   1          359.9838801    6     16    18     14       245  44    6.009
   1          359.9843276    7     26     9     22       134  51    6.009
   1          359.9843873    5     42    33     49       323  54    6.015
   1          359.9845528    4     40    28     54       362  52    6.010
   1          359.9849580    9     28    14     11       201  45    6.010
   1          359.9850811   10     28    12     18       191  48    6.011
   1          359.9851147    8     42     7      5       115  42    6.011
   1          367.7590759   11     52   647  37438      4422  87    6.008
   1          367.7593710    3    206   250   2791      1641  72    6.007
   1          367.7593743    2    207   177   4494      1461  76    6.006
   1          367.7597598    6     27     6      7       131  42    6.015
   1          367.7599750    1     30    63    164       517  58    6.008
   1          367.7602184    7     28    31     79       293  56    6.012
   1          367.7602399    5     26    64    127       617  56    6.008
   1          367.7604337    4     31    59    129       590  57    6.008
   1          367.7608313    9     26    33     60       320  54    6.008
   1          367.7609558   10     42    58     82       501  54    6.003
   1          367.7609734    8     39    11     11       108  50    6.010
   1          367.7637075    1     59    12     11       240  40    6.008
   1          372.7639497   11     51   279   9549      1934  83    6.007
   1          372.7642459    2    208   118   1569      1037  72    6.006
   1          372.7642518    3    187   156   1693      1165  70    6.009
   1          372.7645321    1     20     6      5       118  41    6.005

… (the rest is in the original file)
```

## aeloc/data\_V1104/V1104\_plb\_pre.txt

[Open the file](output/aeloc/data_V1104/V1104_plb_pre.txt) · text, 73 KB

```
KAT AE DATA LISTING                          ASCII EXPORT  REV 4.2
FILE      : V1104_20261205_PLB1
TEST START: 12/05/2026 07:52:30
THRESHOLD : 40 dB (FIXED) ALL CH     PREAMP: 40 dB    FILTER: 100-200 kHz
TIMING    : PDT 200 us   HDT 800 us   HLT 1000 us
SENSOR    : R15 (150 kHz)  CH 1-12
PARAM 1   : PRESSURE XDCR 0-10 V = 0-200 psig
NOTE      : PRE-TEST LEAD BREAKS
  ID        SSSSSSSS.mmmuuun CH   RISE  COUN   ENER  DURATION AMP    PARA1
   1           20.3288906    1     50   831  43215      5032  85    2.996
   1           20.3293114    3     32    24     33       294  49    2.994
   1           20.3293125    2     23    23     42       229  53    2.996
   1           20.3293753    4     32     7      8       131  46    2.996
   1           20.3294011   11     23     3      3        64  42    2.992
   1           20.3294897    7     34     4      3        70  41    2.995
   1           20.3295172    5     18    13      7       178  43    2.997
   1           20.3296846    6     26    18     14       288  43    2.998
   1           20.3298626   10     30     7      7       149  41    2.994
   1           20.3298644    8     22     8      6       133  40    2.993
   1           20.3300471    9     24     8      7       164  41    2.997
   1           20.3308097   12     30     8      8       132  44    2.994
   1           20.3367880    1     15    15    109       146  66    2.991
   1           27.6869008    1     49   826  35479      5176  83    2.999
   1           27.6873232    2     18     7     10       125  45    2.993
   1           27.6873304    3     33    10     12       132  47    2.996
   1           27.6873936    4     27     8      5       132  42    2.993
   1           27.6874097   11     29    12     16       205  45    2.995
   1           27.6875285    5     25    10      9       154  42    2.995
   1           27.6878334    7     40    71    240       606  60    2.994
   1           27.6881401    6     38    24     47       270  55    2.994
   1           27.6883879   10     41    18     28       226  51    2.994
   1           27.6884042    8     41    15     17       207  48    2.996
   1           27.6886880    9     25    18     16       232  45    2.993
   1           27.6887785   12     31    11     10       149  47    2.992
   1           34.2957624    1     56   514  27001      4031  85    2.994
   1           34.2961887    2     36     8     11       106  48    2.993
   1           34.2962007    3     33     6      6       114  44    2.993
   1           34.2962573    4     30    15     14       259  42    2.995
   1           34.2962705   11     32     7      5       114  42    2.997
   1           34.2963716    7     24     3      2        54  40    2.996
   1           34.2963908    5     30     8      8       149  44    2.996
   1           34.2970003    6     30    40    132       315  59    2.993
   1           34.2972529    8     27    33     61       288  55    2.996
   1           34.2972610   10     29    24     35       258  51    2.996
   1           34.2975424    9     24    30     49       362  50    2.994
   1           34.2976656   12     32    11     16       139  48    2.995
   1           76.3048545    2     58   658  66461      5625  89    2.996
   1           76.3051927   11    230   127    620       872  66    2.996
   1           76.3052628    5     21    19     30       286  48    2.998
   1           76.3052832    3     27    19     18       218  49    2.993
   1           76.3052890    1     23     9      8       128  45    2.994
   1           76.3053333    6     20    22     26       268  47    2.996
   1           76.3058686    7     30    30     60       277  54    2.994
   1           76.3059255    4     32    65    163       517  57    2.994
   1           76.3062162    9     40    13     27       192  50    2.993
   1           76.3062395    8     34    43     93       391  54    2.993
   1           76.3065479   10     30     9     14       117  49    2.994
   1           76.3066672   12     23     8      8       113  46    2.992
   1           76.3148729    2     47    12    142       107  69    2.995
   1           84.7212364    2     49   947 142195      7867  92    2.995
   1           84.7215739   11    214   129    941       855  70    2.992
   1           84.7216432    5     22     8     10        96  50    2.998
   1           84.7216588    1     19     4      4        58  44    2.996
   1           84.7216603    3     26    12     12       152  45    2.993
   1           84.7217157    6     18    14     15       187  46    2.996
   1           84.7219305    4     23    12     15       220  43    2.992
   1           84.7221481    8     36    10      9       173  41    2.990
   1           84.7222380    7     34    26     66       248  56    2.994
   1           84.7226359    9     28    33     84       360  55    2.996
   1           84.7229222   10     19    23     37       225  53    2.993
   1           84.7230122   12     37    19     22       233  49    2.996
   1           89.7212336    2     45   651  49138      3971  89    2.995
   1           89.7215687   11    233   104   1006       861  69    2.994
   1           89.7216553    5     24     9     13       131  47    2.998
   1           89.7216660    1     25     6      5        98  44    2.997
   1           89.7216668    3     31     9     14       124  48    2.995
   1           89.7217149    6     20    27     58       318  52    2.994
   1           89.7218870    7     34     8      4       138  41    2.995
   1           89.7219366    4     20    12      7       175  43    2.994
   1           89.7226138    9     35    47     89       429  53    2.996
   1           89.7226386    8     24    28     64       345  54    2.994
   1           89.7229311   10     36    24     36       269  50    2.996
   1           89.7230619   12     31    13     13       146  48    2.995
   1           89.7290591    2     80    30    293       252  68    2.994
   1           91.8098099   10     98     8      8       168  41    2.993
   1          137.1929683    3     61  1130  88559      6797  89    2.995
   1          137.1932496   11    209   207   2393      1254  76    2.996
   1          137.1933925    2     30    31     43       389  51    2.995
   1          137.1934032    1     21    19     27       236  51    2.996
   1          137.1934491    7     18     8      6       114  44    2.997
   1          137.1934804    6     27    20     20       225  47    2.997
   1          137.1935587    4     30     6      5       113  43    2.993
   1          137.1936570    5     23     9      7       156  43    2.994
   1          137.1939351   10     22     4      5        83  43    2.997
   1          137.1944730    9     35    37     58       405  53    2.997
   1          137.1947550    8     32    33     67       340  52    2.995
   1          137.1950982   12     23    12     18       194  48    2.995
   1          146.0269689    3     45   425  24183      3113  86    2.996
   1          146.0272563   11    197   100    901       882  67    2.991
   1          146.0273972    2     31     6      5       129  42    2.996
   1          146.0274055    1     33     6      3        91  41    2.994
   1          146.0274893    6     24     8      5       117  43    2.994
   1          146.0277125    7     21    34    138       350  59    2.989
   1          146.0278703    4     20    67    156       643  57    2.994
   1          146.0280199    5     21    27     87       223  61    2.997
   1          146.0284530    9     27    20     23       271  47    2.992
   1          146.0284661   10     21    34     72       297  55    2.996
   1          146.0287477    8     42    17     27       205  50    2.991
   1          146.0309220    5     86    10     10       165  43    2.996
   1          146.0320678   11     61    13     22       141  51    2.995
   1          146.0344170    3     79    28    115       207  65    2.994
   1          152.9178204    3     45   430  19465      2956  86    2.994
   1          152.9181006   11    202   263   1797      2032  69    2.993
   1          152.9182444    2     31    17     21       196  48    2.994
   1          152.9182519    1     15     8      6       125  43    2.997
   1          152.9183071    7     33     5      5        91  42    2.994
   1          152.9183403    6     33     3      4        77  41    2.995
   1          152.9184159    4     32     4      3        73  41    2.996
   1          152.9185051    5     26     6      3        93  42    2.996
   1          152.9187925   10     33     4      3        75  41    2.996
   1          152.9193188    9     35    19     42       187  54    2.993
   1          152.9195934    8     18     8     19       114  51    2.997
   1          152.9199701   12     26    11     11       179  43    2.997
   1          152.9465436    9     71     6      5       113  41    2.997
   1          194.2524205    4     35   587  25233      3673  86    2.994
   1          194.2526623    7    171   200   1765      1204  71    2.993
   1          194.2529339    5     17     7      3       113  40    2.991
   1          194.2529413    6     15     9      7       163  40    2.997
   1          194.2530840    1     27   116    452       791  64    2.994
   1          194.2531695   10     35    79    436       566  64    2.996
   1          194.2532451    3     19    50    254       491  62    2.997
   1          194.2533099    8     28    64    385       545  64    2.995
   1          194.2534759    2     19   108    403       778  62    2.993
   1          194.2535419    9     20    29     73       273  57    2.994
   1          194.2536610   12     36    25     51       225  56    2.994
   1          194.2537477   11     39    29     55       284  54    2.992
   1          194.2558279    8     25    11     16       201  45    2.996
   1          194.2559729    1     30     7      6       100  45    2.997
   1          194.2563295    3     65     9      6       132  43    2.994
   1          194.2563699    2     81    12     11       193  42    2.997
   1          194.2579708    4     14    25    215       182  69    2.993
   1          204.2155052    4     41   343  15940      2873  84    2.995
   1          204.2157541    7    181   117    500       741  67    2.995
   1          204.2159362    1     20     6      6       119  42    2.995
   1          204.2159941   10     15    14     12       204  45    2.996
   1          204.2160366    6     18    11     11       209  42    2.995
   1          204.2160472    3     17     3      3        63  43    2.998
   1          204.2160863    8     26     6      3        92  43    2.994
   1          204.2162951    5     30    64    197       460  61    2.995
   1          204.2165767    2     39    78    196       651  59    2.997
   1          204.2166324    9     20    28     70       315  54    2.997
   1          204.2167453   12     35    67    188       592  58    2.996
   1          204.2168377   11     28    25     43       324  52    2.994
   1          204.2207750    5     53     6      6       110  44    2.994
   1          204.2213783    7     44     3      2        44  45    2.997
   1          206.6989609    7     58     3      2        58  41    2.996
   1          208.8275065    3     68    17     12       245  43    2.994
   1          211.6974127    4     60   708  46993      5113  86    2.995
   1          211.6976539    7    174   216   1709      1278  70    2.994
   1          211.6978356    1     16     6      7       113  43    2.997
   1          211.6979051   10     30    10     14       170  47    2.997
   1          211.6979325    6     26    10     11       151  48    2.992
   1          211.6979920    8     23    12     14       154  46    2.995
   1          211.6981042    2     22     5      4        80  44    2.994
   1          211.6982166    5     30    39    116       389  58    2.994
   1          211.6982338   12     33    10      8       160  42    2.997
   1          211.6982455    3     22    34    111       346  60    2.995
   1          211.6985455    9     19    26     49       234  56    2.991
   1          211.6987467   11     38    34     69       393  54    2.999
   1          211.7014488    7     35    15     30       147  54    2.996
   1          211.7051042    4     40    12     96       109  68    2.996
   1          215.9067023    6     30     2      2        30  45    2.997
   1          259.2501378    5     41   455  17807      3654  84    2.993
   1          259.2503954    6    178   287   3184      2251  72    2.995
   1          259.2505453    2     33     7      9       104  46    2.991
   1          259.2506414    8     19    11     11       184  46    2.997
   1          259.2506656    9     28    11     10       174  43    2.995
   1          259.2506791    7     34    11     12       197  43    2.996
   1          259.2507186    1     26     6      5       103  43    2.993
   1          259.2507718    3     27    18     13       228  45    2.995
   1          259.2509384    4     19    35    103       296  58    2.995
   1          259.2512470   11     22    30     56       288  53    2.994
   1          259.2513217   12     30    26     50       263  55    2.996
   1          259.2513367   10     39    57    183       644  57    2.993
   1          259.2565184    5     55    22    249       202  68    2.995
   1          267.4256172    1     38    12     18       172  47    2.993
   1          267.5622214    5     54  1799 138126     12255  89    2.998
   1          267.5624784    6    176   199   2633      1316  74    2.996
   1          267.5626353    2     15    38     47       408  51    2.995
   1          267.5627250    8     26    16     22       250  48    2.994
   1          267.5627406    4     16     2      2        62  40    2.998
   1          267.5627497    9     18    15     10       177  46    2.994
   1          267.5627588    7     30     6      9        87  47    2.996
   1          267.5628014    1     26     5      7        86  46    2.997
   1          267.5628539    3     22    14     24       182  49    2.992
   1          267.5629385   11     16    14     20       217  46    2.996
   1          267.5629842   12     24    21     26       230  48    2.999
   1          267.5630147   10     33     6      7       117  43    2.994
   1          279.6608488    5     37   529  35828      3837  87    2.996
   1          279.6611090    6    170   199   1778      1193  72    2.996
   1          279.6612676    2     17    32     46       343  50    2.994
   1          279.6613593    8     30    13     13       176  46    2.994
   1          279.6613805    9     31     7      9       102  46    2.996
   1          279.6613852    7     16    11      7       177  41    2.992
   1          279.6614268    1     36    13     15       180  45    2.992
   1          279.6614853    3     19     3      2        45  42    2.993
   1          279.6616225   12     24     9      7       129  42    2.992
   1          279.6616397    4     43    50    115       385  59    2.994
   1          279.6619652   11     37    49    126       432  58    2.994
   1          279.6620449   10     34    26     65       266  58    2.998
   1          308.6869561    6     23     1      1        39  41    2.993
   1          324.0168443    6     60   461  33268      3575  89    2.996
   1          324.0170929    7    182   222   1714      1612  69    2.994
   1          324.0171016    5    190   104   1340       846  72    2.994
   1          324.0172513    9     22     2      2        48  41    2.995
   1          324.0173616    3     32    10      9       185  43    2.997
   1          324.0173689    2     24    12     17       171  49    2.992
   1          324.0174480    8     18     9      8       123  44    2.998
   1          324.0176498    4     43    34    172       352  61    2.995
   1          324.0177376   10     34    94    415       661  64    2.996
   1          324.0179742   11     34    31     68       298  57    2.996
   1          324.0180811    1     44    30     69       400  53    2.995
   1          324.0181063   12     41    19     27       198  53    3.001
   1          324.0215890    7     53     7     10        81  49    2.995
   1          332.6872686    6     61  1296 185698      9701  94    2.994
   1          332.6875270    7    181   273   2576      1780  71    2.993
   1          332.6875356    5    184   136    827      1060  68    2.994
   1          332.6876771    9     23    12     10       151  45    2.994
   1          332.6877943    3     28     8      7       149  43    2.992
   1          332.6877946    4     25     7      7       126  41    2.997
   1          332.6878068    2     26     8     10       135  47    2.995
   1          332.6878562   10     33     6      7       108  44    2.994
   1          332.6878821    8     24     8      7       106  45    2.989
   1          332.6883861   11     44    46     97       512  55    2.994
   1          332.6885116    1     41    23     38       236  52    2.996
   1          332.6885311   12     39    40    136       458  57    2.997
   1          332.6912780    5     59    13     14       191  44    2.995
   1          337.6872658    6     54   705  33665      4197  87    2.997
   1          337.6875239    7    173   267   2317      1587  71    2.994
   1          337.6875286    5    182   304   3158      1792  74    2.997
   1          337.6876729    9     16     9      8       124  45    2.994
   1          337.6877884    3     20    10     10       123  45    2.994
   1          337.6877959    2     23    13     12       142  49    2.997
   1          337.6877959    4     24     6      4       123  40    2.994
   1          337.6878521   10     28    23     21       275  46    2.996
   1          337.6878880    8     35    13     19       188  47    2.995
   1          337.6880133   11     25    13     10       167  44    2.992
   1          337.6885118    1     44    26     63       282  56    2.996
   1          337.6885260   12     41    53    113       565  56    2.994
   1          337.6939100    7     13     5      7        74  48    2.995
   1          337.6947725    6     18    18     91       148  64    2.995
   1          370.1641667    7     59   551  25024      4211  85    2.997
   1          370.1644079    4    167   228   3664      1650  73    2.997
   1          370.1644215    6    175   212   2302      1248  72    2.997
   1          370.1646152   10     19     4      5        81  43    2.997
   1          370.1646506    3     16     5      5        82  46    2.996
   1          370.1646749    9     26    14     11       187  45    2.994
   1          370.1647023    5     26     9     11       136  46    2.995
   1          370.1647791    1     28     4      5        94  41    2.997
   1          370.1648696    2     21     8      8       115  45    2.994
   1          370.1648872    8     23     7      7       116  44    2.994
   1          370.1653818   11     27    53    120       433  56    2.996
   1          370.1655455   12     28    53    116       496  54    2.991
   1          370.1701603    4     23    11     14       151  50    2.995
   1          370.1736319    7     37    10     51       105  62    2.998
   1          377.5329703    7     45   331   6928      2093  79    2.996
   1          377.5332113    4    162   242   2884      1516  74    2.998
   1          377.5332177    6    176   119    620       806  68    2.996
   1          377.5334182   10     15    10      8       133  43    2.995

… (the rest is in the original file)
```

## aeloc/data\_V1104/V1104\_test.txt

[Open the file](output/aeloc/data_V1104/V1104_test.txt) · text, 445 KB

```
KAT AE DATA LISTING                          ASCII EXPORT  REV 4.2
FILE      : V1104_20261205_PRESS
TEST START: 12/05/2026 08:41:12
THRESHOLD : 40 dB (FIXED) ALL CH     PREAMP: 40 dB    FILTER: 100-200 kHz
TIMING    : PDT 200 us   HDT 800 us   HLT 1000 us
SENSOR    : R15 (150 kHz)  CH 1-12
PARAM 1   : PRESSURE XDCR 0-10 V = 0-200 psig
NOTE      : PRESSURIZATION 60 TO 137.5 PSIG W/ HOLDS
  ID        SSSSSSSS.mmmuuun CH   RISE  COUN   ENER  DURATION AMP    PARA1
   1            2.5550536    5     20     1      3        20  52    3.002
   1           12.5367912    8      2     1      0        26  40    3.011
   1           23.1346079    2     83    11     13       227  42    3.022
   1           83.2080958    5    152    14     14       197  46    3.084
   1           83.2082598    2     31     3      3        72  41    3.083
   1           84.7371244    8     40     2      1        40  40    3.084
   1          101.8829717    9     10    16     18       240  44    3.098
   1          112.9692229    6     75     4      5        75  44    3.114
   1          123.0164032   10     30     1      1        30  42    3.118
   1          126.4910833    4     29     9      7       132  43    3.127
   1          138.0762491    6      2     1      1        13  50    3.138
   1          138.0762493    2      3     1      1        18  48    3.140
   1          138.0762494   10      3     1      0        20  41    3.140
   1          138.0762495    7      1     1      2        28  49    3.138
   1          138.0762496    1      3     1      2        28  45    3.138
   1          138.0762501    3      4     1      0         8  46    3.140
   1          138.0762501   11      2     1      2        17  48    3.142
   1          138.0762502    8      2     1      0         4  48    3.138
   1          138.0762503   12      4     1      1        14  48    3.139
   1          138.0762505    9      5     2      2        32  45    3.141
   1          138.0762508    4      5     1      0        13  44    3.137
   1          138.0762515    5      2     1      2        23  50    3.137
   1          138.3808012    1    304   180    335      1868  55    3.141
   1          138.3808657    4    267   118    326      1336  55    3.140
   1          138.3809814    7     81    39     28       586  41    3.138
   1          138.3810067    3     70    60     50       915  41    3.138
   1          138.3811644    5    236    40     26       639  42    3.141
   1          138.3812000    6    104    59     45       785  43    3.139
   1          138.3814666    2    291    60     56       748  45    3.136
   1          138.3817573   10    129    33     31       515  44    3.141
   1          166.8599009    1    334    94    220      1306  51    3.168
   1          166.8601071    4    111   153    219      1697  51    3.167
   1          166.8602268    7    124    39     37       791  42    3.168
   1          166.8602331    3    151    38     61       621  46    3.166
   1          166.8602715    6    235    42     34       752  41    3.171
   1          166.8606020    5    122    91     95      1444  44    3.167
   1          166.8608076   10    190    31     25       567  41    3.166
   1          171.6798906    1    143    67     65       699  49    3.170
   1          171.6800172    4    161    39     60       671  46    3.170
   1          171.6801747    2     90    34     29       684  41    3.174
   1          171.6801886    7    204    92    133      1570  46    3.170
   1          171.6802075    3     99    71     60      1210  41    3.169
   1          171.6804722    5    288    70     53      1442  40    3.173
   1          174.0626649    4     58    31     71       367  52    3.172
   1          203.2759983    4    336    56     62       791  47    3.200
   1          203.2760491    1    269    86    118      1200  46    3.203
   1          203.2762711    3    196    67     70      1039  43    3.201
   1          213.2570922    3    180   198    585      1706  59    3.213
   1          213.2573065    2    371   161    382      1769  53    3.211
   1          213.2574823   11    262    93    123      1215  48    3.215
   1          213.2576010    6    265    65    134       823  51    3.213
   1          213.2576455    7    265    65     52       984  42    3.216
   1          213.2578162    5    297    94     84      1571  43    3.211
   1          213.2579250    4    245    75     60      1579  41    3.212
   1          219.6152335    3    241    75    100       701  53    3.218
   1          219.6154268    2    300   121    175      1488  49    3.219
   1          219.6156576    6    106   104    163      1480  47    3.221
   1          219.6156641   11    139    57     58       773  45    3.218
   1          219.6156989    7    272    80     81      1509  43    3.219
   1          219.6158968    5    229    83     72      1154  43    3.222
   1          219.6159544    1    142    86     61      1339  40    3.220
   1          225.2520957    3    157   176    562      1644  57    3.227
   1          225.2523301    2    383    96    114      1501  48    3.225
   1          225.2523564    6    144    99     88      1646  44    3.226
   1          225.2525178   11    177    39     38       822  41    3.227
   1          228.9959107    1    272   100    114      1064  51    3.230
   1          228.9959669    4    423   189    207      2025  48    3.231
   1          228.9962513    2    142    97     73      1560  41    3.227
   1          228.9962598    5    165    75     45      1186  42    3.231
   1          228.9962789    7    256    82     71      1076  43    3.227
   1          228.9962982    3    225    60     42      1168  40    3.227
   1          228.9967532   11    291   106     84      1833  40    3.226
   1          229.6689594    4     11    10      9       137  44    3.230
   1          230.6031138    3    274   133    272      1280  53    3.229
   1          230.6032560    2    313   104    174      1150  51    3.229
   1          230.6034468   11    134    42     55       720  45    3.230
   1          230.6035545    6    147   106    127      1233  47    3.229
   1          235.7755360    6     33     5      5        70  44    3.236
   1          237.6254510    3    329   210    923      1908  64    3.238
   1          237.6256599    2    390   176    596      1820  58    3.239
   1          237.6256777   11    345   182    409      1851  56    3.235
   1          237.6257064    6    113   102    123      1088  51    3.237
   1          237.6257479    7    104    38     48       632  45    3.240
   1          237.6258535    5    197    76     88      1058  47    3.236
   1          237.6259028    1    234    94     87      1576  44    3.236
   1          237.6259102    4     89   105     80      1596  44    3.238
   1          237.6261807    9    130    45     30       749  41    3.240
   1          237.6263363    8    181    77     47      1146  42    3.238
   1          237.6267234   10     87    19     13       422  40    3.239
   1          237.6322437    2     10    13     11       248  42    3.239
   1          239.3548283    1    385   234   2370      1573  73    3.237
   1          239.3549153    4    271   228   1218      1451  67    3.237
   1          239.3550314    7    175   150    530      1683  57    3.238
   1          239.3550367    3    127   160    488      1260  59    3.234
   1          239.3551999    2    208   130    387      1522  56    3.240
   1          239.3552130    5     92   150    439      1565  58    3.239
   1          239.3552756    6    135   141    210      1556  49    3.239
   1          239.3553407   11    113    87    169      1166  50    3.239
   1          239.3553992   10     86   151    237      1685  49    3.241
   1          239.3554557    8    164   157    383      1334  56    3.240
   1          239.3555832    9    116    55     60       632  49    3.239
   1          239.3557112   12     77   105    134      1203  48    3.240
   1          239.3587916    3     29     5      3       104  40    3.238
   1          241.1666012    3    365   152    219      1517  51    3.241
   1          241.1668070    6    474    73     74      1063  44    3.241
   1          241.1669630    2    238    72     72       944  44    3.241
   1          244.5165884    2     25     1      1        25  41    3.241
   1          253.7369725    6     40     3      3        57  42    3.256
   1          261.2064566    8     22     2      2        22  49    3.258
   1          263.3891401    3    213   131    155      1207  52    3.265
   1          263.3895280    2    160   108     96      1564  44    3.263
   1          266.5299319    1    409   101    265      1229  53    3.271
   1          266.5300973    3    307    84     75       959  48    3.264
   1          266.5301138    7     95    70     68      1344  43    3.264
   1          266.5301963    4    289   130    110      1776  44    3.269
   1          266.5305225   10     76    94     77      1281  42    3.268
   1          266.5306702    6    157    57     49      1044  42    3.265
   1          267.7873362    3    336    71     81      1057  48    3.268
   1          267.7877217    2    201    58     57       970  45    3.266
   1          267.7877998    6    126    71     53      1121  43    3.268
   1          272.5125388   12     19    10     14       156  47    3.273
   1          276.7221141    4    114    12     11       190  43    3.277
   1          279.7250241    1     59     4      4        85  41    3.283
   1          282.4939117    3    203   161    312      1904  54    3.279
   1          282.4942936    2    282    97    108      1112  46    3.280
   1          282.4943324    6    130   126     91      1505  45    3.282
   1          282.4943457   11    160    77     82      1204  43    3.281
   1          282.4943973    7    262    63     55      1175  41    3.283
   1          282.4945685    5    112    40     32       823  40    3.282
   1          285.7451998    2     74     8      6       141  40    3.286
   1          293.0767004    3    260    70    144       690  53    3.295
   1          293.0769279    2    340    78     75       933  47    3.294
   1          293.0769581    6     95    70     40      1096  41    3.292
   1          296.6879241    3    342   111    171      1174  52    3.298
   1          296.6881178    2    343   124    183      1814  48    3.299
   1          296.6881508   11    128    87     58      1255  41    3.297
   1          296.6881541    6    144    52     72       790  46    3.299
   1          296.6883947    7    288    97     81      1662  40    3.295
   1          296.6885813    5    232    70     74      1074  44    3.293
   1          299.8994027    3    274   138    220      1799  49    3.303
   1          299.8997702    2    162    42     38       681  42    3.298
   1          299.8997955   11    158    69     39      1034  42    3.303
   1          299.8998657    6    176    56     44       935  42    3.297
   1          299.8999433    7    211    84     71      1427  41    3.297
   1          306.5472424    3    188   205    599      1834  58    3.304
   1          306.5476371    2    244   111    196      1592  50    3.306
   1          306.5476436   11    119    74     53      1081  44    3.306
   1          306.5477581    6    113    72     87      1031  48    3.306
   1          306.5478139    7    109    75     69      1405  42    3.307
   1          306.5513261    3     66    11      8       195  40    3.308
   1          315.1176250   12     82     4      3        82  40    3.314
   1          316.9072174    7     51     6      4        92  42    3.315
   1          329.9302928    3    231   156    298      1571  54    3.331
   1          329.9306885    2    271    84     87      1254  45    3.330
   1          329.9307095   11    195    89     71      1384  43    3.328
   1          329.9307514    6    192    59     74       892  45    3.331
   1          329.9308010    7    288    90     73      1662  40    3.330
   1          330.1872523    4     27     3      2        61  40    3.328
   1          346.4303162    1    297    97    146      1067  50    3.347
   1          346.4305773    4    143    91     75      1406  44    3.348
   1          346.4307175    3    251    71     75      1102  45    3.344
   1          350.7287930    7     99    12      9       201  42    3.354
   1          350.9665811    4    107     8      6       127  41    3.351
   1          353.8778301    8    104    10      9       205  40    3.358
   1          355.3553325    4     95    15      8       243  41    3.353
   1          361.0389056    8     78     9      8       182  42    3.363
   1          367.8770086    1     37     2      1        37  42    3.367
   1          375.5863369    3    159   198    599      1795  59    3.377
   1          375.5865520    2    438   118    196      1526  51    3.373
   1          375.5865610   11    277   145    119      1713  47    3.374
   1          375.5866309    6    194   120     91      1657  43    3.375
   1          375.5867737    5    138    94     83      1194  46    3.375
   1          375.5868968    7    136    97    103      1522  44    3.375
   1          375.5870969    1    131    72     57      1258  41    3.376
   1          375.5871563    4    262    53     61       985  42    3.375
   1          375.5931368    3     72    13      9       243  41    3.374
   1          385.1047872    1    157    30     63       349  52    3.383
   1          385.1049151    2    231    25     38       334  51    3.386
   1          385.1049260   11    233    22     19       303  44    3.383
   1          385.1051789    3     32     9      9       116  46    3.386
   1          404.8643565    6     41     6      4       102  42    3.405
   1          414.7686361   10     14    11      9       193  42    3.414
   1          417.4038274    1     10     1      0        10  42    3.418
   1          420.5126594    1    147   117    170      1608  50    3.420
   1          420.5127130    4    102   115     87      1278  47    3.419
   1          420.5128806    7    121    72     72      1305  43    3.421
   1          420.5129124    3    289   125    106      1806  45    3.420
   1          420.5132226    2    137    71     44      1041  42    3.417
   1          420.9160456    3    325   265   1442      2115  65    3.421
   1          420.9162807    2    464   104    557      1025  61    3.420
   1          420.9162940   11    485   119    163      1181  53    3.421
   1          420.9163311    6    198   197    482      1889  55    3.423
   1          420.9163514    7    125   214    485      1810  55    3.418
   1          420.9164783    5    104    57     75       698  51    3.416
   1          420.9164822    1    184    59     86       615  49    3.418
   1          420.9165285    4    167    62     86       706  49    3.420
   1          420.9167819    9    174    46     42       564  45    3.424
   1          420.9168552   10    145    63     65       770  49    3.418
   1          420.9169649    8    202   149    231      1513  52    3.422
   1          420.9172041   12    155    58     39       863  42    3.419
   1          420.9234263    3     51     6      5       114  43    3.422
   1          423.3430429    3    326   254   2073      1907  67    3.423
   1          423.3432574    2    326   282   1204      1955  63    3.420
   1          423.3432676   11    429   162    283      1679  55    3.424
   1          423.3433317    6    171    87    150      1026  53    3.422
   1          423.3433639    7    216    61     61       720  48    3.423
   1          423.3434741    5    110   129    122      1384  48    3.422
   1          423.3434887    1    174   108    186      1602  48    3.418
   1          423.3435363    4    121   108     78      1603  44    3.425
   1          423.3438002    9     81    57     30       864  41    3.424
   1          423.3438562   10    161    91     76      1287  43    3.422
   1          423.3439660    8    202   110    130      1327  48    3.427
   1          427.4305651    1    378   112    240      1338  52    3.428
   1          427.4306511    4    411   112    142      1200  50    3.430
   1          427.4307722    7    215    71     47      1131  41    3.427
   1          427.4309602    5    173    82     67      1073  43    3.424
   1          427.4309772    3    239    80     76       962  47    3.426
   1          427.4312570    2    246    47     29       746  40    3.428
   1          427.4315296   10    109    35     23       666  41    3.429
   1          427.4321251    6    106    91     79      1494  44    3.426
   1          428.1087837    6     77     5      3       101  41    3.427
   1          428.2300743    3     46     5      3        84  41    3.426
   1          430.1798885    3    161    80    220       699  60    3.432
   1          430.1801082    2    327   121    160      1149  53    3.433
   1          430.1801542    6    174   110     93      1574  42    3.430
   1          430.1802955   11    180    67     54      1035  43    3.430
   1          430.1804111    7     93    72     90      1146  47    3.431
   1          430.1805933    5    235    99    115      1322  47    3.427
   1          430.1806585    4    146    74     58      1190  44    3.430
   1          430.1830994    3     43     2      1        61  40    3.430
   1          434.3722624    5      5     9      7       124  43    3.434
   1          442.6292808    3    220    87    156      1068  51    3.443
   1          442.6296216    2    223    89     93      1282  44    3.442
   1          442.6297546    6    175    75     90      1216  45    3.441
   1          445.6068425    2    108     6      6       128  42    3.448
   1          449.0223007    9    122    31     84       368  55    3.453
   1          449.0224115   10    197    18     20       256  47    3.451
   1          449.0225817   12     18     5      3        90  40    3.448
   1          449.0226943    6     21     5      6        92  43    3.450
   1          449.0227423    8     22     5      4       105  41    3.448
   1          466.1090733    3    107   152    203      1679  48    3.467
   1          466.1094060    2    193    42     36       679  44    3.463
   1          466.1094102   11    256    95     49      1404  41    3.465
   1          466.1095236    6    109    80     62      1380  41    3.461
   1          469.4161113    1    250    81     86      1055  48    3.472
   1          469.4161628    4    331   170    202      1794  48    3.466
   1          469.4164745    7    286    68     44       986  42    3.468
   1          469.4167868    2    140    47     53      1003  41    3.470
   1          469.4168305    6    159    31     26       543  41    3.469
   1          472.1172330    3    301   112    134      1631  48    3.471
   1          472.1176349    2    259    91     96      1574  45    3.472
   1          472.1176560    6    162    97    107      1294  47    3.475
   1          472.1176699   11    264    73     62      1138  45    3.475
   1          472.1177040    7    253    50     44       629  46    3.472
   1          472.1178877    5    118    54     44       732  44    3.472
   1          487.2310765    1    371   111    100      1245  47    3.492
   1          487.2311213    4    414   102    127      1382  49    3.488
   1          487.2314441    7    234    40     38       630  42    3.487
   1          487.8113814    3    248   197    437      1756  56    3.488
   1          487.8117718    2    257   152    245      1406  52    3.488

… (the rest is in the original file)
```

## aeloc/NEXT\_TANK.ini

[Open the file](output/aeloc/NEXT_TANK.ini) · INI file, 3 KB

```
# Blank settings file for a horizontal tank with dished heads.
# Save a copy under the new tank's name, then replace every value. V1104.ini is a filled-in example.
# Everything after a # is a note. Inches throughout, tape on the OD.
#   X   = east from center of west girth weld
#   ARC = clockwise from top dead center, looking east
#   UP  = up the head surface from its girth weld, on the line that meets the weld at ARC
# A place is written:  shell X ARC    or   west UP ARC    or   east UP ARC

[files]                             # put them in a folder beside this file
breaks_pre  = data/pre.txt
breaks_post = data/post.txt         # delete this line if there were none
test        = data/test.txt         # not needed yet when you run with --breaks
output      = results

[vessel]
title           = TANK, test of DATE
od              = 96.75             # ID + 2 x wall. 3.1416 x od must match the wrap you taped
length          = 180               # west girth weld to east girth weld
head            = torispherical 96 6   # crown radius, knuckle radius.  or: ellipsoidal 2   or: hemispherical
#head_east      = ellipsoidal 2     # only if the two heads differ (head_west also works)
straight_flange = 1.5
psi_per_volt    = 20                # PARAM 1 line in the hit file header, psig divided by volts
prior_max_psi   = 100               # highest pressure in the last year, from the plant

[holes]                             # X, degrees, hole diameter. Every hole over about 3 in, manways above all
M1 = 90 270 24
N1 = 40   0  4.5

[sensors]                           # one line per channel, off the layout sheet
1 = shell  30  20
2 = shell  30 120
3 = shell  30 220
4 = shell 150  70
5 = shell 150 170
6 = shell 150 270
7 = west   20 150
8 = east   20 150
# Sensor moved or died in the test: give the old line "until SECONDS" and add a line such as
#   5b = shell 150 160 from SECONDS        (seconds in the test file)

[breaks_pre]                        # clock of first break, then a place, or: sensor NAME dX dARC  (dUP dARC on a head)
S1 = 08:00:20 sensor 1 -6 0
S2 = 08:01:20 sensor 2 -6 0
S3 = 08:02:20 sensor 3 -6 0
S4 = 08:03:20 sensor 4  6 0
S5 = 08:04:20 sensor 5  6 0
S6 = 08:05:20 sensor 6  6 0
S7 = 08:06:20 sensor 7 -6 0
S8 = 08:07:20 sensor 8 -6 0
F1 = 08:08:20 shell 90 100          # field points, at least 4, spread out, one on each head
F2 = 08:09:20 shell 70 200
F3 = 08:10:20 west  10  40
F4 = 08:11:20 east  10 200

[breaks_post]

[breaks_test]                       # breaks made while the test file was running, same form. They stay out of the groups

# ---- from here down is only drawing and naming, it does not change any fix
[seams]                             # girth X     or     X1 X2 degrees
GW-2 = girth 90
LS-1 =  0  90  45
LS-2 = 90 180 315

[pads]                              # pad OD, same name as the hole
M1 = 34

[saddles]                           # X, width, from degrees, to degrees
S-1 =  30 10 120 240
S-2 = 150 10 120 240

[names]                             # label for a group, after you have seen the first run. Underscore prints as a space
#manway_weld = shell 80 200

[patches]                           # 12 x 12 in boxes on the map
#Patch_1 = shell 80 200

[options]
min_hits = 4                        # channels needed to locate an event
```

## aeloc/README.txt

[Open the file](output/aeloc/README.txt) · text, 3 KB

```
AELOC: finds where AE sources are on a horizontal tank with dished heads

WHAT YOU NEED
  Python 3.8 or later with numpy, scipy, matplotlib. No internet.
  Keep this folder together. It runs as is, with the V-1104 files in it.

RUN V-1104
  Open a command window in this folder and type
      python aeloc.py V1104.ini
  About 1 1/4 minutes. Answers go in results_V1104.

SET UP THE NEXT TANK
  1. Copy NEXT_TANK.ini to a new name. Make a folder for the hit files and name them under [files].
  2. Fill in the tank off the drawing: OD, length weld to weld, head type, straight flange, and every
     hole over about 3 in. 3.1416 x OD must match the wrap you taped.
  3. Type in the sensors and the lead breaks off the layout sheet. Same X, ARC, UP as the sheet.
  4. Break three leads at each spot: beside every sensor, plus at least 4 field points spread out,
     one on each head. Field points are not used to set the wave speeds. They are your check.
  5. BEFORE you pressurize:
         python aeloc.py NEWTANK.ini --breaks
     Field points should land within 2 in. If not, look at the sensor check in the same printout.
     A line marked MOVED OR MISTYPED is a typing error, a wrong tape reading or two swapped cables.
     Fix the worst one first and run again, because one bad channel throws the others off.
  6. After the test run it without --breaks.
  7. Fill in [names] and [patches] if you want them on the map, and run again.

IF A SENSOR COMES OFF OR DIES
  Note the file time. Put "until SECONDS" on its line. If it goes back on somewhere else, add a line
  (5b = shell X ARC from SECONDS) and tape the new spot. If nobody taped it, put in the old spot, run
  --breaks with a post-test break file, and type in what the sensor check says. Repeat until it
  settles. That is how ch 5 was done on V-1104.

WHAT COMES OUT
  report.txt       everything printed on the screen
  break_check.csv  each lead break: where it was taped, where the program put it, the miss
  events.csv       one row per located event (heard on 4 or more channels)
  groups.csv       one row per group, with counts for each pressure step and hold
  map.png          the tank laid flat, with the two heads

  In events.csv
    X_in is filled for the shell, UP_in for a head. "end" says shell, west or east.
    hits           channels that heard it.  hits_fitted: how many of those agree with the fix
    fix_radius_in  the true spot should be inside this distance 9 times in 10
    fix_grade      A: 3 in or less.  B: 3 to 6.  C: over 6, can be on the wrong side of the tank. Do not
                   put a grinder or a probe on a C.
    group          G1 is the one most active on the holds. "none" means it stands alone.
    weak_fix_could_be   a C fix that would also fit this group. Not counted in the group.

PICKING A SPOT TO LOOK AT
  Use "hold events only" in report.txt, not just the group center. A seam can tick along two feet of its
  length on the way up and come from one end of it on the hold.
  Long signals (median over about 600 us) that stop when the pressure stops are usually rubbing at a
  saddle or air going in, not the metal.

LIMITS
  Steel, one wall thickness (about 1/4 to 5/8 in), horizontal shell with two dished heads. Heads can be
  ellipsoidal, torispherical or hemispherical. Not for legs, spheres, jackets or liquid-filled tanks.
  It says where, not what or how big. A quiet spot is not a clean spot.
  Two events within about 2.5 ms are read as one.
```

## aeloc/results\_V1104/break\_check.csv

[Open the file](output/aeloc/results_V1104/break_check.csv) · CSV table, 8 KB

| file | point | true\_part | true\_X\_or\_UP | true\_ARC | fix\_part | fix\_X\_or\_UP | fix\_ARC | channels | error\_in | fix\_radius\_in | error\_first5\_in | fix\_radius\_first5\_in |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| before test | S1 | shell | 22.00 | 22.25 | shell | 21.7 | 21.8 | 12 | 0.6 | 1.6 | 0.2 | 2.2 |
| before test | S1 | shell | 22.00 | 22.25 | shell | 21.6 | 22.9 | 12 | 0.8 | 1.5 | 0.8 | 1.9 |
| before test | S1 | shell | 22.00 | 22.25 | shell | 21.6 | 23.2 | 12 | 1.1 | 1.4 | 1.2 | 2.0 |
| before test | S2 | shell | 34.25 | 111.00 | shell | 34.9 | 111.6 | 12 | 0.9 | 1.4 | 0.8 | 1.9 |
| before test | S2 | shell | 34.25 | 111.00 | shell | 34.6 | 111.1 | 12 | 0.4 | 1.4 | 0.7 | 1.7 |
| before test | S2 | shell | 34.25 | 111.00 | shell | 33.7 | 111.9 | 12 | 1.1 | 1.5 | 1.0 | 1.9 |
| before test | S3 | shell | 21.75 | 199.75 | shell | 21.3 | 199.2 | 12 | 0.7 | 1.6 | 1.1 | 2.0 |
| before test | S3 | shell | 21.75 | 199.75 | shell | 21.9 | 199.3 | 11 | 0.5 | 1.6 | 0.8 | 1.9 |
| before test | S3 | shell | 21.75 | 199.75 | shell | 20.8 | 199.1 | 12 | 1.1 | 1.6 | 0.9 | 2.0 |
| before test | S4 | shell | 114.00 | 0.50 | shell | 114.3 | 0.4 | 12 | 0.3 | 1.3 | 0.8 | 1.8 |
| before test | S4 | shell | 114.00 | 0.50 | shell | 114.6 | 0.9 | 12 | 0.7 | 1.2 | 1.4 | 2.5 |
| before test | S4 | shell | 114.00 | 0.50 | shell | 113.8 | 0.1 | 12 | 0.4 | 1.2 | 0.4 | 37.4 |
| before test | S5 | shell | 114.00 | 104.00 | shell | 114.3 | 104.2 | 12 | 0.4 | 1.3 | 0.4 | 2.7 |
| before test | S5 | shell | 114.00 | 104.00 | shell | 114.3 | 104.7 | 12 | 0.8 | 1.3 | 1.1 | 1.9 |
| before test | S5 | shell | 114.00 | 104.00 | shell | 114.5 | 103.9 | 12 | 0.5 | 1.3 | 1.2 | 23.0 |
| before test | S6 | shell | 126.25 | 160.00 | shell | 126.6 | 159.4 | 12 | 0.8 | 1.2 | 0.6 | 2.1 |
| before test | S6 | shell | 126.25 | 160.00 | shell | 126.6 | 159.4 | 12 | 0.6 | 1.1 | 0.7 | 1.8 |
| before test | S6 | shell | 126.25 | 160.00 | shell | 126.7 | 159.2 | 12 | 0.9 | 1.2 | 0.9 | 1.7 |
| before test | S7 | shell | 125.50 | 214.00 | shell | 125.7 | 214.0 | 12 | 0.2 | 1.3 | 0.8 | 1.9 |
| before test | S7 | shell | 125.50 | 214.00 | shell | 125.7 | 213.6 | 12 | 0.4 | 1.1 | 0.2 | 1.8 |
| before test | S7 | shell | 125.50 | 214.00 | shell | 124.8 | 214.3 | 12 | 0.8 | 1.3 | 0.4 | 1.7 |
| before test | S8 | shell | 218.00 | 66.50 | shell | 217.8 | 66.9 | 12 | 0.5 | 1.4 | 0.8 | 2.0 |
| before test | S8 | shell | 218.00 | 66.50 | shell | 218.0 | 67.3 | 12 | 0.8 | 1.5 | 0.1 | 2.0 |
| before test | S8 | shell | 218.00 | 66.50 | shell | 218.0 | 67.0 | 12 | 0.5 | 1.4 | 0.5 | 1.9 |
| before test | S9 | shell | 218.25 | 155.00 | shell | 217.2 | 154.5 | 12 | 1.2 | 1.6 | 1.6 | 2.2 |
| before test | S9 | shell | 218.25 | 155.00 | shell | 216.5 | 154.4 | 12 | 1.9 | 1.7 | 2.2 | 2.0 |
| before test | S9 | shell | 218.25 | 155.00 | shell | 217.7 | 155.4 | 12 | 0.7 | 1.8 | 1.2 | 4.0 |
| before test | S10 | shell | 206.00 | 244.00 | shell | 206.8 | 243.8 | 12 | 0.9 | 1.5 | 1.2 | 1.8 |
| before test | S10 | shell | 206.00 | 244.00 | shell | 206.1 | 244.2 | 12 | 0.3 | 1.6 | 0.1 | 1.8 |
| before test | S10 | shell | 206.00 | 244.00 | shell | 205.9 | 244.7 | 12 | 0.7 | 1.4 | 0.9 | 2.0 |
| before test | S11 | west head | 18.00 | 155.00 | west head | 18.0 | 155.4 | 12 | 0.3 | 1.4 | 0.3 | 1.8 |
| before test | S11 | west head | 18.00 | 155.00 | west head | 18.3 | 155.5 | 12 | 0.5 | 1.6 | 1.4 | 2.1 |
| before test | S11 | west head | 18.00 | 155.00 | west head | 17.6 | 155.1 | 11 | 0.4 | 1.5 | 0.9 | 1.9 |
| before test | S12 | east head | 18.00 | 66.00 | east head | 19.4 | 65.9 | 11 | 1.4 | 1.3 | 0.6 | 1.9 |
| before test | S12 | east head | 18.00 | 66.00 | east head | 18.6 | 66.3 | 12 | 0.7 | 1.6 | 0.7 | 2.5 |
| before test | S12 | east head | 18.00 | 66.00 | east head | 18.4 | 65.9 | 12 | 0.4 | 1.6 | 0.3 | 2.4 |
| before test | F1 | shell | 74.00 | 33.00 | shell | 73.8 | 34.0 | 12 | 1.0 | 1.3 | 1.7 | 1.8 |
| before test | F1 | shell | 74.00 | 33.00 | shell | 73.6 | 33.6 | 12 | 0.7 | 1.3 | 1.0 | 2.0 |
| before test | F1 | shell | 74.00 | 33.00 | shell | 73.9 | 33.8 | 12 | 0.8 | 1.2 | 0.6 | 25.2 |
| before test | F2 | shell | 75.00 | 100.00 | shell | 75.0 | 99.9 | 12 | 0.1 | 1.3 | 0.6 | 1.9 |
| before test | F2 | shell | 75.00 | 100.00 | shell | 75.1 | 99.9 | 12 | 0.1 | 1.3 | 0.5 | 1.8 |
| before test | F2 | shell | 75.00 | 100.00 | shell | 74.7 | 99.5 | 12 | 0.6 | 1.3 | 0.6 | 1.9 |
| before test | F3 | shell | 74.00 | 200.00 | shell | 74.0 | 200.2 | 12 | 0.2 | 1.3 | 0.5 | 2.0 |
| before test | F3 | shell | 74.00 | 200.00 | shell | 74.6 | 199.6 | 12 | 0.7 | 1.3 | 0.5 | 1.9 |
| before test | F3 | shell | 74.00 | 200.00 | shell | 73.8 | 199.2 | 12 | 0.9 | 1.3 | 1.0 | 1.9 |
| before test | F4 | shell | 96.00 | 66.50 | shell | 96.4 | 67.1 | 12 | 0.7 | 1.3 | 0.7 | 1.8 |
| before test | F4 | shell | 96.00 | 66.50 | shell | 96.5 | 66.7 | 12 | 0.6 | 1.3 | 0.3 | 1.7 |
| before test | F4 | shell | 96.00 | 66.50 | shell | 96.2 | 66.9 | 12 | 0.5 | 1.1 | 0.6 | 1.7 |
| before test | F5 | shell | 143.50 | 52.00 | shell | 143.1 | 52.9 | 12 | 1.0 | 1.4 | 1.0 | 1.8 |
| before test | F5 | shell | 143.50 | 52.00 | shell | 143.8 | 52.3 | 12 | 0.4 | 1.2 | 0.4 | 2.0 |
| before test | F5 | shell | 143.50 | 52.00 | shell | 143.7 | 52.6 | 12 | 0.6 | 1.4 | 0.9 | 2.0 |
| before test | F6 | shell | 141.00 | 82.00 | shell | 141.5 | 82.3 | 12 | 0.6 | 1.3 | 0.3 | 1.9 |
| before test | F6 | shell | 141.00 | 82.00 | shell | 141.5 | 82.2 | 12 | 0.5 | 1.4 | 0.6 | 1.8 |
| before test | F6 | shell | 141.00 | 82.00 | shell | 141.5 | 82.4 | 12 | 0.6 | 1.5 | 1.1 | 2.0 |
| before test | F7 | shell | 164.00 | 133.00 | shell | 164.1 | 133.8 | 12 | 0.8 | 1.2 | 1.1 | 1.8 |
| before test | F7 | shell | 164.00 | 133.00 | shell | 163.5 | 133.7 | 12 | 0.9 | 1.2 | 0.9 | 23.8 |
| before test | F7 | shell | 164.00 | 133.00 | shell | 163.8 | 133.2 | 12 | 0.3 | 1.2 | 0.5 | 23.1 |
| before test | F8 | shell | 165.00 | 200.00 | shell | 165.2 | 200.1 | 12 | 0.2 | 1.4 | 0.8 | 1.9 |
| before test | F8 | shell | 165.00 | 200.00 | shell | 165.5 | 198.7 | 12 | 1.4 | 1.4 | 1.7 | 2.0 |

… (46 more rows in the original file)

## aeloc/results\_V1104/events.csv

[Open the file](output/aeloc/results_V1104/events.csv) · CSV table, 65 KB

| event | clock | file\_time\_s | psig | pressure | end | X\_in | UP\_in | ARC\_in | hits | hits\_fitted | fix\_radius\_in | fix\_grade | group | group\_name | weak\_fix\_could\_be |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 08:43:30.381 | 138.3806 | 62.8 | rising | shell | 65.9 |   | 3.5 | 8 | 8 | 1.3 | A | G6 | N1 inlet, air noise |   |
| 2 | 08:43:58.860 | 166.8597 | 63.4 | rising | shell | 65.2 |   | 262.7 | 7 | 7 | 1.5 | A | G6 | N1 inlet, air noise |   |
| 3 | 08:44:03.680 | 171.6797 | 63.4 | rising | shell | 63.7 |   | 24.7 | 6 | 6 | 20.2 | C | none |   | G6 |
| 4 | 08:44:45.257 | 213.2570 | 64.3 | rising | shell | 39.3 |   | 176.7 | 7 | 7 | 1.4 | A | G4 | saddle S-1 edge, rubbing |   |
| 5 | 08:44:51.615 | 219.6151 | 64.4 | rising | shell | 47.8 |   | 177.5 | 7 | 7 | 1.6 | A | G4 | saddle S-1 edge, rubbing |   |
| 6 | 08:44:57.252 | 225.2519 | 64.5 | rising | shell | 43.6 |   | 186.5 | 4 | 4 | 8.4 | C | none |   | G4 |
| 7 | 08:45:00.996 | 228.9957 | 64.6 | rising | shell | 64.8 |   | 3.6 | 7 | 7 | 2.1 | A | G6 | N1 inlet, air noise |   |
| 8 | 08:45:02.603 | 230.6029 | 64.6 | rising | shell | 40.4 |   | 177.0 | 4 | 4 | 8.0 | C | none |   | G4 |
| 9 | 08:45:09.625 | 237.6253 | 64.8 | rising | shell | 44.4 |   | 176.5 | 11 | 11 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 10 | 08:45:11.355 | 239.3546 | 64.7 | rising | shell | 63.5 |   | 4.2 | 12 | 12 | 1.1 | A | G6 | N1 inlet, air noise |   |
| 11 | 08:45:38.530 | 266.5297 | 65.4 | rising | shell | 60.4 |   | 264.5 | 6 | 6 | 2.1 | A | G6 | N1 inlet, air noise |   |
| 12 | 08:45:54.494 | 282.4938 | 65.6 | rising | shell | 47.6 |   | 177.1 | 6 | 6 | 1.5 | A | G4 | saddle S-1 edge, rubbing |   |
| 13 | 08:46:08.688 | 296.6878 | 66.0 | rising | shell | 47.3 |   | 177.0 | 6 | 6 | 1.8 | A | G4 | saddle S-1 edge, rubbing |   |
| 14 | 08:46:11.899 | 299.8993 | 66.1 | rising | shell | 42.3 |   | 174.9 | 5 | 5 | 1.8 | A | G4 | saddle S-1 edge, rubbing |   |
| 15 | 08:46:18.547 | 306.5471 | 66.1 | rising | shell | 39.3 |   | 177.3 | 5 | 5 | 1.6 | A | G4 | saddle S-1 edge, rubbing |   |
| 16 | 08:46:41.930 | 329.9301 | 66.6 | rising | shell | 44.6 |   | 177.8 | 5 | 5 | 1.7 | A | G4 | saddle S-1 edge, rubbing |   |
| 17 | 08:47:27.586 | 375.5862 | 67.5 | rising | shell | 39.8 |   | 176.9 | 8 | 8 | 1.4 | A | G4 | saddle S-1 edge, rubbing |   |
| 18 | 08:47:37.105 | 385.1046 | 67.7 | rising | west |   | 6.9 | 50.1 | 4 | 4 | 1.9 | A | none |   |   |
| 19 | 08:48:12.512 | 420.5123 | 68.4 | rising | shell | 67.7 |   | 0.4 | 5 | 5 | 17.8 | C | none |   | G6 |
| 20 | 08:48:12.916 | 420.9159 | 68.4 | rising | shell | 43.3 |   | 179.9 | 12 | 12 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 21 | 08:48:15.343 | 423.3429 | 68.5 | rising | shell | 40.7 |   | 177.4 | 11 | 11 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 22 | 08:48:19.430 | 427.4304 | 68.6 | rising | shell | 63.5 |   | 3.4 | 8 | 7 | 1.1 | A | G6 | N1 inlet, air noise |   |
| 23 | 08:48:22.180 | 430.1798 | 68.6 | rising | shell | 43.1 |   | 178.5 | 7 | 7 | 1.6 | A | G4 | saddle S-1 edge, rubbing |   |
| 24 | 08:48:41.022 | 449.0221 | 69.1 | rising | shell | 230.2 |   | 187.8 | 5 | 5 | 1.8 | A | none |   |   |
| 25 | 08:48:58.109 | 466.1090 | 69.3 | rising | shell | 19.7 |   | 191.4 | 4 | 4 | 25.2 | C | none |   | G4 |
| 26 | 08:49:01.416 | 469.4159 | 69.4 | rising | shell | 66.9 |   | 2.4 | 5 | 5 | 1.6 | A | G6 | N1 inlet, air noise |   |
| 27 | 08:49:04.117 | 472.1171 | 69.4 | rising | shell | 48.3 |   | 178.6 | 6 | 6 | 1.5 | A | G4 | saddle S-1 edge, rubbing |   |
| 28 | 08:49:19.811 | 487.8112 | 69.8 | rising | shell | 41.7 |   | 178.0 | 7 | 7 | 1.4 | A | G4 | saddle S-1 edge, rubbing |   |
| 29 | 08:49:46.263 | 514.2626 | 70.3 | rising | shell | 63.0 |   | 262.6 | 10 | 10 | 1.3 | A | G6 | N1 inlet, air noise |   |
| 30 | 08:50:01.966 | 529.9660 | 70.6 | rising | shell | 65.1 |   | 4.6 | 10 | 10 | 1.6 | A | G6 | N1 inlet, air noise |   |
| 31 | 08:50:06.075 | 534.0746 | 70.7 | rising | shell | 48.7 |   | 175.3 | 6 | 5 | 1.7 | A | G4 | saddle S-1 edge, rubbing |   |
| 32 | 08:50:06.078 | 534.0778 | 70.6 | rising | shell | 34.0 |   | 91.1 | 4 | 3 | 42.7 | C | none |   |   |
| 33 | 08:50:17.059 | 545.0585 | 70.9 | rising | shell | 162.3 |   | 61.6 | 4 | 4 | 1.9 | A | none |   |   |
| 34 | 08:50:27.523 | 555.5229 | 71.2 | rising | shell | 44.2 |   | 159.6 | 8 | 8 | 1.5 | A | none |   |   |
| 35 | 08:51:05.633 | 593.6334 | 71.9 | rising | shell | 43.5 |   | 176.5 | 7 | 7 | 1.4 | A | G4 | saddle S-1 edge, rubbing |   |
| 36 | 08:51:13.633 | 601.6329 | 72.0 | rising | shell | 43.2 |   | 178.2 | 12 | 12 | 1.2 | A | G4 | saddle S-1 edge, rubbing |   |
| 37 | 08:51:18.633 | 606.6333 | 72.1 | rising | shell | 46.9 |   | 177.4 | 5 | 5 | 1.9 | A | G4 | saddle S-1 edge, rubbing |   |
| 38 | 08:51:19.993 | 607.9931 | 72.2 | rising | shell | 63.1 |   | 20.6 | 5 | 5 | 17.2 | C | none |   | G6 |
| 39 | 08:51:25.359 | 613.3586 | 72.3 | rising | shell | 41.0 |   | 176.6 | 9 | 9 | 1.5 | A | G4 | saddle S-1 edge, rubbing |   |
| 40 | 08:51:39.301 | 627.3010 | 72.5 | rising | shell | 39.7 |   | 177.1 | 9 | 9 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 41 | 08:51:39.685 | 627.6849 | 72.6 | rising | shell | 42.2 |   | 177.2 | 7 | 7 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 42 | 08:51:45.153 | 633.1526 | 72.7 | rising | shell | 60.9 |   | 264.1 | 6 | 6 | 1.4 | A | G6 | N1 inlet, air noise |   |
| 43 | 08:51:48.463 | 636.4626 | 72.7 | rising | shell | 64.6 |   | 262.9 | 10 | 10 | 1.1 | A | G6 | N1 inlet, air noise |   |
| 44 | 08:52:00.692 | 648.6922 | 73.0 | rising | shell | 61.4 |   | 263.8 | 7 | 7 | 1.2 | A | G6 | N1 inlet, air noise |   |
| 45 | 08:52:02.453 | 650.4533 | 73.0 | rising | shell | 48.9 |   | 178.1 | 11 | 11 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 46 | 08:52:33.425 | 681.4250 | 73.7 | rising | shell | 47.0 |   | 177.1 | 4 | 4 | 23.2 | C | none |   | G4 |
| 47 | 08:52:35.237 | 683.2365 | 73.7 | rising | shell | 48.8 |   | 176.4 | 6 | 6 | 1.5 | A | G4 | saddle S-1 edge, rubbing |   |
| 48 | 08:52:38.385 | 686.3852 | 73.7 | rising | shell | 44.9 |   | 177.9 | 4 | 4 | 2.1 | A | G4 | saddle S-1 edge, rubbing |   |
| 49 | 08:52:38.463 | 686.4631 | 73.7 | rising | shell | 65.3 |   | 263.0 | 11 | 11 | 1.0 | A | G6 | N1 inlet, air noise |   |
| 50 | 08:52:47.924 | 695.9242 | 73.9 | rising | shell | 41.2 |   | 175.6 | 4 | 4 | 7.6 | C | none |   | G4 |
| 51 | 08:53:06.894 | 714.8944 | 74.4 | rising | shell | 188.0 |   | 63.4 | 7 | 7 | 1.6 | A | none |   |   |
| 52 | 08:53:09.971 | 717.9707 | 74.4 | rising | shell | 46.5 |   | 176.4 | 6 | 6 | 1.5 | A | G4 | saddle S-1 edge, rubbing |   |
| 53 | 08:53:15.825 | 723.8251 | 74.4 | rising | shell | 64.0 |   | 3.6 | 5 | 5 | 1.5 | A | G6 | N1 inlet, air noise |   |
| 54 | 08:53:22.427 | 730.4270 | 74.6 | rising | shell | 48.1 |   | 176.5 | 4 | 4 | 2.1 | A | G4 | saddle S-1 edge, rubbing |   |
| 55 | 08:53:23.897 | 731.8972 | 74.6 | rising | shell | 59.7 |   | 1.5 | 5 | 5 | 2.0 | A | G6 | N1 inlet, air noise |   |
| 56 | 08:53:46.672 | 754.6724 | 75.1 | rising | shell | 45.7 |   | 175.3 | 10 | 10 | 1.2 | A | G4 | saddle S-1 edge, rubbing |   |
| 57 | 08:53:47.437 | 755.4374 | 75.1 | rising | shell | 44.7 |   | 176.3 | 4 | 4 | 26.4 | C | none |   | G4 |
| 58 | 08:53:50.418 | 758.4179 | 75.2 | rising | shell | 41.0 |   | 178.4 | 8 | 8 | 1.6 | A | G4 | saddle S-1 edge, rubbing |   |
| 59 | 08:54:04.322 | 772.3220 | 75.5 | rising | shell | 46.0 |   | 178.8 | 4 | 4 | 2.5 | A | G4 | saddle S-1 edge, rubbing |   |

… (621 more rows and more columns in the original file)

## aeloc/results\_V1104/groups.csv

[Open the file](output/aeloc/results_V1104/groups.csv) · CSV table, 1 KB

| group | name | events | events\_on\_holds | first\_psig | events\_under\_prior\_max | end | X\_in | UP\_in | ARC\_in | middle\_80pct | center\_of\_hold\_events | median\_duration\_us | max\_amp\_dB | rise\_to\_90.1\_psig | hold\_90.0\_psig |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 | LS-2 seam | 130 | 40 | 104.2 | 53 | shell | 101.5 |   | 221.6 | X 87 to 107, ARC 221 to 222 | X 106.5, ARC 221.6 | 176 | 79 | 0 | 0 |
| G2 | manway neck weld | 71 | 34 | 114.4 | 19 | shell | 128.5 |   | 76.7 | X 127 to 130, ARC 75 to 78 | X 128.4, ARC 76.7 | 143 | 80 | 0 | 0 |
| G3 | east head | 37 | 19 | 121.2 | 5 | east |   | 10.3 | 117.5 | UP 9 to 11, ARC 116 to 119 | E UP 10.6, ARC 117.5 | 164 | 87 | 0 | 0 |
| G4 | saddle S-1 edge, rubbing | 180 | 2 | 64.3 | 151 | shell | 44.0 |   | 177.3 | X 39 to 48, ARC 176 to 179 |   | 1214 | 85 | 67 | 2 |
| G5 | GW-3 at LS-3 | 74 | 2 | 125.4 | 0 | shell | 160.5 |   | 19.7 | X 160 to 161, ARC 19 to 21 |   | 188 | 85 | 0 | 0 |
| G6 | N1 inlet, air noise | 54 | 0 | 62.8 | 46 | shell | 64.7 |   | 264.7 | X 61 to 67, ARC 263 to 4 |   | 1203 | 73 | 23 | 0 |

… (more columns in the original file)

## aeloc/results\_V1104/map.png

[Open the file](output/aeloc/results_V1104/map.png) · picture, 377 KB

Picture, 2550 x 1632 pixels (377 KB).

## aeloc/results\_V1104/report.txt

[Open the file](output/aeloc/results_V1104/report.txt) · text, 5 KB

```
V-1104 air receiver, test of 12/05/2026
settings: V1104.ini
west head: ellipsoidal 2, center of head is at UP = 53.3 in
east head: ellipsoidal 2, center of head is at UP = 53.3 in
wrap 266.25 in, net of 78352 points 1.01 in apart, built in 6 s

V1104_plb_pre.txt: 72 breaks matched to 24 of 24 points
Wave speeds from 36 breaks beside sensors: fast 0.1939, slow 0.1282 in/us
  256 arrivals tripped on the fast wave, 161 on the slow, 12 fit neither; scatter 7 us

Sensor check, before test: where the breaks put each channel
  ch    settings file            breaks say              off (in)
  1     X 28.0, ARC 22.2         X 27.3, ARC 22.3          0.7  
  2     X 28.2, ARC 111.0        X 28.4, ARC 111.4         0.4  
  3     X 27.8, ARC 199.8        X 27.3, ARC 199.4         0.5  
  4     X 120.0, ARC 0.5         X 120.5, ARC 0.0          0.7  
  5     X 120.0, ARC 104.0       X 120.5, ARC 103.3        0.9  
  6     X 120.2, ARC 160.0       X 120.5, ARC 160.0        0.3  
  7     X 119.5, ARC 214.0       X 119.5, ARC 213.6        0.4  
  8     X 212.0, ARC 66.5        X 211.6, ARC 66.8         0.5  
  9     X 212.2, ARC 155.0       X 210.6, ARC 154.9        1.6  
  10    X 212.0, ARC 244.0       X 211.6, ARC 244.0        0.4  
  11    W UP 24.0, ARC 155.0     W UP 23.3, ARC 154.5      0.8  
  12    E UP 24.0, ARC 66.0      E UP 24.3, ARC 65.0       0.7  

Located breaks, before test: distance from the taped spot (in)
  beside a sensor                                 36 breaks  median 0.7  worst 1.9
                                                  36 breaks  first 5 channels only: worst 2.2 where graded A (33), 2.2 in all
  field points (held back from the calibration)   36 breaks  median 0.6  worst 1.4
                                                  36 breaks  first 5 channels only: worst 1.7 where graded A (29), 3.8 in all

V1104_plb_post.txt: 33 breaks matched to 11 of 11 points
Sensor check, after test: where the breaks put each channel
  ch    settings file            breaks say              off (in)
  1     X 28.0, ARC 22.2         X 27.3, ARC 22.3          0.7  
  2     X 28.2, ARC 111.0        X 29.4, ARC 112.4         1.8  
  3     X 27.8, ARC 199.8        X 27.3, ARC 199.4         0.5  
  4     X 120.0, ARC 0.5         X 119.5, ARC 0.0          0.7  
  5     X 129.5, ARC 111.0       X 129.6, ARC 111.4        0.4  
  6     X 120.2, ARC 160.0       X 120.5, ARC 160.0        0.3  
  7     X 119.5, ARC 214.0       X 118.5, ARC 214.6        1.2  
  8     X 212.0, ARC 66.5        X 211.6, ARC 66.8         0.5  
  9     X 212.2, ARC 155.0       X 211.6, ARC 154.9        0.6  
  10    X 212.0, ARC 244.0       X 210.6, ARC 244.0        1.4  
  11    W UP 24.0, ARC 155.0     W UP 23.3, ARC 155.9      0.9  

Located breaks, after test: distance from the taped spot (in)
  beside a sensor                                 21 breaks  median 0.6  worst 1.6
                                                  21 breaks  first 5 channels only: worst 2.2 where graded A (19), 2.2 in all
  field points (held back from the calibration)   12 breaks  median 0.8  worst 1.3
                                                  12 breaks  first 5 channels only: worst 1.5 where graded A (8), 1.5 in all

V1104_test.txt: 6064 hits, 7779 s
  34 electrical bursts (341 hits) on 6 or more channels inside 5 us removed
  27 hits removed while their channel was off the shell or dead
  1514 bursts: 594 on one channel, 240 on 2 to 3, 680 on 4 or more (located, 41 s)
  fix grades: A 574, B 14, C 92

Pressure stages
  08:41:12 to 09:06:32  rising to 90.1 psig
  09:06:32 to 09:16:02  held at 90.0 psig
  09:16:02 to 09:29:02  rising to 105.0 psig
  09:29:02 to 09:38:32  held at 105.1 psig
  09:38:32 to 09:59:02  rising to 125.0 psig
  09:59:02 to 10:08:32  held at 125.0 psig
  10:08:32 to 10:21:32  rising to 137.5 psig
  10:21:32 to 10:50:52  held at 137.5 psig

Groups (grade A and B fixes; center is the median)
  id  events  on holds  first psig  under 125 psig  median us  max dB  center                    middle 80% of fixes
  G1    130       40       104.2         53          176      79  X 101.5, ARC 221.6        X 87 to 107, ARC 221 to 222  LS-2 seam
         hold events only: X 106.5, ARC 221.6, running 105 to 108
  G2     71       34       114.4         19          143      80  X 128.5, ARC 76.7         X 127 to 130, ARC 75 to 78  manway neck weld
         hold events only: X 128.4, ARC 76.7, running 127 to 130
  G3     37       19       121.2          5          164      87  E UP 10.3, ARC 117.5      UP 9 to 11, ARC 116 to 119  east head
         hold events only: E UP 10.6, ARC 117.5, running 10 to 11
  G4    180        2        64.3        151         1214      85  X 44.0, ARC 177.3         X 39 to 48, ARC 176 to 179  saddle S-1 edge, rubbing
  G5     74        2       125.4          0          188      85  X 160.5, ARC 19.7         X 160 to 161, ARC 19 to 21  GW-3 at LS-3
  G6     54        0        62.8         46         1203      73  X 64.7, ARC 264.7         X 61 to 67, ARC 263 to 4  N1 inlet, air noise
  131 located events in no group; 83 of those are weak fixes a group would explain

Done in 64 s. Results are in the folder results_V1104
```

## aeloc/V1104.ini

[Open the file](output/aeloc/V1104.ini) · INI file, 4 KB

```
# V-1104 air receiver, Broadway Forge & Die. Job 26-417. Test of 12/05/2026.
# Copy this file for the next tank. Everything after a # is a note.
# Inches throughout, tape on the OD, same convention as the layout sheet:
#   X   = east from center of west girth weld
#   ARC = clockwise from top dead center, looking east
#   UP  = up the head from its girth weld
# A place is written:  shell X ARC    or   west UP ARC    or   east UP ARC

[files]
breaks_pre  = data_V1104/V1104_plb_pre.txt
breaks_post = data_V1104/V1104_plb_post.txt
test        = data_V1104/V1104_test.txt
output      = results_V1104

[vessel]
title           = V-1104 air receiver, test of 12/05/2026
od              = 84.75             # 84.00 ID + 2 x 3/8. Wrap = 266.25, agrees with the layout sheet
length          = 240               # weld to weld
head            = ellipsoidal 2     # or: torispherical CROWN_RADIUS KNUCKLE_RADIUS   or: hemispherical
straight_flange = 2
psi_per_volt    = 20                # PARAM 1 line in the file header: 0-10 V = 0-200 psig
prior_max_psi   = 125               # highest pressure in the last 12 months (G. Bell email)

[holes]                             # X, degrees, size of the hole in the shell plate. Waves go around these.
M1 = 120  90  24.00
N1 =  64   0   6.625
N2 = 176   0   6.625
N3 = 206 345   2.88
N4 = 152 180   1.75
N5 =  14 105   1.75

[sensors]                           # "from" and "until" are seconds in the TEST file
1  = shell  28    22.25
2  = shell  28.25 111
3  = shell  27.75 199.75
4  = shell 120      0.5
5  = shell 120    104     until 3085      # plank took it off 0933
5b = shell 129.5  111     from 3160       # new spot was not taped. Position solved from the lead breaks
6  = shell 120.25 160
7  = shell 119.5  214
8  = shell 212     66.5
9  = shell 212.25 155
10 = shell 212    244
11 = west   24    155
12 = east   24     66     until 3600      # went flat, field log 0941

[breaks_pre]                        # clock of first break, then a place, or "sensor NAME dX dARC" (dUP dARC on a head)
S1  = 07:52:50 sensor 1  -6 0
S2  = 07:53:45 sensor 2   6 0
S3  = 07:54:45 sensor 3  -6 0
S4  = 07:55:40 sensor 4  -6 0
S5  = 07:56:45 sensor 5  -6 0
S6  = 07:57:50 sensor 6   6 0
S7  = 07:58:40 sensor 7   6 0
S8  = 07:59:40 sensor 8   6 0
S9  = 08:00:35 sensor 9   6 0
S10 = 08:01:45 sensor 10 -6 0
S11 = 08:02:45 sensor 11 -6 0
S12 = 08:03:55 sensor 12 -6 0
F1  = 08:05:05 shell  74    33
F2  = 08:06:25 shell  75   100
F3  = 08:07:35 shell  74   200
F4  = 08:08:50 shell  96    66.5
F5  = 08:10:00 shell 143.5  52
F6  = 08:11:15 shell 141    82
F7  = 08:12:35 shell 164   133
F8  = 08:14:00 shell 165   200
F9  = 08:15:15 shell 166     0
F10 = 08:16:50 west   10   166
F11 = 08:17:50 east   12   100
F12 = 08:18:50 east   10   200

[breaks_post]
S2  = 11:06:30 sensor 2   6 0
S4  = 11:07:20 sensor 4  -6 0
S5  = 11:08:15 sensor 5b -6 0
S6  = 11:09:20 sensor 6   6 0
S8  = 11:10:10 sensor 8   6 0
S9  = 11:11:20 sensor 9   6 0
S11 = 11:12:00 sensor 11 -6 0
F2  = 11:13:05 shell  75   100
F6  = 11:14:15 shell 141    82
F7  = 11:15:50 shell 164   133
F4  = 11:17:15 shell  96    66.5

[breaks_test]                       # breaks made during the test. Kept out of the groups
S5b = 09:33:55 sensor 5b -6 0

# ---- from here down is only drawing and naming, it does not change any fix
[seams]                             # girth X     or     X1 X2 degrees
GW-2 = girth  80
GW-3 = girth 160
LS-1 =   0  80 330
LS-2 =  80 160 300
LS-3 = 160 240  30

[pads]                              # pad OD, same name as the hole
M1 = 36

[saddles]                           # X, width, from degrees, to degrees. Width scaled off the drawing
S-1 =  44 12 120 240
S-2 = 196 12 120 240

[names]                             # label for the group that has a fix within 8 in of the place
LS-2_seam                = shell 101.5 221.7
manway_neck_weld         = shell 128.5  76.7
east_head                = east   10.5 117.5
saddle_S-1_edge,_rubbing = shell  44   177.5
GW-3_at_LS-3             = shell 160.5  19.7
N1_inlet,_air_noise      = shell  64     4

[patches]                           # centers of the 12 x 12 in UT patches, drawn on the map
Patch_1 = shell 106.5 221.75
Patch_2 = east   10.5 117.5
Patch_3 = shell 128.5  76.75

[options]                           # defaults are fine for most 1/4 to 5/8 in carbon steel tanks
min_hits = 4                        # channels needed to locate an event
```

## V1104\_events.csv

[Open the file](output/V1104_events.csv) · CSV table, 65 KB

| event | clock | file\_time\_s | psig | pressure | end | X\_in | UP\_in | ARC\_in | hits | hits\_fitted | fix\_radius\_in | fix\_grade | group | group\_name | weak\_fix\_could\_be |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 08:43:30.381 | 138.3806 | 62.8 | rising | shell | 65.9 |   | 3.5 | 8 | 8 | 1.3 | A | G6 | N1 inlet, air noise |   |
| 2 | 08:43:58.860 | 166.8597 | 63.4 | rising | shell | 65.2 |   | 262.7 | 7 | 7 | 1.5 | A | G6 | N1 inlet, air noise |   |
| 3 | 08:44:03.680 | 171.6797 | 63.4 | rising | shell | 63.7 |   | 24.7 | 6 | 6 | 20.2 | C | none |   | G6 |
| 4 | 08:44:45.257 | 213.2570 | 64.3 | rising | shell | 39.3 |   | 176.7 | 7 | 7 | 1.4 | A | G4 | saddle S-1 edge, rubbing |   |
| 5 | 08:44:51.615 | 219.6151 | 64.4 | rising | shell | 47.8 |   | 177.5 | 7 | 7 | 1.6 | A | G4 | saddle S-1 edge, rubbing |   |
| 6 | 08:44:57.252 | 225.2519 | 64.5 | rising | shell | 43.6 |   | 186.5 | 4 | 4 | 8.4 | C | none |   | G4 |
| 7 | 08:45:00.996 | 228.9957 | 64.6 | rising | shell | 64.8 |   | 3.6 | 7 | 7 | 2.1 | A | G6 | N1 inlet, air noise |   |
| 8 | 08:45:02.603 | 230.6029 | 64.6 | rising | shell | 40.4 |   | 177.0 | 4 | 4 | 8.0 | C | none |   | G4 |
| 9 | 08:45:09.625 | 237.6253 | 64.8 | rising | shell | 44.4 |   | 176.5 | 11 | 11 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 10 | 08:45:11.355 | 239.3546 | 64.7 | rising | shell | 63.5 |   | 4.2 | 12 | 12 | 1.1 | A | G6 | N1 inlet, air noise |   |
| 11 | 08:45:38.530 | 266.5297 | 65.4 | rising | shell | 60.4 |   | 264.5 | 6 | 6 | 2.1 | A | G6 | N1 inlet, air noise |   |
| 12 | 08:45:54.494 | 282.4938 | 65.6 | rising | shell | 47.6 |   | 177.1 | 6 | 6 | 1.5 | A | G4 | saddle S-1 edge, rubbing |   |
| 13 | 08:46:08.688 | 296.6878 | 66.0 | rising | shell | 47.3 |   | 177.0 | 6 | 6 | 1.8 | A | G4 | saddle S-1 edge, rubbing |   |
| 14 | 08:46:11.899 | 299.8993 | 66.1 | rising | shell | 42.3 |   | 174.9 | 5 | 5 | 1.8 | A | G4 | saddle S-1 edge, rubbing |   |
| 15 | 08:46:18.547 | 306.5471 | 66.1 | rising | shell | 39.3 |   | 177.3 | 5 | 5 | 1.6 | A | G4 | saddle S-1 edge, rubbing |   |
| 16 | 08:46:41.930 | 329.9301 | 66.6 | rising | shell | 44.6 |   | 177.8 | 5 | 5 | 1.7 | A | G4 | saddle S-1 edge, rubbing |   |
| 17 | 08:47:27.586 | 375.5862 | 67.5 | rising | shell | 39.8 |   | 176.9 | 8 | 8 | 1.4 | A | G4 | saddle S-1 edge, rubbing |   |
| 18 | 08:47:37.105 | 385.1046 | 67.7 | rising | west |   | 6.9 | 50.1 | 4 | 4 | 1.9 | A | none |   |   |
| 19 | 08:48:12.512 | 420.5123 | 68.4 | rising | shell | 67.7 |   | 0.4 | 5 | 5 | 17.8 | C | none |   | G6 |
| 20 | 08:48:12.916 | 420.9159 | 68.4 | rising | shell | 43.3 |   | 179.9 | 12 | 12 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 21 | 08:48:15.343 | 423.3429 | 68.5 | rising | shell | 40.7 |   | 177.4 | 11 | 11 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 22 | 08:48:19.430 | 427.4304 | 68.6 | rising | shell | 63.5 |   | 3.4 | 8 | 7 | 1.1 | A | G6 | N1 inlet, air noise |   |
| 23 | 08:48:22.180 | 430.1798 | 68.6 | rising | shell | 43.1 |   | 178.5 | 7 | 7 | 1.6 | A | G4 | saddle S-1 edge, rubbing |   |
| 24 | 08:48:41.022 | 449.0221 | 69.1 | rising | shell | 230.2 |   | 187.8 | 5 | 5 | 1.8 | A | none |   |   |
| 25 | 08:48:58.109 | 466.1090 | 69.3 | rising | shell | 19.7 |   | 191.4 | 4 | 4 | 25.2 | C | none |   | G4 |
| 26 | 08:49:01.416 | 469.4159 | 69.4 | rising | shell | 66.9 |   | 2.4 | 5 | 5 | 1.6 | A | G6 | N1 inlet, air noise |   |
| 27 | 08:49:04.117 | 472.1171 | 69.4 | rising | shell | 48.3 |   | 178.6 | 6 | 6 | 1.5 | A | G4 | saddle S-1 edge, rubbing |   |
| 28 | 08:49:19.811 | 487.8112 | 69.8 | rising | shell | 41.7 |   | 178.0 | 7 | 7 | 1.4 | A | G4 | saddle S-1 edge, rubbing |   |
| 29 | 08:49:46.263 | 514.2626 | 70.3 | rising | shell | 63.0 |   | 262.6 | 10 | 10 | 1.3 | A | G6 | N1 inlet, air noise |   |
| 30 | 08:50:01.966 | 529.9660 | 70.6 | rising | shell | 65.1 |   | 4.6 | 10 | 10 | 1.6 | A | G6 | N1 inlet, air noise |   |
| 31 | 08:50:06.075 | 534.0746 | 70.7 | rising | shell | 48.7 |   | 175.3 | 6 | 5 | 1.7 | A | G4 | saddle S-1 edge, rubbing |   |
| 32 | 08:50:06.078 | 534.0778 | 70.6 | rising | shell | 34.0 |   | 91.1 | 4 | 3 | 42.7 | C | none |   |   |
| 33 | 08:50:17.059 | 545.0585 | 70.9 | rising | shell | 162.3 |   | 61.6 | 4 | 4 | 1.9 | A | none |   |   |
| 34 | 08:50:27.523 | 555.5229 | 71.2 | rising | shell | 44.2 |   | 159.6 | 8 | 8 | 1.5 | A | none |   |   |
| 35 | 08:51:05.633 | 593.6334 | 71.9 | rising | shell | 43.5 |   | 176.5 | 7 | 7 | 1.4 | A | G4 | saddle S-1 edge, rubbing |   |
| 36 | 08:51:13.633 | 601.6329 | 72.0 | rising | shell | 43.2 |   | 178.2 | 12 | 12 | 1.2 | A | G4 | saddle S-1 edge, rubbing |   |
| 37 | 08:51:18.633 | 606.6333 | 72.1 | rising | shell | 46.9 |   | 177.4 | 5 | 5 | 1.9 | A | G4 | saddle S-1 edge, rubbing |   |
| 38 | 08:51:19.993 | 607.9931 | 72.2 | rising | shell | 63.1 |   | 20.6 | 5 | 5 | 17.2 | C | none |   | G6 |
| 39 | 08:51:25.359 | 613.3586 | 72.3 | rising | shell | 41.0 |   | 176.6 | 9 | 9 | 1.5 | A | G4 | saddle S-1 edge, rubbing |   |
| 40 | 08:51:39.301 | 627.3010 | 72.5 | rising | shell | 39.7 |   | 177.1 | 9 | 9 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 41 | 08:51:39.685 | 627.6849 | 72.6 | rising | shell | 42.2 |   | 177.2 | 7 | 7 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 42 | 08:51:45.153 | 633.1526 | 72.7 | rising | shell | 60.9 |   | 264.1 | 6 | 6 | 1.4 | A | G6 | N1 inlet, air noise |   |
| 43 | 08:51:48.463 | 636.4626 | 72.7 | rising | shell | 64.6 |   | 262.9 | 10 | 10 | 1.1 | A | G6 | N1 inlet, air noise |   |
| 44 | 08:52:00.692 | 648.6922 | 73.0 | rising | shell | 61.4 |   | 263.8 | 7 | 7 | 1.2 | A | G6 | N1 inlet, air noise |   |
| 45 | 08:52:02.453 | 650.4533 | 73.0 | rising | shell | 48.9 |   | 178.1 | 11 | 11 | 1.3 | A | G4 | saddle S-1 edge, rubbing |   |
| 46 | 08:52:33.425 | 681.4250 | 73.7 | rising | shell | 47.0 |   | 177.1 | 4 | 4 | 23.2 | C | none |   | G4 |
| 47 | 08:52:35.237 | 683.2365 | 73.7 | rising | shell | 48.8 |   | 176.4 | 6 | 6 | 1.5 | A | G4 | saddle S-1 edge, rubbing |   |
| 48 | 08:52:38.385 | 686.3852 | 73.7 | rising | shell | 44.9 |   | 177.9 | 4 | 4 | 2.1 | A | G4 | saddle S-1 edge, rubbing |   |
| 49 | 08:52:38.463 | 686.4631 | 73.7 | rising | shell | 65.3 |   | 263.0 | 11 | 11 | 1.0 | A | G6 | N1 inlet, air noise |   |
| 50 | 08:52:47.924 | 695.9242 | 73.9 | rising | shell | 41.2 |   | 175.6 | 4 | 4 | 7.6 | C | none |   | G4 |
| 51 | 08:53:06.894 | 714.8944 | 74.4 | rising | shell | 188.0 |   | 63.4 | 7 | 7 | 1.6 | A | none |   |   |
| 52 | 08:53:09.971 | 717.9707 | 74.4 | rising | shell | 46.5 |   | 176.4 | 6 | 6 | 1.5 | A | G4 | saddle S-1 edge, rubbing |   |
| 53 | 08:53:15.825 | 723.8251 | 74.4 | rising | shell | 64.0 |   | 3.6 | 5 | 5 | 1.5 | A | G6 | N1 inlet, air noise |   |
| 54 | 08:53:22.427 | 730.4270 | 74.6 | rising | shell | 48.1 |   | 176.5 | 4 | 4 | 2.1 | A | G4 | saddle S-1 edge, rubbing |   |
| 55 | 08:53:23.897 | 731.8972 | 74.6 | rising | shell | 59.7 |   | 1.5 | 5 | 5 | 2.0 | A | G6 | N1 inlet, air noise |   |
| 56 | 08:53:46.672 | 754.6724 | 75.1 | rising | shell | 45.7 |   | 175.3 | 10 | 10 | 1.2 | A | G4 | saddle S-1 edge, rubbing |   |
| 57 | 08:53:47.437 | 755.4374 | 75.1 | rising | shell | 44.7 |   | 176.3 | 4 | 4 | 26.4 | C | none |   | G4 |
| 58 | 08:53:50.418 | 758.4179 | 75.2 | rising | shell | 41.0 |   | 178.4 | 8 | 8 | 1.6 | A | G4 | saddle S-1 edge, rubbing |   |
| 59 | 08:54:04.322 | 772.3220 | 75.5 | rising | shell | 46.0 |   | 178.8 | 4 | 4 | 2.5 | A | G4 | saddle S-1 edge, rubbing |   |

… (621 more rows and more columns in the original file)

## V1104\_memo.docx

[Open the file](output/V1104_memo.docx) · Word document, 371 KB

**Kingsbury Acoustic Testing, Inc.**

**To:** Donald Stephens **Copy:** Ingrid Black, Jorge Hill **From:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ **Date:** December 11, 2026

**Job 26-417, Broadway Forge, V-1104 air receiver: AE sources and Monday’s UT patches**

Three places on V-1104 kept giving off short, sharp signals while the pressure was held still. Those are Jorge’s three patches. A fourth place was busy on the way up but went quiet when the pressure stopped, so it is the alternate. The stock map has two of the three patches close to right and misses the busiest one, the LS-2 seam, completely.

**For you to decide before Monday:** the LS-2 source started at 104 psig and the manway source at 114. The receiver runs at 110 to 118 and went back on line Saturday. AE says where a source is, not what it is or how big, so I am not calling either one a crack. Whether Glenda should hear this now is your call.

#### 1. The three patches, in order

Layout sheet tape: X is inches east of the west girth weld. ARC is inches clockwise from top, looking east. UP is inches up the head from its girth weld. Each patch is 12 x 12, centered on the mark.

[TABLE]

**Patch 1, LS-2.** While the pressure was rising this ran along two feet of seam, X 84 to 108. On the holds all 40 fixes fell between X 103.6 and 108.4. That is why the mark is at the east end and not in the middle. Work both sides of the seam. If there is time left over, follow the seam west to X 84.

**Patch 2, east head.** It gave the loudest signal of any group during the test, 87 dB, 20 minutes into the last hold. The head is one piece, so there is no weld here. I would scan thickness first, since the 2019 inspection found pitting along the bottom, then shear wave. Ch 12 on this head was dead from 0941, so 37 events is an undercount. Jorge will need the lift moved to the east end if he cannot reach it from the floor.

**Patch 3, manway. Read this before putting a probe on it.** All 71 fixes are 12 to 15 in from the manway center. The neck is at 12 and the pad runs out to 18, so the source is under the 3/8 pad. A straight beam on the pad reads only the pad, and good steel there says nothing about the shell. It needs shear wave from the bare shell past the pad edge, at the low east corner of the patch, shooting about 5 in back toward the neck, and from the neck OD down into the weld. If he cannot get sound to that weld, the result is “not examined,” not “clean,” and he should spend the time on the alternate. If the plant will open the manway, looking at the inside of that weld beats all of this.

#### 2. What did not make the cut

- **GW-3 at LS-3 (74 events).** More events than the manway or the head, but every one came above 125 psig, the highest the receiver has seen in a year. The last came 75 seconds after we reached 137.5, then nothing for the last 28 minutes. Sound metal and old welds do that the first time they go past their old high. The three patches did not quiet down on the hold. This is the least worrying of the four, not proven good.

- **Saddle S-1, north edge (180 events), X 44, ARC 177.** Long dragging signals, about 1,200 microseconds against 140 to 190 for the sources above. They are spread across the width of the saddle, start at 64 psig, and 178 of 180 came while pressure was rising. S-1 is the sliding saddle. This is rubbing. The noise could hide a weak source in the shell right there, so look at it, but do not spend a patch.

- **N1 inlet (54 events).** Same long signals, in a ring around the nozzle neck, and none on any hold. This is air going in.

- **Scattered singles.** 48 other located events belong to no group and do not repeat in one place.

#### 3. The 8 clusters on the stock map

Clusters 3 and 7 are real sources. Clusters 1, 2 and 5 are one real noise, the saddle, split in three. Clusters 4, 6 and 8 have nothing at the place shown.

| **No.** | **Stock X, Y** | **Count** | **Verdict**       | **What it is**                                                            |
|---------|----------------|-----------|-------------------|---------------------------------------------------------------------------|
| 1       | 40.1, 181.9    | 107       | Saddle noise      | Rubbing at X 44, ARC 177                                                  |
| 2       | 35.4, 198.3    | 70        | Saddle noise      | Same rubbing, plotted 23 in off                                           |
| 3       | 128.5, 76.3    | 46        | **Real**          | Manway neck weld, Patch 3. Stock position is good here                    |
| 4       | 126.2, 108.8   | 42        | **Nothing there** | Mostly GW-3 at LS-3, 95 in away. Three are Kyle’s own lead breaks at 0933 |
| 5       | 55.2, 183.8    | 26        | Saddle noise      | Same rubbing, plotted 13 in off                                           |
| 6       | 146.3, 99.2    | 24        | **Nothing there** | A mix of GW-3 at LS-3 and the manway                                      |
| 7       | 245.8, 118.2   | 24        | **Real**          | East head, Patch 2. The map reads as UP 5.8. It is at UP 10 1/2           |
| 8       | 83.9, 90.8     | 22        | **Nothing there** | Mostly N1 air noise                                                       |
| none    |                |           | **Missed**        | LS-2, Patch 1. 88 of its 130 events plot off the edge of the map          |

I rebuilt the stock calculation from the setup line on the printout and traced its points back to our events. Seven of its eight counts came back within 10; cluster 2 came back 92 against 70. It goes wrong because it treats the tank as a flat sheet that stops at top center, uses one wave speed, ignores the manway hole, and still has ch 5 at its old spot.

#### 4. How we know the method works

The program measures distance the way the wave travels: around the shell, over the curved heads, around the manway opening. It also allows for two waves in the plate, a fast weak one (0.194 in/us) and a slow strong one (0.128), because either can trip a channel.

- **Lead breaks.** Speeds were set from the breaks beside the sensors only. The 12 field points were then located blind. Before the test, 36 breaks: typical miss 0.6 in, worst 1.4. After the test, 12 breaks: 0.8 and 1.3. On the same 36, the stock calculation missed 15 by more than a foot.

- **Real signals.** The program is not told where the seams or saddles are. LS-2 fixes still fell in a line on the seam within about 1 in, and the rubbing fell on the saddle edge.

- **Weak signals.** I took strong events heard on 9 or more channels and kept only the first 5. Of 118 that still graded A, 95 percent moved less than 1.3 in, worst 1.9. With only the first 4, one in 68 graded A and was 10 in out. That is why we go by groups and not single dots.

#### 5. How far off a fix can be

- **Patch centers: allow 2 in.** The patch has 6 in each way.

- **Single event, grade A (574 of 680): allow 3 in.** Grade B (14): 3 to 6 in.

- **Grade C (92): do not use for a location.** Heard on too few channels, can be on the wrong side of the tank.

- **East head without ch 12:** I took ch 12 out of the east head lead breaks and located them again. Worst miss 1.3 in.

- **Quiet is not clean.** Pits that are not growing give no signal. This test does not clear the bottom.

#### 6. What I had to assume

- **Ch 5’s new spot.** Nobody taped it. Lead breaks put it at X 129.5, ARC 111, about 12 in from the old mark. I assumed the 0933 breaks were 6 in west of it, as in the break logs. Breaks elsewhere on the tank give the same spot within an inch. Ch 5 is ignored from 0932 to 0934.

- **Ch 12** is treated as dead from 0941. Its last hit was 09:40:40.

- **125 psig as the old high** covers the last 12 months only, from Glenda’s email. If it went higher in the years before that, the case against the alternate is weaker.

- **Clock and pressure.** The pressure in the hit file matches the plant chart within about 0.2 psi at the same clock time, so I used the file as it stands.

- **Welding next door.** 34 bursts hit most channels within 5 microseconds. No wave in steel does that. I removed them.

- **Drawing.** Tank, hole and pad sizes are off 87-3316-1 as built. Saddle width is scaled, about 12 in. Welds are ground flush, so Jorge should tape from the crayon marks.

(picture)

Job 26-417, V-1104. Every event heard on 4 or more channels. Shell laid flat, cut at top center. N1 is split across the cut. Kyle’s three lead breaks at 0933 are left off. The seam, saddle and pad outlines are drawn from the plant drawing.
