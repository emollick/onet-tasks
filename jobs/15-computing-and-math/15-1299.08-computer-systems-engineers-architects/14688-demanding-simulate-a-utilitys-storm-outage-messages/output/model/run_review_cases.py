#!/usr/bin/env python3
"""
Repeats the runs behind the storm readiness report: July 29, 2025, then the five review cases under each
combination of settings in SETS. Writes runs.csv, windows.csv and substations.csv to the --out folder.

  python run_review_cases.py --data FOLDER_WITH_STORM_WORKBOOKS --out results --seeds 5

About 20 to 30 minutes for everything at 5 seeds. Use --sets "Today" "Recommended" for just those two.
"""
import argparse, csv, os, time
from outage_path_model import load_params, load_incidents, make_messages, simulate, score

# case: (storm sheet, nodes out, site)
CASES = {1: ("Level 3", 0, "Milwaukee"), 2: ("Level 4", 0, "Milwaukee"), 3: ("Level 4", 1, "Milwaukee"),
         4: ("Level 3", 0, "Appleton"), 5: ("Level 4", 0, "Appleton")}
# name: (workers per node, key, acknowledgement timeout s, forward rate a second)
SETS = {
    "Today": (6, "substation", 120, 90),
    "Recommended": (12, "feeder", 480, 120),
    # one change at a time
    "Only 12 workers": (12, "substation", 120, 90),
    "Only rate 150": (6, "substation", 120, 150),
    "12 workers and rate 150": (12, "substation", 120, 150),
    "Only feeder key": (6, "feeder", 120, 90),
    "Only rate 120": (6, "substation", 120, 120),
    "Only timeout 480 s": (6, "substation", 480, 90),
    # the recommended set with one part put back to today's value
    "Set without feeder key": (12, "substation", 480, 120),
    "Set without 12 workers": (6, "feeder", 480, 120),
    "Set without timeout 480 s": (12, "feeder", 120, 120),
    "Set without rate 120": (12, "feeder", 480, 90),
    # near alternatives
    "Feeder key and rate 120": (6, "feeder", 120, 120),
    "Set with 9 workers": (9, "feeder", 480, 120),
    "Set with rate 150": (12, "feeder", 480, 150),
}


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--data", required=True, help="folder with the two storm workbooks")
    a.add_argument("--out", default="results")
    a.add_argument("--seeds", type=int, default=5)
    a.add_argument("--sets", nargs="*", help="only these sets")
    v = a.parse_args()
    os.makedirs(v.out, exist_ok=True)
    p = load_params()
    plan = os.path.join(v.data, "planning_storms_2026.xlsx")
    july = load_incidents(os.path.join(v.data, "storm_2025-07-29_operations.xlsx"), "Incidents")
    storms = {s: load_incidents(plan, s) for s in ("Level 3", "Level 4")}
    runs, wins, subs = [], [], []

    def keep(name, case, seed, W, K, T, R, out, site, msgs, r):
        s = score(msgs, r)
        head = dict(set=name, case=case, seed=seed)
        for d in s.pop("windows"):
            wins.append({**head, **d})
        for d in s.pop("substations"):
            subs.append({**head, **d})
        runs.append({**head, "workers_per_node": W, "key": K, "timeout_s": T, "rate_per_s": R, "nodes_out": out,
                     "site": site, **s})

    t0 = time.time()
    for seed in range(1, v.seeds + 1):
        if not v.sets:
            m = make_messages(july, p, seed)
            keep("As run July 2025", "July 2025", seed, 4, "substation", 120, 90, 0, "Milwaukee", m,
                 simulate(m, p, workers=4))
        for level in ("Level 3", "Level 4"):
            m = make_messages(storms[level], p, seed)
            for name, (W, K, T, R) in SETS.items():
                if v.sets and name not in v.sets:
                    continue
                for c, (lv, out, site) in CASES.items():
                    if lv == level:
                        r = simulate(m, p, workers=W, key=K, timeout=T, rate=R, nodes_out=out, site=site, seed=seed)
                        keep(name, c, seed, W, K, T, R, out, site, m, r)
        print(f"seed {seed} done, {time.time() - t0:.0f} s", flush=True)
        for fn, rows in (("runs", runs), ("windows", wins), ("substations", subs)):
            with open(os.path.join(v.out, fn + ".csv"), "w", newline="") as f:
                w = csv.DictWriter(f, list(rows[0]))
                w.writeheader()
                w.writerows(rows)


if __name__ == "__main__":
    main()
