"""Cars and trucks: who uses which crossing, and how long they sit at the gates."""
import numpy as np

STEP = 10.0          # seconds per step in the queue calculation


def route_shares(od_sec, wait, theta):
    """Share of each zone pair using each crossing (logit on running time + average gate wait)."""
    u = -theta * (od_sec + wait)
    u -= u.max(axis=2, keepdims=True)
    p = np.exp(u)
    return p / p.sum(axis=2, keepdims=True)


def shut_fraction(down, up, t0, n):
    """Fraction of each STEP, from t0, that the gates are down."""
    edges = t0 + STEP * np.arange(n + 1)
    if len(down) == 0:
        return np.zeros(n)
    cum = np.r_[0.0, np.cumsum(up - down)]
    i = np.searchsorted(down, edges, side="right")
    done = cum[i] - np.where(i > 0, np.maximum(up[np.maximum(i - 1, 0)] - edges, 0), 0)
    return np.diff(done) / STEP


def queue_hours(shut, vol_hour_dir, sat):
    """Vehicle-hours per direction held at the gates, including the time the line takes to clear.

    shut: gates-down fraction per step, starting at midnight. vol_hour_dir: 24 hourly volumes, one way.
    Vehicles arrive evenly within the hour and leave at the saturation flow while gates are up.
    """
    steps_h = int(3600 / STEP)
    arr = np.tile(np.repeat(vol_hour_dir / steps_h, steps_h), len(shut) // (24 * steps_h) + 1)[:len(shut)]
    cap = sat / steps_h * (1 - shut)
    c = np.cumsum(arr - cap)
    q = c - np.minimum(np.minimum.accumulate(c), 0.0)
    return float(q.sum() * STEP / 3600.0)


class GateWaits:
    """Average gate wait per vehicle at each crossing as volumes change."""

    def __init__(self, gates, names, gated, days, block=28):
        self.names, self.gated, self.days = names, gated, days
        n = int(86400 / STEP)
        self.blocks = []
        for b in range(0, days, block):
            m = min(block, days - b)
            self.blocks.append({k: shut_fraction(gates[k]["down"], gates[k]["up"], b * 86400.0, n * m)
                                for k in names if gated[k]})
            self.blocks[-1]["days"] = m

    def hours_per_day(self, name, vol_day, profile, sat, blocks=None):
        if not self.gated[name]:
            return 0.0
        use = self.blocks if blocks is None else self.blocks[:blocks]
        h = [2 * queue_hours(b[name], vol_day / 2 * profile, sat) for b in use]
        return sum(h) / sum(b["days"] for b in use)

    def by_block(self, name, vol_day, profile, sat):
        if not self.gated[name]:
            return np.zeros(len(self.blocks))
        return np.array([2 * queue_hours(b[name], vol_day / 2 * profile, sat) / b["days"] for b in self.blocks])


def sat_flow(tr, street, trucks):
    """Vehicles an hour that can leave the stop line: trucks count as more than one car."""
    p = trucks.get(street, 0.0)
    return tr["discharge_cars_per_hour"] / (1 + p * (tr["cars_per_truck"] - 1))


def assign(od_sec, trips, waits, profile, tr, trucks, rounds=8):
    """Iterate between route choice and gate waits until they agree."""
    names = waits.names
    w = np.zeros(len(names))
    for r in range(rounds):
        p = route_shares(od_sec, tr["drivers_allow_for_waits"] * w, tr["route_choice_per_second"])
        vol = (trips[:, :, None] * p).sum((0, 1))
        new = np.array([waits.hours_per_day(nm, v, profile, sat_flow(tr, nm, trucks), blocks=13) * 3600 / max(v, 1e-9)
                        for nm, v in zip(names, vol)])
        if r > 0 and np.abs(new - w).max() < 0.05:
            break
        w = new if r == 0 else 0.3 * w + 0.7 * new
    return p, vol, w
