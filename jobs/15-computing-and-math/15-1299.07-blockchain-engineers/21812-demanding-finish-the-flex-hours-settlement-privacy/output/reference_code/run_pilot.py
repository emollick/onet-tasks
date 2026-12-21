#!/usr/bin/env python3
"""
run_pilot.py - makes and checks a 1.0 settlement for each of the 18 pilot
settlements (6 events x 3 aggregators), from the MDMS extract.

    python3 run_pilot.py ../../inputs/mdms_event_extract.xlsx \
            --ledger ../../inputs/pilot_ledger_export.jsonl

Writes two files:
  vectors/pilot_18_proofs.json         commitments and proofs only. Slots are in
                                       random order; keys and blinding are fresh
                                       and are thrown away. No amount in it.
  --internal DIR/pilot_18_results.csv  the amounts. Customer energy usage data,
                                       and not for aggregators: see CEUD-07.

The pilot meter keys are not needed and are not read.
"""
import argparse
import csv
import datetime
import hashlib
import json
import os
import secrets
import time
import xml.etree.ElementTree as ET
import zipfile

import flexhours as fh
from channel import Channel
from headend import HeadEnd, check_packet, recheck_credits

AGG = {"Northbeam Flex": "NBF", "Harborline Energy Services": "HES", "Twin Ports Load Partners": "TPL"}
RATE, SEASON, CHANNEL = 350, "P2026", "flexhours-pilot-rerun"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def read_xlsx(path):
    """Sheet name -> list of dicts. Enough of the format for the MDMS extract."""
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        shared = ["".join(t.text or "" for t in si.iter(NS + "t"))
                  for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    out = {}
    for sh in ET.fromstring(z.read("xl/workbook.xml")).iter(NS + "sheet"):
        target = rels[sh.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")]
        root, rows = ET.fromstring(z.read("xl/" + target.lstrip("/").replace("xl/", "", 1))), []
        for row in root.iter(NS + "row"):
            cells = {}
            for c in row.iter(NS + "c"):
                col = "".join(ch for ch in c.get("r") if ch.isalpha())
                v, t = c.find(NS + "v"), c.get("t")
                if t == "inlineStr":
                    cells[col] = "".join(x.text or "" for x in c.iter(NS + "t"))
                elif v is not None:
                    cells[col] = shared[int(v.text)] if t == "s" else v.text
            rows.append(cells)
        head = rows[0] if rows else {}
        out[sh.get("name")] = [{head[k]: r.get(k) for k in head} for r in rows[1:]]
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("extract")
    ap.add_argument("--ledger", help="pilot ledger export, to compare with what was paid")
    ap.add_argument("--proofs", default=os.path.join(here, "vectors", "pilot_18_proofs.json"))
    ap.add_argument("--internal", default=os.path.join(here, "..", "internal_figures"))
    args = ap.parse_args()

    x = read_xlsx(args.extract)
    who = {p["meter_no"]: p for p in x["Participants"]}
    read = {(r["event_id"], r["meter_no"]): (int(r["baseline_wh"]), int(r["actual_wh"])) for r in x["Event_Readings"]}
    events = [(e["event_id"], datetime.datetime(1899, 12, 30) + datetime.timedelta(days=float(e["date"])))
              for e in x["Events"]]
    paid = {}
    if args.ledger:
        with open(args.ledger) as f:
            for t in map(json.loads, f):
                if t["type"] == "SETTLE":
                    paid[(t["event_id"], t["aggregator"])] = (t["net_wh"], int(t["payment_usd"].replace(".", "")))

    ch = Channel(CHANNEL, AGG.values())
    he = HeadEnd(ch)
    slot = {}
    for name, code in AGG.items():
        ms = [m for m, p in who.items() if p["aggregator"] == name]
        secrets.SystemRandom().shuffle(ms)
        slot.update({m: "%s-%04d" % (code, i) for i, m in enumerate(ms, 1)})
        ch.put_roster("VPL", 0, {"season": SEASON, "agg": code, "version": 1, "file_sha256": secrets.token_hex(32),
                                 "slots": [slot[m] for m in ms]})

    results, public = [], []
    for ev, day in events:
        t0 = int(day.replace(tzinfo=datetime.timezone.utc).timestamp())
        ch.put_event("VPL", t0, {"event_id": ev, "season": SEASON, "mode": "LIVE", "rate": RATE,
                                 "notice_ts": t0 + 1, "start_ts": t0 + 2, "end_ts": t0 + 3})
        for name, code in AGG.items():
            ms = sorted((m for m in who if who[m]["aggregator"] == name), key=slot.get)
            b = {slot[m]: read[(ev, m)][0] for m in ms}
            a = {slot[m]: read[(ev, m)][1] for m in ms}
            t = time.time()
            he.baselines(t0, ev, code, b)
            he.readings(t0 + 10, ev, code, a)
            sent = he.credits(t0 + 20, ev, code, b)                 # the model chaincode verifies every proof here
            t_make = time.time() - t
            # Pilot figures are worked out here for the books, not released, so the gate is off.
            pk = he.settle(t0 + 30, SEASON, code, ev, "%s/%s/1" % (ev, code), enforce_gate=False)
            t = time.time()
            recheck_credits(ch, sent)                               # the aggregator, from its own copy
            p = check_packet(ch, code, pk)
            t_check = time.time() - t
            # Independent of the protocol: the tariff applied straight to the MDMS values.
            due = sum(max(0, b[s] - a[s]) for s in b)
            assert p["M"] == str(RATE * due) and p["cents_due"] == (due * RATE + 500) // 1000
            net = sum(b[s] - a[s] for s in b)
            p_net, p_cents = paid.get((ev, name), (net, (net * RATE + 500) // 1000))
            assert p_net == net
            results.append({"event_id": ev, "aggregator": name, "customers": len(b), "net_wh_paid_on": net,
                            "credited_wh_1_0": due, "paid_usd": "%.2f" % (p_cents / 100),
                            "due_usd_1_0": "%.2f" % (p["cents_due"] / 100),
                            "difference_usd": "%.2f" % ((p["cents_due"] - p_cents) / 100), "proofs_verified": len(b)})
            h, blob = sent[0]
            public.append({"event_id": ev, "agg": code, "season": SEASON, "channel": CHANNEL,
                           "rows": [dict(r, C_B=ch.get("BASE", ev, r["slot"])["C"], C_A=ch.get("READ", ev, r["slot"])["C"],
                                         proof=blob[i * fh.PROOF_LEN:(i + 1) * fh.PROOF_LEN].hex())
                                    for i, r in enumerate(h["rows"])],
                           "items_digest": ch.get("SETTLE", p["settlement_id"])["items_digest"],
                           "C_M": ch.get("SETTLE", p["settlement_id"])["C_M"], "expect": "accept"})
            for r in public[-1]["rows"]:
                r.pop("salt")                                       # no use without the key, which is gone
            print("%s %-27s %3d proofs  make %5.1f s  check %5.1f s  OK" % (ev, name, len(b), t_make, t_check))

    os.makedirs(args.internal, exist_ok=True)
    with open(os.path.join(args.internal, "pilot_18_results.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, list(results[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(results)
    with open(args.proofs, "w", newline="\n") as f:
        json.dump({"about": "The 18 pilot settlements re-run under protocol 1.0: commitments and proofs only. "
                            "Amounts are customer energy usage data and are deliberately not here.",
                   "protocol": fh.PROTOCOL, "H": fh.enc(fh.H).hex(), "settlements": public}, f, separators=(",", ":"))
        f.write("\n")
    tot = [sum(int(r[k].replace(".", "")) for r in results) for k in ("paid_usd", "due_usd_1_0", "difference_usd")]
    print("18 settlements verified. Paid %.2f, due %.2f, difference %.2f" % tuple(v / 100 for v in tot))


if __name__ == "__main__":
    main()
