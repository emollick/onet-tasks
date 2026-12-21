#!/usr/bin/env python3
"""
Build the Cutler Bay farm-payments dashboard from the Monday log dump.

    python3 build_dashboard.py --in inputs --out output

Needs Python 3.9+ and openpyxl (on Windows also: pip install tzdata).

Reads from --in (same names every week)
    polygon_logs.csv, base_logs.csv        Monday dump
    deployments.json                       refresh as_of and both balances with every dump
    grower_payout_profiles.csv             add a row when a farm joins
    cutlerbay_invoice_register.xlsx        fresh export from Frank (gives cooler, product, PO, AWB)

Writes to --out
    cutler_bay_dashboard.html              full version, for Cutler Bay only
    cutler_bay_association_copy.html       totals only: no farm, invoice or credit data in the file

How the numbers are made
    1. Reorgs. A log sent with removed=true cancels the earlier removed=false copy with the
       same chain, block hash, tx hash and log index. Filtering on removed=false is not enough:
       it keeps the cancelled original AND its re-mined copy.
    2. Released.amount changed meaning. v1 emits the invoice face; v2 emits what the farm gets
       after credit and fee. The Upgraded log on each chain says which one applies.
    3. Paid means it reached the farm. Same-chain: the Released block. Cross-chain (PayoutRouted):
       only when PayoutDelivered shows up on Base. Until then it is "sent, not landed".
    4. Weeks run Monday 00:00 to Sunday 24:00 Miami time. Days to pay and the 7-day rate go by
       the week OPENED; paid dollars go by the week PAID (Schedule B2).
    5. Speed counts unpaid invoices as still waiting. Averaging only the paid ones makes the
       newest week look fast every single week.

The build stops, and writes nothing, if escrow worked out from the logs does not equal the
on-chain balance in deployments.json, or if any release does not foot to the cent.
"""
import argparse, collections, csv, datetime as dt, json, math, pathlib, sys
from zoneinfo import ZoneInfo

# ------------------------------------------------------------------ settings
IMPORTER = "0x2d5d9c5d273b66df4b86b70776cf8080b05f5a8c"    # Cutler Bay
PREFIX = "CBF-"
GO_LIVE = dt.date(2025, 12, 1)
TZ = ZoneInfo("America/New_York")
TARGET = 0.80                # 7-Day Rate service target, Schedule B2
FEE_BPS = 35
BASELINE_WEEKS = 4           # "December" = first four weeks, 1-28 Dec
RECENT_WEEKS = 4             # headline looks at the last four full weeks, not just one
CHANGE_PTS = 0.03            # smaller moves than this are called "about the same"
OVERFLOW_COOLER = "HIA-3"    # left out of the farm lights by default
YELLOW, RED = 0.08, 0.12     # credit-rate cut-offs. Our choice; the contract sets none
MIN_INVOICES = 20            # fewer released invoices than this: no light
REASONS = {0: "Unspecified", 1: "Botrytis", 2: "Temperature damage", 3: "Short count", 4: "Wrong variety"}
# What Released.amount means in each implementation. Add a line when a new one ships.
RELEASED_AMOUNT_IS = {"StemEscrow_v1.sol": "face", "StemEscrow_v2.sol": "net"}
DAY = 86400


def stop(msg):
    sys.exit("\nSTOPPED, nothing written: " + msg)


def word(data, i):
    return int(data[2 + 64 * i: 66 + 64 * i], 16)


def local(ts):
    return dt.datetime.fromtimestamp(ts, TZ)


def monday(ts):
    d = local(ts).date()
    return d - dt.timedelta(days=d.weekday())


def dlabel(d, year=False):
    return f"{d.day} {d:%b}" + (f" {d.year}" if year else "")


def midnight(d):
    return int(dt.datetime(d.year, d.month, d.day, tzinfo=TZ).timestamp())


# ------------------------------------------------------------------ read the logs
def read_logs(path, chain, cutoff):
    """Canonical logs only, oldest first, plus a count of cancelled ones."""
    live, cancelled = {}, 0
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            key = (r["block_hash"], r["tx_hash"], r["log_index"])
            if r["removed"].strip().lower() == "true":
                if live.pop(key, None) is None:
                    stop(f"{chain} seq {r['seq']} cancels a log that is not in the file")
                cancelled += 1
            else:
                if key in live:
                    continue
                live[key] = r
    rows = [r for r in live.values() if int(r["block_timestamp"]) < cutoff]
    rows.sort(key=lambda r: (int(r["block_number"]), int(r["log_index"])))
    return rows, cancelled


