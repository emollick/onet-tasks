# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Chippewa\_Bend\_Receipts\_2026-10.html

[Open the file](output/Chippewa_Bend_Receipts_2026-10.html) · web page, 45 KB

```
Chippewa Bend receipts, October 2026 

   Location   
   Commodity   
   Show everything 
   Print 

    This page needs JavaScript, which is on by default in Chrome and Edge.

    Bushels outstanding by location, against licensed capacity

      Receipted grain only.  Open storage and company grain without a receipt are not counted, so this is not how full the elevator is.

     Partial load-outs are in Loaded out. A void and its replacement are shown only under Corrections, not under Issued or Loaded out.

 Month-end bushels outstanding

 Table in whole bushels 

    Pledged, by lender

    Age of open receipts

    Open receipts

      Search  

      Prepared by  

   Millrace 
   LEDGER
```

## dashboard\_build/build\_dashboard.py

[Open the file](output/dashboard_build/build_dashboard.py) · Python code, 20 KB

```
#!/usr/bin/env python3
"""Build the monthly warehouse receipts dashboard (one self-contained HTML file).

    python3 build_dashboard.py 2026-11

Reads from ./inputs (or --inputs DIR):
    receipt_events*.csv                 event export, pulled after the month has closed
    *reference*.xlsx                    sheets Facilities, Commodities, Accounts, Bids YYYY-MM-DD
    contract_state_YYYY-MM-DD.json      contract totals at the last block of the month

Writes Chippewa_Bend_Receipts_YYYY-MM.html to the current folder (or --out DIR).
It replays every event from deployment and writes nothing unless the replay lands
exactly on the contract's own totals. See README.md.

Needs Python 3.9+ and openpyxl. No network access.
"""
import argparse
import calendar
import csv
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

from openpyxl import load_workbook

HERE = Path(__file__).resolve().parent
CENTRAL = ZoneInfo("America/Chicago")
ZERO = "0x" + "0" * 40
COOP_LABEL = "Co-op"
TREND_MONTHS = 13                      # 13 month-ends, so the same month last year is on it
LOADED_OUT, SETTLED, VOIDED = 1, 2, 3  # ReceiptCancelled.reason
MOVES = ["issued", "loaded", "settled", "corrections"]


class Stop(Exception):
    """A problem somebody has to fix. Nothing is written."""


def need(ok, message):
    if not ok:
        raise Stop(message)


warnings = []


# ---------------------------------------------------------------- dates

def last_day(y, m):
    return date(y, m, calendar.monthrange(y, m)[1])


def closes_at(day):
    """The instant a day ends at the co-op: the next midnight, Central, in UTC."""
    nxt = day + timedelta(days=1)
    return datetime(nxt.year, nxt.month, nxt.day, tzinfo=CENTRAL).astimezone(timezone.utc)


def month_ends(last, n):
    out, y, m = [], last.year, last.month
    for _ in range(n):
        out.append(last_day(y, m))
        y, m = (y - 1, 12) if m == 1 else (y, m - 1)
    return out[::-1]


def parse_utc(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def nice(d):
    return f"{d:%b} {d.day}, {d.year}"


# ---------------------------------------------------------------- inputs

def one_file(folder, pattern):
    hits = [p for p in sorted(folder.glob(pattern)) if not p.name.startswith("~$")]
    need(hits, f"No file matching {pattern} in {folder}")
    need(len(hits) == 1, f"More than one file matches {pattern} in {folder}: "
         + ", ".join(p.name for p in hits) + ". Leave only this month's.")
    return hits[0]


def read_events(path):
    """Rows de-duplicated on tx_hash + log_index and put in chain order."""
    seen, dupes = {}, 0
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            key = (row["tx_hash"], int(row["log_index"]))
            if key in seen:
                need(seen[key] == row, f"Two different rows share {key}. Pull the export again.")
                dupes += 1
                continue
            seen[key] = row
    need(seen, f"{path.name} has no rows")
    events = [dict(block=int(r["block_number"]), log=int(r["log_index"]), tx=r["tx_hash"],
                   utc=parse_utc(r["block_time_utc"]), contract=r["contract"].lower(),
                   name=r["event_name"], args=json.loads(r["args"])) for r in seen.values()]
    events.sort(key=lambda e: (e["block"], e["log"]))
    need(len({e["contract"] for e in events}) == 1, "The export mixes more than one contract")
    return events, dupes


def table(ws, first_header):
    """Rows of a sheet as dicts. The header row is the one whose first cell is first_header."""
    rows = list(ws.iter_rows(values_only=True))
    for i, r in enumerate(rows):
        if r and r[0] == first_header:
            head = [str(h).strip() if h is not None else None for h in r]
            return [dict(zip(head, x)) for x in rows[i + 1:] if x[0] is not None]
    raise Stop(f'Sheet "{ws.title}": no header row starting with "{first_header}"')


def as_date(v, where):
    if v is None:
        return None
    need(isinstance(v, (datetime, date)), f"{where}: {v!r} is text, not an Excel date")
    return v.date() if isinstance(v, datetime) else v


def read_reference(path, month_end):
    wb = load_workbook(path, data_only=True)
    for s in ("Facilities", "Commodities", "Accounts"):
        need(s in wb.sheetnames, f'{path.name} has no sheet called "{s}"')

    commodities = {int(r["Code"]): r["Short name"] for r in table(wb["Commodities"], "Code")}

    # Licence line in force at month-end: the latest effective one. Lines with no capacity
    # (sold locations) are ignored. Temporary storage counts only while it is approved.
    facilities = {}
    for r in table(wb["Facilities"], "Facility ID"):
        fid, name = int(r["Facility ID"]), r["Location"]
        eff = as_date(r["Effective"], f"Facilities, {name}, Effective")
        if not r["Permanent capacity (bu)"] or eff is None or eff > month_end:
            continue
        if fid in facilities and facilities[fid]["effective"] >= eff:
            continue
        t_from = as_date(r["Temp. approved from"], f"Facilities, {name}, Temp. approved from")
        t_to = as_date(r["Temp. approved through"], f"Facilities, {name}, Temp. approved through")
        temp = r["Temporary storage (bu)"] or 0
        if temp:
            need(t_from and t_to, f"Facilities, {name}: temporary storage has no approval dates")
        live = bool(temp) and t_from <= month_end <= t_to
        facilities[fid] = dict(
            name=name, effective=eff, permanent=int(r["Permanent capacity (bu)"]),
            temp=int(temp) if live else 0,
            temp_note=(f"{name} includes {int(temp):,} bu of temporary storage"
                       + (f" ({r['Notes'].strip()[0].lower()}{r['Notes'].strip()[1:]})" if r["Notes"] else "")
                       + f", approved {nice(t_from)} through {nice(t_to)}.") if live else "")

    # Address book, keyed in lower case because the export is. Names of members are kept
    # only for the check at the end that none of them reached the page.
    holders, lenders, secret = {}, {}, set()
    for r in table(wb["Accounts"], "Address"):
        addr, kind = r["Address"].strip().lower(), r["Type"]
        secret.add(addr)
        if kind == "Member":
            need(r["Member no."], f"Accounts: member address {addr} has no member number")
            holders[addr] = str(r["Member no."]).strip()
            secret.add(str(r["Name"]).strip())
        elif kind == "Co-op":
            holders[addr] = COOP_LABEL
        elif kind == "Lender":
            lenders[addr] = r["Name"].strip()
        else:
            raise Stop(f"Accounts: unknown type {kind!r} for {addr}")

    # Bids: the latest "Bids YYYY-MM-DD" sheet inside the month being reported.
    sheets = {}
    for s in wb.sheetnames:
        m = re.fullmatch(r"Bids (\d{4}-\d\d-\d\d)", s.strip())
        if m:
            sheets[date.fromisoformat(m[1])] = wb[s]
    usable = [d for d in sheets if (d.year, d.month) == (month_end.year, month_end.month)]
    need(usable, f'{path.name} has no "Bids {month_end:%Y-%m}-DD" sheet. '
         "Add the closing bids for the month; old bids are never reused.")
    bid_date = max(usable)
    ws = sheets[bid_date]
    title_dates = re.findall(r"\d{4}-\d\d-\d\d", str(ws["A1"].value or ""))
    need(all(t == bid_date.isoformat() for t in title_dates),
         f'Sheet "{ws.title}" is headed {title_dates}. Fix whichever date is wrong.')
    last_weekday = month_end - timedelta(days=max(0, month_end.weekday() - 4))
    if bid_date != last_weekday:
        warnings.append(f"Bids are dated {bid_date}; the last weekday of the month was {last_weekday}.")
    bids = {}
    for r in table(ws, "Facility ID"):
        for code, name in commodities.items():
            need(name in r, f'Sheet "{ws.title}" has no column "{name}"')
            if r[name] is not None:
                need(isinstance(r[name], (int, float)), f'{ws.title}: bid {r[name]!r} is not a number')
                bids[int(r["Facility ID"]), code] = Decimal(str(r[name]))
    return dict(commodities=commodities, facilities=facilities, holders=holders,
                lenders=lenders, secret=secret, bids=bids, bid_date=bid_date)


# ---------------------------------------------------------------- replay

def replay(events, cuts):
    """Run every event in order. Returns, for each cut-off instant, a copy of the open
    receipts; and for each interval between cut-offs, bushels moved by type, facility
    and commodity. All bushels are integers in hundredths."""
    live, snaps, moves, cur, i = {}, [], [], {}, 0

    void_txs = {e["tx"] for e in events
                if e["name"] == "ReceiptCancelled" and int(e["args"]["reason"]) == VOIDED}

    def move(kind, r, bu):
        k = (kind, r["f"], r["c"])
        cur[k] = cur.get(k, 0) + bu

    def snap():
        snaps.append({k: dict(v) for k, v in live.items()})
        moves.append(dict(cur))
        cur.clear()

    for e in events:
        while i < len(cuts) and e["utc"] >= cuts[i]:
            snap()
            i += 1
        n, a = e["name"], e["args"]
        if n in ("FacilityRegistered", "LenderApproved"):
            continue
        tid = int(a["tokenId"])
        where = f"receipt {tid}, block {e['block']}"
        if n == "Transfer":
            if a["from"] == ZERO or a["to"] == ZERO:
                continue                      # mint and burn: the Receipt* events carry these
            r = live[tid]
            need(r["h"] == a["from"] and r["p"] is None, f"Transfer does not fit the replay: {where}")
            r["h"] = a["to"]
        elif n == "ReceiptIssued":
            need(tid not in live, f"Issued twice: {where}")
            r = live[tid] = dict(h=a["holder"], f=int(a["facilityId"]), c=int(a["commodity"]),
                                 g=a["grade"], d=str(a["issueDate"]), b=int(a["bushels"]), p=None)
            # A replacement is minted in the same transaction as the void it corrects.
            move("corrections" if e["tx"] in void_txs else "issued", r, r["b"])
        elif n == "ReceiptPledged":
            need(live[tid]["p"] is None, f"Pledged twice: {where}")
            live[tid]["p"] = a["lender"]
        elif n == "PledgeReleased":
            need(live[tid]["p"] == a["lender"], f"Released by the wrong lender: {where}")
            live[tid]["p"] = None
        elif n == "PartialDelivery":
            r, bu = live[tid], int(a["bushels"])
            r["b"] -= bu
            need(r["b"] == int(a["remaining"]) and r["p"] is None,
                 f"Partial delivery does not fit the replay: {where}")
            move("loaded", r, -bu)
        elif n == "ReceiptCancelled":
            r, why = live.pop(tid), int(a["reason"])
            need(r["b"] == int(a["bushels"]) and r["p"] is None, f"Cancel does not fit the replay: {where}")
            need(why in (LOADED_OUT, SETTLED, VOIDED), f"Unknown cancel reason {why}: {where}")
            move({LOADED_OUT: "loaded", SETTLED: "settled", VOIDED: "corrections"}[why], r, -r["b"])
        else:
            raise Stop(f"Event {n} is not one this script knows. Ask whoever maintains the contract.")
    while i < len(cuts):
        snap()
        i += 1
    return snaps, moves


def check_state(path, events, snap, month_end):
    """The replay must land exactly on what the contract reported at the last block."""
    st = json.loads(path.read_text(encoding="utf-8"))
    need(st["contract"].lower() == events[0]["contract"], f"{path.name} is for a different contract")
    close = closes_at(month_end)
    gap = (close - parse_utc(st["blockTimeUtc"])).total_seconds()
    need(0 < gap <= 60, f"{path.name} was read at {st['blockTimeUtc']}, which is not the last block "
         f"before midnight Central ({close:%Y-%m-%dT%H:%M:%SZ})")
    for e in events:
        need((e["utc"] < close) == (e["block"] <= st["blockNumber"]),
             f"Block {e['block']} falls on different sides of month-end by time and by number")
    got = {c["function"]: int(c["result"], 16) for c in st["calls"]}
    n, bu = len(snap), sum(r["b"] for r in snap.values())
    need((n, bu) == (got["totalSupply()"], got["totalBushels()"]),
         f"REPLAY DOES NOT MATCH THE CONTRACT at {month_end}.\n"
         f"  replay:   {n} receipts, {bu / 100:,.2f} bu\n"
         f"  contract: {got['totalSupply()']} receipts, {got['totalBushels()'] / 100:,.2f} bu\n"
         "  The export is probably incomplete, or was pulled before the month closed.")
    return st["blockNumber"]


# ---------------------------------------------------------------- page

def build(args):
    need(re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", args.month), "Give the month as YYYY-MM, e.g. 2026-11")
    month_end = last_day(*map(int, args.month.split("-")))
    folder = Path(args.inputs)
    need(folder.is_dir(), f"No folder {folder}")

    events, dupes = read_events(one_file(folder, "receipt_events*.csv"))
    ref = read_reference(one_file(folder, "*reference*.xlsx"), month_end)
    state_file = folder / f"contract_state_{month_end}.json"
    need(state_file.exists(), f"No {state_file.name} in {folder}. It is the contract's own totals at the "
         "last block of the month, and the page is not built without it.")

    ends = month_ends(month_end, TREND_MONTHS)
    snaps, moves = replay(events, [closes_at(d) for d in ends])
    now, prior = snaps[-1], snaps[-2]
    block = check_state(state_file, events, now, month_end)
    checked = [month_end]
    prior_state = folder / f"contract_state_{ends[-2]}.json"
    if prior_state.exists():
        check_state(prior_state, events, prior, ends[-2])
        checked.append(ends[-2])
    if events[-1]["utc"] < closes_at(month_end):
        warnings.append(f"The last event in the export is {events[-1]['utc']:%Y-%m-%d %H:%M} UTC, before "
                        "month-end. Make sure it was pulled after midnight Central on the last day.")

    # Everything the open receipts refer to has to be in the workbook.
    missing = sorted({r["h"] for r in now.values()} - set(ref["holders"]))
    need(not missing, "These holders are not in the Accounts sheet. Add them and run again:\n  "
         + "\n  ".join(missing))
    missing = sorted({r["p"] for r in now.values() if r["p"]} - set(ref["lenders"]))
    need(not missing, "These lenders are not in the Accounts sheet:\n  " + "\n  ".join(missing))
    used = {(r["f"], r["c"]) for s in snaps for r in s.values()} | {k[1:] for m in moves for k in m}
    for f, c in sorted(used):
        need(f in ref["facilities"], f"Facility {f} has receipts but no licence line in force on {month_end}")
        need(c in ref["commodities"], f"Commodity code {c} is not in the Commodities sheet")

    fids, cids = sorted(ref["facilities"]), sorted(ref["commodities"])
    grid = lambda fn: [[fn(f, c) for c in cids] for f in fids]
    bushels = lambda s, f, c: sum(r["b"] for r in s.values() if (r["f"], r["c"]) == (f, c))
    count = lambda s, f, c: sum((r["f"], r["c"]) == (f, c) for r in s.values())

    lender_ids = sorted(ref["lenders"], key=lambda a: -sum(r["b"] for r in now.values() if r["p"] == a))
    receipts = []
    for tid, r in sorted(now.items()):
        day = datetime.strptime(r["d"], "%Y%m%d").date()
        age = (month_end - day).days
        need(age >= 0, f"Receipt {tid} is dated {day}, after month-end")
        bid = ref["bids"].get((r["f"], r["c"]))
        cents = None if bid is None else int((r["b"] * bid).quantize(Decimal(1), ROUND_HALF_UP))
        receipts.append([tid, fids.index(r["f"]), cids.index(r["c"]), r["g"], r["b"],
                         ref["holders"][r["h"]], day.isoformat(), age,
                         lender_ids.index(r["p"]) if r["p"] else -1, cents if r["p"] else None])
    no_bid = [r[0] for r in receipts if r[8] >= 0 and r[9] is None]
    if no_bid:
        warnings.append("No posted bid where the grain sits, so these pledged receipts are left out of the "
                        f"dollar value (the page says so): {no_bid}")

    shown = [i for i, s in enumerate(snaps) if s]      # skip month-ends before go-live
    data = dict(
        customer="Chippewa Bend Grain Cooperative", month=args.month,
        monthEnd=month_end.isoformat(), priorEnd=ends[-2].isoformat(),
        bidDate=ref["bid_date"].isoformat(), block=block,
        commodities=[ref["commodities"][c] for c in cids],
        facilities=[dict(name=x["name"], cap=x["permanent"] + x["temp"], temp=x["temp"], tempNote=x["temp_note"])
                    for x in (ref["facilities"][f] for f in fids)],
        lenders=[ref["lenders"][a] for a in lender_ids],
        bids=grid(lambda f, c: str(ref["bids"][f, c]) if (f, c) in ref["bids"] else None),
        receipts=receipts,
        trend=[dict(end=ends[i].isoformat(), bu=grid(lambda f, c: bushels(snaps[i], f, c))) for i in shown],
        prior=dict(n=grid(lambda f, c: count(prior, f, c)), bu=grid(lambda f, c: bushels(prior, f, c)),
                   pledged=grid(lambda f, c: sum(r["b"] for r in prior.values()
                                                 if r["p"] and (r["f"], r["c"]) == (f, c)))),
        moves={k: grid(lambda f, c: moves[-1].get((k, f, c), 0)) for k in MOVES},
    )
    # Opening + movements = closing, in every location and commodity.
    for i in range(len(fids)):
        for j in range(len(cids)):
            need(data["prior"]["bu"][i][j] + sum(data["moves"][k][i][j] for k in MOVES)
                 == data["trend"][-1]["bu"][i][j], f"Movements do not foot at {fids[i]}/{cids[j]}")

    template = (HERE / "dashboard_template.html").read_text(encoding="utf-8")
    logo = (HERE / "millrace_logo.svg").read_text(encoding="utf-8")
    html = (template.replace("<!--LOGO-->", logo)
            .replace("__TITLE__", f"Chippewa Bend receipts, {month_end:%B %Y}")
            .replace("__DATA__", json.dumps(data, separators=(",", ":")).replace("<", "\\u003c")))

    # The bank gets this file: no member name and no ledger address may be in it.
    low = html.lower()
    leaks = [s for s in ref["secret"] if s.lower() in low or json.dumps(s)[1:-1].lower() in low]
    need(not leaks and not re.search(r"0x[0-9a-f]{40}", low), f"Member names or addresses in the page: {leaks}")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    target = out / f"Chippewa_Bend_Receipts_{args.month}.html"
    tmp = target.with_suffix(".tmp")
    tmp.write_text(html, encoding="utf-8")
    os.replace(tmp, target)

    tot = sum(r[4] for r in receipts)
    pl = sum(r[4] for r in receipts if r[8] >= 0)
    fmt = lambda x: f"{x / 100:>18,.2f}"
    print(f"Export: {len(events):,} events ({dupes} repeated rows dropped), last {events[-1]['utc']:%Y-%m-%d %H:%M} UTC")
    print("Replay matches the contract at " + " and ".join(str(d) for d in checked))
    print(f"\n  Open {ends[-2]}   {fmt(sum(r['b'] for r in prior.values()))}   {len(prior)} receipts")
    for k in MOVES:
        print(f"  {k:<15}   {fmt(sum(v for (kk, _, _), v in moves[-1].items() if kk == k))}")
    print(f"  Open {month_end}   {fmt(tot)}   {len(now)} receipts")
    print(f"  Pledged           {fmt(pl)}   {100 * pl / tot if tot else 0:.1f}%")
    print(f"\nBids used: {ref['bid_date']}")
    for w in warnings:
        print("CHECK: " + w)
    print(f"Wrote {target}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Build the monthly warehouse receipts dashboard.")
    p.add_argument("month", help="month to report, YYYY-MM")
    p.add_argument("--inputs", default=str(HERE / "inputs"), help="folder with the month's files (default: inputs/ beside this script)")
    p.add_argument("--out", default=".", help="where to write the page (default: current folder)")
    try:
        build(p.parse_args())
    except Stop as err:
        sys.exit(f"STOPPED, nothing written.\n{err}")
```

