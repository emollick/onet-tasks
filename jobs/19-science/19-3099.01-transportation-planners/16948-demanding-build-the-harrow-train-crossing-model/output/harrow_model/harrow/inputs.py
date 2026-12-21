"""Reads scenarios.toml and the data workbooks, and checks them before anything runs."""
import copy
import os
import tomllib

import numpy as np
import pandas as pd

FT_PER_MILE = 5280.0
MPH = FT_PER_MILE / 3600.0          # ft/s in one mph
SOUTH_ZONES = 6


class InputError(Exception):
    """Something in the input file needs fixing. The message says what."""


# ---------------------------------------------------------------- scenario file
SCENARIO_KEYS = {
    "title", "table_column", "based_on", "run", "trains", "train_changes",
    "grow_trips", "wait_milepost", "wait_stop_short_ft", "closed_crossings",
    "overpass", "south_post", "railroad_changes", "traffic_changes",
    "ambulance_changes",
}
TRAIN_KEYS = {"per_day", "typical_ft", "low_ft", "high_ft", "eastbound_share"}


def _merge(base, over):
    out = copy.deepcopy(base)
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def _unknown(d, allowed, where):
    bad = sorted(set(d) - set(allowed))
    if bad:
        raise InputError(f"{where}: I don't know the setting(s) {bad}. "
                         f"Allowed here: {sorted(allowed)}")


def load_settings(path):
    if not os.path.exists(path):
        raise InputError(f"Input file not found: {path}")
    with open(path, "rb") as f:
        try:
            cfg = tomllib.load(f)
        except tomllib.TOMLDecodeError as e:
            raise InputError(f"{os.path.basename(path)} has a typing mistake: {e}. "
                             "Check quotes, commas and brackets near that line.")
    if "base_file" in cfg:
        base = load_raw(os.path.join(os.path.dirname(os.path.abspath(path)), cfg.pop("base_file")))
        for s in base["scenario"].values():      # only run what the new file lists
            s["run"] = False
        cfg = _merge(base, cfg)
        for k in cfg["scenario"]:
            if k not in base["scenario"]:
                cfg["scenario"][k].setdefault("run", True)
    for sec in ("run", "railroad", "traffic", "ambulance", "trains", "scenario"):
        if sec not in cfg:
            raise InputError(f"The [{sec}] section is missing from the input file.")
    return cfg


def load_raw(path):
    with open(path, "rb") as f:
        return tomllib.load(f)


def resolve_scenarios(cfg, crossings):
    """Apply based_on, fill in train tables, check values. Returns {key: dict}."""
    raw = cfg["scenario"]

    def build(key, seen=()):
        if key not in raw:
            raise InputError(f"based_on = \"{key}\": there is no scenario with that name.")
        if key in seen:
            raise InputError(f"Scenario {key}: based_on goes round in a circle.")
        s = raw[key]
        _unknown(s, SCENARIO_KEYS, f"scenario.{key}")
        if "based_on" in s:
            parent = build(s["based_on"], seen + (key,))
            for k in ("table_column", "run", "title"):
                parent.pop(k, None)
            s = _merge(parent, {k: v for k, v in s.items() if k != "based_on"})
        return copy.deepcopy(s)

    names = [c["street"] for c in crossings if c["in_town"]]
    out = {}
    for key in raw:
        s = build(key)
        if not s.get("run", True):
            continue
        w = f"scenario.{key}"
        s.setdefault("title", key)
        for k, d in dict(grow_trips=False, closed_crossings=[], overpass="none", south_post=False,
                         train_changes={}, railroad_changes={}, traffic_changes={},
                         ambulance_changes={}).items():
            s.setdefault(k, d)
        for k in ("trains", "wait_milepost", "wait_stop_short_ft"):
            if k not in s:
                raise InputError(f"{w}: {k} is missing.")
        if s["trains"] not in cfg["trains"]:
            raise InputError(f"{w}: trains = \"{s['trains']}\" is not one of {list(cfg['trains'])}.")
        tt = _merge(cfg["trains"][s["trains"]], s["train_changes"])
        for ty, r in tt.items():
            _unknown(r, TRAIN_KEYS, f"{w}, train type {ty}")
            miss = TRAIN_KEYS - set(r)
            if miss:
                raise InputError(f"{w}, train type {ty}: missing {sorted(miss)}")
            if not all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in r.values()):
                raise InputError(f"{w}, train type {ty}: every value must be a plain number (no quotes, no commas in 10,000).")
            if r["per_day"] < 0 or not 0 <= r["eastbound_share"] <= 1:
                raise InputError(f"{w}, train type {ty}: per_day must be 0 or more and eastbound_share 0 to 1.")
            if not 500 <= r["low_ft"] <= r["typical_ft"] <= r["high_ft"] <= 20000:
                raise InputError(f"{w}, train type {ty}: lengths must run low_ft <= typical_ft <= high_ft "
                                 "(between 500 and 20,000 ft). If you changed typical_ft, change the other two with it.")
        for d, lim in (("eastbound", "min_gap_eastbound_min"), ("westbound", "min_gap_westbound_min")):
            n = sum(r["per_day"] * (r["eastbound_share"] if d == "eastbound" else 1 - r["eastbound_share"])
                    for r in tt.values())
            if n * cfg["railroad"][lim] > 0.8 * 1440:
                raise InputError(f"{w}: {n:.0f} {d} trains a day will not fit on the line at the minimum spacing.")
        s["train_table"] = tt
        for c in s["closed_crossings"]:
            if c not in names:
                raise InputError(f"{w}: closed_crossings has \"{c}\". Use the street names {names}.")
        if s["overpass"] != "none" and s["overpass"] not in cfg.get("overpass", {}):
            raise InputError(f"{w}: overpass = \"{s['overpass']}\" is not one of {list(cfg.get('overpass', {}))} or \"none\".")
        op = None if s["overpass"] == "none" else cfg["overpass"][s["overpass"]]
        if op is None and len(set(s["closed_crossings"])) == len(names):
            raise InputError(f"{w}: every crossing is closed and there is no overpass, so nobody can get across.")
        for sec in ("railroad", "traffic", "ambulance"):
            _unknown(s[sec + "_changes"], cfg[sec], f"{w}.{sec}_changes")
            s[sec] = _merge(cfg[sec], s[sec + "_changes"])
        mp, cp = s["wait_milepost"], s["railroad"]["cp_harrow_mp"]
        if not 425.0 <= mp <= cp:
            raise InputError(f"{w}: wait_milepost must be between 425.0 and {cp} (mileposts go up to the west).")
        for c in crossings:
            stop = mp - s["wait_stop_short_ft"] / FT_PER_MILE
            if abs(stop - c["mp"]) * FT_PER_MILE < c["width"] / 2 + 10:
                raise InputError(f"{w}: wait_milepost {mp} would stop the head end in the {c['street']} crossing.")
        s["key"] = key
        out[key] = s
    if not out:
        raise InputError("No scenario has run = true.")
    return out