def last_log_time(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return max((int(r["block_timestamp"]) for r in csv.DictReader(f)), default=0)


def decode(rows, chain, net, topics):
    """Replay one chain. Returns {invoice: record} for every importer (needed for the balance check)."""
    impl = {v.lower(): k for k, v in net["implementations"].items()}
    meaning, inv = None, {}
    for r in rows:
        ev = topics.get(r["topic0"].lower())
        if ev is None:
            stop(f"{chain} seq {r['seq']}: event topic not in deployments.json ({r['topic0']})")
        ts = int(r["block_timestamp"])
        if ev == "Upgraded":
            addr = "0x" + r["topic1"][-40:].lower()
            name = impl.get(addr)
            if name not in RELEASED_AMOUNT_IS:
                stop(f"{chain} was upgraded to {name or addr}, which this script does not know. "
                     "Check what Released.amount means there and add it to RELEASED_AMOUNT_IS.")
            meaning = RELEASED_AMOUNT_IS[name]
            continue
        iid = bytes.fromhex(r["topic1"][2:]).rstrip(b"\0").decode("ascii")
        if ev == "InvoiceOpened":
            inv[iid] = dict(id=iid, chain=chain, importer="0x" + r["topic2"][-40:].lower(),
                            wallet="0x" + r["topic3"][-40:].lower(), face=word(r["data"], 0), opened=ts,
                            credit=0, reason=None, fee=0, net=0, funded=None, released=None, refunded=None,
                            routed=False, paid=None, paid_tx=None, paid_chain=None, rel_tx=None)
            continue
        if ev == "PayoutDelivered":
            continue                                     # joined afterwards, across chains
        v = inv.get(iid) or stop(f"{chain} {ev} for {iid} with no InvoiceOpened before it")
        if ev == "Funded":
            v["funded"] = ts
        elif ev == "CreditApplied":
            v["credit"], v["reason"] = word(r["data"], 0), word(r["data"], 1)   # last one wins, as in the contract
        elif ev == "Refunded":
            v["refunded"] = ts
        elif ev == "Released":
            amount, fee = word(r["data"], 0), word(r["data"], 1)
            base = v["face"] - v["credit"]
            netpay = base - base * FEE_BPS // 10_000
            expect = v["face"] if meaning == "face" else netpay
            if fee != base - netpay or amount != expect:
                stop(f"{iid}: Released amount or fee does not foot to the invoice, credit and 35 bp fee")
            v.update(released=ts, fee=fee, net=netpay, paid=ts, paid_tx=r["tx_hash"], rel_tx=r["tx_hash"], paid_chain=chain)
        elif ev == "PayoutRouted":
            if word(r["data"], 0) != v["net"]:
                stop(f"{iid}: routed amount differs from released amount")
            v.update(routed=True, paid=None, paid_tx=None, paid_chain=None)
    return inv


def load_invoices(src, dep, cutoff):
    topics = {v.lower(): k.split("(")[0] for k, v in dep["event_topics"].items()}
    everything, delivered, cancelled = {}, [], 0
    for chain, net in dep["networks"].items():
        rows, c = read_logs(src / f"{chain}_logs.csv", chain, cutoff)
        cancelled += c
        got = decode(rows, chain, dict(net, implementations=dep["implementations"]), topics)
        if set(got) & set(everything):
            stop("the same invoice number is open on both chains")
        everything.update(got)
        delivered += [(chain, r) for r in rows if topics[r["topic0"].lower()] == "PayoutDelivered"]
    for chain, r in delivered:
        iid = bytes.fromhex(r["topic1"][2:]).rstrip(b"\0").decode("ascii")
        v = everything.get(iid)
        if not v or not v["routed"]:
            stop(f"{iid} delivered on {chain} but never routed")
        if word(r["data"], 0) != v["net"]:
            stop(f"{iid}: delivered amount differs from routed amount")
        v.update(paid=int(r["block_timestamp"]), paid_tx=r["tx_hash"], paid_chain=chain)
    return everything, cancelled


def in_escrow(v):
    return bool(v["funded"]) and not v["released"] and not v["refunded"]


# ------------------------------------------------------------------ reference files
def read_register(path):
    from openpyxl import load_workbook
    ws = load_workbook(path, read_only=True, data_only=True)["Invoices"]
    head, out = None, {}
    for row in ws.iter_rows(values_only=True):
        if head is None:
            if row and "Invoice no." in row:
                head = [str(c).strip() if c else "" for c in row]
            continue
        rec = dict(zip(head, row))
        if rec.get("Invoice no."):
            out[str(rec["Invoice no."]).strip()] = rec
    if head is None:
        stop("no 'Invoice no.' heading in the invoice register")
    return out


def read_profiles(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return {r["payout_wallet"].lower(): r for r in csv.DictReader(f)}


# ------------------------------------------------------------------ numbers
def median_waiting(ages):
    """Median with None = still waiting (sorts last). None if half or more are still waiting."""
    s = sorted(math.inf if a is None else a for a in ages)
    n = len(s)
    if not n:
        return None
    m = (s[(n - 1) // 2] + s[n // 2]) / 2
    return None if math.isinf(m) else m


def speed(group, cutoff):
    g = [v for v in group if not v["refunded"]]
    within = [v for v in g if v["paid"] and v["paid"] - v["opened"] <= 7 * DAY]
    settled = all((v["paid"] and v["paid"] - v["opened"] <= 7 * DAY) or v["opened"] + 7 * DAY <= cutoff for v in g)
    return dict(n=len(g), within=len(within), rate=len(within) / len(g) if g else None, full=bool(g) and settled,
                median=median_waiting([(v["paid"] - v["opened"]) / DAY if v["paid"] else None for v in g]))


def headline(weeks, by_open, cutoff):
    full = [w for w in weeks if w["full"]]
    if len(full) <= BASELINE_WEEKS:
        stop("not enough full weeks yet for the headline")
    pool = lambda ws: speed([v for w in ws for v in by_open[w["start"]]], cutoff)
    base, recent, last = pool(full[:BASELINE_WEEKS]), pool(full[-RECENT_WEEKS:]), full[-1]
    d_recent, d_last = recent["rate"] - base["rate"], last["rate"] - base["rate"]
    if d_recent >= CHANGE_PTS and d_last >= CHANGE_PTS:
        answer = "Yes."
    elif d_recent <= -CHANGE_PTS:
        answer = "Not yet."
    else:
        answer = "About the same."
    run = 0
    for w in reversed(full):
        if w["rate"] >= TARGET:
            break
        run += 1
    d0, d1 = full[0]["start"], full[BASELINE_WEEKS - 1]["start"] + dt.timedelta(days=6)
    r0, e1 = full[-RECENT_WEEKS]["start"], last["start"] + dt.timedelta(days=6)
    return dict(answer=answer, rate=last["rate"], within=last["within"], n=last["n"],
                week=f"{dlabel(last['start'])} to {dlabel(e1)}", median=last["median"],
                base=base["rate"], base_median=base["median"], base_label=f"{dlabel(d0)} to {dlabel(d1)}",
                recent=recent["rate"], recent_label=f"{dlabel(r0)} to {dlabel(e1)}", below_run=run)


def light(credits, n):
    if n < MIN_INVOICES:
        return "few"
    r = credits / n
    return "red" if r >= RED else "yellow" if r >= YELLOW else "green"


def farm_table(cb):
    by = collections.defaultdict(list)
    for v in cb:
        if v["released"]:
            by[v["farm"]].append(v)
    out = []
    for farm, g in by.items():
        own = [v for v in g if v["cooler"] != OVERFLOW_COOLER]
        c_all, c_own = [sum(v["credit"] > 0 for v in x) for x in (g, own)]
        out.append(dict(farm=farm, n=len(g), c=c_all, nx=len(own), cx=c_own, usd=sum(v["credit"] for v in g) / 1e6,
                        light_all=light(c_all, len(g)), light_x=light(c_own, len(own))))
    return out


def build(src, cutoff, dep, check_balance):
    everything, cancelled = load_invoices(src, dep, cutoff)

    # the whole contract, all importers, must tie to the chain. Console only: other customers are confidential.
    print("Escrow from the logs against the on-chain balance (all importers, internal only)")
    for chain, net in dep["networks"].items():
        mine = sum(v["face"] for v in everything.values() if v["chain"] == chain and in_escrow(v))
        theirs = int(net["usdc_balance_of_escrow_proxy_raw"])
        state = "ties" if mine == theirs else "DIFFERENT"
        print(f"  {chain:8} {mine / 1e6:>16,.2f}  {theirs / 1e6:>16,.2f}  {state if check_balance else 'not checked'}")
        if check_balance and mine != theirs:
            stop(f"{chain} escrow is off by {(mine - theirs) / 1e6:,.2f}. Was deployments.json refreshed with this dump?")

    cb = [v for v in everything.values() if v["importer"] == IMPORTER]
    if any(not v["id"].startswith(PREFIX) for v in cb) or \
       any(v["id"].startswith(PREFIX) and v["importer"] != IMPORTER for v in everything.values()):
        stop("invoice prefix and importer address disagree")
    early = [v for v in cb if local(v["opened"]).date() < GO_LIVE]
    if early:
        stop(f"{len(early)} invoice(s) opened before go-live")

    reg, prof = read_register(src / "cutlerbay_invoice_register.xlsx"), read_profiles(src / "grower_payout_profiles.csv")
    warn, missing = [], 0
    for v in cb:
        r = reg.get(v["id"])
        p = prof.get(v["wallet"])
        missing += r is None
        v["farm"] = p["farm"] if p else (r["Farm"] if r else "Unknown farm " + v["wallet"][:8])
        if not p:
            warn.append(f"{v['id']}: payout wallet {v['wallet']} is not in grower_payout_profiles.csv")
        if r:
            if abs(float(r["Invoice USD"]) - v["face"] / 1e6) > 0.005:
                warn.append(f"{v['id']}: register says {r['Invoice USD']}, chain says {v['face'] / 1e6:.2f}")
            if p and r["Farm code"] != p["farm_code"]:
                warn.append(f"{v['id']}: register farm {r['Farm code']} is not the wallet's farm {p['farm_code']}")
        r = r or {}
        v["cooler"], v["product"] = r.get("Cooler") or "not listed", r.get("Product") or ""
        v["po"], v["awb"] = str(r.get("PO") or ""), str(r.get("AWB") or "")
        v["status"] = ("Refunded" if v["refunded"] else "Paid" if v["paid"] else "Sent, not landed" if v["released"]
                       else "In escrow" if v["funded"] else "Not funded yet")
    if missing:
        warn.append(f"{missing} invoice(s) are not in the register, so their cooler is unknown. Ask for a fresh export.")

    # weeks
    first, last = GO_LIVE, monday(cutoff - 1)
    starts = [first + dt.timedelta(days=7 * i) for i in range((last - first).days // 7 + 1)]
    by_open, by_paid = collections.defaultdict(list), collections.defaultdict(list)
    for v in cb:
        by_open[monday(v["opened"])].append(v)
        if v["paid"]:
            by_paid[monday(v["paid"])].append(v)
    weeks = [dict(start=s, label=dlabel(s), paid=sum(v["net"] for v in by_paid[s]) / 1e6, paid_n=len(by_paid[s]),
                  **speed(by_open[s], cutoff)) for s in starts]

    st = lambda name: [v for v in cb if v["status"] == name]
    paid, esc, sent, ref, unf = map(st, ("Paid", "In escrow", "Sent, not landed", "Refunded", "Not funded yet"))
    released = paid + sent
    tot = dict(funded=sum(v["face"] for v in cb if v["funded"]), paid=sum(v["net"] for v in paid),
               escrow=sum(v["face"] for v in esc), sent=sum(v["net"] for v in sent),
               credits=sum(v["credit"] for v in released), refunds=sum(v["face"] for v in ref),
               fee=sum(v["fee"] for v in released), unfunded=sum(v["face"] for v in unf))
    if tot["funded"] != sum(tot[k] for k in ("paid", "escrow", "sent", "credits", "refunds", "fee")):
        stop("funded money does not equal the sum of where it went")
    tot = {k: v / 1e6 for k, v in tot.items()}
    cnt = dict(funded=sum(bool(v["funded"]) for v in cb), paid=len(paid), escrow=len(esc), sent=len(sent),
               credits=sum(v["credit"] > 0 for v in released), refunds=len(ref), unfunded=len(unf), all=len(cb))

    ages = []
    for lab, lo, hi in (("Up to 7 days", 0, 7), ("7 to 14 days", 7, 14), ("14 to 30 days", 14, 30), ("Over 30 days", 30, 1e9)):
        g = [v for v in esc if lo < (cutoff - v["funded"]) / DAY <= hi or (lo == 0 and v["funded"] == cutoff)]
        ages.append(dict(label=lab, lo=lo, hi=hi, n=len(g), usd=sum(v["face"] for v in g) / 1e6))

    hot, cool = ([v for v in released if (v["cooler"] == OVERFLOW_COOLER) == b] for b in (True, False))
    cooler = dict(name=OVERFLOW_COOLER, n=len(hot), c=sum(v["credit"] > 0 for v in hot), n2=len(cool),
                  c2=sum(v["credit"] > 0 for v in cool), temp=sum(v["credit"] > 0 and v["reason"] == 2 for v in hot),
                  temp2=sum(v["credit"] > 0 and v["reason"] == 2 for v in cool))
    head = headline(weeks, by_open, cutoff)

    stamp = lambda t: f"{local(t).day} {local(t):%b %Y, %H:%M}" if t else ""
    inv = []
    for v in sorted(cb, key=lambda v: v["id"]):
        inv.append(dict(
            id=v["id"], farm=v["farm"], st=v["status"], face=v["face"] / 1e6,
            credit=v["credit"] / 1e6, reason=REASONS.get(v["reason"], "") if v["credit"] else "",
            fee=v["fee"] / 1e6, net=v["net"] / 1e6, o=v["opened"], f=v["funded"], r=v["released"], p=v["paid"], x=v["refunded"],
            os=stamp(v["opened"]), fs=stamp(v["funded"]), rs=stamp(v["released"]), ps=stamp(v["paid"]), xs=stamp(v["refunded"]),
            wo=monday(v["opened"]).isoformat(), wp=monday(v["paid"]).isoformat() if v["paid"] else "",
            days=round((v["paid"] - v["opened"]) / DAY, 2) if v["paid"] else None,
            age=round((cutoff - v["funded"]) / DAY, 2) if v["status"] == "In escrow" else None,
            late=round((cutoff - v["released"]) / DAY, 2) if v["status"] == "Sent, not landed" else None,
            in7=bool(v["paid"] and v["paid"] - v["opened"] <= 7 * DAY),
            cooler=v["cooler"], product=v["product"], po=v["po"], awb=v["awb"],
            chain=v["chain"].title(), tx=v["paid_tx"] or v["rel_tx"] or "", pchain=(v["paid_chain"] or "").title()))

    end = local(cutoff - 1).date()
    for w in weeks:
        w["end"] = dlabel(w["start"] + dt.timedelta(days=6))
        w["start"] = w["start"].isoformat()
    full = dict(mode="full", through=f"{end:%A} {dlabel(end, True)}", cutoff=cutoff, target=TARGET, weeks=weeks, head=head,
                tot=tot, cnt=cnt, ages=ages, oldest=max(((cutoff - v["funded"]) / DAY for v in esc), default=0),
                farms=farm_table(cb), cooler=cooler, yellow=YELLOW, red=RED, min_n=MIN_INVOICES, inv=inv)
    # The association copy is built from a short list of totals, so nothing confidential can ride along in the file.
    share = dict(mode="share", through=full["through"], target=TARGET, weeks=weeks, head=head,
                 tot=dict(paid=tot["paid"]), cnt=dict(paid=cnt["paid"], farms=len({v["farm"] for v in paid})))

    print(f"\nCutler Bay, {cnt['all']} invoices through {full['through']} ({cancelled} logs cancelled by reorgs, all importers)")
    for k in ("funded", "paid", "escrow", "sent", "credits", "refunds", "fee", "unfunded"):
        print(f"  {k:9} {tot[k]:>16,.2f}  {cnt.get(k, '')}")
    print(f"  7-day rate, week {head['week']}: {head['rate']:.1%} ({head['within']} of {head['n']}); "
          f"last {RECENT_WEEKS} full weeks {head['recent']:.1%}; first {BASELINE_WEEKS} weeks {head['base']:.1%} -> {head['answer']}")
    if sent:
        print("\nSent to Base but never delivered. Chase these first:")
        for v in sent:
            print(f"  {v['id']}  {v['farm']:28} {v['net'] / 1e6:>12,.2f}  released {stamp(v['released'])} Miami")
    undone = []
    for chain in dep["networks"]:
        with open(src / f"{chain}_logs.csv", newline="", encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                if r["removed"] == "true" and r["topic0"].lower() == dep["event_topics"]["Released(bytes32,address,uint256,uint256)"].lower():
                    v = everything.get(bytes.fromhex(r["topic1"][2:]).rstrip(b"\0").decode())
                    if v in cb and not v["released"] and v["id"] not in undone:
                        undone.append(v["id"])
    if undone:
        print("\nRelease was cancelled by a reorg and never re-sent. The money is still in escrow:")
        for i in undone:
            print(f"  {i}  {everything[i]['farm']:28} {everything[i]['face'] / 1e6:>12,.2f}")
    for w in warn:
        print("WARNING", w)
    return full, share


# ------------------------------------------------------------------ page
TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
:root{--ink:#17252b;--mut:#55666d;--line:#dbe3e3;--bg:#eef2f1;--card:#fff;--teal:#1b7063;--teal2:#69b3a2;--sand:#d98b4a;--sandd:#9c5314;--red:#b3261e;--yel:#f2c230;--grn:#2e7d4f;--pale:#e6f1ee}
*{box-sizing:border-box}
html{font-size:clamp(10px,min(.85vw,1.6vh),48px)}
body{margin:0;height:100vh;overflow:hidden;background:var(--bg);color:var(--ink);font:1.15rem/1.35 "Segoe UI",system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif;display:grid;grid-template-columns:minmax(0,1fr);grid-template-rows:auto auto minmax(0,1fr);gap:.9rem;padding:.9rem 1.2rem 1rem}
button{font:inherit;color:inherit;background:none;border:0;padding:0;text-align:left;cursor:pointer}
:focus-visible{outline:.2rem solid #2b6cb0;outline-offset:.1rem}
header{display:flex;align-items:center;gap:1.2rem}
h1{font-size:1.75rem;margin:0;font-weight:650;white-space:nowrap}
.through{color:var(--mut);font-size:1.25rem;white-space:nowrap}
.sp{flex:1}
.search{position:relative;width:19rem;flex:0 1 19rem}
.search input{width:100%;font:inherit;font-size:1.25rem;padding:.5rem .9rem;border:.1rem solid #9fb0b3;border-radius:.5rem;background:#fff;color:var(--ink)}
.sug{position:absolute;z-index:5;min-width:26rem;white-space:nowrap;right:0;top:calc(100% + .2rem);background:#fff;border:.1rem solid #9fb0b3;border-radius:.5rem;box-shadow:0 .6rem 1.6rem #0003;overflow:hidden}
.sug button{display:flex;width:100%;justify-content:space-between;gap:1rem;padding:.5rem .9rem}.sug button:hover,.sug button.on{background:var(--pale)}
.sug p{margin:0;padding:.6rem .9rem;color:var(--mut)}
.btn{flex:none;border:.1rem solid #9fb0b3;border-radius:.5rem;padding:.5rem 1rem;background:#fff;white-space:nowrap}.btn:hover{background:var(--pale)}
.card{background:var(--card);border:.08rem solid var(--line);border-radius:.7rem;padding:.9rem 1.2rem;min-width:0;min-height:0;display:flex;flex-direction:column}
h2{font-size:1.35rem;margin:0;font-weight:650}
.sub{color:var(--mut);margin:.1rem 0 0;font-size:1.08rem}
.top{display:grid;grid-template-columns:minmax(0,53fr) minmax(0,47fr);gap:.9rem}
.hero{background:#123f3a;color:#fff;border:0;flex-direction:row;align-items:center;gap:1.6rem;padding:.8rem 1.6rem}
.hero .q{font-size:1.4rem;color:#cfe5df;white-space:nowrap}.hero .a{font-size:3.5rem;font-weight:700;line-height:1.05;margin:.1rem 0 .5rem;white-space:nowrap}
.hero .big{font-size:7.6rem;font-weight:750;line-height:.95;letter-spacing:-.03em}
.hero .cap{font-size:1.2rem;line-height:1.3;white-space:nowrap}
.hero .cmp{margin-left:auto;border-left:.1rem solid #ffffff40;padding-left:1.3rem}
.cmp table{border-collapse:collapse;font-size:1.2rem}.cmp td{padding:.2rem 0;vertical-align:baseline}.cmp td{white-space:nowrap;line-height:1.2}.cmp td:first-child{font-size:1.7rem;font-weight:700;padding-right:.9rem;text-align:right;white-space:nowrap}.cmp small{display:block;color:#cfe5df;font-size:1.05rem}
.ledger{display:grid;grid-template-columns:1.22fr 1.08fr 1.05fr;gap:.5rem;flex:1;margin-top:.5rem}
.tile{border-radius:.5rem;padding:.4rem .7rem;background:#f4f7f6;display:flex;flex-direction:column;justify-content:center;width:100%}
button.tile:hover{background:var(--pale)}
.tile b{display:block;font-size:1.85rem;line-height:1.15;font-weight:700;font-variant-numeric:tabular-nums}
.tile span{display:block}.tile small{font-size:1.06rem;color:var(--mut);display:block}
.tile.main b{color:var(--teal)}.tile.bad{background:#fbeceb}.tile.bad b{color:var(--red)}
.body{display:grid;grid-template-columns:minmax(0,33fr) minmax(0,28.5fr) minmax(0,38.5fr);gap:.9rem;min-height:0}
.col{display:grid;gap:.9rem;min-height:0;min-width:0;grid-template-rows:minmax(0,1fr) minmax(0,1fr)}
.chart{flex:1;min-height:0;position:relative}.chart svg{position:absolute;inset:0;width:100%;height:100%}
.chart .hit{cursor:pointer;fill:transparent}.chart .hit:hover{fill:#1b70631a}
.ages{display:flex;flex-direction:column;justify-content:space-evenly;flex:1;gap:.2rem}
.age{width:100%;padding:.1rem .5rem;line-height:1.25;border-radius:.4rem}.age:hover{background:var(--pale)}
.age .l{display:flex;justify-content:space-between;gap:.6rem}.age .l b{font-variant-numeric:tabular-nums}
.bar{height:.9rem;background:#edf1f1;border-radius:.2rem;margin-top:.2rem}.bar i{display:block;height:100%;border-radius:.2rem;background:var(--teal2)}
table.g{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
.g th{font-weight:600;color:var(--mut);text-align:left;font-size:1.06rem;line-height:1.2;vertical-align:bottom;padding:.2rem .4rem;border-bottom:.1rem solid #b9c6c7}
.body .g{font-size:1.08rem}.body .g td{white-space:nowrap;line-height:1.3}.g td{padding:.26rem .35rem;border-bottom:.07rem solid var(--line)}.g .n{text-align:right;white-space:nowrap}
.g tbody tr{cursor:pointer}.g tbody tr:hover{background:var(--pale)}
#farms .g{height:100%}#farms .g td{padding:.12rem .35rem;line-height:1.2}#farms .g tbody tr:last-child td{border:0}
.pill{display:inline-block;min-width:8.2rem;border-radius:1rem;padding:0 .8rem;font-weight:650;color:#fff;background:var(--grn)}
.pill.red{background:var(--red)}.pill.yellow{background:var(--yel);color:#2b2200}.pill.few{background:#e2e8e8;color:#37474d}
.seg{display:flex;border:.1rem solid #9fb0b3;border-radius:.5rem;overflow:hidden;white-space:nowrap;font-size:1.06rem}.seg button{padding:.25rem .8rem}.seg button[aria-pressed=true]{background:var(--teal);color:#fff}
.hd{display:flex;justify-content:space-between;gap:1rem;align-items:flex-start}
.grow{flex:1;min-height:0;overflow:auto}
.note{font-size:1.06rem;line-height:1.3;color:#37474d;margin:.5rem 0 0}.tag{font-size:1.05rem;color:var(--sandd);border:.1rem solid #d9b48f;border-radius:.4rem;padding:.2rem .7rem;white-space:nowrap}
dialog{border:0;border-radius:.8rem;padding:0;width:min(124rem,96vw);max-height:90vh;color:var(--ink);box-shadow:0 2rem 6rem #0007}
dialog::backdrop{background:#0b1f1dAA}
.dlg{display:flex;flex-direction:column;max-height:90vh;padding:1.4rem 1.8rem}
.dlg h2{font-size:1.9rem}.dlg .grow{margin-top:1rem}.dlg .tools{display:flex;gap:.8rem}
.dlg thead th{position:sticky;top:0;background:#fff;cursor:pointer;white-space:nowrap}
.dlg .g{font-size:1.06rem}.dlg .g td{padding:.4rem .35rem;white-space:nowrap}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:.8rem;margin:1.2rem 0}.steps div{border-top:.35rem solid var(--teal2);padding:.5rem .2rem}.steps .no{border-color:#cdd7d7;color:var(--mut)}.steps b{display:block}
dl{display:grid;grid-template-columns:max-content 1fr max-content 1fr;gap:.45rem 1.6rem;margin:0}dt{color:var(--mut)}dd{margin:0;font-weight:600;overflow-wrap:anywhere}dl .w{grid-column:2/5}
.defs p{margin:.1rem 0 .9rem;max-width:95rem}
.share .top{grid-template-columns:1fr 24rem}.share .body{grid-template-columns:1fr 1fr}
.share .tile{margin:auto 0;background:none;padding:0}.share .tile b{font-size:2.8rem;color:var(--teal)}
@media(max-width:900px){html{font-size:12.5px}body{height:auto;overflow:auto;display:block}body>*{margin-bottom:1rem}header,.hero{flex-wrap:wrap}.through,h1{white-space:normal}.search{width:100%}.top,.body,.share .top,.share .body{display:block}.top>*,.body>*,.col>*{margin-bottom:1rem}.col{display:block}.hero .cmp{margin:0;padding:0;border:0}.chart{height:24rem;flex:none}.ledger{grid-template-columns:1fr 1fr}.grow{overflow:auto}dl{grid-template-columns:max-content 1fr}dl .w{grid-column:2}.steps{grid-template-columns:1fr 1fr}}
</style></head><body>
<script id="d" type="application/json">__DATA__</script>
<script>
"use strict";
const D=JSON.parse(document.getElementById("d").textContent),FULL=D.mode==="full",H=D.head;
const $=s=>document.querySelector(s),esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const usd=(v,d=0)=>"$"+v.toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d}),pct=(v,d=0)=>(v*100).toFixed(d)+"%",num=v=>v.toLocaleString("en-US");
const pl=(n,w)=>num(n)+" "+w+(n===1?"":"s"),dys=v=>v==null?"":v.toFixed(1);
const tgt=FULL?"Contract target":"Target";

function page(){
 const hero=`<section class="card hero"><div class="big">${pct(H.rate)}</div><div><div class="q">Are the farms getting paid faster?</div><div class="a">${H.answer}</div>
 <div class="cap">Invoices opened ${H.week}:<br>${H.within} of ${H.n} were paid within 7 days.</div></div>
 <div class="cmp"><table><tr><td>${pct(H.base)}</td><td>First 4 weeks<small>${H.base_label}</small></td></tr>
 <tr><td>${pct(H.recent)}</td><td>Last 4 full weeks<small>${H.recent_label}</small></td></tr>
 <tr><td>${pct(D.target)}</td><td>${tgt}</td></tr></table></div></section>`;
 const charts=[`<section class="card"><h2>How fast farms get paid</h2><p class="sub">% paid within 7 days, by week opened. Below: median days</p><div class="chart" id="cs"></div></section>`,
 `<section class="card"><h2>Paid to farms each week</h2><p class="sub">$ thousand reaching farms' wallets${FULL?". Click a week for its invoices":""}</p><div class="chart" id="cp"></div></section>`];
 if(!FULL){document.body.className="share";document.body.insertAdjacentHTML("afterbegin",`<header><h1>Cutler Bay Floral Imports: farm payments</h1><span class="through">1 Dec 2025 to ${D.through}</span></header>
 <div class="top">${hero}<section class="card"><div class="tile"><b>${usd(D.tot.paid)}</b><span>paid to ${D.cnt.farms} farms since 1 December</span><small>${num(D.cnt.paid)} invoices, net of credits and fees</small></div></section></div>
 <div class="body">${charts.join("")}</div>`);return}
 const T=D.tot,C=D.cnt,old=D.ages[3],sent=D.inv.filter(i=>i.st==="Sent, not landed").sort((a,b)=>b.late-a.late);
 document.body.insertAdjacentHTML("afterbegin",`<header><h1>Cutler Bay Floral Imports: farm payments</h1><span class="through">1 Dec 2025 to ${D.through}</span><span class="tag">Confidential: do not forward</span><span class="sp"></span>
 <div class="search"><input id="q" type="search" autocomplete="off" aria-label="Find an invoice" placeholder="Find invoice, farm, PO"><div class="sug" id="sug" hidden></div></div><button class="btn" id="defs">What these mean</button></header>
 <div class="top">${hero}
 <section class="card"><div class="hd"><h2>Where the money is: ${usd(T.funded)} funded since 1 December</h2></div>
 <div class="ledger">
 <button class="tile main" data-l="paid"><b>${usd(T.paid)}</b><span>Paid to farms</span><small>${pl(C.paid,"invoice")}</small></button>
 <button class="tile" data-l="escrow"><b>${usd(T.escrow)}</b><span>Still in escrow</span><small>${pl(C.escrow,"invoice")}, oldest ${Math.floor(D.oldest)} days</small></button>
 <button class="tile ${C.sent?"bad":""}" data-l="sent"><b>${usd(T.sent)}</b><span>Sent, not landed</span><small>${C.sent?pl(C.sent,"invoice")+", farm not paid yet":"nothing outstanding"}</small></button>
 <button class="tile" data-l="back"><b>${usd(T.credits+T.refunds)}</b><span>Back to Cutler Bay</span><small>Credits ${usd(T.credits/1e3)}k, refunds ${usd(T.refunds/1e3)}k</small></button>
 <div class="tile"><b>${usd(T.fee)}</b><span>Tallo fee</span><small>0.35% after credits</small></div>
 <button class="tile" data-l="unfunded" style="background:none;border:.1rem dashed #b9c6c7"><b>${usd(T.unfunded)}</b><span>Not funded yet</span><small>${pl(C.unfunded,"invoice")}, not in the total</small></button>
 </div></section></div>
 <div class="body"><div class="col">${charts.join("")}</div>
 <div class="col"><section class="card"><h2>In escrow, by age</h2><p class="sub">Dollars and invoice count, by days since funded</p><div class="ages">${D.ages.map((a,i)=>`<button class="age" data-age="${i}"><span class="l"><span>${a.label}</span><span><b>${usd(a.usd)}</b> &nbsp;${num(a.n)}</span></span><div class="bar"><i style="width:${100*a.usd/Math.max(1,...D.ages.map(x=>x.usd))}%;${i===3?"background:var(--sand)":""}"></i></div></button>`).join("")}</div></section>
 <section class="card"><h2>Sent, not landed</h2><p class="sub">${sent.length?"Left escrow; not yet in the farm's wallet.":"Everything released has reached its farm."}</p><div class="grow">${sent.length?`<table class="g"><thead><tr><th>Invoice</th><th>Farm</th><th class="n">Amount</th><th class="n">Days</th></tr></thead><tbody>${sent.map(i=>`<tr data-i="${i.id}" tabindex="0"><td style="white-space:nowrap">${i.id.slice(4)}</td><td>${esc(i.farm)}</td><td class="n">${usd(i.net)}</td><td class="n">${Math.floor(i.late)}</td></tr>`).join("")}</tbody></table>`:""}</div></section></div>
 <section class="card" id="farms"></section></div><dialog id="dlg" aria-label="Details"></dialog>`);
}

let mode="x";
function farms(){
 const k=D.cooler,few=f=>f["light_"+mode]==="few",c=f=>mode==="x"?f.cx:f.c,n=f=>mode==="x"?f.nx:f.n,rt=f=>n(f)?c(f)/n(f):0;
 const L={red:"Red",yellow:"Yellow",green:"Green",few:"Too few"};
 const rows=[...D.farms].sort((a,b)=>few(a)-few(b)||rt(b)-rt(a)||b.usd-a.usd);
 const flips=D.farms.filter(f=>f.light_all==="red"&&f.light_x!=="red"&&f.light_x!=="few").map(f=>`${esc(f.farm)} would be red (${f.c} of ${f.n})`);
 $("#farms").innerHTML=`<div class="hd"><div><h2>Farms by quality credits</h2><p class="sub">% of released invoices with a credit</p></div>
 <div class="seg"><button data-m="x" aria-pressed="${mode==="x"}">Without ${k.name}</button><button data-m="all" aria-pressed="${mode==="all"}">All coolers</button></div></div>
 <div class="grow"><table class="g"><thead><tr><th></th><th>Farm</th><th>Credit rate</th><th class="n">Credits,<br>invoices</th><th class="n">${mode==="x"?"Contract rate,<br>all coolers":`Without<br>${k.name}`}</th></tr></thead><tbody>
 ${rows.map((f,i)=>{const l=f["light_"+mode];return `<tr data-f="${esc(f.farm)}" tabindex="0"><td class="n">${few(f)?"":i+1}</td><td>${esc(f.farm)}</td><td><span class="pill ${l}">${L[l]}${few(f)?"":" "+pct(rt(f),1)}</span></td><td class="n">${c(f)} of ${n(f)}</td><td class="n">${mode==="x"?pct(f.c/f.n,1):f.nx?pct(f.cx/f.nx,1):"none"}</td></tr>`}).join("")}</tbody></table></div>
 <p class="note"><b>Why ${k.name} is left out.</b> In the ${k.name} overflow cooler, ${k.c} of ${k.n} invoices took a credit (${pct(k.c/Math.max(1,k.n))}), ${k.temp} for temperature damage. Everywhere else it was ${k.c2} of ${k.n2} (${pct(k.c2/Math.max(1,k.n2))}). ${flips.length?"With it in, "+flips.join("; ")+".":""}</p>
 <p class="note" style="margin-top:.3rem">Green under ${pct(D.yellow)}, yellow ${pct(D.yellow)} to ${pct(D.red)}, red ${pct(D.red)} and up. Under ${D.min_n} invoices is too few to judge.</p>`;
}

function bars(el,o){
 const W=el.clientWidth,Ht=el.clientHeight,r=parseFloat(getComputedStyle(document.documentElement).fontSize),wk=D.weeks,n=wk.length;
 const L=.8*r,R=o.right*r,w=(W-L-R)/n,f=Math.min(1.08*r,w*.52),top=(o.rows?.5:1.6)*r,bot=(o.rows?3.5:1.8)*r,h=Ht-top-bot,y=v=>top+h-h*v/o.max,skip=w<4*r?2:1;
 let s=`<svg role="img" aria-label="${o.aria}" font-size="${f}" fill="#17252b"><defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#f4f7f6"/><line x1="0" y1="0" x2="0" y2="6" stroke="#9fb0b3" stroke-width="2"/></pattern></defs><line x1="${L}" x2="${W-R}" y1="${top+h}" y2="${top+h}" stroke="#9fb0b3"/>`;
 if(o.line!=null)s+=`<line x1="${L}" x2="${W-R}" y1="${y(o.line)}" y2="${y(o.line)}" stroke="#17252b" stroke-width="${.12*r}" stroke-dasharray="${.5*r} ${.35*r}"/>`;
 wk.forEach((k,i)=>{const b=o.bar(k,i),x=L+i*w,cx=x+w/2,yy=y(b.v),bh=Math.max(1,top+h-yy);
  s+=`<rect x="${x+w*.1}" width="${w*.8}" y="${top+h-bh}" height="${bh}" fill="${b.c}"/>`;
  s+=b.in?`<text x="${cx}" y="${yy+1.25*r}" text-anchor="middle" fill="#fff" font-weight="650">${b.t}</text>`:`<text x="${cx}" y="${top+h-bh-.4*r}" text-anchor="middle" font-weight="600">${b.two?`<tspan x="${cx}" dy="-1.1em">too</tspan><tspan x="${cx}" dy="1.1em">early</tspan>`:b.t}</text>`;
  if((n-1-i)%skip===0)s+=`<text x="${cx}" y="${top+h+1.35*r}" text-anchor="middle" fill="#55666d">${k.label}</text>`;
  if(o.rows)s+=`<text x="${cx}" y="${top+h+2.95*r}" text-anchor="middle" font-weight="600">${o.rows(k)}</text>`;
  if(FULL)s+=`<rect class="hit" data-${o.key}="${k.start}" x="${x}" width="${w}" y="0" height="${Ht}"><title>${o.tip(k)}</title></rect>`});
 if(o.line!=null)s+=`<text font-size="${1.08*r}" x="${W-R+.4*r}" y="${y(o.line)-.1*r}">Target<tspan x="${W-R+.4*r}" dy="1.2em">${o.lineText}</tspan></text>`;
 if(o.rows)s+=`<text font-size="${1.08*r}" fill="#55666d" x="${W-R+.4*r}" y="${top+h+2.95*r}">days</text>`;
 el.innerHTML=s+"</svg>";
}
function charts(){
 bars($("#cs"),{key:"wo",right:4.6,max:1,line:D.target,lineText:pct(D.target),aria:"Share of invoices paid within 7 days, by week opened",
  bar:k=>k.full?{v:k.rate,c:k.rate>=D.target?"#1b7063":"#9c5314",t:Math.round(k.rate*100),in:k.rate>.15}:{v:k.rate||0,c:"url(#h)",t:"too early",two:1},rows:k=>k.full&&k.median!=null?k.median.toFixed(1):"–",
  tip:k=>`Opened ${k.label} to ${k.end}: ${k.within} of ${k.n} paid within 7 days${k.full?"":" so far. Not all have had 7 days yet"}`});
 const m=Math.max(1,...D.weeks.map(k=>k.paid));
 bars($("#cp"),{key:"wp",right:.8,max:m*1.02,aria:"Dollars paid to farms by week, in thousands",bar:k=>({v:k.paid,c:"#69b3a2",t:num(Math.round(k.paid/1e3))}),tip:k=>`Paid ${k.label} to ${k.end}: ${usd(k.paid)}, ${pl(k.paid_n,"invoice")}`});
}

/* lists, single invoice, definitions */
const COL=[["Invoice",i=>i.id],["Farm",i=>i.farm],["Status",i=>i.st],["Invoice $",i=>i.face,2],["Credit $",i=>i.credit,2],["Paid to farm $",i=>i.p?i.net:null,2],["Opened",i=>i.o,"os"],["Funded",i=>i.f,"fs"],["Released",i=>i.r,"rs"],["Paid",i=>i.p,"ps"],["Days to pay",i=>i.days,1],["Days in escrow",i=>i.age,1],["Refunded",i=>i.x,"xs"],["Cooler",i=>i.cooler],["Credit reason",i=>i.reason]];
const csvX=[["Product",i=>i.product],["PO",i=>i.po],["AWB",i=>i.awb]];
let cur=null;
const cell=(c,i)=>{const v=c[1](i);return typeof c[2]==="number"?(v==null||(v===0&&c[0]==="Credit $")?"":v.toLocaleString("en-US",{minimumFractionDigits:c[2],maximumFractionDigits:c[2]})):c[2]?i[c[2]].split(",")[0]:v===0?"":v};
function list(title,sub,rows,sort=0,dir=1){cur={title,sub,rows,sort,dir};draw()}
function draw(){const {title,sub,rows,sort,dir}=cur,c=COL[sort],one=new Set(rows.map(i=>i.farm)).size===1,vis=COL.map((c,i)=>i).filter(i=>i===sort||(i===1?!one:rows.some(r=>{const v=COL[i][1](r);return v!=null&&v!==""&&v!==0}))),s=[...rows].sort((a,b)=>{const x=c[1](a),y=c[1](b);if(x==null||y==null)return (x==null)-(y==null);return (x>y?1:x<y?-1:0)*dir||(a.id>b.id?1:-1)});cur.sorted=s;
 show(`<div class="hd"><div><h2>${title}</h2><p class="sub">${sub}</p></div><div class="tools"><button class="btn" id="csv">Save as CSV</button><button class="btn" data-x>Close</button></div></div>
 <div class="grow"><table class="g"><thead><tr>${vis.map(i=>`<th data-s="${i}" class="${typeof COL[i][2]==="number"?"n":""}">${COL[i][0]}${i===sort?(dir>0?" ▲":" ▼"):""}</th>`).join("")}</tr></thead><tbody>${s.map(i=>`<tr data-i="${i.id}" tabindex="0">${vis.map(k=>COL[k]).map(c=>`<td class="${typeof c[2]==="number"?"n":""}">${esc(cell(c,i))}</td>`).join("")}</tr>`).join("")||"<tr><td>None.</td></tr>"}</tbody></table></div>`)}
function show(h){const d=$("#dlg");d.innerHTML=`<div class="dlg">${h}</div>`;if(!d.open)d.showModal()}
function one(id){const i=D.inv.find(x=>x.id===id);if(!i)return;
 const step=(t,s,x)=>`<div class="${s?"":"no"}"><b>${t}</b>${s||x||"not yet"}</div>`;
 const line={"Paid":`${usd(i.net,2)} reached the farm ${dys(i.days)} days after the invoice was opened.`,"In escrow":`${usd(i.face,2)} has been in escrow for ${dys(i.age)} days.`,"Sent, not landed":`${usd(i.net,2)} left escrow ${dys(i.late)} days ago and has not reached the farm's wallet.`,"Refunded":`${usd(i.face,2)} went back to Cutler Bay.`,"Not funded yet":"Opened, waiting for Cutler Bay's funding."}[i.st];
 show(`<div class="hd"><div><h2>${i.id}: ${i.st}</h2><p class="sub" style="font-size:1.35rem">${esc(i.farm)}. ${line}</p></div><div class="tools">${cur?`<button class="btn" id="back">Back to list</button>`:""}<button class="btn" data-x>Close</button></div></div>
 <div class="steps">${step("Opened",i.os)}${step("Funded",i.fs)}${i.x?step("Refunded",i.xs):step("Released",i.rs)}${i.x?step("Paid to farm","","refunded instead"):step("Paid to farm",i.ps)}</div>
 <div class="grow" style="margin:0"><dl><dt>Invoice amount</dt><dd>${usd(i.face,2)}</dd><dt>Product</dt><dd>${esc(i.product)||"not in register"}</dd>
 <dt>Quality credit</dt><dd>${i.credit?usd(i.credit,2)+", "+i.reason.toLowerCase():"none"}</dd><dt>Cooler</dt><dd>${esc(i.cooler)}</dd>
 <dt>Tallo fee</dt><dd>${i.r?usd(i.fee,2):"taken at release"}</dd><dt>PO</dt><dd>${esc(i.po)||"not in register"}</dd>
 <dt>${i.p?"Paid to farm":i.r?"Sent to farm":"Farm will receive"}</dt><dd>${i.r?usd(i.net,2):i.x?"refunded":"set at release"}</dd><dt>AWB</dt><dd>${esc(i.awb)||"not in register"}</dd>
 ${i.tx?`<dt>Payment reference</dt><dd class="w">${i.tx} (${i.p?i.pchain:i.chain+", release only"})</dd>`:""}</dl><p class="sub" style="margin-top:1rem">Times are Miami time.</p></div>`)}
function defs(){cur=null;show(`<div class="hd"><h2>What these mean</h2><button class="btn" data-x>Close</button></div><div class="grow defs">
 <p><b>Paid to farms.</b> Dollars credited to the farm's wallet, after quality credits and Tallo's 0.35% fee, counted in the week they arrive. One USDC is shown as one dollar. These figures replace the weekly snapshot pictures.</p>
 <p><b>Paid within 7 days.</b> Of the invoices opened in a week, the share paid within 7 × 24 hours. Refunded invoices are left out. Unpaid invoices count as not paid. The contract target is ${pct(D.target)}. A week shows "too early" until every invoice in it has been paid or has had its 7 days.</p>
 <p><b>Typical (median) days.</b> Half the week's invoices were paid in this time or less. Invoices still unpaid count as waiting, so a new week cannot look fast just because its slow invoices are missing.</p>
 <p><b>Still in escrow.</b> Full invoice amount, funded and neither released nor refunded. Age runs from funding.</p>
 <p><b>Sent, not landed.</b> Released from escrow to a farm that takes payment on another network, with no arrival recorded there. Not counted as paid.</p>
 <p><b>Credit rate.</b> Released invoices with a quality credit, divided by all released invoices. The contract rate uses all coolers. The lights start without ${D.cooler.name}; the buttons above the table switch. The colour cut-offs are a working choice, not a contract term.</p>
 <p><b>Weeks</b> run Monday to Sunday, Miami time, and are labelled by their Monday. Data runs through ${D.through}.</p>
 <p><b>Confidential.</b> This file holds farm names, prices, credits and payment timing, which the agreement keeps between Cutler Bay and each farm (Schedule B3.1). Use the association copy for anyone else.</p></div>`)}
function saveCsv(){const q=v=>{let s=String(v??"");if(/^[=+@-]/.test(s)&&isNaN(s))s="'"+s;return /[",\n]/.test(s)?'"'+s.replace(/"/g,'""')+'"':s},cs=[...COL,...csvX],rows=[cs.map(c=>q(c[0])).join(",")].concat(cur.sorted.map(i=>cs.map(c=>{const v=c[1](i);return q(typeof c[2]==="string"?i[c[2]]:typeof c[2]==="number"&&v!=null?+v.toFixed(2):v)}).join(",")));
 const a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["﻿"+rows.join("\r\n")],{type:"text/csv"}));a.download="cutler_bay_invoices.csv";a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5e3)}
const by=f=>D.inv.filter(f),cap=(r,k)=>`${pl(r.length,"invoice")}, ${usd(r.reduce((a,i)=>a+i[k],0),2)}`;
function farmList(f){const r=by(i=>i.farm===f),c=r.filter(i=>i.r&&i.credit),cnt=k=>Object.entries(c.reduce((o,i)=>(o[i[k]]=(o[i[k]]||0)+1,o),{})).sort((a,b)=>b[1]-a[1]).map(([a,b])=>`${esc(a)} ${b}`).join(", ");
 const ok=r.filter(i=>i.st!=="Refunded"&&(i.in7||i.o+7*86400<=D.cutoff)),w=ok.filter(i=>i.in7).length;
 list(esc(f),`${cap(r,"face")}. Paid within 7 days: ${w} of ${ok.length}.${c.length?`<br>Credits on released invoices: ${cnt("reason")}. By cooler: ${cnt("cooler")}.`:" No credits."}`,r,4,-1)}

page();charts();addEventListener("resize",charts);
if(FULL){farms();const q=$("#q"),sg=$("#sug");let hits=[],on=0;
 const say=()=>{sg.hidden=!q.value.trim();sg.innerHTML=hits.map((h,i)=>`<button class="${i===on?"on":""}" ${h.f?`data-f="${esc(h.f)}"`:`data-i="${h.i.id}"`}><span>${h.f?esc(h.f):h.i.id}</span><span>${h.f?"farm":esc(h.i.st)+", "+usd(h.i.face)}</span></button>`).join("")||"<p>No match</p>"};
 const flat=s=>s.normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase();
 q.addEventListener("input",()=>{const t=flat(q.value.trim());on=0;const ds=[...new Set(D.inv.map(i=>i.farm))];
  hits=t?[...ds.filter(f=>flat(f).includes(t)).map(f=>({f})),...by(i=>(i.id.toLowerCase()+" "+i.po.toLowerCase()+" "+i.awb).includes(t)).sort((a,b)=>b.id.endsWith(t)-a.id.endsWith(t)).map(i=>({i}))].slice(0,8):[];say()});
 q.addEventListener("keydown",e=>{if(e.key==="ArrowDown"||e.key==="ArrowUp"){e.preventDefault();on=Math.max(0,Math.min(hits.length-1,on+(e.key==="ArrowDown"?1:-1)));say()}else if(e.key==="Enter"&&hits[on]){cur=null;const h=hits[on];sg.hidden=true;h.f?farmList(h.f):one(h.i.id)}else if(e.key==="Escape")sg.hidden=true});
 document.addEventListener("keydown",e=>{if(e.key==="Enter"&&e.target.matches("tr[tabindex]"))e.target.click()});
 $("#dlg").addEventListener("close",()=>{cur=null});
 document.addEventListener("click",e=>{const t=e.target;if(t.id==="dlg")return t.close();if(!t.closest(".search"))sg.hidden=true;
  const a=t.closest("[data-i],[data-f],[data-l],[data-age],[data-wo],[data-wp],[data-m],[data-s],[data-x],#defs,#back,#csv");if(!a)return;const d=a.dataset;if(t.closest("#sug")){cur=null;sg.hidden=true}
  if("x" in d)return $("#dlg").close();if(a.id==="defs")return defs();if(a.id==="back")return draw();if(a.id==="csv")return saveCsv();
  if(d.i)return one(d.i);if(d.f)return farmList(d.f);if(d.m){mode=d.m;return farms()}
  if(d.s){const s=+d.s;cur.dir=cur.sort===s?-cur.dir:1;cur.sort=s;return draw()}
  if(d.age){const g=D.ages[d.age],r=by(i=>i.age!=null&&i.age>g.lo&&i.age<=g.hi);return list("In escrow: "+g.label.toLowerCase(),cap(r,"face"),r,11,-1)}
  if(d.wo){const k=D.weeks.find(w=>w.start===d.wo),r=by(i=>i.wo===d.wo);return list(`Opened ${k.label} to ${k.end}`,`${cap(r,"face")}. ${k.within} of ${k.n} paid within 7 days${k.full?"":" so far"}${r.length>k.n?", refunds left out":""}.`,r,10,-1)}
  if(d.wp){const k=D.weeks.find(w=>w.start===d.wp),r=by(i=>i.wp===d.wp);return list(`Paid ${k.label} to ${k.end}`,`${cap(r,"net")} to farms.`,r,9,1)}
  const G={paid:["Paid to farms",i=>i.st==="Paid","net",9,-1],escrow:["Still in escrow",i=>i.st==="In escrow","face",11,-1],sent:["Sent, not landed",i=>i.st==="Sent, not landed","net",8,1],unfunded:["Not funded yet",i=>i.st==="Not funded yet","face",6,1]}[d.l];
  if(G){const r=by(G[1]);return list(G[0],cap(r,G[2]),r,G[3],G[4])}
  if(d.l==="back"){const r=by(i=>i.x||(i.r&&i.credit));return list("Back to Cutler Bay",`Credits ${usd(D.tot.credits,2)} on ${pl(D.cnt.credits,"invoice")}; refunds ${usd(D.tot.refunds,2)} on ${pl(D.cnt.refunds,"invoice")}.`,r,2,-1)}
 })}
</script></body></html>
"""


def write(path, data, title):
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"), default=str).replace("</", "<\\/")
    path.write_text(TEMPLATE.replace("__TITLE__", title).replace("__DATA__", blob), encoding="utf-8")
    print(f"wrote {path}  ({path.stat().st_size / 1024:,.0f} KB)")


def main():
    ap = argparse.ArgumentParser(description="Build the Cutler Bay farm-payments dashboard.")
    ap.add_argument("--in", dest="src", default="inputs", help="folder with the dump (default: inputs)")
    ap.add_argument("--out", default="output", help="folder to write to (default: output)")
    ap.add_argument("--as-of", metavar="YYYY-MM-DD", help="count up to 00:00 Miami on this Monday, instead of as_of in deployments.json")
    ap.add_argument("--skip-balance-check", action="store_true", help="build even without a fresh on-chain balance. Not for sending out")
    a = ap.parse_args()
    src, out = pathlib.Path(a.src), pathlib.Path(a.out)
    need = ["polygon_logs.csv", "base_logs.csv", "deployments.json", "grower_payout_profiles.csv", "cutlerbay_invoice_register.xlsx"]
    gone = [n for n in need if not (src / n).exists()]
    if gone:
        stop(f"not found in {src}: {', '.join(gone)}")
    dep = json.loads((src / "deployments.json").read_text(encoding="utf-8-sig"))
    as_of = int(dt.datetime.fromisoformat(dep["as_of"].replace("Z", "+00:00")).timestamp())
    cutoff = midnight(dt.date.fromisoformat(a.as_of)) if a.as_of else as_of
    newest = max(last_log_time(src / f"{c}_logs.csv") for c in dep["networks"])
    if not a.as_of and newest > as_of:
        stop(f"the logs run past as_of in deployments.json ({dep['as_of']}). Refresh as_of and both balances with this dump.")
    c = local(cutoff)
    if (c.weekday(), c.hour, c.minute) != (0, 0, 0):
        stop(f"the cut-off is {c:%a %d %b %Y %H:%M} Miami. It has to be Monday 00:00, or the last week is incomplete.")
    if cutoff - newest > 3 * DAY and not a.skip_balance_check:
        stop(f"the last log is {local(newest):%a %d %b %H:%M} Miami, more than 3 days before the cut-off. This looks like an old dump.")
    check = not a.skip_balance_check
    if check and cutoff != as_of:
        stop("--as-of differs from as_of in deployments.json, so the balances cannot be checked. Add --skip-balance-check to go ahead.")
    full, share = build(src, cutoff, dep, check)
    out.mkdir(parents=True, exist_ok=True)
    print()
    write(out / "cutler_bay_dashboard.html", full, "Cutler Bay Floral Imports: farm payments")
    write(out / "cutler_bay_association_copy.html", share, "Cutler Bay Floral Imports: farm payments, totals")


if __name__ == "__main__":
    main()
