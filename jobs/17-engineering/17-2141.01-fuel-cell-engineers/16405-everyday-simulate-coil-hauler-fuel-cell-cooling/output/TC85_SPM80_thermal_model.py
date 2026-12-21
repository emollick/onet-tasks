#!/usr/bin/env python3
"""
TC85 / SPM-80 high-temperature coolant loop: transient thermal model
====================================================================

Needs Python 3.8 or later and openpyxl (pip install openpyxl). Nothing else.

RUN IT
    python3 TC85_SPM80_thermal_model.py --inputs <folder with the Turtle Creek files> --out <folder for results>

    Both default to ./inputs and ./model_output. It reads these three files exactly as Turtle Creek issued them:
        TC85_cooling_package_rev3.xlsx
        TC85-003_loadbank_2026-11-05.csv
        TC85_duty_cycle_NuecesBend.csv
    A full run takes under a minute on a desktop PC. It writes CSV files and prints the same summary to the screen.

    Other uses
        --factor 0.85        skip the fit and use this core heat rejection factor for both cores
        --skip-limits        skip the ambient limit search (the slowest step)
        --air-rise 8         override the air temperature rise ahead of the core, degC
        --cases-only 4 8     run only these case numbers

WHAT IS IN IT
    Everything about the truck (volumes, masses, valve, cores, fans, fan control, cases) is read from the workbook.
    Everything about the module (below, "SPM-80 DATA") is typed in from SPM-80-ICD-004 Rev C, because that is a PDF.

    Loop, in flow order (drawing TC85-5510 Rev B):
        stack + charge air cooler + 4 L coolant   one mass, at stack outlet temperature (ICD section 2)
        hot leg                                   5.5 L, 5 cells in series, so it delays as well as mixes
        thermostat valve                          wax follows the end of the hot leg, first-order lag;
                                                  core share = 97 % x (wax - 62)/(72 - 62), limited to 0..97 %
        core                                      4 cells in series, each with a quarter of the coolant and metal
        bypass + core return                      mixed by flow
        cold leg                                  7.5 L, 5 cells in series

    Core heat rejection
        table Q at (core coolant flow, air flow), straight-line both ways, x factor x (coolant in - air in)/35.
        Below 20 L/min the 20 L/min row is scaled down in proportion to flow, to zero at zero flow.
        Each cell gives up heat in proportion to its own temperature above the air; the conductance is set
        so that the steady total is exactly the table value above.

    Power
        stack current is solved from net power with ICD Table 2 (exact on the straight-line segments).
        delivered = lower of request and derate limit; the derate acts on stack outlet through a 5 s filter.
        The module's ramp limits (10 kW/s up, 25 kW/s down, ICD Table 1) are checked against the duty cycle, not
        simulated: the Nueces Bend request never moves faster than 3 kW/s up or 6 kW/s down.

    Output samples: temperatures, valve and fan are the values at the start of each second. Powers, heats, flow and
    current are averages over that second, so that summing the column gives the energy.
"""
import argparse
import csv
import math
import os
import re
import sys

try:
    import openpyxl
except ImportError:
    sys.exit("This model needs openpyxl to read the cooling package workbook:  pip install openpyxl")

WORKBOOK = "TC85_cooling_package_rev3.xlsx"
LOADBANK = "TC85-003_loadbank_2026-11-05.csv"
DUTY = "TC85_duty_cycle_NuecesBend.csv"

