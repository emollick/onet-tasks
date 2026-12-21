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
