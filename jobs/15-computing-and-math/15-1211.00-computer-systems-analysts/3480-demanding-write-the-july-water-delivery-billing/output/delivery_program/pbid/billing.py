"""Water for each run and what to charge. Follows the Water Delivery Rules, Article 7."""
import csv
import datetime as dt

from .common import (CFS_HOURS_TO_AF, CORRECTED, ESTIMATED, POSTED, QUARTER, SETTINGS, Stop, hm,
                     read_csv, rounded)

FIXES = [("clock was wrong", "the logger's clock was wrong, so the times were put right"),
         ("painted gauge", "the logger had drifted off the painted gauge, so it was moved to the gauge"),
         (" ft: ", "an adjustment in the settings was applied")]
FULL = QUARTER.total_seconds() / 3600


def share_water(sm):
    """Split each quarter hour's water between the runs open in it and 'no run open'."""
    for run in {id(r): r for _, _, r in sm.spells}.values():
        run.af = run.est_hours = run.order_af = run.fixed_hours = 0.0
        run.why, run.fixed = {}, []
    sm.no_run = {}
    stamps = sm.stamps
    for i, t in enumerate(stamps):
        r = sm.r[t]
        water = r.flow * FULL * CFS_HOURS_TO_AF
        a0 = t - QUARTER
        open_for = [(run, (min(b, t) - max(a, a0)) / QUARTER) for a, b, run in sm.spells if b > a0 and a < t]
        open_for = [(run, part) for run, part in open_for if part > 0]
        covered = sum(p for _, p in open_for)
        give = 1.0
        if open_for and covered < 0.999:
            # Gate moved inside the quarter hour. The water is the run's, unless the lateral
            # was also running on the side when no run was open (a gate left open).
            closing = any(a0 < b < t for a, b, _ in sm.spells)
            j = i + 1 if closing else i - 1
            beside = sm.r[stamps[j]].flow if 0 <= j < len(stamps) else 0
            if r.ok and beside >= 0.5 * r.flow:
                give = covered
        for run, part in open_for:
            run.af += water * give * part / covered
            if r.status == ESTIMATED:
                run.est_hours += part * FULL
                key = r.source
                run.why[key] = run.why.get(key, 0) + part * FULL
            elif r.status == CORRECTED:
                run.fixed_hours += part * FULL
                for words, short in FIXES:
                    if short not in run.fixed and any(words in x for x in r.reasons):
                        run.fixed.append(short)
            if r.from_order:
                run.order_af += water * give * part / covered
        rest = water * (1 - give if open_for else 1)
        if rest > 0:
            sm.no_run[t] = rest


def report_no_run(sm, first, last):
    from .levels import blocks
    small, pieces = 0.0, 0
    for a, b in blocks([t for t in sm.no_run if first < t <= last]):
        ts = sm.stamps[sm.stamps.index(a):sm.stamps.index(b) + 1]
        af = sum(sm.no_run[t] for t in ts)
        if af < sm.s.no_run_af:
            small, pieces = small + af, pieces + 1
            continue
        notes = [v for v in sm.visits if v.remark and v.event == "NOTE" and a - QUARTER <= v.when <= b]
        prior = [run for x, y, run in sm.spells if y <= a and a - y <= dt.timedelta(minutes=30)]
        sm.exc.add(sm.n, a - QUARTER, b,
                   f"{rounded(af):.2f} AF went down the lateral with no run open."
                   + (f" It followed {prior[-1].order} ({prior[-1].name})." if prior else "")
                   + (" Gate log: " + "; ".join(f"\"{v.remark}\"" for v in notes) + "." if notes else ""),
                   "Not charged to anybody (Rules 7.8). It is in the Daily sheet.", "Bobby")
    sm.small_water, sm.small_pieces = small, pieces


def report_small_water(stations, s, exc):
    """Short drains after gates close: one line for the lot, so the Exceptions list stays readable."""
    bits = [(n, sm.small_water) for n, sm in sorted(stations.items()) if rounded(sm.small_water) > 0]
    if bits:
        exc.add("all", None, None,
                f"{rounded(sum(b for _, b in bits)):.2f} AF in all ran past with no run open in "
                f"{sum(sm.small_pieces for sm in stations.values())} short spells of less than {s.no_run_af:g} AF, mostly "
                "ditches draining after a gate closes. By station: " + ", ".join(f"{n}: {b:.2f}" for n, b in bits) + ".",
                "Not charged to anybody (Rules 7.8). It is in the Daily sheet.", "Bobby: for information")


