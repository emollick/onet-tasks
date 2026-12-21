# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## eject\_dispatch.py

[Open the file](output/eject_dispatch.py) · Python code, 23 KB

```
#!/usr/bin/env python3
"""
eject_dispatch.py  -  plastic ejection dispatcher, one process per gin stand
Yellowhouse Fiber Cooperative, Fiber Systems Research
R. Lane through rev 1.7.   rev 1.8   2026-08-20

Eight cameras look across the feeder apron. The trigger generator fires all
eight together. Each frame comes up the GigE link, gets debayered and resized
in the RX threads, and is handed as a set of eight to the detector. Each
detection on lane n fires valve n on the nozzle bar downstream.

y_mm is measured along the apron from the centre of the camera view, positive
toward the nozzle bar. mm divided by m/s is ms, so no conversions below.

HOW A SHOT IS AIMED (rev 1.8)
    open valve at = time the picture was taken
                    + (bar_mm - y_mm) / speed      piece reaches the nozzles
                    - valve_lead_ms                valve and air line
                    - pulse_ms / 2                 piece meets mid-jet
"Time the picture was taken" is the camera's own timestamp moved onto this
computer's clock. How long the computer then took no longer matters, as long
as the answer is ready before the valve has to open. There is no pipeline_ms.

rev 1.4  10/30/25  archive every Nth set to disk for Linh's retraining pool
rev 1.5  11/18/25  det-L replaces det-M
rev 1.6  12/09/25  queue 64 -> 256, was dropping sets
rev 1.7  01/12/26  PIPELINE_MS 70 -> 104 (mean of first week's log)
rev 1.8  08/20/26  aim from camera timestamp; pipeline_ms gone
                   later looks at the same piece re-aim the shot until it opens
                   newest set only, replaces the 256-deep queue
                   archive write and log write moved off the detector thread
                   one valve thread; overlapping shots in a lane are merged
                   all valves closed at start, stop and crash
                   health log once a minute
"""
import collections
import json
import logging
import logging.handlers
import os
import queue
import shutil
import signal
import statistics
import sys
import threading
import time

log = logging.getLogger("eject")             # detections only, CSV
health = logging.getLogger("eject_health")   # everything a person should read

N_CAM = 8
EXPOSURE_MS = 0.4          # FSR-114 sec. 2
LINK_MS_PER_CAM = 3.25     # FSR-114 sec. 2, cameras send in order 1-8
MAX_LATE_MS = 40.0         # half a pulse. Later than this the piece has gone by
MAX_REAIM_MS = 40.0        # a bigger jump than this is the tracker, not the piece
TRACK_FORGET_MS = 10000.0
PENDING_MAX = 8            # part-filled sets kept; more means a camera is out
LATCH_KEEP = 20            # 10 minutes at one latch per 30 s
LATCH_RTT_MAX_MS = 1.5     # slow replies have an uncertain midpoint
CLOCK_JUMP_MS = 5.0
ARCHIVE_MIN_FREE_GB = 20.0
HEALTH_PERIOD_S = 60.0


def load_config(path):
    with open(path) as f:
        cfg = json.load(f)
    check_config(cfg)
    return cfg


def check_config(cfg):
    """Stop at start-up on a missing key or a number in the wrong units."""
    for key in ("bar_distance_mm", "apron_speed_mps", "valve_lead_ms",
                "pulse_ms", "trigger_hz", "archive_every", "archive_dir",
                "detector", "power_mode", "cameras", "valve_port",
                "log_path", "clock_log"):
        if key not in cfg:
            raise ValueError("station.json: %s is missing" % key)
    for key, lo, hi in (("bar_distance_mm", 150, 1000),
                        ("apron_speed_mps", 0.5, 4.0),
                        ("valve_lead_ms", 0, 200),
                        ("pulse_ms", 10, 200),
                        ("trigger_hz", 10, 30)):
        if not lo <= cfg[key] <= hi:
            raise ValueError("station.json: %s = %s is outside %s to %s"
                             % (key, cfg[key], lo, hi))
    if cfg["trigger_hz"] not in (10, 12, 15, 20, 25, 30):
        raise ValueError("station.json: trigger generator has no %s Hz tap"
                         % cfg["trigger_hz"])
    if len(cfg["cameras"]) != N_CAM:
        raise ValueError("station.json: need %d cameras" % N_CAM)
    for key in ("pipeline_ms", "queue_max"):
        if key in cfg:
            health.warning("station.json: %s is not used since rev 1.8", key)


def wall_ms():
    """Time of day. For log files and for reading latch replies only."""
    return time.time() * 1000.0


def mono_ms():
    """Never steps when the time of day is corrected. All aiming uses this."""
    return time.monotonic() * 1000.0


class FrameSet:
    """Eight frames from one trigger, ready for the detector."""
    __slots__ = ("trigger_no", "images", "cam_ts_ns", "host_rx_ms")

    def __init__(self, trigger_no):
        self.trigger_no = trigger_no
        self.images = [None] * N_CAM
        self.cam_ts_ns = [None] * N_CAM    # camera's counter, start of exposure
        self.host_rx_ms = [None] * N_CAM   # last packet seen by host, mono_ms

    def complete(self):
        return all(im is not None for im in self.images)


# ---------------------------------------------------------------------- clocks
class CameraClock:
    """Turns one camera's free-running counter into mono_ms.

    Fed by the 30 s latches. Fits offset and drift over the last 10 minutes.
    Starts again by itself if the counter goes backwards or jumps, which is
    what a camera does when it loses power.
    """

    def __init__(self, cam):
        self.cam = cam
        self.lock = threading.Lock()
        self.points = collections.deque(maxlen=LATCH_KEEP)  # (ts_ms, host_ms)
        self.ts0 = self.host0 = 0.0
        self.rate = 1.0

    def _predict(self, ts_ms):
        return self.host0 + self.rate * (ts_ms - self.ts0)

    def _clear(self, why):
        self.points.clear()
        health.warning("cam %d clock restarted (%s)", self.cam + 1, why)

    def add_latch(self, host_ms, cam_ts_ns, rtt_ms):
        """host_ms is when the reply arrived, in mono_ms."""
        ts = cam_ts_ns / 1e6
        mid = host_ms - rtt_ms / 2.0
        with self.lock:
            if self.points:
                if ts <= self.points[-1][0]:
                    self._clear("counter went back")
                elif abs(self._predict(ts) - mid) > CLOCK_JUMP_MS + rtt_ms:
                    self._clear("counter jumped")
                elif rtt_ms > LATCH_RTT_MAX_MS:
                    return                       # good camera, slow reply
            self.points.append((ts, mid))
            self._fit()

    def _fit(self):
        n = len(self.points)
        self.ts0 = sum(p[0] for p in self.points) / n
        self.host0 = sum(p[1] for p in self.points) / n
        self.rate = 1.0
        if n >= 3 and self.points[-1][0] - self.points[0][0] >= 60000.0:
            sxx = sum((p[0] - self.ts0) ** 2 for p in self.points)
            sxy = sum((p[0] - self.ts0) * (p[1] - self.host0)
                      for p in self.points)
            rate = sxy / sxx
            if abs(rate - 1.0) < 200e-6:         # crystal is rated 50 ppm
                self.rate = rate

    def to_mono(self, cam_ts_ns):
        """mono_ms for a frame timestamp, or None if this clock is no use."""
        ts = cam_ts_ns / 1e6
        with self.lock:
            if not self.points:
                return None
            if ts < self.points[-1][0] - 5000.0:
                return None          # rebooted; the next latch restarts us
            return self._predict(ts)


def exposure_time(fs, clocks):
    """(mono_ms at start of exposure, how we know).

    All eight cameras expose on one trigger line, so all eight clocks answer
    the same question. Take the median: one camera that has just rebooted
    cannot move it. Each answer is first checked against when its frame got
    here, which is never earlier than the exposure. With no usable clock at
    all, work back from the arrival times.
    """
    good, back = [], []
    for c in range(N_CAM):
        rx = fs.host_rx_ms[c] - EXPOSURE_MS - LINK_MS_PER_CAM * (c + 1)
        back.append(rx)
        t = clocks[c].to_mono(fs.cam_ts_ns[c])
        if t is not None and -1000.0 < t - rx < CLOCK_JUMP_MS:
            good.append(t)
    if good:
        return statistics.median(good), "cam"
    return min(back), "rx"


class ClockLogger(threading.Thread):
    """Every 30 s ask each camera to latch its counter.

    camera.latch() returns (host_ms_at_reply, cam_ts_ns, rtt_ms).
    Written to clock_sync.csv as before, and since rev 1.8 fed to the clocks.
    """
    def __init__(self, cameras, clocks, path, period_s=30.0):
        super().__init__(name="clock", daemon=True)
        self.cameras, self.clocks = cameras, clocks
        self.path, self.period_s = path, period_s

    def poll(self, f=None):
        for i, cam in enumerate(self.cameras):
            try:
                host_ms, ts, rtt = cam.latch()
            except Exception as e:     # one dead camera must not stop the rest
                health.warning("cam %d latch failed: %r", i + 1, e)
                continue
            self.clocks[i].add_latch(host_ms - wall_ms() + mono_ms(), ts, rtt)
            if f is not None:
                f.write("%d,%.2f,%d,%.2f\n" % (i + 1, host_ms, ts, rtt))
        if f is not None:
            f.flush()

    def run(self):
        while True:
            try:
                with open(self.path, "a") as f:
                    while True:
                        self.poll(f)
                        time.sleep(self.period_s)
            except OSError as e:       # disk trouble: keep the clocks alive
                health.error("clock log: %r", e)
                self.poll()
                time.sleep(self.period_s)


# ---------------------------------------------------------------------- valves
class ValveTimer(threading.Thread):
    """The only thread that talks to the valves.

    One waiting shot per track. A shot can be moved until it opens. Each lane
    keeps one closing time, so a second piece close behind the first extends
    the jet and the first piece's close cannot cut it short.
    """
    def __init__(self, valves, pulse_ms):
        super().__init__(name="valves", daemon=True)
        self.valves, self.pulse_ms = valves, pulse_ms
        self.cond = threading.Condition()
        self.shots = {}                     # track_id -> (lane, open_at)
        self.close_at = [None] * N_CAM      # None = lane is shut
        self.halt = False

    def aim(self, track_id, lane, open_at):
        with self.cond:
            self.shots[track_id] = (lane, open_at)
            self.cond.notify()

    def move(self, track_id, open_at):
        """New opening time. False if the valve has already been told."""
        with self.cond:
            if track_id not in self.shots:
                return False
            self.shots[track_id] = (self.shots[track_id][0], open_at)
            self.cond.notify()
            return True

    def close_all(self):
        for lane in range(N_CAM):
            for attempt in range(3):
                try:
                    self.valves.close(lane)
                    break
                except Exception as e:
                    health.error("valve %d close failed: %r", lane + 1, e)

    def next_due(self):
        times = [s[1] for s in self.shots.values()]
        times += [t for t in self.close_at if t is not None]
        return min(times) if times else None

    def step(self, now):
        """Do everything due at or before now."""
        with self.cond:
            due = [k for k, s in self.shots.items() if s[1] <= now]
            opens = sorted({self.shots.pop(k)[0] for k in due})
        for lane in opens:
            self._open(lane)
        for lane, t in enumerate(self.close_at):
            if t is not None and t <= now and lane not in opens:
                self._close(lane)

    def run(self):
        while True:
            with self.cond:
                if self.halt:
                    return
                t, now = self.next_due(), mono_ms()
                if t is None or t > now:
                    self.cond.wait(None if t is None else (t - now) / 1000.0)
                    continue
            self.step(mono_ms())           # valve calls outside the lock

    def _open(self, lane):
        was_shut = self.close_at[lane] is None
        self.close_at[lane] = mono_ms() + self.pulse_ms
        if was_shut:
            try:
                self.valves.open(lane)
            except Exception as e:
                health.error("valve %d open failed: %r", lane + 1, e)

    def _close(self, lane):
        try:
            self.valves.close(lane)
            self.close_at[lane] = None
        except Exception as e:              # it stays open until told: ask again
            health.error("valve %d close failed: %r", lane + 1, e)
            self.close_at[lane] = mono_ms() + 20.0

    def shutdown(self):
        with self.cond:
            self.halt = True
            self.shots.clear()
            self.cond.notify()
        if self.is_alive():
            self.join(timeout=2.0)
        self.close_all()


# --------------------------------------------------------------------- archive
class Archiver(threading.Thread):
    """Full set to disk. fsync so a breaker trip doesn't cost us the file.

    The write takes up to a quarter second, so it has its own thread. If the
    last one is still going, the new one is skipped, not queued.
    """
    def __init__(self, archive_dir):
        super().__init__(name="archive", daemon=True)
        self.archive_dir = archive_dir
        self.q = queue.Queue(maxsize=1)
        self.skipped = 0

    def offer(self, fs):
        try:
            self.q.put_nowait(fs)
        except queue.Full:
            self.skipped += 1

    def run(self):
        while True:
            fs = self.q.get()
            try:
                self.write(fs)
            except Exception as e:
                self.skipped += 1
                health.error("archive: %r", e)

    def write(self, fs):
        free = shutil.disk_usage(self.archive_dir).free
        if free < ARCHIVE_MIN_FREE_GB * 1e9:
            self.skipped += 1
            return
        name = os.path.join(self.archive_dir, "set_%09d.raw" % fs.trigger_no)
        with open(name, "wb") as f:
            for im in fs.images:
                f.write(memoryview(im))
            f.flush()
            os.fsync(f.fileno())


# ------------------------------------------------------------------ dispatcher
class Dispatcher:
    def __init__(self, cfg, cameras, detector, valves, archive_dir):
        self.cfg = cfg
        self.cameras = cameras
        self.detector = detector

        self.bar_mm = cfg["bar_distance_mm"]
        self.speed = cfg["apron_speed_mps"]
        self.valve_lead_ms = cfg["valve_lead_ms"]
        self.pulse_ms = cfg["pulse_ms"]
        self.archive_every = cfg["archive_every"]

        self.clocks = [CameraClock(i) for i in range(N_CAM)]
        self.valve_timer = ValveTimer(valves, self.pulse_ms)
        self.archiver = Archiver(archive_dir)

        self.q = queue.Queue(maxsize=1)    # newest complete set only
        self.pending = {}
        self.tracks = {}                   # track_id -> [last seen, open_at]
        self.dropped = 0                   # complete sets replaced by a newer one
        self.count = 0
        self.stop = threading.Event()
        self.lock = threading.Lock()

        self.incomplete = [0] * N_CAM      # frames missing from expired sets
        self.ages = []                     # picture taken to valve call, ms
        self.n_fire = self.n_late = self.n_rx_clock = 0
        self.next_health = 0.0
        self.last_totals = (0, 0)

    # ------------------------------------------------------------------ RX
    def on_frame(self, cam, trigger_no, raw, cam_ts_ns):
        """Called from each camera's RX thread (cam is 0-7)."""
        t_rx = mono_ms()
        img = self.detector.preprocess(raw)
        with self.lock:
            fs = self.pending.get(trigger_no)
            if fs is None:
                fs = self.pending[trigger_no] = FrameSet(trigger_no)
                while len(self.pending) > PENDING_MAX:
                    old = self.pending.pop(next(iter(self.pending)))
                    for c in range(N_CAM):
                        self.incomplete[c] += old.images[c] is None
            fs.images[cam] = img
            fs.cam_ts_ns[cam] = cam_ts_ns
            fs.host_rx_ms[cam] = t_rx
            if fs.complete():
                del self.pending[trigger_no]
                self._hand_over(fs)

    def _hand_over(self, fs):
        """Put fs where run() will find it, throwing out an older one."""
        while True:
            try:
                self.q.put_nowait(fs)
                return
            except queue.Full:
                try:
                    self.q.get_nowait()
                    self.dropped += 1
                except queue.Empty:
                    pass

    # ---------------------------------------------------------------- main
    def run(self):
        self.valve_timer.close_all()       # in case the last run died open
        self.valve_timer.start()
        self.archiver.start()
        self.next_health = mono_ms() + HEALTH_PERIOD_S * 1000.0
        try:
            while not self.stop.is_set():
                if not self.valve_timer.is_alive():
                    raise RuntimeError("valve thread has died")
                if mono_ms() >= self.next_health:
                    self.report()
                try:
                    fs = self.q.get(timeout=0.5)
                except queue.Empty:
                    continue
                t_start = mono_ms()
                dets = self.detector.infer(fs.images)    # blocks until done
                t_done = mono_ms()
                t_exp, how = exposure_time(fs, self.clocks)
                self.n_rx_clock += how == "rx"
                for d in dets:
                    self.handle(d, fs, t_exp, how, t_start, t_done)
                self.ages.append(mono_ms() - t_exp)
                self.count += 1
                if self.count % self.archive_every == 0:
                    self.archiver.offer(fs)
        finally:
            self.valve_timer.shutdown()

    def open_time(self, y_mm, t_exp):
        """When to tell the valve to open, mono_ms."""
        return (t_exp + (self.bar_mm - y_mm) / self.speed
                - self.valve_lead_ms - self.pulse_ms / 2.0)

    def handle(self, d, fs, t_exp, how, t_start, t_done):
        """First look at a piece books a shot. Later looks move it.

        A later look is nearer the bar, so less of the piece's own speed error
        is left in the estimate.
        """
        now = mono_ms()
        want = self.open_time(d.y_mm, t_exp)
        open_at = max(want, now)
        tr = self.tracks.get(d.track_id)
        if tr is None:
            for k in [k for k, v in self.tracks.items()
                      if now - v[0] > TRACK_FORGET_MS]:
                del self.tracks[k]
            if now - want > MAX_LATE_MS:
                action, open_at = "LATE", None       # no shot: it has gone by
                self.n_late += 1
            else:
                action = "FIRE"
                self.n_fire += 1
                self.valve_timer.aim(d.track_id, d.cam, open_at)
            self.tracks[d.track_id] = [now, open_at]
        else:
            tr[0] = now
            if (tr[1] is not None and now - want <= MAX_LATE_MS
                    and abs(open_at - tr[1]) <= MAX_REAIM_MS
                    and self.valve_timer.move(d.track_id, open_at)):
                action = "MOVE"
                tr[1] = open_at
            else:
                action, open_at = "DUP", None
        self.write_log(fs, d, t_start, t_done, now, action, open_at, t_exp, how)

    # ----------------------------------------------------------------- log
    def write_log(self, fs, d, t_start, t_done, t_handled, action, t_valve,
                  t_exp, how):
        """Columns 1-13 as rev 1.7, time of day. 14 = exposure time, 15 = its
        source. For a track with MOVE lines, the last one is when it opened."""
        w = wall_ms() - mono_ms()
        c = d.cam
        log.info("%d,%d,%d,%.1f,%.1f,%.1f,%.1f,%s,%.2f,%.0f,%d,%s,%s,%.1f,%s",
                 fs.trigger_no, c + 1, fs.cam_ts_ns[c], fs.host_rx_ms[c] + w,
                 t_start + w, t_done + w, t_handled + w, d.cls, d.conf, d.y_mm,
                 d.track_id, action,
                 "" if t_valve is None else "%.1f" % (t_valve + w),
                 t_exp + w, how)

    def report(self):
        """One line a minute. Totals are since start unless marked."""
        self.next_health = mono_ms() + HEALTH_PERIOD_S * 1000.0
        ages, self.ages = sorted(self.ages), []
        with self.lock:
            missing, self.incomplete = self.incomplete, [0] * N_CAM
        done, dropped = self.last_totals
        line = ("sets/min=%d dropped/min=%d age_ms p50=%.0f p99=%.0f max=%.0f "
                "fire=%d late=%d rx_clock=%d archive_skipped=%d"
                % (self.count - done, self.dropped - dropped,
                   ages[len(ages) // 2] if ages else -1,
                   ages[int(len(ages) * 0.99)] if ages else -1,
                   ages[-1] if ages else -1,
                   self.n_fire, self.n_late, self.n_rx_clock,
                   self.archiver.skipped))
        self.last_totals = (self.count, self.dropped)
        health.info(line)
        for c, n in enumerate(missing):
            if n > 2:
                health.error("cam %d missing from %d sets. NO LANE ON THIS "
                             "STAND IS PROTECTED WHILE A CAMERA IS OUT",
                             c + 1, n)
        if not ages:
            health.error("no complete sets in the last minute")


def start_logging(cfg):
    """Both logs go through a thread: the detector never waits on the disk."""
    listeners = []
    for lg, path, fmt in (
            (log, cfg["log_path"], "%(message)s"),
            (health, cfg.get("health_log",
                             os.path.join(os.path.dirname(cfg["log_path"]),
                                          "health.log")),
             "%(asctime)s %(levelname)s %(message)s")):
        fh = logging.FileHandler(path)
        fh.setFormatter(logging.Formatter(fmt))
        q = queue.Queue()
        lg.setLevel(logging.INFO)
        lg.propagate = False
        lg.addHandler(logging.handlers.QueueHandler(q))
        listener = logging.handlers.QueueListener(q, fh)
        listener.start()
        listeners.append(listener)
    return listeners


def main():
    # hardware layer only exists on the stand boxes
    import gigecam
    import detector
    import valveio

    cfg = load_config(sys.argv[1] if len(sys.argv) > 1 else "station.json")
    listeners = start_logging(cfg)
    try:
        health.info("rev 1.8 start, station %s, config %s, %s %s %s Hz",
                    cfg.get("station_id"), cfg.get("config_rev"),
                    cfg["detector"], cfg["power_mode"], cfg["trigger_hz"])
        cams = gigecam.open_all(cfg["cameras"], trigger_hz=cfg["trigger_hz"])
        det = detector.load(cfg["detector"], power_mode=cfg["power_mode"])
        disp = Dispatcher(cfg, cams, det, valveio.Bank(cfg["valve_port"]),
                          cfg["archive_dir"])
        for sig in (signal.SIGTERM, signal.SIGINT):
            signal.signal(sig, lambda *_: disp.stop.set())
        clock = ClockLogger(cams, disp.clocks, cfg["clock_log"])
        clock.start()            # first latch straight away
        for i, cam in enumerate(cams):
            cam.on_frame(lambda trig, raw, ts, i=i:
                         disp.on_frame(i, trig, raw, ts))
        disp.run()
    except Exception:
        health.exception("dispatcher stopped")
        raise
    finally:
        for listener in listeners:
            listener.stop()


if __name__ == "__main__":
    main()
```

