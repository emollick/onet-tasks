#!/usr/bin/env python3
"""
POOLSIM  v3.4   three-phase, three-dimensional black-oil pool simulator
Cuyahoga & Stark Gas Company, Storage & Production Engineering

Fully implicit, block-centred, variable bubble point.  Reads an
ECLIPSE-format subset deck.  See POOLSIM_user_notes.pdf for the keywords.

    python poolsim.py CASE.DATA            run a deck
    python poolsim.py CASE.DATA --check    read the deck, print in-place volumes, stop

Needs numpy, scipy and pandas.

Change log
  3.0  2017-05  rewritten in Python from the old Fortran pattern model (G. Boyd)
  3.1  2018-02  WECON added
  3.2  2019-11  block re-saturation / variable bubble point fixed for repressuring cases
  3.3  2022-08  MULTIPLY/EQUALS/COPY boxes, ARRAYS output
  3.4  2024-10  pandas summary files, gas injector total-mobility index
"""
import sys, os, re, math, pickle, datetime as dt
import numpy as np
import pandas as pd
import scipy.sparse as sp
import scipy.sparse.linalg as spla

CDARCY = 0.001127          # bbl-cp / (d-psi-mD-ft)
GRAV = 1.0 / 144.0         # lb/ft3 -> psi/ft
MONTHS = dict(JAN=1, FEB=2, MAR=3, APR=4, MAY=5, JUN=6, JUL=7, JLY=7, AUG=8,
              SEP=9, OCT=10, NOV=11, DEC=12)


# ---------------------------------------------------------------- deck reader
def _strip(path, depth=0):
    """return a list of text lines with comments removed and INCLUDEs expanded"""
    if depth > 5:
        raise ValueError("INCLUDE nested too deeply")
    out, want = [], False
    base = os.path.dirname(os.path.abspath(path))
    with open(path, encoding="utf-8", errors="replace") as f:
        for raw in f:
            s = raw.split("--")[0].rstrip()
            if not s.strip():
                continue
            if s.strip().upper() == "INCLUDE":
                want = True
                continue
            if want:
                name = s.replace("/", " ").strip() if "'" not in s else s.split("'")[1]
                out += _strip(os.path.join(base, name), depth + 1)
                want = False
                continue
            out.append(s)
    return out


SECTION = {"RUNSPEC", "GRID", "EDIT", "PROPS", "REGIONS", "SOLUTION", "SUMMARY", "SCHEDULE",
           "OIL", "WATER", "GAS", "DISGAS", "FIELD", "END", "NOECHO", "ECHO", "INIT", "UNIFOUT",
           "SAVE"}
ONE_REC = {"RESTART", "DIMENS", "START", "DENSITY", "ROCK", "PVTW", "EQUIL", "TITLE"}
ARRAYS = {"DX", "DY", "DZ", "TOPS", "PORO", "PERMX", "PERMY", "PERMZ", "NTG", "ACTNUM",
          "MULTPV", "SWAT"}
MULTI = {"WELSPECS", "COMPDAT", "WCONHIST", "WCONPROD", "WCONINJE", "WECON", "WELOPEN",
         "DATES", "EQUALS", "MULTIPLY", "COPY", "ADD"}
TABLES = {"PVDG", "SWOF", "SGOF", "RSVD", "TSTEP"}


def _tokens(s):
    return re.findall(r"'[^']*'|/|[^\s/']+", s)


def _expand(tok):
    out = []
    for t in tok:
        m = re.fullmatch(r"(\d+)\*(.*)", t)
        if m:
            out += [m.group(2) if m.group(2) else None] * int(m.group(1))
        else:
            out.append(t.strip("'") if t.startswith("'") else t)
    return out


def read_deck(path):
    """list of (keyword, records); a record is a list of tokens (None = defaulted)"""
    lines = _strip(path)
    i, deck = 0, []
    while i < len(lines):
        kw = lines[i].strip().split()[0].upper()
        i += 1
        if kw in SECTION:
            if kw == "END":
                break
            deck.append((kw, []))
            continue
        if kw == "TITLE":
            deck.append((kw, [[lines[i].strip()]]))
            i += 1
            continue
        if kw not in ONE_REC | ARRAYS | MULTI | TABLES | {"PVTO", "ARRAYS", "SAVE", "RESTART"}:
            raise ValueError("keyword not recognised by POOLSIM: " + kw)
        recs, cur = [], []
        done = False
        while not done:
            if i >= len(lines):
                raise ValueError("deck ended inside keyword " + kw)
            toks = _tokens(lines[i])
            i += 1
            for t in toks:
                if t == "/":
                    if kw in MULTI or kw == "PVTO":
                        if cur:
                            recs.append(_expand(cur))
                            cur = []
                        else:
                            done = True
                    else:
                        recs.append(_expand(cur))
                        done = True
                    break           # anything after the slash is comment
                cur.append(t)
        deck.append((kw, recs))
    return deck


def _f(rec, n, default=None):
    if n < len(rec) and rec[n] is not None:
        return float(rec[n])
    return default


def _s(rec, n, default=None):
    if n < len(rec) and rec[n] is not None:
        return str(rec[n]).upper()
    return default


def _date(rec):
    return dt.date(int(rec[2]), MONTHS[rec[1].upper()[:3]], int(rec[0]))


# ---------------------------------------------------------------- tables
class Tab:
    """piecewise-linear table with slope; flat or linear extrapolation"""
    def __init__(self, x, y, extrap=False):
        self.x, self.y = np.asarray(x, float), np.asarray(y, float)
        if np.any(np.diff(self.x) <= 0):
            raise ValueError("table argument must increase")
        self.s = np.diff(self.y) / np.diff(self.x)
        self.extrap = extrap

    def __call__(self, v):
        k = np.clip(np.searchsorted(self.x, v, side="right") - 1, 0, len(self.s) - 1)
        s = self.s[k]
        if not self.extrap:
            vv = np.clip(v, self.x[0], self.x[-1])
            s = np.where((v < self.x[0]) | (v > self.x[-1]), 0.0, s)
        else:
            vv = v
        return self.y[k] + self.s[k] * (vv - self.x[k]), s


