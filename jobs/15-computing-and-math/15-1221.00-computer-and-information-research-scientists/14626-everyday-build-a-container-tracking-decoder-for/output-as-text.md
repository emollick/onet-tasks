# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## B4\_decoder\_writeup.docx

[Open the file](output/B4_decoder_writeup.docx) · Word document, 94 KB

**To:** Tunde Russell, Alan Garza **Cc:** Bonnie Harris, Hector Anderson

**From:** Keoni Torres **Date:** July 15, 2026

#### Recommendation

**Change the dashboard.** Take the out-of-cooler clock off the strongest-gateway rule and run it from the decoder, as an overnight batch, starting now.

- **It clears the bar agreed on June 18.** On the 12 test runs the decoder has the right zone in 97.8% of windows (the bar is 90%), and its worst out-of-cooler error is 0.63 minutes (the bar is 3). The current rule fails both tests: 81.6%, and a worst error of 13.08 minutes.

- **It changes what we would have done on July 8.** Four of the 17 containers went over their limit. The current rule would have flagged 12: the same four and eight false alarms.

This program does not drive the live screen. Until a live version is built and scored, the screen will go on hopping between rooms, so nobody should take a container’s clock from it.

#### How it works

The current rule looks at one 15-second window at a time and believes the loudest gateway. A container near the door of the COL cooler is often louder on the ante-room gateway, so the dashboard moves it out of the cooler while it sits still. The decoder asks a different question: of all the routes a container could have driven through the building tonight, which one best explains everything the gateways heard? It is the method a speech recognizer uses to pick out a word from noisy sound. It has three parts.

- **What each spot should sound like.** From the June survey we fitted how signal falls with distance and how much each wall takes: 3.3 dB for an interior wall, 8.9 dB for an insulated cooler wall and 7.7 dB for the outside wall. A blank is treated as “too weak to hear”, which is itself evidence. The floor is cut into 5 m squares, each with its own expected readings.

- **Which moves are possible.** Zones change only through the 14 openings on the drawing, and leaving a zone is more likely from near the opening. How readily a container leaves depends on the typical stay in the site config: long for a cooler, short for an aisle.

- **The best route.** A search over the whole night finds the single most likely path. One odd window cannot move a container, because a trip out and back has to explain the windows around it too.

**What we assumed.** Tags ride about 1 m off the floor. Consecutive windows are not independent, so each counts for half its face value. A tag can read up to 8 dB strong or weak, judged from its own readings. A gateway is blocked by a nearby load about 5% of the time. These settings came from the survey, Hector’s notes and simulated shifts. The 12 runs were not used to fit or set anything. The decoder was scored on them once, and no decoding setting was changed afterwards.

#### Score on the 12 runs

1,998 windows. “Rule” is the current strongest-gateway rule. Red marks an error of more than 3 minutes.

| **Run**     | **Cooler** | **Right zone, %** |             | **Zone changes** |          |             | **Out-of-cooler minutes** |            |             |
|-------------|------------|-------------------|-------------|------------------|----------|-------------|---------------------------|------------|-------------|
|             |            | **Rule**          | **Decoder** | **True**         | **Rule** | **Decoder** | **True**                  | **Rule**   | **Decoder** |
| R01         | COL        | 69.2              | 97.2        | 8                | 48       | 8           | 21.77                     | **27.50**  | 21.75       |
| R02         | CRT        | 86.1              | 98.1        | 8                | 30       | 8           | 23.87                     | 25.75      | 24.00       |
| R03         | COL        | 90.8              | 98.2        | 8                | 26       | 8           | 25.12                     | 25.50      | 25.25       |
| R04         | CRT        | 88.2              | 98.2        | 10               | 30       | 10          | 28.15                     | 29.50      | 28.25       |
| R05         | COL        | 60.9              | 97.7        | 8                | 53       | 8           | 24.97                     | **36.75**  | 25.00       |
| R06         | CRT        | 85.5              | 98.1        | 10               | 26       | 10          | 24.63                     | 25.00      | 24.75       |
| R07         | COL        | 85.2              | 96.6        | 10               | 34       | 10          | 29.32                     | 30.00      | 29.50       |
| R08         | CRT        | 88.8              | 98.1        | 8                | 19       | 8           | 23.17                     | 24.75      | 23.50       |
| R09         | COL        | 82.6              | 98.8        | 9                | 31       | 9           | 28.87                     | 29.75      | 29.50       |
| R10         | CRT        | 69.8              | 99.5        | 7                | 42       | 7           | 26.67                     | **39.75**  | 26.75       |
| R11         | COL        | 89.2              | 96.2        | 9                | 23       | 9           | 17.85                     | 19.75      | 18.00       |
| R12         | CRT        | 84.1              | 97.2        | 13               | 44       | 13          | 26.03                     | 28.00      | 26.00       |
| **All**     |            | **81.6**          | **97.8**    | **108**          | **406**  | **108**     | **300.42**                | **342.00** | **302.25**  |
| Worst error |            |                   |             |                  |          |             |                           | 13.08      | 0.63        |