## plastic\_ejection\_report.docx

[Open the file](output/plastic_ejection_report.docx) · Word document, 150 KB

To: Karen Myers. For: Kathryn Daniels (this page), Ravi Lane, Linh Freeman. From: Fiber Systems Research. August 20, 2026

**Do not sign the Mesa Ridge quote. Spend \$15,700 instead of \$522,192. 44 of the 46 stands should keep the promise to the mills. Levelland 4 and Levelland 5 cannot, and the mills should be told so.**

The computers are fast enough. In January the valves fired at the wrong time, one run overheated, and the detector missed too much film. New computers with today’s software would have recovered about 5% of the January plastic, not 95%, and would shut down from heat in our sealed cabinets.

##### What we do instead

| **Action**                                                                                                                           | **Stands**                                                                         | **Cost**     |
|--------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|--------------|
| New dispatcher (the software that times the valves), the detector we used last October (det-M), low-power mode, 20 pictures a second | All 46                                                                             | \$0          |
| Move the nozzle bar to another existing bolt position                                                                                | 8: Idalou 4, Tahoka 3 and 4, Shallowater 4, Abernathy 2, Lorenzo 3, Meadow 1 and 2 | \$5,200      |
| Larger sealed cabinet, for stands beside dryers and burners                                                                          | 5: Tahoka 3, Slaton 3 and 4, Shallowater 3, Abernathy 3                            | \$10,500     |
| **Total**                                                                                                                            |                                                                                    | **\$15,700** |