# ---------------------------------------------------------------------------------------------------------------
# SPM-80 DATA, from SPM-80-ICD-004 Rev C
# ---------------------------------------------------------------------------------------------------------------
#  I, A   BOL mV  EOL mV  comp kW  other kW  pump L/min
ICD_TABLE_2 = [
    (0,   935, 915, 0.4,  0.6, 60),
    (20,  816, 805, 0.4,  0.6, 60),
    (40,  791, 778, 0.5,  0.6, 60),
    (80,  762, 746, 0.8,  0.7, 75),
    (120, 741, 721, 1.3,  0.7, 90),
    (160, 723, 701, 2.0,  0.8, 105),
    (200, 707, 681, 2.8,  0.8, 120),
    (240, 691, 663, 3.8,  0.9, 135),
    (280, 676, 645, 4.9,  1.0, 150),
    (320, 662, 628, 6.2,  1.1, 165),
    (360, 647, 610, 7.7,  1.2, 180),
    (400, 632, 592, 9.4,  1.3, 190),
    (440, 617, 574, 11.3, 1.4, 200),
    (480, 601, 554, 13.4, 1.5, 200),
]
N_CELLS = 400
V_LHV = 1.253               # V per cell
HEAT_TO_COOLANT = 0.93      # share of stack heat
CAC_SHARE = 0.65            # share of compressor power into the HT coolant
DCDC_EFF = 0.975
RATED_KW = 80.0
RHO = 1.04                  # kg/L
CP = 3.53                   # kJ/(kg K)
MODULE_COOLANT_L = 4.0
MODULE_DRY_KJ_K = 78.0
RAMP_UP, RAMP_DOWN = 10.0, 25.0   # kW/s
DERATE_START, DERATE_END, DERATE_FLOOR_KW, TRIP = 80.0, 86.0, 32.0, 90.0   # degC, degC, kW, degC
DERATE_TAU = 5.0            # s

# ---------------------------------------------------------------------------------------------------------------
# MODEL SETTINGS
# ---------------------------------------------------------------------------------------------------------------
DT = 0.1                    # s, integration step
CP_AL = 0.90                # kJ/(kg K), aluminum core metal
N_HOT, N_COLD, N_CORE = 5, 5, 4
TABLE_ITD = 35.0            # degC, core tables

# Steady holds in the load bank run: (label, hold start s, hold end s, settled window start s, used for the fit?)
# The window starts once the logged outlet has levelled. Only the 80 kW holds have the valve fully open and a fixed fan,
# so only they say anything about the core. In the others the fan control makes up for a weak core.
HOLDS = [
    ("40 kW, fans auto",            304,  780,  600, False),
    ("60 kW, fans auto",            784, 1380,  900, False),
    ("80 kW, fans 70 % manual (1)", 1390, 2100, 1860, True),
    ("80 kW, fans 70 % manual (2)", 2215, 2700, 2580, True),
    ("50 kW, fans auto",           2703, 3000, 2850, False),
    ("70 kW, fans auto",           3004, 3180, 3090, False),
    ("60 kW, fans auto (repeat)",  3367, 3600, 3450, False),
]


def lerp_table(xs, ys, x):
    """Straight-line interpolation, held flat outside the table."""
    if x <= xs[0]:
        return ys[0]
    for i in range(1, len(xs)):
        if x <= xs[i]:
            return ys[i-1] + (ys[i] - ys[i-1]) * (x - xs[i-1]) / (xs[i] - xs[i-1])
    return ys[-1]


# ---------------------------------------------------------------------------------------------------------------
# Module: net power -> current, heat, pump flow
# ---------------------------------------------------------------------------------------------------------------
class Module:
    def __init__(self, condition):
        col = {"BOL": 1, "EOL": 2}[condition]
        self.I = [float(r[0]) for r in ICD_TABLE_2]
        self.V = [r[col] / 1000.0 for r in ICD_TABLE_2]
        self.C = [r[3] for r in ICD_TABLE_2]
        self.O = [r[4] for r in ICD_TABLE_2]
        self.F = [float(r[5]) for r in ICD_TABLE_2]
        self.P = [DCDC_EFF * (i * v * N_CELLS / 1000.0 - c - o)
                  for i, v, c, o in zip(self.I, self.V, self.C, self.O)]
        self._last = None

    def at(self, p_net):
        """Return current A, cell voltage V, heat to HT coolant kW, pump flow L/min."""
        if self._last and self._last[0] == p_net:
            return self._last[1]
        if p_net > self.P[-1]:
            raise ValueError("net power %.1f kW is beyond ICD Table 2" % p_net)
        k = 1
        while p_net > self.P[k]:
            k += 1
        dI = self.I[k] - self.I[k-1]
        sv = (self.V[k] - self.V[k-1]) / dI
        sa = ((self.C[k] + self.O[k]) - (self.C[k-1] + self.O[k-1])) / dI
        # within the segment, x = I - I0:  0.4 (I0+x)(V0+sv x) - A0 - sa x = P/eff
        n = N_CELLS / 1000.0
        a = n * sv
        b = n * (self.V[k-1] + self.I[k-1] * sv) - sa
        c = n * self.I[k-1] * self.V[k-1] - self.C[k-1] - self.O[k-1] - p_net / DCDC_EFF
        x = -2.0 * c / (b + math.sqrt(max(b * b - 4.0 * a * c, 0.0)))
        x = min(max(x, 0.0), dI)
        f = x / dI
        i = self.I[k-1] + x
        v = self.V[k-1] + sv * x
        comp = self.C[k-1] + f * (self.C[k] - self.C[k-1])
        flow = self.F[k-1] + f * (self.F[k] - self.F[k-1])
        q = HEAT_TO_COOLANT * i * N_CELLS * (V_LHV - v) / 1000.0 + CAC_SHARE * comp
        self._last = (p_net, (i, v, q, flow))
        return self._last[1]


