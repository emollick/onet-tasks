"""
deployment.py - Rev D cell in the OBN-4 clock module: cabinet, burn-in, SOP-118 housing steps,
21 powered days in the housing, then launch sync (t = 0) to recovery sync.
"""
from dataclasses import dataclass, field
import numpy as np
from cellgas import AIR, BETA, MBAR, NU0, TRACER_HE, Cell, residual_peak
from ageing import NAMES, functions

ROOM_MBAR = 1013.0


@dataclass
class Housing:
    """SOP-118 Rev G as written; purges = extra evacuate/refill cycles with dry nitrogen after step 4.6."""
    p_evac: float = 50.0          # mbar, battery limit
    p_tracer: float = 1100.0
    p_n2: float = 1050.0
    tracer_he: float = TRACER_HE
    soak_h: float = 5.0           # 4 h hold + sniff + the fill before and the pump-down after it
    soaks: int = 1                # 3 = two reworks, the most SOP-118 step 4.4 allows
    purges: int = 0
    cycle_h: float = 1.25         # 75 min per pump-down and refill
    he_extra: float = 0.0         # Torr, added helium (outgassing of housing parts), sealed state

    def he_soak(self):            # Torr
        return (self.p_tracer - self.p_evac) * self.tracer_he * MBAR

    def he_after_refill(self, k):
        """Helium (Torr) after k evacuate/nitrogen-refill cycles (k = 1 is SOP-118 Rev G)."""
        p = self.he_soak() * self.p_evac / self.p_tracer
        return p * (self.p_evac / self.p_n2) ** (k - 1)


@dataclass
class Build:
    name: str
    glass: str                    # BF or AS
    burn: tuple                   # ((days, T_C), ...) in room air
    wait: float = 1.0             # days at 80 C in room air between burn-in and housing seal
    cabinet: float = 10.0
    housed: float = 21.0          # days from housing seal to launch sync
    deploy: float = 395.0
    Top: float = 80.0
    L: float = 0.30
    depth: float = 1.00
    fill: float = 75.0
    housing: Housing = field(default_factory=Housing)

    def phases(self, gas, n2_frac):
        h, air = self.housing, AIR[gas]
        seq = [(self.cabinet, 21.0, air)] + [(d, T, air) for d, T in self.burn]
        if self.wait > 0:
            seq.append((self.wait, self.Top, air))
        he = gas == "He"
        seq.append((h.soaks * h.soak_h / 24, self.Top, h.he_soak() if he else air * h.p_evac / ROOM_MBAR))
        used = 0.0
        for k in range(1, h.purges + 1):
            seq.append((h.cycle_h / 24, self.Top, h.he_after_refill(k) if he else 0.0))
            used += h.cycle_h / 24
        final = (h.he_after_refill(h.purges + 1) + h.he_extra + n2_frac * air) if he else 0.0
        seq.append((self.housed - used + self.deploy, self.Top, final))
        t = self.deploy - sum(s[0] for s in seq)
        out = []
        for d, T, P in seq:
            out.append((t, t + d, T, P))
            t += d
        return out


DEPLOY_L0 = 0.30


def simulate(build, p, t=None, geometry="1d", beta=BETA):
    """Returns dict with t (days from launch sync), fractional changes y_He, y_Ne, y since launch sync,
    time error and residual (ms)."""
    if t is None:
        t = np.linspace(0, build.deploy, int(round(build.deploy)) + 1)
    cell = Cell(build.L, build.L, build.depth, DEPLOY_L0, geometry)
    n2 = max(0.0, p[NAMES.index("N2 He, fraction of air")])
    out = {"t": t}
    for gas in ("He", "Ne"):
        D, S = functions(p, build.glass, gas)
        n0 = build.fill if gas == "Ne" else 0.0
        n = cell.run(build.phases(gas, n2), n0, D, S, t, half=0)
        out["n_" + gas] = n
        out["y_" + gas] = beta[gas] * (n - np.interp(0, t, n)) / NU0
    out["y"] = out["y_He"] + out["y_Ne"]
    m = t >= 0
    x, r = residual_peak(t[m], out["y"][m])
    out["x_ms"], out["r_ms"] = np.zeros_like(t), np.zeros_like(t)
    out["x_ms"][m], out["r_ms"][m] = x, r
    out["peak"] = float(abs(r).max())
    for g in ("He", "Ne"):
        out["peak_" + g] = float(abs(residual_peak(t[m], out["y_" + g][m])[1]).max())
    return out


BUILDS = {
    "A": Build("A", "BF", ((60.0, 80.0),)),
    "B": Build("B", "BF", ((30.0, 110.0), (2.0, 80.0))),
    "C": Build("C", "AS", ((14.0, 80.0),)),
}
LAST_WAIT = {"A": 15.0, "B": 43.0, "C": 15.0}   # last housing sealed 18 August
