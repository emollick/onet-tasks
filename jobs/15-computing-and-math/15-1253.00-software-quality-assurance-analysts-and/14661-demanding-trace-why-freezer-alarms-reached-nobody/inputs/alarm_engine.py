"""KRS Monitor - alarm engine.

Takes batches from the gateways, stores them, and raises or clears alarms.
Alarm events go to the dispatcher over the local queue.
"""
import logging

import yaml

log = logging.getLogger("engine")

DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")


def unit_key(prefix, number):
    return f"{prefix}-{int(number):03d}"


def to_minutes(value):
    """Minutes since local midnight. Takes "HH:MM", or a bare hour such as 7."""
    if isinstance(value, int):
        return value * 60
    hours, minutes = str(value).split(":")
    return int(hours) * 60 + int(minutes)


def in_window(minute, start, end):
    if start <= end:
        return start <= minute < end
    return minute >= start or minute < end      # runs past midnight


class SiteConfig:
    def __init__(self, text):
        raw = yaml.safe_load(text)
        self.site = raw["site"]
        self.rev = raw["config_rev"]
        self.max_reading_age_s = raw["ingest"]["max_reading_age_s"]
        self.offline_after_min = raw["ingest"]["offline_after_min"]
        self.limits = raw["limits"]
        self.overrides = {
            unit_key(prefix, number): values
            for prefix, entries in raw["overrides"].items()
            for number, values in entries.items()
        }
        self.groups = {
            name: {
                "policy": g["policy"],
                "units": {unit_key(g["prefix"], n) for n in g["units"]},
            }
            for name, g in raw["groups"].items()
        }
        self.holds = [
            (h["unit"], h["day"], to_minutes(h["start"]), to_minutes(h["end"]))
            for h in raw["holds"]
        ]
        self.shifts = [
            (s["days"], to_minutes(s["start"]), to_minutes(s["end"]), s["contact"])
            for s in raw["oncall"]
        ]
        self.contacts = raw["contacts"]
        self.policies = raw["policies"]
        self.dispatch = raw["dispatch"]

    def limits_for(self, unit):
        limits = dict(self.limits[unit.split("-")[0]])
        limits.update(self.overrides.get(unit, {}))
        return limits

    def policy_for(self, unit):
        if unit.startswith("GW-"):
            return "critical_call"
        for group in self.groups.values():
            if unit in group["units"]:
                return group["policy"]
        return "default"

    def is_held(self, unit, when):
        minute = when.hour * 60 + when.minute
        return any(
            unit == u and DAYS[when.weekday()] == day and in_window(minute, start, end)
            for u, day, start, end in self.holds
        )


class AlarmEngine:
    def __init__(self, config, store, publish):
        self.store = store
        self.publish = publish
        self.state = {}         # (unit, kind) -> {"since", "open", "held"}
        self.last_seen = {}     # gateway -> time of last batch
        self.offline = set()
        self.reload(config)

    def reload(self, config):
        self.config = config
        log.info("config rev %s loaded for %s: overrides=%d holds=%d shifts=%d",
                 config.rev, config.site, len(config.overrides),
                 len(config.holds), len(config.shifts))
        for name, group in config.groups.items():
            log.info("group %s: %d units, policy %s",
                     name, len(group["units"]), group["policy"])

    # ---- readings ----------------------------------------------------------

    def ingest(self, gateway, reading_time, received_time, values):
        """One batch: every channel on one gateway at one reading time."""
        self.last_seen[gateway] = received_time
        if gateway in self.offline:
            self.offline.discard(gateway)
            log.info("%s back online", gateway)
            self.publish({"unit": gateway, "kind": "CLEAR", "was": "OFFLINE",
                          "at": received_time})

        age = (received_time - reading_time).total_seconds()
        late = age > self.config.max_reading_age_s
        self.store.save(gateway, reading_time, received_time, values, late)
        if late:
            return              # buffered history: keep it, do not page on it

        for unit, temp in values.items():
            if temp is None:
                continue
            limits = self.config.limits_for(unit)
            self._evaluate(unit, "HIGH", temp, temp > limits["high"],
                           temp <= limits["high"] - limits["hysteresis"],
                           limits, reading_time)
            if "low" in limits:
                self._evaluate(unit, "LOW", temp, temp < limits["low"],
                               temp >= limits["low"] + limits["hysteresis"],
                               limits, reading_time)

    def _evaluate(self, unit, kind, temp, over, recovered, limits, when):
        st = self.state.setdefault((unit, kind),
                                   {"since": None, "open": False, "held": False})
        if st["open"]:
            if recovered:
                st.update(since=None, open=False, held=False)
                log.info("%s %s cleared at %.1f", unit, kind, temp)
                self.publish({"unit": unit, "kind": "CLEAR", "was": kind, "at": when})
            return

        if not over:
            if st["since"] is not None:
                log.info("%s %s back in range at %.1f, no alarm", unit, kind, temp)
                st.update(since=None, held=False)
            return

        if st["since"] is None:
            st["since"] = when
            log.info("%s %s timing, %.1f", unit, kind, temp)

        if (when - st["since"]).total_seconds() < limits["dwell_min"] * 60:
            return
        if self.config.is_held(unit, when):
            if not st["held"]:
                log.info("%s %s on hold, maintenance window", unit, kind)
                st["held"] = True
            return

        st["open"] = True
        log.warning("%s %s ALARM %.1f, limit %.1f", unit, kind, temp,
                    limits["high"] if kind == "HIGH" else limits["low"])
        self.publish({"unit": unit, "kind": kind, "temp": temp,
                      "since": st["since"], "at": when})

    # ---- gateways ----------------------------------------------------------

    def check_gateways(self, now):
        """Runs once a minute."""
        for gateway, seen in self.last_seen.items():
            silent = (now - seen).total_seconds() / 60
            if silent >= self.config.offline_after_min and gateway not in self.offline:
                self.offline.add(gateway)
                log.warning("%s OFFLINE, nothing received for %d min", gateway, silent)
                self.publish({"unit": gateway, "kind": "OFFLINE", "temp": None,
                              "since": seen, "at": now})
