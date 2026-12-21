"""
Kettleson Lake 2026 creel survey: draw of the season schedule.

The number of shifts of each kind is fixed in advance (ALLOC, LATE). Every way of putting
them on the calendar that breaks no crew rule is counted, week by week, and one is drawn
with all legal seasons equally likely. The same counts give the exact probability that a
date is worked with a given shift type. Nothing is simulated here.

Rules built in (F-12 Rev 4 and the crew notes): one shift a day for Olga, at most five a week
(four here, five in one week), two days off in a row Monday-Sunday, nine hours between
paid shifts, two aboard after sunset, Omar two evenings a week from June 1 to Aug 28, Emeka
six evenings outside those dates and no more than one a week, both opener days worked.

Shift types   E  on the water 06:00-13:00 (from sunrise once that is later), lead alone
              L  13:00-20:00 to Aug 28, 13:00-19:00 from Aug 29, lead alone
              V  17:00-24:00, lead and a second person
"""
import datetime as dt
import numpy as np

START = dt.date(2026, 5, 9)
NDAY = 142
DATES = [START + dt.timedelta(days=k) for k in range(NDAY)]
IDX = {d: k for k, d in enumerate(DATES)}
HOLIDAYS = {dt.date(2026, 5, 25), dt.date(2026, 7, 3), dt.date(2026, 9, 7)}
LEAGUE = [dt.date(2026, 6, 3) + dt.timedelta(days=7 * k) for k in range(13)]
CLASSIC = dt.date(2026, 6, 13)
FIREWORKS = dt.date(2026, 7, 4)          # north basin shut 21:00-23:00: no V
LATE_SEASON = dt.date(2026, 8, 29)       # evening block starts 19:00 from here
OMAR = (dt.date(2026, 6, 1), dt.date(2026, 8, 28))