##### What Kathryn can tell the mills

| **Gins open** | **Covered**                                                   | **Not covered**       |
|---------------|---------------------------------------------------------------|-----------------------|
| Sept 28       | Tahoka 1, 2, 3, 4. Levelland 1, 2, 3                          | **Levelland 4 and 5** |
| Oct 5         | Idalou 1–4. Slaton 1–4. Ropesville 1–4. Shallowater 1–4       |                       |
| Oct 12        | Lorenzo 1–3. Ralls 1–4. Wilson 1–3. O’Donnell 1–2. Meadow 1–3 |                       |
| Oct 19        | Crosbyton 1–3. Abernathy 1–3                                  |                       |

On the covered stands we expect 94–96% of module wrap and 84–91% of film on a full-feed hot afternoon. The promise is 90% and 75%.

- **This is a forecast.** It comes from the January logs and bench tests. The new software and this detector have not yet run together on a stand. Ropesville 2 is tested August 26–27. Please hold the letter to the mills until that result, on August 28. After that, a stand counts as covered once it passes its own drop test.

- **The five fast stands have the least room on film:** Tahoka 3 and 4, Idalou 4, Shallowater 4, Abernathy 2. They get the full test. If one fails, it comes off the list. Please keep \$8,400 in reserve for them (page 4).

- **Levelland needs care.** If its five stands feed one bale press, every Levelland bale will hold some lint from stands 4 and 5. Hector should confirm before anyone writes to mills that buy there.

**Needed Friday, August 21:** let the quote lapse, and order the five cabinets. They take three to four weeks, and Tahoka 3 opens September 28.

#### Why we missed 288 of 720 pieces

I put the camera clocks onto the computer’s clock, using the 30-second readings that rev 1.7 logs but never uses. Each detection could then be matched to its piece at the light curtain. A piece was knocked out if it crossed the bar 49 to 121 ms after the valve command, and rarely otherwise. That accounts for all but 13 of the misses.

(picture)

| **Cause**        | **Pieces** | **What happened**                                                                                                                                                                |
|------------------|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Valve too early  | 82         | The dispatcher assumes 104 ms from picture to valve call. At 45W it really takes 78, so every valve opened 26 ms early and slower pieces arrived after the jet had shut.         |
| Never seen       | 81         | The detector found nothing in any picture: 60 of 240 film, 21 of 480 wrap.                                                                                                       |
| Late, overheated | 72         | At 2:34 pm in run 2 the chip reached 85 °C and slowed by half. The 256-deep queue filled, and pictures waited up to nearly 18 seconds. From then on we recovered 2 of 83 pieces. |
| Late, disk write | 40         | Every 200th set is saved to disk, and the detector waits 100–260 ms while it is written. The next second or so of pictures is late. This happens in every run, hot or cool.      |
| Other            | 13         | Aimed correctly; the piece was unusually fast or slow, or stayed put.                                                                                                            |

**Why the slow setting did best.** In 25W mode the box takes 104 ms from picture to valve call. That is exactly the number typed into the dispatcher, so run 3 was aimed right by luck. The open door and fan did not cause it. Run 1 never overheated either, and it recovered only 56%.

##### What each fix is worth

| **Change**                                                           | **Wrap** | **Film** | **All** |
|----------------------------------------------------------------------|----------|----------|---------|
| January as it happened                                               | 63%      | 55%      | 60%     |
| New dispatcher, queues gone, same detector (January pieces replayed) | 94%      | 73%      | 87%     |
| Also change to det-M (from bench looks, at Ropesville 2)             | 96%      | 90%      | 94%     |
| Promise                                                              | 90%      | 75%      |         |

The first step fixes wrap but leaves film short of 75%. That is why we need both.

#### What we change, and how we know

**Dispatcher.** It now aims from the time the picture was taken, so computer delay no longer moves the shot. Later pictures of a piece refine the aim until the valve opens. Only the newest set is processed, and disk writes have their own thread. With the January detections and camera clocks played through the new code, and no queues, 637 of the 639 pieces the detector saw were on target.

**Detector: det-M v2.3.** A detector that misses a piece once tends to miss it every time, so what counts is how many pieces it never finds. Linh’s look-by-look sheet shows this directly. INT8 misses 29% of film on all five looks. Her estimate of 6% assumes the looks are independent. det-M has the lowest headline score and the best result on film:

| **Found at least once in 3 looks**     | **Wrap** | **Film** | **Expected film, covered stands** | **Stands meeting both promises** |
|----------------------------------------|----------|----------|-----------------------------------|----------------------------------|
| det-L fp16, 25W, 12 Hz (run 3 setting) | 95%      | 81%      | 70–78%                            | 31                               |
| det-L INT8, 25W, 20 Hz                 | 95%      | 69%      | 66–69%                            | 0                                |
| **det-M fp16, 25W, 20 Hz**             | **98%**  | **90%**  | **84–91%**                        | **44**                           |

