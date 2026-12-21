"""SW-2270 main wheel brake: cooldown model for the turnaround simulator (TAS).

Interface: MS-014 rev D, section 2.   Data: EDS-2270-07 rev B, dyno order TO-26-0417.
Basis and limits of use: see SW-2270_model_note.docx.

    from sw2270_thermal import simulate
    pack_c, wheel_c = simulate(times_s, stops, fan, oat_c, pack0_c, wheel0_c)

Example, two 18 MJ stops 45 min apart with the fan on between them:

    pack_c, wheel_c = simulate(
        times_s=range(0, 10801, 10),
        stops=[(0, 18.0, 25), (2700, 18.0, 25)],
        fan=[(300, 2400)],
        oat_c=20.0, pack0_c=20.0, wheel0_c=20.0)

Back-to-back stops: put all of them in ONE call. The model carries a third, hidden
temperature (torque tube with piston housing) that the interface does not return.
A new call started from pack_c and wheel_c has to guess it (chassis_start_weight).

Python 3.11, numpy only. No file reads.
"""

import math

import numpy as np

__all__ = ["simulate"]

# Every parameter of the model: name -> (value, unit).
# "fitted" = least squares on calibration runs R01-R03, R05-R08, R10, R11.
PARAMS = {
    # Heat capacity (data sheet sections 2 and 3)
    "pack_mass":            (29.4, "kg"),              # new carbon
    "wheel_mass":           (47.6, "kg"),              # both halves, 26.9 + 20.7
    "wheel_cp":             (900.0, "J/(kg K)"),
    "tube_mass":            (11.8, "kg"),              # torque tube
    "tube_cp":              (480.0, "J/(kg K)"),
    "housing_mass":         (9.3, "kg"),               # piston housing with pistons
    "housing_cp":           (900.0, "J/(kg K)"),
    "pack_cp_temps":        ((25.0, 100.0, 200.0, 300.0, 400.0, 500.0, 600.0,
                              700.0, 800.0, 900.0, 1000.0), "degC"),
    "pack_cp_values":       ((742.0, 924.0, 1148.0, 1331.0, 1474.0, 1583.0, 1668.0,
                              1737.0, 1794.0, 1841.0, 1880.0), "J/(kg K)"),
    # Heat pack to wheel, across the 12 mm gap
    "pack_wheel_cond":      (1.997, "W/K"),            # fitted
    "pack_wheel_rad_area":  (0.05190, "m2"),           # fitted, area x exchange factor
    # Heat pack to outside air
    "pack_air_cond":        (2.857, "W/K"),            # fitted
    "pack_air_rad_area":    (0.04792, "m2"),           # fitted, area x exchange factor
    "pack_air_fan":         (9.438, "W/K"),            # fitted, added while fan runs
    # Wheel to outside air
    "wheel_area":           (0.4209, "m2"),            # fitted, effective outside area
    "wheel_emissivity":     (0.80, "-"),               # assumed, painted aluminum
    "wheel_natural_conv":   (1.60, "W/(m2 K^1.25)"),   # assumed, 1.32/D^0.25, D = 0.45 m
    "wheel_air_fan":        (4.947, "W/K"),            # fitted, added while fan runs
    # Heat pack to chassis (torque tube + piston housing), chassis to outside air
    "pack_chassis_cond":    (2.338, "W/K"),            # fitted
    "chassis_air_cond":     (1.505, "W/K"),            # fitted
    "chassis_air_fan":      (3.529, "W/K"),            # fitted, added while fan runs
    # Starting value of the hidden chassis temperature:
    # wheel0 + weight * (pack0 - wheel0)
    "chassis_start_weight": (0.25, "-"),
    # Constants and numerics
    "stefan_boltzmann":     (5.670374e-8, "W/(m2 K4)"),
    "zero_celsius":         (273.15, "K"),
    "max_step":             (20.0, "s"),               # internal step, not the output step
}


def _value(name):
    return PARAMS[name][0]


def _cp_table():
    """Knots for specific enthalpy e(T), J/kg, zero at the first table temperature.

    cp is linear between table points, so e(T) is quadratic in each segment. The first
    and last segments are extended below 25 degC and above 1000 degC.
    """
    temps = np.array(_value("pack_cp_temps"), dtype=float)
    cps = np.array(_value("pack_cp_values"), dtype=float)
    slopes = np.diff(cps) / np.diff(temps)
    rises = 0.5 * (cps[1:] + cps[:-1]) * np.diff(temps)
    enth = np.concatenate(([0.0], np.cumsum(rises)))
    return temps, cps, slopes, enth


