#!/usr/bin/env python3
"""
test_eject_dispatch.py  -  checks for eject_dispatch.py rev 1.8, no hardware needed

    python3 test_eject_dispatch.py                        live and fault tests, 4 min
    python3 test_eject_dispatch.py --trial DIR            also replay the January trial
    python3 test_eject_dispatch.py --old OLD_DISPATCH.py  also run rev 1.7 for comparison

DIR holds trial_pieces.csv, detect_log.csv and clock_sync.csv.

Cameras, detector and valves here are stand-ins. Replay uses real January
detections and camera clocks with simulated time. Live tests use real threads
and real time. "On target" means the piece crosses the nozzle line 49 to 121 ms
after the valve command: the part of the jet that knocked pieces out in January.
"""
import argparse
import csv
import importlib.util
import json
import logging
import os
import queue
import random
import statistics
import tempfile
import threading
import time
from collections import namedtuple

import eject_dispatch as ed

Det = namedtuple("Det", "cam track_id cls conf y_mm")
ON, OFF = 49.0, 121.0
FAILED = []


def check(name, ok, detail=""):
    print("%s  %-52s %s" % ("PASS" if ok else "FAIL", name, detail))
    if not ok:
        FAILED.append(name)


class Valves:
    def __init__(self, clock):
        self.clock, self.log = clock, []
        self.is_open = [False] * 8
        self.fail_close = 0

    def open(self, lane):
        self.is_open[lane] = True
        self.log.append((self.clock(), lane, 1))

    def close(self, lane):
        if self.fail_close > 0 and self.is_open[lane]:
            self.fail_close -= 1
            raise OSError("serial timeout (test)")
        if self.is_open[lane]:
            self.log.append((self.clock(), lane, 0))
        self.is_open[lane] = False

    def jets(self):
        start, out = {}, []
        for t, lane, on in self.log:
            if on:
                start[lane] = t
            else:
                out.append((lane, start.pop(lane), t))
        return out


def on_target(jets, lane, arrive):
    """Jet from 49 ms after open to 41 ms after close (= open + 121)."""
    return any(n == lane and a + ON <= arrive <= b + OFF - 80.0
               for n, a, b in jets)


def base_cfg(d, **kw):
    cfg = dict(bar_distance_mm=457, apron_speed_mps=1.351, valve_lead_ms=45,
               pulse_ms=80, trigger_hz=20, archive_every=200, archive_dir=d,
               detector="x", power_mode="25W", cameras=["c"] * 8,
               valve_port="x", log_path=os.path.join(d, "detect.log"),
               clock_log=os.path.join(d, "clock.csv"))
    cfg.update(kw)
    return cfg


