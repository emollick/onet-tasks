#!/usr/bin/env python3
"""
QuietDeck booth video - graphics program.

  python make_graphics.py preview     graphics over the stand-in picture   -> out/preview.mp4   (H.264)
  python make_graphics.py overlay     graphics by themselves               -> out/overlay.mov   (ProRes 4444, straight alpha)
  python make_graphics.py readings    what the screen shows, every frame   -> out/readings.csv
  python make_graphics.py track       find the sensor target in a new stand-in picture
  python make_graphics.py still 400   one frame, to check a change quickly -> out/still_0400.png

Options:  --out FILE   --from N --to N (part of the video, record frames, both included)
Needs Python 3.11 or later with numpy, scipy, pillow and opencv, and ffmpeg.
Words are in copy.txt. Everything that changes with a new test or a new cut is in project.json.
"""
import argparse
import configparser
import csv
import json
import math
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import butter, sosfiltfilt

HERE = Path(__file__).resolve().parent
W, H = 1920, 1080
FPS = 30000 / 1001
SPLIT_L_END, SPLIT_R_START = 957, 963          # the black divider in shot 7
LOGO = (1660, 48, 1860, 128)                    # x0, y0, x1, y1 kept empty from start to finish


def stop(msg):
    sys.exit("\nSTOPPED: " + msg + "\n")


def rgb(hexcode):
    return tuple(int(hexcode[i:i + 2], 16) for i in (0, 2, 4))


# ------------------------------------------------------------------ lab data

class Run:
    """One test run, processed the way the lab report describes."""

    def __init__(self, name, spec, proc):
        self.name, self.spec = name, spec
        path = HERE / spec["csv"]
        if not path.exists():
            stop(f"Run {name}: cannot find {spec['csv']}")
        lines = [ln for ln in path.read_text(encoding="utf-8-sig").splitlines() if ln.strip() and not ln.startswith("#")]
        head = [c.strip() for c in lines[0].split(",")]
        need = ["t_s", "SYNC_V", "A1_g", "A3_g", "SP1_in", "SP2_in"]
        missing = [c for c in need if c not in head]
        if missing:
            stop(f"Run {name}: {spec['csv']} has no column {', '.join(missing)}")
        raw = np.array([ln.split(",") for ln in lines[1:]], dtype=float)
        col = {c: raw[:, head.index(c)] for c in need}
        daq = col["t_s"]
        rate = 1 / np.median(np.diff(daq))
        self.rate = rate
        self.t = daq - spec["floor_start_s"]             # seconds from the start of floor motion
        zero = (daq >= proc["zero_from_s"]) & (daq <= proc["zero_to_s"])
        sos = butter(proc["order"], proc["lowpass_hz"], fs=rate, output="sos")

        def clean(x):
            return sosfiltfilt(sos, x - x[zero].mean())

        self.floor = clean(col["A1_g"])
        self.top = clean(col["A3_g"])
        # SP1 pays out when the table moves WEST, SP2 pays out when the rack moves EAST.
        # rack relative to table, plus to the east = SP2 - (-SP1) = SP2 + SP1
        self.travel = clean(col["SP1_in"]) + clean(col["SP2_in"])
        started = self.t >= 0
        self.peak = np.maximum.accumulate(np.where(started, np.abs(self.top), 0.0))
        lit = col["SYNC_V"] > 2.5
        self.led_times = daq[1:][lit[1:] & ~lit[:-1]] - spec["floor_start_s"]
        if len(self.led_times) < 1:
            stop(f"Run {name}: no LED flash found on the SYNC channel")

    def at(self, series, t):
        return float(np.interp(t, self.t, series))

    def peak_at(self, t):
        """Highest rack top value up to this moment, from every sample, not just the frames shown."""
        i = np.searchsorted(self.t, t + 1e-9, side="right") - 1
        return max(float(self.peak[max(i, 0)]), abs(self.at(self.top, t)) if t >= 0 else 0.0)


