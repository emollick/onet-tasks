"""Harrow Crossings model. Run with:   python run_model.py

Optional:   python run_model.py my_file.toml      use a different input file
            python run_model.py --quick           fewer days, for a first look
"""
import argparse
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from harrow import inputs, match, model, report          # noqa: E402


def main():
    ap = argparse.ArgumentParser(description="Harrow Crossings model")
    ap.add_argument("file", nargs="?", default=os.path.join(HERE, "scenarios.toml"), help="input file")
    ap.add_argument("--quick", action="store_true", help="112 days and 20 repeats instead of the full run")
    a = ap.parse_args()
    t0 = time.time()
    d = os.path.join(HERE, "data")
    cfg = inputs.load_settings(a.file)
    if a.quick:
        cfg["run"].update(days=112, repeats=20)
    if int(cfg["run"]["days"]) < 28 or int(cfg["run"]["repeats"]) < 1:
        raise inputs.InputError("[run]: days must be at least 28 and repeats at least 1.")
    cross = inputs.load_crossings(d)
    scen = inputs.resolve_scenarios(cfg, cross)
    nodes, links = inputs.load_network(d)
    calls = inputs.load_calls(d)
    data = model.Data(cross, nodes, links, inputs.load_trips(d), calls)

    name = os.path.splitext(os.path.basename(a.file))[0]
    out = os.path.join(HERE, "results" if name == "scenarios" else f"results_{name}")
    os.makedirs(out, exist_ok=True)
    files = [os.path.join(out, "results_table.xlsx"), os.path.join(out, "details.xlsx"),
             os.path.join(out, "other_runs_table.xlsx")]
    for f in files:                       # find out now, not at the end, if Excel has the file open
        if os.path.exists(f):
            try:
                open(f, "r+b").close()
            except PermissionError:
                raise inputs.InputError(f"{f} is open in Excel. Close it and run again.")

    print(f"{len(scen)} scenarios, {cfg['run']['days']} days each")
    results, ref = {}, {}
    if "no_build" in cfg["scenario"] and "no_build" not in scen:      # still needed to measure extra driving against
        only = {**cfg, "scenario": {k: {**v, "run": k == "no_build"} for k, v in cfg["scenario"].items()}}
        nb = inputs.resolve_scenarios(only, cross)["no_build"]
        ref["own"] = model.run_scenario(nb, data, cfg)["_own"]
    order = sorted(scen, key=lambda k: k != "no_build")          # no_build first: others are compared with it
    for k in order:
        s = scen[k]
        r = model.run_scenario(s, data, cfg, ref.get("own"))
        if k == "no_build":
            ref["own"] = r["_own"]
        results[k] = r
        print(f"  {s['title'][:52]:52s} no way across {r['no way across']:5.1f} min/day | waiting {r['vehicle-hours waiting']:4.0f} veh-h"
              f" | in 8 min {100 * r['scene share']:.1f}% | to ER 90th pct {r['ER p90']:.1f} min")
    results = {k: results[k] for k in scen}

    rows = None
    if "today" in scen:
        log = inputs.load_train_log(d)
        rep = model.replay_log(scen["today"], data, log)
        rows = match.match(results["today"], data, cfg, inputs.load_gate_log(d), log, calls, rep)
    blank = os.path.join(d, "results_table_blank.xlsx")
    has = [k for k in scen if "table_column" in scen[k]]
    if has:
        report.committee_table(files[0], blank, results, scen, data)
    if len(has) < len(scen):
        report.committee_table(files[2], blank, results, scen, data, committee=False)
    report.details(files[1], results, scen, rows)
    print(f"Done in {time.time() - t0:.0f} seconds. Open:")
    for f, use in zip(files, (bool(has), True, len(has) < len(scen))):
        if use:
            print("  ", f)
    return results, scen, rows


if __name__ == "__main__":
    try:
        main()
    except inputs.InputError as e:
        sys.exit(f"\nSTOPPED. {e}\n")