def derate_limit(t_filtered):
    if t_filtered <= DERATE_START:
        return RATED_KW
    if t_filtered >= DERATE_END:
        return DERATE_FLOOR_KW
    return RATED_KW + (DERATE_FLOOR_KW - RATED_KW) * (t_filtered - DERATE_START) / (DERATE_END - DERATE_START)


# ---------------------------------------------------------------------------------------------------------------
# Truck: read the workbook as issued
# ---------------------------------------------------------------------------------------------------------------
class Truck:
    def __init__(self, path):
        wb = openpyxl.load_workbook(path, data_only=True)
        loop = {}
        for row in wb["Loop"].iter_rows(min_row=5, values_only=True):
            if row[0] and isinstance(row[1], (int, float)):
                loop[row[0].strip()] = float(row[1])

        def find(text):
            hit = [v for k, v in loop.items() if text.lower() in k.lower()]
            if len(hit) != 1:
                raise ValueError("Loop sheet: expected one row containing '%s', found %d" % (text, len(hit)))
            return hit[0]
        self.hot_L = find("hot leg")
        self.cold_L = find("cold leg")
        self.tv_open = find("start to open")
        self.tv_full = find("valve, full open")
        self.tv_max = find("Flow through core at full open") / 100.0
        self.tv_tau = find("wax lag")
        self.air_rise = find("Air temperature rise")
        self.cores = {}
        fans = wb["Fans"]
        fan_rows = [r for r in fans.iter_rows(min_row=5, max_row=12, max_col=3, values_only=True)
                    if isinstance(r[0], (int, float))]
        heads = [str(c.value) for c in fans[4]]
        for name in ("RC-2204", "RC-2206"):
            ws = wb[name]
            air = [float(c.value) for c in ws[6][1:] if c.value is not None]
            flow, q = [], []
            for r in ws.iter_rows(min_row=7, values_only=True):
                if isinstance(r[0], (int, float)):
                    flow.append(float(r[0]))
                    q.append([float(x) for x in r[1:1 + len(air)]])
            j = [k for k, h in enumerate(heads) if name in h][0]
            self.cores[name] = dict(air=air, flow=flow, q=q,
                                    coolant_L=find("Coolant in core " + name), dry_kg=find("Dry mass core " + name),
                                    fan_pct=[float(r[0]) for r in fan_rows], fan_air=[float(r[j]) for r in fan_rows],
                                    dp_kpa=find("pressure drop with " + name))
        # Fan control settings are written as text on the sheet. Pull the numbers out of the sentences.
        txt = {str(r[0]).strip(): str(r[1]) for r in fans.iter_rows(min_row=13, values_only=True) if r[0] and r[1]}

        def nums(key):
            return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", txt[key])]
        self.fan_on, self.fan_min = nums("Fans switch on")[:2]
        _, t0, self.fan_max, self.fan_full = nums("Ramp")[:4]
        assert t0 == self.fan_on
        self.fan_off = nums("Fans switch off")[0]
        self.fan_slew = nums("Slew limit")[0]
        self.cases = []
        for r in wb["Cases"].iter_rows(min_row=5, values_only=True):
            if isinstance(r[0], (int, float)) and r[1] in self.cores:
                self.cases.append((int(r[0]), r[1], r[2], float(r[3])))

    def echo(self):
        print("Read from %s:" % WORKBOOK)
        print("  hot leg %.1f L, cold leg %.1f L, valve %g to %g degC, %.0f %% core flow at full open, wax lag %g s, "
              "air rise %g degC" % (self.hot_L, self.cold_L, self.tv_open, self.tv_full, 100 * self.tv_max,
                                    self.tv_tau, self.air_rise))
        print("  fans: on above %g degC at %g %%, ramp to %g %% at %g degC, off below %g degC, slew %g %%/s" %
              (self.fan_on, self.fan_min, self.fan_max, self.fan_full, self.fan_off, self.fan_slew))
        for n, c in self.cores.items():
            print("  %s: %.1f L, %.1f kg, %.2f kg/s air at 100 %% fan, external drop %.0f kPa (pump flow holds to 45 kPa)"
                  % (n, c["coolant_L"], c["dry_kg"], c["fan_air"][-1], c["dp_kpa"]))