The decoder meets the bar on both counts and on every run. It also got the number and the order of zone visits exactly right in all 12. The rule shows 406 zone changes where there were 108, and misses the clock by more than 3 minutes on R01, R05 and R10. It overstated the clock on every run. Figure 1 shows its worst run for zones.

(picture)

Figure 1. Run R05, July 1. Gray is where the container was. The rule puts a container parked in the COL cooler in the ante-room (ANT) and main aisle East (AIE). BLD is the build-up floor, ETV the rack and DKE truck docks East.

#### The night of July 8

**Four containers went over:** RAP10215K7, RAP10290K7, RKN10328K7 and RKN10427K7. Times are minutes on the CC-14 clock, first row to last.

| **ULD**    | **Tag**        | **Cooler** | **Limit** | **Out, min** | **Result**        | **Rule, min** | **Rule would have said** |
|------------|----------------|------------|-----------|--------------|-------------------|---------------|--------------------------|
| RAP10215K7 | BT-0428 / 0452 | COL        | 60        | **96.00**    | **OVER by 36.00** | 277.25        | Over                     |
| RAP10290K7 | BT-0441        | CRT        | 90        | **111.00**   | **OVER by 21.00** | 143.50        | Over                     |
| RAP10418K7 | BT-0434        | CRT        | 120       | 73.00        | Within            | 87.75         | Within                   |
| RAP10687K7 | BT-0424        | COL        | 90        | 60.00        | Within            | 165.75        | Over (false alarm)       |
| RAP10824K7 | BT-0443        | COL        | 60        | 35.75        | Within            | 93.25         | Over (false alarm)       |
| RAP10942K7 | BT-0425        | CRT        | 120       | 73.00        | Within            | 82.75         | Within                   |
| RAP10972K7 | BT-0446        | CRT        | 90        | 57.50        | Within            | 65.25         | Within                   |
| RKN10296K7 | BT-0417        | COL        | 90        | 46.00        | Within            | 172.50        | Over (false alarm)       |
| RKN10328K7 | BT-0420        | CRT        | 120       | **142.75**   | **OVER by 22.75** | 147.75        | Over                     |
| RKN10360K7 | BT-0433        | COL        | 120       | 73.50        | Within            | 180.50        | Over (false alarm)       |
| RKN10427K7 | BT-0437        | COL        | 60        | **94.50**    | **OVER by 34.50** | 259.75        | Over                     |
| RKN10558K7 | BT-0438        | CRT        | 120       | 51.25        | Within            | 196.25        | Over (false alarm)       |
| RKN10613K7 | BT-0429        | COL        | 90        | 55.25        | Within            | 62.75         | Within                   |
| RKN10772K7 | BT-0447        | COL        | 60        | 40.75        | Within            | 137.75        | Over (false alarm)       |
| RKN10867K7 | BT-0431        | CRT        | 120       | 54.00        | Within            | 68.75         | Within                   |
| RKN10965K7 | BT-0419        | COL        | 90        | 56.50        | Within            | 307.25        | Over (false alarm)       |
| RKN10977K7 | BT-0440        | COL        | 60        | 46.75        | Within            | 74.00         | Over (false alarm)       |

Where the four lost their time:

