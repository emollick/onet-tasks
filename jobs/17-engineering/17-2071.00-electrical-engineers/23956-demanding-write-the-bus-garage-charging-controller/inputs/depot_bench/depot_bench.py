#!/usr/bin/env python3
"""
depot_bench.py   Voltara site bench, depot edition            build 2.3.1

Runs a site controller against a simulated depot: revenue-class main meter,
VC-180 cabinets (two dispensers each), buses, building load. One run is one
night. Python 3.9 or later, standard library only.

  python3 depot_bench.py --controller path/controller.py \
          --config path/site_config.json \
          --scenario scenarios/night_apr28.json --out runs/apr28

Interface is described in README.txt. Please report problems to
integration support with the build number above.
"""
import argparse, csv, datetime as dt, importlib.util, json, math, os, sys

STEP = 5                      # seconds
CABINET_DC = 180.0            # kW, shared by the two dispensers
MIN_LIMIT = 15.0              # kW, below this the dispenser will not deliver
SLEEP_AFTER = 900             # s suspended before the vehicle goes to sleep
HANDSHAKE = 45                # s from first limit to current flowing
ROOT3 = math.sqrt(3.0)


def hms(text):
    p = [int(x) for x in str(text).split(":")]
    return p[0] * 3600 + p[1] * 60 + (p[2] if len(p) > 2 else 0)


def ac_input(dc):
    """(kW, kVA) drawn from the 480 V side by one dispenser."""
    if dc <= 0.01:
        return 0.15, 0.16
    kw = 1.042 * dc + 1.5
    pf = 0.985 if dc >= 60 else (0.96 if dc >= 30 else 0.92)
    return kw, kw / pf


class Vehicle:
    def __init__(self, d):
        self.bus = d["bus"]
        self.disp = d["dispenser"]
        self.arrive = hms(d["plugged_in"])
        self.leave = hms(d["leaves"])
        self.kwh = float(d["usable_kwh"])
        self.soc = float(d["soc_in"])
        self.soc_in = self.soc
        self.curve = d["curve"]
        self.gone = False

    def max_kw(self):
        c = self.curve
        if self.soc >= 100.0:
            return 0.0
        for (s1, k1), (s2, k2) in zip(c, c[1:]):
            if self.soc <= s2:
                return k1 + (k2 - k1) * (self.soc - s1) / (s2 - s1)
        return 0.0


class Dispenser:
    def __init__(self, name, fallback, watchdog):
        self.name = name
        n = int(name[1:])
        self.cabinet = (n + 1) // 2
        self.panel = 1 if n <= 8 else 2
        self.fallback = fallback
        self.watchdog = watchdog
        self.veh = None
        self.state = "VACANT"
        self.limit = 0.0
        self.kw = 0.0
        self.last_cmd = 0
        self.start_at = None
        self.suspended_at = None
        self.fault = None
        self.trip_again = None
        self.persist = False
        self.record = None
        self.resets = 0

    def plug(self, veh, t):
        self.veh = veh
        self.state = "PLUGGED"
        self.start_at = None
        self.suspended_at = None

    def unplug(self):
        self.veh = None
        self.state = "VACANT" if self.fault is None else "FAULTED"
        self.kw = 0.0
        self.limit = 0.0
        self.start_at = None

    def command(self, kw, t):
        kw = max(0.0, min(180.0, float(kw)))
        self.limit = kw if kw >= MIN_LIMIT else 0.0
        self.last_cmd = t

    def reset(self, t):
        self.resets += 1
        if self.fault is None:
            return
        code = self.fault
        self.fault = None
        self.state = "PLUGGED" if self.veh else "VACANT"
        self.start_at = None
        if self.persist:
            self.trip_again = (t + 20, code)

    def trip(self, code, persist):
        self.fault = code
        self.persist = persist
        self.state = "FAULTED"
        self.kw = 0.0
        self.trip_again = None

    def wants(self, t):
        """DC kW this dispenser would deliver with the cabinet to itself."""
        if t - self.last_cmd > self.watchdog:
            self.limit = self.fallback if self.fallback >= MIN_LIMIT else 0.0
        if self.trip_again and t >= self.trip_again[0]:
            self.trip(self.trip_again[1], True)
        if self.veh is None or self.state in ("FAULTED", "ASLEEP", "VACANT"):
            return 0.0
        if self.limit <= 0.0:
            if self.state in ("CHARGING",):
                self.state = "SUSPENDED"
                self.suspended_at = t
            elif self.state == "SUSPENDED" and t - self.suspended_at > SLEEP_AFTER:
                self.state = "ASLEEP"
            elif self.state == "PLUGGED":
                self.start_at = None
            return 0.0
        if self.state == "PLUGGED":
            if self.start_at is None:
                self.start_at = t
            if t - self.start_at < HANDSHAKE:
                return 0.0
            self.state = "CHARGING"
            self.order = t
        elif self.state == "SUSPENDED":
            self.state = "CHARGING"
        return min(self.limit, self.veh.max_kw())


