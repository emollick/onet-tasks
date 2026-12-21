"""Ambulance runs, following the rules in A. Owens's letter of October 8, 2026."""
import bisect
from collections import defaultdict

import numpy as np


class Crew:
    """One scenario's streets and gates, as a crew meets them."""

    def __init__(self, streets, gates, amb):
        self.st, self.amb = streets, amb
        self.gate = {}
        for k in streets.names:
            if streets.cross[k]["gated"]:
                g = gates[k]
                o = np.argsort(g["stand0"])
                self.gate[k] = (g["down"].tolist(), g["up"].tolist(),
                                g["stand0"][o].tolist(), g["stand1"][o].tolist())

    def shut_until(self, k, t):
        """When the gates now down at k will come up, or None if they are up now."""
        if k not in self.gate:
            return None
        d, u, _, _ = self.gate[k]
        i = bisect.bisect_right(d, t) - 1
        return u[i] if i >= 0 and u[i] > t else None

    def standing_from(self, k, t, until):
        """When a train on crossing k is first standing still between t and until, or None."""
        _, _, a, b = self.gate[k]
        i = max(bisect.bisect_right(a, t) - 3, 0)
        while i < len(a) and a[i] < until:
            if b[i] > t:
                return max(a[i], t)
            i += 1
        return None

    def first_choice(self, origin, dest, north_to_south):
        """Quickest street route with no thought of trains, and Owens's overpass rule."""
        a, b = ("n", "s") if north_to_south else ("s", "n")
        best, over = None, None
        for k, x in self.st.cross.items():
            t = self.st.sec[x[a]][origin] + x["sec"] + self.st.sec[x[b]][dest]
            if best is None or t < best[0]:
                best = (t, k)
            if not x["gated"]:
                over = (t, k)
        if over and over[0] < best[0] + self.amb["overpass_worth_s"]:
            return over[1]
        return best[1]

    def run(self, t, origin, dest, north_to_south, pace):
        """Arrival time at dest for a crew rolling at t. Returns (arrival, seconds lost, turned?, met train?)."""
        a, b = ("n", "s") if north_to_south else ("s", "n")
        cross, sec = self.st.cross, self.st.sec
        k = self.first_choice(origin, dest, north_to_south)
        free = t + pace * (sec[cross[k][a]][origin] + cross[k]["sec"] + sec[cross[k][b]][dest])
        t += pace * sec[cross[k][a]][origin]
        turned = met = False
        while True:
            x = cross[k]
            up = self.shut_until(k, t)
            if up is None:
                t += pace * (x["sec"] + sec[x[b]][dest])
                return t, t - free, turned, met
            met = True
            s = self.standing_from(k, t, up)
            if s is None:                      # moving train: sit and wait for it
                t = up
                continue
            t, turned = s, True                # standing, or it stopped on them: turn around
            while True:
                clear = [m for m in cross if (m not in self.gate or self.shut_until(m, t) is None)]
                if clear:
                    break
                t = min(self.shut_until(m, t) for m in self.gate)      # nothing clear: sit tight
            m = min(clear, key=lambda c: self.st.side_path(x[a], cross[c][a]) + cross[c]["sec"]
                    + sec[cross[c][b]][dest])
            if m != k:
                t += self.amb["turn_around_s"] + pace * self.st.side_path(x[a], cross[m][a])
            k = m


def draw_calls(calls, amb, days, repeats, seed):
    """Put every real call on `repeats` random simulated days, with its own luck. Same seed, same luck."""
    rng = np.random.default_rng(seed)
    n = len(calls)
    day = rng.integers(1, max(days - 1, 2), (n, repeats))
    ln = lambda m, s, size: np.exp(np.log(m) + s * rng.standard_normal(size))
    size = (n, repeats)
    return dict(
        day=day,
        turnout=amb["turnout_min_s"] + ln(amb["turnout_typical_s"] - amb["turnout_min_s"], amb["turnout_spread"], size),
        pace_out=ln(1, amb["pace_spread"], size), pace_back=ln(1, amb["pace_spread"], size),
        park_out=np.maximum(amb["arrive_scene_s"] + amb["arrive_scene_sd_s"] * rng.standard_normal(size), 5),
        park_back=np.maximum(amb["arrive_er_s"] + amb["arrive_er_sd_s"] * rng.standard_normal(size), 5),
        scene=rng.choice(calls.scene.dropna().to_numpy(), size))


def simulate(calls, luck, crew, post, amb):
    """Both legs for every call and repeat. Seconds."""
    base, station = amb["hospital_node"], amb["post_node"]
    h0, h1 = amb["post_hours"]
    n, m = luck["day"].shape
    out = defaultdict(lambda: np.full((n, m), np.nan))
    node = calls.node.astype(int).tolist()
    clock = calls.clock.tolist()
    transport = (calls.disposition == "TRANSPORT").tolist()
    out_pace = [amb["pace_out_lights"] if p < 3 else amb["pace_out_priority3"] for p in calls.priority]
    back_pace = [amb["pace_back_lights"] if p < 3 else amb["pace_back_priority3"] for p in calls.priority]
    for i in range(n):
        dest = node[i]
        from_post = post and h0 * 3600 <= clock[i] < h1 * 3600
        for j in range(m):
            t0 = float(luck["day"][i, j]) * 86400 + clock[i]
            t = t0 + luck["turnout"][i, j]
            pace = out_pace[i] * luck["pace_out"][i, j]
            if from_post:
                t += pace * crew.st.side_path(station, dest)
                lost = turned = met = 0
            else:
                t, lost, turned, met = crew.run(t, base, dest, True, pace)
            t += luck["park_out"][i, j]
            out["response"][i, j] = t - t0
            out["lost_out"][i, j] = lost
            out["met_out"][i, j] = met
            out["turned_out"][i, j] = turned
            if transport[i]:
                t1 = t + luck["scene"][i, j]
                t2, lost, turned, met = crew.run(t1, dest, base, False, back_pace[i] * luck["pace_back"][i, j])
                t2 += luck["park_back"][i, j]
                out["back"][i, j] = t2 - t1
                out["lost_back"][i, j] = lost
                out["met_back"][i, j] = met
    return dict(out)
