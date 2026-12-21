#!/usr/bin/env python3
"""
eject_dispatch.py  -  plastic ejection dispatcher, one process per gin stand
Yellowhouse Fiber Cooperative, Fiber Systems Research
R. Lane   rev 1.7   2026-01-12

Eight cameras look across the feeder apron. The trigger generator fires all
eight together. Each frame comes up the GigE link, gets debayered and resized
in the RX threads, and is queued as a set of eight for the detector. Each
detection on lane n fires valve n on the nozzle bar downstream.

y_mm is measured along the apron from the centre of the camera view, positive
toward the nozzle bar. mm divided by m/s is ms, so no conversions below.

rev 1.4  10/30/25  archive every Nth set to disk for Linh's retraining pool
rev 1.5  11/18/25  det-L replaces det-M
rev 1.6  12/09/25  queue 64 -> 256, was dropping sets
rev 1.7  01/12/26  PIPELINE_MS 70 -> 104 (mean of first week's log)
"""
import json
import logging
import os
import queue
import sys
import threading
import time

log = logging.getLogger("eject")


def load_config(path):
    with open(path) as f:
        return json.load(f)


def now_ms():
    return time.time() * 1000.0


class FrameSet:
    """Eight frames from one trigger, ready for the detector."""
    __slots__ = ("trigger_no", "images", "cam_ts_ns", "host_rx_ms")

    def __init__(self, trigger_no):
        self.trigger_no = trigger_no
        self.images = [None] * 8
        self.cam_ts_ns = [None] * 8    # camera's own counter, start of exposure
        self.host_rx_ms = [None] * 8   # last packet of that frame seen by host

    def complete(self):
        return all(im is not None for im in self.images)


class Dispatcher:
    def __init__(self, cfg, cameras, detector, valves, archive_dir):
        self.cfg = cfg
        self.cameras = cameras
        self.detector = detector
        self.valves = valves
        self.archive_dir = archive_dir

        self.bar_mm = cfg["bar_distance_mm"]
        self.speed = cfg["apron_speed_mps"]
        self.pipeline_ms = cfg["pipeline_ms"]
        self.valve_lead_ms = cfg["valve_lead_ms"]
        self.pulse_ms = cfg["pulse_ms"]
        self.archive_every = cfg["archive_every"]

        self.q = queue.Queue(maxsize=cfg["queue_max"])
        self.pending = {}
        self.fired = set()
        self.dropped = 0
        self.count = 0
        self.stop = threading.Event()
        self.lock = threading.Lock()

    # ------------------------------------------------------------------ RX
    def on_frame(self, cam, trigger_no, raw, cam_ts_ns):
        """Called from each camera's RX thread (cam is 0-7)."""
        t_rx = now_ms()
        img = self.detector.preprocess(raw)
        with self.lock:
            fs = self.pending.get(trigger_no)
            if fs is None:
                fs = self.pending[trigger_no] = FrameSet(trigger_no)
            fs.images[cam] = img
            fs.cam_ts_ns[cam] = cam_ts_ns
            fs.host_rx_ms[cam] = t_rx
            ready = fs.complete()
            if ready:
                del self.pending[trigger_no]
                for old in [k for k in self.pending if k < trigger_no - 20]:
                    del self.pending[old]
        if ready:
            try:
                self.q.put_nowait(fs)
            except queue.Full:
                self.dropped += 1

    # ---------------------------------------------------------------- main
    def run(self):
        while not self.stop.is_set():
            try:
                fs = self.q.get(timeout=0.5)
            except queue.Empty:
                continue
            t_start = now_ms()
            dets = self.detector.infer(fs.images)      # blocks until done
            t_done = now_ms()
            for d in dets:
                self.handle(d, fs, t_start, t_done)
            self.count += 1
            if self.count % self.archive_every == 0:
                self.archive(fs)

    def handle(self, d, fs, t_start, t_done):
        t_handled = now_ms()
        if d.track_id in self.fired:
            self.write_log(fs, d, t_start, t_done, t_handled, "DUP", None)
            return
        self.fired.add(d.track_id)

        travel_ms = (self.bar_mm - d.y_mm) / self.speed
        delay_ms = (travel_ms - self.pipeline_ms
                    - self.valve_lead_ms - self.pulse_ms / 2.0)
        if delay_ms < 0:
            delay_ms = 0.0
        self.fire(d.cam, delay_ms)
        self.write_log(fs, d, t_start, t_done, t_handled, "FIRE",
                       t_handled + delay_ms)

    def fire(self, lane, delay_ms):
        """Open valve after delay_ms, shut it pulse_ms later."""
        on = threading.Timer(delay_ms / 1000.0, self.valves.open, (lane,))
        off = threading.Timer((delay_ms + self.pulse_ms) / 1000.0,
                              self.valves.close, (lane,))
        on.daemon = off.daemon = True
        on.start()
        off.start()

    # ------------------------------------------------------------- archive
    def archive(self, fs):
        """Full set to disk. fsync so a breaker trip doesn't cost us the file."""
        name = os.path.join(self.archive_dir, "set_%09d.raw" % fs.trigger_no)
        with open(name, "wb") as f:
            for im in fs.images:
                f.write(memoryview(im))
            f.flush()
            os.fsync(f.fileno())

    # ----------------------------------------------------------------- log
    def write_log(self, fs, d, t_start, t_done, t_handled, action, t_valve):
        c = d.cam
        log.info("%d,%d,%d,%.1f,%.1f,%.1f,%.1f,%s,%.2f,%.0f,%d,%s,%s",
                 fs.trigger_no, c + 1, fs.cam_ts_ns[c], fs.host_rx_ms[c],
                 t_start, t_done, t_handled, d.cls, d.conf, d.y_mm,
                 d.track_id, action,
                 "" if t_valve is None else "%.1f" % t_valve)


class ClockLogger(threading.Thread):
    """Every 30 s ask each camera to latch its counter, and write it down.

    camera.latch() returns (host_ms_at_reply, cam_ts_ns, rtt_ms).
    Only logged at present (clock_sync.csv); nothing reads it back.
    """
    def __init__(self, cameras, path, period_s=30.0):
        super().__init__(daemon=True)
        self.cameras, self.path, self.period_s = cameras, path, period_s

    def run(self):
        with open(self.path, "a") as f:
            while True:
                for i, cam in enumerate(self.cameras):
                    try:
                        host_ms, ts, rtt = cam.latch()
                        f.write("%d,%.2f,%d,%.2f\n" % (i + 1, host_ms, ts, rtt))
                    except TimeoutError:
                        log.warning("cam %d latch timeout", i + 1)
                f.flush()
                time.sleep(self.period_s)


def main():
    # hardware layer only exists on the stand boxes
    import gigecam
    import detector
    import valveio

    cfg = load_config(sys.argv[1] if len(sys.argv) > 1 else "station.json")
    logging.basicConfig(filename=cfg["log_path"], level=logging.INFO,
                        format="%(message)s")
    cams = gigecam.open_all(cfg["cameras"], trigger_hz=cfg["trigger_hz"])
    det = detector.load(cfg["detector"], power_mode=cfg["power_mode"])
    disp = Dispatcher(cfg, cams, det, valveio.Bank(cfg["valve_port"]),
                      cfg["archive_dir"])
    for i, cam in enumerate(cams):
        cam.on_frame(lambda trig, raw, ts, i=i: disp.on_frame(i, trig, raw, ts))
    ClockLogger(cams, cfg["clock_log"]).start()
    disp.run()


if __name__ == "__main__":
    main()