## dashboard\_build/dashboard\_template.html

[Open the file](output/dashboard_build/dashboard_template.html) · web page, 25 KB

```
__TITLE__ 

   Location   
   Commodity   
   Show everything 
   Print 

    This page needs JavaScript, which is on by default in Chrome and Edge.

    Bushels outstanding by location, against licensed capacity

      Receipted grain only.  Open storage and company grain without a receipt are not counted, so this is not how full the elevator is.

     Partial load-outs are in Loaded out. A void and its replacement are shown only under Corrections, not under Issued or Loaded out.

 Month-end bushels outstanding

 Table in whole bushels 

    Pledged, by lender

    Age of open receipts

    Open receipts

      Search  

      Prepared by
```

## dashboard\_build/millrace\_logo.svg

[Open the file](output/dashboard_build/millrace_logo.svg) · drawing (SVG), 1 KB

```
Millrace 
   LEDGER
```

## dashboard\_build/README.md

[Open the file](output/dashboard_build/README.md) · text, 3 KB

# Chippewa Bend receipts dashboard: month-end run

Builds one HTML file from the month's files. Needs Python 3 with openpyxl, both already on `mrl-ops-01`. No network.

## Each month

1. After midnight Central on the last day, put these in `inputs/` beside the script (create the folder the first time):

   | File | What to do |
   |---|---|
   | `receipt_events_chippewa_bend.csv` | Replace with a fresh full export, deployment to now. Pull it after the month has closed. |
   | `contract_state_YYYY-MM-DD.json` | Add the one for the last day of the month, e.g. `contract_state_2026-11-30.json`. Same layout as October's, read at the last block before midnight Central (05:59:55Z or so in winter, 04:59:55Z in summer). Leave last month's in place and the opening is checked too. |
   | `chippewa_bend_reference.xlsx` | Add a sheet named `Bids YYYY-MM-DD` with the closing bids for the month, laid out like October's, and put the same date in its title row. Add any new members or wallets to Accounts, and any license changes to Facilities as a new line with its effective date. |