class Core:
    """Core heat rejection table with straight-line interpolation, times one factor."""
    def __init__(self, d, factor):
        self.d, self.factor = d, factor
        self._air = None

    def table_kw(self, flow, air):
        """Core maker's kW at 35 degC inlet difference, before the factor."""
        if air != self._air:                       # collapse the table to one column for this air flow
            self._air = air
            self._col = [lerp_table(self.d["air"], row, air) for row in self.d["q"]]
        fl = self.d["flow"]
        if flow < fl[0]:
            return self._col[0] * flow / fl[0]
        return lerp_table(fl, self._col, flow)

    def kw_per_K(self, flow, air):
        return self.factor * self.table_kw(flow, air) / TABLE_ITD


# ---------------------------------------------------------------------------------------------------------------
# Time march
# ---------------------------------------------------------------------------------------------------------------
TRACE = ["time_s", "request_kW", "limit_kW", "delivered_kW", "stack_A", "pump_Lpm", "heat_to_coolant_kW",
         "T_stk_out_C", "T_stk_out_filt_C", "T_stk_in_C", "T_core_out_C", "T_air_core_C",
         "valve_core_share_pct", "fan_pct", "core_heat_kW"]


def simulate(truck, core_name, condition, factor, request_kw, air_in, t_start,
             manual_fan=None, standby=None, derate=True):
    """
    request_kw : net power request, one value per second
    air_in     : air temperature on the core face, one value per second or a single number
    manual_fan : per-second fan % where the fans are in manual, None where automatic
    standby    : per-second True where the module is in standby (no load, no heat, pump at minimum)
    """
    mod = Module(condition)
    cd = truck.cores[core_name]
    core = Core(cd, factor)
    rc = RHO * CP
    C_stk = MODULE_DRY_KJ_K + MODULE_COOLANT_L * rc
    C_hot = truck.hot_L * rc / N_HOT
    C_cold = truck.cold_L * rc / N_COLD
    C_core = (cd["coolant_L"] * rc + cd["dry_kg"] * CP_AL) / N_CORE

    Ts = t_start
    hot, cold, cor = [t_start] * N_HOT, [t_start] * N_COLD, [t_start] * N_CORE
    wax = tf = t_start
    fan, fan_on, tripped = 0.0, False, False
    sub = int(round(1.0 / DT))
    rows = []
    for k, req in enumerate(request_kw):
        ta = air_in[k] if isinstance(air_in, (list, tuple)) else air_in
        man = manual_fan[k] if manual_fan else None
        stby = standby[k] if standby else False
        snap = (Ts, tf, cold[-1], cor[-1], ta,
                100.0 * truck.tv_max * min(max((wax - truck.tv_open) / (truck.tv_full - truck.tv_open), 0.0), 1.0), fan)
        a_lim = a_p = a_i = a_f = a_q = a_qc = 0.0
        for _ in range(sub):
            # module controller
            if tf >= TRIP and derate:
                tripped = True
            lim = 0.0 if tripped else (derate_limit(tf) if derate else RATED_KW)
            p = 0.0 if stby else min(req, lim)
            if stby or tripped:
                cur, q, flow = 0.0, 0.0, mod.F[0]
            else:
                cur, _v, q, flow = mod.at(p)
            # fans
            if man is not None:
                fan = man
                fan_on = fan_on or Ts > truck.fan_on
            else:
                if Ts > truck.fan_on:
                    fan_on = True
                elif Ts < truck.fan_off:
                    fan_on = False
                cmd = 0.0
                if fan_on:
                    cmd = truck.fan_min + (truck.fan_max - truck.fan_min) * (Ts - truck.fan_on) / (truck.fan_full - truck.fan_on)
                    cmd = min(max(cmd, truck.fan_min), truck.fan_max)
                fan = min(max(cmd, fan - truck.fan_slew * DT), fan + truck.fan_slew * DT)
            air = lerp_table(cd["fan_pct"], cd["fan_air"], fan)
            # valve
            share = truck.tv_max * min(max((wax - truck.tv_open) / (truck.tv_full - truck.tv_open), 0.0), 1.0)
            mc = flow / 60.0 * rc                 # kW/K, whole loop
            mc_c = mc * share                     # kW/K, through the core
            # core
            qc = 0.0
            t_in_core = hot[-1]
            new_cor = cor
            if mc_c > 1e-9:
                eff = core.kw_per_K(flow * share, air) / mc_c
                ua = mc_c * ((1.0 - eff) ** (-1.0 / N_CORE) - 1.0)
                new_cor, up = [], t_in_core
                for t in cor:
                    qi = ua * (t - ta)
                    qc += qi
                    new_cor.append(t + DT * (mc_c * (up - t) - qi) / C_core)
                    up = t
            t_mix = share * cor[-1] + (1.0 - share) * t_in_core
            # march
            wax += DT * (t_in_core - wax) / truck.tv_tau
            tf += DT * (Ts - tf) / DERATE_TAU
            new_hot, up = [], Ts
            for t in hot:
                new_hot.append(t + DT * mc * (up - t) / C_hot)
                up = t
            new_cold, up = [], t_mix
            for t in cold:
                new_cold.append(t + DT * mc * (up - t) / C_cold)
                up = t
            Ts += DT * (q + mc * (cold[-1] - Ts)) / C_stk
            hot, cold, cor = new_hot, new_cold, new_cor
            a_lim += lim; a_p += p; a_i += cur; a_f += flow; a_q += q; a_qc += qc
        rows.append((k, req, a_lim / sub, a_p / sub, a_i / sub, a_f / sub, a_q / sub,
                     snap[0], snap[1], snap[2], snap[3], snap[4], snap[5], snap[6], a_qc / sub))
    return rows