January was harder on film than the bench: det-L saw 75% in the field where the bench predicts 81%. With that discount, det-M still gives 78% or better on every covered stand.

**Heat: 25W, and five larger cabinets.** Runs 1 and 2 both give 0.50 °C of cabinet rise per watt with the door shut. At 45W with det-L, any room above 66 °F ends in a slowdown. With det-M at 25W the limit is 107 °F. That clears 41 stands; the hottest of them is 100 °F. The other five see 117–121 °F and need the larger cabinet, which raises the limit to 126 °F.

**Nozzle bar: eight moves.** On fast feeders with the bar at 9 or 10 inches, the piece often gets there before the valve can open. At 16 inches every picture is usable. At 26 or 27 inches pieces have spread out too much. On the three long aprons 14 inches is best for the same reason. Levelland 4 and 5 run at about 450 ft/min, and the auger stops the bar at 10 inches. They would reach 60–63% of wrap there and 42–45% where they are, so I left them alone. Covering them means clearing the auger or moving the cameras upstream, after the season.

#### What I turned down, and why

[TABLE]

#### How we prove it before the gins open

| **When**            | **What**                                                                                                                          | **Pass, or else**                                                                                                   |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| Aug 24–25           | Ravi loads Ropesville 2 and runs the first checks below                                                                           | Health log: age about 75 ms, nothing dropped                                                                        |
| Aug 26–27           | **Ropesville 2, full test:** 320 wrap, 160 film, afternoon, full feed, door shut, after an hour’s warm-up. About 2 hours of drops | 298 wrap and 130 film. That shows 90% and 75% with 95% confidence. If it fails, we stop and Kathryn hears on Aug 28 |
| Aug 31–Sept 3       | Eight bar moves, two a day, Tahoka first                                                                                          | Then full test on Tahoka 4                                                                                          |
| Sept 11–18          | Cabinets arrive. Tahoka 3 first, full test by Sept 23                                                                             | No cabinet, no cover for Tahoka 3                                                                                   |
| By Sept 25          | Short tests at Tahoka 1–2 and Levelland 1–3: 60 wrap, 40 film, about 25 minutes                                                   | 54 wrap and 30 film                                                                                                 |
| Before each opening | Full test on Idalou 4, Shallowater 4, Abernathy 2; short test on the rest                                                         | As above                                                                                                            |

**What the marks can and cannot tell us.** The short test catches a stand that is set up wrong: one really pulling 80% of wrap passes 3 times in 100. The full marks are strict, and a fast stand performing as forecast would miss them by chance about one time in four. If a stand beats the promise but not the mark, repeat the test and count both together: 589 of 640 wrap and 254 of 320 film.

**If fast stands fail on film:** put det-M at 45W and 25 Hz, in a large cabinet, on Tahoka 4, Idalou 4, Shallowater 4 and Abernathy 2. That gives a third look: about 96% wrap and 88% film. Cost \$2,100 each, \$8,400 in all, and three to four weeks, so Tahoka 4 would open uncovered. Tahoka 3 is too hot for it and would stay off the list.

#### For Ravi: loading rev 1.8

- **Tested here:** the January replay (worst clock error 0.4 ms, with camera 5’s power loss in run 2 included), and live runs with stand-in cameras, detector and valves. Those covered disk stalls, a camera reboot, a time-of-day jump, a detector slower than the trigger, a dead camera, overlapping shots, a valve that refuses to close, and a crash. All passed. test_eject_dispatch.py repeats them without hardware.

- **Not tested:** gigecam, detector and valveio themselves; det-M speed inside this program; the serial link; lint. I assumed camera.latch() returns the same time of day as time.time(), and that the detector does not reuse a set’s image buffers after the next set arrives.

- **First checks:** restart the box after changing to 25W. Open health.log: rx_clock should stop rising after the first seconds. Compare one archived set with the live view. Blow each valve by hand.

- **Changed for you:** pipeline_ms and queue_max are gone. detect.log keeps its 13 columns and adds two; MOVE means a later look shifted the shot, LATE means it was too late to fire. Archiving stops below 20 GB free. Keep rev 1.7 and its station.json together for rollback.

- **Still true:** one dead camera blinds all eight lanes. Now health.log names it within a minute, so someone has to read that log each shift.

##### What I assumed

- This October is no hotter than the 2025 loggers. The tightest stands are Abernathy 3, with 5 °F to spare, and Levelland 3, with 7 °F.

- Every present cabinet heats up like Ropesville 2 did in January. Its door gasket was replaced afterward, so a tighter door could run warmer. At Levelland 3, the hottest stand keeping its cabinet, the plan still holds if the heat rise per watt is 15% worse.

- The survey speeds and their scatter hold at full feed, and det-M v2.3 behaves on the stands as it did on Linh’s rig, less the 7% film discount.

- There is seed cotton to run these tests before opening. If not, test on the first modules, and keep the stand off the list until it passes.

The stand plan workbook has every input and formula. Change a blue cell and the plan follows.

## stand\_plan.xlsx

[Open the file](output/stand_plan.xlsx) · Excel workbook, 125 KB

**Sheet: Stand plan**