- **RAP10215K7** (insulin vials, limit 60): 50.75 minutes on the build-up floor and 28.75 on the ramp. It passed its limit at 01:31. This is the container re-tagged at 23:39, counted on one clock.

- **RKN10427K7** (infusion biologic, limit 60): 37 minutes on the build-up floor for the load change, then 23.5 at the truck docks. It passed its limit at 00:24, during the load change.

- **RKN10328K7** (bulk tablets, limit 120): 46.25 minutes in customs and 59.5 at the docks. It passed its limit at 00:04.

- **RAP10290K7** (blister tablets, limit 90): 43.75 minutes on the build-up floor and 48 at the docks waiting for the late truck. It passed its limit at 02:55.

None of these calls is close. The smallest overrun is 21 minutes and the nearest miss is 13.25 minutes under (RKN10977K7), against a worst error of 0.63 on the runs. Doubling, halving or switching off the main settings moved no clock by more than half a minute and changed no result.

There was no ride-along on July 8, so we checked the log against what the manifest says about flights, docks and exams, which the decoder does not use. All 17 arrivals and all 17 departures are on the right side of the building for the flight or dock listed. Both customs exams and the load change are there. The reference tag, which never moves, stayed on the build-up floor all night; the rule had it there 70% of the time.

The rule called 4,242 zone changes that night against the decoder’s 146, and 1,579 of those were between zones with no opening between them. Two of its eight false alarms (RAP10824K7 and RKN10977K7) came only from the 51 minutes when the COL gateway was off.

#### Where it still gets things wrong

- **Crossings are off by a few seconds.** All 43 wrong windows on the runs fall within 30 seconds of a real crossing. The average crossing is logged 11 seconds out and the worst 44.

- **The aisles are the weak spot.** Main aisle East is right in 82% of windows, the lowest of any zone. Do not rely on the minutes of a single aisle visit. This hardly touches the clock, because both sides of the error are outside the cooler.

- **It has been tested in easier conditions than it will work in.** The runs were by day, lasted about 40 minutes, and had no missing rows and no gateway off. July 8 had about 33 minutes of missing rows across the 17 containers. CC-14 holds a container in its last zone through a gap, so a crossing hidden in a gap is logged late.

- **It needs to be told when a gateway is off.** We blanked the assigned cooler’s own gateway in all 12 runs. Declared as off, the decoder still cleared the bar (97.6%, worst error 0.63). Not declared, two runs missed the clock by 4.7 and 8.4 minutes. The program warns when a gateway looks off, but the restart log is the safeguard.

- **Expect a little worse than 97.8%.** On simulated shifts the decoder averaged 95% on short trips and 99% on full nights. The worst trip scored 89%, and on rare occasions the clock was about 3 minutes out.

- **It starts at the first row.** Ramp time before any gateway hears the tag is not on the clock, under either method.

#### What happens next

- **Alan:** approve moving the out-of-cooler clock to the overnight decoder.

- **Hector’s team:** run it each morning with the night’s gateway restarts. The instructions are at the top of the program. Take a new survey whenever a gateway or wall moves.

- **Tunde:** follow up the four containers above. For the first two weeks, check one or two containers a night against handling records, starting with any within 5 minutes of the limit.

- **Live screen, later:** replaying the runs with a one-minute delay scored 98.0% with a worst clock error of 0.63 minutes, so a live version looks workable. It is not built and needs its own scoring.

## b4\_tag\_decoder.py

[Open the file](output/b4_tag_decoder.py) · Python code, 28 KB

```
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
```

## visit\_log\_2026-07-08.csv

[Open the file](output/visit_log_2026-07-08.csv) · CSV table, 11 KB

