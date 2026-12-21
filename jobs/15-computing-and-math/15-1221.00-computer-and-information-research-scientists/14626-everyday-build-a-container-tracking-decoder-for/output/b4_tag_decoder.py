#!/usr/bin/env python3
"""
b4_tag_decoder.py - Building 4 container tracking from BLE tag readings
=======================================================================

Reads one night's tag file and works out, for every container on the
cool-chain manifest, which zone it was in and when. Writes the visit log and
prints the out-of-cooler clock (CC-14) for each container.

Needs Python 3.9 or later with numpy, pandas, scipy and openpyxl.
A 17-container night takes about a minute on an ordinary PC.


HOW TO RUN A NIGHT
------------------
    python b4_tag_decoder.py night_2026-07-08.csv \
        --config   site_config.json \
        --survey   survey_jun23-24.csv \
        --manifest coolchain_manifest_2026-07-08.xlsx \
        --outage   "GW13,2026-07-09 01:12:00,2026-07-09 02:03:00" \
        --out      visit_log_2026-07-08.csv \
        --clock    clock_2026-07-08.csv

  --outage   A gateway that was switched off, as "gateway,start,end". Repeat it
             for each outage. ALWAYS GIVE THESE. Left out, the program takes a
             silent gateway to mean the container has moved away from it.
  --outages  The same thing from a CSV with columns gateway,start,end.
  --clock    Optional. Saves the out-of-cooler table that is printed on screen.

HOW TO RE-SCORE THE TEST RUNS
-----------------------------
    python b4_tag_decoder.py runs_rssi.csv --config site_config.json \
        --survey survey_jun23-24.csv --truth runs_truth.csv

  The truth file is used only to mark the answers. It never reaches the decoder.

WHAT THE FILES MUST LOOK LIKE
-----------------------------
  Night file  ts, tag_id and one column per gateway (dBm, blank = not heard).
              Exact duplicate rows are dropped. A run_id column is accepted.
  Survey      ts, tag_id, zone, spot, x_m, y_m and one column per gateway.
  Manifest    Any sheet row holding the headings Tag, ULD, Assigned cooler and
              Limit (min); the rows below it are read. Give a re-tagged
              container both tags in one cell: "BT-0428 / BT-0452".
  Tags in the night file but not on the manifest (the reference tag, for one)
  are left out of the log and listed on screen.

VISIT LOG
---------
  uld, tag_id, zone, enter_ts, exit_ts, minutes. One row per continuous stay,
  sorted by ULD then enter time. exit_ts equals the next enter_ts. Where rows
  are missing the container stays in the zone of the last row (CC-14), and the
  last row counts for 15 seconds.

READ THE MESSAGES
-----------------
  Lines starting "CHECK:" need a person: a tag with no rows, a gateway that
  looks as if it was off but was not declared, a step in the log that skips a
  zone because rows were missing.

WHEN TO RE-SURVEY
-----------------
  The signal model is refitted from the survey and site config on every run.
  Nothing is stored between runs. If a gateway moves or a wall changes, update
  site_config.json and take a new survey.

METHOD, IN SHORT
----------------
  Hidden Markov model. The hidden state is a 5 m square of floor inside a zone.
  1. Signal model: strength falls with log distance and by a fixed loss per
     wall crossed. Fitted to the survey by maximum likelihood; a blank counts
     as "weaker than -92 dBm", not as missing.
  2. Movement model: zones change only through the openings in the config, at
     rates set by each zone's typical stay.
  3. Viterbi search for the single most likely path through the whole night.
  4. 200 random paths drawn from the same model give the low-high range on each
     clock.
"""
import argparse
import json
import re
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import log_ndtr

# ---------------------------------------------------------------------------
# Settings. Set from the survey, the notes and simulated shifts. The 12 runs
# were not used to choose any of them.
# ---------------------------------------------------------------------------
INSULATED = ("CRT", "COL")      # zones with insulated panel walls (dwg K7-B4-110)
OUTDOOR = ("RMW", "RME")        # zones outside the building wall
NO_WALL = (("AIW", "AIE"),)     # neighbours with no wall between them
TAG_HEIGHT_M = 1.0              # assumed height of the tag above the floor
HEARING_LIMIT = -92             # gateways drop anything weaker than this (dBm)
CELL_M = 5.0                    # size of the floor squares
EVIDENCE_WEIGHT = 0.5           # successive windows are not independent: share of
                                # each window's evidence that is counted