2. Run it for the month being reported:

       python3 build_dashboard.py 2026-11

   It writes `Chippewa_Bend_Receipts_2026-11.html` in the current folder. `--inputs DIR` and `--out DIR` change the folders.

3. Compare the opening line on screen with last month's closing, read any `CHECK:` lines, open the page, and send only the HTML file. The workbook and the export identify members.

Nothing in the script needs editing from month to month. The trend always shows the last 13 month-ends.

## If it says STOPPED

Nothing was written. The message says what to fix. The usual ones:

- **Replay does not match the contract.** The export is incomplete or was pulled too early. Pull it again. If it still differs, ask Daniel.
- **Holders are not in the Accounts sheet.** A new member or a new phone. Add the address, type and member number.
- **No Bids sheet for the month**, or its title carries another date. Old bids are never reused.
- **Not the last block before midnight Central.** The state file was read at the wrong block.

## How the numbers are made

- Repeated rows are dropped on `tx_hash` + `log_index`, and events replay in block order, then log index.
- Months close at midnight Central, daylight saving included.
- A void (reason 3) and the receipt issued in the same transaction both go to Corrections, each in its own location and commodity.
- Capacity is the license line in force at month-end, plus temporary storage if month-end falls inside its approval dates.
- Pledged value is bushels times the posted bid at the receipt's location, rounded to the cent on each receipt. A pledged receipt with no posted bid is left out of the value, and both the page and the script say so.
- Age is month-end minus the date on the receipt.
- The build fails if a member name or a ledger address would appear in the page.

Files to keep together: `build_dashboard.py`, `dashboard_template.html`, `millrace_logo.svg`.