| Stand plan: 46 stands |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Settings are the same on every stand. Only the bar distance, apron speed and camera addresses change in station.json. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Protected: 44 stands.  Not protected: 2.  Bar moves: 8.  Large cabinets: 5.  Cost: \$15,700 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Gin | Stand | Gin opens | Detector | Power mode | Trigger Hz | Bar now, in | Set bar to, in | Bar work | Cabinet work | Wrap expected | Film expected | Protected | Chip °C, hottest day | Cost |
| IDA-1 | Idalou | 1 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 18 | 18 | Leave | None | 0.9587 | 0.898 | YES | 76.4583 | 0 |
| IDA-2 | Idalou | 2 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 18 | 18 | Leave | None | 0.9595 | 0.8969 | YES | 77.5694 | 0 |
| IDA-3 | Idalou | 3 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 17 | 17 | Leave | None | 0.9606 | 0.9067 | YES | 77.0139 | 0 |
| IDA-4 | Idalou | 4 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 10 | 16 | Move 10 to 16 in | None | 0.9449 | 0.8411 | YES | 78.125 | 650 |
| LOR-1 | Lorenzo | 1 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 18 | 18 | Leave | None | 0.9599 | 0.9032 | YES | 75.9028 | 0 |
| LOR-2 | Lorenzo | 2 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 18 | 18 | Leave | None | 0.9564 | 0.8979 | YES | 75.9028 | 0 |
| LOR-3 | Lorenzo | 3 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 26 | 14 | Move 26 to 14 in | None | 0.9626 | 0.912 | YES | 77.0139 | 650 |
| RAL-1 | Ralls | 1 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 19 | 19 | Leave | None | 0.9569 | 0.8908 | YES | 78.6806 | 0 |
| RAL-2 | Ralls | 2 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 19 | 19 | Leave | None | 0.9584 | 0.8915 | YES | 78.125 | 0 |
| RAL-3 | Ralls | 3 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 19 | 19 | Leave | None | 0.9576 | 0.8926 | YES | 79.2361 | 0 |
| RAL-4 | Ralls | 4 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 19 | 19 | Leave | None | 0.9575 | 0.889 | YES | 79.7917 | 0 |
| CRO-1 | Crosbyton | 1 | 2026-10-19 | det-M-fp16-v2.3 | 25W | 20 | 16 | 16 | Leave | None | 0.9621 | 0.9105 | YES | 75.3472 | 0 |
| CRO-2 | Crosbyton | 2 | 2026-10-19 | det-M-fp16-v2.3 | 25W | 20 | 16 | 16 | Leave | None | 0.9615 | 0.9093 | YES | 75.3472 | 0 |
| CRO-3 | Crosbyton | 3 | 2026-10-19 | det-M-fp16-v2.3 | 25W | 20 | 16 | 16 | Leave | None | 0.962 | 0.9084 | YES | 75.9028 | 0 |
| SLA-1 | Slaton | 1 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 20 | 20 | Leave | None | 0.9534 | 0.8706 | YES | 79.2361 | 0 |
| SLA-2 | Slaton | 2 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 20 | 20 | Leave | None | 0.9524 | 0.8667 | YES | 79.7917 | 0 |
| SLA-3 | Slaton | 3 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 20 | 20 | Leave | Large sealed cabinet | 0.9532 | 0.8691 | YES | 80.9583 | 2100 |
| SLA-4 | Slaton | 4 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 20 | 20 | Leave | Large sealed cabinet | 0.9517 | 0.8643 | YES | 79.8472 | 2100 |
| WIL-1 | Wilson | 1 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 17 | 17 | Leave | None | 0.9601 | 0.9005 | YES | 77.5694 | 0 |
| WIL-2 | Wilson | 2 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 17 | 17 | Leave | None | 0.9596 | 0.8994 | YES | 78.125 | 0 |
| WIL-3 | Wilson | 3 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 17 | 17 | Leave | None | 0.9606 | 0.9023 | YES | 77.5694 | 0 |
| TAH-1 | Tahoka | 1 | 2026-09-28 | det-M-fp16-v2.3 | 25W | 20 | 21 | 21 | Leave | None | 0.9514 | 0.8637 | YES | 79.7917 | 0 |
| TAH-2 | Tahoka | 2 | 2026-09-28 | det-M-fp16-v2.3 | 25W | 20 | 21 | 21 | Leave | None | 0.9508 | 0.8619 | YES | 80.3472 | 0 |
| TAH-3 | Tahoka | 3 | 2026-09-28 | det-M-fp16-v2.3 | 25W | 20 | 9 | 16 | Move 9 to 16 in | Large sealed cabinet | 0.9453 | 0.8428 | YES | 80.4028 | 2750 |
| TAH-4 | Tahoka | 4 | 2026-09-28 | det-M-fp16-v2.3 | 25W | 20 | 9 | 16 | Move 9 to 16 in | None | 0.9455 | 0.8443 | YES | 79.7917 | 650 |
| ODO-1 | O'Donnell | 1 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 18 | 18 | Leave | None | 0.9595 | 0.9046 | YES | 78.125 | 0 |
| ODO-2 | O'Donnell | 2 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 18 | 18 | Leave | None | 0.9584 | 0.9025 | YES | 78.6806 | 0 |
| ROP-1 | Ropesville | 1 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 18 | 18 | Leave | None | 0.959 | 0.8956 | YES | 77.5694 | 0 |
| ROP-2 | Ropesville | 2 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 18 | 18 | Leave | None | 0.9589 | 0.8969 | YES | 77.5694 | 0 |
| ROP-3 | Ropesville | 3 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 18 | 18 | Leave | None | 0.9582 | 0.8954 | YES | 78.125 | 0 |
| ROP-4 | Ropesville | 4 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 18 | 18 | Leave | None | 0.9576 | 0.8936 | YES | 78.125 | 0 |
| MEA-1 | Meadow | 1 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 28 | 14 | Move 28 to 14 in | None | 0.963 | 0.9132 | YES | 76.4583 | 650 |
| MEA-2 | Meadow | 2 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 28 | 14 | Move 28 to 14 in | None | 0.9628 | 0.9126 | YES | 77.0139 | 650 |
| MEA-3 | Meadow | 3 | 2026-10-12 | det-M-fp16-v2.3 | 25W | 20 | 18 | 18 | Leave | None | 0.9589 | 0.9017 | YES | 76.4583 | 0 |
| LEV-1 | Levelland | 1 | 2026-09-28 | det-M-fp16-v2.3 | 25W | 20 | 19 | 19 | Leave | None | 0.9572 | 0.8861 | YES | 80.3472 | 0 |
| LEV-2 | Levelland | 2 | 2026-09-28 | det-M-fp16-v2.3 | 25W | 20 | 19 | 19 | Leave | None | 0.9567 | 0.8848 | YES | 80.3472 | 0 |
| LEV-3 | Levelland | 3 | 2026-09-28 | det-M-fp16-v2.3 | 25W | 20 | 19 | 19 | Leave | None | 0.9576 | 0.8872 | YES | 80.9028 | 0 |
| LEV-4 | Levelland | 4 | 2026-09-28 | det-M-fp16-v2.3 | 25W | 20 | 9 | 9 | Leave | None | 0.4459 | 0.3324 | NO | 79.2361 | 0 |
| LEV-5 | Levelland | 5 | 2026-09-28 | det-M-fp16-v2.3 | 25W | 20 | 9 | 9 | Leave | None | 0.418 | 0.3116 | NO | 79.7917 | 0 |
| SHA-1 | Shallowater | 1 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 19 | 19 | Leave | None | 0.958 | 0.8903 | YES | 78.6806 | 0 |
| SHA-2 | Shallowater | 2 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 19 | 19 | Leave | None | 0.9567 | 0.8912 | YES | 78.6806 | 0 |
| SHA-3 | Shallowater | 3 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 19 | 19 | Leave | Large sealed cabinet | 0.9584 | 0.8917 | YES | 80.4028 | 2100 |
| SHA-4 | Shallowater | 4 | 2026-10-05 | det-M-fp16-v2.3 | 25W | 20 | 10 | 16 | Move 10 to 16 in | None | 0.9448 | 0.8416 | YES | 79.2361 | 650 |
| ABE-1 | Abernathy | 1 | 2026-10-19 | det-M-fp16-v2.3 | 25W | 20 | 20 | 20 | Leave | None | 0.9541 | 0.8721 | YES | 77.0139 | 0 |
| ABE-2 | Abernathy | 2 | 2026-10-19 | det-M-fp16-v2.3 | 25W | 20 | 9 | 16 | Move 9 to 16 in | None | 0.9462 | 0.8476 | YES | 77.5694 | 650 |
| ABE-3 | Abernathy | 3 | 2026-10-19 | det-M-fp16-v2.3 | 25W | 20 | 20 | 20 | Leave | Large sealed cabinet | 0.9528 | 0.8684 | YES | 82.0694 | 2100 |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 15700 |
| Protected = YES when wrap is at least 90% and film at least 75%, both as expected and in the low case, and the chip stays below 85 °C in the hottest room on the survey. It is a forecast until the stand passes its drop test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pass marks. Full: 298 of 320 wrap and 130 of 160 film. Short: 54 of 60 wrap and 30 of 40 film. A stand that fails is struck off the list until it passes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blue cells can be changed: set another surveyed bar position, or type "Large sealed cabinet" or "None", and the row recalculates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LEV-4 and LEV-5 still get the new dispatcher and settings. It costs nothing and catches more than today, but they stay off the list. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Settings**

| Settings and limits |   |   |   |
|---|---|---|---|
| Blue cells are inputs. Change one and the Working and Stand plan sheets follow. |   |   |   |
| Fleet settings (same on all 46 stands) |   |   |   |
| Detector | det-M-fp16-v2.3 |   | Registry name on Linh's bench sheet. If you change it, change its p99 and watts below as well |
| Power mode | 25W |   | Set at boot: restart the box after changing it |
| Trigger rate | 20 | Hz | Fixed tap on the trigger generator |
| Detector, set of 8, p99 | 42 | ms | Bench sheet, det-M, 25W |
| Module power at this rate | 22.5 | W | Bench sheet, det-M, 25W, 20 Hz |
| Time from picture to valve call |   |   |   |
| Exposure | 0.4 | ms | FSR-114 sec. 2 |
| Eight frames over the shared link | 26 | ms | 8 x 3.25 ms, FSR-114 sec. 2. January logs: camera 8 arrives at 26.1 ms |
| Debayer and resize | 7 | ms | FSR-114 sec. 3. January logs: 7 ms |
| Decode, track, valve call | 2 | ms | FSR-114 sec. 3. January logs: 2.2 ms |
| Total, picture to valve call | 77.4 | ms | Sum of the four and the detector |
| Jet |   |   |   |
| Jet catches pieces from | 49 | ms after valve command | Fitted to 720 January pieces. Component sheet says 45 |
| Jet catches pieces until | 121 | ms after valve command | Fitted. Component sheet says 125 |
| Aim point | 85 | ms after valve command | 45 ms lead + half of 80 ms pulse |
| Knocked out when hit mid-jet | 0.98 | share | January: 363 of 370 pieces that crossed 55-112 ms after the command |
| Heat |   |   |   |
| Chip over cabinet air | 0.75 | °C per W of module | FSR-114 sec. 3. January telemetry: 0.75 |
| Present cabinet over room, door shut | 0.5 | °C per W inside | Fitted to runs 1 and 2 telemetry: 0.500 in both, time constant 14 min |
| Large sealed cabinet over room | 0.3 | °C per W inside | Shop measurement, parts sheet |
| Other loads in cabinet | 30 | W | FSR-114 sec. 4 |
| Chip slows down at | 85 | °C | FSR-114 sec. 3 |
| Promise to the mills |   |   |   |
| Module wrap | 0.9 | share | Kathryn Daniels, Aug 14 |
| Clear or white film | 0.75 | share | Kathryn Daniels, Aug 14 |
| Low case |   |   |   |
| Film discount, field against bench | 0.93 | x | January: det-L saw 75% of film; the bench table predicts 81% at the same number of looks |
| Costs |   |   |   |
| Move nozzle bar | 650 | \$ each | Parts sheet, T. Zhou, Aug 12 |
| Large sealed cabinet | 2100 | \$ each | Parts sheet, 3 to 4 weeks |

**Sheet: Working**