# ---------------------------------------------------------------- data workbooks
def load_crossings(data):
    d = pd.read_excel(os.path.join(data, "crossing_inventory.xlsx"), header=3)
    d = d[pd.to_numeric(d["Tracks"], errors="coerce").notna()]
    return [dict(street=r["Street"], mp=float(r["Milepost"]), width=float(r["Width along track, ft"]),
                 in_town=str(r["Inside city limits"]).strip().lower() == "yes")
            for _, r in d.iterrows()]


def load_network(data):
    f = os.path.join(data, "harrow_network.xlsx")
    links = pd.read_excel(f, sheet_name="Links")
    nodes = pd.read_excel(f, sheet_name="Nodes").set_index("node")
    links["sec"] = links.length_ft / (links.speed_mph * MPH)
    return nodes, links


def load_trips(data):
    f = os.path.join(data, "cross_track_trips.xlsx")
    t = pd.read_excel(f, sheet_name="Trips 2026", header=None)
    g = pd.read_excel(f, sheet_name="Growth to 2040", header=None)
    c = pd.read_excel(f, sheet_name="Crossing counts", header=None)
    p = pd.read_excel(f, sheet_name="Plate survey", header=None)
    south = [str(x) for x in t.iloc[3, 2:8]]
    out = dict(
        south_zones=south, south_nodes=[int(x) for x in t.iloc[4, 2:8]],
        north_zones=[str(x) for x in t.iloc[5:13, 0]], north_nodes=[int(x) for x in t.iloc[5:13, 1]],
        trips=t.iloc[5:13, 2:8].astype(float).to_numpy(),
        growth=g.iloc[3:9, 1].astype(float).to_numpy(),
        count_names=[str(x) for x in c.iloc[2, 1:6]],
        counts=c.iloc[3:27, 1:6].astype(float).to_numpy(),
        trucks=c.iloc[28, 1:6].astype(float).to_numpy() / 100.0,
        plates=p.iloc[3:9, 1:6].astype(float).to_numpy())
    if [str(x) for x in g.iloc[3:9, 0]] != south or [str(x) for x in p.iloc[3:9, 0]] != south:
        raise InputError("cross_track_trips.xlsx: the south zones are not in the same order on every sheet.")
    return out


def load_calls(data):
    e = pd.read_csv(os.path.join(data, "ems_cad_extract_fy2026.csv"),
                    parse_dates=["dispatched", "en_route", "on_scene", "depart_scene", "at_hospital"])
    sec = lambda s: s.dt.total_seconds()
    e["clock"] = e.dispatched.dt.hour * 3600 + e.dispatched.dt.minute * 60 + e.dispatched.dt.second
    e["turnout"] = sec(e.en_route - e.dispatched)
    e["run"] = sec(e.on_scene - e.en_route)
    e["response"] = sec(e.on_scene - e.dispatched)
    e["scene"] = sec(e.depart_scene - e.on_scene)
    e["back"] = sec(e.at_hospital - e.depart_scene)
    return e


def load_train_log(data):
    t = pd.read_csv(os.path.join(data, "pprr_train_log_20260831-20260927.csv"),
                    parse_dates=["det_mp42750_head_time", "det_mp43238_head_time"])
    t0 = pd.Timestamp("2026-08-31")
    t["east"] = (t.det_mp42750_head_time - t0).dt.total_seconds()
    t["west"] = (t.det_mp43238_head_time - t0).dt.total_seconds()
    return t


def load_gate_log(data):
    g = pd.read_csv(os.path.join(data, "gate_monitor_log.csv"), parse_dates=["gates_down", "gates_up"])
    t0 = pd.Timestamp("2026-08-31")
    g["down"] = (g.gates_down - t0).dt.total_seconds()
    g["up"] = (g.gates_up - t0).dt.total_seconds()
    return g