P_BLOCKED = 0.05                # chance a gateway is blocked by a nearby load
BLOCK_LOSS_DB = 12.0            # loss when it is
P_LOST_ROW = 0.001              # chance a row is lost for no radio reason
REACH_M = 8.0                   # distance scale of a move within one window
TAG_OFFSETS_DB = range(-8, 9, 2)  # strong/weak tag settings tried for each tag
TAG_OFFSET_SD_DB = 3.0          # expected spread of those
N_PATHS = 200                   # random paths behind the low-high range
SEED = 4                        # fixed, so a re-run gives identical output


def check(msg):
    print("CHECK: " + msg)


# ---------------------------------------------------------------------------
# Site
# ---------------------------------------------------------------------------
class Site:
    """Zones, openings, gateways, walls and the grid of floor squares."""

    def __init__(self, path):
        with open(path) as fh:
            cfg = json.load(fh)
        self.step = int(cfg.get("window_s", 15))
        self.zones = [z["code"] for z in cfg["zones"]]
        self.rect = np.array([z["rect"] for z in cfg["zones"]], float)
        self.stay = np.array([z["typical_stay_min"] for z in cfg["zones"]], float)
        ix = {c: i for i, c in enumerate(self.zones)}
        self.index = ix
        self.gws = [g["id"] for g in cfg["gateways"]]
        self.gxyh = np.array([[g["x"], g["y"], g["height_m"]]
                              for g in cfg["gateways"]], float)
        self.home = np.array([ix[g["home_zone"]] for g in cfg["gateways"]])
        self.doors = [(ix[o["zones"][0]], ix[o["zones"][1]], o["x"], o["y"])
                      for o in cfg["openings"]]
        self.adjacent = {(a, b) for a, b, _, _ in self.doors}
        self.adjacent |= {(b, a) for a, b in self.adjacent}
        self.walls = self._find_walls()
        xy, cz = [], []
        for i, (x0, y0, x1, y1) in enumerate(self.rect):
            nx = max(2, round((x1 - x0) / CELL_M))
            ny = max(2, round((y1 - y0) / CELL_M))
            for a in range(nx):
                for b in range(ny):
                    xy.append((x0 + (a + .5) * (x1 - x0) / nx,
                               y0 + (b + .5) * (y1 - y0) / ny))
                    cz.append(i)
        self.cell_xy = np.array(xy)
        self.cell_zone = np.array(cz)

    def _find_walls(self):
        """Shared zone edges. Kind 0 = interior, 1 = insulated, 2 = outside wall."""
        walls = []
        for i, zi in enumerate(self.zones):
            for j in range(i + 1, len(self.zones)):
                zj = self.zones[j]
                if (zi, zj) in NO_WALL or (zj, zi) in NO_WALL:
                    continue
                if zi in OUTDOOR and zj in OUTDOOR:
                    continue
                kind = (1 if zi in INSULATED or zj in INSULATED
                        else 2 if (zi in OUTDOOR) != (zj in OUTDOOR) else 0)
                a, b = self.rect[i], self.rect[j]
                for ax in (0, 1):
                    lo = max(a[1 - ax], b[1 - ax])
                    hi = min(a[3 - ax], b[3 - ax])
                    for u, v in ((a[2 + ax], b[ax]), (b[2 + ax], a[ax])):
                        if u == v and hi > lo:
                            walls.append((ax, u, lo, hi, kind))
        return walls

    def features(self, xy):
        """Per point and gateway: 10 log10(distance), then walls crossed by kind."""
        xy = np.asarray(xy, float)
        F = np.zeros((len(xy), len(self.gws), 4))
        for k, (gx, gy, gh) in enumerate(self.gxyh):
            F[:, k, 0] = 5 * np.log10((xy[:, 0] - gx) ** 2 + (xy[:, 1] - gy) ** 2
                                      + (gh - TAG_HEIGHT_M) ** 2)
            for ax, c, lo, hi, kind in self.walls:
                p, q = xy[:, ax], xy[:, 1 - ax]
                gp, gq = (gx, gy) if ax == 0 else (gy, gx)
                crosses = (p - c) * (gp - c) < 0
                with np.errstate(divide="ignore", invalid="ignore"):
                    at = q + (gq - q) * (c - p) / (gp - p)
                F[:, k, 1 + kind] += crosses & (at >= lo) & (at < hi)
        return F