# ------------------------------------------------------------- 1. trial replay
def replay(folder, age_ms):
    """Feed January's detections through the real clock, aiming and valve code.

    age_ms: picture-to-valve-call time. None = as logged in January, queueing
    and all. A dict gives the undisturbed figure for each run.
    """
    rows = lambda n: list(csv.DictReader(open(os.path.join(folder, n))))
    latches, dets, pieces = (rows("clock_sync.csv"), rows("detect_log.csv"),
                             rows("trial_pieces.csv"))
    out, worst_clock = {}, 0.0
    real = ed.mono_ms, ed.wall_ms
    for run in "123":
        lat = [(float(r["host_ms"]), int(r["cam"]) - 1, int(r["cam_ts_ns"]),
                float(r["rtt_ms"])) for r in latches if r["run"] == run]
        t0 = min(x[0] for x in lat)
        by_cam = [[(h - t0 - rtt / 2, ts / 1e6) for h, c, ts, rtt in lat
                   if c == n and rtt < 1.5] for n in range(8)]

        def true_exp(r):
            """Exposure time from the latches either side (hindsight)."""
            c, ts = int(r["cam"]) - 1, int(r["cam_ts_ns"]) / 1e6
            rx = float(r["host_rx_ms"]) - t0
            same_boot = [p for p in by_cam[c]
                         if abs(p[0] + ts - p[1] - rx) < 1000.0]
            h, t = min(same_boot, key=lambda p: abs(p[0] - rx))
            return h + ts - t

        def ts_for(c, t):
            """What camera c's counter read at host time t."""
            later = [p for p in by_cam[c] if p[0] >= t]
            h, ts = later[0] if later else by_cam[c][-1]
            if ts + t - h < 0:
                h, ts = [p for p in by_cam[c] if p[0] < t][-1]
            return int((ts + t - h) * 1e6)

        now = [0.0]
        ed.mono_ms = ed.wall_ms = lambda: now[0]
        with tempfile.TemporaryDirectory() as d:
            v = Valves(lambda: now[0])
            disp = ed.Dispatcher(base_cfg(d), None, None, v, d)
            ev = [(h - t0, 0, (c, ts, rtt)) for h, c, ts, rtt in lat]
            for r in dets:
                if r["run"] != run:
                    continue
                t = true_exp(r)
                logged = float(r["handled_ms"]) - t0 - t
                ev.append((t + (logged if age_ms is None else age_ms[run]),
                           1, (r, t)))
            ev.sort(key=lambda e: e[:2])
            vt = disp.valve_timer

            def run_to(t):
                while vt.next_due() is not None and vt.next_due() <= t:
                    now[0] = max(now[0], vt.next_due())
                    vt.step(now[0])
                now[0] = max(now[0], t)

            for t, kind, x in ev:
                run_to(t)
                if kind == 0:
                    c, ts, rtt = x
                    disp.clocks[c].add_latch(t, ts, rtt)
                    continue
                r, t_true = x
                fs = ed.FrameSet(int(r["trigger_no"]))
                for c in range(8):
                    fs.cam_ts_ns[c] = ts_for(c, t_true)
                    fs.host_rx_ms[c] = t_true + 0.4 + 3.25 * (c + 1)
                c = int(r["cam"]) - 1
                fs.cam_ts_ns[c] = int(r["cam_ts_ns"])
                fs.host_rx_ms[c] = float(r["host_rx_ms"]) - t0
                t_exp, how = ed.exposure_time(fs, disp.clocks)
                worst_clock = max(worst_clock, abs(t_exp - t_true))
                disp.handle(Det(c, int(r["track"]), r["cls"], float(r["conf"]),
                                float(r["y_mm"])), fs, t_exp, how, t, t)
            run_to(now[0] + 5000.0)
            jets = v.jets()
        mine = [p for p in pieces if p["run"] == run]
        seen = {}
        for r in dets:
            if r["run"] == run:
                arr = true_exp(r) + (457 - float(r["y_mm"])) / 1.351
                for p in mine:
                    if (p["lane"] == r["cam"] and
                            abs(float(p["curtain_ms"]) - t0 - arr) < 70):
                        seen[p["piece"]] = 1
        hit = sum(on_target(jets, int(p["lane"]) - 1,
                            float(p["curtain_ms"]) - t0) for p in mine)
        out[run] = (len(mine), len(seen), hit,
                    sum(p["recovered"] == "Y" for p in mine))
    ed.mono_ms, ed.wall_ms = real
    return out, worst_clock


def test_replay(folder):
    print("\nJanuary trial replay: 720 pieces, det-L detections as logged")
    print("  run  pieces  seen by detector  on target rev 1.8  recovered in Jan")
    for label, age in (("January's own delays, queues included", None),
                       ("queues gone, January's detector",
                        {"1": 78.0, "2": 78.0, "3": 104.0})):
        out, worst = replay(folder, age)
        print(" ", label)
        for run, r in out.items():
            print("  %3s  %6d  %16d  %17d  %16d" % ((run,) + r))
        tot = [sum(r[i] for r in out.values()) for i in range(4)]
        print("  all  %6d  %16d  %17d  %16d" % tuple(tot))
    check("replay: aims at 95% or more of pieces the detector saw",
          tot[2] >= 0.95 * tot[1], "%d of %d" % (tot[2], tot[1]))
    check("replay: exposure time right to 1 ms, camera 5 reboot included",
          worst < 1.0, "worst %.2f ms" % worst)