DOW = np.array([d.weekday() for d in DATES])
WE = np.array([d.weekday() >= 5 or d in HOLIDAYS for d in DATES])
ISLEAGUE = np.array([d in LEAGUE for d in DATES])
MONTH = np.array([d.month for d in DATES])
# week 0 = opener weekend; week 1 = May 11-17; ... week 20 = Sep 21-27
WEEK = np.array([0 if k < 2 else 1 + (k - 2) // 7 for k in range(NDAY)])
TYPES = "ELV"

# Sunset by week (F-12 Rev 4, Appendix B); index = weeks since Sat May 9
SUNSET = ["20:40", "20:49", "20:57", "21:04", "21:10", "21:14", "21:17", "21:18",
          "21:17", "21:14", "21:09", "21:02", "20:54", "20:44", "20:33", "20:21",
          "20:08", "19:55", "19:41", "19:27", "19:13"]


def sunset(d):
    return "19:11" if d == dt.date(2026, 9, 27) else SUNSET[(d - START).days // 7]


def sunrise(d, lat=46.38, lon=-95.45):
    """
    Sunrise, hours CDT, rounded up to 5 minutes (NOAA short formula). F-12 has no sunrise
    table; lat and lon are the values that return its sunset table to within a minute.
    """
    g = 2 * np.pi / 365 * (d.timetuple().tm_yday - 0.5)
    eq = 229.18 * (0.000075 + 0.001868 * np.cos(g) - 0.032077 * np.sin(g)
                   - 0.014615 * np.cos(2 * g) - 0.040849 * np.sin(2 * g))
    de = (0.006918 - 0.399912 * np.cos(g) + 0.070257 * np.sin(g) - 0.006758 * np.cos(2 * g)
          + 0.000907 * np.sin(2 * g) - 0.002697 * np.cos(3 * g) + 0.00148 * np.sin(3 * g))
    la = np.radians(lat)
    ha = np.degrees(np.arccos(np.cos(np.radians(90.833)) / (np.cos(la) * np.cos(de)) - np.tan(la) * np.tan(de)))
    return float(np.ceil((720 - 4 * lon - eq - 300 - 4 * ha) / 5) * 5 / 60)


# ---------------------------------------------------------------- allocation
# Shifts fixed in advance, by block of whole weeks (Monday-Sunday).
#   v_we, v_wd, v_lg  evenings on weekend/holiday, ordinary weekday, league night
#   e_*, l_*          early and late shifts, weekend/holiday (we) or weekday (wd)
#   omar              evenings he works in every week of the block
KEYS = ("v_we", "v_wd", "v_lg", "e_we", "l_we", "e_wd", "l_wd")
ALLOC = [
    dict(name="May 9-31", weeks=(0, 1, 2, 3), omar=0,
         v_we=2, v_wd=1, v_lg=0, e_we=3, l_we=2, e_wd=2, l_wd=3),
    dict(name="Jun 1-28", weeks=(4, 5, 6, 7), omar=2,
         v_we=3, v_wd=3, v_lg=2, e_we=2, l_we=2, e_wd=2, l_wd=2),
    dict(name="Jun 29-Aug 2", weeks=(8, 9, 10, 11, 12), omar=2,
         v_we=4, v_wd=4, v_lg=2, e_we=2, l_we=3, e_wd=3, l_wd=2),
    dict(name="Aug 3-30", weeks=(13, 14, 15, 16), omar=2,
         v_we=3, v_wd=3, v_lg=2, e_we=2, l_we=2, e_wd=2, l_wd=2),
    dict(name="Aug 31-Sep 27", weeks=(17, 18, 19, 20), omar=0,
         v_we=0, v_wd=0, v_lg=0, e_we=3, l_we=2, e_wd=2, l_wd=3),
]
LATE = dict(we=1, wd=2)       # Emeka's evenings from all nights Aug 29-Sep 27
CAP = [2] + [4] * 15 + [5] + [4] * 4     # Olga's shifts a week (crew rule: 5 at most)


def week_patterns(w, omar, cap, off=()):
    """
    Every legal way to work week w, grouped by what it uses up.
    Returns {(counts, late_we, late_wd, starts_E, ends_V): array of patterns};
    a pattern is one code per day: 0 off, 1 E, 2 L, 3 V.
    """
    days = np.where(WEEK == w)[0]
    n = len(days)
    g = np.array(np.meshgrid(*[range(4)] * n, indexing="ij"), dtype=np.int8).reshape(n, -1).T
    on = g > 0
    ok = on.sum(1) <= cap
    if w == 0:
        ok &= on.all(1)                                             # opener: both days
    else:
        ok &= (~on[:, :-1] & ~on[:, 1:]).any(1)                     # two days off in a row
        for k in off:
            ok &= ~on[:, k]                                         # fixed days off (test only)
    ok &= ~((g[:, :-1] == 3) & (g[:, 1:] == 1)).any(1)              # nine hours' rest
    for k, d in enumerate(days):
        if DATES[d] == CLASSIC:
            ok &= g[:, k] == 1                                      # Classic: early, certain
        if DATES[d] == FIREWORKS:
            ok &= g[:, k] != 3
    we, lg = WE[days], ISLEAGUE[days]
    late = np.array([DATES[d] >= LATE_SEASON for d in days])
    v = g == 3
    ok &= (v & ~late).sum(1) == omar if omar else (v.sum(1) <= 1)   # Omar two, Emeka one
    ok &= (v & late).sum(1) <= 1
    g, v = g[ok], v[ok]
    e, l = g == 1, g == 2
    early = ~late
    cnt = np.stack([(v & early & we).sum(1), (v & early & ~we & ~lg).sum(1), (v & early & lg).sum(1),
                    (e & we).sum(1), (l & we).sum(1), (e & ~we).sum(1), (l & ~we).sum(1),
                    (v & late & we).sum(1), (v & late & ~we).sum(1), e[:, 0], v[:, -1]], 1).astype(int)
    out = {}
    for key, pat in zip(map(tuple, cnt), g):
        out.setdefault((key[:7], key[7], key[8], key[9], key[10]), []).append(pat)
    return {k: np.array(p) for k, p in out.items()}


class Design:
    """
    All legal seasons for one allocation, counted exactly week by week, so that
    draw() picks every legal season with the same chance and the selection
    probabilities are exact (forward and backward counts, no simulation).
    """

    def __init__(self, alloc=None, late=None, cap=None, off=()):
        self.alloc, self.late, cap = alloc or ALLOC, late or LATE, cap or CAP
        block = {w: b for b in self.alloc for w in b["weeks"]}
        last = {b["weeks"][-1] for b in self.alloc}
        first = {b["weeks"][0] for b in self.alloc}
        zero = (0,) * 7
        self.pat = [week_patterns(w, block[w]["omar"], cap[w], off) for w in range(21)]
        self.fwd = [{(zero, 0, 0, 0): 1.0}]               # state: used in block, late we, wd, V last night
        self.steps = []
        for w in range(21):
            goal = tuple(block[w][k] for k in KEYS)
            new, steps = {}, []
            for s, n in self.fwd[-1].items():
                for g, p in self.pat[w].items():
                    if s[3] and g[3]:
                        continue                          # Sunday evening, Monday early
                    u = tuple(a + b for a, b in zip(s[0], g[0]))
                    if any(a > b for a, b in zip(u, goal)):
                        continue
                    a, b = s[1] + g[1], s[2] + g[2]
                    if a > self.late["we"] or b > self.late["wd"]:
                        continue
                    if w in last:
                        if u != goal:
                            continue
                        u = zero
                    t = (u, a, b, g[4])
                    new[t] = new.get(t, 0.0) + n * len(p)
                    steps.append((s, g, t))
            self.fwd.append(new)
            self.steps.append(steps)
        self.bwd = [None] * 22
        self.bwd[21] = {t: float(t[1] == self.late["we"] and t[2] == self.late["wd"]) for t in self.fwd[21]}
        for w in range(20, -1, -1):
            b = {}
            for s, g, t in self.steps[w]:
                b[s] = b.get(s, 0.0) + len(self.pat[w][g]) * self.bwd[w + 1].get(t, 0.0)
            self.bwd[w] = b
        self.nseason = self.bwd[0][(zero, 0, 0, 0)]
        self.into = []
        for w in range(21):
            d = {}
            for s, g, t in self.steps[w]:
                q = len(self.pat[w][g]) * self.bwd[w + 1].get(t, 0.0)
                if q > 0:
                    d.setdefault(s, []).append((q, g, t))
            self.into.append({s: (np.cumsum([x[0] for x in v]), v) for s, v in d.items()})
        self.prob = np.zeros((NDAY, 3))
        for w in range(21):
            days = np.where(WEEK == w)[0]
            for s, g, t in self.steps[w]:
                q = self.fwd[w][s] * self.bwd[w + 1].get(t, 0.0)
                if q > 0:
                    for k in (1, 2, 3):
                        self.prob[days, k - 1] += q * (self.pat[w][g] == k).sum(0)
        self.prob /= self.nseason

    def draw(self, rng):
        """One season: dict day index -> 'E', 'L' or 'V'."""
        s, out = ((0,) * 7, 0, 0, 0), {}
        for w in range(21):
            c, v = self.into[w][s]
            _, g, s = v[int(np.searchsorted(c, rng.random() * c[-1], side="right"))]
            p = self.pat[w][g]
            p = p[rng.integers(len(p))]
            for d, k in zip(np.where(WEEK == w)[0], p):
                if k:
                    out[int(d)] = TYPES[k - 1]
        return out


# -------------------------------------------------------- shifts and watches
# The fishing day is read in five watches. Each shift covers two of them, with one
# count in each. The evening watch starts 20:00, or 19:00 from Aug 29.
LATE_DAY = np.array([d >= LATE_SEASON for d in DATES])
EVE = np.where(LATE_DAY, 19.0, 20.0)
DAWN = np.array([max(6.0, sunrise(d)) for d in DATES])       # alone only in daylight (F-12, section 2)


def watches(d, t):
    """[(from, to, watch number), ...] for shift type t on day d."""
    b = EVE[d]
    return {"E": [(DAWN[d], 9.5, 1), (9.5, 13, 2)],
            "L": [(13, 17, 3), (17, b, 4)],
            "V": [(17, b, 4), (b, 24, 5)]}[t]


def watch_weight(prob, d, t, k):
    """1 / chance that watch k of day d is worked (watch 4 is in both L and V)."""
    p = {1: prob[d, 0], 2: prob[d, 0], 3: prob[d, 1], 4: prob[d, 1] + prob[d, 2], 5: prob[d, 2]}[k]
    return 1 / p


def hours(s):
    t = list(s.values())
    return 8 * (t.count("E") + t.count("L")) + 16 * t.count("V")
