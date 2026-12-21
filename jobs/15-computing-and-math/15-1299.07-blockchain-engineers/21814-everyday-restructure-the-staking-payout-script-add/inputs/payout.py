#!/usr/bin/env python3
# payout.py - Latir Ridge Staking monthly payouts
#
#   python3 payout.py 2026-11
#
# WG 3/2024  first version, tezos only
# WG 11/2024 mina added (copied the tezos part, TODO merge these some day)
# WG 2/2025  KT1 stuff
# WG 6/2025  foundation memo
# CP 1/2026  hold + payto columns
#
# run it from the folder with the exports in it. writes to out/
import csv
import datetime
import hashlib
import json
import os
import sys
from decimal import Decimal

BAKER = "tz1ZJHfpgPZYSvxdYou86w9GZCHG17Ui9qok"
MINA_BP = "B62qqHn8CNET9nXF1EvFavXN6PQHsXGrR2AkJLGELE1uxGAb8aPaTaT"

TEZ_FEE = 1000          # bps
TEZ_MIN = 500000        # mutez
TEZ_MIN_KT = 1000000    # KT1s cost more to send to
TEZ_DUST = 50000000     # under 50 tez delegated we don't bother, says so on the site
MINA_FEE = 500
MINA_FDN_FEE = 800
MINA_MIN = 1000000000
MINA_TXFEE = "0.01"

rows = []
tot = {}
names = {}
carry = {}
newcarry = []
DEBUG = False


def fmt(n, d):
    s = str(n).rjust(d + 1, "0")
    return s[:-d] + "." + s[-d:]


# not used any more, kept for the 2024 statements
def old_fee(x):
    return round(x * 0.1, 6)


def prevmonth(m):
    y, mo = m.split("-")
    y = int(y)
    mo = int(mo) - 1
    if mo == 0:
        mo = 12
        y = y - 1
    return "%d-%02d" % (y, mo)