# --------------------------------------------------------------- 2. live tests
class Rig:
    """Eight cameras at 20 Hz, pieces on an apron, a detector that takes time."""

    def __init__(self, module, seconds, seed=1, infer_ms=38.0, disk_ms=0.0,
                 reboot=None, dead=None, wall_step=None, slow=None,
                 speed=1.351, sd=0.051, bar=457, cfg=None, gap=1.1):
        self.m, self.seconds = module, seconds
        self.infer_ms, self.disk_ms = infer_ms, disk_ms
        self.reboot, self.dead, self.slow = reboot, dead, slow
        self.wall_step, self.bar = wall_step, bar
        rng = self.rng = random.Random(seed)
        self.t0 = time.monotonic() * 1000.0 + 600.0
        self.offs = [rng.uniform(1e6, 8e6) for _ in range(8)]
        self.ppm = [rng.uniform(-50, 50) * 1e-6 for _ in range(8)]
        self.pieces = []                   # (id, lane, time at y=-120, speed)
        t, n = 1500.0, 0
        while t < seconds * 1000.0 - 1500.0:
            self.pieces.append((n, rng.randrange(8), t, rng.gauss(speed, sd)))
            n += 1
            t += gap * 1000.0 * rng.uniform(0.6, 1.4)
        self.valves = Valves(lambda: time.monotonic() * 1000.0)
        self.d = tempfile.mkdtemp()
        c = base_cfg(self.d, bar_distance_mm=bar, apron_speed_mps=speed,
                     pipeline_ms=104, queue_max=256)
        c.update(cfg or {})
        self.disp = module.Dispatcher(c, None, self, self.valves, self.d)

    def now(self):
        return time.monotonic() * 1000.0 - self.t0

    def wall(self):
        step = self.wall_step if self.wall_step else (1e9, 0)
        return time.time() * 1000.0 + (step[1] if self.now() > step[0] else 0)

    def counter(self, c, t):
        if self.reboot and c == self.reboot[0] and t > self.reboot[1]:
            return int((t - self.reboot[1]) * 1e6)
        return int((self.offs[c] + t * (1 + self.ppm[c])) * 1e6)

    # detector stand-in
    def preprocess(self, raw):
        return raw

    def infer(self, images):
        t = float(bytes(images[0]))
        ms = self.infer_ms
        if self.slow and self.slow[0] < self.now() < self.slow[1]:
            ms = self.slow[2]
        time.sleep((ms + self.rng.uniform(0, 3)) / 1000.0)
        out = []
        for n, lane, t_in, v in self.pieces:
            y = -120.0 + (t - t_in) * v
            if -120.0 <= y <= 120.0 and self.rng.random() < 0.84:
                out.append(Det(lane, n, "wrap", 0.8, y + self.rng.gauss(0, 3)))
        return out

    def latch_all(self):
        for c in range(8):
            t = self.now()
            rtt = self.rng.uniform(0.4, 0.7)
            self.disp.clocks[c].add_latch(
                self.m.mono_ms() + rtt / 2, self.counter(c, t), rtt)

    def feed(self):
        k, sent = 0, []
        next_latch = 0.0
        while k * 50.0 < self.seconds * 1000.0:
            t = k * 50.0
            while self.now() < t + 0.4 + 3.25:
                time.sleep(0.0005)
            if hasattr(self.disp, "clocks") and t >= next_latch:
                self.latch_all()
                next_latch += 10000.0
            for c in range(8):
                while self.now() < t + 0.4 + 3.25 * (c + 1):
                    time.sleep(0.0005)
                if self.dead and c == self.dead[0] and \
                        self.dead[1] < t < self.dead[2]:
                    continue
                if self.reboot and c == self.reboot[0] and t <= self.reboot[1] \
                        and t > self.reboot[1] - 1000.0:
                    continue
                self.disp.on_frame(c, k, b"%.3f" % t, self.counter(c, t))
            k += 1

    def go(self):
        real_fsync, real = os.fsync, None
        self.m.ARCHIVE_MIN_FREE_GB = 0.0       # test PC may have a small disk
        os.fsync = lambda fd: time.sleep(self.disk_ms / 1000.0)
        if self.wall_step:
            real = self.m.wall_ms
            self.m.wall_ms = self.wall
        th = threading.Thread(target=self.disp.run, daemon=True)
        th.start()
        self.feed()
        time.sleep(0.8)
        self.disp.stop.set()
        th.join(3.0)
        os.fsync = real_fsync
        if real:
            self.m.wall_ms = real
        jets = [(n, a - self.t0, b - self.t0) for n, a, b in self.valves.jets()]
        hits = {}
        for n, lane, t_in, v in self.pieces:
            hits[n] = on_target(jets, lane, t_in + (self.bar + 120.0) / v)
        self.lengths = [b - a for _, a, b in jets]
        return hits


