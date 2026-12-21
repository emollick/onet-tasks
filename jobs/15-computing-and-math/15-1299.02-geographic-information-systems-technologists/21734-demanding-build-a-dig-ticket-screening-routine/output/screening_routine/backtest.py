#!/usr/bin/env python3
"""Try the settings on closed tickets before changing a DP-14 distance.

    python backtest.py HISTORY_FILE --facilities FOLDER [--damage DAMAGE_LOG]

Screens the history file with settings.ini and shows how many tickets a week would be
CLEAR, LOCATE and REVIEW, and which tickets would have been cleared although a crew
marked a facility there or a damage followed. Writes nothing.
"""
import argparse
import re
import sys
from pathlib import Path

import openpyxl
import pandas as pd

import screen_tickets as s


def damage_tickets(path):
    """Ticket numbers in the damage log, whatever way they were typed."""
    out = set()
    for row in openpyxl.load_workbook(path, data_only=True).active.iter_rows(values_only=True):
        if row[0] and str(row[0]).startswith("DI-"):
            no = re.sub(r"\D", "", re.sub(r"R\d+\s*$", "", str(row[5] or "").strip()))
            if len(no) == 13:
                out.add(no)
    return out


def main():
    ap = argparse.ArgumentParser(description="Try the screening distances on closed tickets.")
    ap.add_argument("history")
    ap.add_argument("--facilities", required=True)
    ap.add_argument("--damage", help="damage log (xlsx)")
    ap.add_argument("--settings", default=str(s.HERE / "settings.ini"))
    ap.add_argument("--one-in", type=float, default=8, help="sampling rate of the history file (default 8)")
    a = ap.parse_args()
    quiet = lambda *_: None
    try:
        st = s.Settings(a.settings)
        fac = s.load_posting_log(a.facilities, st, s.load_facilities(a.facilities, st, quiet), quiet)
        live, _ = s.live_tickets(a.history, [], quiet)
        damage = damage_tickets(a.damage) if a.damage else set()
        s.screen(live, fac, st)
    except (s.Stop, OSError) as e:
        sys.exit(f"STOPPED. {e}")
    r = pd.DataFrame([{k: x[k] for k in ("TICKET_NO", "RECEIVED", "DISPOSITION", "FACILITY_ID", "DISTANCE_FT")} for x in live])
    h = pd.read_csv(a.history, dtype=str, keep_default_na=False)[["TICKET_NO", "CLOSE_CODE", "MARKED_FACILITY"]]
    r = r.merge(h, on="TICKET_NO")
    r["damage"] = r.TICKET_NO.isin(damage)
    when = pd.to_datetime(r.RECEIVED)
    weeks = max(1, round(((when.max() - when.min()).days + 1) / 7))
    rate = r[~r.damage]         # damage tickets were added to the sample, so they are left out of the rates
    print(f"{len(rate)} sampled tickets over {weeks} weeks, plus {int(r.damage.sum())} from the damage log\n")
    for d in ("CLEAR", "LOCATE", "REVIEW"):
        n = (rate.DISPOSITION == d).sum()
        print(f"  {d:7s}{n / len(rate):6.1%}   about {n * a.one_in / weeks:.0f} a week")
    known = r[(r.CLOSE_CODE == "FM") | r.damage]
    missed = known[known.DISPOSITION == "CLEAR"]
    print(f"\n{len(known)} tickets are known to have had a facility there. These settings would have cleared {len(missed)} of them.")
    if len(missed):
        print(missed[["TICKET_NO", "CLOSE_CODE", "MARKED_FACILITY", "FACILITY_ID", "DISTANCE_FT", "damage"]].to_string(index=False))


if __name__ == "__main__":
    main()