class Project:
    def __init__(self):
        self.cfg = json.loads((HERE / "project.json").read_text(encoding="utf-8"))
        c = self.cfg
        self.runs = {n: Run(n, s, c["processing"]) for n, s in c["runs"].items()}
        self.col = {k: rgb(v) for k, v in c["colors"].items()}
        self.shots = c["shots"]
        self.n = c["frames"]
        by = {}
        for r in self.runs.values():
            by.setdefault(r.spec["condition"], r)
        if set(by) != {"bolted", "quietdeck"}:
            stop("project.json needs one run with condition 'bolted' and one with 'quietdeck'")
        self.bolted, self.qd = by["bolted"], by["quietdeck"]
        self.frame_to_time()
        self.build_states()
        self.load_copy()
        top = max(np.abs(r.top).max() for r in self.runs.values())
        top = max(top, max(np.abs(r.floor).max() for r in self.runs.values()))
        self.chart_range = top * 1.07

    # ---- picture to test time
    def frame_to_time(self):
        self.clip = {}
        for name, c in self.cfg["clips"].items():
            run = self.runs[c["run"]]
            rate = c["rate_set"] * 1000 / 1001
            t1 = run.led_times[0]
            if c.get("led2_frame") is not None:
                if len(run.led_times) < 2:
                    stop(f"{name}: the log has a second LED flash but run {c['run']} does not")
                measured = (c["led2_frame"] - c["led1_frame"]) / (run.led_times[1] - t1)
                if abs(measured / rate - 1) > 0.0005:
                    stop(f"{name}: the two LED flashes give {measured:.2f} frames a second, not {rate:.2f}. "
                         "Check the LED frames and rate in project.json.")
            self.clip[name] = (run, rate, c["led1_frame"], t1)

        self.src = {"V1": {}, "V2": {}}
        self.tc = {}
        with open(HERE / self.cfg["timewarp"], newline="", encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                n = int(r["rec_frame"])
                self.tc[n] = r["rec_tc"]
                if r["clip"] in self.clip:
                    self.src[r["track"]][n] = (r["clip"], int(r["src_frame"]))
                elif r["clip"] not in ("", "BL"):
                    stop(f"The timewarp file uses clip {r['clip']}, which is not in project.json")

    def test_time(self, track, n):
        name, f = self.src[track][n]
        run, rate, f1, t1 = self.clip[name]
        return run, t1 + (f - f1) / rate

    def speed(self, track, n, first, last):
        """How many times slower than life: 1, 2, 4 or 8. 0 = picture held."""
        s = self.src[track]
        f = lambda k: s[min(max(k, first), last)][1]
        if (n < last and f(n + 1) == f(n)) or (n > first and f(n - 1) == f(n)):
            return 0
        a, b = max(n - 2, first), min(n + 2, last)
        while f(b) == f(b - 1) and b > n:
            b -= 1
        step = (f(b) - f(a)) / (b - a)
        real = self.clip[s[n][0]][1] / FPS                 # source frames per record frame at real speed
        return 2 ** max(0, round(math.log2(real / step)))

    # ---- the one list that both the picture and the readings file are made from
    def build_states(self):
        self.states = {}
        wash = self.cfg["wash"]
        for sh in self.shots:
            if sh["kind"] not in ("single", "split"):
                continue
            sides = [("", "V1")] if sh["kind"] == "single" else [("L", "V1"), ("R", "V2")]
            level = {s: 0.0 for s, _ in sides}
            for n in range(sh["first"], sh["last"] + 1):
                out = []
                for side, track in sides:
                    run, t = self.test_time(track, n)
                    top = run.at(run.top, t)
                    on = abs(top) > self.cfg["alarm_g"]
                    k = 1 / wash["fade_in_frames"] if on else -1 / wash["fade_out_frames"]
                    level[side] = min(1.0, max(0.0, level[side] + k))
                    out.append(dict(side=side, run=run, t=t, floor=abs(run.at(run.floor, t)), top=abs(top),
                                    peak=run.peak_at(t), alarm=on, wash=level[side],
                                    travel=None if run.spec["condition"] == "bolted" else run.at(run.travel, t)))
                self.states[n] = dict(shot=sh, sides=out, clock=out[0]["t"],
                                      speed=self.speed("V1", n, sh["first"], sh["last"]))

    def load_copy(self):
        cp = configparser.ConfigParser(delimiters=("=",), comment_prefixes=("#",), interpolation=None)
        cp.read_string((HERE / "copy.txt").read_text(encoding="utf-8-sig"))
        b, q = np.abs(self.bolted.top).max(), np.abs(self.qd.top).max()
        hold = [s["sides"][0]["peak"] for s in self.states.values() if s["speed"] == 0 and s["shot"].get("freeze")]
        self.numbers = dict(
            hold_peak=f"{hold[0]:.2f}" if hold else "", travel_peak=f"{np.abs(self.qd.travel).max():.1f}",
            # worked out from the two-decimal peaks, so anyone can check it from the numbers on screen
            reduction=f"{100 * (1 - round(q, 2) / round(b, 2)):.0f}", bolted_peak=f"{b:.2f}", quietdeck_peak=f"{q:.2f}",
            bolted_level=self.bolted.spec["level_pct"], quietdeck_level=self.qd.spec["level_pct"])
        self.copy = {s: dict(cp[s]) for s in cp.sections()}

    def words(self, section, key, **more):
        try:
            text = self.copy[section][key].format(**{**self.numbers, **more})
        except KeyError as e:
            stop(f"copy.txt: [{section}] {key} is missing or uses a number the program does not know ({e})")
        return [p.strip() for p in text.split("|")]

    def speed_words(self, k):
        if k == 0:
            return self.words("speed", "paused")[0]
        if k == 1:
            return self.words("speed", "real_time")[0]
        return self.words("speed", "slower", times=k)[0]

    # ---- checks against the lab's own table
    def check(self):
        print("Check against the lab report")
        bad = False
        for r in self.runs.values():
            s = r.spec
            i = int(np.abs(r.top).argmax())
            rows = [("floor peak g", np.abs(r.floor).max(), s["lab_table_g"], 2),
                    ("rack top peak g", abs(r.top[i]), s["lab_rack_top_g"], 2),
                    ("rack top peak time s", r.t[i], s["lab_rack_top_s"], 2)]
            if s.get("lab_travel_in") is not None:
                rows.append(("peak travel in", np.abs(r.travel).max(), s["lab_travel_in"], 1))
            for label, ours, lab, d in rows:
                ok = abs(round(ours, d) - lab) < 0.6 * 10 ** -d
                bad |= not ok
                print(f"  Run {r.name}  {label:<21} ours {ours:8.{d}f}   lab {lab:8.{d}f}   {'ok' if ok else 'DOES NOT MATCH'}")
        if bad:
            stop("our numbers do not match the lab's table. Do not use the video until that is explained.")
        rng, most = self.cfg["slider_range_in"], np.abs(self.qd.travel).max()
        if most > rng or rng % 2:
            stop(f"peak travel is {most:.1f} in. Set slider_range_in in project.json to an even number above that (now {rng}).")
        ts = [(s["sides"][0]["t"] - s["sides"][1]["t"]) for s in self.states.values() if len(s["sides"]) == 2]
        if ts and max(map(abs, ts)) > 0.010:
            stop(f"the two halves of the split screen are {max(map(abs, ts)):.3f} s apart, too far for one clock.")


# ------------------------------------------------------------------ readings file

def write_readings(p, out):
    n_rows = 0
    z = lambda v, d: f"{v + 0.0:.{d}f}".replace("-0.00", "0.00") if abs(v) < 0.005 else f"{v:.{d}f}"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow("rec_frame rec_tc shot side run test_clock_s floor_g rack_top_g peak_g travel_in speed_tag alarm_on".split())
        for n, st in sorted(p.states.items()):
            for s in st["sides"]:
                w.writerow([n, p.tc[n], st["shot"]["shot"], s["side"], s["run"].name, f"{st['clock']:.2f}",
                            f"{s['floor']:.2f}", f"{s['top']:.2f}", f"{s['peak']:.2f}",
                            "" if s["travel"] is None else z(s["travel"], 2), p.speed_words(st["speed"]), int(s["alarm"])])
                n_rows += 1
    print(f"Wrote {out}  ({n_rows} rows)")


# ------------------------------------------------------------------ sensor target

def ffmpeg_reader(p, first, last):
    """The stand-in picture as RGB frames, read as Rec.709."""
    path = HERE / p.cfg["proxy"]
    if not path.exists():
        stop(f"cannot find the stand-in picture {p.cfg['proxy']}")
    vf = f"select='between(n,{first},{last})',scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24"
    cmd = ["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:v:0", "-vf", vf, "-fps_mode", "passthrough", "-f", "rawvideo", "-"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    size = W * H * 3
    for _ in range(first, last + 1):
        buf = proc.stdout.read(size)
        if len(buf) < size:
            stop("the stand-in picture is shorter than project.json says")
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    proc.stdout.close()
    proc.wait()


def track(p):
    """Center of the yellow and black target, from its two yellow quarters."""
    rows, lost = [], []
    for sh in p.shots:
        if not sh.get("sensor"):
            continue
        for n, im in zip(range(sh["first"], sh["last"] + 1), ffmpeg_reader(p, sh["first"], sh["last"])):
            r = im[30:260].astype(int)
            m = (r[..., 0] > 200) & (r[..., 1] > 170) & (r[..., 2] < 110)
            ys, xs = np.nonzero(m)
            if len(xs) < 60:
                lost.append(n)
                continue
            rows.append((n, xs.mean(), ys.mean() + 30))
    if lost:
        stop(f"lost the target on {len(lost)} frames, first one {lost[0]}. Nothing was written.")
    out = HERE / p.cfg["target_track"]
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rec_frame", "x", "y"])
        w.writerows([(n, f"{x:.2f}", f"{y:.2f}") for n, x, y in rows])
    print(f"Wrote {out}  ({len(rows)} frames)")


def load_track(p):
    path = HERE / p.cfg["target_track"]
    if not path.exists():
        track(p)
    with open(path, newline="") as f:
        pts = {int(r["rec_frame"]): (float(r["x"]), float(r["y"])) for r in csv.DictReader(f)}
    for sh in p.shots:
        if sh.get("sensor") and any(n not in pts for n in range(sh["first"], sh["last"] + 1)):
            stop(f"the target track does not cover shot {sh['shot']}. Run:  python make_graphics.py track")
    return pts


# ------------------------------------------------------------------ drawing

FONT = {"semi": "fonts/Inter-SemiBold.otf", "bold": "fonts/Inter-Bold.otf"}


@lru_cache(None)
def font(weight, size):
    return ImageFont.truetype(str(HERE / FONT[weight]), size)


class Canvas:
    """Graphics for one frame, kept as premultiplied color plus alpha, 0 to 1."""

    def __init__(self):
        self.a = np.zeros((H, W, 4), np.float32)

    def clear(self):
        self.a[:] = 0

    def guard(self, x0, y0, x1, y1):
        if x0 < LOGO[2] and x1 > LOGO[0] and y0 < LOGO[3] and y1 > LOGO[1]:
            stop("something would be drawn in the logo box. Shorten the words or move the item.")

    def stamp(self, mask, x, y, color, opacity=1.0):
        """Lay a flat color through a 0..1 mask whose top left corner is at x, y."""
        h, w = mask.shape
        self.guard(x, y, x + w, y + h)
        x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
        if x1 <= x0 or y1 <= y0 or opacity <= 0:
            return
        m = mask[y0 - y:y1 - y, x0 - x:x1 - x, None] * opacity
        d = self.a[y0:y1, x0:x1]
        src = np.array([*(c / 255 for c in color), 1.0], np.float32)
        d *= 1 - m
        d += m * src

    def wash(self, x0, x1, color, opacity):
        """Full height tint. The only thing allowed to pass over the logo box, and the logo sits above it."""
        if opacity > 0:
            self.rect(x0, 0, x1, H, color, opacity, guard=False)

    def rect(self, x0, y0, x1, y1, color, opacity, guard=True):
        if guard:
            self.guard(x0, y0, x1, y1)
        d = self.a[y0:y1, x0:x1]
        d *= 1 - opacity
        d += np.array([*(c / 255 * opacity for c in color), opacity], np.float32)

    def over(self, pic):
        out = pic.astype(np.float32) * (1 - self.a[..., 3:]) + self.a[..., :3] * 255
        return np.clip(out + 0.5, 0, 255).astype(np.uint8)

    def straight(self):
        """Unpremultiplied 16 bit RGBA for the graphics-only file."""
        al = self.a[..., 3:]
        col = np.divide(self.a[..., :3], al, out=np.zeros_like(self.a[..., :3]), where=al > 1e-4)
        return (np.clip(np.concatenate([col, al], 2), 0, 1) * 65535 + 0.5).astype("<u2")


@lru_cache(4000)
def text_mask(text, weight, size):
    """(mask, left offset, baseline row)"""
    f = font(weight, size)
    asc, desc = f.getmetrics()
    w = int(f.getlength(text)) + 12
    im = Image.new("L", (w, asc + desc + 4), 0)
    ImageDraw.Draw(im).text((4, asc), text, font=f, fill=255, anchor="ls")
    return np.asarray(im, np.float32) / 255, 4, asc


def text_w(text, weight, size):
    return font(weight, size).getlength(text)


def digit_w(weight, size):
    return max(font(weight, size).getlength(d) for d in "0123456789")


class Artist:
    def __init__(self, p):
        self.p, self.c = p, p.col
        self.min = p.cfg["min_type_px"]
        self.cv = Canvas()
        self.track = load_track(p)
        self.fitted = {}

    # ---- type
    def size_ok(self, size):
        if size < self.min:
            stop(f"type at {size} px is smaller than the {self.min} px limit")

    def text(self, s, x, base, size, weight="bold", color=None, align="l", op=1.0):
        self.size_ok(size)
        w = text_w(s, weight, size)
        x = x - (w if align == "r" else w / 2 if align == "c" else 0)
        m, left, b = text_mask(s, weight, size)
        self.cv.stamp(m, int(round(x)) - left, int(round(base)) - b, color or self.c["type"], op)
        return w

    def number(self, s, x, base, size, weight="bold", color=None, align="l", op=1.0):
        """Digits on equal spacing so live numbers do not jitter sideways."""
        dw = digit_w(weight, size)
        adv = [dw if ch.isdigit() else text_w(ch, weight, size) for ch in s]
        x = x - (sum(adv) if align == "r" else sum(adv) / 2 if align == "c" else 0)
        for ch, a in zip(s, adv):
            self.text(ch, x + (a - text_w(ch, weight, size)) / 2, base, size, weight, color, "l", op)
            x += a
        return sum(adv)

    def fit(self, s, size, width, weight="bold"):
        """Largest size up to 'size' at which s fits the width. Stops if that is too small to read."""
        key = (s, size, width, weight)
        if key not in self.fitted:
            k = size
            while k > self.min and text_w(s, weight, k) > width:
                k -= 1
            if text_w(s, weight, k) > width:
                stop(f'"{s}" is too long to fit at a size people can read from the aisle. Shorten it in copy.txt.')
            self.fitted[key] = k
        return self.fitted[key]

    def value(self, v, right, base, size, color):
        u = int(size * 0.55) if size * 0.55 >= self.min else self.min
        w = self.text("g", right, base, u, "semi", color, "r")
        self.number(f"{v:.2f}", right - w - size * 0.14, base, size, "bold", color, "r")

    # ---- G2 readout panel
    def panel(self, s, x0, x1, y0, pad, wide):
        c, cv = self.c, self.cv
        navy, op = c["navy"], self.p.cfg["panel_opacity"]
        bolted = s["run"].spec["condition"] == "bolted"
        hot, al = c["bolted" if bolted else "quietdeck"], s["alarm"]
        L, R = x0 + pad, x1 - pad
        if wide:
            # quake level, then the numbers, then the chart
            y_num, y_chart, y_end = y0 + 72, y0 + 72 + 388, 850
            cv.rect(x0, y0, x1, y_num, navy, op)
            t = self.p.words("panel", "level", level=s["run"].spec["level_pct"])[0]
            self.text(t, L, y0 + 56, self.fit(t, 54, R - L, "semi"), "semi")
        else:
            y_num, y_chart, y_end = y0, y0 + 432, 850
        cv.rect(x0, y_num, x1, y_chart, c["alarm"] if al else navy, 0.94 if al else op)
        cv.rect(x0, y_chart, x1, y_end, c["alarm_chart"] if al else navy, 0.94 if al else op)

        white = c["type"]
        names = [self.p.words("panel", k)[0] for k in ("floor", "rack_top", "peak")]
        key = lambda a, b, col: cv.rect(x0, a, x0 + 14, b, white if al else col, 1.0)
        if wide:
            # FLOOR and PEAK on one line each, RACK TOP on two, twice the size
            rows = [(y_num + 72, names[0], s["floor"], 84), (y_num + 366, names[2], s["peak"], 84)]
            for base, name, v, size in rows:
                self.text(name, L, base, self.fit(name, 50, 190, "semi"), "semi")
                self.value(v, R, base, size, white)
            self.text(names[1], L, y_num + 152, self.fit(names[1], 50, R - L, "semi"), "semi")
            self.value(s["top"], R, y_num + 266, 136, white)
            key(y_num + 8, y_num + 84, c["floor"])
            key(y_num + 112, y_num + 272, hot)
            cv.rect(L, y_num + 290, R, y_num + 292, white, 0.35)
        else:
            for i, (name, v, col) in enumerate(zip(names, (s["floor"], s["top"], s["peak"]), (c["floor"], hot, None))):
                b = y_num + 144 * i
                self.text(name, L, b + 50, self.fit(name, 50, R - L + 6, "semi"), "semi")
                self.value(v, R, b + 128, 88, white)
                if col:
                    key(b + 10, b + 132, col)
            cv.rect(L, y_num + 290, R, y_num + 292, white, 0.35)
        self.chart(s, L, R, y_chart + 6, y_end - 56, hot, al, wide)
        t = self.p.words("panel", "window" if wide else "window_split")[0]
        self.text(t, R, y_end - 14, self.fit(t, 50, R - L + 8, "semi"), "semi", align="r")

    # ---- the moving chart inside it
    def chart(self, s, L, R, y0, y1, hot, alarm, wide):
        run, t, p = s["run"], s["t"], self.p
        rng, secs = p.chart_range, p.cfg["chart_seconds"]
        white = self.c["type"]
        x0 = L + int(text_w("+1", "semi", 50)) + 14
        w, h, K = R - x0, y1 - y0, 2                            # drawn at twice size, then reduced
        mid = y0 + h / 2
        yy = lambda g: (h / 2 - g * (h / 2) / rng)
        lim = p.cfg["alarm_g"]
        lab = f"{lim:g}"
        for g, txt in ((lim, "+" + lab), (0, "0"), (-lim, "−" + lab)):
            self.text(txt, x0 - 14, y0 + yy(g) + 18, 50, "semi", align="r")
        yz = int(round(mid))
        self.cv.rect(x0, yz - 1, R, yz + 1, white, 0.55)
        for g in (lim, -lim):
            y = int(round(y0 + yy(g)))
            for x in range(x0, R, 24):
                self.cv.rect(x, y - 1, min(x + 14, R), y + 2, white if alarm else self.c["alarm"], 1.0)

        dot = 9 if wide else 7
        span = w - dot - 2
        i0, i1 = np.searchsorted(run.t, [t - secs, t])
        ts = np.r_[t - secs, run.t[i0:i1], t]
        for series, col, th in ((run.floor, self.c["floor"], 4 if wide else 3), (run.top, hot, 7 if wide else 5)):
            v = np.interp(ts, run.t, series)
            pts = np.c_[(ts - (t - secs)) / secs * span, yy(v)] * K
            m = np.zeros((h * K, w * K), np.uint8)
            cv2.polylines(m, [np.round(pts * 16).astype(np.int32)], False, 255, th * K, cv2.LINE_AA, 4)
            cv2.circle(m, tuple(int(q * 16) for q in pts[-1]), dot * K * 16, 255, -1, cv2.LINE_AA, 4)
            m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
            self.cv.stamp(m, x0, y0, col)

    # ---- G4 clock and speed tag
    def clock(self, st):
        x0, x1, y0 = 1604, 1890, 150
        navy, op = self.c["navy"], self.p.cfg["panel_opacity"]
        cx = (x0 + x1) // 2
        self.cv.rect(x0, y0, x1, y0 + 96, navy, op)
        t = f"{st['clock']:.2f}"
        size = 72
        w = digit_w("bold", size) * sum(ch.isdigit() for ch in t) + text_w(".", "bold", size)
        u = text_w("s", "semi", 52)
        self.number(t, cx - (w + u + 10) / 2, y0 + 74, size)
        self.text("s", cx + (w + u + 10) / 2, y0 + 74, 52, "semi", align="r")
        # the tag: one word to a line, as big as the card allows
        lines = self.p.speed_words(st["speed"]).split(" ", 1)
        y1, y2 = y0 + 102, y0 + 258
        self.cv.rect(x0, y1, x1, y2, self.c["type"], 0.95)
        sizes = [self.fit(ln, 76, x1 - x0 - 36) for ln in lines]
        caps = [k * 0.727 for k in sizes]
        y = (y1 + y2 - sum(caps) - 18 * (len(lines) - 1)) / 2
        for ln, k, cap in zip(lines, sizes, caps):
            y += cap
            self.text(ln, cx, y, k, color=self.c["navy"], align="c")
            y += 18

    # ---- G3 travel slider
    def slider(self, st):
        sh, s, p = st["shot"], st["sides"][0], self.p
        cx, k, rng = sh["slider_zero_x"], p.cfg["slider_px_per_in"], p.cfg["slider_range_in"]
        sign = 1 if sh["east"] == "right" else -1
        y0 = 858 if sh["layout"] == "C" else 938
        reach = int(round(rng * k))
        name = p.words("panel", "travel")[0]
        nw = int(text_w(name, "semi", 50))
        x0, x1 = cx - reach - 62 - nw, cx + reach + 112
        self.cv.rect(x0, y0, x1, y0 + 124, self.c["navy"], p.cfg["panel_opacity"])
        self.text(name, x0 + 26, y0 + 58, 50, "semi")
        ty = y0 + 40
        white = self.c["type"]
        self.cv.rect(cx - reach, ty - 4, cx + reach, ty + 4, self.c["floor"], 1.0)
        for i in range(-rng, rng + 1, 2):
            x, big = cx + int(round(i * k)), i in (-rng, 0, rng)
            self.cv.rect(x - 2, ty - (24 if big else 14), x + 2, ty + (24 if big else 14), white, 1.0)
        for x, txt in ((cx - reach, str(rng)), (cx, "0")):
            self.text(txt, x, y0 + 112, 50, "semi", align="c")
        self.text(f"{rng} in", cx + reach - text_w(str(rng), "semi", 50) / 2, y0 + 112, 50, "semi")
        x = cx + sign * float(np.clip(s["travel"], -rng, rng)) * k
        m = np.zeros((60, 60), np.uint8)
        fx = x - math.floor(x)
        for grow, color in ((0, self.c["type"]), (5, self.c["quietdeck"])):
            m[:] = 0
            a = (int((30 + fx - 15 + grow) * 16), int((2 + grow) * 16))
            b = (int((30 + fx + 15 - grow) * 16), int((58 - grow) * 16))
            cv2.rectangle(m, a, b, 255, -1, cv2.LINE_AA, 4)
            self.cv.stamp(m.astype(np.float32) / 255, math.floor(x) - 30, ty - 30, color)

    # ---- G6 sensor tag
    def sensor(self, st, n):
        tx, ty = self.track[n]
        bolted = st["sides"][0]["run"].spec["condition"] == "bolted"
        hot = self.c["bolted" if bolted else "quietdeck"]
        lx = 1372 if st["shot"]["layout"] == "A" else 830
        y0 = int(34 if st["shot"]["layout"] == "A" else 56)
        name = self.p.words("panel", "sensor")[0]
        w = int(text_w(name, "semi", 50))
        x1 = lx + w + 36
        self.cv.rect(lx, y0, x1, y0 + 62, self.c["navy"], 0.9)
        self.text(name, lx + 18, y0 + 49, 50, "semi")
        yl = y0 + 31
        end = (tx + 13.5, ty - 13.5)                            # on the edge of the target
        bend = (end[0] + (end[1] - yl), yl)
        ox, oy = int(min(tx, end[0])) - 20, yl - 12
        m = np.zeros((int(ty) - oy + 20, lx - ox), np.uint8)
        pts = np.round((np.array([end, bend, (lx, yl)]) - (ox, oy)) * 16).astype(np.int32)
        for th, rad, col in ((8, 10, self.c["navy"]), (4, 7, self.c["type"])):
            m[:] = 0
            cv2.polylines(m, [pts], False, 255, th, cv2.LINE_AA, 4)
            cv2.circle(m, tuple(int(v) for v in pts[0]), rad * 16, 255, -1, cv2.LINE_AA, 4)
            self.cv.stamp(m.astype(np.float32) / 255, ox, oy, col)
        m[:] = 0
        cv2.circle(m, tuple(int(v) for v in pts[0]), 4 * 16, 255, -1, cv2.LINE_AA, 4)
        self.cv.stamp(m.astype(np.float32) / 255, ox, oy, hot)

    # ---- supers
    def super_(self, sh, n):
        s = self.p.words("supers", f"shot{sh['shot']}")[0]
        if not s:
            return
        where = sh.get("layout", "split")
        x, width = {"A": (36, 720), "B": (910, 974), "C": (36, 1848), "split": (None, 1848)}[where]
        k = self.fit(s, 64, width - 48)
        w = int(text_w(s, "bold", k)) + 48
        if where == "A" and sh.get("slider"):
            room = sh["slider_zero_x"] - self.p.cfg["slider_range_in"] * self.p.cfg["slider_px_per_in"] - 62 - text_w(self.p.words("panel", "travel")[0], "semi", 50) - 20
            if x + w > room:
                k = self.fit(s, 64, int(room) - x - 48)
                w = int(text_w(s, "bold", k)) + 48
        if x is None:
            x = (W - w) // 2
        a = ease((n - sh["first"]) / 10)
        self.cv.rect(x, 984, x + w, 1066, self.c["navy"], 0.86 * a)
        self.text(s, x + 24, 1025 + k * 0.727 / 2 + (1 - a) * 18, k, op=a)

    # ---- G7 freeze callout
    def freeze(self, sh, n):
        first = min(k for k in range(sh["first"], sh["last"] + 1) if self.p.states[k]["speed"] == 0)
        a = ease((n - first) / 6)
        x0, x1, cx = 508, 1008, 758
        top, num, bot = (self.p.words("freeze", k) for k in ("top", "number", "bottom"))
        size = self.fit(num[0], 150, x1 - x0 - 40)
        h = 30 + 62 * len(top) + int(size * 0.92) + 62 * len(bot) + 34
        y0 = 110
        self.cv.rect(x0, y0, x1, y0 + h, self.c["navy"], 0.9 * a)
        self.cv.rect(x1 - 10, y0, x1, y0 + h, self.c["bolted"], a)
        y = y0 + 14
        for ln in top:
            y += 62
            self.text(ln, cx - 5, y - 8, self.fit(ln, 54, x1 - x0 - 44), align="c", op=a)
        y += int(size * 0.92)
        self.text(num[0], cx - 5, y - 8, size, align="c", op=a)
        y += 24
        for ln in bot:
            y += 62
            self.text(ln, cx - 5, y - 8, self.fit(ln, 54, x1 - x0 - 44), align="c", op=a)

    # ---- G1, G9
    def title(self, sh, n):
        k, last = n - sh["first"], sh["last"] - n
        out = ease(last / 10)
        head, sub = self.p.words("title", "headline"), self.p.words("title", "subline")
        a = ease((k - 8) / 14) * out
        size = min(self.fit(ln, 138, 890) for ln in head)
        step = int(size * 1.08)
        y0 = 300
        y1 = y0 + 60 + step * len(head) + 84 * len(sub) + 34
        self.cv.rect(0, y0, 996, y1, self.c["navy"], 0.82 * a)
        y = y0 + 36
        for i, ln in enumerate(head):
            b = ease((k - 12 - 9 * i) / 14)
            y += step
            self.text(ln, 72 - (1 - b) * 40, y - 14, size, op=b * out)
        b = ease((k - 36) / 14)
        self.cv.rect(76, y + 26, 76 + int(180 * b), y + 32, self.c["quietdeck"], out)
        for ln in sub:
            y += 84
            self.text(ln, 72, y + 18, self.fit(ln, 60, 890, "semi"), "semi", op=b * out)

    def end(self, sh, n):
        k, p = n - sh["first"], self.p
        st = lambda d: ease((k - d) / 14)
        x, full = 72, 1776
        num = p.words("end", "number")[0]
        self.text(num, x - 12, 382, self.fit(num, 420, 1500), color=self.c["quietdeck"], op=st(4))
        y = 496
        for ln in p.words("end", "headline"):
            self.text(ln, x, y, self.fit(ln, 88, full), op=st(14))
            y += 90
        for ln in p.words("end", "basis"):
            self.text(ln, x, y - 6, self.fit(ln, 58, full, "semi"), "semi", self.c["floor"], op=st(26))
            y += 68
        self.cv.rect(x + 4, 690, x + 4 + int(180 * st(34)), 696, self.c["quietdeck"], 1.0)
        for ln in p.words("end", "line"):
            self.text(ln, x, 806, self.fit(ln, 84, full), op=st(38))
        for ln in p.words("end", "contact"):
            self.text(ln, x, 968, self.fit(ln, 84, full), op=st(50))

    # ---- one frame
    def draw(self, n):
        cv, p = self.cv, self.p
        cv.clear()
        sh = next(s for s in p.shots if s["first"] <= n <= s["last"])
        if sh["kind"] == "title":
            self.title(sh, n)
        elif sh["kind"] == "end":
            self.end(sh, n)
        else:
            st = p.states[n]
            wash = p.cfg["wash"]
            if sh["kind"] == "single":
                s = st["sides"][0]
                cv.wash(0, W, self.c["alarm"], wash["strength"] * s["wash"])
                self.panel(s, 0, 488, 36, 36, True)
                self.clock(st)
                if sh.get("sensor"):
                    self.sensor(st, n)
                if sh.get("slider"):
                    self.slider(st)
                if sh.get("freeze") and st["speed"] == 0:
                    self.freeze(sh, n)
            else:
                areas = ((0, SPLIT_L_END), (SPLIT_R_START, W))
                if wash["split_both_halves"]:
                    lv = max(s["wash"] for s in st["sides"])
                    cv.wash(0, W, self.c["alarm"], wash["strength"] * lv)
                for s, (a, b), key in zip(st["sides"], areas, ("left", "right")):
                    if not wash["split_both_halves"]:
                        cv.wash(a, b, self.c["alarm"], wash["strength"] * s["wash"])
                    self.panel(s, a, a + 312, 100, 26, False)
                    t = p.words("split", key)[0]
                    k = self.fit(t, 60, 1640 - SPLIT_R_START - 44)
                    self.cv.rect(a, 34, a + int(text_w(t, "bold", k)) + 50, 94, self.c["navy"], 0.9)
                    hot = self.c["bolted" if s["run"].spec["condition"] == "bolted" else "quietdeck"]
                    self.cv.rect(a, 34, a + 14, 94, hot, 1.0)
                    self.text(t, a + 26, 64 + k * 0.727 / 2, k)
                self.clock(st)
            self.super_(sh, n)
        return cv


def ease(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


# ------------------------------------------------------------------ output

TAGS = ["-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv"]


def render(p, mode, out, first, last):
    art = Artist(p)
    out.parent.mkdir(parents=True, exist_ok=True)
    whole = first == 0 and last == p.n - 1
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-s", f"{W}x{H}", "-r", "30000/1001"]
    conv = "scale=out_color_matrix=bt709:in_range=pc:out_range=tv"
    if mode == "preview":
        cmd += ["-pix_fmt", "rgb24", "-i", "-", "-vf", conv + ",format=yuv420p", "-c:v", "libx264", "-profile:v", "high",
                "-crf", "15", "-preset", "medium", "-movflags", "+faststart"]
    else:
        cmd += ["-pix_fmt", "rgba64le", "-i", "-", "-vf", conv + ",format=yuva444p10le", "-c:v", "prores_ks",
                "-profile:v", "4444", "-alpha_bits", "16", "-vendor", "apl0"]
    cmd += TAGS + ["-video_track_timescale", "30000"] + (["-timecode", p.cfg["start_timecode"]] if whole else []) + [str(out)]
    pics = ffmpeg_reader(p, first, last) if mode == "preview" else iter(lambda: None, 0)
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n, pic in zip(range(first, last + 1), pics):
        cv = art.draw(n)
        data = cv.over(pic) if mode == "preview" else cv.straight()
        enc.stdin.write(data.tobytes())
        if (n - first) % 100 == 0:
            print(f"  frame {n} of {last}", flush=True)
    enc.stdin.close()
    if enc.wait():
        stop("ffmpeg could not write the file")
    print(f"Wrote {out}  ({last - first + 1} frames)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", choices=["preview", "overlay", "readings", "track", "still"])
    ap.add_argument("frame", nargs="?", type=int)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--from", dest="first", type=int, default=0)
    ap.add_argument("--to", dest="last", type=int)
    a = ap.parse_args()
    p = Project()
    p.check()
    print("Numbers used in the words:", ", ".join(f"{k} {v}" for k, v in p.numbers.items()))
    last = p.n - 1 if a.last is None else a.last
    (HERE / "out").mkdir(exist_ok=True)
    if a.job == "readings":
        write_readings(p, a.out or HERE / "out/readings.csv")
    elif a.job == "track":
        track(p)
    elif a.job == "still":
        if a.frame is None:
            stop("say which frame, for example:  python make_graphics.py still 400")
        out = a.out or HERE / f"out/still_{a.frame:04d}.png"
        pic = next(ffmpeg_reader(p, a.frame, a.frame))
        Image.fromarray(Artist(p).draw(a.frame).over(pic)).save(out)
        print(f"Wrote {out}")
    else:
        name = "out/preview.mp4" if a.job == "preview" else "out/overlay.mov"
        render(p, a.job, a.out or HERE / name, a.first, last)


if __name__ == "__main__":
    main()