def _enthalpy(temp, table):
    temps, cps, slopes, enth = table
    i = min(max(int(np.searchsorted(temps, temp, side="right")) - 1, 0), len(slopes) - 1)
    d = temp - temps[i]
    return float(enth[i] + cps[i] * d + 0.5 * slopes[i] * d * d)


def _temperature(e, table):
    """Inverse of _enthalpy, for an array."""
    temps, cps, slopes, enth = table
    i = np.clip(np.searchsorted(enth, e, side="right") - 1, 0, len(slopes) - 1)
    de = e - enth[i]
    root = np.sqrt(np.maximum(cps[i] ** 2 + 2.0 * slopes[i] * de, 0.0))
    return temps[i] + 2.0 * de / (cps[i] + root)


def _brake_energy(t, stops):
    """Energy put into the pack by time t, J. Power falls linearly to zero in each stop."""
    total = 0.0
    for start, joules, duration in stops:
        x = (t - start) / duration
        if x >= 1.0:
            total += joules
        elif x > 0.0:
            total += joules * x * (2.0 - x)
    return total


def _check_inputs(times_s, stops, fan, oat_c, pack0_c, wheel0_c):
    times = np.array(times_s, dtype=float)
    if times.ndim != 1 or times.size == 0:
        raise ValueError("times_s must be a non-empty one-dimensional list of seconds")
    if not np.all(np.isfinite(times)) or times[0] != 0.0 or np.any(np.diff(times) <= 0):
        raise ValueError("times_s must start at 0 and increase")
    temps = [float(v) for v in (oat_c, pack0_c, wheel0_c)]
    if not all(-100.0 < v < 2000.0 for v in temps):
        raise ValueError("oat_c, pack0_c and wheel0_c must be real temperatures in degC")
    clean_stops = []
    for start, energy_mj, duration in stops:
        start, energy_mj, duration = float(start), float(energy_mj), float(duration)
        if not (math.isfinite(start) and start >= 0.0):
            raise ValueError("each stop must start at or after time 0")
        if not (math.isfinite(energy_mj) and energy_mj >= 0.0):
            raise ValueError("stop energy must be zero or more, in MJ")
        if not (math.isfinite(duration) and duration > 0.0):
            raise ValueError("stop duration must be more than zero seconds")
        clean_stops.append((start, energy_mj * 1.0e6, duration))
    clean_fan = []
    for on, off in fan:
        on, off = float(on), float(off)          # off may be float("inf")
        if not off >= on:
            raise ValueError("each fan interval needs off_s at or after on_s")
        clean_fan.append((on, off))
    return times, clean_stops, clean_fan, temps