class Building:
    def __init__(self, scen):
        self.t = [hms(r[0]) for r in scen["building_amps"]]
        self.v = [r[1:4] for r in scen["building_amps"]]
        self.pf = scen.get("building_pf", 0.90)
        self.i = 0

    def amps(self, t):
        while self.i < len(self.t) - 2 and t >= self.t[self.i + 1]:
            self.i += 1
        a, b = self.t[self.i], self.t[self.i + 1]
        f = max(0.0, min(1.0, (t - a) / (b - a)))
        return [x + (y - x) * f for x, y in zip(self.v[self.i], self.v[self.i + 1])]


class Bench:
    def __init__(self, ctl_path, cfg_path, scen_path, out):
        self.scen = json.load(open(scen_path))
        self.cfg = json.load(open(cfg_path))
        self.out = out
        os.makedirs(out, exist_ok=True)
        self.state_dir = os.path.join(out, "state")
        os.makedirs(self.state_dir, exist_ok=True)
        for f in os.listdir(self.state_dir):
            os.remove(os.path.join(self.state_dir, f))
        spec = importlib.util.spec_from_file_location("site_controller", ctl_path)
        self.mod = importlib.util.module_from_spec(spec)
        sys.path.insert(0, os.path.dirname(os.path.abspath(ctl_path)))
        spec.loader.exec_module(self.mod)
        cs = self.cfg.get("charger_settings")
        if cs is None:
            print("charger_settings not in site config: factory settings used "
                  "(watchdog 60 s, fallback 180 kW)")
            cs = {}
        self.watchdog = float(cs.get("watchdog_s", 60))
        self.fallback = float(cs.get("fallback_kw", 180))
        if not 15 <= self.watchdog <= 300:
            sys.exit("watchdog_s must be 15 to 300")
        if self.fallback != 0 and not 15 <= self.fallback <= 180:
            sys.exit("fallback_kw must be 0, or 15 to 180")
        self.day0 = dt.datetime.fromisoformat(self.scen["service_day"])
        self.t0, self.t1 = hms(self.scen["start"]), hms(self.scen["end"])
        self.disp = {f"D{n:02d}": Dispenser(f"D{n:02d}", self.fallback, self.watchdog)
                     for n in range(1, 17)}
        for d in self.disp.values():
            d.last_cmd = self.t0
        self.veh = [Vehicle(v) for v in self.scen["vehicles"]]
        self.bld = Building(self.scen)
        self.events = self.scen.get("events", [])
        self.kwh = 418833.0
        self.meter = None
        self.alerts = []
        self.new_controller()

    def new_controller(self):
        self.ctl = self.mod.Controller(json.loads(json.dumps(self.cfg)), self.state_dir)
        self.down_until = None

    def stamp(self, t):
        return (self.day0 + dt.timedelta(seconds=t)).isoformat()

    def active(self, kind, t):
        for e in self.events:
            if e["type"] == kind and hms(e["from"]) <= t < hms(e["to"]):
                yield e

    def electrical(self, t):
        amps = self.bld.amps(t)
        for e in self.active("load_step", t):
            amps = [a + b for a, b in zip(amps, e["amps"])]
        kw = kva = 0.0
        pk = [0.0, 0.0]
        for d in self.disp.values():
            p, s = ac_input(d.kw)
            kw += p
            kva += s
            pk[d.panel - 1] += s
        approx = (sum(amps) / 3 + kva / 0.83)
        v = 481.5 - 5.5 * approx / 960.0
        i_ev = kva * 1000 / (ROOT3 * v)
        pan = [x * 1000 / (ROOT3 * v) for x in pk]
        ph = [a + i_ev for a in amps]
        bkw = sum(amps) * v / ROOT3 * self.bld.pf / 1000
        bkvar = sum(amps) * v / ROOT3 * math.sqrt(1 - self.bld.pf ** 2) / 1000
        kvar = bkvar + math.sqrt(max(0.0, kva ** 2 - kw ** 2))
        return ph, v, bkw + kw, kvar, pan

    def run(self):
        minute, rows, halves = [], [], {}
        fired = set()
        peak = dict(main=0.0, main_t=0, p1=0.0, p2=0.0)
        for t in range(self.t0, self.t1 + 1, STEP):
            # vehicles
            for v in self.veh:
                d = self.disp[v.disp]
                if not v.gone and d.veh is None and v.arrive <= t < v.leave:
                    d.plug(v, t)
                if d.veh is v and t >= v.leave:
                    d.unplug()
                    v.gone = True
            # one-shot events
            for k, e in enumerate(self.events):
                if "at" in e and k not in fired and t >= hms(e["at"]):
                    fired.add(k)
                    if e["type"] == "charger_fault":
                        self.disp[e["dispenser"]].trip(e["code"], e.get("persist", False))
                    elif e["type"] == "controller_restart":
                        self.ctl = None
                        self.down_until = t + e.get("down_s", 60)
            if self.down_until is not None and t >= self.down_until:
                self.new_controller()
            lost = set()
            for e in self.active("comm_loss", t):
                lost.update(e["dispensers"])
            # records
            ph, v, kw, kvar, pan = self.electrical(t)
            frozen = any(True for _ in self.active("meter_loss", t))
            if self.meter is None or not frozen:
                self.meter = dict(ts=self.stamp(t), ia=round(ph[0], 1), ib=round(ph[1], 1),
                                  ic=round(ph[2], 1), vll=round(v, 1), kw=round(kw, 1),
                                  kvar=round(kvar, 1), kwh=round(self.kwh, 1))
            for d in self.disp.values():
                if d.record is None or d.name not in lost:
                    d.record = dict(ts=self.stamp(t), state=d.state,
                                    bus=d.veh.bus if d.veh else None,
                                    soc=int(d.veh.soc) if d.veh else None,
                                    dc_kw=round(d.kw, 1),
                                    ev_max_kw=round(d.veh.max_kw(), 1) if d.veh else None,
                                    limit_kw=round(d.limit, 1), fault=d.fault)
            # controller
            if self.ctl is not None:
                readings = json.loads(json.dumps(dict(
                    now=self.stamp(t), meter=self.meter,
                    dispensers={n: d.record for n, d in self.disp.items()},
                    dispatch=self.scen["dispatch"])))
                cmd = self.ctl.step(readings) or {}
                for n in cmd.get("resets", []):
                    if n not in lost:
                        self.disp[n].reset(t)
                for n, lim in cmd.get("limits", {}).items():
                    if n not in lost and lim is not None:
                        self.disp[n].command(lim, t)
                for a in cmd.get("alerts", []):
                    self.alerts.append((self.stamp(t), a.get("code", ""), a.get("bus", ""),
                                        a.get("dispenser", ""), a.get("text", "")))
            # chargers
            for c in range(1, 9):
                a, b = self.disp[f"D{2*c-1:02d}"], self.disp[f"D{2*c:02d}"]
                wa, wb = a.wants(t), b.wants(t)
                if wa + wb > CABINET_DC:
                    if getattr(a, "order", 0) <= getattr(b, "order", 0):
                        wb = CABINET_DC - wa
                    else:
                        wa = CABINET_DC - wb
                for d, w in ((a, wa), (b, wb)):
                    d.kw = min(w, d.kw + 10.0 * STEP)
            for d in self.disp.values():
                if d.veh:
                    d.veh.soc = min(100.0, d.veh.soc + 100 * d.kw * STEP / 3600 / d.veh.kwh)
            # book-keeping
            ph, v, kw, kvar, pan = self.electrical(t)
            self.kwh += kw * STEP / 3600
            h = halves.setdefault(t // 1800, [0.0, 0])
            h[0] += kw
            h[1] += 1
            mx = max(ph)
            if mx > peak["main"]:
                peak["main"], peak["main_t"] = mx, t
            peak["p1"], peak["p2"] = max(peak["p1"], pan[0]), max(peak["p2"], pan[1])
            minute.append((ph[0], ph[1], ph[2], kw, pan[0], pan[1]))
            if len(minute) == 60 // STEP:
                n = len(minute)
                rows.append([self.stamp(t + STEP - 60)] +
                            [round(sum(m[i] for m in minute) / n, 1) for i in range(6)] +
                            [x for d in self.disp.values() for x in
                             (round(d.limit), round(d.kw, 1),
                              round(d.veh.soc, 1) if d.veh else "", d.state)])
                minute = []
        self.report(rows, halves, peak)

    def report(self, rows, halves, peak):
        head = ["minute", "ia", "ib", "ic", "kw", "dp1_a", "dp2_a"]
        for n in self.disp:
            head += [f"{n}_limit", f"{n}_kw", f"{n}_soc", f"{n}_state"]
        with open(os.path.join(self.out, "log.csv"), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(head)
            w.writerows(rows)
        with open(os.path.join(self.out, "alerts.csv"), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["time", "code", "bus", "dispenser", "text"])
            w.writerows(self.alerts)
        full = {k: s / n for k, (s, n) in halves.items() if n >= 300}
        kmax = max(full, key=full.get)
        dep = [dict(bus=v.bus, dispenser=v.disp, soc_in=v.soc_in,
                    leaves=self.stamp(v.leave), soc_out=round(v.soc, 1),
                    state=("gone" if v.gone else self.disp[v.disp].state))
               for v in sorted(self.veh, key=lambda x: x.leave)]
        res = dict(scenario=self.scen["name"],
                   highest_phase_a=round(peak["main"], 1),
                   highest_phase_at=self.stamp(peak["main_t"]),
                   highest_phase_1min_a=max(max(r[1:4]) for r in rows),
                   dp1_highest_1min_a=max(r[5] for r in rows),
                   dp2_highest_1min_a=max(r[6] for r in rows),
                   highest_half_hour_kw=round(full[kmax], 1),
                   half_hour_start=self.stamp(kmax * 1800),
                   resets={d.name: d.resets for d in self.disp.values() if d.resets},
                   departures=dep)
        json.dump(res, open(os.path.join(self.out, "summary.json"), "w"), indent=1)
        print(f"{res['scenario']}")
        print(f"  main, highest phase     {res['highest_phase_a']:7.1f} A at {res['highest_phase_at'][11:]}"
              f"   (1-min average {res['highest_phase_1min_a']:.1f} A)")
        print(f"  DP-1 / DP-2, 1-min avg  {res['dp1_highest_1min_a']:7.1f} A / {res['dp2_highest_1min_a']:.1f} A")
        print(f"  highest half hour       {res['highest_half_hour_kw']:7.1f} kW from {res['half_hour_start'][11:16]}")
        print("  bus   disp  in %   leaves   out %")
        for d in dep:
            print(f"  {d['bus']}  {d['dispenser']}   {d['soc_in']:4.0f}   {d['leaves'][11:16]}   {d['soc_out']:6.1f}")
        print(f"  {len(self.alerts)} alerts, log in {self.out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--controller", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--scenario", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    Bench(a.controller, a.config, a.scenario, a.out).run()