# ---------------------------------------------------------------------------------------------------------------
# Input logs
# ---------------------------------------------------------------------------------------------------------------
def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(line for line in f if line.strip() and not line.startswith("#")))


def read_loadbank(path):
    """Blank logger rows take the last good row for the model inputs. They stay blank in the comparison."""
    rows, last, n_blank = read_csv(path), None, 0
    for r in rows:
        r["blank"] = r["net_kW"].strip() == ""
        if r["blank"]:
            n_blank += 1
            src = last
        else:
            src = last = r
        r["in_kW"] = float(src["net_kW"])
        r["in_air"] = float(src["T_air_core_C"])
        r["in_man"] = float(src["fan_pct"]) if src["fan_mode"] == "MAN" else None
        r["in_stby"] = src["mode"] == "STBY"
    return rows, n_blank


def replay(truck, lb, factor):
    """Load bank run. Logged net power and core face air go in; fans follow the truck control in AUTO, the log in MAN."""
    return simulate(truck, "RC-2204", "BOL", factor, [r["in_kW"] for r in lb], [r["in_air"] for r in lb],
                    float(lb[0]["T_stk_out_C"]), manual_fan=[r["in_man"] for r in lb],
                    standby=[r["in_stby"] for r in lb])


def hold_stats(lb, sim):
    out = []
    iT = TRACE.index("T_stk_out_C")
    for label, t0, t1, w0, fit in HOLDS:
        pts = [(float(lb[t]["T_stk_out_C"]), sim[t][iT]) for t in range(w0, t1) if not lb[t]["blank"]]
        e = [s - m for m, s in pts]
        out.append(dict(hold=label, window_start_s=w0, window_end_s=t1 - 1, start_clock=lb[w0]["clock"],
                        end_clock=lb[t1 - 1]["clock"],
                        measured_C=sum(m for m, _ in pts) / len(pts), model_C=sum(s for _, s in pts) / len(pts),
                        mean_error_C=sum(e) / len(e), worst_error_C=max(e, key=abs), used_for_fit=fit))
    return out