| uld | tag\_id | zone | enter\_ts | exit\_ts | minutes |
|---|---|---|---|---|---|
| RAP10215K7 | BT-0428 | DKE | 2026-07-08 19:03:45 | 2026-07-08 19:15:00 | 11.25 |
| RAP10215K7 | BT-0428 | AIE | 2026-07-08 19:15:00 | 2026-07-08 19:16:15 | 1.25 |
| RAP10215K7 | BT-0428 | ANT | 2026-07-08 19:16:15 | 2026-07-08 19:17:45 | 1.50 |
| RAP10215K7 | BT-0428 | COL | 2026-07-08 19:17:45 | 2026-07-09 00:45:45 | 328.00 |
| RAP10215K7 | BT-0452 | ANT | 2026-07-09 00:45:45 | 2026-07-09 00:47:15 | 1.50 |
| RAP10215K7 | BT-0452 | AIE | 2026-07-09 00:47:15 | 2026-07-09 00:48:15 | 1.00 |
| RAP10215K7 | BT-0452 | BLD | 2026-07-09 00:48:15 | 2026-07-09 01:39:00 | 50.75 |
| RAP10215K7 | BT-0452 | RME | 2026-07-09 01:39:00 | 2026-07-09 02:07:45 | 28.75 |
| RAP10290K7 | BT-0441 | RME | 2026-07-08 21:53:45 | 2026-07-08 22:06:45 | 13.00 |
| RAP10290K7 | BT-0441 | BLD | 2026-07-08 22:06:45 | 2026-07-08 22:50:30 | 43.75 |
| RAP10290K7 | BT-0441 | AIE | 2026-07-08 22:50:30 | 2026-07-08 22:52:00 | 1.50 |
| RAP10290K7 | BT-0441 | ANT | 2026-07-08 22:52:00 | 2026-07-08 22:54:00 | 2.00 |
| RAP10290K7 | BT-0441 | CRT | 2026-07-08 22:54:00 | 2026-07-09 02:25:30 | 211.50 |
| RAP10290K7 | BT-0441 | ANT | 2026-07-09 02:25:30 | 2026-07-09 02:27:00 | 1.50 |
| RAP10290K7 | BT-0441 | AIE | 2026-07-09 02:27:00 | 2026-07-09 02:28:15 | 1.25 |
| RAP10290K7 | BT-0441 | DKE | 2026-07-09 02:28:15 | 2026-07-09 03:16:15 | 48.00 |
| RAP10418K7 | BT-0434 | DKE | 2026-07-08 20:22:45 | 2026-07-08 20:37:00 | 14.25 |
| RAP10418K7 | BT-0434 | AIE | 2026-07-08 20:37:00 | 2026-07-08 20:38:00 | 1.00 |
| RAP10418K7 | BT-0434 | ANT | 2026-07-08 20:38:00 | 2026-07-08 20:39:30 | 1.50 |
| RAP10418K7 | BT-0434 | CRT | 2026-07-08 20:39:30 | 2026-07-09 00:55:45 | 256.25 |
| RAP10418K7 | BT-0434 | ANT | 2026-07-09 00:55:45 | 2026-07-09 00:57:15 | 1.50 |
| RAP10418K7 | BT-0434 | AIE | 2026-07-09 00:57:15 | 2026-07-09 00:58:30 | 1.25 |
| RAP10418K7 | BT-0434 | BLD | 2026-07-09 00:58:30 | 2026-07-09 01:20:00 | 21.50 |
| RAP10418K7 | BT-0434 | ETV | 2026-07-09 01:20:00 | 2026-07-09 01:29:00 | 9.00 |
| RAP10418K7 | BT-0434 | BLD | 2026-07-09 01:29:00 | 2026-07-09 01:36:45 | 7.75 |
| RAP10418K7 | BT-0434 | RME | 2026-07-09 01:36:45 | 2026-07-09 01:52:00 | 15.25 |
| RAP10687K7 | BT-0424 | DKW | 2026-07-08 18:48:15 | 2026-07-08 19:01:00 | 12.75 |
| RAP10687K7 | BT-0424 | AIW | 2026-07-08 19:01:00 | 2026-07-08 19:03:00 | 2.00 |
| RAP10687K7 | BT-0424 | AIE | 2026-07-08 19:03:00 | 2026-07-08 19:03:15 | 0.25 |
| RAP10687K7 | BT-0424 | ANT | 2026-07-08 19:03:15 | 2026-07-08 19:05:15 | 2.00 |
| RAP10687K7 | BT-0424 | COL | 2026-07-08 19:05:15 | 2026-07-09 00:32:15 | 327.00 |
| RAP10687K7 | BT-0424 | ANT | 2026-07-09 00:32:15 | 2026-07-09 00:33:45 | 1.50 |
| RAP10687K7 | BT-0424 | AIE | 2026-07-09 00:33:45 | 2026-07-09 00:34:45 | 1.00 |
| RAP10687K7 | BT-0424 | BLD | 2026-07-09 00:34:45 | 2026-07-09 00:58:15 | 23.50 |
| RAP10687K7 | BT-0424 | RME | 2026-07-09 00:58:15 | 2026-07-09 01:15:15 | 17.00 |
| RAP10824K7 | BT-0443 | RMW | 2026-07-08 22:01:45 | 2026-07-08 22:09:45 | 8.00 |
| RAP10824K7 | BT-0443 | BKD | 2026-07-08 22:09:45 | 2026-07-08 22:21:00 | 11.25 |
| RAP10824K7 | BT-0443 | AIW | 2026-07-08 22:21:00 | 2026-07-08 22:22:30 | 1.50 |
| RAP10824K7 | BT-0443 | AIE | 2026-07-08 22:22:30 | 2026-07-08 22:23:15 | 0.75 |
| RAP10824K7 | BT-0443 | ANT | 2026-07-08 22:23:15 | 2026-07-08 22:24:30 | 1.25 |
| RAP10824K7 | BT-0443 | COL | 2026-07-08 22:24:30 | 2026-07-09 02:54:30 | 270.00 |
| RAP10824K7 | BT-0443 | ANT | 2026-07-09 02:54:30 | 2026-07-09 02:56:30 | 2.00 |
| RAP10824K7 | BT-0443 | AIE | 2026-07-09 02:56:30 | 2026-07-09 02:57:30 | 1.00 |
| RAP10824K7 | BT-0443 | DKE | 2026-07-09 02:57:30 | 2026-07-09 03:07:30 | 10.00 |
| RAP10942K7 | BT-0425 | DKW | 2026-07-08 18:55:30 | 2026-07-08 19:11:15 | 15.75 |
| RAP10942K7 | BT-0425 | AIW | 2026-07-08 19:11:15 | 2026-07-08 19:12:30 | 1.25 |
| RAP10942K7 | BT-0425 | AIE | 2026-07-08 19:12:30 | 2026-07-08 19:13:00 | 0.50 |
| RAP10942K7 | BT-0425 | ANT | 2026-07-08 19:13:00 | 2026-07-08 19:14:15 | 1.25 |
| RAP10942K7 | BT-0425 | CRT | 2026-07-08 19:14:15 | 2026-07-08 23:50:30 | 276.25 |
| RAP10942K7 | BT-0425 | ANT | 2026-07-08 23:50:30 | 2026-07-08 23:52:30 | 2.00 |
| RAP10942K7 | BT-0425 | AIE | 2026-07-08 23:52:30 | 2026-07-08 23:53:30 | 1.00 |
| RAP10942K7 | BT-0425 | BLD | 2026-07-08 23:53:30 | 2026-07-09 00:24:15 | 30.75 |
| RAP10942K7 | BT-0425 | RME | 2026-07-09 00:24:15 | 2026-07-09 00:44:45 | 20.50 |
| RAP10972K7 | BT-0446 | DKW | 2026-07-08 22:22:30 | 2026-07-08 22:34:15 | 11.75 |
| RAP10972K7 | BT-0446 | AIW | 2026-07-08 22:34:15 | 2026-07-08 22:35:45 | 1.50 |
| RAP10972K7 | BT-0446 | AIE | 2026-07-08 22:35:45 | 2026-07-08 22:36:30 | 0.75 |
| RAP10972K7 | BT-0446 | ANT | 2026-07-08 22:36:30 | 2026-07-08 22:37:45 | 1.25 |
| RAP10972K7 | BT-0446 | CRT | 2026-07-08 22:37:45 | 2026-07-09 02:47:00 | 249.25 |
| RAP10972K7 | BT-0446 | ANT | 2026-07-09 02:47:00 | 2026-07-09 02:48:30 | 1.50 |

… (104 more rows in the original file)
