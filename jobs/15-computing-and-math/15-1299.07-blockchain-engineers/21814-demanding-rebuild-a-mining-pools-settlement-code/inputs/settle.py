#!/usr/bin/env python3
"""
settle.py  --  monthly pool settlement

  python3 settle.py 2026-02            work it out, print the summary
  python3 settle.py 2026-02 --write    same, and write settlement_2026-02.json
  python3 settle.py 2026-02 --write --force    write over an existing file
  python3 settle.py --preview 2026-02-14       what a block found now would pay

2023-05-19 rp  first version, replaces the spreadsheet
2023-11-02 rp  hosts added
2024-04-22 rp  halving, nothing to change, reward comes from the node
2024-09-10 rp  associates at 3%
2025-02-03 rp  founding members half fee
2025-06-12 rp  minimum payout down to 0.005 (amendment 1)
2025-08-30 rp  --preview for the field guys
2025-10-07 ng  json output instead of the three csv files
"""
import calendar
import json
import os
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))

FEE_MEMBER = 0.02
FEE_ASSOC = 0.03
WINDOW = 2            # times network difficulty
MATURE = 100
MIN_PAY = 500000      # sats
CENTRAL = -6 * 3600
COIN = "BTC"


class SettleError(Exception):
    pass


# ---------------------------------------------------------------- roster
MEMBERS = {}
HOSTS = {}
SITES = {}

_r = json.load(open(os.path.join(BASE, "roster.json")))
for _m in _r["members"]:
    MEMBERS[_m["id"]] = _m
for _h in _r["hosts"]:
    HOSTS[_h["id"]] = _h
for _s in _r["sites"]:
    if _s["pool"] == "sha256d":
        SITES[_s["site"]] = _s

SHARES = None
NODE = None


# ---------------------------------------------------------------- loading
def load_shares():
    # {utc hour epoch: {site: difficulty}}
    global SHARES
    if SHARES is not None:
        return SHARES
    SHARES = {}
    f = open(os.path.join(BASE, "shares.csv"))
    f.readline()
    for line in f:
        hour, algo, site, accepted, diff = line.strip().split(",")
        if algo != "sha256d":
            continue
        t = calendar.timegm(time.strptime(hour, "%Y-%m-%d %H:%M")) - CENTRAL
        if t not in SHARES:
            SHARES[t] = {}
        SHARES[t][site] = float(diff)
    f.close()
    return SHARES


def load_node():
    global NODE
    if NODE is None:
        NODE = json.load(open(os.path.join(BASE, "node_export.json")))
    return NODE


def epoch(s):
    return calendar.timegm(time.strptime(s, "%Y-%m-%dT%H:%M:%SZ"))


def iso(t):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


def month_close(period):
    # midnight Central at the end of the month, as utc epoch
    y, m = int(period[:4]), int(period[5:7])
    m += 1
    if m == 13:
        y, m = y + 1, 1
    return calendar.timegm((y, m, 1, 0, 0, 0)) - CENTRAL


def prev_period(period):
    y, m = int(period[:4]), int(period[5:7])
    m -= 1
    if m == 0:
        y, m = y - 1, 12
    return "%04d-%02d" % (y, m)


def tip_at(t):
    want = iso(t)
    for row in load_node()["tips"]:
        if row["utc"] == want:
            return row[COIN]
    raise SettleError("no chain tip for " + want)