def report_dry_runs(sm, first, last):
    """The gate log says open, the logger says dry."""
    for a, b, run in sm.spells:
        dry = [t for t in sm.stamps if a + 2 * QUARTER < t <= b and first < t <= last and sm.r[t].ok
               and sm.r[t].ha < sm.s.min_head]
        if len(dry) >= 4:
            sm.exc.add(sm.n, dry[0] - QUARTER, dry[-1],
                       f"{run.order} ({run.name}) is open in the gate log but the logger shows the lateral dry for "
                       f"{len(dry) / 4:g} hours of it.",
                       "Went by the gate log for the hours (Rules 7.2) and the logger for the water.",
                       "Front desk: check the ON and OFF times against the paper book, then run again", True)


def bill(run, s):
    """Rules 7.3 to 7.6. Comparisons use the rounded volumes."""
    run.ordered_af = rounded(run.rate / s.mi_per_cfs * run.hours * CFS_HOURS_TO_AF)
    run.delivered_af = rounded(run.af)
    run.avg_mi = run.af / CFS_HOURS_TO_AF / run.hours * s.mi_per_cfs
    run.percent = 100 * (run.delivered_af - run.ordered_af) / run.ordered_af if run.ordered_af else 0.0
    if run.est_hours > s.estimated_run / 100 * run.hours + 1e-9:
        run.billed_on, run.billed_af = "ESTIMATE", min(run.delivered_af, run.ordered_af)
    elif abs(run.delivered_af - run.ordered_af) <= s.order_band / 100 * run.ordered_af + 1e-9:
        run.billed_on, run.billed_af = "ORDER", run.ordered_af
    else:
        run.billed_on, run.billed_af = "DELIVERED", run.delivered_af


SOURCES = {"logger": "a straight line between good readings", "gauge": "the zanjeros' painted gauge readings",
           "held": "the last good level until the gate was moved", "order": "the ordered rate, which is not a measurement",
           "current meter": "the zanjeros' current meter readings", "table end": "the last row of the flume table",
           "by hand": "a flow entered by hand in the settings", "closed": "no flow"}


def explain(run, s):
    """What Yolanda can say at the counter."""
    d, o = run.delivered_af, run.ordered_af
    text = f"Ordered {run.rate:g} miner's inches for {run.hours:.4g} hours is {o:.2f} AF. "
    way = "more" if d > o else "less"
    if run.billed_on == "ESTIMATE":
        text += (f"No valid measurement for {run.est_hours:.4g} of the hours ({100 * run.est_hours / run.hours:.0f}%), so this "
                 "is an estimated delivery. Those hours come from "
                 + " and ".join(SOURCES[k] for k in sorted(run.why, key=lambda k: -run.why[k])) +
                 f". Estimate {d:.2f} AF. Billed the smaller of the two (Rules 7.5). The statement must say estimated.")
    elif run.billed_on == "ORDER":
        text += (f"The station measured {d:.2f} AF, " + ("the same" if d == o else f"{abs(run.percent):.1f}% {way}")
                 + f". That is within {s.order_band:g}%, so the order is billed (Rules 7.4).")
    else:
        text += (f"The station measured {d:.2f} AF, {abs(run.percent):.1f}% {way}. That is outside {s.order_band:g}%, so the "
                 "water delivered is billed (Rules 7.4).")
    if run.billed_on != "ESTIMATE" and run.est_hours:
        text += (f" {run.est_hours:.3g} hours had no reading and were filled in from "
                 + " and ".join(SOURCES[k] for k in run.why) + f", under the {s.estimated_run:g}% limit.")
    if run.fixed_hours:
        text += f" {run.fixed_hours:.4g} hours were corrected: {' and '.join(run.fixed)}."
    return text


KEEP = ["work_order", "account", "hours", "ordered_af", "delivered_af", "hours_estimated", "billed_af", "billed_on"]