def main():
    global rows, tot, carry, names
    if len(sys.argv) != 2:
        print("usage: payout.py YYYY-MM")
        sys.exit(1)
    month = sys.argv[1]
    datetime.datetime.strptime(month, "%Y-%m")
    if not os.path.exists("out"):
        os.mkdir("out")

    # last month's carry. looks in out/ first then here
    p = "carry_" + prevmonth(month) + ".csv"
    if os.path.exists("out/" + p):
        cf = open("out/" + p)
    elif os.path.exists(p):
        cf = open(p)
    else:
        print("no carry file for " + prevmonth(month) + ", stopping")
        sys.exit(1)
    for r in csv.DictReader(cf):
        carry[(r["network"], r["address"])] = int(r["amount"])
    cf.close()

    dl = {}
    for r in csv.DictReader(open("delegators.csv", encoding="utf-8")):
        dl[(r["network"], r["address"])] = r

    print("Latir Ridge payouts " + month)
    print("")

    # ------------------------------------------------------------------
    # TEZOS
    # ------------------------------------------------------------------
    data = json.load(open("tezos_cycles.json"))
    rows = []
    tot = {}
    ncyc = 0
    pool_total = 0
    skipped = 0
    for c in data["cycles"]:
        if c["endTime"][:7] != month:
            continue
        ncyc = ncyc + 1
        pool = int(c["delegatedRewards"])
        pool_total = pool_total + pool
        whole = int(c["ownDelegated"]) + int(c["externalDelegated"])
        for d in c["delegators"]:
            a = d["address"]
            bal = int(d["delegatedBalance"])
            if a == BAKER:
                continue
            if bal < TEZ_DUST:
                skipped = skipped + 1
                continue
            if ("tezos", a) in dl:
                name = dl[("tezos", a)]["name"]
                if dl[("tezos", a)]["fee_bps"] != "":
                    bps = int(dl[("tezos", a)]["fee_bps"])
                else:
                    bps = TEZ_FEE
            else:
                # anybody can delegate to us without asking
                name = ""
                bps = TEZ_FEE
            gross = pool * bal // whole
            fee = gross * bps // 10000
            net = gross - fee
            rows.append([c["cycle"], a, name, fmt(bal, 6), fmt(gross, 6), bps, fmt(fee, 6), fmt(net, 6)])
            if a not in tot:
                tot[a] = 0
            tot[a] = tot[a] + net
            if DEBUG:
                print(c["cycle"], a, gross, fee, net)

    f = open("out/tezos_" + month + "_statement.csv", "w", newline="", encoding="utf-8")
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["cycle", "address", "name", "delegated", "gross", "fee_bps", "fee", "net"])
    for r in rows:
        w.writerow(r)
    f.close()

    # people who left but still have something coming
    for k in carry:
        if k[0] == "tezos" and k[1] not in tot:
            tot[k[1]] = 0

    batch = []
    paid = 0
    carried = 0
    ncarried = 0
    for a in sorted(tot):
        due = tot[a] + carry.get(("tezos", a), 0)
        if due == 0:
            continue
        hold = False
        payto = a
        if ("tezos", a) in dl:
            if dl[("tezos", a)]["status"] == "hold":
                hold = True
            if dl[("tezos", a)]["payto"] != "":
                payto = dl[("tezos", a)]["payto"]
        if payto[:3] == "KT1":
            m = TEZ_MIN_KT
        else:
            m = TEZ_MIN
        if hold or due < m:
            newcarry.append(["tezos", a, due])
            carried = carried + due
            ncarried = ncarried + 1
            continue
        if payto[:3] == "KT1":
            batch.append({"destination": payto, "amount": fmt(due, 6), "fee": "0.0015", "gas-limit": "4000", "storage-limit": "0"})
        else:
            batch.append({"destination": payto, "amount": fmt(due, 6)})
        paid = paid + due
    # this is the file for: octez-client multiple transfers from baker using <file>
    f = open("out/tezos_" + month + "_batch.json", "w")
    json.dump(batch, f, indent=2)
    f.write("\n")
    f.close()

    print("TEZOS")
    print("  cycles          %d" % ncyc)
    print("  pool            %s tez" % fmt(pool_total, 6))
    print("  payments        %d" % len(batch))
    print("  paid            %s tez" % fmt(paid, 6))
    print("  carried         %d, %s tez" % (ncarried, fmt(carried, 6)))
    print("  too small       %d lines" % skipped)
    print("")

    # ------------------------------------------------------------------
    # MINA
    # ------------------------------------------------------------------
    data = json.load(open("mina_epochs.json"))
    rows = []
    tot = {}
    nep = 0
    eps = []
    nblk = 0
    pool_total = 0
    for e in data["epochs"]:
        if e["end"][:7] != month:
            continue
        nep = nep + 1
        eps.append(e["epoch"])
        cb = 0
        pool = 0
        for b in e["blocks"]:
            if not b["canonical"]:
                continue
            nblk = nblk + 1
            cb = cb + int(b["coinbase"])
            # snark work comes out of what we keep from the block
            pool = pool + int(b["coinbase"]) + int(b["txFees"]) - int(b["snarkFees"])
        pool_total = pool_total + pool
        whole = 0
        for d in e["stakes"]:
            # ledger has these in MINA not nanomina
            whole = whole + int(Decimal(d["balance"]) * 1000000000)
        for d in e["stakes"]:
            a = d["pk"]
            bal = int(Decimal(d["balance"]) * 1000000000)
            if a == MINA_BP:
                continue
            name = ""
            bps = MINA_FEE
            kind = ""
            if ("mina", a) in dl:
                name = dl[("mina", a)]["name"]
                kind = dl[("mina", a)]["kind"]
                if dl[("mina", a)]["fee_bps"] != "":
                    bps = int(dl[("mina", a)]["fee_bps"])
            if kind == "foundation":
                # foundation delegation: 8% and coinbase only, no tx fees, see their policy
                bps = MINA_FDN_FEE
                gross = cb * bal // whole
                net = (cb * (10000 - bps) // 10000) * bal // whole
            else:
                # mina the fee comes off the pool first, THEN split. not like tezos
                gross = pool * bal // whole
                net = (pool * (10000 - bps) // 10000) * bal // whole
            fee = gross - net
            rows.append([e["epoch"], a, name, fmt(bal, 9), fmt(gross, 9), bps, fmt(fee, 9), fmt(net, 9)])
            if a not in tot:
                tot[a] = 0
            tot[a] = tot[a] + net

    f = open("out/mina_" + month + "_statement.csv", "w", newline="", encoding="utf-8")
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["epoch", "pk", "name", "stake", "gross", "fee_bps", "fee", "net"])
    for r in rows:
        w.writerow(r)
    f.close()

    for k in carry:
        if k[0] == "mina" and k[1] not in tot:
            tot[k[1]] = 0

    if len(eps) == 1:
        memo = "LRS epoch %d" % eps[0]
    elif len(eps) > 1:
        memo = "LRS epochs %d-%d" % (eps[0], eps[-1])
    else:
        memo = "LRS " + month
    batch = []
    paid = 0
    carried = 0
    ncarried = 0
    # mina stays in ledger order, not sorted
    for a in tot:
        due = tot[a] + carry.get(("mina", a), 0)
        if due == 0:
            continue
        hold = False
        payto = a
        me = memo
        if ("mina", a) in dl:
            if dl[("mina", a)]["status"] == "hold":
                hold = True
            if dl[("mina", a)]["payto"] != "":
                payto = dl[("mina", a)]["payto"]
            if dl[("mina", a)]["kind"] == "foundation":
                # they match us up by md5 of our key. 32 chars, just fits
                me = hashlib.md5(MINA_BP.encode()).hexdigest()
        if hold or due < MINA_MIN:
            newcarry.append(["mina", a, due])
            carried = carried + due
            ncarried = ncarried + 1
            continue
        batch.append([payto, fmt(due, 9), MINA_TXFEE, me])
        paid = paid + due
    f = open("out/mina_" + month + "_batch.csv", "w")
    f.write("receiver,amount,fee,memo\n")
    for b in batch:
        f.write(",".join(b) + "\n")
    f.close()

    print("MINA")
    print("  epochs          %d" % nep)
    print("  blocks          %d" % nblk)
    print("  pool            %s mina" % fmt(pool_total, 9))
    print("  payments        %d" % len(batch))
    print("  paid            %s mina" % fmt(paid, 9))
    print("  carried         %d, %s mina" % (ncarried, fmt(carried, 9)))
    print("")

    # ------------------------------------------------------------------
    f = open("out/carry_" + month + ".csv", "w")
    f.write("network,address,amount\n")
    for r in newcarry:
        f.write("%s,%s,%d\n" % (r[0], r[1], r[2]))
    f.close()
    print("wrote out/carry_" + month + ".csv (%d rows)" % len(newcarry))


if __name__ == "__main__":
    main()
