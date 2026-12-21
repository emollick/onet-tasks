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
        return np.array(out, int)

    def prep(self, ev, when):
        h = first_hits(ev)
        use = self.rows(h[:, 1].astype(int), when)
        h, use = h[use >= 0], use[use >= 0]
        live = self.rows(sorted(set(s['ch'] for s in self.c.sens)), when)
        quiet = np.array([r for r in live if r >= 0 and r not in set(use)], int)
        return h, use, quiet

    def fix(self, ev, when, keep=None):
        h, use, quiet = self.prep(ev, when)
        if keep is not None:
            k = keep(h)
            quiet = quiet if len(quiet) else np.array([], int)
            h, use = h[k], use[k]
        if len(h) < 3:
            return None
        t = (h[:, 0] - h[0, 0]) * 1e6
        r = self.loc.locate(use, t, h[:, 2], h[:, 5], quiet)
        r.update(n=len(h), time=h[0, 0] + r['t0'] * 1e-6, amp=h[:, 6].max(), amp1=h[0, 6],
                 dur=float(np.median(h[:, 5])), psi=h[0, 7] * self.c.psi_per_volt, first=int(h[0, 1]),
                 hits=(h, use, quiet))
        return r

    # ---- breaks
    def match_breaks(self, sec, h, info):
        pts = self.c.breaks[sec]
        if not pts:
            return []
        out = []
        ck = np.array([p['clock'] - info['start'] for p in pts])
        for ev in split_bursts(h, self.window):
            if len(set(ev[:, 1])) < max(5, .6 * self.nch):
                continue
            i = np.where(ck <= ev[0, 0] + 8)[0]
            if len(i):
                out.append((pts[i[-1]], ev))
        return out

    def calibrate(self, pairs):
        """Wave speeds from the breaks beside sensors only. Field points are held back as the check."""
        T, d, e = [], [], []
        for n, (p, ev) in enumerate(q for q in pairs if q[0]['own']):
            h, use, _ = self.prep(ev, -np.inf)
            T += list((h[:, 0] - h[0, 0]) * 1e6)
            d += list(self.Dall[use, p['row']])
            e += [n] * len(h)
        if len(set(e)) < 4:
            self.say('Fewer than 4 sensor breaks: using wave speeds from the settings file')
            return
        T, d, e = map(np.array, (T, d, e))
        n, vf, vs = e.max() + 1, self.c.vfast, self.c.vslow
        t0 = np.array([np.min((T - d / vf)[e == i]) for i in range(n)])
        for _ in range(12):
            rf, rs = T - t0[e] - d / vf, T - t0[e] - d / vs
            slow = abs(rs) < abs(rf)
            res = np.where(slow, rs, rf)
            ok = abs(res) < max(25, 4 * 1.48 * np.median(abs(res)))
            M = np.zeros((len(T), n + 2))
            M[np.arange(len(T)), e] = 1
            M[:, n], M[:, n + 1] = np.where(slow, 0, d), np.where(slow, d, 0)
            x = np.linalg.lstsq(M[ok], T[ok], rcond=None)[0]
            t0, vf, vs = x[:n], 1 / x[n], 1 / x[n + 1]
        self.say('Wave speeds from %d breaks beside sensors: fast %.4f, slow %.4f in/us' % (n, vf, vs))
        self.say('  %d arrivals tripped on the fast wave, %d on the slow, %d fit neither; scatter %.0f us\n' %
                 ((ok & ~slow).sum(), (ok & slow).sum(), (~ok).sum(), res[ok].std()))
        if not (.17 < vf < .23 and .10 < vs < .15):
            self.say('  WARNING: speeds are outside what steel plate gives. Check the break list and layout.\n')
        self.loc.set_speed(vf, vs)

    def check_sensors(self, pairs, when, label):
        """Put each channel where the breaks say it is, and compare with the settings file."""
        self.say('Sensor check, %s: where the breaks put each channel' % label)
        self.say('  ch    settings file            breaks say              off (in)')
        L = self.loc
        idx = np.where(self.tank.free)[0]
        live = [(c, r) for c, r in zip(sorted(set(s['ch'] for s in self.c.sens)),
                self.rows(sorted(set(s['ch'] for s in self.c.sens)), when)) if r >= 0]
        for c, row in live:
            s = self.c.sens[row]
            x0 = self.tank.xyz((s['zone'], s['a'], s['arc']))[0][0]
            k = np.array(L.tree.query_ball_point(x0, 36))
            cost, n = np.zeros(len(k)), 0
            for p, ev in pairs:
                if p['own'] == c:
                    continue
                h, use, _ = self.prep(ev, when)
                me = h[:, 1] == c
                if not me.any() or (~me).sum() < 4:
                    continue
                d, t = self.Dall[use[~me], p['row']], (h[~me, 0] - h[0, 0]) * 1e6
                cand = np.r_[t - d / L.vf, t - d / L.vs]
                m = np.minimum(abs(t[:, None] - cand - (d / L.vf)[:, None]) / L.sf(d)[:, None],
                               abs(t[:, None] - cand - (d / L.vs)[:, None]) / L.ss(d)[:, None])
                t0 = cand[np.argmin(np.minimum(m, 4).sum(0))]
                T = (h[me, 0][0] - h[0, 0]) * 1e6 - t0
                dk = self.Dall[p['row'], idx[k]]
                cost += np.minimum(np.minimum(abs(T - dk / L.vf) / L.sf(dk), abs(T - dk / L.vs) / L.ss(dk)), 6) ** 2
                n += 1
            if n < 4:
                self.say('  %-3d   not enough breaks heard (%d)' % (c, n))
                continue
            q = L.P[k[np.argmin(cost)]]
            off = np.linalg.norm(self.tank.xyz(q)[0][0] - x0)
            self.say('  %-3d   %-22s   %-22s  %5.1f  %s' %
                     (c, self.where(s['zone'], s['a'], s['arc']), self.where(*q), off,
                      '<<< MOVED OR MISTYPED' if off > 4 else ''))
        self.say()

    def where(self, z, a, arc):
        return ('X %.1f, ARC %.1f' % (a, arc)) if z == 0 else ('%s UP %.1f, ARC %.1f' % ('W' if z == 1 else 'E', a, arc))

    def check_breaks(self, pairs, when, label, writer):
        err = []
        for p, ev in pairs:
            r = self.fix(ev, when)
            x = self.tank.xyz((p['zone'], p['a'], p['arc']))[0][0]
            e = np.linalg.norm(r['xyz'] - x)
            five = self.fix(ev, when, lambda h: np.arange(len(h)) < 5)
            e5 = np.linalg.norm(five['xyz'] - x)
            err.append((bool(p['own']), e, r['r90'], e5, five['r90']))
            writer.writerow([label, p['name'], ZNAME[p['zone']], '%.2f' % p['a'], '%.2f' % p['arc'],
                             ZNAME[r['zone']], '%.1f' % r['a'], '%.1f' % r['arc'], r['n'], '%.1f' % e,
                             '%.1f' % r['r90'], '%.1f' % e5, '%.1f' % five['r90']])
        err = np.array(err, float)
        self.say('Located breaks, %s: distance from the taped spot (in)' % label)
        for own, nm in ((1, 'beside a sensor'), (0, 'field points (held back from the calibration)')):
            e = err[err[:, 0] == own]
            if len(e):
                self.say('  %-46s %3d breaks  median %.1f  worst %.1f' % (nm, len(e), np.median(e[:, 1]), e[:, 1].max()))
                g = e[e[:, 4] <= 3]
                self.say('  %-46s %3d breaks  first 5 channels only: worst %.1f where graded A (%d), %.1f in all' %
                         ('', len(e), g[:, 3].max() if len(g) else np.nan, len(g), e[:, 3].max()))
        self.say()

    def run_breaks(self):
        with open(os.path.join(self.c.out, 'break_check.csv'), 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow('file,point,true_part,true_X_or_UP,true_ARC,fix_part,fix_X_or_UP,fix_ARC,channels,'
                       'error_in,fix_radius_in,error_first5_in,fix_radius_first5_in'.split(','))
            for sec, when, label in (('breaks_pre', -np.inf, 'before test'), ('breaks_post', np.inf, 'after test')):
                if sec not in self.c.files:
                    continue
                h, info = read_hits(self.c.files[sec])
                h, _, _ = drop_noise(h, self.c.noise_ch, self.c.noise_us)
                self.loc.pdt = info['pdt']
                pairs = self.match_breaks(sec, h, info)
                count = {}
                for p, _ in pairs:
                    count[p['name']] = count.get(p['name'], 0) + 1
                self.say('%s: %d breaks matched to %d of %d points' %
                         (os.path.basename(self.c.files[sec]), len(pairs), len(count), len(self.c.breaks[sec])))
                odd = [p['name'] for p in self.c.breaks[sec] if count.get(p['name'], 0) != 3]
                if odd:
                    self.say('  Not 3 breaks at: ' + ', '.join('%s (%d)' % (o, count.get(o, 0)) for o in odd))
                if not pairs:
                    continue
                if sec == 'breaks_pre':
                    self.calibrate(pairs)
                self.check_sensors(pairs, when, label)
                self.check_breaks(pairs, when, label, w)

    # ---- test file
    def holds(self, h):
        """Pressure at each moment and whether it was being held, from the pressure column."""
        t, p = h[:, 0], h[:, 7] * self.c.psi_per_volt
        g = np.arange(0, t[-1] + 10, 10.)
        pg = np.interp(g, t, p)
        sl = np.array([np.polyfit(g[max(0, i - 6):i + 7], pg[max(0, i - 6):i + 7], 1)[0] for i in range(len(g))]) * 60
        top = np.percentile(abs(sl), 90)
        held = abs(sl) < .3 * top
        st, i = [], 0
        while i < len(g):
            j = i
            while j < len(g) and held[j] == held[i]:
                j += 1
            st.append([bool(held[i]), g[i], g[min(j, len(g) - 1)]])
            i = j
        m = []                                                 # drop slivers under 2 min
        for s in st:
            if m and (s[2] - s[1] < 120 or m[-1][0] == s[0]):
                m[-1][2] = s[2]
            else:
                m.append(s)
        return [(a, b, c, float(np.interp((b + c) / 2, g, pg)) if a else float(np.interp(c, g, pg))) for a, b, c in m]

    def run_test(self):
        c = self.c
        h, info = read_hits(c.files['test'])
        self.loc.pdt = info['pdt']
        n0 = len(h)
        self.stages = self.holds(h)
        last = {ch: h[h[:, 1] == ch, 0] for ch in sorted(set(s['ch'] for s in c.sens))}
        self.say('%s: %d hits, %.0f s' % (os.path.basename(c.files['test']), n0, h[-1, 0]))
        for ch, t in last.items():
            hi = max(s['hi'] for s in c.sens if s['ch'] == ch)
            if len(t) == 0 or (h[-1, 0] - t[-1] > 600 and hi == np.inf):
                self.say('  WARNING ch %d: last hit at %s s. If it died, put "until" on it in [sensors].' %
                         (ch, '%.0f' % t[-1] if len(t) else 'never'))
        h, nb, nh = drop_noise(h, c.noise_ch, c.noise_us)
        self.say('  %d electrical bursts (%d hits) on %d or more channels inside %g us removed' %
                 (nb, nh, c.noise_ch, c.noise_us))
        live = np.array([self.rows([int(q[1])], q[0])[0] >= 0 for q in h])
        self.say('  %d hits removed while their channel was off the shell or dead' % (~live).sum())
        h = h[live]
        bursts = split_bursts(h, self.window)
        nc = np.array([len(set(b[:, 1])) for b in bursts])
        ev, t = [], time.time()
        for b, n in zip(bursts, nc):
            if n >= c.min_hits:
                ev.append(self.fix(b, b[0, 0]))
        self.say('  %d bursts: %d on one channel, %d on 2 to %d, %d on %d or more (located, %.0f s)' %
                 (len(bursts), (nc == 1).sum(), ((nc > 1) & (nc < c.min_hits)).sum(), c.min_hits - 1,
                  len(ev), c.min_hits, time.time() - t))
        self.say('  fix grades: ' + ', '.join('%s %d' % (g, sum(grade(e['r90']) == g for e in ev)) for g in 'ABC'))
        known = [(p['clock'] - info['start'], p) for p in c.breaks['breaks_test']]
        for e in ev:
            e['clock'] = info['start'] + e['time']
            s = [q for q in self.stages if q[1] <= e['time'] <= q[2]]
            e['held'] = bool(s and s[0][0])
            e['group'] = e['like'] = ''
            for tk, p in known:
                d = np.linalg.norm(e['xyz'] - self.tank.xyz((p['zone'], p['a'], p['arc']))[0][0])
                if tk - 8 <= e['time'] <= tk + 45 and d < 12 and e['n'] >= .6 * self.nch:
                    e['group'] = 'LEAD BREAK'
        self.ev = ev
        self.group()
        self.write(info)

    def group(self):
        """Chain good fixes closer than group_gap. Weak fixes are only noted as consistent with a group."""
        c, ev = self.c, self.ev
        good = [e for e in ev if e['r90'] <= 6 and not e['group']]
        X = np.array([e['xyz'] for e in good]).reshape(-1, 3)
        # a point needs company before it can carry a chain on
        pr = cKDTree(X).query_pairs(c.link, output_type='ndarray') if len(X) else np.zeros((0, 2), int)
        deg = np.bincount(pr.ravel(), minlength=len(X))
        core = deg >= 4
        pc = pr[core[pr].all(1)] if len(pr) else pr
        n, lab = connected_components(csr_matrix((np.ones(len(pc)), (pc[:, 0], pc[:, 1])), shape=(len(X),) * 2), False)
        lab = np.where(core, lab, -1)
        for i, j in pr:                                         # edge members join, do not carry on
            if core[i] and lab[j] < 0:
                lab[j] = lab[i]
            elif core[j] and lab[i] < 0:
                lab[i] = lab[j]
        G = []
        for k in range(n):
            m = [e for e, l in zip(good, lab) if l == k]
            if len(m) >= c.min_group:
                G.append(dict(ev=m))
        for g in G:
            g['held'] = sum(e['held'] for e in g['ev'])
            g.update(self.center(g['ev']))
            hm = [e for e in g['ev'] if e['held']]
            g['hc'] = self.center(hm) if len(hm) >= 5 else None
        G.sort(key=lambda g: (-g['held'], -len(g['ev'])))
        for i, g in enumerate(G):
            g['id'] = 'G%d' % (i + 1)
            g['name'] = ''
            for nm, z, a, b in c.names:
                x = self.tank.xyz((z, a, b))[0][0]
                if min(np.linalg.norm(e['xyz'] - x) for e in g['ev']) < 8:
                    g['name'] = nm.replace('_', ' ')
                    break
            for e in g['ev']:
                e['group'] = g['id']
        for e in ev:
            if e['group']:
                continue
            k, L = e['area']
            bst = []
            for g in G:                                        # would the group explain this event nearly as well?
                kk = np.unique(self.loc.tree.query(np.array([q['xyz'] for q in g['ev']]))[1])
                h, use, quiet = e['hits']
                s, _ = self.loc.score(use, (h[:, 0] - h[0, 0]) * 1e6, h[:, 2], h[:, 5], quiet, kk)
                bst.append((s.max() - L.max(), g['id']))
            if bst and max(bst)[0] > -3:
                e['like'] = max(bst)[1]
        self.G = G

    def center(self, m):
        z = np.bincount([e['zone'] for e in m], minlength=3).argmax()
        k = [e for e in m if e['zone'] == z]
        arc0 = k[0]['arc']
        a = np.array([e['a'] for e in k])
        b = np.array([self.tank.wrap(e['arc'] - arc0) for e in k])
        return dict(zone=int(z), a=float(np.median(a)), arc=float((np.median(b) + arc0) % self.c.C),
                    a10=np.percentile(a, 10), a90=np.percentile(a, 90), arc10=(np.percentile(b, 10) + arc0) % self.c.C,
                    arc90=(np.percentile(b, 90) + arc0) % self.c.C)

    def write(self, info):
        c, out = self.c, self.c.out
        name = {g['id']: g['name'] for g in self.G}
        with open(os.path.join(out, 'events.csv'), 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow('event,clock,file_time_s,psig,pressure,end,X_in,UP_in,ARC_in,hits,hits_fitted,fix_radius_in,'
                       'fix_grade,group,group_name,weak_fix_could_be,max_amp_dB,median_duration_us,first_channel'.split(','))
            for i, e in enumerate(self.ev):
                w.writerow([i + 1, clock_str(e['clock']), '%.4f' % e['time'], '%.1f' % e['psi'],
                            'hold' if e['held'] else 'rising', ('shell', 'west', 'east')[e['zone']],
                            '%.1f' % e['a'] if e['zone'] == 0 else '', '%.1f' % e['a'] if e['zone'] else '',
                            '%.1f' % (round(e['arc'], 1) % c.C), e['n'], e['used'], '%.1f' % e['r90'], grade(e['r90']),
                            e['group'] or 'none', name.get(e['group'], ''), e['like'], '%d' % e['amp'],
                            '%d' % e['dur'], e['first']])
        self.say('\nPressure stages')
        for s in self.stages:
            self.say('  %s to %s  %s %.1f psig' % (clock_str(info['start'] + s[1])[:8], clock_str(info['start'] + s[2])[:8],
                                                  'held at' if s[0] else 'rising to', s[3]))
        self.say('\nGroups (grade A and B fixes; center is the median)')
        pm = c.prior_max
        self.say('  id  events  on holds  first psig%s  median us  max dB  center                    middle 80%% of fixes'
                 % ('  under %g psig' % pm if pm else ''))
        rows = []
        for g in self.G:
            m = g['ev']
            psi = np.array([e['psi'] for e in m])
            under = int((psi < pm - .5).sum()) if pm else ''
            st = [sum(s[1] <= e['time'] < s[2] for e in m) for s in self.stages]
            span = '%s %.0f to %.0f, ARC %.0f to %.0f' % ('X' if g['zone'] == 0 else 'UP', g['a10'], g['a90'], g['arc10'], g['arc90'])
            hc = g['hc']
            self.say('  %-3s %5d  %7d  %10.1f %s  %8.0f  %6.0f  %-24s  %s  %s' %
                     (g['id'], len(m), g['held'], psi.min(), ('%10s   ' % under) if pm else '',
                      np.median([e['dur'] for e in m]), max(e['amp'] for e in m), self.where(g['zone'], g['a'], g['arc']), span, g['name']))
            if hc:
                self.say('         hold events only: %s, running %.0f to %.0f' %
                         (self.where(hc['zone'], hc['a'], hc['arc']), hc['a10'], hc['a90']))
            rows.append([g['id'], g['name'], len(m), g['held'], '%.1f' % psi.min(), under, ('shell', 'west', 'east')[g['zone']],
                         '%.1f' % g['a'] if g['zone'] == 0 else '', '%.1f' % g['a'] if g['zone'] else '', '%.1f' % g['arc'], span,
                         self.where(hc['zone'], hc['a'], hc['arc']) if hc else '',
                         '%.0f' % np.median([e['dur'] for e in m]), '%d' % max(e['amp'] for e in m)] + st)
        with open(os.path.join(out, 'groups.csv'), 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['group', 'name', 'events', 'events_on_holds', 'first_psig', 'events_under_prior_max', 'end', 'X_in', 'UP_in', 'ARC_in',
                        'middle_80pct', 'center_of_hold_events', 'median_duration_us', 'max_amp_dB'] +
                       ['%s_%.1f_psig' % ('hold' if s[0] else 'rise_to', s[3]) for s in self.stages])
            w.writerows(rows)
        self.say('  %d located events in no group; %d of those are weak fixes a group would explain' %
                 (sum(not e['group'] for e in self.ev), sum(bool(e['like']) for e in self.ev)))
        self.map()

    # ---- map
    def map(self):
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        from matplotlib.patches import Circle, Rectangle
        c, H = self.c, self.tank.heads
        fig = plt.figure(figsize=(15, 9.6))
        rmax = {z: H[z].top for z in (1, 2)}
        ax = fig.add_axes([.245, .06, .51, .81])
        hx = {1: fig.add_axes([.0, .27, .225, .42]), 2: fig.add_axes([.775, .27, .225, .42])}
        ax.set(xlim=(0, c.L), ylim=(c.C, 0), aspect='equal', xlabel='X (in), east from center of west girth weld',
               ylabel='ARC (in), clockwise from top dead center looking east')
        ax.set_xticks(np.arange(0, c.L + 1, 20))
        ax.set_yticks(np.arange(0, c.C, 20))
        ax.grid(color='.9', lw=.6)
        ax.set_axisbelow(True)

        def hp(z, up, arc):     # head seen from outside: distance from center = along the surface
            r, th = rmax[z] - np.asarray(up), np.asarray(arc) / c.R
            return (r * np.sin(th) * (1 if z == 1 else -1), r * np.cos(th))
        for z, a in hx.items():
            a.add_patch(Circle((0, 0), rmax[z], fill=False, lw=1.5))
            for up in range(10, int(rmax[z]), 10):
                a.add_patch(Circle((0, 0), rmax[z] - up, fill=False, ec='.85', lw=.6))
                a.text(*hp(z, up, c.C * .5), '%d' % up, fontsize=6.5, color='.5', ha='center', va='center')
            for q in range(0, int(c.C), 40):
                a.plot(*np.array([hp(z, 0, q), hp(z, rmax[z], q)]).T, color='.85', lw=.6)
                x, y = hp(z, -5, q)
                a.text(x, y, '%d' % q, fontsize=7, color='.4', ha='center', va='center')
            m = rmax[z] + 9
            a.set(xlim=(-m, m), ylim=(-m, m), aspect='equal')
            a.axis('off')
            a.set_title('%s HEAD, seen from outside\nrings: UP (in). rim: ARC (in)' % ('WEST' if z == 1 else 'EAST'), fontsize=9)
        for k, s in c.items('seams'):                          # X1 X2 deg   or   girth X
            p = s.split()
            if p[0] == 'girth':
                ax.axvline(num(p[1]), color='.55', lw=1)
            else:
                y = num(p[2]) / 360 * c.C
                ax.plot([num(p[0]), num(p[1])], [y, y], color='.55', lw=1)
                ax.text(num(p[1]) - 1, y - 1.5, k, fontsize=8, color='.4', ha='right')
        for k, s in c.items('saddles'):                        # X width deg1 deg2
            x, w, d1, d2 = map(num, s.split())
            ax.add_patch(Rectangle((x - w / 2, d1 / 360 * c.C), w, (d2 - d1) / 360 * c.C, fc='.93', ec='.6', lw=.8, ls='--'))
            ax.text(x, (d1 + d2) / 720 * c.C, k, fontsize=8, color='.4', ha='center', rotation=90, va='center')
        pads = {k: num(s) / 2 for k, s in c.items('pads')}
        for k, x, b, r in c.holes:
            for y in (b, b - c.C, b + c.C):
                if k in pads:
                    ax.add_patch(Circle((x, y), pads[k], fc='.95', ec='.5', ls='--', lw=.9))
                ax.add_patch(Circle((x, y), r, fc='w', ec='.35', lw=1))
            ax.text(x, b + (12 if b < 5 else 0 if r > 5 else 5), k, fontsize=8, ha='center', va='center', color='.3')
        col = ['#d62728', '#1f4fb4', '#ff7f0e', '#8a3fb0', '#2a9d3a', '#8c6d31', '#e377c2', '#17a2b8', '#777711', '#003366']
        gc = {g['id']: col[i % 10] for i, g in enumerate(self.G)}

        def put(z, a, b, **kw):
            (ax.scatter(a, b, **kw) if z == 0 else hx[z].scatter(*hp(z, a, b), **kw))
        for e in self.ev:
            if e['group'] == 'LEAD BREAK':
                continue
            if e['group']:
                put(e['zone'], e['a'], e['arc'], s=12, color=gc[e['group']], lw=0, alpha=.75, zorder=3)
            elif e['r90'] <= 6:
                put(e['zone'], e['a'], e['arc'], s=9, color='k', lw=0, zorder=3)
            else:
                put(e['zone'], e['a'], e['arc'], s=11, color='.55', marker='x', lw=.6, zorder=2)
        for s in c.sens:
            put(s['zone'], s['a'], s['arc'], s=42, marker='^', color='#0a7d32', zorder=4)
            x, y = (s['a'], s['arc']) if s['zone'] == 0 else hp(s['zone'], s['a'], s['arc'])
            (ax if s['zone'] == 0 else hx[s['zone']]).annotate(s['key'], (x, y), xytext=(5, 4), textcoords='offset points',
                                                              fontsize=8, color='#0a7d32', zorder=5)
        for nm, z, a, b in c.patches:
            if z == 0:
                ax.add_patch(Rectangle((a - 6, b - 6), 12, 12, fill=False, ec='k', lw=1.8, zorder=6))
                ax.annotate('%s\nX %g  ARC %g' % (nm.replace('_', ' '), a, b), (a + 6, b + 6), xytext=(4, -2), textcoords='offset points', va='top',
                            fontsize=9, weight='bold', zorder=7, bbox=dict(fc='w', ec='none', alpha=.8, pad=1))
            else:
                th, r = b / c.R, float(H[z].rz(a)[0])
                w = 6 / r * c.R                                # 6 in either way along the ring at that height
                u, v = np.r_[np.linspace(-6, 6, 20), np.full(20, 6), np.linspace(6, -6, 20), np.full(20, -6)], \
                    np.r_[np.full(20, -w), np.linspace(-w, w, 20), np.full(20, w), np.linspace(w, -w, 20)]
                hx[z].plot(*hp(z, a + u, b + v), color='k', lw=1.8, zorder=6)
                y = hp(z, a, b)
                hx[z].annotate('%s:  UP %g  ARC %g' % (nm.replace('_', ' '), a, b), y, xytext=(0, -rmax[z] - 16),
                               ha='center', fontsize=9, weight='bold', zorder=7, arrowprops=dict(arrowstyle='-', lw=.8, shrinkB=12))
        hs = [plt.Line2D([], [], marker='o', ls='', ms=5, color=gc[g['id']], label='%s %s (%d)' % (g['id'], g['name'], len(g['ev'])))
              for g in self.G]
        hs += [plt.Line2D([], [], marker='o', ls='', ms=4, color='k', label='single, good fix'),
               plt.Line2D([], [], marker='x', ls='', ms=5, color='.55', label='weak fix, over 6 in'),
               plt.Line2D([], [], marker='^', ls='', ms=7, color='#0a7d32', label='sensor')]
        if c.patches:
            hs.append(plt.Line2D([], [], marker='s', ls='', ms=9, mfc='none', mec='k', mew=1.8, label='UT patch 12 x 12'))
        fig.legend(handles=hs, loc='upper center', ncol=min(5, len(hs)), fontsize=9, frameon=False, bbox_to_anchor=(.5, .965))
        fig.suptitle(c.title, fontsize=12, y=.985, weight='bold')
        fig.savefig(os.path.join(c.out, 'map.png'), dpi=170)
        plt.close(fig)


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    t = time.time()
    try:
        j = Job(Config(sys.argv[1]))
        run(j)
    except PermissionError as e:
        sys.exit('Cannot write %s. Is it open in Excel? Close it and run again.' % e.filename)
    except (KeyError, ValueError, IndexError) as e:
        if '--debug' in sys.argv:
            raise
        sys.exit('Settings file problem (%s: %s). Check for a missing number or name. Add --debug for the full trace.'
                 % (type(e).__name__, e))
    j.say('\nDone in %.0f s. Results are in the folder %s' % (time.time() - t, os.path.basename(j.c.out)))


def run(j):
    if 'breaks_pre' in j.c.files or 'breaks_post' in j.c.files:
        j.run_breaks()
    if '--breaks' not in sys.argv and 'test' in j.c.files:
        j.run_test()


if __name__ == '__main__':
    main()