| Working, stand by stand |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every figure on the Stand plan comes from here. Speeds and temperatures are the June survey. mm divided by m/s is ms. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Apron speed ft/min | Std dev ft/min | Bar set to, in | Hottest room °F | Cabinet °C per W | Speed m/s | Camera centre to bar, mm | Apron travel per picture, mm | Last usable look at y, mm | Usable looks per piece | Arrival scatter, ms (1 sd) | Aimed inside the jet | Wrap found | Film found | WRAP expected |
| IDA-1 | 262 | 10 | 18 | 92 | 0.5 | 1.331 | 457.2 | 66.548 | 120 | 3.6064 | 11.5783 | 0.9981 | 0.9801 | 0.918 | 0.9587 |
| IDA-2 | 268 | 9.5 | 18 | 94 | 0.5 | 1.3614 | 457.2 | 68.072 | 120 | 3.5257 | 10.5521 | 0.9994 | 0.9797 | 0.9158 | 0.9595 |
| IDA-3 | 241 | 9 | 17 | 93 | 0.5 | 1.2243 | 431.8 | 61.214 | 120 | 3.9207 | 11.3781 | 0.9984 | 0.9817 | 0.9267 | 0.9606 |
| IDA-4 | 392 | 20.5 | 16 | 95 | 0.5 | 1.9914 | 406.4 | 99.568 | 120 | 2.4104 | 10.1361 | 0.9996 | 0.9646 | 0.8586 | 0.9449 |
| LOR-1 | 249 | 9 | 18 | 91 | 0.5 | 1.2649 | 457.2 | 63.246 | 120 | 3.7947 | 11.4426 | 0.9983 | 0.9811 | 0.9232 | 0.9599 |
| LOR-2 | 255 | 10.5 | 18 | 91 | 0.5 | 1.2954 | 457.2 | 64.77 | 120 | 3.7054 | 12.7773 | 0.9952 | 0.9806 | 0.9207 | 0.9564 |
| LOR-3 | 228 | 9.6 | 14 | 93 | 0.5 | 1.1582 | 355.6 | 57.912 | 120 | 4.1442 | 10.67 | 0.9993 | 0.983 | 0.9313 | 0.9626 |
| RAL-1 | 281 | 11 | 19 | 96 | 0.5 | 1.4275 | 482.6 | 71.374 | 120 | 3.3626 | 11.9009 | 0.9975 | 0.9789 | 0.9113 | 0.9569 |
| RAL-2 | 284 | 10 | 19 | 95 | 0.5 | 1.4427 | 482.6 | 72.136 | 120 | 3.327 | 10.6102 | 0.9993 | 0.9787 | 0.9103 | 0.9584 |
| RAL-3 | 277 | 10.5 | 19 | 97 | 0.5 | 1.4072 | 482.6 | 70.358 | 120 | 3.4111 | 11.663 | 0.998 | 0.9791 | 0.9126 | 0.9576 |
| RAL-4 | 290 | 11 | 19 | 98 | 0.5 | 1.4732 | 482.6 | 73.66 | 120 | 3.2582 | 11.2326 | 0.9986 | 0.9783 | 0.9084 | 0.9575 |
| CRO-1 | 233 | 8.5 | 16 | 90 | 0.5 | 1.1836 | 406.4 | 59.182 | 120 | 4.0553 | 10.6511 | 0.9993 | 0.9825 | 0.9298 | 0.9621 |
| CRO-2 | 236 | 9 | 16 | 90 | 0.5 | 1.1989 | 406.4 | 59.944 | 120 | 4.0037 | 11.017 | 0.9989 | 0.9822 | 0.9289 | 0.9615 |
| CRO-3 | 240 | 8 | 16 | 91 | 0.5 | 1.2192 | 406.4 | 60.96 | 120 | 3.937 | 9.4969 | 0.9998 | 0.9818 | 0.9271 | 0.962 |
| SLA-1 | 334 | 12.5 | 20 | 97 | 0.5 | 1.6967 | 508 | 84.836 | 120 | 2.829 | 10.4295 | 0.9994 | 0.9734 | 0.8889 | 0.9534 |
| SLA-2 | 341 | 12.5 | 20 | 98 | 0.5 | 1.7323 | 508 | 86.614 | 120 | 2.7709 | 10.0433 | 0.9997 | 0.9722 | 0.8847 | 0.9524 |
| SLA-3 | 337 | 12 | 20 | 119 | 0.3 | 1.712 | 508 | 85.598 | 120 | 2.8038 | 9.8507 | 0.9997 | 0.9729 | 0.8871 | 0.9532 |
| SLA-4 | 345 | 13 | 20 | 117 | 0.3 | 1.7526 | 508 | 87.63 | 120 | 2.7388 | 10.2261 | 0.9996 | 0.9715 | 0.8824 | 0.9517 |
| WIL-1 | 258 | 9.5 | 17 | 94 | 0.5 | 1.3106 | 431.8 | 65.532 | 120 | 3.6623 | 10.6009 | 0.9993 | 0.9804 | 0.9195 | 0.9601 |
| WIL-2 | 260 | 10 | 17 | 95 | 0.5 | 1.3208 | 431.8 | 66.04 | 120 | 3.6342 | 11.0027 | 0.9989 | 0.9803 | 0.9188 | 0.9596 |
| WIL-3 | 254 | 9 | 17 | 94 | 0.5 | 1.2903 | 431.8 | 64.516 | 120 | 3.72 | 10.3339 | 0.9995 | 0.9807 | 0.9211 | 0.9606 |
| TAH-1 | 346 | 12.5 | 21 | 98 | 0.5 | 1.7577 | 533.4 | 87.884 | 120 | 2.7309 | 10.3033 | 0.9995 | 0.9713 | 0.8818 | 0.9514 |
| TAH-2 | 349 | 13 | 21 | 99 | 0.5 | 1.7729 | 533.4 | 88.646 | 120 | 2.7074 | 10.5481 | 0.9994 | 0.9708 | 0.8801 | 0.9508 |
| TAH-3 | 388 | 20.5 | 16 | 118 | 0.3 | 1.971 | 406.4 | 98.552 | 120 | 2.4353 | 10.3189 | 0.9995 | 0.9651 | 0.8604 | 0.9453 |
| TAH-4 | 384 | 21 | 16 | 98 | 0.5 | 1.9507 | 406.4 | 97.536 | 120 | 2.4606 | 10.7635 | 0.9992 | 0.9656 | 0.8622 | 0.9455 |
| ODO-1 | 244 | 9 | 18 | 95 | 0.5 | 1.2395 | 457.2 | 61.976 | 120 | 3.8725 | 11.8786 | 0.9976 | 0.9815 | 0.9253 | 0.9595 |
| ODO-2 | 247 | 9.5 | 18 | 96 | 0.5 | 1.2548 | 457.2 | 62.738 | 120 | 3.8254 | 12.2591 | 0.9967 | 0.9812 | 0.924 | 0.9584 |
| ROP-1 | 271 | 10 | 18 | 94 | 0.5 | 1.3767 | 457.2 | 68.834 | 120 | 3.4866 | 10.8833 | 0.9991 | 0.9795 | 0.9147 | 0.959 |
| ROP-2 | 266 | 10 | 18 | 94 | 0.5 | 1.3513 | 457.2 | 67.564 | 120 | 3.5522 | 11.2609 | 0.9986 | 0.9798 | 0.9165 | 0.9589 |
| ROP-3 | 269 | 10.5 | 18 | 95 | 0.5 | 1.3665 | 457.2 | 68.326 | 120 | 3.5126 | 11.5835 | 0.9981 | 0.9796 | 0.9154 | 0.9582 |
| ROP-4 | 273 | 11 | 18 | 95 | 0.5 | 1.3868 | 457.2 | 69.342 | 120 | 3.4611 | 11.8116 | 0.9977 | 0.9794 | 0.914 | 0.9576 |
| MEA-1 | 224 | 9.4 | 14 | 92 | 0.5 | 1.1379 | 355.6 | 56.896 | 120 | 4.2182 | 10.7867 | 0.9992 | 0.9834 | 0.9326 | 0.963 |
| MEA-2 | 226 | 9.5 | 14 | 93 | 0.5 | 1.1481 | 355.6 | 57.404 | 120 | 4.1809 | 10.7279 | 0.9992 | 0.9832 | 0.932 | 0.9628 |
| MEA-3 | 251 | 9.5 | 18 | 92 | 0.5 | 1.2751 | 457.2 | 63.754 | 120 | 3.7645 | 11.9016 | 0.9975 | 0.9809 | 0.9224 | 0.9589 |
| LEV-1 | 301 | 11.5 | 19 | 99 | 0.5 | 1.5291 | 482.6 | 76.454 | 120 | 3.1391 | 10.9703 | 0.999 | 0.9777 | 0.9051 | 0.9572 |
| LEV-2 | 305 | 12 | 19 | 99 | 0.5 | 1.5494 | 482.6 | 77.47 | 120 | 3.098 | 11.1748 | 0.9987 | 0.9775 | 0.904 | 0.9567 |
| LEV-3 | 298 | 11 | 19 | 100 | 0.5 | 1.5138 | 482.6 | 75.692 | 120 | 3.1707 | 10.6871 | 0.9992 | 0.9779 | 0.906 | 0.9576 |
| LEV-4 | 447 | 18.5 | 9 | 97 | 0.5 | 2.2708 | 228.6 | 113.538 | -58.4241 | 0.5423 | 6.3536 | 1 | 0.455 | 0.3392 | 0.4459 |
| LEV-5 | 452 | 19 | 9 | 98 | 0.5 | 2.2962 | 228.6 | 114.808 | -61.6346 | 0.5084 | 6.3818 | 1 | 0.4265 | 0.3179 | 0.418 |
| SHA-1 | 287 | 10.5 | 19 | 96 | 0.5 | 1.458 | 482.6 | 72.898 | 120 | 3.2923 | 10.9282 | 0.999 | 0.9785 | 0.9093 | 0.958 |
| SHA-2 | 279 | 11 | 19 | 96 | 0.5 | 1.4173 | 482.6 | 70.866 | 120 | 3.3867 | 12.058 | 0.9972 | 0.979 | 0.9119 | 0.9567 |
| SHA-3 | 283 | 10 | 19 | 118 | 0.3 | 1.4376 | 482.6 | 71.882 | 120 | 3.3388 | 10.6791 | 0.9993 | 0.9787 | 0.9106 | 0.9584 |
| SHA-4 | 390 | 21.5 | 16 | 97 | 0.5 | 1.9812 | 406.4 | 99.06 | 120 | 2.4228 | 10.7257 | 0.9992 | 0.9648 | 0.8595 | 0.9448 |
| ABE-1 | 332 | 11.5 | 20 | 93 | 0.5 | 1.6866 | 508 | 84.328 | 120 | 2.846 | 9.7007 | 0.9998 | 0.9737 | 0.8901 | 0.9541 |
| ABE-2 | 376 | 21 | 16 | 94 | 0.5 | 1.9101 | 406.4 | 95.504 | 120 | 2.513 | 11.1669 | 0.9987 | 0.9667 | 0.866 | 0.9462 |
| ABE-3 | 338 | 12.5 | 20 | 121 | 0.3 | 1.717 | 508 | 85.852 | 120 | 2.7955 | 10.206 | 0.9996 | 0.9727 | 0.8865 | 0.9528 |
| Last usable look: the piece must reach the bar no sooner than the picture-to-valve time plus 49 ms. Past that, the jet cannot catch it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Usable looks: length of apron in view before that point, divided by travel per picture. Found: read from the Options table, between whole numbers of looks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Arrival scatter: the survey speed scatter over the distance left after the last look, which is the look that sets the shot. Low case uses the first look instead, the 5th-percentile wrap table and the film discount. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A 40,000-piece simulation of the same stands, with random arrival phase and timing, agrees within 1.3 points on all 44 protected stands. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Options**