def fit_factor(truck, lb):
    """One factor that brings the mean error over the two 80 kW holds to zero (secant search)."""
    def err(f):
        h = [x for x in hold_stats(lb, replay(truck, lb, f)) if x["used_for_fit"]]
        return sum(x["mean_error_C"] for x in h) / len(h)
    f0, f1 = 0.95, 0.85
    e0, e1 = err(f0), err(f1)
    for _ in range(6):
        f2 = f1 - e1 * (f1 - f0) / (e1 - e0)
        f0, e0, f1, e1 = f1, e1, f2, err(f2)
        if abs(e1) < 0.002:
            break
    return f1


# ---------------------------------------------------------------------------------------------------------------
# Cases
# ---------------------------------------------------------------------------------------------------------------
def run_case(truck, duty_kw, core, cond, ambient, factor):
    return simulate(truck, core, cond, factor, duty_kw, ambient + truck.air_rise, ambient)


def summarize(rows):
    c = {n: i for i, n in enumerate(TRACE)}
    iT = c["T_stk_out_C"]
    peak = max(r[iT] for r in rows)
    t_peak = next(r[0] for r in rows if round(r[iT], 4) == round(peak, 4))
    req = sum(r[c["request_kW"]] for r in rows) / 3600.0
    dlv = sum(r[c["delivered_kW"]] for r in rows) / 3600.0
    return dict(peak_T_stk_out_C=peak, peak_time_s=t_peak,
                time_below_request_s=sum(1 for r in rows if r[c["request_kW"]] - r[c["delivered_kW"]] > 0.005),
                energy_requested_kWh=req, energy_delivered_kWh=dlv, delivered_pct=100.0 * dlv / req,
                lowest_limit_kW=min(r[c["limit_kW"]] for r in rows),
                fan_100_pct_of_time=100.0 * sum(1 for r in rows if r[c["fan_pct"]] >= 99.95) / len(rows),
                max_stack_rise_C=max(r[c["T_stk_out_C"]] - r[c["T_stk_in_C"]] for r in rows))


def ambient_limit(truck, duty_kw, core, factor, cond="EOL", test=None):
    """Highest ambient that passes the test. Default test: stack outlet at or under 80 degC all cycle. To 0.01 degC."""
    test = test or (lambda s: s["peak_T_stk_out_C"] <= DERATE_START)
    lo, hi = 15.0, 60.0
    while hi - lo > 0.01:
        mid = 0.5 * (lo + hi)
        if test(summarize(run_case(truck, duty_kw, core, cond, mid, factor))):
            lo = mid
        else:
            hi = mid
    return lo


def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow([("%.4f" % x).rstrip("0").rstrip(".") if isinstance(x, float) else x for x in r])