def posted_row(r):
    return dict(work_order=r.order, account=str(r.account), hours=f"{r.hours:.2f}", ordered_af=f"{r.ordered_af:.2f}",
                delivered_af=f"{r.delivered_af:.2f}", hours_estimated=f"{r.est_hours:.2f}",
                billed_af=f"{r.billed_af:.2f}", billed_on=r.billed_on)


def hold_posted(runs, month, exc):
    """Once a month is posted its billed numbers stay put unless a change is written down."""
    path = POSTED / f"Posted_{month}.csv"
    if not path.exists():
        return False
    allowed = {r["work_order"]: r for r in read_csv(SETTINGS / "posted_changes.csv") if r["month"] == month}
    old = {r["work_order"]: r for r in read_csv(path)}
    names = dict(hours="hours", ordered_af="ordered AF", delivered_af="delivered AF", hours_estimated="hours estimated",
                 account="account")
    for r in runs:
        was, now = old.pop(r.order, None), posted_row(r)
        ok = allowed.get(r.order)
        if was is None:
            exc.add(r.station, r.on, r.off, f"{r.order} ({r.name}) was not there when {month} was posted.",
                    f"It is in Runs and Accounts now at {now['billed_af']} AF.", "Yolanda: decide whether to bill it", True)
            continue
        if was["billed_af"] == now["billed_af"] and was["billed_on"] == now["billed_on"] and was["account"] == now["account"]:
            continue
        moved = "; ".join(f"{names[k]} {was[k]} then, {now[k]} now" for k in names if was[k] != now[k]) or "the rule used"
        if ok:
            exc.add(r.station, r.on, r.off, f"{r.order} ({r.name}) was posted at {was['billed_af']} AF and is now "
                    f"{now['billed_af']} AF. What moved: {moved}.",
                    f"Used the new number: {ok['reason']} (approved by {ok['approved_by']}).",
                    "Yolanda: credit or re-bill under Article 9")
            r.change = f" Posted at {was['billed_af']} AF; changed because: {ok['reason']}."
            continue
        exc.add(r.station, r.on, r.off, f"{r.order} ({r.name}) was posted at {was['billed_af']} AF. The files and settings "
                f"now give {now['billed_af']} AF. What moved: {moved}.",
                "Kept the posted number.", "Yolanda: if the new one is right, add a line to settings/posted_changes.csv "
                "and run again", True)
        r.billed_af, r.billed_on = float(was["billed_af"]), was["billed_on"]
        r.change = " HELD at the posted number; see Exceptions."
    for number, was in old.items():
        exc.add("office", None, None, f"{number} was posted at {was['billed_af']} AF but is not in this run.",
                "It is NOT in Runs or Accounts.", "Yolanda: a gate log or order line has gone missing. Find it and run again",
                True)
    return True


def not_yet_posted(month):
    path = POSTED / f"Posted_{month}.csv"
    if path.exists():
        raise Stop(f"{month} is already posted ({path}). To change a posted number, add a line to "
                   "settings/posted_changes.csv instead, and run without --post.")
    return path


def post(runs, month):
    path = not_yet_posted(month)
    POSTED.mkdir(exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, KEEP)
        w.writeheader()
        w.writerows(posted_row(r) for r in runs)
    return path


def charge_accounts(runs, accounts, rates, exc):
    base_rate, excess_rate = rates
    rows = {a: dict(account=a, name=n, base=b, runs=0, af=0.0, estimated=[]) for a, (n, b) in accounts.items()}
    for r in runs:
        if r.account not in rows:
            exc.add(r.station, r.on, r.off, f"{r.order}: account {r.account} ({r.name}) is not in the account list.",
                    "Charged it with no base allotment so that it shows. The charge is probably too high.",
                    "Yolanda: DO NOT MAIL this one until the account list is fixed, then run again", True)
            rows[r.account] = dict(account=r.account, name=r.name, base=0.0, runs=0, af=0.0, estimated=[])
        a = rows[r.account]
        r.name = a["name"]
        a["runs"] += 1
        a["af"] = rounded(a["af"] + r.billed_af)
        if r.billed_on == "ESTIMATE":
            a["estimated"].append(r.order)
    for a in rows.values():
        a["excess"] = rounded(max(0.0, a["af"] - a["base"]))
        a["charge"] = rounded(rounded(a["af"] - a["excess"]) * base_rate + a["excess"] * excess_rate)
    return [rows[k] for k in sorted(rows)]