def simulate(times_s, stops, fan, oat_c, pack0_c, wheel0_c):
    """Heat pack and wheel temperature at the times asked for.

    times_s   output times, s; increasing, starts at 0, spacing may vary
    stops     list of (start_s, energy_MJ, duration_s); may be empty
    fan       list of (on_s, off_s); empty list means fan off throughout
    oat_c     outside air temperature, degC, constant over the call
    pack0_c, wheel0_c   heat pack and wheel temperature at time 0, degC

    Returns (pack_c, wheel_c), numpy arrays the same length as times_s, degC.
    The answer does not depend on the output spacing: the integration uses its own steps.
    """
    times, stops, fan, temps = _check_inputs(times_s, stops, fan, oat_c, pack0_c, wheel0_c)
    oat, pack0, wheel0 = temps
    table = _cp_table()

    mass = _value("pack_mass")
    wheel_cap = _value("wheel_mass") * _value("wheel_cp")
    chassis_cap = (_value("tube_mass") * _value("tube_cp")
                   + _value("housing_mass") * _value("housing_cp"))
    sigma, kelvin = _value("stefan_boltzmann"), _value("zero_celsius")
    pw, pw_rad = _value("pack_wheel_cond"), sigma * _value("pack_wheel_rad_area")
    pa, pa_rad = _value("pack_air_cond"), sigma * _value("pack_air_rad_area")
    wa_nat = _value("wheel_natural_conv") * _value("wheel_area")
    wa_rad = sigma * _value("wheel_emissivity") * _value("wheel_area")
    pc, ca = _value("pack_chassis_cond"), _value("chassis_air_cond")
    pa_fan, wa_fan, ca_fan = (_value("pack_air_fan"), _value("wheel_air_fan"),
                              _value("chassis_air_fan"))
    oat4 = (oat + kelvin) ** 4
    knots_t, knots_cp, knots_s, knots_e = (list(map(float, a)) for a in table)
    last = len(knots_s) - 1

    def rates(q_joule, loss, wheel, chassis, fan_on):
        # Pack temperature from its heat content: energy in by the brake less energy lost
        e = (q_joule - loss) / mass
        i = 0
        while i < last and e >= knots_e[i + 1]:
            i += 1
        de = e - knots_e[i]
        pack = knots_t[i] + 2.0 * de / (
            knots_cp[i] + math.sqrt(max(knots_cp[i] ** 2 + 2.0 * knots_s[i] * de, 0.0)))
        pack4, wheel4 = (pack + kelvin) ** 4, (wheel + kelvin) ** 4
        dw = wheel - oat
        q_pw = pw * (pack - wheel) + pw_rad * (pack4 - wheel4)
        q_pa = (pa + fan_on * pa_fan) * (pack - oat) + pa_rad * (pack4 - oat4)
        q_pc = pc * (pack - chassis)
        q_wa = wa_nat * dw * abs(dw) ** 0.25 + wa_rad * (wheel4 - oat4) + fan_on * wa_fan * dw
        q_ca = (ca + fan_on * ca_fan) * (chassis - oat)
        return q_pw + q_pa + q_pc, (q_pw - q_wa) / wheel_cap, (q_pc - q_ca) / chassis_cap

    # Integrate with fourth-order Runge-Kutta, restarting the step at every stop and fan
    # event. State: energy lost by the pack (J), wheel and chassis temperature (degC).
    end = float(times[-1])
    events = {0.0}
    for start, _, duration in stops:
        events.update((start, start + duration))
    for on, off in fan:
        events.update((on, off))
    events = sorted(t for t in events if t >= 0.0 and math.isfinite(t))
    start_heat = mass * _enthalpy(pack0, table)
    y = (-start_heat, wheel0, wheel0 + _value("chassis_start_weight") * (pack0 - wheel0))
    max_step = _value("max_step")
    t0s, hs, y0s, y1s, f0s, f1s = [], [], [], [], [], []
    for k, seg_start in enumerate(events):
        is_last = k + 1 == len(events)
        seg_end = end if is_last else events[k + 1]
        if seg_start >= end:
            break
        fan_on = 1.0 if any(on <= seg_start < off for on, off in fan) else 0.0
        n = max(1, math.ceil((seg_end - seg_start) / max_step - 1e-9))
        # Steps are laid out from the events, never from the output times, so a longer or
        # shorter call gives the same values at the times they share.
        h = max_step if is_last else (seg_end - seg_start) / n
        f0 = None
        for j in range(n):
            t = seg_start + j * h
            if t >= end:
                break
            qa, qm, qb = (_brake_energy(t, stops), _brake_energy(t + 0.5 * h, stops),
                          _brake_energy(t + h, stops))
            if f0 is None:
                f0 = rates(qa, *y, fan_on)
            k2 = rates(qm, *(a + 0.5 * h * b for a, b in zip(y, f0)), fan_on)
            k3 = rates(qm, *(a + 0.5 * h * b for a, b in zip(y, k2)), fan_on)
            k4 = rates(qb, *(a + h * b for a, b in zip(y, k3)), fan_on)
            y1 = tuple(a + h / 6.0 * (b + 2.0 * c + 2.0 * d + g)
                       for a, b, c, d, g in zip(y, f0, k2, k3, k4))
            f1 = rates(qb, *y1, fan_on)
            t0s.append(t); hs.append(h); y0s.append(y); y1s.append(y1)
            f0s.append(f0); f1s.append(f1)
            y, f0 = y1, f1

    if not t0s:                                   # only time 0 was asked for
        return np.array([pack0]), np.array([wheel0])

    # Read off the output times with a cubic through each step's end values and slopes
    t0s, hs = np.array(t0s), np.array(hs)
    i = np.clip(np.searchsorted(t0s, times, side="right") - 1, 0, len(t0s) - 1)
    h = hs[i]
    x = (times - t0s[i]) / h
    y0, y1, f0, f1 = (np.array(a)[i, :2] for a in (y0s, y1s, f0s, f1s))
    x, h = x[:, None], h[:, None]
    out = ((1 + 2 * x) * (1 - x) ** 2 * y0 + x * (1 - x) ** 2 * h * f0
           + x * x * (3 - 2 * x) * y1 + x * x * (x - 1) * h * f1)
    energy_in = np.zeros_like(times)
    for start, joules, duration in stops:
        frac = np.clip((times - start) / duration, 0.0, 1.0)
        energy_in += joules * frac * (2.0 - frac)
    pack_c = _temperature((energy_in - out[:, 0]) / mass, table)
    return pack_c, out[:, 1]