def main():
    ap = argparse.ArgumentParser(description="TC85 / SPM-80 HT coolant loop model")
    ap.add_argument("--inputs", default="inputs")
    ap.add_argument("--out", default="model_output")
    ap.add_argument("--factor", type=float, help="core heat rejection factor (default: fit to the load bank run)")
    ap.add_argument("--air-rise", type=float, help="air temperature rise ahead of the core, degC (default: workbook)")
    ap.add_argument("--cases-only", type=int, nargs="+", help="case numbers to run")
    ap.add_argument("--skip-limits", action="store_true")
    a = ap.parse_args()
    for n in (WORKBOOK, LOADBANK, DUTY):
        if not os.path.exists(os.path.join(a.inputs, n)):
            sys.exit("Cannot find %s in %s. Use --inputs to point at the folder." % (n, os.path.abspath(a.inputs)))
    os.makedirs(a.out, exist_ok=True)
    truck = Truck(os.path.join(a.inputs, WORKBOOK))
    if a.air_rise is not None:
        truck.air_rise = a.air_rise
    truck.echo()

    lb, n_blank = read_loadbank(os.path.join(a.inputs, LOADBANK))
    print("\nLoad bank: %d rows, %d blank logger rows filled with the last good value" % (len(lb), n_blank))
    factor = a.factor if a.factor is not None else round(fit_factor(truck, lb), 3)
    print("Core heat rejection factor: %.3f (%s)" % (factor, "given" if a.factor is not None else "fitted to the 80 kW holds"))
    sim = replay(truck, lb, factor)
    holds = hold_stats(lb, sim)
    print("  %-30s %9s %9s %9s %9s" % ("steady hold", "measured", "model", "mean err", "worst 1 s"))
    for h in holds:
        print("  %-30s %9.2f %9.2f %+9.2f %+9.2f" % (h["hold"], h["measured_C"], h["model_C"], h["mean_error_C"], h["worst_error_C"]))
    write_csv(os.path.join(a.out, "loadbank_holds.csv"), list(holds[0]), [list(h.values()) for h in holds])
    c = {n: i for i, n in enumerate(TRACE)}
    pairs = ["T_stk_out_C", "T_stk_in_C", "T_core_out_C", "fan_pct", "stack_A", "pump_Lpm"]
    write_csv(os.path.join(a.out, "loadbank_replay.csv"),
              ["time_s", "clock", "net_kW_log", "T_air_core_log"] + [x for p in pairs for x in (p + "_log", p + "_model")],
              [[int(r["time_s"]), r["clock"], r["net_kW"], r["T_air_core_C"]] + [x for p in pairs for x in (r[p], s[c[p]])]
               for r, s in zip(lb, sim)])

    duty = read_csv(os.path.join(a.inputs, DUTY))
    duty_kw = [float(r["module_req_kW"]) for r in duty]
    print("\nDuty cycle: %d s, %.2f kWh requested" % (len(duty_kw), sum(duty_kw) / 3600.0))
    steps = [b - x for x, b in zip(duty_kw, duty_kw[1:])]
    print("  fastest request change %.1f kW/s up, %.1f kW/s down (module can do %g and %g)%s" %
          (max(steps), -min(steps), RAMP_UP, RAMP_DOWN,
           "" if max(steps) <= RAMP_UP and -min(steps) <= RAMP_DOWN else "  WARNING: ramp limit is not modeled"))
    print("  case core     cond amb   peak C   at s   s below  deliv kWh      %   low limit  fan100 %")
    summ = []
    for n, core, cond, amb in truck.cases:
        if a.cases_only and n not in a.cases_only:
            continue
        rows = run_case(truck, duty_kw, core, cond, amb, factor)
        s = summarize(rows)
        summ.append([n, core, cond, amb] + list(s.values()))
        print("  %3d  %s  %s %4.0f  %7.2f %6d  %7d  %9.2f  %6.2f  %8.1f  %8.1f" % (
            n, core, cond, amb, s["peak_T_stk_out_C"], s["peak_time_s"], s["time_below_request_s"],
            s["energy_delivered_kWh"], s["delivered_pct"], s["lowest_limit_kW"], s["fan_100_pct_of_time"]))
        write_csv(os.path.join(a.out, "case_%d_trace.csv" % n), ["clock", "op_state"] + TRACE,
                  [[d["clock"], d["op_state"]] + list(r) for d, r in zip(duty, rows)])
    write_csv(os.path.join(a.out, "case_summary.csv"),
              ["case", "core", "condition", "ambient_C"] + list(s), summ)

    if not a.skip_limits:
        print("\nAmbient limits, EOL module, whole duty cycle")
        out = []
        for core in truck.cores:
            t80 = ambient_limit(truck, duty_kw, core, factor)
            e98 = ambient_limit(truck, duty_kw, core, factor, test=lambda s: s["delivered_pct"] >= 98.0)
            out.append([core, t80, round(t80 * 2) / 2, e98])
            print("  %s: stack outlet stays at or under 80 degC up to %.2f degC ambient (nearest 0.5: %.1f). "
                  "98 %% energy is met up to %.2f degC" % (core, t80, round(t80 * 2) / 2, e98))
        write_csv(os.path.join(a.out, "ambient_limits.csv"),
                  ["core", "limit_80C_exact", "limit_80C_nearest_0.5", "limit_98pct_energy_exact"], out)
    print("\nFiles written to %s" % os.path.abspath(a.out))


if __name__ == "__main__":
    main()