# ---------------------------------------------------------------- the month
def settle_month(period):
    shares = load_shares()
    node = load_node()

    prevf = os.path.join(BASE, "settlement_%s.json" % prev_period(period))
    if not os.path.exists(prevf):
        raise SettleError("no settlement file for " + prev_period(period))
    prev = json.load(open(prevf))

    close = month_close(period)
    prev_close = month_close(prev_period(period))
    tip = tip_at(close)

    bal = dict(prev["balances"].get(COIN, {}))
    credited = list(prev["credited"])
    lines = []
    blocks = []
    fee_total = 0
    rem_total = 0

    hours = sorted(shares.keys(), reverse=True)

    for b in sorted(node["blocks"], key=lambda x: x["found_utc"]):
        if b["coin"] != COIN:
            continue
        if b["hash"] in credited:
            continue
        found = epoch(b["found_utc"])
        if found >= close:
            continue
        if b["confirmations"] == -1:
            if found >= prev_close:
                blocks.append({"coin": COIN, "height": b["height"],
                               "hash": b["hash"], "status": "orphan"})
            continue
        if tip - b["height"] + 1 < MATURE:
            blocks.append({"coin": COIN, "height": b["height"],
                           "hash": b["hash"], "status": "pending"})
            continue

        # walk back from the hour the block was found in
        need = WINDOW * float(b["difficulty"])
        fh = found - found % 3600
        w = {}
        got = 0.0
        for h in hours:
            if h > fh:
                continue
            tot = 0.0
            for s in shares[h]:
                tot += shares[h][s]
            if got + tot >= need:
                part = (need - got) / tot
                for s in shares[h]:
                    w[s] = w.get(s, 0.0) + shares[h][s] * part
                got = need
                break
            for s in shares[h]:
                w[s] = w.get(s, 0.0) + shares[h][s]
            got += tot

        total = 0.0
        for s in sorted(w):
            total += w[s]
        reward = b["reward"] / 1e8
        used = 0
        for s in sorted(w):
            site = SITES[s]
            mem = MEMBERS[site["member"]]
            gross = round(reward * w[s] / total, 8)
            if mem["class"] == "associate":
                rate = FEE_ASSOC
            elif mem.get("founding"):
                rate = FEE_MEMBER / 2
            else:
                rate = FEE_MEMBER
            fee = round(gross * rate, 8)
            if site["host"]:
                host = round(gross * site["host_pct"] / 100, 8)
            else:
                host = 0.0
            net = gross - fee - host
            ln = {"coin": COIN, "height": b["height"], "site": s,
                  "member": site["member"],
                  "gross": int(gross * 1e8), "fee": int(fee * 1e8),
                  "host": int(host * 1e8), "net": int(net * 1e8)}
            lines.append(ln)
            bal[site["member"]] = bal.get(site["member"], 0) + ln["net"]
            if site["host"]:
                bal[site["host"]] = bal.get(site["host"], 0) + ln["host"]
            fee_total += ln["fee"]
            used += ln["net"] + ln["host"] + ln["fee"]
        rem_total += b["reward"] - used
        credited.append(b["hash"])
        blocks.append({"coin": COIN, "height": b["height"],
                       "hash": b["hash"], "status": "credited"})

    # pay anybody over the minimum, carry the rest
    payouts = []
    for p in sorted(bal):
        if bal[p] == 0:
            continue
        who = MEMBERS[p] if p in MEMBERS else HOSTS[p]
        addr = who["addresses"].get(COIN)
        if not addr:
            st = "HOLD"
        elif bal[p] >= MIN_PAY:
            st = "PAY"
        else:
            st = "CARRY"
        payouts.append({"coin": COIN, "payee": p, "address": addr,
                        "amount": bal[p], "status": st})
        if st == "PAY":
            bal[p] = 0

    return {"period": period, "closed_at_utc": iso(close),
            "blocks": blocks, "lines": lines,
            "pool": {COIN: {"fee": fee_total, "remainder": rem_total}},
            "payouts": payouts,
            "balances": {COIN: dict((k, bal[k]) for k in sorted(bal))},
            "credited": credited}


# ---------------------------------------------------------------- preview
def preview(day):
    # same thing as above but for a pretend block at noon on that day,
    # uses the last block's difficulty and 3.125
    shares = load_shares()
    node = load_node()
    last = [b for b in node["blocks"] if b["coin"] == COIN][-1]
    found = calendar.timegm(time.strptime(day + " 12:00", "%Y-%m-%d %H:%M")) - CENTRAL
    need = WINDOW * float(last["difficulty"])
    w = {}
    got = 0.0
    for h in sorted(shares.keys(), reverse=True):
        if h > found:
            continue
        tot = sum(shares[h].values())
        if got + tot >= need:
            part = (need - got) / tot
            for s in shares[h]:
                w[s] = w.get(s, 0.0) + shares[h][s] * part
            got = need
            break
        for s in shares[h]:
            w[s] = w.get(s, 0.0) + shares[h][s]
        got += tot
    print("block on %s at noon, reward 3.125" % day)
    for s in sorted(w):
        site = SITES[s]
        mem = MEMBERS[site["member"]]
        gross = 3.125 * w[s] / got
        if mem["class"] == "associate":
            rate = FEE_ASSOC
        elif mem.get("founding"):
            rate = FEE_MEMBER / 2
        else:
            rate = FEE_MEMBER
        net = gross - gross * rate
        if site["host"]:
            net = net - gross * site["host_pct"] / 100
        print("  %s %-34s %.8f" % (s, mem["name"], net))


# ---------------------------------------------------------------- output
def write_file(res, force=False):
    fn = os.path.join(BASE, "settlement_%s.json" % res["period"])
    if os.path.exists(fn) and not force:
        raise SettleError(os.path.basename(fn) + " is already there, use --force")
    f = open(fn, "w")
    json.dump(res, f, indent=1)
    f.write("\n")
    f.close()
    return fn


def print_summary(res):
    print("settlement %s   closed %s" % (res["period"], res["closed_at_utc"]))
    for b in res["blocks"]:
        print("  block %d  %s" % (b["height"], b["status"]))
    print("  pool fee   %.8f" % (res["pool"][COIN]["fee"] / 1e8))
    paid = 0
    for p in res["payouts"]:
        print("  %-5s %14.8f  %s" % (p["payee"], p["amount"] / 1e8, p["status"]))
        if p["status"] == "PAY":
            paid += p["amount"]
    print("TOTAL PAID %.8f BTC" % (paid / 1e8))


def main(argv):
    if len(argv) == 2 and argv[0] == "--preview":
        preview(argv[1])
        return 0
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1 or len(args[0]) != 7:
        sys.stderr.write("usage: settle.py YYYY-MM [--write [--force]]\n")
        return 2
    try:
        res = settle_month(args[0])
        if "--write" in argv:
            write_file(res, "--force" in argv)
    except SettleError as e:
        sys.stderr.write("settle: %s\n" % e)
        return 2
    print_summary(res)
    if not [b for b in res["blocks"] if b["status"] == "credited"]:
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