# ---------------------------------------------------------------------------
# Signal model
# ---------------------------------------------------------------------------
def log_normal(d, sd):
    return -0.5 * (d / sd) ** 2 - np.log(sd) - 0.5 * np.log(2 * np.pi)


def fit_signal(site, survey):
    """Maximum likelihood fit of strength against distance and walls.

    dBm = level of gateway - slope * 10 log10(distance) - wall losses + noise,
    with a blank treated as a reading below the hearing limit."""
    R = survey[site.gws].to_numpy(float)
    F = site.features(survey[["x_m", "y_m"]].to_numpy())
    K = len(site.gws)
    heard = np.isfinite(R)
    Y = np.where(heard, R, 0.0)
    cut = HEARING_LIMIT - 0.5

    def loss(p):
        sd = np.exp(p[-1])
        M = p[:K] - F @ p[K:K + 4]
        z, c = (Y - M) / sd, (cut - M) / sd
        lc = log_ndtr(c)
        L = np.where(heard, log_normal(Y - M, sd), lc)
        h = np.exp(log_normal(c, 1.0) - lc)
        dM = np.where(heard, z / sd, -h / sd)
        ds = np.where(heard, z * z - 1, -h * c)
        grad = np.r_[dM.sum(0), -(dM[:, :, None] * F).sum((0, 1)), ds.sum()]
        return -L.sum(), -grad

    start = np.r_[np.full(K, -40.0), 2.5, 3, 5, 7, np.log(5)]
    r = minimize(loss, start, jac=True, method="L-BFGS-B",
                 options={"maxiter": 5000})
    if not r.success:
        check("signal fit did not settle: %s" % r.message)
    return {"level": r.x[:K], "slopes": r.x[K:K + 4], "sd": float(np.exp(r.x[-1]))}