def share(hits):
    return sum(hits.values()) / max(1, len(hits))


def test_live(old):
    print("\nLive tests: real threads, stand-in hardware, 84% found per look")
    # 84% per look, 3-4 independent looks: about 99% of pieces are seen
    faults = dict(disk_ms=260.0)
    if old:
        r = Rig(old, 40, seed=3, cfg=dict(archive_every=100), **faults)
        print("      rev 1.7, disk stalls, det-M 25W speed: %.0f%% on target"
              % (100 * share(r.go())))
    r = Rig(ed, 40, seed=3, cfg=dict(archive_every=100), **faults)
    h = r.go()
    check("disk stalls 260 ms every 5 s", share(h) >= 0.93,
          "%.0f%% on target, %d pieces" % (100 * share(h), len(h)))
    check("pulses are 80 ms, +/- 3", all(abs(x - 80) < 3 for x in r.lengths
                                         if x < 90),
          "%.1f to %.1f ms" % (min(r.lengths), max(r.lengths)))
    check("archive files still written", len([f for f in os.listdir(r.d)
                                              if f.endswith(".raw")]) >= 7)

    r = Rig(ed, 30, seed=4, reboot=(4, 12300.0))
    h = r.go()
    check("camera 5 loses power and restarts its counter", share(h) >= 0.90,
          "%.0f%% on target; blind for 1 s while it is off" % (100 * share(h)))

    r = Rig(ed, 25, seed=5, wall_step=(9000.0, 2500.0))
    h = r.go()
    check("time of day stepped 2.5 s", share(h) >= 0.93,
          "%.0f%% on target" % (100 * share(h)))

    if old:
        r = Rig(old, 40, seed=6, slow=(5000.0, 35000.0, 60.0))
        print("      rev 1.7, detector slowed to 60 ms for 30 s: %.0f%%"
              % (100 * share(r.go())))
    r = Rig(ed, 40, seed=6, slow=(5000.0, 35000.0, 60.0))
    h = r.go()
    check("detector slower than the trigger for 30 s", share(h) >= 0.90,
          "%.0f%% on target, %d sets skipped" % (100 * share(h),
                                                 r.disp.dropped))

    r = Rig(ed, 25, seed=7, speed=1.991, sd=0.104, bar=406)
    h = r.go()
    check("fast feeder, 392 ft/min, bar at 16 in", share(h) >= 0.90,
          "%.0f%% on target" % (100 * share(h)))

    r = Rig(ed, 20, seed=8, dead=(2, 6000.0, 14000.0))
    r.go()
    with r.disp.lock:
        n = len(r.disp.pending)
    check("camera 3 out for 8 s: no build-up, and it is named",
          n <= ed.PENDING_MAX and r.disp.incomplete[2] > 100
          and sum(r.disp.incomplete) == r.disp.incomplete[2],
          "%d part sets held, cam 3 missing from %d"
          % (n, r.disp.incomplete[2]))


def test_valves():
    print("\nValve thread")
    now = lambda: time.monotonic() * 1000.0
    v = Valves(now)
    vt = ed.ValveTimer(v, 80.0)
    vt.start()
    t = now()
    vt.aim(1, 2, t + 60)
    vt.aim(2, 2, t + 100)                 # second piece 40 ms behind, same lane
    time.sleep(0.3)
    j = v.jets()
    check("two pieces 40 ms apart share one 120 ms jet",
          len(j) == 1 and abs(j[0][2] - j[0][1] - 120) < 4,
          "%.1f ms" % (j[0][2] - j[0][1]))
    v.log.clear()
    t = now()
    vt.aim(3, 5, t + 100)
    moved = vt.move(3, t + 130)
    time.sleep(0.3)
    j = v.jets()
    check("a waiting shot can be moved, once open it cannot",
          moved and not vt.move(3, now()) and abs(j[0][1] - t - 130) < 3)
    v.fail_close = 2
    vt.aim(4, 1, now())
    time.sleep(0.3)
    check("close is retried until the valve takes it", not v.is_open[1])
    vt.aim(5, 6, now())
    time.sleep(0.03)
    vt.shutdown()
    check("shutdown shuts an open valve", not any(v.is_open))
    errs = []
    t0 = now()
    v = Valves(now)
    vt = ed.ValveTimer(v, 80.0)
    vt.start()
    want = [t0 + 50 + 110 * i for i in range(40)]
    for i, w in enumerate(want):
        vt.aim(i, i % 8, w)
    time.sleep(4.8)
    got = [x for x in v.log if x[2] == 1]
    errs = [g[0] - w for g, w in zip(got, want)]
    vt.shutdown()
    check("valve call lands on time", len(got) == 40 and sorted(errs)[37] < 3,
          "median %.2f ms late, worst of 40 %.2f" % (statistics.median(errs),
                                                     max(errs)))


