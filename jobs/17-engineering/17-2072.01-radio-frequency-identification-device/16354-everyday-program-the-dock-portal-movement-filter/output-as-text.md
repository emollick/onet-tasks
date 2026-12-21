# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## dock\_events.py

[Open the file](output/dock_events.py) · Python code, 22 KB

```
#!/usr/bin/env python3
"""
dock_events.py - turn one day's raw dock reader log into movements and exceptions.

Implements "Dock Portal Movement Rules", WS-RFID-07 rev C. Section numbers in the
comments below refer to that document. Replaces the toggle rule in the middleware.

Run it (section 6):

    python dock_events.py --reads <log.csv> --config portal_config.json
                          --assets asset_master.csv --out <folder>

It writes two files to <folder>:

    movements_YYYY-MM-DD.csv    imported by the rental system (section 5.1)
    exceptions_YYYY-MM-DD.csv   worked by rental inventory     (section 5.2)

How it decides, in short
------------------------
Every portal hears a tag on both sides of the door line and at the next door too, so
"which antenna read it" means little. How LOUD the read was means a lot:

  1. Keep only strong reads. A tag is loud on an outboard antenna only when it is in
     the doorway or on the truck. From the staging floor it is faint.
  2. Follow each tag through the day. Its strong reads say "inside" (inboard antenna)
     or "truck side" (outboard antenna). When the side changes, the tag has crossed:
     inside -> truck side is OUT, truck side -> inside is IN.
  3. In the middle of the doorway both sides are loud and the answer can flicker.
     Changes of side that come within seconds of each other are one crossing.
  4. The door is the one that heard the tag loudest, on both sides, at that moment.

A parked tag, a tag walked along the wall, or a tag sitting on the truck never changes
side, so it never produces a movement. There is no special case for any of them.

Needs Python 3.11 and pandas. Nothing else.

Exit codes: 0 = files written. 2 = bad input, nothing written, reason on stderr.
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import pandas as pd


# =====================================================================================
# SETTINGS - every threshold and time window is here and nowhere else (section 4).
#
# They come from B. Willis's walk test of May 6, 2026: 24 tests, 28 crossings. If an
# antenna is moved, a power level changed or a reader replaced, repeat the walk test,
# run this program on its log, and do not go live until it reproduces the sheet exactly.
# =====================================================================================

# A read this loud or louder (dBm) counts as strong. Used for inboard and outboard.
#   Walk test, outboard antennas:
#     faintest best read on a real crossing (test 12) ................ -56.0
#     loudest read of a tag that stayed inside (test 15) ............. -74.5
#   Walk test, inboard antennas:
#     faintest best read on a real crossing (test 12) ................ -55.5
#     loudest read of a tag standing on the truck (test 23) .......... -75.5
#   -65 is half way between in both cases, at least 9 dB clear each way.
#   Do not expect this to keep the next door out: it hears a tag at up to -64. That is
#   settled by comparing the doors, see door_at().
STRONG_DBM = -65.0

# Longest silence (seconds) allowed between the last strong read on one side and the
# first strong read on the other for it to count as a crossing we saw.
#   Walk test: the slowest handover took 2.4 s (test 8, a trunk pushed slowly).
#   10 s leaves room for a slower push. If the silence is longer, the portal did not see
#   the tag cross, and we do not guess.
MAX_HANDOVER_S = 10.0

# Changes of side closer together than this (seconds) are one crossing, not several.
#   Walk test: while a tag was in the doorway, changes came at most 0.8 s apart (test 14).
#   The quickest real out-and-back was 41 s from crossing to crossing (test 22).
#   10 s sits between, clear of both. Price: a case taken out and back within 10 s counts
#   as not moved, which leaves it on the right side but two movements short.
#   Not covered by the walk test: a case left standing in the doorway itself, where both
#   sides could stay strong for minutes. Include that the next time the test is run.
SETTLE_S = 10.0

# How far either side of the crossing (seconds) to look when deciding which door it was.
#   Walk test: a tag is loudest on each side of its own door within 3 s of crossing.
DOOR_WINDOW_S = 4.0


# =====================================================================================
# FIXED BY THE RULES DOCUMENT - do not change without a new revision of it.
# =====================================================================================

READ_COLUMNS = ["timestamp", "reader", "antenna_port", "epc", "peak_rssi_dbm"]
MASTER_COLUMNS = ["asset_no", "status", "tag_key"]          # the ones we use

# Section 5. The import rejects a renamed, missing or extra column.
MOVEMENT_COLUMNS = ["time_local", "door", "direction", "asset_no", "tag_key", "epc"]
EXCEPTION_COLUMNS = ["reason"] + MOVEMENT_COLUMNS

NOT_IN_MASTER = "NOT_IN_MASTER"
STATUS_CHECK = "STATUS_CHECK"
MISSED_CROSSING = "MISSED_CROSSING"
REASONS = [NOT_IN_MASTER, STATUS_CHECK, MISSED_CROSSING]

# Master statuses that raise STATUS_CHECK. REPAIR is deliberately not here (5.2).
CHECK_STATUSES = {"RETIRED", "LOST"}

INBOARD, OUTBOARD = "inboard", "outboard"                   # words used in the config


class InputError(Exception):
    """Something is wrong with an input file. Stop and write nothing."""


# =====================================================================================
# 1. WHOSE TAG IS IT?  (section 3)
# =====================================================================================

def gs1_check_digit(digits):
    """GS1 check digit for a string of digits (weights 3,1,3,1... from the right)."""
    total = sum(int(d) * (3 if i % 2 == 0 else 1) for i, d in enumerate(reversed(digits)))
    return (10 - total % 10) % 10


def decode_tag_key(epc, company_prefix):
    """
    Return the tag_key, spelled as in the asset master, or None if the tag is not ours.

    Bit layout of both GS1 encodings, left to right, 96 bits:
        header 8 | filter 3 | partition 3 | company prefix 24 | the rest 58
      GIAI-96 (header 0x34): the rest = individual asset reference, 58 bits
      GRAI-96 (header 0x33): the rest = asset type, 20 bits, then serial, 38 bits
    Partition 5 is what makes the company prefix 24 bits (7 digits) long.
    """
    if not re.fullmatch(r"[0-9A-Fa-f]{24}", epc):
        return None                                         # not a 96-bit tag

    # Legacy: the ASCII text CSL-nnnnnnn and one space. 12 characters = 96 bits.
    legacy = re.fullmatch(rb"(CSL-[0-9]{7}) ", bytes.fromhex(epc))
    if legacy:
        return legacy.group(1).decode("ascii")

    bits = int(epc, 16)
    header = bits >> 88
    filter_value = (bits >> 85) & 0b111
    partition = (bits >> 82) & 0b111
    prefix = (bits >> 58) & (2**24 - 1)
    rest = bits & (2**58 - 1)

    if filter_value != 0 or partition != 5 or prefix != int(company_prefix):
        return None
    if header == 0x34:                                      # GIAI-96
        return f"{company_prefix}{rest}"
    if header == 0x33:                                      # GRAI-96, AI (8003) form
        asset_type = rest >> 38
        serial = rest & (2**38 - 1)
        body = f"{company_prefix}{asset_type:05d}"
        return f"0{body}{gs1_check_digit(body)}{serial}"
    return None


# =====================================================================================
# 2. READING THE INPUTS
# =====================================================================================

def read_table(path, needed):
    """Read a CSV as plain text and make sure the columns we need are there."""
    try:
        table = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    except (OSError, ValueError) as err:                    # ValueError covers parse errors
        raise InputError(f"cannot read {path}: {err}") from err
    missing = [c for c in needed if c not in table.columns]
    if missing:
        raise InputError(f"{path}: missing column(s) {', '.join(missing)}")
    return table


def load_config(path):
    """
    Return (time zone name, company prefix, antenna map).

    The antenna map is {(reader hostname, port): (door, side)}. Always go through it.
    Door 3 is wired the other way round from doors 1 and 2, so a port number on its own
    does not tell you the side.
    """
    try:
        with open(path, encoding="utf-8-sig") as handle:
            config = json.load(handle)
        antennas = {}
        for reader in config["readers"]:
            for antenna in reader["antennas"]:
                if antenna["side"] not in (INBOARD, OUTBOARD):
                    raise InputError(f"{path}: unknown antenna side {antenna['side']!r}")
                where = (int(reader["door"]), antenna["side"])
                antennas[(reader["hostname"], int(antenna["port"]))] = where
        if config["reader_log_time"] != "UTC":
            raise InputError(f"{path}: reader_log_time must be UTC")
        return config["timezone"], config["gs1_company_prefix"], antennas
    except (OSError, ValueError, KeyError, TypeError) as err:
        raise InputError(f"cannot use {path}: {err!r}") from err


def load_assets(path):
    """Return {tag_key: (asset_no, status)} from the rental system export."""
    master = read_table(path, MASTER_COLUMNS)
    repeated = master.loc[master["tag_key"].duplicated(), "tag_key"]
    if len(repeated):
        raise InputError(f"{path}: tag_key appears twice: {repeated.iloc[0]}")
    status = master["status"].str.strip().str.upper()
    return dict(zip(master["tag_key"], zip(master["asset_no"], status)))


def load_reads(path, antennas):
    """
    Read the log and add what the rest of the program works with:
        time (UTC), rssi (number), door, side.
    Stops on a row it cannot understand. A half-read log would give wrong movements.
    """
    reads = read_table(path, READ_COLUMNS)
    times, rssi, doors, sides = [], [], [], []
    rows = zip(reads["timestamp"], reads["reader"], reads["antenna_port"], reads["peak_rssi_dbm"])
    for line, (stamp, reader, port, power) in enumerate(rows, start=2):  # line 1 = header
        try:
            when = datetime.fromisoformat(stamp)
            if when.tzinfo is None:
                raise ValueError(f"time {stamp} has no UTC marker")
            door, side = antennas[(reader, int(port))]
            rssi.append(float(power))
        except KeyError:
            raise InputError(f"{path} line {line}: {reader} port {port} is not in the config") from None
        except ValueError as err:
            raise InputError(f"{path} line {line}: {err}") from None
        times.append(when)
        doors.append(door)
        sides.append(side)

    reads["time"] = pd.to_datetime(pd.Series(times, dtype=object), utc=True)
    reads["rssi"] = pd.Series(rssi, dtype=float)
    reads["door"] = pd.Series(doors, dtype=int)
    reads["side"] = pd.Series(sides, dtype=object)
    reads["antenna_port"] = reads["antenna_port"].astype(int)
    # Full sort order, so that the same reads always give the same files (section 6)
    # even if two reads carry the same millisecond or the log arrives out of order.
    return reads.sort_values(["time", "reader", "antenna_port", "epc", "rssi"], ignore_index=True)


# =====================================================================================
# 3. FINDING THE CROSSINGS OF ONE TAG  (section 4)
# =====================================================================================

def side_changes(strong):
    """
    List every change of side in one tag's strong reads, oldest first.
    Each is a dict: before / after = time of the last strong read on the old side and the
    first on the new one; from_side / to_side.
    """
    changes = []
    last_time = last_side = None
    for time, side in zip(strong["time"], strong["side"]):
        if last_side is not None and side != last_side:
            changes.append({"before": last_time, "after": time,
                            "from_side": last_side, "to_side": side})
        last_time, last_side = time, side
    return changes


def merge_flicker(changes):
    """
    Join changes of side that follow each other within SETTLE_S into one.
    In the doorway a tag can read in, out, in, out within a second or two. What counts is
    the side it started on and the side it settled on. If those are the same, the tag came
    up to the line and went back, and nothing is returned for it.
    """
    groups = []
    joinable = False                                        # may the next change join the last group?
    for change in changes:
        # A change after a long silence stands alone. The portal did not see it happen, and
        # it must not swallow a real crossing that follows it a few seconds later.
        seen = seconds(change["after"] - change["before"]) <= MAX_HANDOVER_S
        if seen and joinable and seconds(change["after"] - groups[-1][-1]["after"]) < SETTLE_S:
            groups[-1].append(change)
        else:
            groups.append([change])
        joinable = seen

    merged = []
    for group in groups:
        first, last = group[0], group[-1]
        if first["from_side"] != last["to_side"]:
            merged.append({"before": first["before"], "after": last["after"],
                           "to_side": last["to_side"],
                           "seen": seconds(first["after"] - first["before"]) <= MAX_HANDOVER_S})
    return merged


def door_at(tag_reads, before, after):
    """
    The door a tag went through between two times (section 4, "the door the tag really
    went through, however many readers heard it").

    For each door add its loudest inboard and loudest outboard read near that time; the
    highest total wins. Using both sides means one freak reflection cannot pick the door.
    """
    window = pd.Timedelta(seconds=DOOR_WINDOW_S)
    near = tag_reads[tag_reads["time"].between(before - window, after + window)]
    loudest = near.groupby(["door", "side"])["rssi"].max()
    not_heard = -90.0                                       # below anything a reader reports
    score = {door: loudest.get((door, INBOARD), not_heard) + loudest.get((door, OUTBOARD), not_heard)
             for door in sorted(near["door"].unique())}
    return max(score, key=score.get)                        # a tie goes to the lower door


def find_crossings(tag_reads):
    """
    Return (crossings, unseen) for one tag.

    crossings: list of (time, door, direction).
    unseen:    list of times at which the tag turned up on the other side after too long a
               silence. We did not see it cross, so it is not a movement.
    """
    strong = tag_reads[tag_reads["rssi"] >= STRONG_DBM]
    crossings, unseen = [], []
    for change in merge_flicker(side_changes(strong)):
        if not change["seen"]:
            unseen.append(change["after"])
            continue
        # The tag passed the line between its last strong read on the old side and its
        # first on the new side. Take the middle. In the walk test that is within about
        # 3 s of the loudest read on either side, inside the 5 s the rules allow.
        time = change["before"] + (change["after"] - change["before"]) / 2
        direction = "OUT" if change["to_side"] == OUTBOARD else "IN"
        door = door_at(tag_reads, change["before"], change["after"])
        crossings.append((time, door, direction))
    return crossings, unseen


def seconds(delta):
    return delta.total_seconds()


# =====================================================================================
# 4. BUILDING THE TWO FILES  (section 5)
# =====================================================================================

def process(reads, assets, company_prefix):
    """
    Apply the rules to every tag in the log.
    Returns (movement rows, exception rows, number of tags not ours, warnings).
    Rows still carry the exact UTC time in "time"; write_rows() turns it into local time.
    """
    movements, exceptions, warnings = [], [], []
    tags_not_ours = 0

    for epc, tag_reads in reads.groupby("epc", sort=True):
        tag_key = decode_tag_key(epc, company_prefix)
        if tag_key is None:
            tags_not_ours += 1
            continue

        in_master = tag_key in assets
        asset_no, status = assets.get(tag_key, ("", ""))
        tag = {"asset_no": asset_no, "tag_key": tag_key, "epc": epc}

        crossings, unseen = find_crossings(tag_reads)
        for time, door, direction in crossings:
            row = {"time": time, "door": door, "direction": direction, **tag}
            if not in_master:
                # The import rejects it, so it goes in the exceptions file only.
                exceptions.append({"reason": NOT_IN_MASTER, **row})
                continue
            movements.append(row)
            if status in CHECK_STATUSES:
                exceptions.append({"reason": STATUS_CHECK, **row})

        if (tag_reads["side"] == OUTBOARD).all():
            # Never heard inside all day, so there is no crossing above. If the tag is not
            # in the master either, it is still reported here, with asset_no blank.
            loudest = tag_reads.loc[tag_reads["rssi"].idxmax()]
            exceptions.append({"reason": MISSED_CROSSING, "time": tag_reads["time"].iloc[0],
                               "door": loudest["door"], "direction": "", **tag})
        elif unseen or only_loud_outboard(tag_reads):
            # Rev C has no reason code for this: the tag was heard inside at some point and
            # was also on the truck side, but we did not see it go across. It belongs in
            # neither file, so say so on the console rather than lose it.
            warnings.append(f"{asset_no or 'not in master'} ({tag_key}) was on both sides of "
                            f"the door but a crossing was not seen; check by hand")

    order = ["time", "door", "epc"]
    movements.sort(key=lambda r: [r[c] for c in order])
    exceptions.sort(key=lambda r: [r[c] for c in order] + [r["reason"]])
    return movements, exceptions, tags_not_ours, warnings


def only_loud_outboard(tag_reads):
    """True if the tag has strong reads and every one of them is outboard."""
    strong_sides = tag_reads.loc[tag_reads["rssi"] >= STRONG_DBM, "side"]
    return len(strong_sides) > 0 and (strong_sides == OUTBOARD).all()


def log_date(reads, path, time_zone):
    """Local date of the log, for the file names (section 5). Returns (date, warnings)."""
    if len(reads):
        days = reads["time"].dt.tz_convert(time_zone).dt.strftime("%Y-%m-%d").value_counts()
        if len(days) == 1:
            return days.index[0], []
        # Should not happen with one log per day. Name the files for the busiest day.
        day = min(days.index, key=lambda d: (-days[d], d))
        return day, [f"log covers {len(days)} local dates ({', '.join(sorted(days.index))}); "
                     f"files are named {day}"]
    # A day with no reads at all: fall back on the date in the log's own name.
    found = re.search(r"\d{4}-\d{2}-\d{2}", Path(path).name)
    if not found:
        raise InputError(f"{path}: no reads, and no date in the file name")
    return found.group(0), [f"no reads in {path}"]


def write_rows(rows, columns, path, time_zone):
    """Write one output file: exact columns, local time, UTF-8, comma-separated."""
    table = pd.DataFrame(rows, columns=["time"] + [c for c in columns if c != "time_local"])
    if len(table):
        local = pd.to_datetime(table["time"], utc=True).dt.round("s").dt.tz_convert(time_zone)
        table["time_local"] = local.dt.strftime("%Y-%m-%d %H:%M:%S")
    else:
        table["time_local"] = ""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        table[columns].to_csv(handle, index=False, lineterminator="\r\n")


# =====================================================================================
# 5. COMMAND LINE  (section 6)
# =====================================================================================

def print_summary(reads, tags_not_ours, movements, exceptions, antennas):
    print(f"Rows read:                 {len(reads)}")
    print(f"Distinct tags:             {reads['epc'].nunique()}")
    print(f"Tags ignored as not ours:  {tags_not_ours}")
    print(f"Movements:                 {len(movements)}")
    for door in sorted({door for door, _ in antennas.values()}):
        for direction in ("OUT", "IN"):
            count = sum(1 for m in movements if m["door"] == door and m["direction"] == direction)
            print(f"  Door {door} {direction:<3}               {count}")
    print(f"Exceptions:                {len(exceptions)}")
    for reason in REASONS:
        print(f"  {reason:<24} {sum(1 for e in exceptions if e['reason'] == reason)}")


def main():
    parser = argparse.ArgumentParser(description="Dock reader log to movements and exceptions.")
    parser.add_argument("--reads", required=True, help="the day's raw reader log, CSV")
    parser.add_argument("--config", required=True, help="portal_config.json")
    parser.add_argument("--assets", required=True, help="asset_master.csv from the rental system")
    parser.add_argument("--out", required=True, help="folder for the two output files")
    args = parser.parse_args()

    try:
        time_zone, company_prefix, antennas = load_config(args.config)
        assets = load_assets(args.assets)
        reads = load_reads(args.reads, antennas)
        day, warnings = log_date(reads, args.reads, time_zone)
    except InputError as err:
        print(f"ERROR: {err}", file=sys.stderr)
        return 2

    movements, exceptions, tags_not_ours, more_warnings = process(reads, assets, company_prefix)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    write_rows(movements, MOVEMENT_COLUMNS, out / f"movements_{day}.csv", time_zone)
    write_rows(exceptions, EXCEPTION_COLUMNS, out / f"exceptions_{day}.csv", time_zone)

    print_summary(reads, tags_not_ours, movements, exceptions, antennas)
    for warning in warnings + more_warnings:
        print(f"WARNING: {warning}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## exceptions\_2026-05-12.csv

[Open the file](output/exceptions_2026-05-12.csv) · CSV table, 1 KB

| reason | time\_local | door | direction | asset\_no | tag\_key | epc |
|---|---|---|---|---|---|---|
| MISSED\_CROSSING | 2026-05-12 07:01:21 | 1 |   | FX-100353 | 0841277100353 | 34143358F400000000018801 |
| NOT\_IN\_MASTER | 2026-05-12 08:15:34 | 3 | IN |   | 0841277101244 | 34143358F400000000018B7C |
| NOT\_IN\_MASTER | 2026-05-12 09:16:25 | 2 | IN |   | 0841277101245 | 34143358F400000000018B7D |
| STATUS\_CHECK | 2026-05-12 09:32:42 | 2 | IN | CB-046-1002 | 008412772004611002 | 33143358F4139380000003EA |
| MISSED\_CROSSING | 2026-05-12 10:31:05 | 3 |   | RG-101040 | 0841277101040 | 34143358F400000000018AB0 |
| MISSED\_CROSSING | 2026-05-12 10:48:16 | 3 |   | CB-015-1004 | 008412772001571004 | 33143358F4138BC0000003EC |
| NOT\_IN\_MASTER | 2026-05-12 11:36:29 | 2 | OUT |   | 008412772004611061 | 33143358F413938000000425 |
| STATUS\_CHECK | 2026-05-12 13:11:44 | 1 | IN | RG-100013 | 0841277100013 | 34143358F4000000000186AD |
| STATUS\_CHECK | 2026-05-12 13:39:08 | 3 | OUT | RG-100078 | 0841277100078 | 34143358F4000000000186EE |
| MISSED\_CROSSING | 2026-05-12 14:36:10 | 2 |   | CB-091-1022 | 008412772009111022 | 33143358F4139EC0000003FE |
| NOT\_IN\_MASTER | 2026-05-12 15:28:41 | 1 | OUT |   | CSL-0002871 | 43534C2D3030303238373120 |
| MISSED\_CROSSING | 2026-05-12 16:54:41 | 2 |   | FX-100187 | 0841277100187 | 34143358F40000000001875B |

## movements\_2026-05-12.csv

[Open the file](output/movements_2026-05-12.csv) · CSV table, 35 KB

| time\_local | door | direction | asset\_no | tag\_key | epc |
|---|---|---|---|---|---|
| 2026-05-12 06:40:45 | 1 | OUT | FS-100360 | 0841277100360 | 34143358F400000000018808 |
| 2026-05-12 06:40:46 | 1 | OUT | ST-100763 | 0841277100763 | 34143358F40000000001899B |
| 2026-05-12 06:42:58 | 1 | OUT | RG-100821 | 0841277100821 | 34143358F4000000000189D5 |
| 2026-05-12 06:42:59 | 1 | OUT | DM-100410 | 0841277100410 | 34143358F40000000001883A |
| 2026-05-12 06:44:13 | 1 | OUT | DT-100098 | 0841277100098 | 34143358F400000000018702 |
| 2026-05-12 06:44:14 | 1 | OUT | CB-084-1030 | 008412772008431030 | 33143358F4139D0000000406 |
| 2026-05-12 06:46:25 | 1 | OUT | CB-046-1042 | 008412772004611042 | 33143358F413938000000412 |
| 2026-05-12 06:46:25 | 1 | OUT | RG-100212 | 0841277100212 | 34143358F400000000018774 |
| 2026-05-12 06:47:35 | 1 | OUT | RG-101004 | 0841277101004 | 34143358F400000000018A8C |
| 2026-05-12 06:47:36 | 1 | OUT | DM-100237 | 0841277100237 | 34143358F40000000001878D |
| 2026-05-12 06:47:37 | 1 | OUT | CB-039-1044 | 008412772003931044 | 33143358F41391C000000414 |
| 2026-05-12 06:49:39 | 1 | OUT | MV-100834 | 0841277100834 | 34143358F4000000000189E2 |
| 2026-05-12 06:49:40 | 1 | OUT | FG-100744 | 0841277100744 | 34143358F400000000018988 |
| 2026-05-12 06:49:40 | 1 | OUT | FX-100009 | 0841277100009 | 34143358F4000000000186A9 |
| 2026-05-12 06:51:10 | 1 | OUT | MV-100592 | 0841277100592 | 34143358F4000000000188F0 |
| 2026-05-12 06:51:11 | 1 | OUT | MV-100727 | 0841277100727 | 34143358F400000000018977 |
| 2026-05-12 06:51:12 | 1 | OUT | MV-101052 | 0841277101052 | 34143358F400000000018ABC |
| 2026-05-12 06:53:14 | 1 | OUT | DM-100554 | 0841277100554 | 34143358F4000000000188CA |
| 2026-05-12 06:54:36 | 1 | OUT | MV-100954 | 0841277100954 | 34143358F400000000018A5A |
| 2026-05-12 06:56:09 | 1 | OUT | CB-084-1009 | 008412772008431009 | 33143358F4139D00000003F1 |
| 2026-05-12 06:58:12 | 1 | OUT | MV-100191 | 0841277100191 | 34143358F40000000001875F |
| 2026-05-12 06:58:13 | 1 | OUT | CB-039-1033 | 008412772003931033 | 33143358F41391C000000409 |
| 2026-05-12 06:58:14 | 1 | OUT | FX-03795 | CSL-0003795 | 43534C2D3030303337393520 |
| 2026-05-12 07:00:05 | 1 | OUT | ST-100516 | 0841277100516 | 34143358F4000000000188A4 |
| 2026-05-12 07:00:05 | 1 | OUT | CB-022-1045 | 008412772002251045 | 33143358F4138D8000000415 |
| 2026-05-12 07:01:21 | 1 | OUT | FS-100691 | 0841277100691 | 34143358F400000000018953 |
| 2026-05-12 07:01:21 | 1 | OUT | RG-101028 | 0841277101028 | 34143358F400000000018AA4 |
| 2026-05-12 07:02:57 | 1 | OUT | FX-03482 | CSL-0003482 | 43534C2D3030303334383220 |
| 2026-05-12 07:02:58 | 1 | OUT | FG-03146 | CSL-0003146 | 43534C2D3030303331343620 |
| 2026-05-12 07:05:04 | 1 | OUT | RG-101005 | 0841277101005 | 34143358F400000000018A8D |
| 2026-05-12 07:05:04 | 1 | OUT | FG-100291 | 0841277100291 | 34143358F4000000000187C3 |
| 2026-05-12 07:06:34 | 2 | OUT | MV-100724 | 0841277100724 | 34143358F400000000018974 |
| 2026-05-12 07:06:34 | 1 | OUT | MV-100701 | 0841277100701 | 34143358F40000000001895D |
| 2026-05-12 07:08:08 | 1 | OUT | FX-100665 | 0841277100665 | 34143358F400000000018939 |
| 2026-05-12 07:09:03 | 2 | OUT | RG-100257 | 0841277100257 | 34143358F4000000000187A1 |
| 2026-05-12 07:09:05 | 2 | OUT | FX-100666 | 0841277100666 | 34143358F40000000001893A |
| 2026-05-12 07:10:13 | 1 | OUT | FG-100777 | 0841277100777 | 34143358F4000000000189A9 |
| 2026-05-12 07:10:13 | 1 | OUT | DT-100976 | 0841277100976 | 34143358F400000000018A70 |
| 2026-05-12 07:10:14 | 1 | OUT | ST-101119 | 0841277101119 | 34143358F400000000018AFF |
| 2026-05-12 07:11:30 | 2 | OUT | CN-100189 | 0841277100189 | 34143358F40000000001875D |
| 2026-05-12 07:11:31 | 2 | OUT | CB-053-1009 | 008412772005391009 | 33143358F4139540000003F1 |
| 2026-05-12 07:11:59 | 1 | OUT | DM-100395 | 0841277100395 | 34143358F40000000001882B |
| 2026-05-12 07:13:14 | 1 | OUT | CB-015-1022 | 008412772001571022 | 33143358F4138BC0000003FE |
| 2026-05-12 07:13:32 | 2 | OUT | MV-03346 | CSL-0003346 | 43534C2D3030303333343620 |
| 2026-05-12 07:13:33 | 2 | OUT | DM-100621 | 0841277100621 | 34143358F40000000001890D |
| 2026-05-12 07:15:21 | 1 | OUT | CN-100117 | 0841277100117 | 34143358F400000000018715 |
| 2026-05-12 07:15:22 | 1 | OUT | FG-100162 | 0841277100162 | 34143358F400000000018742 |
| 2026-05-12 07:15:55 | 2 | OUT | CB-053-1026 | 008412772005391026 | 33143358F413954000000402 |
| 2026-05-12 07:15:56 | 2 | OUT | ST-100595 | 0841277100595 | 34143358F4000000000188F3 |
| 2026-05-12 07:16:46 | 1 | OUT | CB-077-1008 | 008412772007751008 | 33143358F4139B40000003F0 |
| 2026-05-12 07:18:35 | 1 | OUT | CB-046-1024 | 008412772004611024 | 33143358F413938000000400 |
| 2026-05-12 07:19:00 | 2 | OUT | CB-084-1005 | 008412772008431005 | 33143358F4139D00000003ED |
| 2026-05-12 07:20:23 | 1 | OUT | MV-100315 | 0841277100315 | 34143358F4000000000187DB |
| 2026-05-12 07:20:24 | 1 | OUT | CB-046-1006 | 008412772004611006 | 33143358F4139380000003EE |
| 2026-05-12 07:20:53 | 2 | OUT | CB-046-1012 | 008412772004611012 | 33143358F4139380000003F4 |
| 2026-05-12 07:20:53 | 2 | OUT | DM-100456 | 0841277100456 | 34143358F400000000018868 |
| 2026-05-12 07:20:54 | 2 | OUT | ST-100170 | 0841277100170 | 34143358F40000000001874A |
| 2026-05-12 07:20:55 | 2 | OUT | RG-100480 | 0841277100480 | 34143358F400000000018880 |
| 2026-05-12 07:21:42 | 1 | OUT | FX-101182 | 0841277101182 | 34143358F400000000018B3E |

… (402 more rows in the original file)

## reply\_dock\_portal\_2026-05-18.docx

[Open the file](output/reply_dock_portal_2026-05-18.docx) · Word document, 39 KB

**To:** Nicole Richards **From:** Dakota Kennedy **Cc:** Lars Jordan **Date:** May 18, 2026

**Subject:** Dock portal program: thresholds, and Tuesday May 12 against the truck sheet

The program reproduces Brittany’s walk test exactly: all 28 crossings at the right door and in the right direction, and nothing on the five “none” tests. For Tuesday it writes **461 movements** against Raymond’s **468 pieces**, and every piece of the difference is accounted for below. The old rule, run on the same log, gives 1,195 because it flips a tag separately at every reader that hears it.

##### Thresholds

| **Setting**                             | **Value**     | **Why (walk test of May 6)**                                                                                                                                                          |
|-----------------------------------------|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Strong read                             | −65 dBm       | Outboard, a real crossing never peaked below −56, and a tag that stayed inside never rose above −74.5. −65 is midway. On Tuesday, any value from −59 to −72 finds the same movements. |
| Longest handover, one side to the other | 10 s          | The slowest took 2.4 s (cable trunk, slow push). After a longer silence we did not see the crossing, so the program does not guess.                                                   |
| Side changes merged into one crossing   | 10 s          | In the doorway a tag flickers between sides, with changes up to 0.8 s apart. The quickest real out-and-back took 41 s.                                                                |
| Door choice                             | 4 s each side | The door with the loudest reads around the crossing wins. The right door beat its neighbor by at least 19 dB outboard.                                                                |

##### Tuesday, truck by truck

| **Truck** | **Door** | **Sheet** | **Program** | **Diff.** | **What the difference is**                                                                                                                                                                                                      |
|-----------|----------|-----------|-------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1         | 1 OUT    | 46        | 45          | +1        | FX-100353, crossing missed (first read 07:01)                                                                                                                                                                                   |
| 2         | 2 OUT    | 38        | 38          | 0         | Agrees                                                                                                                                                                                                                          |
| 3         | 3 IN     | 29        | 28          | +1        | Tag 0841277101244 is not in the asset master (08:15)                                                                                                                                                                            |
| 4         | 1 OUT    | 52        | 53          | −1        | +3: the Vantry pieces carry another company’s tags, so they are ignored (09:06, 09:15, 09:29). −4: the two cases pulled back off, DT-100664 (09:25) and DM-03588 (09:29), each have an OUT and an IN that Raymond did not count |
| 5         | 2 IN     | 33        | 32          | +1        | Tag 0841277101245 is not in the master (09:16)                                                                                                                                                                                  |
| 6         | 3 OUT    | 24        | 22          | +2        | RG-101040 (10:31) and CB-015-1004 (10:48), crossings missed                                                                                                                                                                     |
| 7         | 2 OUT    | 41        | 39          | +2        | Tag 008412772004611061 is not in the master (11:36); one hamper with its tag torn off                                                                                                                                           |
| 8         | 1 IN     | 44        | 44          | 0         | Agrees                                                                                                                                                                                                                          |
| 9         | 3 OUT    | 36        | 36          | 0         | Agrees                                                                                                                                                                                                                          |
| 10        | 2 IN     | 27        | 26          | +1        | CB-091-1022, crossing missed (14:36)                                                                                                                                                                                            |
| 11        | 1 OUT    | 48        | 49          | −1        | +1: tag CSL-0002871 is not in the master (15:28). −2: CB-039-1010 came off at 15:35 and went back on at 15:43, so it has three movements for one piece                                                                          |
| 12        | 3 IN     | 19        | 19          | 0         | Agrees                                                                                                                                                                                                                          |
| 13        | 2 OUT    | 31        | 30          | +1        | FX-100187, crossing missed (16:54)                                                                                                                                                                                              |
| **Total** |          | **468**   | **461**     | **+7**    | **5 missed + 4 not in master + 3 Vantry + 1 torn tag − 6 extra movements**                                                                                                                                                      |

Diff. is sheet minus program. Every movement falls inside its truck’s start and finish times. “Missed” means only the outboard antennas read the tag; I matched those five to trucks by door and time. The hamper rests on Raymond’s remark alone, as an untagged piece leaves nothing in the log.

##### To do before inventory is right

- **Reverse** the 1,195 toggle movements for Tuesday, if not already done, before importing the new file.

- **Post by hand** the five missed pieces. By the truck sheet, CB-091-1022 came in and the other four went out. Raymond needs to say which hamper went out on truck 7.

- **Identify** the four unknown tags and add them to the master, then post their crossings from the exceptions file.

- **Check status** of CB-046-1002 and RG-100013 (RETIRED, came in) and RG-100078 (LOST, went out). All three are in the 461.

##### Two gaps to know about

**Rev C has no reason code** for an asset read inside and later on the truck with no crossing seen between. The program prints a warning and puts it in neither file. There were none on Tuesday. Do you want a code for it?

**The walk test has no case left standing in the doorway.** If one stands there for long, I cannot vouch for the result. It should be part of the next walk test.