# ---------------------------------------------------------------------------
# Decoder
# ---------------------------------------------------------------------------
class Decoder:
    def __init__(self, site, signal):
        self.site, self.sd = site, signal["sd"]
        self.mean = signal["level"] - site.features(site.cell_xy) @ signal["slopes"]
        self._tables = {}
        self._build_movement()

    def _build_movement(self):
        """Chance of going from each floor square to each other in one window."""
        s = self.site
        xy, cz, n = s.cell_xy, s.cell_zone, len(s.cell_zone)
        gap = np.hypot(xy[:, None, 0] - xy[None, :, 0], xy[:, None, 1] - xy[None, :, 1])
        win = s.step / 60.0
        n_doors = np.zeros(len(s.zones))
        for a, b, _, _ in s.doors:
            n_doors[a] += 1
            n_doors[b] += 1
        inside, leave = np.zeros((n, n)), np.zeros((n, n))
        for i in range(len(s.zones)):
            I = np.where(cz == i)[0]
            # about four shifts of position per typical stay
            shift = np.clip(4 * win / s.stay[i], 0.05, 0.5)
            K = np.exp(-gap[np.ix_(I, I)] / REACH_M)
            K /= K.sum(1, keepdims=True)
            inside[np.ix_(I, I)] = shift * K + (1 - shift) * np.eye(len(I))
        for a, b, x, y in s.doors:
            near = np.exp(-np.hypot(xy[:, 0] - x, xy[:, 1] - y) / REACH_M)
            for u, v in ((a, b), (b, a)):
                I, J = np.where(cz == u)[0], np.where(cz == v)[0]
                # averages to 1 / typical stay over the zone, higher at the door
                out = near[I] / near[I].mean() * win / s.stay[u] / n_doors[u]
                leave[np.ix_(I, J)] += (np.minimum(out, 0.8)[:, None]
                                        * near[J] / near[J].sum())
        total = leave.sum(1)
        leave *= np.minimum(1, 0.9 / np.maximum(total, 1e-12))[:, None]
        self.T = inside * (1 - leave.sum(1))[:, None] + leave
        size = np.bincount(cz)
        self.start = 1.0 / size[cz] / len(s.zones)
        with np.errstate(divide="ignore"):
            self.logT_to = np.log(self.T).T.copy()

    def _table(self, offset):
        """Log chance of every possible reading, per square and gateway."""
        if offset not in self._tables:
            v = np.arange(HEARING_LIMIT, -19)
            mu, sd = self.mean + offset, self.sd
            sdb, cut = 1.3 * sd, HEARING_LIMIT - 0.5
            clear, block = np.log(1 - P_BLOCKED), np.log(P_BLOCKED)
            t = np.empty((len(v) + 1,) + mu.shape)
            d = v[:, None, None] - mu
            t[:-1] = np.logaddexp(clear + log_normal(d, sd),
                                  block + log_normal(d + BLOCK_LOSS_DB, sdb))
            t[-1] = np.logaddexp(clear + log_ndtr((cut - mu) / sd),
                                 block + log_ndtr((cut - mu + BLOCK_LOSS_DB) / sdb))
            self._tables[offset] = t
        return self._tables[offset]

    def evidence(self, R, on, offset):
        t = self._table(offset)
        blank = len(t) - 1
        i = np.where(np.isfinite(R),
                     np.clip(np.round(np.nan_to_num(R)) - HEARING_LIMIT, 0, blank - 1),
                     blank).astype(int)
        E = np.zeros((len(R), self.mean.shape[0]))
        for k in range(R.shape[1]):
            E += t[i[:, k], :, k] * on[:, k][:, None]     # a gateway that is off says nothing
        silent = ~np.isfinite(R).any(1)
        E[silent] = np.logaddexp(np.log(P_LOST_ROW), E[silent])
        return EVIDENCE_WEIGHT * E

    def forward(self, E):
        A, p, ll = np.empty_like(E), self.start, 0.0
        for t in range(len(E)):
            if t:
                p = p @ self.T
            m = E[t].max()
            p = p * np.exp(E[t] - m)
            c = p.sum()
            p = p / c
            A[t] = p
            ll += np.log(c) + m
        return A, ll

    def best_path(self, E):
        n, S = E.shape
        back, r = np.zeros((n, S), np.int32), np.arange(S)
        v = np.log(self.start) + E[0]
        for t in range(1, n):
            q = self.logT_to + v
            b = q.argmax(1)
            back[t] = b
            v = q[r, b] + E[t]
        path = np.empty(n, int)
        path[-1] = v.argmax()
        for t in range(n - 1, 0, -1):
            path[t - 1] = back[t, path[t]]
        return path

    def random_paths(self, A, rng):
        n, S = A.shape
        X = np.empty((N_PATHS, n), np.int32)
        X[:, -1] = rng.choice(S, N_PATHS, p=A[-1] / A[-1].sum())
        for t in range(n - 2, -1, -1):
            for u in np.unique(X[:, t + 1]):
                hit = X[:, t + 1] == u
                p = A[t] * self.T[:, u]
                X[hit, t] = rng.choice(S, hit.sum(), p=p / p.sum())
        return X

    def tag_offset(self, R, on):
        """How strong or weak this tag is, judged from its own readings."""
        score = {}
        for o in TAG_OFFSETS_DB:
            score[o] = (self.forward(self.evidence(R, on, o))[1]
                        - 0.5 * (o / TAG_OFFSET_SD_DB) ** 2)
        return max(score, key=score.get)

    def decode(self, track, rng=None):
        """track: dict from make_track. Returns zone per window, CC-14 gaps applied."""
        R, on, tag = track["R"], track["on"], track["tag"]
        E = np.zeros((len(R), self.mean.shape[0]))       # between two tags: no evidence
        for j in range(len(track["tags"])):
            w = np.where(tag == j)[0]
            if len(w):
                w = np.arange(w[0], w[-1] + 1)
                w = w[(tag[w] == j) | (tag[w] < 0)]
                E[w] = self.evidence(R[w], on[w], self.tag_offset(R[w], on[w]))
        cz = self.site.cell_zone
        zone = hold_gaps(cz[self.best_path(E)], track["row"])
        if rng is None:
            return zone, None
        X = cz[self.random_paths(self.forward(E)[0], rng)]
        return zone, np.array([hold_gaps(x, track["row"]) for x in X])


def hold_gaps(zone, has_row):
    """CC-14: through missing rows the container stays in the zone of the last row."""
    last = np.maximum.accumulate(np.where(has_row, np.arange(len(zone)), 0))
    return zone[last]