def test_crash_and_config():
    print("\nCrash and config")
    with tempfile.TemporaryDirectory() as d:
        class Bad:
            def preprocess(self, raw): return raw
            def infer(self, images): raise RuntimeError("GPU fell over (test)")
        v = Valves(lambda: time.monotonic() * 1000.0)
        disp = ed.Dispatcher(base_cfg(d), None, Bad(), v, d)
        v.open(3)
        for c in range(8):
            disp.on_frame(c, 1, b"0", 0)
        try:
            disp.run()
            ok = False
        except RuntimeError:
            ok = True
        check("detector crash: stops loudly with every valve shut",
              ok and not any(v.is_open))
    here = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(here, "station.json")
    if os.path.exists(p):
        check("station.json loads", bool(ed.load_config(p)))
    for k, bad in (("bar_distance_mm", 18), ("apron_speed_mps", 266),
                   ("trigger_hz", 18)):
        try:
            ed.check_config(base_cfg("/tmp", **{k: bad}))
            ok = False
        except ValueError:
            ok = True
        check("refuses %s = %s" % (k, bad), ok)


def test_main():
    """main() itself, with stand-in gigecam, detector and valveio modules."""
    print("\nmain(), start to clean stop")
    import signal
    import sys
    import types
    with tempfile.TemporaryDirectory() as d:
        rig = Rig(ed, 6, seed=9, gap=0.5)
        logging.getLogger("eject").handlers.clear()

        class Cam:
            def __init__(self, c): self.c = c
            def on_frame(self, fn): self.fn = fn
            def latch(self):
                return (time.time() * 1000.0, rig.counter(self.c, rig.now()), .5)
        cams = [Cam(c) for c in range(8)]
        sys.modules["gigecam"] = types.SimpleNamespace(
            open_all=lambda ips, trigger_hz: cams)
        sys.modules["detector"] = types.SimpleNamespace(
            load=lambda name, power_mode: rig)
        sys.modules["valveio"] = types.SimpleNamespace(Bank=lambda p: rig.valves)
        path = os.path.join(d, "station.json")
        with open(path, "w") as f:
            json.dump(base_cfg(d), f)
        rig.disp = types.SimpleNamespace(
            on_frame=lambda c, k, raw, ts: cams[c].fn(k, raw, ts))

        def feeder():
            time.sleep(0.3)
            rig.feed()
            os.kill(os.getpid(), signal.SIGTERM)
        threading.Thread(target=feeder, daemon=True).start()
        sys.argv = ["eject_dispatch.py", path]
        ed.main()
        rows = [x.split(",") for x in open(os.path.join(d, "detect.log"))]
        check("detect.log has 15 columns and FIRE lines",
              rows and all(len(r) == 15 for r in rows)
              and any(r[11] == "FIRE" for r in rows),
              "%d lines, %d FIRE" % (len(rows),
                                     sum(r[11] == "FIRE" for r in rows)))
        check("aimed from camera clocks", sum(r[14].strip() == "cam"
                                              for r in rows) > 0.9 * len(rows))
        check("valves shut after SIGTERM", not any(rig.valves.is_open))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--trial")
    ap.add_argument("--old")
    a = ap.parse_args()
    logging.getLogger("eject_health").addHandler(logging.NullHandler())
    logging.getLogger("eject_health").propagate = False
    logging.getLogger("eject").addHandler(logging.NullHandler())
    old = None
    if a.old:
        spec = importlib.util.spec_from_file_location("old_dispatch", a.old)
        old = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(old)
    test_valves()
    test_crash_and_config()
    if a.trial:
        test_replay(a.trial)
    test_live(old)
    test_main()
    print("\n%s" % ("ALL PASSED" if not FAILED else "FAILED: " +
                    "; ".join(FAILED)))
    raise SystemExit(bool(FAILED))