# ---------------------------------------------------------------- simulator
class Well:
    def __init__(self, name, i, j, refd):
        self.name, self.i, self.j, self.refd = name, i, j, refd
        self.conn = []               # dicts: cell, wi, open
        self.kind = None             # PROD / INJ
        self.phase = None            # WATER / GAS
        self.open = False
        self.mode, self.target = None, {}
        self.bhplim = None
        self.econ = None
        self.bhp = None
        self.cur = None
        self.hist = None
        self.rho = None
        self.q = np.zeros(3)
        self.cum = np.zeros(6)
        self.note = ""


class PoolSim:
    def __init__(self, path, quiet=False):
        self.path, self.quiet = path, quiet
        self.log = []
        self.deck = read_deck(path)
        self.wells, self.order = {}, []
        self.sched = []
        self.arr = {}
        self._setup()

    def say(self, s):
        self.log.append(s)
        if not self.quiet:
            print(s, flush=True)

    # ---------------- static
    def _box(self, r, n0):
        nx, ny, nz = self.dims
        d = [1, nx, 1, ny, 1, nz]
        b = [int(_f(r, n0 + k, d[k])) for k in range(6)]
        return (slice(b[4] - 1, b[5]), slice(b[2] - 1, b[3]), slice(b[0] - 1, b[1]))

    def _setup(self):
        pv = {}
        insched = False
        for kw, recs in self.deck:
            if kw == "SCHEDULE":
                insched = True
                continue
            if insched:
                self.sched.append((kw, recs))
                continue
            if kw == "DIMENS":
                self.dims = tuple(int(float(v)) for v in recs[0][:3])
                self.n = int(np.prod(self.dims))
            elif kw == "START":
                self.start = _date(recs[0])
            elif kw in ARRAYS:
                nx, ny, nz = self.dims
                v = np.array([float(t) for t in recs[0]])
                if v.size == 1 and self.n > 1:
                    v = np.full(self.n, v[0])
                if kw == "TOPS" and v.size == nx * ny:
                    a = np.full((nz, ny, nx), np.nan)
                    a[0] = v.reshape(ny, nx)
                    self.arr[kw] = a
                else:
                    if v.size != self.n:
                        raise ValueError(f"{kw}: {v.size} values read, {self.n} expected")
                    self.arr[kw] = v.reshape(nz, ny, nx)
            elif kw in ("EQUALS", "MULTIPLY", "ADD"):
                for r in recs:
                    nm = _s(r, 0)
                    b = self._box(r, 2)
                    if nm not in self.arr:
                        self.arr[nm] = np.ones(self.dims[::-1]) if kw != "EQUALS" else np.zeros(self.dims[::-1])
                    if kw == "EQUALS":
                        self.arr[nm][b] = _f(r, 1)
                    elif kw == "MULTIPLY":
                        self.arr[nm][b] *= _f(r, 1)
                    else:
                        self.arr[nm][b] += _f(r, 1)
            elif kw == "COPY":
                for r in recs:
                    b = self._box(r, 2)
                    src, dst = _s(r, 0), _s(r, 1)
                    if dst not in self.arr:
                        self.arr[dst] = np.zeros(self.dims[::-1])
                    self.arr[dst][b] = self.arr[src][b]
            elif kw in TABLES | ONE_REC | {"PVTO"}:
                pv[kw] = recs
        self._props(pv)
        self._grid()
        self._init(pv)

    def _props(self, pv):
        r = [float(v) for v in pv["DENSITY"][0][:3]]
        self.rhoo, self.rhow, self.rhog = r
        r = [float(v) for v in pv["PVTW"][0][:5]]
        self.pw = r
        r = [float(v) for v in pv["ROCK"][0][:2]]
        self.rock = r
        g = np.array([float(v) for v in pv["PVDG"][0]]).reshape(-1, 3)
        self.tbg = Tab(g[:, 0], 1.0 / g[:, 1], True)       # 1/Bg  Mscf/rb
        self.tmug = Tab(g[:, 0], g[:, 2])
        nodes = []
        for rec in pv["PVTO"]:
            v = [float(t) for t in rec]
            rows = np.array(v[1:]).reshape(-1, 3)
            nodes.append((v[0], rows))
        rs = np.array([n[0] for n in nodes])
        pb = np.array([n[1][0, 0] for n in nodes])
        bo = np.array([n[1][0, 1] for n in nodes])
        mu = np.array([n[1][0, 2] for n in nodes])
        co, cv = np.full(len(nodes), np.nan), np.full(len(nodes), np.nan)
        for k, (_, rows) in enumerate(nodes):
            if len(rows) > 1:
                dp = rows[-1, 0] - rows[0, 0]
                co[k] = (rows[0, 1] / rows[-1, 1] - 1.0) / dp
                cv[k] = (rows[-1, 2] / rows[0, 2] - 1.0) / dp
        ok = ~np.isnan(co)
        if not ok.any():
            raise ValueError("PVTO needs an undersaturated branch on the last Rs node")
        co = np.interp(np.arange(len(co)), np.where(ok)[0], co[ok])
        cv = np.interp(np.arange(len(cv)), np.where(ok)[0], cv[ok])
        if np.any(np.diff(pb) <= 0) or np.any(np.diff(rs) <= 0):
            raise ValueError("PVTO nodes must increase")
        self.trs = Tab(pb, rs, True)            # Mscf/stb
        self.tpb = Tab(rs, pb, True)
        self.tibo = Tab(pb, 1.0 / bo, True)
        self.tmuo = Tab(pb, mu, True)
        self.tco, self.tcv = Tab(rs, co), Tab(rs, cv)
        w = np.array([float(v) for v in pv["SWOF"][0]]).reshape(-1, 4)
        g = np.array([float(v) for v in pv["SGOF"][0]]).reshape(-1, 4)
        self.swc, self.swmax = w[0, 0], w[-1, 0]
        self.tkrw, self.tkrow = Tab(w[:, 0], w[:, 1]), Tab(w[:, 0], w[:, 2])
        self.tpcow = Tab(w[:, 0], w[:, 3])
        self.tkrg, self.tkrog = Tab(g[:, 0], g[:, 1]), Tab(g[:, 0], g[:, 2])
        self.tpcog = Tab(g[:, 0], g[:, 3])
        if abs(w[0, 2] - g[0, 2]) > 1e-6:
            raise ValueError("SWOF and SGOF must agree on kro at connate water")

    def _grid(self):
        nx, ny, nz = self.dims
        a = self.arr
        one = np.ones((nz, ny, nx))
        for k in ("DX", "DY", "DZ", "TOPS", "PORO", "PERMX"):
            if k not in a:
                raise ValueError("missing array " + k)
        dx, dy, dz = a["DX"], a["DY"], a["DZ"]
        ntg = a.get("NTG", one)
        kx = a["PERMX"]
        ky = a.get("PERMY", kx)
        kz = a.get("PERMZ", 0.1 * kx)
        tops = a["TOPS"].copy()
        for k in range(1, nz):
            m = np.isnan(tops[k])
            tops[k][m] = (tops[k - 1] + dz[k - 1])[m]
        depth = tops + dz / 2
        bulk = dx * dy * dz
        pvol = bulk * a["PORO"] * ntg * a.get("MULTPV", one) / 5.614583
        act = (a.get("ACTNUM", one) > 0.5) & (pvol > 1e-6)
        self.idx = np.full((nz, ny, nx), -1)
        self.idx[act] = np.arange(act.sum())
        self.na = int(act.sum())
        self.act = act
        self.pv0, self.z = pvol[act], depth[act]
        self.g = dict(dx=dx, dy=dy, dz=dz, ntg=ntg, kx=kx, ky=ky, kz=kz, tops=tops)
        I, J, T = [], [], []

        def add(ax, k, area_num, half):
            s1 = [slice(None)] * 3
            s2 = [slice(None)] * 3
            s1[ax], s2[ax] = slice(0, -1), slice(1, None)
            s1, s2 = tuple(s1), tuple(s2)
            with np.errstate(divide="ignore", invalid="ignore"):
                h1 = k[s1] * area_num[s1] / half[s1]
                h2 = k[s2] * area_num[s2] / half[s2]
                t = np.where((h1 > 0) & (h2 > 0), h1 * h2 / (h1 + h2), 0.0)
            c1, c2 = self.idx[s1], self.idx[s2]
            m = (c1 >= 0) & (c2 >= 0) & (t > 0)
            I.append(c1[m]); J.append(c2[m]); T.append(CDARCY * t[m])

        add(2, kx, dy * dz * ntg, dx / 2)
        add(1, ky, dx * dz * ntg, dy / 2)
        add(0, kz, dx * dy, dz / 2)
        self.c1, self.c2 = np.concatenate(I), np.concatenate(J)
        self.T = np.concatenate(T)
        self.dz12 = self.z[self.c2] - self.z[self.c1]
        n, c1, c2 = self.na, self.c1, self.c2
        self.Rows = {}

    def _init(self, pv):
        r = pv["EQUIL"][0]
        datum, pd_ = float(r[0]), float(r[1])
        owc = _f(r, 2, 1e9)
        rv = np.array([float(v) for v in pv["RSVD"][0]]).reshape(-1, 2)
        rs = np.interp(self.z, rv[:, 0], rv[:, 1])
        p = np.full(self.na, pd_)
        for _ in range(8):
            b = self.oil(p, rs, np.zeros(self.na, bool))
            rho = (self.rhoo + rs * 1000 * self.rhog / 5.614583) * b["bo"]
            p = pd_ + rho * GRAV * (self.z - datum)
        if np.any(self.tpb(rs)[0] > p + 1.0):
            self.say("WARNING  Rs above saturated value at initial pressure; limited to saturated")
            rs = np.minimum(rs, self.trs(p)[0])
        sw = np.full(self.na, self.swc)
        sw[self.z > owc] = self.swmax
        if "SWAT" in self.arr:
            sw = np.maximum(self.arr["SWAT"][self.act], self.swc)
        self.p, self.sw, self.sg, self.rs = p, sw, np.zeros(self.na), rs
        self.sat = np.zeros(self.na, bool)
        self.datum = datum
        self.inplace0 = self.inplace()

    # ---------------- fluid
    def oil(self, p, rs, sat):
        """bo (=1/Bo), muo, rs and derivatives wrt p and rs"""
        rss, drss = self.trs(p)
        b_s, db_s = self.tibo(p)
        m_s, dm_s = self.tmuo(p)
        pb, dpb = self.tpb(rs)
        bb, dbb = self.tibo(pb)
        mb, dmb = self.tmuo(pb)
        co = self.tco(rs)[0]
        cv = self.tcv(rs)[0]
        e = 1 + co * (p - pb)
        v = 1 + cv * (p - pb)
        bu, dbup, dbur = bb * e, bb * co, dpb * (dbb * e - bb * co)
        mu, dmup, dmur = mb * v, mb * cv, dpb * (dmb * v - mb * cv)
        z = np.zeros_like(p)
        return dict(bo=np.where(sat, b_s, bu), bo_p=np.where(sat, db_s, dbup), bo_x=np.where(sat, z, dbur),
                    mo=np.where(sat, m_s, mu), mo_p=np.where(sat, dm_s, dmup), mo_x=np.where(sat, z, dmur),
                    rs=np.where(sat, rss, rs), rs_p=np.where(sat, drss, z), rs_x=np.where(sat, z, 1.0))

    def relperm(self, sw, sg):
        so = 1 - sw - sg
        krw, dkrw = self.tkrw(sw)
        krg, dkrg = self.tkrg(sg)
        a, da = self.tkrow(1 - so)            # krow at same So, gas absent
        b, db = self.tkrog(1 - self.swc - so)
        sm = np.maximum(sw - self.swc, 0) + 1e-9
        g = np.maximum(sg, 0)
        den = g + sm
        kro = (g * b + sm * a) / den
        # d(1-so)/dsw = 1, /dsg = 1
        num_w = g * db + a + sm * da
        num_g = b + g * db + sm * da
        dw = num_w / den - kro / den
        dg = num_g / den - kro / den
        return krw, dkrw, kro, dw, dg, krg, dkrg

    def props(self, p, sw, sg, rs, sat):
        o = self.oil(p, rs, sat)
        krw, dkrw, kro, dkw, dkg, krg, dkrg = self.relperm(sw, sg)
        pref, bwr, cw, muwr, cvw = self.pw
        X = cw * (p - pref)
        bw = (1 + X + X * X / 2) / bwr
        bwp = cw * (1 + X) / bwr
        bg, bgp = self.tbg(p)
        mg, mgp = self.tmug(p)
        pcow, dpcow = self.tpcow(sw)
        pcog, dpcog = self.tpcog(sg)
        s = sat.astype(float)
        N = len(p)
        z = np.zeros(N)
        # mobility*b for each component-phase with derivs [p, sw, x]
        lw = krw / muwr
        Lw = (bw * lw, np.array([bwp * lw, bw * dkrw / muwr, z]))
        k = kro / o["mo"]
        Lo = (o["bo"] * k,
              np.array([o["bo_p"] * k - o["bo"] * k * o["mo_p"] / o["mo"],
                        o["bo"] * dkw / o["mo"],
                        s * o["bo"] * dkg / o["mo"] + (1 - s) * (o["bo_x"] * k - o["bo"] * k * o["mo_x"] / o["mo"])]))
        lg = krg / mg
        Lg = (bg * lg, np.array([bgp * lg - bg * lg * mgp / mg, z, s * bg * dkrg / mg]))
        rsv, rsd = o["rs"], np.array([o["rs_p"], z, o["rs_x"]])
        so = 1 - sw - sg
        cr = self.rock[1]
        X = cr * (p - self.rock[0])
        pm = 1 + X + X * X / 2
        pmp = cr * (1 + X)
        pv = self.pv0 * pm
        Mw = pv * sw * bw
        dMw = np.array([self.pv0 * pmp * sw * bw + pv * sw * bwp, pv * bw, z])
        Mo = pv * so * o["bo"]
        dMo = np.array([self.pv0 * pmp * so * o["bo"] + pv * so * o["bo_p"], -pv * o["bo"],
                        -s * pv * o["bo"] + (1 - s) * pv * so * o["bo_x"]])
        Mgf = pv * sg * bg
        dMg = np.array([self.pv0 * pmp * sg * bg + pv * sg * bgp, z, s * pv * bg]) + dMo * rsv + Mo * rsd
        Mg = Mgf + Mo * rsv
        rhoo = (self.rhoo + rsv * 1000 * self.rhog / 5.614583) * o["bo"]
        rhow = self.rhow * bw
        rhog = self.rhog * bg * 1000 / 5.614583
        tot = krw / muwr + k + lg
        dtot = np.array([-k * o["mo_p"] / o["mo"] - lg * mgp / mg, dkrw / muwr + dkw / o["mo"],
                         s * (dkg / o["mo"] + dkrg / mg) - (1 - s) * k * o["mo_x"] / o["mo"]])
        return dict(Lw=Lw, Lo=Lo, Lg=Lg, rs=rsv, rsd=rsd, M=(Mo, Mw, Mg), dM=(dMo, dMw, dMg),
                    rho=(rhoo, rhow, rhog), pcow=(pcow, dpcow), pcog=(pcog, dpcog), s=s,
                    bw=bw, bwp=bwp, bg=bg, bgp=bgp, tot=tot, dtot=dtot, bo=o["bo"], pv=pv, muo=o["mo"])

    def inplace(self):
        q = self.props(self.p, self.sw, self.sg, self.rs, self.sat)
        return np.array([q["M"][0].sum(), q["M"][1].sum(), q["M"][2].sum()])

    # ---------------- wells
    def _peaceman(self, k, j, i, rw, skin, direction="Z"):
        g = self.g
        kx, ky = g["kx"][k, j, i], g["ky"][k, j, i]
        dx, dy = g["dx"][k, j, i], g["dy"][k, j, i]
        h = g["dz"][k, j, i] * g["ntg"][k, j, i]
        a, b = (ky / kx) ** 0.5, (kx / ky) ** 0.5
        ro = 0.28 * math.sqrt(a * dx * dx + b * dy * dy) / ((ky / kx) ** 0.25 + (kx / ky) ** 0.25)
        kh = math.sqrt(kx * ky) * h
        return 2 * math.pi * CDARCY * kh / (math.log(ro / rw) + skin)

    def _apply(self, kw, recs):
        for r in recs:
            if kw == "WELSPECS":
                nm = _s(r, 0)
                i, j = int(r[2]) - 1, int(r[3]) - 1
                self.wells[nm] = Well(nm, i, j, _f(r, 4))
                self.order.append(nm)
            elif kw == "COMPDAT":
                w = self.wells[_s(r, 0)]
                i, j = int(_f(r, 1, 0)) - 1, int(_f(r, 2, 0)) - 1
                i, j = (w.i if i < 0 else i), (w.j if j < 0 else j)
                for k in range(int(r[3]) - 1, int(r[4])):
                    c = self.idx[k, j, i]
                    if c < 0:
                        continue
                    st = _s(r, 5, "OPEN")
                    wi = _f(r, 7)
                    rw = (_f(r, 8) or 0.656) / 2
                    skin = _f(r, 10, 0.0)
                    wi = CDARCY / 0.001127 * wi if wi else self._peaceman(k, j, i, rw, skin)
                    w.conn = [q for q in w.conn if q["cell"] != c]
                    w.conn.append(dict(cell=c, wi=wi, open=st == "OPEN", k=k + 1))
                    w.conn.sort(key=lambda q: q["k"])
                if w.refd is None:
                    w.refd = self.z[w.conn[0]["cell"]]
            elif kw in ("WCONHIST", "WCONPROD"):
                w = self.wells[_s(r, 0)]
                if w.kind == "INJ":
                    w.bhp = None
                w.kind, w.phase = "PROD", None
                w.open = _s(r, 1, "OPEN") == "OPEN"
                w.mode = _s(r, 2, "BHP")
                w.target = dict(ORAT=_f(r, 3), WRAT=_f(r, 4), GRAT=_f(r, 5))
                if kw == "WCONPROD":
                    w.target["LRAT"] = _f(r, 6)
                    w.bhplim = _f(r, 8, 14.7)
                    w.hist = None
                    if w.mode == "BHP":
                        w.target = {k: v for k, v in w.target.items() if v is not None}
                else:
                    o, q = _f(r, 3, 0.0), _f(r, 4, 0.0)
                    w.target["LRAT"] = o + q
                    w.hist = (o, q, _f(r, 5, 0.0))
                    w.bhplim = _f(r, 8, 14.7)
                    if w.mode != "BHP":
                        w.target = {w.mode: w.target[w.mode]}
                w.cur = None
                if w.open and w.mode != "BHP" and not (w.target.get(w.mode) or 0) > 0:
                    w.open = False
            elif kw == "WCONINJE":
                w = self.wells[_s(r, 0)]
                if w.kind == "PROD":
                    w.bhp = None
                w.kind, w.phase = "INJ", _s(r, 1)
                w.open = _s(r, 2, "OPEN") == "OPEN"
                w.mode = _s(r, 3, "RATE")
                w.target = dict(RATE=_f(r, 4))
                w.bhplim = _f(r, 6, 1e5)
                w.hist, w.cur = None, None
                if w.open and w.mode == "RATE" and not (w.target["RATE"] or 0) > 0:
                    w.open = False
            elif kw == "WECON":
                w = self.wells[_s(r, 0)]
                w.econ = (_f(r, 1, 0.0), _f(r, 3, 0.0), _f(r, 4, 0.0))   # min oil, max wcut, max gor
            elif kw == "WELOPEN":
                self.wells[_s(r, 0)].open = _s(r, 1, "OPEN") == "OPEN"

    def _wellterms(self, w, q, pbh):
        """component rates at each open connection (+ = out of reservoir), derivs wrt cell and bhp"""
        cs = [c for c in w.conn if c["open"]]
        cell = np.array([c["cell"] for c in cs])
        wi = np.array([c["wi"] for c in cs])
        head = w.rho * GRAV * (self.z[cell] - w.refd)
        n = len(cell)
        p = self._p[cell]
        Q = np.zeros((3, n)); D = np.zeros((3, 3, n)); B = np.zeros((3, n))
        if w.kind == "PROD":
            dd = p - pbh - head
            f = (dd > 0).astype(float)
            dd = dd * f
            for a, L in ((0, "Lo"), (1, "Lw"), (2, "Lg")):
                v, d = q[L][0][cell], q[L][1][:, cell]
                Q[a] += wi * v * dd
                D[a] += wi * d * dd
                D[a, 0] += wi * v * f
                B[a] += -wi * v * f
            rs, rsd = q["rs"][cell], q["rsd"][:, cell]
            D[2] += D[0] * rs + Q[0] * rsd
            Q[2] += Q[0] * rs
            B[2] += B[0] * rs
        else:
            dd = pbh + head - p
            f = (dd > 0).astype(float)
            dd = dd * f
            a = 1 if w.phase == "WATER" else 2
            b, bp = (q["bw"][cell], q["bwp"][cell]) if a == 1 else (q["bg"][cell], q["bgp"][cell])
            t, dt_ = q["tot"][cell], q["dtot"][:, cell]
            Q[a] = -wi * t * b * dd
            D[a] = -wi * dt_ * b * dd
            D[a, 0] += -wi * t * bp * dd + wi * t * b * f
            B[a] = -wi * t * b * f
        return cell, Q, D, B

    def _wellrho(self, w, q):
        cs = [c["cell"] for c in w.conn if c["open"]]
        if not cs:
            return
        cs = np.array(cs)
        if w.kind == "INJ":
            w.rho = q["rho"][1][cs].mean() if w.phase == "WATER" else q["rho"][2][cs].mean()
        else:
            L = [q["Lo"][0][cs] / q["bo"][cs], q["Lw"][0][cs] / q["bw"][cs], q["Lg"][0][cs] / q["bg"][cs]]
            tot = sum(l.sum() for l in L) + 1e-12
            w.rho = sum((l * r[cs]).sum() for l, r in zip(L, q["rho"])) / tot

    @staticmethod
    def _rate(mode, Q, B=None):
        if mode == "ORAT":
            v = (1, 0, 0)
        elif mode == "WRAT":
            v = (0, 1, 0)
        elif mode == "GRAT":
            v = (0, 0, 1)
        elif mode == "LRAT":
            v = (1, 1, 0)
        elif mode == "RATE":
            v = (-1, -1, -1)
        return np.array(v, float)

    # ---------------- one timestep
    def _step(self, dt_):
        n = self.na
        p, sw, sg, rs, sat = self.p.copy(), self.sw.copy(), self.sg.copy(), self.rs.copy(), self.sat.copy()
        self._p = p
        q = self.props(p, sw, sg, rs, sat)
        M0 = q["M"]
        ws = [self.wells[k] for k in self.order if self.wells[k].open and any(c["open"] for c in self.wells[k].conn)]
        for w in ws:
            self._wellrho(w, q)
            c = [k["cell"] for k in w.conn if k["open"]]
            if w.bhp is None:
                w.bhp = p[c].mean() + (200 if w.kind == "INJ" else -100)
            if w.cur is None:
                w.cur = w.mode
            if w.cur == "BHP":
                w.bhp = w.bhplim
        bhp = np.array([w.bhp for w in ws])
        nw = len(ws)
        c1, c2, T = self.c1, self.c2, self.T
        rho0 = q["rho"]
        gam = [GRAV * 0.5 * (r[c1] + r[c2]) * self.dz12 for r in rho0]
        flips = [0] * nw
        for it in range(16):
            dphi = p[c2] - p[c1]
            pot = [dphi - gam[0],
                   dphi - (q["pcow"][0][c2] - q["pcow"][0][c1]) - gam[1],
                   dphi + (q["pcog"][0][c2] - q["pcog"][0][c1]) - gam[2]]
            # dpot/d(cell) : oil +-1 in p ; water also sw ; gas also sg
            R = [(a - b) / dt_ for a, b in zip(q["M"], M0)]
            diag = [d / dt_ for d in q["dM"]]             # 3 x (3,n)
            rows, cols, vals = [], [], []
            F, dF1, dF2 = [None] * 3, [None] * 3, [None] * 3
            for a, L in enumerate(("Lo", "Lw", "Lg")):
                v, d = q[L]
                up = np.where(pot[a] > 0, c2, c1)         # flow from 2 to 1 if pot > 0
                is2 = (pot[a] > 0)
                f = T * v[up] * pot[a]                     # rate into c1
                base = T * pot[a] * d[:, up]
                d1 = np.where(is2, 0.0, base)
                d2 = np.where(is2, base, 0.0)
                tv = T * v[up]
                d1[0] -= tv; d2[0] += tv
                if a == 1:
                    d1[1] += tv * q["pcow"][1][c1]; d2[1] -= tv * q["pcow"][1][c2]
                if a == 2:
                    d1[2] -= tv * q["pcog"][1][c1] * q["s"][c1]; d2[2] += tv * q["pcog"][1][c2] * q["s"][c2]
                F[a], dF1[a], dF2[a] = f, d1, d2
                if a == 0:
                    upo, is2o = up, is2
            rsu = q["rs"][upo]
            rd = F[0] * q["rsd"][:, upo]
            F[2] = F[2] + F[0] * rsu
            dF1[2] = dF1[2] + dF1[0] * rsu + np.where(is2o, 0.0, rd)
            dF2[2] = dF2[2] + dF2[0] * rsu + np.where(is2o, rd, 0.0)
            for a in range(3):
                R[a] = R[a] - np.bincount(c1, F[a], n) + np.bincount(c2, F[a], n)
                for v in range(3):
                    diag[a][v] -= np.bincount(c1, dF1[a][v], n)
                    diag[a][v] += np.bincount(c2, dF2[a][v], n)
                    rows += [3 * c1 + a, 3 * c2 + a]
                    cols += [3 * c2 + v, 3 * c1 + v]
                    vals += [-dF2[a][v], dF1[a][v]]
            # wells
            Rw = np.zeros(nw)
            for k, w in enumerate(ws):
                cell, Q, D, B = self._wellterms(w, q, bhp[k])
                tot = Q.sum(1)
                # control switching
                if flips[k] < 5 and it > 0:
                    if w.cur != "BHP":
                        lim = bhp[k] < w.bhplim - 1e-3 if w.kind == "PROD" else bhp[k] > w.bhplim + 1e-3
                        if lim:
                            w.cur, bhp[k] = "BHP", w.bhplim
                            flips[k] += 1
                            cell, Q, D, B = self._wellterms(w, q, bhp[k])
                    else:
                        for m, t in w.target.items():
                            if t is None or t <= 0:
                                continue
                            rr = float(self._rate(m, Q) @ Q.sum(1))
                            if rr > t * (1 + 1e-6):
                                w.cur = m
                                flips[k] += 1
                                break
                    tot = Q.sum(1)
                w._tot = tot
                for a in range(3):
                    R[a] = R[a] + np.bincount(cell, Q[a], n)
                    for v in range(3):
                        np.add.at(diag[a][v], cell, D[a, v])
                    rows.append(3 * cell + a); cols.append(np.full(len(cell), 3 * n + k)); vals.append(B[a])
                if w.cur == "BHP":
                    Rw[k] = bhp[k] - w.bhplim
                    rows.append([3 * n + k]); cols.append([3 * n + k]); vals.append([1.0])
                else:
                    v_ = self._rate(w.cur, Q)
                    Rw[k] = v_ @ tot - w.target[w.cur]
                    for v in range(3):
                        rows.append(np.full(len(cell), 3 * n + k)); cols.append(3 * cell + v)
                        vals.append(v_ @ D[:, v, :])
                    s = float(v_ @ B.sum(1))
                    if abs(s) < 1e-12:
                        s = -1e-12 if w.kind == "PROD" else 1e-12
                    rows.append([3 * n + k]); cols.append([3 * n + k]); vals.append([s])
            # convergence
            bo, bw, bg = q["bo"], q["bw"], q["bg"]
            pvn = q["pv"]
            e = [np.abs(R[0] / bo), np.abs(R[1] / bw), np.abs(R[2] / bg)]
            cnv = max((x * dt_ / pvn).max() for x in e)
            mb = max(abs((r / b).sum()) * dt_ / pvn.sum() for r, b in zip(R, (bo, bw, bg)))
            wl = max([abs(Rw[k]) / (max(abs(w.target.get(w.cur) or 1.0), 1e-6) if w.cur != "BHP" else 1.0) for k, w in enumerate(ws)] + [0])
            if it > 0 and cnv < 1e-3 and mb < 2e-7 and wl < 1e-4:
                for k, w in enumerate(ws):
                    w.bhp = bhp[k]
                    w.q = w._tot.copy()
                for nm in self.order:
                    if self.wells[nm] not in ws:
                        self.wells[nm].q = np.zeros(3)
                self.p, self.sw, self.sg, self.rs, self.sat = p, sw, sg, rs, sat
                return it
            for a in range(3):
                for v in range(3):
                    rows.append(3 * np.arange(n) + a); cols.append(3 * np.arange(n) + v); vals.append(diag[a][v])
            rhs = np.empty(3 * n + nw)
            rhs[0:3 * n:3], rhs[1:3 * n:3], rhs[2:3 * n:3] = -R[0], -R[1], -R[2]
            rhs[3 * n:] = -Rw
            A = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                              shape=(3 * n + nw, 3 * n + nw))
            # scale rows to pore-volume units
            sc = np.ones(3 * n + nw)
            sc[0:3 * n:3], sc[1:3 * n:3], sc[2:3 * n:3] = dt_ / pvn / bo, dt_ / pvn / bw, dt_ / pvn / bg
            A = sp.diags_array(sc) @ A
            try:
                du = spla.splu(sp.csc_matrix(A), permc_spec="COLAMD", diag_pivot_thresh=0.01).solve(rhs * sc)
            except RuntimeError:
                return -1
            if not np.isfinite(du).all():
                return -1
            dp, dsw, dx = du[0:3 * n:3], du[1:3 * n:3], du[2:3 * n:3]
            dsg = np.where(sat, dx, 0.0)
            f = np.minimum(1.0, 0.2 / np.maximum(np.maximum(np.abs(dsw), np.abs(dsg)), 1e-12))
            f = np.minimum(f, np.maximum(400.0, 0.3 * p) / np.maximum(np.abs(dp), 1e-9))
            p += np.clip(dp, -0.3 * p - 400, 0.3 * p + 400) * 1.0
            p = np.maximum(p, 15.0)
            self._p = p
            sw += f * dsw
            sg = np.where(sat, sg + f * dx, 0.0)
            rs = np.where(sat, rs, np.maximum(rs + np.clip(dx, -0.15, 0.15), 0.0))
            sw = np.clip(sw, min(self.swc, sw.min()) if False else self.swc, 1.0)
            rss = self.trs(p)[0]
            go_un = sat & (sg < 0)
            go_sat = (~sat) & (rs > rss * (1 + 1e-9))
            rs = np.where(sat, rss, rs)
            rs = np.where(go_un, rss * (1 - 1e-4), rs)
            sg = np.where(go_un, 0.0, sg)
            sg = np.where(go_sat, 1e-4, sg)
            rs = np.where(go_sat, rss, rs)
            sat = (sat & ~go_un) | go_sat
            sg = np.minimum(sg, 1 - sw)
            bhp = bhp + np.clip(du[3 * n:], -1500, 1500)
            bhp = np.maximum(bhp, 10.0)
            q = self.props(p, sw, sg, rs, sat)
        return -1

    # ---------------- save / restart
    def save(self, fn):
        d = dict(n=self.na, t=self.t, start=self.start, state=(self.p, self.sw, self.sg, self.rs, self.sat),
                 inplace0=self.inplace0, wells={k: w.__dict__ for k, w in self.wells.items()}, order=self.order)
        with open(fn, "wb") as f:
            pickle.dump(d, f)
        self.say(f"  {self.today()}  state saved to {os.path.basename(fn)}")

    def load(self, fn):
        with open(fn, "rb") as f:
            d = pickle.load(f)
        if d["n"] != self.na or d["start"] != self.start:
            raise ValueError("restart file belongs to a different grid or start date")
        self.p, self.sw, self.sg, self.rs, self.sat = d["state"]
        self.t, self.inplace0, self.order = d["t"], d["inplace0"], d["order"]
        self.wells = {}
        for k, a in d["wells"].items():
            w = Well(k, 0, 0, None)
            w.__dict__.update(a)
            self.wells[k] = w
        self.wrows, self.frows = [], []
        self._report()
        self.say(f"  restarted at {self.today()} from {os.path.basename(fn)}")

    # ---------------- run
    def advance(self, t1):
        while self.t < t1 - 1e-6:
            left = t1 - self.t
            h = min(self.dt, left)
            if left - h < 0.25 * h:
                h = left
            saved = [(w.cur, w.bhp) for w in self.wells.values()]
            it = self._step(h)
            if it < 0:
                for w, s in zip(self.wells.values(), saved):
                    w.cur, w.bhp = s
                self.dt = h / 3
                self.ncut += 1
                if self.dt < 1e-5:
                    raise RuntimeError(f"timestep below minimum at day {self.t:.2f}")
                continue
            self.t += h
            self.nstep += 1
            for w in self.wells.values():
                w.cum[:3] += np.maximum(w.q, 0) * h
                w.cum[3:] += np.maximum(-w.q, 0) * h
            self.dt = min(h * (2.0 if it <= 5 else 1.3 if it <= 8 else 0.8), self.dtmax)
            self._econ()

    def _econ(self):
        for w in self.wells.values():
            if w.kind == "PROD" and w.open and w.econ:
                o, wa, g = w.q
                why = ""
                if o < w.econ[0]:
                    why = f"oil rate {o:.2f} below {w.econ[0]:g}"
                elif w.econ[1] > 0 and wa / max(o + wa, 1e-9) > w.econ[1]:
                    why = f"water cut {wa / (o + wa):.3f} above {w.econ[1]:g}"
                elif w.econ[2] > 0 and g / max(o, 1e-9) > w.econ[2]:
                    why = f"GOR {g / o:.1f} above {w.econ[2]:g}"
                if why:
                    w.open = False
                    w.note = why
                    self.say(f"  {self.today()}  {w.name} shut in: {why}")

    def today(self):
        return self.start + dt.timedelta(days=round(self.t))

    def _pavg(self):
        so = 1 - self.sw
        hc = self.pv0 * so
        rho = 0.3
        pd_ = self.p - rho * (self.z - self.datum)
        return (pd_ * hc).sum() / hc.sum()

    def _report(self):
        d = self.today()
        rows = []
        for nm in self.order:
            w = self.wells[nm]
            on = w.open
            c = [k["cell"] for k in w.conn]
            kk = [k["wi"] for k in w.conn]
            wbp = np.average(self.p[c], weights=kk) if c else np.nan
            wb9 = self._wb9(w)
            rows.append([d, round(self.t, 3), nm, *(np.round(np.maximum(w.q, 0), 4)), *(np.round(np.maximum(-w.q[1:], 0), 4)),
                         round(w.bhp, 1) if (on and w.bhp) else np.nan, round(wbp, 1), round(wb9, 1),
                         *(np.round(w.cum[[0, 1, 2, 4, 5]], 2)), w.cur if on else "SHUT"])
        self.wrows += rows
        f = np.zeros(3); cum = np.zeros(6); inj = np.zeros(3)
        for w in self.wells.values():
            f += np.maximum(w.q, 0); inj += np.maximum(-w.q, 0); cum += w.cum
        ip = self.inplace()
        err = [(self.inplace0[0] - ip[0] - cum[0]) / self.inplace0[0],
               (self.inplace0[1] - ip[1] - cum[1] + cum[4]) / max(self.inplace0[1], 1),
               (self.inplace0[2] - ip[2] - cum[2] + cum[5]) / self.inplace0[2]]
        self.mbe = max(abs(e) for e in err)
        hc = self.pv0
        self.frows.append([d, round(self.t, 3), round(self._pavg(), 1), *np.round(f, 3), round(inj[1], 3), round(inj[2], 3),
                           *np.round(cum[[0, 1, 2, 4, 5]], 2), round(cum[0] / self.inplace0[0], 5),
                           round((self.sg * hc).sum() / hc.sum(), 4), round((self.sw * hc).sum() / hc.sum(), 4),
                           float(f"{self.mbe:.2e}")])

    def _wb9(self, w):
        nx, ny, nz = self.dims
        cs = []
        for k in {q["k"] - 1 for q in w.conn}:
            s = self.idx[k, max(0, w.j - 1):w.j + 2, max(0, w.i - 1):w.i + 2].ravel()
            cs += [c for c in s if c >= 0]
        return np.average(self.p[cs], weights=self.pv0[cs]) if cs else np.nan

    def dump(self, tag):
        nx, ny, nz = self.dims
        k, j, i = np.where(self.act)
        pd.DataFrame(dict(I=i + 1, J=j + 1, K=k + 1, DEPTH=np.round(self.z, 1), PORV=np.round(self.pv0, 1),
                          PRES=np.round(self.p, 1), SWAT=np.round(self.sw, 4), SGAS=np.round(self.sg, 4),
                          SOIL=np.round(1 - self.sw - self.sg, 4), RS=np.round(self.rs, 4))).to_csv(
            f"{self.root}_{tag}.arrays.csv", index=False)

    def run(self, write=True):
        self.root = os.path.splitext(self.path)[0]
        self.t, self.dt, self.dtmax = 0.0, 1.0, 92.0
        self.nstep = self.ncut = 0
        self.wrows, self.frows = [], []
        self.mbe = 0
        o, w_, g = self.inplace0
        self.say(f"POOLSIM 3.4   {os.path.basename(self.path)}   {self.na} active cells")
        self.say(f"  pore volume {self.pv0.sum() / 1e6:.4f} MMrb   OOIP {o / 1e6:.4f} MMstb   "
                 f"solution gas {g / 1e6:.4f} Bscf   p(datum) {np.interp(self.datum, *self._pz()):.0f} psia")
        self._report()
        for kw, recs in self.sched:
            if kw == "DATES":
                for r in recs:
                    t1 = (_date(r) - self.start).days
                    if t1 > self.t:
                        self.advance(t1)
                        self._report()
            elif kw == "TSTEP":
                for v in recs[0]:
                    self.advance(self.t + float(v))
                    self._report()
            elif kw == "SAVE":
                self.save(f"{self.root}_{self.today().isoformat()}.save")
            elif kw == "RESTART":
                self.load(os.path.join(os.path.dirname(os.path.abspath(self.path)), recs[0][0]))
            elif kw == "ARRAYS":
                if write:
                    self.dump(self.today().isoformat())
            elif kw in ("WELSPECS", "COMPDAT", "WCONHIST", "WCONPROD", "WCONINJE", "WECON", "WELOPEN"):
                self._apply(kw, recs)
                if kw != "WELSPECS" and kw != "COMPDAT":
                    self.dt = min(self.dt, 10.0)
        wc = ["DATE", "DAYS", "WELL", "WOPR", "WWPR", "WGPR", "WWIR", "WGIR", "WBHP", "WBP", "WBP9",
              "WOPT", "WWPT", "WGPT", "WWIT", "WGIT", "CONTROL"]
        fc = ["DATE", "DAYS", "FPR", "FOPR", "FWPR", "FGPR", "FWIR", "FGIR", "FOPT", "FWPT", "FGPT", "FWIT", "FGIT",
              "FOE", "FSG", "FSW", "MBE"]
        self.wsum = pd.DataFrame(self.wrows, columns=wc)
        self.fsum = pd.DataFrame(self.frows, columns=fc)
        self.say(f"  finished {self.today()}   {self.nstep} steps, {self.ncut} cuts   "
                 f"Np {self.fsum.FOPT.iloc[-1] / 1e3:.1f} Mstb   FPR {self.fsum.FPR.iloc[-1]:.0f} psia   "
                 f"worst material-balance error {self.fsum.MBE.max():.1e}")
        if write:
            self.wsum.to_csv(self.root + ".wells.csv", index=False)
            self.fsum.to_csv(self.root + ".field.csv", index=False)
            with open(self.root + ".prt", "w") as f:
                f.write("\n".join(self.log) + "\n")
        return self

    def _pz(self):
        k = np.argsort(self.z)
        z, i = np.unique(self.z[k], return_index=True)
        return z, self.p[k][i]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    s = PoolSim(sys.argv[1])
    if "--check" in sys.argv:
        o, w_, g = s.inplace0
        print(f"{s.na} active cells   PV {s.pv0.sum() / 1e6:.4f} MMrb   OOIP {o / 1e6:.4f} MMstb   "
              f"water {w_ / 1e6:.4f} MMstb   solution gas {g / 1e6:.4f} Bscf")
    else:
        s.run()