def strongest_gateway(site, track):
    """The dashboard's rule today. Ties go to the lower gateway number."""
    pick = np.argmax(np.where(np.isfinite(track["R"]), track["R"], -999), 1)
    return hold_gaps(site.home[pick], track["row"])


# ---------------------------------------------------------------------------
# Files in
# ---------------------------------------------------------------------------
def read_tags(path, site):
    d = pd.read_csv(path, dtype={"tag_id": str})
    missing = [c for c in ["ts", "tag_id"] + site.gws if c not in d.columns]
    if missing:
        sys.exit("%s has no column(s): %s" % (path, ", ".join(missing)))
    n = len(d)
    d = d.drop_duplicates()
    if n > len(d):
        print("Dropped %d duplicate rows." % (n - len(d)))
    d["ts"] = pd.to_datetime(d["ts"])
    d["tag_id"] = d["tag_id"].str.strip()
    key = (["run_id"] if "run_id" in d else []) + ["tag_id", "ts"]
    clash = d.duplicated(key).sum()
    if clash:
        check("%d rows repeat a tag and time with different readings; "
              "the first of each was kept." % clash)
        d = d.drop_duplicates(key)
    off = (d["ts"].dt.hour * 3600 + d["ts"].dt.minute * 60 + d["ts"].dt.second) % site.step
    if off.any():
        check("%d rows do not start on a %d-second mark; moved back to it."
              % ((off > 0).sum(), site.step))
        d["ts"] = d["ts"] - pd.to_timedelta(off, unit="s")
        d = d.drop_duplicates(key)
    return d.sort_values("ts")


def read_manifest(path):
    sheets = pd.read_excel(path, sheet_name=None, header=None, dtype=object)
    want = {"tag": "tag", "uld": "uld", "assigned cooler": "cooler", "limit (min)": "limit"}
    for raw in sheets.values():
        for r in range(len(raw)):
            head = [str(x).strip().lower() for x in raw.iloc[r]]
            if all(w in head for w in want):
                m = raw.iloc[r + 1:, [head.index(w) for w in want]].copy()
                m.columns = list(want.values())
                m = m.dropna(subset=["tag", "uld"])
                m["tags"] = [re.split(r"\s*[/,;]\s*", str(t).strip()) for t in m["tag"]]
                for c in ("uld", "cooler"):
                    m[c] = m[c].astype(str).str.strip()
                m["limit"] = pd.to_numeric(m["limit"])
                return m.reset_index(drop=True)
    sys.exit("No row in %s holds the headings Tag, ULD, Assigned cooler, Limit (min)." % path)


def read_outages(args, site):
    out = []
    for text in args.outage or []:
        p = [x.strip() for x in text.split(",")]
        if len(p) != 3:
            sys.exit('--outage needs "gateway,start,end", got: ' + text)
        out.append(p)
    if args.outages:
        o = pd.read_csv(args.outages, dtype=str)
        out += o[["gateway", "start", "end"]].values.tolist()
    res = []
    for g, a, b in out:
        if g not in site.gws:
            sys.exit("Outage names an unknown gateway: " + g)
        a, b = pd.Timestamp(a), pd.Timestamp(b)
        if not b > a:
            sys.exit("Outage for %s ends before it starts." % g)
        res.append((g, a, b))
    return res