| Detector options |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Why det-M, why 25W, why 20 Hz |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Share of pieces found at least once, by number of looks in a row |   |   |   |   |   |   |   |   |   |   |   |   |
| Detector | Class | 0 looks | 1 look | 2 looks | 3 looks | 4 looks | 5 looks | Low case: 1 | 2 | 3 | 4 | 5 |
| det-L-fp16-v3.1 | wrap | 0 | 0.8805 | 0.9363 | 0.9452 | 0.9488 | 0.9524 | 0.861 | 0.9179 | 0.927 | 0.931 | 0.9357 |
| det-L-fp16-v3.1 | film | 0 | 0.6985 | 0.7885 | 0.809 | 0.8192 | 0.8269 | 0.6577 | 0.7471 | 0.7692 | 0.7808 | 0.7885 |
| det-L-int8-v3.1 | wrap | 0 | 0.8505 | 0.9411 | 0.954 | 0.9595 | 0.9667 | 0.8319 | 0.9244 | 0.9388 | 0.944 | 0.9524 |
| det-L-int8-v3.1 | film | 0 | 0.55 | 0.6577 | 0.6897 | 0.7038 | 0.7077 | 0.5062 | 0.6105 | 0.641 | 0.6558 | 0.6615 |
| det-M-fp16-v2.3 | wrap | 0 | 0.839 | 0.956 | 0.977 | 0.9821 | 0.9881 | 0.8228 | 0.9429 | 0.9659 | 0.9714 | 0.9786 |
| det-M-fp16-v2.3 | film | 0 | 0.6254 | 0.8288 | 0.9013 | 0.9288 | 0.9462 | 0.6 | 0.801 | 0.8756 | 0.9038 | 0.9231 |
| Missed pieces are not independent: INT8 misses 29% of film on all five looks. Multiplying single-look odds gives 6% and is wrong. Low case = 5th percentile from resampling the pieces 2,000 times (pasted values). |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Speed and heat |   |   |   |   |   |   |   |   |   |   |   |   |
| Detector | Power mode | Trigger Hz | Set of 8, p99 ms | Busy share of each trigger period | Module W | Hottest room it can take, present cabinet °F | Stands that stay below 85 °C, present cabinet | Hottest room, large cabinet °F | Stands OK, large cabinet |   |   |   |
| det-L-fp16-v3.1 | 45W | 20 | 47 | 0.88 | 41 | 65.75 | 0 | 91.31 | 5 |   |   |   |
| det-L-fp16-v3.1 | 25W | 12 | 75 | 0.84 | 23.5 | 105.125 | 41 | 124.385 | 46 |   |   |   |
| det-L-int8-v3.1 | 45W | 20 | 24 | 0.46 | 29.5 | 91.625 | 5 | 113.045 | 41 |   |   |   |
| det-L-int8-v3.1 | 25W | 20 | 39 | 0.74 | 22 | 108.5 | 41 | 127.22 | 46 |   |   |   |
| det-L-int8-v3.1 | 25W | 25 | 39 | 0.925 | 24 | 104 | 41 | 123.44 | 46 |   |   |   |
| det-M-fp16-v2.3 | 45W | 20 | 27 | 0.52 | 31 | 88.25 | 0 | 110.21 | 41 |   |   |   |
| det-M-fp16-v2.3 | 25W | 20 | 42 | 0.8 | 22.5 | 107.375 | 41 | 126.275 | 46 |   |   |   |
| 3. Recovery on the 46 stands, new dispatcher and bar positions as planned (pasted from this workbook with each option set in turn) |   |   |   |   |   |   |   |   |   |   |   |   |
| Detector | Power mode | Trigger Hz | Stands meeting wrap | Stands meeting film | Stands meeting both | Film range, protected 44 | Both, in the low case | Verdict |   |   |   |   |
| det-L-fp16-v3.1 | 45W | 20 | 44 | 44 | 44 | 78% to 80% | 0 | Needs a room below 66 °F. Fails film in the low case. |   |   |   |   |
| det-L-fp16-v3.1 | 25W | 12 | 32 | 31 | 31 | 70% to 78% | 0 | 12 Hz gives too few looks on fast stands. In January it saw 72.5% of film at Ropesville. |   |   |   |   |
| det-L-int8-v3.1 | 25W | 20 | 44 | 0 | 0 | 66% to 69% | 0 | Fails film on every stand, at any speed. |   |   |   |   |
| det-L-int8-v3.1 | 25W | 25 | 44 | 0 | 0 | 68% to 69% | 0 | More looks do not help: it misses the same pieces every time. |   |   |   |   |
| det-M-fp16-v2.3 | 25W | 20 | 44 | 44 | 44 | 84% to 91% | 44 | Chosen. |   |   |   |   |
| 4. The eight bar moves: same settings, bar left where it is now |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Bar now, in | Wrap | Film |   | Bar moved to, in | Wrap | Film |   |   |   |   |   |
| IDA-4 | 10 | 0.8483 | 0.6583 |   | 16 | 0.9449 | 0.8411 |   |   |   |   |   |
| LOR-3 | 26 | 0.869 | 0.8234 |   | 14 | 0.9626 | 0.912 |   |   |   |   |   |
| TAH-3 | 9 | 0.8232 | 0.6146 |   | 16 | 0.9453 | 0.8428 |   |   |   |   |   |
| TAH-4 | 9 | 0.8274 | 0.6219 |   | 16 | 0.9455 | 0.8443 |   |   |   |   |   |
| MEA-1 | 28 | 0.8366 | 0.7933 |   | 14 | 0.963 | 0.9132 |   |   |   |   |   |
| MEA-2 | 28 | 0.8387 | 0.795 |   | 14 | 0.9628 | 0.9126 |   |   |   |   |   |
| SHA-4 | 10 | 0.8504 | 0.6621 |   | 16 | 0.9448 | 0.8416 |   |   |   |   |   |
| ABE-2 | 9 | 0.836 | 0.6371 |   | 16 | 0.9462 | 0.8476 |   |   |   |   |   |
| LEV-4 | 9 | 0.4459 | 0.3324 |   | 10 | 0.6299 | 0.4695 |   |   |   |   |   |
| LEV-5 | 9 | 0.418 | 0.3116 |   | 10 | 0.5999 | 0.4472 |   |   |   |   |   |
| LEV-4 and LEV-5 miss the promise at both positions their aprons allow. Pasted values, same formulas as the Working sheet. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Trial misses**

| January trial: what happened to each of the 720 pieces |   |   |   |   |
|---|---|---|---|---|
| Counts come from the Trial pieces sheet. |   |   |   |   |
| Cause | Run 1 | Run 2 | Run 3 | All |
| Recovered | 134 | 107 | 191 | 432 |
| Detector never saw it | 21 | 25 | 35 | 81 |
| Valve late: queue after overheating | 0 | 72 | 0 | 72 |
| Valve late: queue after a disk write | 24 | 7 | 9 | 40 |
| Valve early: lead typed as 104 ms, really 78 ms | 58 | 24 | 0 | 82 |
| Aimed right; piece fast, slow or stayed put | 3 | 5 | 5 | 13 |
| Total | 240 | 240 | 240 | 720 |
| What each idea would have recovered from the same 720 pieces |   |   |   |   |
| Change | Run 1 | Run 2 | Run 3 | All |
| January as it was, recomputed as a check (actual: 56%, 45%, 80%, 60%) | 0.543 | 0.459 | 0.786 | 0.596 |
| MR-900, dispatcher unmodified as quoted | 0.051 | 0.048 | 0.035 | 0.045 |
| Running average of pipeline\_ms, last minute | 0.617 | 0.491 | 0.71 | 0.606 |
| Disk and queue fixed, 104 ms left in place | 0.611 | 0.679 | 0.822 | 0.704 |
| Rev 1.8 dispatcher, queues gone, detector det-L as in January | 0.891 | 0.878 | 0.833 | 0.867 |
| of which wrap | 0.95 | 0.955 | 0.9 | 0.935 |
| of which film | 0.771 | 0.723 | 0.698 | 0.731 |
| Pasted from a replay of the logs. Each shot is scored by when the piece crossed the bar, with the jet figures on the Settings sheet. The MR-900 line allows it its own 8.6 ms and no queues. |   |   |   |   |
| The replay leaves the disk writes out of the MR-900 line because they would change it little: the dispatcher would still fire about 60 ms early. |   |   |   |   |

**Sheet: Trial pieces**