def make_track(site, rows, tags, outages):
    """Put one container's rows on a full 15-second grid."""
    step = pd.Timedelta(seconds=site.step)
    first = {t: rows.loc[rows.tag_id == t, "ts"].min() for t in tags}
    tags = sorted([t for t in tags if pd.notna(first[t])], key=first.get)
    grid = pd.date_range(rows.ts.min(), rows.ts.max(), freq=step)
    R = np.full((len(grid), len(site.gws)), np.nan)
    tag = np.full(len(grid), -1)
    for j, t in enumerate(tags):                        # a later tag replaces an earlier one
        d = rows[rows.tag_id == t]
        i = ((d.ts - grid[0]) // step).to_numpy()
        R[i] = d[site.gws].to_numpy(float)
        tag[i] = j
    on = np.ones(R.shape, bool)
    for g, a, b in outages:
        k = site.gws.index(g)
        dead = (grid + step > a) & (grid < b)
        on[dead, k] = False
    return {"grid": grid, "R": R, "on": on, "tag": tag, "tags": tags, "row": tag >= 0}


def look_for_outages(site, rows, outages):
    """Warn when a gateway hearing several tags well goes silent for all of them at once."""
    five = pd.Timedelta(minutes=5)
    for g in site.gws:
        h = rows.loc[rows[g].notna(), ["ts", "tag_id"]]
        t = h.ts.drop_duplicates().to_numpy()
        for i in np.where(np.diff(t) >= np.timedelta64(10, "m"))[0]:
            a, b = pd.Timestamp(t[i]), pd.Timestamp(t[i + 1])
            near = h[rows.loc[h.index, g] >= HEARING_LIMIT + 10]
            before = set(near.tag_id[(near.ts > a - five) & (near.ts <= a)])
            after = set(near.tag_id[(near.ts >= b) & (near.ts < b + five)])
            known = any(q == g and s < b and e > a for q, s, e in outages)
            if len(before & after) >= 2 and not known:
                check("%s heard nothing from %s to %s though %d tags were near it before and "
                      "after. If it was off, re-run with --outage." % (g, a, b, len(before & after)))


# ---------------------------------------------------------------------------
# Results out
# ---------------------------------------------------------------------------
def stays(site, uld, track, zone):
    grid, step = track["grid"], pd.Timedelta(seconds=site.step)
    cut = np.r_[0, np.where(np.diff(zone))[0] + 1, len(zone)]
    edge = list(grid[cut[:-1]]) + [grid[-1] + step]
    rows = []
    for n, i in enumerate(cut[:-1]):
        if n and (zone[i - 1], zone[i]) not in site.adjacent:
            check("%s goes %s to %s at %s with no opening between them (rows missing just before)."
                  % (uld, site.zones[zone[i - 1]], site.zones[zone[i]], edge[n]))
        rows.append({"uld": uld, "tag_id": track["tags"][track["tag"][i]],
                     "zone": site.zones[zone[i]], "enter_ts": edge[n], "exit_ts": edge[n + 1],
                     "minutes": round((edge[n + 1] - edge[n]).total_seconds() / 60, 2)})
    return rows


def run_night(args, site, dec, rows, outages):
    man = read_manifest(args.manifest)
    listed = {t for ts in man["tags"] for t in ts}
    extra = sorted(set(rows.tag_id) - listed)
    if extra:
        print("Not on the manifest, left out: " + ", ".join(extra))
    look_for_outages(site, rows, outages)
    rng = np.random.default_rng(SEED)
    log, clock = [], []
    for m in man.itertuples():
        for t in m.tags:
            if t not in set(rows.tag_id):
                check("%s (%s) has no rows in this file." % (t, m.uld))
        d = rows[rows.tag_id.isin(m.tags)]
        if d.empty:
            continue
        if m.cooler not in site.index:
            sys.exit("%s is assigned to %s, which is not a zone." % (m.uld, m.cooler))
        band, per = site.index[m.cooler], site.step / 60
        tr = make_track(site, d, m.tags, outages)
        zone, paths = dec.decode(tr, rng)
        log += stays(site, m.uld, tr, zone)
        out = (zone != band).sum() * per
        lo, hi = np.percentile((paths != band).sum(1) * per, [2.5, 97.5])
        now = strongest_gateway(site, tr)
        dash = (now != band).sum() * per
        clock.append({"uld": m.uld, "tag": " / ".join(m.tags), "cooler": m.cooler,
                      "limit_min": m.limit, "on_site_min": len(zone) * per, "out_min": out,
                      "low": round(lo, 2), "high": round(hi, 2), "over": "YES" if out > m.limit else "",
                      "zone_changes": int((np.diff(zone) != 0).sum()),
                      "dashboard_out_min": dash,
                      "dashboard_over": "YES" if dash > m.limit else "",
                      "dashboard_changes": int((np.diff(now) != 0).sum())})
    log = pd.DataFrame(log).sort_values(["uld", "enter_ts"])
    log.to_csv(args.out, index=False, date_format="%Y-%m-%d %H:%M:%S", float_format="%.2f")
    clock = pd.DataFrame(clock)
    print("\nOut-of-cooler clock (minutes)\n" + clock.to_string(index=False))
    if args.clock:
        clock.to_csv(args.clock, index=False)
    print("\n%d stays for %d containers written to %s" % (len(log), log.uld.nunique(), args.out))


def run_scoring(args, site, dec, rows, outages):
    truth = pd.read_csv(args.truth, parse_dates=["enter_ts", "exit_ts"])
    if "run_id" not in rows:
        sys.exit("Scoring needs a run_id column in the readings file.")
    res, tally = [], []
    for run, d in rows.groupby("run_id"):
        tr = make_track(site, d, sorted(d.tag_id.unique()), outages)
        zone, _ = dec.decode(tr)
        now = strongest_gateway(site, tr)
        t = truth[truth.run_id == run].sort_values("enter_ts")          # marking starts here
        i = np.searchsorted(t.enter_ts.to_numpy(), tr["grid"].to_numpy(), side="right") - 1
        real = np.array([site.index[z] for z in t.zone])[i]
        cooler = t.band.iloc[0]
        mins = (t.exit_ts - t.enter_ts).dt.total_seconds() / 60
        out = mins[t.zone != cooler].sum()
        r = {"run": run, "cooler": cooler, "windows": int(tr["row"].sum()),
             "true_changes": len(t) - 1, "true_out": round(out, 2)}
        for name, z in (("decoder", zone), ("dashboard", now)):
            good = (z == real)[tr["row"]]
            o = (z != site.index[cooler]).sum() * site.step / 60
            r.update({name + "_acc": round(100 * good.mean(), 1),
                      name + "_changes": int((np.diff(z) != 0).sum()),
                      name + "_out": o, name + "_err": round(o - out, 2)})
            tally.append((name, good.sum(), len(good), abs(o - out)))
        res.append(r)
        if args.windows:
            pd.DataFrame({"run": run, "ts": tr["grid"], "truth": [site.zones[q] for q in real],
                          "decoder": [site.zones[q] for q in zone],
                          "dashboard": [site.zones[q] for q in now]}).to_csv(
                args.windows, index=False, mode="w" if len(res) == 1 else "a", header=len(res) == 1)
    print("\n" + pd.DataFrame(res).to_string(index=False))
    t = pd.DataFrame(tally, columns=["m", "good", "n", "err"])
    for name, q in t.groupby("m"):
        acc, worst = 100 * q.good.sum() / q.n.sum(), q.err.max()
        print("%-10s zone accuracy %.1f%%, worst clock error %.2f min, runs beyond 3 min: %d -> %s"
              % (name, acc, worst, (q.err > 3).sum(),
                 "CLEARS the bar" if acc >= 90 and worst <= 3 else "does NOT clear the bar"))


def main():
    ap = argparse.ArgumentParser(description="Decode Building 4 BLE tag readings into zone visits.",
                                 epilog="Full instructions are at the top of this file.")
    ap.add_argument("tags", help="night file (or runs file with --truth)")
    ap.add_argument("--config", required=True, help="site_config.json")
    ap.add_argument("--survey", required=True, help="stationary survey CSV")
    ap.add_argument("--manifest", help="cool-chain manifest (xlsx)")
    ap.add_argument("--out", default="visit_log.csv", help="visit log to write")
    ap.add_argument("--clock", help="also save the out-of-cooler table here (CSV)")
    ap.add_argument("--outage", action="append", metavar="GW,START,END")
    ap.add_argument("--outages", help="CSV with columns gateway,start,end")
    ap.add_argument("--truth", help="score against this truth file instead of writing a log")
    ap.add_argument("--windows", help="with --truth: save the window-by-window comparison here")
    args = ap.parse_args()
    if not args.truth and not args.manifest:
        ap.error("--manifest is needed unless --truth is given")

    site = Site(args.config)
    outages = read_outages(args, site)
    signal = fit_signal(site, pd.read_csv(args.survey))
    b = signal["slopes"]
    print("Signal model from the survey: loss %.1f dB per tenfold distance, interior wall %.1f dB, "
          "insulated wall %.1f dB, outside wall %.1f dB, scatter %.1f dB."
          % (10 * b[0], b[1], b[2], b[3], signal["sd"]))
    dec = Decoder(site, signal)
    rows = read_tags(args.tags, site)
    (run_scoring if args.truth else run_night)(args, site, dec, rows, outages)


if __name__ == "__main__":
    main()