| January trial, piece by piece |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Camera clocks put on computer time with the 30 s latches, then each detection matched to its piece at the light curtain. |   |   |   |   |   |   |   |   |
| Run | Piece | Class | Lane | Cause | Pictures it was found in | Picture to valve call, ms (first look) | Piece at bar, ms after valve command | Recovered |
| 1 | A001 | film | 4 | Detector never saw it | 0 |   |   | N |
| 1 | A002 | wrap | 2 | Recovered | 2 | 73.6 | 104.4 | Y |
| 1 | A003 | film | 6 | Recovered | 3 | 82.2 | 103.3 | Y |
| 1 | A004 | wrap | 1 | Recovered | 3 | 77.6 | 99.1 | Y |
| 1 | A005 | film | 2 | Recovered | 4 | 99.7 | 109.8 | Y |
| 1 | A006 | wrap | 7 | Recovered | 4 | 80.4 | 104.2 | Y |
| 1 | A007 | wrap | 7 | Valve early: lead typed as 104 ms, really 78 ms | 3 | 79.2 | 151.6 | N |
| 1 | A008 | wrap | 1 | Valve early: lead typed as 104 ms, really 78 ms | 2 | 75 | 128.2 | N |
| 1 | A009 | wrap | 3 | Valve late: queue after a disk write | 3 | 149.2 | 25 | N |
| 1 | A010 | film | 7 | Detector never saw it | 0 |   |   | N |
| 1 | A011 | wrap | 4 | Recovered | 3 | 80.1 | 114.7 | Y |
| 1 | A012 | wrap | 8 | Recovered | 3 | 76.1 | 111.6 | Y |
| 1 | A013 | wrap | 4 | Recovered | 3 | 80.6 | 111.5 | Y |
| 1 | A014 | wrap | 6 | Valve early: lead typed as 104 ms, really 78 ms | 3 | 76.8 | 139 | N |
| 1 | A015 | wrap | 4 | Recovered | 3 | 74.5 | 112.9 | Y |
| 1 | A016 | wrap | 1 | Valve early: lead typed as 104 ms, really 78 ms | 4 | 78.7 | 121.7 | N |
| 1 | A017 | wrap | 6 | Valve early: lead typed as 104 ms, really 78 ms | 4 | 75 | 130.4 | N |
| 1 | A018 | film | 5 | Valve early: lead typed as 104 ms, really 78 ms | 4 | 77.9 | 134.5 | N |
| 1 | A019 | film | 7 | Recovered | 4 | 76 | 103 | Y |
| 1 | A020 | wrap | 1 | Valve early: lead typed as 104 ms, really 78 ms | 3 | 75.9 | 131.7 | N |
| 1 | A021 | film | 5 | Detector never saw it | 0 |   |   | N |
| 1 | A022 | wrap | 8 | Recovered | 4 | 75.7 | 96.4 | Y |
| 1 | A023 | wrap | 7 | Recovered | 3 | 76.9 | 78.9 | Y |
| 1 | A024 | wrap | 7 | Recovered | 3 | 76.4 | 122.4 | Y |
| 1 | A025 | wrap | 7 | Valve late: queue after a disk write | 3 | 232.3 | -22.1 | N |
| 1 | A026 | wrap | 6 | Recovered | 3 | 101 | 86.1 | Y |
| 1 | A027 | film | 4 | Detector never saw it | 0 |   |   | N |
| 1 | A028 | wrap | 5 | Recovered | 3 | 78.1 | 90.1 | Y |
| 1 | A029 | wrap | 3 | Recovered | 4 | 130.3 | 86.2 | Y |
| 1 | A030 | wrap | 5 | Valve early: lead typed as 104 ms, really 78 ms | 3 | 76 | 118.4 | N |
| 1 | A031 | wrap | 3 | Recovered | 3 | 76.4 | 94.3 | Y |
| 1 | A032 | film | 4 | Detector never saw it | 0 |   |   | N |
| 1 | A033 | film | 5 | Valve late: queue after a disk write | 3 | 284.6 | -94.7 | N |
| 1 | A034 | film | 1 | Recovered | 1 | 79.3 | 101.3 | Y |
| 1 | A035 | wrap | 4 | Recovered | 4 | 75.4 | 103.2 | Y |
| 1 | A036 | film | 7 | Recovered | 4 | 106.9 | 97.6 | Y |
| 1 | A037 | wrap | 2 | Detector never saw it | 0 |   |   | N |
| 1 | A038 | wrap | 3 | Recovered | 3 | 82.4 | 82.3 | Y |
| 1 | A039 | wrap | 7 | Valve early: lead typed as 104 ms, really 78 ms | 4 | 79.5 | 125.8 | N |
| 1 | A040 | film | 2 | Valve early: lead typed as 104 ms, really 78 ms | 2 | 76.2 | 130.1 | N |
| 1 | A041 | film | 2 | Recovered | 4 | 78.5 | 94 | Y |
| 1 | A042 | wrap | 3 | Recovered | 3 | 79.6 | 105.1 | Y |
| 1 | A043 | wrap | 7 | Recovered | 4 | 77.4 | 122.3 | Y |
| 1 | A044 | wrap | 8 | Valve late: queue after a disk write | 3 | 282 | -91.6 | N |
| 1 | A045 | film | 5 | Recovered | 4 | 78.6 | 87.4 | Y |
| 1 | A046 | wrap | 2 | Recovered | 3 | 73.1 | 109.3 | Y |
| 1 | A047 | wrap | 3 | Valve early: lead typed as 104 ms, really 78 ms | 4 | 76 | 122.4 | N |
| 1 | A048 | wrap | 4 | Valve late: queue after a disk write | 3 | 240 | -49.3 | N |
| 1 | A049 | wrap | 4 | Valve early: lead typed as 104 ms, really 78 ms | 4 | 77.8 | 129.4 | N |
| 1 | A050 | wrap | 3 | Valve late: queue after a disk write | 4 | 124.9 | 43.5 | N |
| 1 | A051 | wrap | 7 | Recovered | 4 | 73.5 | 98.3 | Y |
| 1 | A052 | film | 1 | Valve early: lead typed as 104 ms, really 78 ms | 4 | 74 | 132.2 | N |
| 1 | A053 | wrap | 2 | Recovered | 4 | 81.1 | 101.7 | Y |
| 1 | A054 | wrap | 5 | Valve early: lead typed as 104 ms, really 78 ms | 3 | 79.4 | 132.4 | N |
| 1 | A055 | wrap | 4 | Recovered | 3 | 75.3 | 112.4 | Y |
| 1 | A056 | wrap | 1 | Recovered | 2 | 76.1 | 102.9 | Y |
| 1 | A057 | film | 2 | Detector never saw it | 0 |   |   | N |

… (663 more rows in the original file)

**Sheet: Bench looks**

| Bench looks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from detector\_bench.xlsx, second sheet (L. Freeman, Jul 30). Five looks per piece per detector. 1 = found. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Class | Colour | Size (in) | L-fp16 look 1 | L-fp16 look 2 | L-fp16 look 3 | L-fp16 look 4 | L-fp16 look 5 | L-int8 look 1 | L-int8 look 2 | L-int8 look 3 | L-int8 look 4 | L-int8 look 5 | M-fp16 look 1 | M-fp16 look 2 |
| V7-0001 | film | clear | 6 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0002 | wrap | yellow | 6 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| V7-0003 | film | clear | 6 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 0 |
| V7-0004 | wrap | yellow | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| V7-0005 | wrap | pink | 2 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| V7-0006 | wrap | yellow | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0007 | wrap | yellow | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| V7-0008 | wrap | yellow | 6 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0009 | wrap | yellow | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0010 | film | white | 6 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| V7-0011 | wrap | pink | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0012 | wrap | yellow | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0013 | wrap | pink | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 |
| V7-0014 | film | clear | 4 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| V7-0015 | film | white | 4 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| V7-0016 | wrap | yellow | 3 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| V7-0017 | wrap | pink | 4 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| V7-0018 | film | clear | 6 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| V7-0019 | wrap | yellow | 6 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0020 | film | white | 2 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| V7-0021 | wrap | yellow | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0022 | film | white | 3 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| V7-0023 | wrap | yellow | 6 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 |
| V7-0024 | film | clear | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| V7-0025 | wrap | yellow | 2 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0026 | film | white | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| V7-0027 | wrap | yellow | 6 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| V7-0028 | wrap | pink | 4 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
| V7-0029 | film | clear | 2 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| V7-0030 | wrap | pink | 2 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| V7-0031 | film | clear | 3 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| V7-0032 | film | clear | 4 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| V7-0033 | wrap | yellow | 3 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0034 | wrap | pink | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 |
| V7-0035 | wrap | pink | 8 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0036 | wrap | pink | 4 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 |
| V7-0037 | wrap | yellow | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| V7-0038 | wrap | pink | 4 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0039 | wrap | pink | 4 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 |
| V7-0040 | wrap | pink | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0041 | wrap | yellow | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| V7-0042 | film | clear | 6 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| V7-0043 | wrap | yellow | 8 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| V7-0044 | wrap | yellow | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| V7-0045 | wrap | yellow | 2 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| V7-0046 | film | white | 3 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| V7-0047 | film | clear | 6 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |
| V7-0048 | film | white | 3 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 0 |
| V7-0049 | wrap | yellow | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0050 | wrap | pink | 4 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| V7-0051 | film | white | 3 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| V7-0052 | wrap | yellow | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0053 | wrap | pink | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0054 | wrap | pink | 6 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0055 | film | white | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| V7-0056 | wrap | pink | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| V7-0057 | wrap | yellow | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

… (623 more rows and more columns in the original file)

## station.json

[Open the file](output/station.json) · JSON data, 1 KB

```
{
  "station_id": "ROP-2",
  "site": "Ropesville",
  "config_rev": "2026-08-20",
  "detector": "det-M-fp16-v2.3",
  "power_mode": "25W",
  "trigger_hz": 20,
  "archive_every": 200,
  "archive_dir": "/data/archive",
  "log_path": "/data/log/detect.log",
  "health_log": "/data/log/health.log",
  "clock_log": "/data/log/clock_sync.csv",
  "bar_distance_mm": 457,
  "apron_speed_mps": 1.351,
  "valve_lead_ms": 45,
  "pulse_ms": 80,
  "valve_port": "/dev/ttyVALVE0",
  "cameras": ["10.20.2.11", "10.20.2.12", "10.20.2.13", "10.20.2.14",
              "10.20.2.15", "10.20.2.16", "10.20.2.17", "10.20.2.18"]
}
```

## test\_eject\_dispatch.py

[Open the file](output/test_eject_dispatch.py) · Python code, 20 KB

```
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
```
