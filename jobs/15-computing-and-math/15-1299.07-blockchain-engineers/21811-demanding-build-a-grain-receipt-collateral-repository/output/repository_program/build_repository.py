#!/usr/bin/env python3
"""Build the collateral data repository under Agreement RS-2026-009.

One run does four things, in order:
  1. loads the files in --inputs into the Registry's master file (--master),
     which only ever grows: nothing loaded earlier is changed or removed;
  2. derives every receipt's history (holder, quantity, holds) from the raw
     ledger events and checks the result;
  3. recomputes every statement already made and stops if any differs, then
     makes the statements named with --statement;
  4. writes the Bank's edition (--release), limited as clause 6 requires, and
     scans it for anything the Bank may not be given.

See README.md for running instructions. Needs Python 3.9+ and openpyxl.
"""
import argparse, csv, datetime as dt, glob, hashlib, io, json, os, re, sqlite3, sys, zlib
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from zoneinfo import ZoneInfo

CENTRAL = ZoneInfo("America/Chicago")
UTC = dt.timezone.utc
ZERO = "0x" + "0" * 40
FOREVER = 99_999_999_999
MIGRATION_LB_PER_BU = 60                      # what the CR-0157 tool used for every grain
RELEASE_2_SCHEDULED = "2026-05-18 08:00"      # CR-0142 plan; used only to explain ledger differences
GRAIN = {1: "HRW Wheat", 2: "Corn", 3: "Milo", 4: "Soybeans"}
LB_PER_BU = {1: 60, 2: 56, 3: 56, 4: 60}      # standard weights: wheat and soybeans 60, corn and sorghum 56
WMS_GRAIN = {"HRW": 1, "CORN": 2, "MILO": 3, "SOYBEANS": 4}
CANCEL_CAUSE = {1: "grain delivered out", 2: "replaced by paper", 3: "order of authority", 4: "entered in error"}


class Stop(Exception):
    """A condition that must be looked into before anything is released."""


# ------------------------------------------------------------------ keccak-256
_M = (1 << 64) - 1
def _constants():
    rc, r = [], 1
    for _ in range(24):
        v = 0
        for j in range(7):
            if r & 1: v ^= 1 << ((1 << j) - 1)
            r = (r << 1) ^ (0x171 if r >> 7 else 0)
        rc.append(v)
    rot, x, y = [[0] * 5 for _ in range(5)], 1, 0
    for t in range(24):
        rot[x][y] = ((t + 1) * (t + 2) // 2) % 64
        x, y = y, (2 * x + 3 * y) % 5
    return rc, rot
_RC, _ROT = _constants()

def _rol(v, n): return ((v << n) | (v >> (64 - n))) & _M if n else v

def keccak256(data):
    a = [[0] * 5 for _ in range(5)]
    p = bytearray(data); p.append(1); p.extend(b"\0" * (-len(p) % 136)); p[-1] |= 0x80
    for o in range(0, len(p), 136):
        for i in range(17):
            a[i % 5][i // 5] ^= int.from_bytes(p[o + 8 * i:o + 8 * i + 8], "little")
        for rc in _RC:
            c = [a[x][0] ^ a[x][1] ^ a[x][2] ^ a[x][3] ^ a[x][4] for x in range(5)]
            d = [c[(x - 1) % 5] ^ _rol(c[(x + 1) % 5], 1) for x in range(5)]
            b = [[0] * 5 for _ in range(5)]
            for x in range(5):
                for y in range(5):
                    b[y][(2 * x + 3 * y) % 5] = _rol(a[x][y] ^ d[x], _ROT[x][y])
            a = [[b[x][y] ^ (~b[(x + 1) % 5][y] & b[(x + 2) % 5][y] & _M) for y in range(5)] for x in range(5)]
            a[0][0] ^= rc
    return b"".join(a[i % 5][i // 5].to_bytes(8, "little") for i in range(4))

_bits = {}
def bloom(logs):
    """The logsBloom a block header must carry if exactly these logs were written in it."""
    v = 0
    for g in logs:
        for item in [g["address"]] + g["topics"]:
            if item not in _bits:
                q, m = keccak256(bytes.fromhex(item[2:])), 0
                for i in (0, 2, 4): m |= 1 << (((q[i] << 8) | q[i + 1]) & 2047)
                _bits[item] = m
            v |= _bits[item]
    return v


# ----------------------------------------------------------------------- dates
def central(text, fmt="%Y-%m-%d %H:%M"):
    return int(dt.datetime.strptime(text, fmt).replace(tzinfo=CENTRAL).timestamp())

def show(ts):
    """Unix time as Central clock time."""
    return None if ts is None else dt.datetime.fromtimestamp(ts, CENTRAL).strftime("%Y-%m-%d %H:%M:%S %Z")

def words(ts):
    d = dt.datetime.fromtimestamp(ts, CENTRAL)
    clock = d.strftime("%I:%M:%S" if d.second else "%I:%M").lstrip("0")
    return f"{d:%B} {d.day}, {d.year} at {clock} {'a.m.' if d.hour < 12 else 'p.m.'}"

def fed_holidays(year):
    """Days the Federal Reserve Banks are closed. A holiday falling on Saturday is not
    observed: the Reserve Banks open the preceding Friday. One on Sunday moves to Monday."""
    def nth(month, weekday, n):
        d = dt.date(year, month, 1)
        return d + dt.timedelta((weekday - d.weekday()) % 7 + 7 * (n - 1))
    may31 = dt.date(year, 5, 31)
    days = {nth(1, 0, 3), nth(2, 0, 3), may31 - dt.timedelta(may31.weekday()), nth(9, 0, 1), nth(10, 0, 2), nth(11, 3, 4)}
    for m, d in ((1, 1), (6, 19), (7, 4), (11, 11), (12, 25)):
        x = dt.date(year, m, d)
        if x.weekday() == 6: x += dt.timedelta(1)
        if x.weekday() < 5: days.add(x)
    return days

def is_business_day(d): return d.weekday() < 5 and d not in fed_holidays(d.year)

def cutoff_date(d):
    n = 0
    while n < 3:
        d += dt.timedelta(1)
        n += is_business_day(d)
    return d


# ----------------------------------------------------------------- master file
MASTER_SQL = """
CREATE TABLE IF NOT EXISTS load_run(load_id INTEGER PRIMARY KEY, extract_utc INTEGER NOT NULL UNIQUE);
CREATE TABLE IF NOT EXISTS source_file(file_id INTEGER PRIMARY KEY, load_id INTEGER, kind TEXT, name TEXT, sha256 TEXT UNIQUE, bytes INTEGER, content BLOB);
CREATE TABLE IF NOT EXISTS wbr1_block(number INTEGER PRIMARY KEY, hash TEXT, timestamp INTEGER, gas_used INTEGER, logs_bloom TEXT, transactions TEXT);
CREATE TABLE IF NOT EXISTS raw_log(network TEXT, block_number INTEGER, block_hash TEXT, tx_hash TEXT, tx_index INTEGER, log_index INTEGER,
  address TEXT, topics TEXT, data TEXT, block_timestamp INTEGER, first_received TEXT, times_received INTEGER, load_id INTEGER,
  PRIMARY KEY(network, block_hash, tx_hash, log_index));
CREATE TABLE IF NOT EXISTS account(account TEXT, participant TEXT, capacity TEXT, registered_from TEXT, registered_to TEXT, load_id INTEGER, PRIMARY KEY(account, registered_from));
CREATE TABLE IF NOT EXISTS licence_raw(entry_no INTEGER PRIMARY KEY, licence_no INTEGER, warehouse TEXT, location TEXT, standing TEXT, effective_date TEXT, posted_at_central TEXT, notice_ref TEXT, load_id INTEGER);
CREATE TABLE IF NOT EXISTS stock_raw(load_id INTEGER, licence_no INTEGER, receipt_no INTEGER, grain TEXT, depositor TEXT, deposit_date TEXT, gross_lb INTEGER, dockage_pct TEXT,
  net_lb INTEGER, grade INTEGER, wms_status TEXT, status_date TEXT, loadout_ticket TEXT, record_updated TEXT, PRIMARY KEY(load_id, licence_no, receipt_no));
CREATE TABLE IF NOT EXISTS ledger_raw(load_id INTEGER, measurement_date TEXT, sheet TEXT, row_no INTEGER, loan_no TEXT, borrower_as_listed TEXT, licence_no INTEGER, receipt_no INTEGER,
  token_as_listed TEXT, grain TEXT, bushels_x100 INTEGER, pledged_on TEXT, PRIMARY KEY(load_id, sheet, row_no));
CREATE TABLE IF NOT EXISTS terms_raw(load_id INTEGER, kind TEXT, measurement_date TEXT, key TEXT, name TEXT, amount_x10000 INTEGER, PRIMARY KEY(kind, measurement_date, key));
CREATE TABLE IF NOT EXISTS statement(statement_id INTEGER PRIMARY KEY, measurement_date TEXT UNIQUE, extract_utc INTEGER, measurement_utc INTEGER, cutoff_utc INTEGER, sha256 TEXT, body TEXT, subsequent TEXT);
"""

def find(folder, pattern):
    return sorted(glob.glob(os.path.join(folder, pattern)))

def register_file(db, load_id, kind, path):
    raw = open(path, "rb").read()
    db.execute("INSERT OR IGNORE INTO source_file(load_id,kind,name,sha256,bytes,content) VALUES(?,?,?,?,?,?)",
               (load_id, kind, os.path.basename(path), hashlib.sha256(raw).hexdigest(), len(raw), zlib.compress(raw, 9)))
    return raw

def insert_or_agree(db, table, keys, row, what):
    """Append a row; if its key is already held, the contents must be the same."""
    cols = list(row)
    had = db.execute(f"SELECT {','.join(cols)} FROM {table} WHERE " + " AND ".join(f"{k}=?" for k in keys), [row[k] for k in keys]).fetchone()
    if had is None:
        db.execute(f"INSERT INTO {table}({','.join(cols)}) VALUES({','.join('?' * len(cols))})", list(row.values()))
        return
    for c, old in zip(cols, had):
        if c not in ("load_id", "first_received", "times_received", "registered_to") and old != row[c]:
            raise Stop(f"{what}: {c} was {old!r} when first loaded and is {row[c]!r} in the new extract")

def load_inputs(db, folder, extract_utc):
    db.execute("INSERT OR IGNORE INTO load_run(extract_utc) VALUES(?)", (extract_utc,))
    load_id = db.execute("SELECT load_id FROM load_run WHERE extract_utc=?", (extract_utc,)).fetchone()[0]
    if load_id != db.execute("SELECT max(load_id) FROM load_run").fetchone()[0]:
        raise Stop("These extracts are older than ones already loaded")
    H = lambda x: int(x, 16)

    for p in find(folder, "registry_event_interface*.json"): register_file(db, load_id, "interface", p)

    # WBR-1 block archive: the chain as it finally stood
    for p in find(folder, "wbr1_block_archive*.jsonl"):
        for line in register_file(db, load_id, "wbr1 archive", p).decode().splitlines():
            b = json.loads(line)
            insert_or_agree(db, "wbr1_block", ["number"], dict(number=H(b["number"]), hash=b["hash"], timestamp=H(b["timestamp"]), gas_used=H(b["gasUsed"]),
                            logs_bloom=b["logsBloom"], transactions=json.dumps(b["transactions"])), f"WBR-1 block {H(b['number'])}")
    # WBR-1 listener: every message, reduced to distinct logs
    for p in find(folder, "wbr1_listener_capture*.jsonl"):
        seen = {}
        for line in register_file(db, load_id, "wbr1 listener", p).decode().splitlines():
            m = json.loads(line); g = m["log"]
            k = (g["blockHash"], g["transactionHash"], g["logIndex"])
            if k in seen: seen[k][1] += 1
            else: seen[k] = [m, 1]
        for m, n in seen.values():
            g = m["log"]
            insert_or_agree(db, "raw_log", ["network", "block_hash", "tx_hash", "log_index"],
                dict(network="WBR-1", block_number=H(g["blockNumber"]), block_hash=g["blockHash"], tx_hash=g["transactionHash"], tx_index=H(g["transactionIndex"]),
                     log_index=H(g["logIndex"]), address=g["address"], topics=json.dumps(g["topics"]), data=g["data"], block_timestamp=None,
                     first_received=m["receivedAt"], times_received=n, load_id=load_id), "WBR-1 log")
    # WBR-2: each extract is complete from the first block, so nothing loaded before may be missing from it
    for p in find(folder, "wbr2_getlogs*.json"):
        logs = json.loads(register_file(db, load_id, "wbr2 logs", p))["result"]
        have = {(g["blockHash"], g["transactionHash"], H(g["logIndex"])) for g in logs}
        for r in db.execute("SELECT block_hash,tx_hash,log_index,block_number FROM raw_log WHERE network='WBR-2'"):
            if r[:3] not in have: raise Stop(f"WBR-2 log at block {r[3]} index {r[2]}, loaded earlier, is missing from {os.path.basename(p)}")
        for g in logs:
            if g["removed"]: raise Stop("WBR-2 extract contains a removed log")
            if H(g["blockTimestamp"]) > extract_utc: raise Stop("WBR-2 extract runs past the --extract-time given")
            insert_or_agree(db, "raw_log", ["network", "block_hash", "tx_hash", "log_index"],
                dict(network="WBR-2", block_number=H(g["blockNumber"]), block_hash=g["blockHash"], tx_hash=g["transactionHash"], tx_index=H(g["transactionIndex"]),
                     log_index=H(g["logIndex"]), address=g["address"], topics=json.dumps(g["topics"]), data=g["data"], block_timestamp=H(g["blockTimestamp"]),
                     first_received=None, times_received=1, load_id=load_id), "WBR-2 log")

    def rows(pattern, kind):
        for p in find(folder, pattern):
            yield from csv.DictReader(io.StringIO(register_file(db, load_id, kind, p).decode("utf-8-sig")))
    for r in rows("participant_accounts*.csv", "accounts"):
        a = dict(account=r["account"].lower(), participant=r["participant"], capacity=r["capacity"], registered_from=r["registered_from"], registered_to=r["registered_to"] or None, load_id=load_id)
        insert_or_agree(db, "account", ["account", "registered_from"], a, f"Account of {r['participant']}")
        if a["registered_to"]: db.execute("UPDATE account SET registered_to=? WHERE account=? AND registered_from=?", (a["registered_to"], a["account"], a["registered_from"]))
    for r in rows("warehouse_licence_standing*.csv", "licences"):
        insert_or_agree(db, "licence_raw", ["entry_no"], dict(entry_no=int(r["entry_no"]), licence_no=int(r["licence_no"]), warehouse=r["warehouse"], location=r["location"],
            standing=r["standing"], effective_date=r["effective_date"], posted_at_central=r["posted_at_central"], notice_ref=r["notice_ref"] or None, load_id=load_id), f"Licence entry {r['entry_no']}")
    for r in rows("elevator_wms_receipts*.csv", "elevator stock"):
        insert_or_agree(db, "stock_raw", ["load_id", "licence_no", "receipt_no"], dict(load_id=load_id, licence_no=int(r["licence_no"]), receipt_no=int(r["receipt_no"]), grain=r["grain"],
            depositor=r["depositor"], deposit_date=r["deposit_date"], gross_lb=int(r["gross_lb"]), dockage_pct=r["dockage_pct"], net_lb=int(r["net_lb"]), grade=int(r["grade"]),
            wms_status=r["wms_status"], status_date=r["status_date"] or None, loadout_ticket=r["loadout_ticket"] or None, record_updated=r["record_updated"]), "Elevator stock row")
    for p in find(folder, "*pledged_receipts_ledger*.xlsx"): load_lender_workbook(db, load_id, register_file(db, load_id, "lender ledger", p))
    return load_id

def load_lender_workbook(db, load_id, raw):
    import openpyxl
    wb = openpyxl.load_workbook(io.BytesIO(raw), data_only=True)
    made = {d for d, in db.execute("SELECT measurement_date FROM statement")}
    dec = lambda v, scale: int((Decimal(str(v)) * scale).quantize(Decimal(1), ROUND_HALF_UP))
    def term(kind, date, key, name, value):
        amount = dec(value, 10000)
        had = db.execute("SELECT amount_x10000 FROM terms_raw WHERE kind=? AND measurement_date=? AND key=?", (kind, date, key)).fetchone()
        if had and had[0] != amount and date in made:
            print(f"  NOTE  {kind} {key} for {date} is restated in the new ledger ({had[0]/10000} to {amount/10000}); the statement already made stands on the first figure")
            return
        db.execute("INSERT OR REPLACE INTO terms_raw VALUES(?,?,?,?,?,?)", (load_id, kind, date, key, name, amount))
    for ws in wb:
        grid = [list(r) for r in ws.iter_rows(values_only=True)]
        if ws.title.startswith("Pledged"):
            title = " ".join(str(c) for r in grid[:4] for c in r if c)
            m = re.search(r" at ([A-Z][a-z]+ \d{1,2}, \d{4})", title)
            if not m: raise Stop(f"No date found at the head of sheet {ws.title}")
            date = dt.datetime.strptime(m[1], "%B %d, %Y").date().isoformat()
            db.execute("DELETE FROM ledger_raw WHERE load_id=? AND sheet=?", (load_id, ws.title))
            for n, r in enumerate(grid, 1):
                if r[0] and isinstance(r[2], (int, float)) and r[3]:
                    token = r[4] if not isinstance(r[4], float) else f"{r[4]:.15e}"
                    db.execute("INSERT INTO ledger_raw VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", (load_id, date, ws.title, n, r[0], r[1], int(r[2]), int(r[3]),
                               None if token is None else str(token), r[5], dec(r[6], 100), r[7].date().isoformat() if r[7] else None))
        elif ws.title in ("Loans", "Posted prices"):
            for col, head in enumerate(grid[0]):
                m = re.search(r"(\d\d)/(\d\d)/(\d{4})", str(head))
                if not m: continue
                date = f"{m[3]}-{m[1]}-{m[2]}"
                for r in grid[1:]:
                    if r[0] is None or r[col] is None: continue
                    if ws.title == "Loans": term("principal", date, r[0], r[1], r[col])
                    else: term("price", date, r[0], r[0], r[col])


# ------------------------------------------------------- deriving the histories
class Accounts:
    def __init__(self, db, lender):
        self.by = defaultdict(list)
        for a, p, c, f, t in db.execute("SELECT account,participant,capacity,registered_from,registered_to FROM account ORDER BY registered_from"): self.by[a].append((p, c, f, t))
        self.lender = lender
    def at(self, account, ts):
        """Participant and capacity of an account on a day."""
        if account not in self.by: raise Stop(f"Account {account} is not in the account register")
        day = dt.datetime.fromtimestamp(ts, CENTRAL).date().isoformat()
        good = [r for r in self.by[account] if r[2] <= day]
        return (good or self.by[account])[-1]
    def lender_capacity(self, account, ts):
        if account == ZERO: return None
        name, capacity = self.at(account, ts)[:2]
        if name == self.lender or name.startswith(self.lender + " ("): return "SECURED PARTY" if capacity == "SECURED PARTY" else capacity
        return None

def decode(interface, g):
    ev = interface[g["topics"][0]]
    raw = bytes.fromhex(g["data"][2:]); word = [int.from_bytes(raw[i:i + 32], "big") for i in range(0, len(raw), 32)]
    conv = lambda t, v: f"0x{v:040x}" if t == "address" else (f"0x{v:064x}" if t == "bytes32" else v)
    out, topic, w = {}, 1, 0
    for i in ev["inputs"]:
        if i["indexed"]:
            out[i["name"]] = conv(i["type"], int(g["topics"][topic], 16)); topic += 1
        elif i["type"].endswith("[]"):
            at = word[w] // 32; w += 1
            out[i["name"]] = word[at + 1:at + 1 + word[at]]
        else:
            out[i["name"]] = conv(i["type"], word[w]); w += 1
    return ev["event"], out

def load_interface(db):
    row = db.execute("SELECT content FROM source_file WHERE kind='interface' ORDER BY file_id DESC LIMIT 1").fetchone()
    if not row: raise Stop("registry_event_interface.json has never been loaded")
    doc = json.loads(zlib.decompress(row[0])); events = {}
    for reg in doc["registries"]:
        for e in reg["events"]:
            if "0x" + keccak256(e["signature"].encode()).hex() != e["topic0"]: raise Stop(f"topic0 of {e['event']} does not match its signature")
            if "inputs" in e: events[e["topic0"]] = e
    return doc, events

def settled_logs(db, interface):
    """Every log that stands on the ledgers, in order, and every transfer that was announced but does not stand.

    WBR-1: the archive says which blocks and transactions stand. A listener message counts only if its block is
    the archived one. A transaction the archive lists but the listener never sent from that block is settled by
    the header's logsBloom: either its events (known from the replaced block) are in the bloom, or it failed."""
    logs, failed = [], []
    blocks = {r[0]: dict(hash=r[1], ts=r[2], gas=r[3], bloom=int(r[4], 16), txs=json.loads(r[5])) for r in db.execute("SELECT number,hash,timestamp,gas_used,logs_bloom,transactions FROM wbr1_block")}
    canon, by_tx = defaultdict(list), defaultdict(dict)
    for r in db.execute("SELECT block_number,block_hash,tx_hash,tx_index,log_index,address,topics,data,first_received FROM raw_log WHERE network='WBR-1' ORDER BY block_number,log_index"):
        g = dict(network="WBR-1", block=r[0], block_hash=r[1], tx=r[2], tx_index=r[3], log_index=r[4], address=r[5], topics=json.loads(r[6]), data=r[7], received=r[8], evidence="LISTENER, BLOCK CONFIRMED BY ARCHIVE")
        if r[0] not in blocks: raise Stop(f"Listener names WBR-1 block {r[0]}, which is not in the archive")
        if blocks[r[0]]["hash"] == r[1]: canon[r[0]].append(dict(g, ts=blocks[r[0]]["ts"]))
        else: by_tx[r[2]][r[4]] = g
    where = {t: n for n, b in blocks.items() for t in b["txs"]}
    for n, b in blocks.items():
        have = {g["tx"] for g in canon[n]}
        for pos, t in enumerate(b["txs"]):
            if t in have: continue
            if t not in by_tx: raise Stop(f"WBR-1 block {n} holds transaction {t}, of which no copy was received")
            found = [dict(g, block=n, block_hash=b["hash"], tx_index=pos, ts=b["ts"], evidence="EVENT FROM REPLACED BLOCK, CONFIRMED BY ARCHIVE TRANSACTION LIST AND LOGSBLOOM") for _, g in sorted(by_tx[t].items())]
            if bloom(canon[n] + found) == b["bloom"]:
                base = sum(1 for g in canon[n] if g["tx_index"] < pos)
                for i, g in enumerate(found): g["log_index"] = base + i
                canon[n] += found
            elif bloom(canon[n]) == b["bloom"]: failed += [dict(g, outcome="FAILED", settled_block=n, settled_ts=b["ts"]) for g in found]
            else: raise Stop(f"WBR-1 block {n}: cannot tell whether transaction {t} succeeded")
        if bloom(canon[n]) != b["bloom"]: raise Stop(f"WBR-1 block {n}: events held do not agree with the block's logsBloom")
        if sorted(g["log_index"] for g in canon[n]) != list(range(len(canon[n]))): raise Stop(f"WBR-1 block {n}: gap in log indexes")
        for g in canon[n]:                                            # first announced in a block that was later replaced
            if g["tx"] in by_tx: g["announced"] = int(dt.datetime.fromisoformat(min(c["received"] for c in by_tx[g["tx"]].values()).replace("Z", "+00:00")).timestamp())
        logs += canon[n]
    for t, copies in by_tx.items():
        if t not in where: failed += [dict(g, outcome="DROPPED", settled_block=None, settled_ts=None) for _, g in sorted(copies.items())]
    for r in db.execute("SELECT block_number,block_hash,tx_hash,tx_index,log_index,address,topics,data,block_timestamp FROM raw_log WHERE network='WBR-2'"):
        logs.append(dict(network="WBR-2", block=r[0], block_hash=r[1], tx=r[2], tx_index=r[3], log_index=r[4], address=r[5], topics=json.loads(r[6]), data=r[7], ts=r[8], evidence="ETH_GETLOGS EXTRACT"))
    for g in logs + failed: g["event"], g["args"] = decode(interface, g)
    logs.sort(key=lambda g: (g["ts"], g["network"], g["block"], g["log_index"]))
    for g in logs: g["id"] = f"{g['network']}:{g['block']}:{g['log_index']}"
    return logs, failed

def cents(pounds, grain):   # hundredths of a bushel, half up
    return int((Decimal(pounds) * 100 / LB_PER_BU[grain]).quantize(Decimal(1), ROUND_HALF_UP))

def derive(db, lender):
    """Replay the settled events into receipts, holdings, quantities and holds."""
    doc, interface = load_interface(db)
    logs, failed = settled_logs(db, interface)
    acc = Accounts(db, lender)
    reg1 = next(r for r in doc["registries"] if r["network"] == "WBR-1")
    vault = doc["accounts"]["migrationVault"].lower()
    legacy_ref = lambda tok: "0x" + keccak256(reg1["chainId"].to_bytes(32, "big") + int(reg1["address"], 16).to_bytes(32, "big") + tok.to_bytes(32, "big")).hex()
    upgrades = [g for g in logs if g["event"] == "Upgraded"]
    if len(upgrades) != 2: raise Stop("Expected two Upgraded events on WBR-1: first deployment and release 2.0")
    release2 = (upgrades[1]["block"], upgrades[1]["log_index"])
    def to_x100(g, value, grain):
        if g["network"] == "WBR-1" and (g["block"], g["log_index"]) < release2: return value, "hundredths of a bushel"
        return cents(value, grain), "pounds"

    # 1. which receipt does each token stand for
    R, tok, ref = {}, {}, {}
    for g in logs:
        a, n = g["args"], g["network"]
        if g["event"] == "ReceiptIssued":
            rid = f"{a['licenceNo']}-{a['receiptNo']}"
            if rid in R: raise Stop(f"Receipt {rid} issued twice")
            R[rid] = dict(id=rid, licence=a["licenceNo"], no=a["receiptNo"], grain=a["commodity"], deposited=a["depositedAt"], parent=None, tokens=[(n, a["tokenId"], "RECEIPT")], events=[], holding=[], qty=[], grade=[], hold=[], notes=[])
            tok[n, a["tokenId"]] = (rid, True)
            if n == "WBR-1": ref[legacy_ref(a["tokenId"])] = rid
        elif g["event"] == "ReceiptSplit":
            p = R[tok[n, a["parentId"]][0]]
            for child, no in zip(a["childIds"], a["childReceiptNos"]):
                rid = f"{p['licence']}-{no}"
                if rid in R: raise Stop(f"Receipt {rid} issued twice")
                R[rid] = dict(id=rid, licence=p["licence"], no=no, grain=p["grain"], deposited=p["deposited"], parent=p["id"], tokens=[(n, child, "RECEIPT")], events=[], holding=[], qty=[], grade=[], hold=[], notes=[])
                tok[n, child] = (rid, True)
                if n == "WBR-1": ref[legacy_ref(child)] = rid
        elif g["event"] == "ReceiptMigrated":
            if a["legacyRef"] not in ref: raise Stop("ReceiptMigrated names a receipt unknown on WBR-1")
            r = R[ref[a["legacyRef"]]]
            first = not any(t[0] == "WBR-2" for t in r["tokens"])
            r["tokens"].append((n, a["tokenId"], "RECEIPT" if first else "DUPLICATE ENTRY"))
            tok[n, a["tokenId"]] = (r["id"], first)

    # 2. replay
    last_dup = {}
    for g in logs:
        a, e = g["args"], g["event"]
        token = a.get("tokenId", a.get("parentId"))
        if token is None: continue
        if (g["network"], token) not in tok: raise Stop(f"Event {g['id']} names an unknown token")
        rid, genuine = tok[g["network"], token]; r = R[rid]; g["duplicate"] = not genuine
        g["receipt"] = rid; r["events"].append(g)
        cur = r["holding"][-1] if r["holding"] else None
        if e == "Transfer":
            if not genuine:
                last_dup[rid] = a["to"]; continue
            frm, to = a["from"], a["to"]
            if to == vault: continue                                 # clause 5.2: stays with the holder from whom it was withdrawn
            if frm == ZERO and cur and cur["to"] is None:            # recorded on WBR-2 after removal
                same = acc.at(cur["account"], g["ts"])[0] == acc.at(to, g["ts"])[0]
                if not same: raise Stop(f"Receipt {rid} was recorded on WBR-2 to another Participant than the one it was removed from")
                if to == cur["account"]: continue
            elif (cur["account"] if cur and cur["to"] is None else ZERO) != frm: raise Stop(f"Transfer {g['id']} is not from the holder")
            if cur and cur["to"] is None: cur["to"], cur["end"] = g["ts"], g["id"]
            if to == ZERO: continue
            cap, credit, pledge = acc.lender_capacity(to, g["ts"]), None, None
            if cap == "SECURED PARTY":                                # clause 2.4
                was = cur and acc.lender_capacity(cur["account"], g["ts"]) == "SECURED PARTY"
                if was: credit, pledge = cur["credit"], cur["pledge"]
                elif frm == ZERO and r["parent"]:
                    ph = R[r["parent"]]["holding"][-1]; credit, pledge = ph["credit"], ph["pledge"]
                elif frm != ZERO: credit, pledge = acc.at(frm, g["ts"])[0], g["id"]
            r["holding"].append(dict(account=to, start=g["ts"], event=g["id"], to=None, end=None, cap=cap, credit=credit, pledge=pledge))
        elif e == "ReceiptIssued":
            q, u = to_x100(g, a["quantity"], r["grain"])
            r["qty"].append(dict(eff=g["ts"], rec=g["ts"], x100=q, raw=a["quantity"], unit=u, event=g["id"], note="As issued")); r["stored"] = a["quantity"]
            r["grade"].append(dict(eff=g["ts"], rec=g["ts"], grade=a["grade"], event=g["id"]))
        elif e == "ReceiptSplit":
            parent_q, total = r["qty"][-1]["x100"], sum(a["quantities"])
            stated = [to_x100(g, q, r["grain"]) for q in a["quantities"]]
            off = abs(sum(s[0] for s in stated) - parent_q) > len(stated)
            if off and not r.get("overstated"): raise Stop(f"Division of {rid} does not add up to the receipt divided")
            for no, q, (x, u) in zip(a["childReceiptNos"], a["quantities"], stated):
                c = R[f"{r['licence']}-{no}"]; note = f"As issued on division of {rid}"
                if off:
                    x = int((Decimal(parent_q) * q / total).quantize(Decimal(1), ROUND_HALF_UP)); c["overstated"] = c["tool_error"] = True
                    note += "; share of the quantity before removal, because the figure divided on WBR-2 was overstated by the migration tool"
                c["qty"].append(dict(eff=g["ts"], rec=g["ts"], x100=x, raw=q, unit=u, event=g["id"], note=note)); c["stored"] = q
                c["shown"] = dict(x100=stated[a["childReceiptNos"].index(no)][0], raw=q, event=g["id"])
                c["grade"].append(dict(eff=g["ts"], rec=g["ts"], grade=r["grade"][-1]["grade"], event=g["id"]))
            if off and sum(R[f"{r['licence']}-{n}"]["qty"][0]["x100"] for n in a["childReceiptNos"]) != parent_q: raise Stop(f"Corrected division of {rid} does not add up")
        elif e == "ReceiptMigrated":
            shown = cents(a["quantity"], r["grain"])
            if genuine:
                r["shown"] = dict(x100=shown, raw=a["quantity"], event=g["id"]); r["stored"] = a["quantity"]
                true = r["qty"][-1]["x100"]
                if abs(shown - true) > 1:
                    if abs(Decimal(true) * MIGRATION_LB_PER_BU / 100 - a["quantity"]) > 1: raise Stop(f"Receipt {rid}: WBR-2 quantity differs from WBR-1 in a way not yet understood")
                    r["overstated"] = r["tool_error"] = True
                if a["commodity"] != r["grain"] or a["grade"] != r["grade"][-1]["grade"]: raise Stop(f"Receipt {rid}: grain or grade changed on removal")
        elif e == "ReceiptAmended":
            if not genuine: raise Stop(f"Amendment {g['id']} was made to a duplicate entry")
            if a["field"] == 1:
                if a["oldValue"] != r["stored"]: raise Stop(f"Amendment {g['id']}: old value is not the stored value")
                q, u = to_x100(g, a["newValue"], r["grain"]); r["stored"] = a["newValue"]
                r["qty"].append(dict(eff=a["effectiveAt"], rec=g["ts"], x100=q, raw=a["newValue"], unit=u, event=g["id"], note="As amended")); r["overstated"] = False
                r["shown"] = None
            else: r["grade"].append(dict(eff=a["effectiveAt"], rec=g["ts"], grade=a["newValue"], event=g["id"]))
        elif e == "HoldPlaced":
            r["hold"].append(dict(reason=bytes.fromhex(a["reason"][2:]).rstrip(b"\0").decode(), by=a["by"], start=g["ts"], event=g["id"], net=g["network"], to=None, end=None))
        elif e == "HoldReleased":
            for k in r["hold"]:
                if k["to"] is None: k["to"], k["end"] = g["ts"], g["id"]
    for rid, to in last_dup.items():
        cur = R[rid]["holding"][-1]
        if to not in (ZERO, cur["account"]): raise Stop(f"Receipt {rid}: its duplicate entry on WBR-2 is in other hands than the receipt")
    return dict(receipts=R, logs=logs, failed=failed, acc=acc, release2=upgrades[1], upgrade_ts=upgrades[1]["ts"])


# ---------------------------------------------------- tables, views, statements
TABLES = """
CREATE TABLE measurement_calendar(measurement_date TEXT PRIMARY KEY, measurement_utc INTEGER, measurement_time_central TEXT, record_cutoff_utc INTEGER, record_cutoff_central TEXT, records_status TEXT);
CREATE TABLE receipt(receipt_id TEXT PRIMARY KEY, licence_no INTEGER, warehouse TEXT, receipt_no INTEGER, grain TEXT, deposited_central TEXT, divided_from TEXT);
CREATE TABLE receipt_token(receipt_id TEXT, network TEXT, token_id TEXT, role TEXT, PRIMARY KEY(network, token_id));
CREATE TABLE ledger_event(event_id TEXT PRIMARY KEY, receipt_id TEXT, time_utc INTEGER, time_central TEXT, network TEXT, block_number INTEGER, log_index INTEGER, tx_hash TEXT, block_hash TEXT,
  token_id TEXT, event TEXT, from_party TEXT, to_party TEXT, detail TEXT, on_duplicate_entry INTEGER, evidence TEXT);
CREATE TABLE holding(holding_id INTEGER PRIMARY KEY, receipt_id TEXT, holder TEXT, lender_capacity TEXT, credited_borrower TEXT, from_utc INTEGER, to_utc INTEGER, from_central TEXT, to_central TEXT,
  from_event_id TEXT, to_event_id TEXT, pledge_event_id TEXT);
CREATE TABLE quantity_state(quantity_id INTEGER PRIMARY KEY, receipt_id TEXT, bushels_x100 INTEGER, effective_utc INTEGER, recorded_utc INTEGER, effective_central TEXT, recorded_central TEXT, ledger_value INTEGER, ledger_unit TEXT, event_id TEXT, note TEXT);
CREATE TABLE grade_state(grade_id INTEGER PRIMARY KEY, receipt_id TEXT, grade INTEGER, effective_utc INTEGER, recorded_utc INTEGER, event_id TEXT);
CREATE TABLE hold_state(hold_id INTEGER PRIMARY KEY, receipt_id TEXT, reason TEXT, placed_by TEXT, placed_utc INTEGER, released_utc INTEGER, placed_central TEXT, released_central TEXT, placed_event_id TEXT, released_event_id TEXT, shown_on_wbr2 TEXT);
CREATE TABLE licence_entry(entry_no INTEGER PRIMARY KEY, licence_no INTEGER, warehouse TEXT, location TEXT, standing TEXT, effective_date TEXT, posted_utc INTEGER, posted_central TEXT, notice_ref TEXT);
CREATE TABLE posted_price(measurement_date TEXT, grain TEXT, price_x10000 INTEGER, PRIMARY KEY(measurement_date, grain));
CREATE TABLE loan(measurement_date TEXT, loan_no TEXT, borrower TEXT, principal_x10000 INTEGER, PRIMARY KEY(measurement_date, loan_no));
CREATE TABLE elevator_stock(receipt_id TEXT, extract_central TEXT, depositor TEXT, deposit_date TEXT, gross_lb INTEGER, dockage_pct TEXT, net_lb INTEGER, net_bushels_x100 INTEGER, grade INTEGER, stock_status TEXT, status_date TEXT, loadout_ticket TEXT, record_updated TEXT, PRIMARY KEY(receipt_id, extract_central));
CREATE TABLE wbr2_quantity_check(receipt_id TEXT PRIMARY KEY, grain TEXT, correct_bushels_x100 INTEGER, wbr2_recorded_lb INTEGER, wbr2_bushels_x100 INTEGER, overstated_x100 INTEGER, event_id TEXT);
CREATE TABLE attempted_transfer(receipt_id TEXT, reported_central TEXT, from_party TEXT, tx_hash TEXT, outcome TEXT);
CREATE TABLE lender_ledger(measurement_date TEXT, row_no INTEGER, loan_no TEXT, borrower TEXT, receipt_id TEXT, token_as_listed TEXT, grain TEXT, bushels_x100 INTEGER, pledged_on TEXT, PRIMARY KEY(measurement_date, row_no));
CREATE TABLE reconciliation(measurement_date TEXT, receipt_id TEXT, ledger_borrower TEXT, statement_borrower TEXT, grain TEXT, ledger_bushels REAL, eligible_bushels REAL, difference_bushels REAL,
  cause_1 TEXT, effect_1_bushels REAL, cause_2 TEXT, effect_2_bushels REAL, explanation TEXT, action TEXT, by_whom TEXT, event_ids TEXT, PRIMARY KEY(measurement_date, receipt_id));
CREATE TABLE statement_made(measurement_date TEXT PRIMARY KEY, measurement_time_central TEXT, record_cutoff_central TEXT, made_from_extract_of TEXT, sha256 TEXT);
CREATE TABLE statement_position(measurement_date TEXT, loan_no TEXT, borrower TEXT, eligible_bushels REAL, collateral_value REAL, principal REAL, required_value REAL, coverage_pct REAL, required_coverage_met TEXT, over_or_short REAL, PRIMARY KEY(measurement_date, loan_no));
CREATE TABLE statement_line(measurement_date TEXT, receipt_id TEXT, borrower TEXT, grain TEXT, bushels REAL, eligible TEXT, reason_not_eligible TEXT, price REAL, collateral_value REAL,
  pledge_event_id TEXT, holder_event_id TEXT, quantity_event_id TEXT, hold_event_id TEXT, licence_entry_no INTEGER, PRIMARY KEY(measurement_date, receipt_id));
CREATE INDEX ix_event ON ledger_event(receipt_id, time_utc);
CREATE INDEX ix_holding ON holding(lender_capacity, from_utc);
CREATE INDEX ix_qty ON quantity_state(receipt_id, recorded_utc);
CREATE INDEX ix_grade ON grade_state(receipt_id);
CREATE INDEX ix_hold ON hold_state(receipt_id);
CREATE INDEX ix_lic ON licence_entry(licence_no);
"""

VIEWS = """
-- The position rule, once. basis = STATEMENT looks no further than the Record Cut-off (3.1); ALL MATTERS uses everything recorded since.
CREATE VIEW v_rule AS
SELECT b.basis, c.measurement_date, c.records_status, h.receipt_id, r.licence_no, r.receipt_no, r.grain, h.credited_borrower AS borrower, h.lender_capacity,
  q.bushels_x100, g.grade, p.price_x10000,
  CASE WHEN h.lender_capacity='SECURED PARTY' AND k.hold_id IS NULL AND l.standing IN ('LICENSED','REINSTATED') THEN q.bushels_x100 ELSE 0 END AS eligible_x100,
  CASE WHEN h.lender_capacity<>'SECURED PARTY' THEN 'Bank holds as '||lower(h.lender_capacity)||', not as secured party'
       WHEN k.hold_id IS NOT NULL AND l.standing NOT IN ('LICENSED','REINSTATED') THEN 'Hold in force: '||k.reason||'; warehouse licence '||lower(l.standing)
       WHEN k.hold_id IS NOT NULL THEN 'Hold in force: '||k.reason
       WHEN l.standing IS NULL OR l.standing NOT IN ('LICENSED','REINSTATED') THEN 'Warehouse licence '||coalesce(lower(l.standing),'not on record') END AS reason_not_eligible,
  h.pledge_event_id, h.from_event_id AS holder_event_id, q.event_id AS quantity_event_id, k.placed_event_id AS hold_event_id, l.entry_no AS licence_entry_no
FROM (SELECT 'STATEMENT' AS basis UNION ALL SELECT 'ALL MATTERS') b
CROSS JOIN measurement_calendar c
JOIN holding h ON h.lender_capacity IS NOT NULL AND h.from_utc<=c.measurement_utc AND (h.to_utc IS NULL OR h.to_utc>c.measurement_utc)
JOIN receipt r ON r.receipt_id=h.receipt_id
LEFT JOIN quantity_state q ON q.quantity_id=(SELECT x.quantity_id FROM quantity_state x WHERE x.receipt_id=h.receipt_id AND x.effective_utc<=c.measurement_utc
   AND (b.basis='ALL MATTERS' OR x.recorded_utc<=c.record_cutoff_utc) ORDER BY x.recorded_utc DESC, x.quantity_id DESC LIMIT 1)
LEFT JOIN grade_state g ON g.grade_id=(SELECT x.grade_id FROM grade_state x WHERE x.receipt_id=h.receipt_id AND x.effective_utc<=c.measurement_utc
   AND (b.basis='ALL MATTERS' OR x.recorded_utc<=c.record_cutoff_utc) ORDER BY x.recorded_utc DESC, x.grade_id DESC LIMIT 1)
LEFT JOIN hold_state k ON k.hold_id=(SELECT x.hold_id FROM hold_state x WHERE x.receipt_id=h.receipt_id AND x.placed_utc<=c.measurement_utc AND (x.released_utc IS NULL OR x.released_utc>c.measurement_utc) ORDER BY x.placed_utc LIMIT 1)
LEFT JOIN licence_entry l ON l.entry_no=(SELECT x.entry_no FROM licence_entry x WHERE x.licence_no=r.licence_no AND x.effective_date<=c.measurement_date
   AND (b.basis='ALL MATTERS' OR x.posted_utc<=c.record_cutoff_utc) ORDER BY x.effective_date DESC, x.entry_no DESC LIMIT 1)
LEFT JOIN posted_price p ON p.measurement_date=c.measurement_date AND p.grain=r.grain;

-- Every receipt the Bank held at the Measurement Time, eligible or not, with the events behind each figure.
CREATE VIEW v_position_receipt AS
SELECT measurement_date, receipt_id, borrower, grain, grade, bushels_x100/100.0 AS bushels, CASE WHEN eligible_x100>0 THEN 'YES' ELSE 'NO' END AS eligible, reason_not_eligible,
  eligible_x100/100.0 AS eligible_bushels, price_x10000/10000.0 AS price, eligible_x100*price_x10000/1000000.0 AS collateral_value,
  pledge_event_id, holder_event_id, quantity_event_id, hold_event_id, licence_entry_no, records_status
FROM v_rule WHERE basis='STATEMENT';

CREATE VIEW v_grain_both AS
SELECT basis, measurement_date, borrower, grain, count(*) AS eligible_receipts, sum(eligible_x100) AS x100, max(price_x10000) AS price_x10000, (sum(eligible_x100)*max(price_x10000)+5000)/10000 AS value_cents, max(records_status) AS records_status
FROM v_rule WHERE eligible_x100>0 GROUP BY basis, measurement_date, borrower, grain;

-- By borrower and grain. Collateral Value is rounded to the cent here, half up, and borrower totals are the sum of these.
CREATE VIEW v_position_grain AS
SELECT measurement_date, borrower, grain, eligible_receipts, x100/100.0 AS eligible_bushels, price_x10000/10000.0 AS price, value_cents/100.0 AS collateral_value, records_status FROM v_grain_both WHERE basis='STATEMENT';

-- The position by borrower. Principal and price appear for dates on which the Bank has supplied them.
CREATE VIEW v_position_both AS
SELECT t.basis, t.measurement_date, t.loan_no, t.borrower, t.x100/100.0 AS eligible_bushels, t.cents/100.0 AS collateral_value, t.principal_x10000/10000.0 AS principal, t.principal_x10000*1.25/10000.0 AS required_value,
  round(t.cents*10000.0/t.principal_x10000,2) AS coverage_pct,
  CASE WHEN t.cents IS NULL OR t.principal_x10000 IS NULL THEN 'PRICE OR PRINCIPAL NOT SUPPLIED' WHEN t.cents*400>=t.principal_x10000*5 THEN 'YES' ELSE 'NO' END AS required_coverage_met,
  round((t.cents*100-t.principal_x10000*1.25)/10000.0,2) AS over_or_short, t.records_status
FROM (SELECT b.basis, c.measurement_date, n.loan_no, n.borrower, coalesce(sum(v.x100),0) AS x100,
        CASE WHEN EXISTS(SELECT 1 FROM posted_price p WHERE p.measurement_date=c.measurement_date) THEN coalesce(sum(v.value_cents),0) END AS cents, l.principal_x10000, c.records_status
      FROM (SELECT 'STATEMENT' AS basis UNION ALL SELECT 'ALL MATTERS') b CROSS JOIN measurement_calendar c CROSS JOIN (SELECT DISTINCT loan_no, borrower FROM loan) n
      LEFT JOIN loan l ON l.measurement_date=c.measurement_date AND l.loan_no=n.loan_no
      LEFT JOIN v_grain_both v ON v.basis=b.basis AND v.measurement_date=c.measurement_date AND v.borrower=n.borrower
      GROUP BY b.basis, c.measurement_date, n.loan_no, n.borrower) t;

CREATE VIEW v_position AS SELECT measurement_date, loan_no, borrower, eligible_bushels, collateral_value, principal, required_value, coverage_pct, required_coverage_met, over_or_short, records_status
FROM v_position_both WHERE basis='STATEMENT';

-- The same date with the Subsequent Entries taken in. For information: this is not the statement.
CREATE VIEW v_position_with_subsequent_entries AS SELECT measurement_date, loan_no, borrower, eligible_bushels, collateral_value, principal, required_value, coverage_pct, required_coverage_met, over_or_short, records_status
FROM v_position_both WHERE basis='ALL MATTERS';

-- Clause 3.1: matters recorded or posted after the Record Cut-off that would have affected the statement.
CREATE VIEW v_subsequent_entry AS
SELECT s.measurement_date, s.receipt_id, coalesce(a.borrower,s.borrower) AS borrower, s.grain, s.eligible_x100/100.0 AS statement_bushels, a.eligible_x100/100.0 AS bushels_with_entry, (a.eligible_x100-s.eligible_x100)/100.0 AS change_bushels,
  round((a.eligible_x100-s.eligible_x100)*s.price_x10000/1000000.0,2) AS change_in_value,
  CASE WHEN a.quantity_event_id<>s.quantity_event_id THEN 'Quantity amended, effective '||q.effective_central ELSE '' END || CASE WHEN a.quantity_event_id<>s.quantity_event_id AND a.licence_entry_no<>s.licence_entry_no THEN '; ' ELSE '' END ||
  CASE WHEN a.licence_entry_no=s.licence_entry_no THEN '' ELSE 'Warehouse licence '||lower(l.standing)||', effective '||l.effective_date||' (entry '||l.entry_no||', '||coalesce(l.notice_ref,'no notice ref')||')' END AS matter,
  CASE WHEN a.quantity_event_id<>s.quantity_event_id THEN q.recorded_central ELSE l.posted_central END AS recorded, CASE WHEN a.quantity_event_id<>s.quantity_event_id THEN a.quantity_event_id END AS event_id
FROM v_rule s JOIN v_rule a ON a.basis='ALL MATTERS' AND a.measurement_date=s.measurement_date AND a.receipt_id=s.receipt_id
LEFT JOIN quantity_state q ON q.event_id=a.quantity_event_id AND q.receipt_id=a.receipt_id LEFT JOIN licence_entry l ON l.entry_no=a.licence_entry_no
WHERE s.basis='STATEMENT' AND a.eligible_x100<>s.eligible_x100;

-- Complete history of a receipt, on both networks, in order.
CREATE VIEW v_receipt_history AS
SELECT receipt_id, time_central, network, event, from_party, to_party, detail, token_id, block_number, log_index, tx_hash, event_id, evidence FROM ledger_event ORDER BY receipt_id, time_utc, network, block_number, log_index;

-- Clause 4.2: receipts the Bank holds whose elevator stock record gives reason to doubt the grain. Uses the latest stock extract.
CREATE VIEW v_stock_doubt AS
SELECT e.receipt_id, r.warehouse, h.credited_borrower AS borrower, r.grain, q.bushels_x100/100.0 AS ledger_bushels, e.net_bushels_x100/100.0 AS stock_bushels, e.stock_status, e.status_date, e.loadout_ticket, e.record_updated, e.extract_central,
  CASE WHEN e.stock_status='SHIPPED' THEN q.bushels_x100 ELSE q.bushels_x100-e.net_bushels_x100 END/100.0 AS bushels_in_doubt
FROM elevator_stock e JOIN receipt r USING(receipt_id) JOIN holding h ON h.receipt_id=e.receipt_id AND h.to_utc IS NULL AND h.lender_capacity IS NOT NULL
JOIN quantity_state q ON q.quantity_id=(SELECT x.quantity_id FROM quantity_state x WHERE x.receipt_id=e.receipt_id ORDER BY x.recorded_utc DESC, x.quantity_id DESC LIMIT 1)
WHERE e.extract_central=(SELECT max(extract_central) FROM elevator_stock) AND (e.stock_status<>'OPEN' OR abs(e.net_bushels_x100-q.bushels_x100)>1);
"""

class Names:
    """Party names for one edition. The master edition shows all. The Bank's edition shows only those clause 6.2
    allows for the receipt in question; every other Participant is 'Participant A', 'B' ... lettered afresh in each
    receipt, so that the letters cannot be used to follow one Participant from receipt to receipt."""
    def __init__(self, D, borrowers, release):
        self.acc, self.release, self.borrowers, self.letters = D["acc"], release, borrowers, defaultdict(dict)
        self.concerned = {rid: {h["credit"] for h in r["holding"] if h["credit"] in borrowers} for rid, r in D["receipts"].items()}
        self.licence = {rid: r["licence"] for rid, r in D["receipts"].items()}
    def allowed(self, rid, name, capacity):
        if name == self.acc.lender or name.startswith(self.acc.lender + " ("): return True
        if capacity in ("REGISTRY ADMINISTRATOR", "MIGRATION VAULT", "MIGRATOR", "AUTHORITY"): return True
        if capacity == "WAREHOUSE": return f"(lic. {self.licence[rid]})" in name
        return name in self.concerned[rid]
    def account(self, rid, account, ts):
        if account == ZERO: return None
        name, capacity = self.acc.at(account, ts)[:2]
        if self.release and not self.allowed(rid, name, capacity): return self.masked(rid, name)
        if capacity in ("MIGRATION VAULT", "MIGRATOR"): name += f" ({capacity.lower()})"
        return f"{name} [{account}]"
    def masked(self, rid, name):
        m = self.letters[rid]
        if name not in m: m[name] = chr(65 + len(m))
        return f"Participant {m[name]} (name withheld, cl. 6.2)"
    def person(self, rid, name):
        if not self.release or name in self.concerned[rid]: return name
        return self.masked(rid, name)

def describe(g, r, names):
    a, e = g["args"], g["event"]
    if e == "Transfer":
        if a["from"] == ZERO: return "Issued" if g["network"] == "WBR-1" or not any(t[0] == "WBR-1" for t in r["tokens"]) else "Recorded on WBR-2 after removal"
        if a["to"] == ZERO: return "No longer outstanding"
        if "migration vault" in (names.account(r["id"], a["to"], g["ts"]) or ""): return "Withdrawn from WBR-1 for removal"
        return "Transferred"
    if e == "Approval": return "Approval to transfer given" if a["approved"] != ZERO else "Approval to transfer ended"
    if e == "ReceiptIssued": return f"Quantity {a['quantity']}, grade {a['grade']}"
    if e == "ReceiptAmended": return f"{'Quantity' if a['field'] == 1 else 'Grade'} {a['oldValue']} to {a['newValue']}, effective {show(a['effectiveAt'])}"
    if e == "ReceiptSplit": return "Divided into receipts " + ", ".join(f"{r['licence']}-{n} (quantity {q})" for n, q in zip(a["childReceiptNos"], a["quantities"]))
    if e == "HoldPlaced": return "Hold placed: " + bytes.fromhex(a["reason"][2:]).rstrip(b"\0").decode()
    if e == "HoldReleased": return "Hold released"
    if e == "ReceiptCancelled": return "Cancelled: " + CANCEL_CAUSE.get(a["cause"], str(a["cause"]))
    if e == "ReceiptLocked": return "Locked for removal to WBR-2"
    if e == "ReceiptMigrated": return f"Recorded on WBR-2: quantity {a['quantity']} lb, grade {a['grade']}" + (" (DUPLICATE ENTRY for the same receipt)" if g["duplicate"] else "")

def fill(out, db, D, release):
    """Write the derived tables for one edition into out."""
    out.executescript(TABLES + VIEWS)
    R = D["receipts"]
    ins = lambda t, row: out.execute(f"INSERT INTO {t} VALUES({','.join('?' * len(row))})", row)
    borrowers = {n for n, in db.execute("SELECT DISTINCT name FROM terms_raw WHERE kind='principal'")}
    names = Names(D, borrowers, release); D["names"] = names
    if release: ids = {i for i, r in R.items() if any(h["cap"] for h in r["holding"])}                 # clause 6.1; all else is 6.4
    else: ids = set(R)
    extract = db.execute("SELECT max(extract_utc) FROM load_run").fetchone()[0]
    first, last = dt.date(2026, 2, 2), dt.datetime.fromtimestamp(extract, CENTRAL).date() + dt.timedelta(400)
    d = first
    while d <= last:
        m, c = central(f"{d} 17:00"), central(f"{cutoff_date(d)} 12:00")
        ins("measurement_calendar", (d.isoformat(), m, show(m), c, show(c), "COMPLETE TO RECORD CUT-OFF" if c <= extract else "PROVISIONAL: Record Cut-off is later than the last extract"))
        d += dt.timedelta(1)
    house = {r[0]: r[1] for r in db.execute("SELECT licence_no, warehouse FROM licence_raw ORDER BY entry_no")}
    order = sorted(ids, key=lambda i: (R[i]["licence"], R[i]["no"]))
    for rid in order:
        r = R[rid]
        ins("receipt", (rid, r["licence"], house[r["licence"]], r["no"], GRAIN[r["grain"]], show(r["deposited"]), r["parent"]))
        for n, t, role in r["tokens"]: ins("receipt_token", (rid, n, str(t), role))
        for g in r["events"]:
            a, e = g["args"], g["event"]; who = lambda k: names.account(rid, a[k], g["ts"]) if k in a else None
            frm, to = (who("owner"), who("approved")) if e == "Approval" else (who("from") or who("by"), who("to") or who("depositor"))
            ins("ledger_event", (g["id"], rid, g["ts"], show(g["ts"]), g["network"], g["block"], g["log_index"], g["tx"], g["block_hash"], str(a.get("tokenId", a.get("parentId"))), e, frm, to, describe(g, r, names) + (" [duplicate entry]" if g["duplicate"] and e != "ReceiptMigrated" else ""), int(g["duplicate"]), g["evidence"]))
        for h in r["holding"]:
            ins("holding", (None, rid, names.account(rid, h["account"], h["start"]), h["cap"], h["credit"], h["start"], h["to"], show(h["start"]), show(h["to"]), h["event"], h["end"], h["pledge"]))
        for q in r["qty"]: ins("quantity_state", (None, rid, q["x100"], q["eff"], q["rec"], show(q["eff"]), show(q["rec"]), q["raw"], q["unit"], q["event"], q["note"]))
        for q in r["grade"]: ins("grade_state", (None, rid, q["grade"], q["eff"], q["rec"], q["event"]))
        for k in r["hold"]:
            moved = any(t[0] == "WBR-2" for t in r["tokens"])
            ins("hold_state", (None, rid, k["reason"], names.account(rid, k["by"], k["start"]), k["start"], k["to"], show(k["start"]), show(k["to"]), k["event"], k["end"],
                "NO - placed on WBR-1; continues under cl. 5.1" if k["net"] == "WBR-1" and k["to"] is None and moved else None))
        if r.get("overstated") and r.get("shown"):
            s = r["shown"]; q = r["qty"][-1]["x100"]
            ins("wbr2_quantity_check", (rid, GRAIN[r["grain"]], q, s["raw"], s["x100"], s["x100"] - q, s["event"]))
    for r in db.execute("SELECT entry_no,licence_no,warehouse,location,standing,effective_date,posted_at_central,notice_ref FROM licence_raw ORDER BY entry_no"):
        p = central(r[6]); ins("licence_entry", r[:6] + (p, show(p), r[7]))
    for kind, date, key, name, amount in db.execute("SELECT kind,measurement_date,key,name,amount_x10000 FROM terms_raw ORDER BY 1,2,3").fetchall():
        if kind == "price": ins("posted_price", (date, key, amount))
        else: ins("loan", (date, key, name, amount))
    for s in db.execute("SELECT l.extract_utc,s.licence_no,s.receipt_no,s.grain,s.depositor,s.deposit_date,s.gross_lb,s.dockage_pct,s.net_lb,s.grade,s.wms_status,s.status_date,s.loadout_ticket,s.record_updated FROM stock_raw s JOIN load_run l USING(load_id) ORDER BY 1,2,3").fetchall():
        rid = f"{s[1]}-{s[2]}"
        if rid not in R: raise Stop(f"Elevator stock row {rid} has no receipt on the ledger")
        if WMS_GRAIN[s[3]] != R[rid]["grain"]: raise Stop(f"Elevator stock row {rid}: grain differs from the ledger")
        if rid in ids: ins("elevator_stock", (rid, show(s[0]), names.person(rid, s[4]), s[5], s[6], s[7], s[8], cents(s[8], R[rid]["grain"]), s[9], s[10], s[11], s[12], s[13]))
    # Bank's ledger: for each date, the sheet in the latest workbook supplied
    full = {k: n for k, n in db.execute("SELECT key,name FROM terms_raw WHERE kind='principal' ORDER BY load_id")}
    for r in db.execute("SELECT measurement_date,row_no,loan_no,licence_no,receipt_no,token_as_listed,grain,bushels_x100,pledged_on FROM ledger_raw l WHERE load_id=(SELECT max(load_id) FROM ledger_raw x WHERE x.measurement_date=l.measurement_date) ORDER BY 1,2").fetchall():
        if r[2] not in full: raise Stop(f"Loan {r[2]} is on the Bank's ledger but not in its schedule of loans")
        ins("lender_ledger", (r[0], r[1], r[2], full[r[2]], f"{r[3]}-{r[4]}", r[5], r[6], r[7], r[8]))
    listed = defaultdict(set)
    for rid, b in out.execute("SELECT receipt_id,borrower FROM lender_ledger"): listed[rid].add(b)
    D["attempts"] = defaultdict(list)
    for g in sorted(D["failed"], key=lambda g: (g["received"], g["log_index"])):
        if g["event"] != "Transfer" or D["acc"].lender_capacity(g["args"]["to"], g["settled_ts"] or central("2026-07-01 00:00")) is None: continue
        rid = next(i for i, r in R.items() if ("WBR-1", g["args"]["tokenId"], "RECEIPT") in r["tokens"])
        if release and rid not in listed and rid not in ids: continue                                  # clause 6.3 reaches only receipts the Bank lists
        sender = D["acc"].at(g["args"]["from"], central("2026-07-01 00:00"))[0]
        shown_sender = sender if not release or sender in listed[rid] else "Name withheld, cl. 6.2"
        seen = int(dt.datetime.fromisoformat(g["received"].replace("Z", "+00:00")).timestamp())
        outcome = ("Not completed. The block that carried it was replaced and the transaction was not put through again." if g["outcome"] == "DROPPED" else
                   f"Not completed. The block that carried it was replaced; the transaction was put through again in WBR-1 block {g['settled_block']} and failed.")
        ins("attempted_transfer", (rid, show(seen), shown_sender, g["tx"], outcome))
        D["attempts"][rid].append((seen, g["outcome"], g["settled_block"], g["tx"]))
    return ids

# --------------------------------------------------------------- reconciliation
CAUSES = {
 "NOT COMPLETED": "Transfer announced on the message feed but never completed", "AFTER 5 PM": "Received after the Measurement Time", "RETURNED": "Returned to the borrower before the Measurement Time",
 "DIVIDED": "Receipt divided; original no longer outstanding", "HOLD": "Hold in force", "LICENCE": "Warehouse licence suspended", "UNIT": "Hundredths of a bushel read as pounds",
 "WBR-2 QUANTITY": "Quantity overstated on WBR-2 by the migration tool", "AMENDED": "Quantity amendment not taken up", "AMENDED EARLY": "Amendment taken up before it was effective",
 "DUPLICATE": "One receipt entered twice on WBR-2", "IN TRANSIT": "Withdrawn from WBR-1, not yet on WBR-2", "RETURNED LATER": "Returned only after the Measurement Time", "WRONG NUMBER": "Entered under another warehouse's licence number",
 "BORROWER": "Listed under the wrong borrower", "NEVER HELD": "Bank is not and has not been Holder of Record", "UNEXPLAINED": "Cause not established"}

def reconcile(out, D):
    R, names, attempts = D["receipts"], D["names"], D["attempts"]
    scheduled = central(RELEASE_2_SCHEDULED)
    bu = lambda x: f"{x / 100:,.2f}"
    sig = lambda t: f"{float(t):.11e}"
    token_owner = {sig(t): i for i, r in R.items() for _, t, _ in r["tokens"]}
    house = dict(out.execute("SELECT DISTINCT licence_no, warehouse FROM licence_entry"))
    for date, in out.execute("SELECT DISTINCT measurement_date FROM lender_ledger ORDER BY 1").fetchall():
        m, cut = out.execute("SELECT measurement_utc,record_cutoff_utc FROM measurement_calendar WHERE measurement_date=?", (date,)).fetchone()
        mine = {r[0]: r[1:] for r in out.execute("SELECT receipt_id,borrower,bushels_x100,eligible_x100,reason_not_eligible,lender_capacity,quantity_event_id,licence_entry_no FROM v_rule WHERE basis='STATEMENT' AND measurement_date=?", (date,))}
        theirs = defaultdict(list)
        for r in out.execute("SELECT receipt_id,borrower,bushels_x100,token_as_listed,grain FROM lender_ledger WHERE measurement_date=? ORDER BY row_no", (date,)): theirs[r[0]].append(r[1:])
        # ledger rows whose token belongs to another receipt: the number was entered wrongly
        wrong = {}
        for rid, rows in theirs.items():
            for b, x, t, gr in rows:
                owner = token_owner.get(sig(t)) if t else None
                if owner and owner != rid: wrong[rid] = owner
        right = {v: k for k, v in wrong.items()}
        for rid in sorted(set(theirs) | set(mine), key=lambda i: tuple(map(int, i.split("-")))):
            rows, me, r = theirs.get(rid, []), mine.get(rid), R.get(rid)
            if me and me[4] != "SECURED PARTY" and not rows: continue                                   # trust holdings: not listed by either side
            led, elig = sum(x[1] for x in rows), me[2] if me else 0
            b_led, b_me = (rows[0][0] if rows else None), (me[0] if me else None)
            if led == elig and (not rows or not me or b_led == b_me): continue
            eff, say, do, ev = [], [], [], []
            rest = led                                                                                  # ledger figure still to be explained
            def cause(code, change, text, action, by, *events):
                nonlocal rest
                eff.append((code, change)); say.append(text); do.append((action, by)); ev.extend(x for x in events if x); rest += change
            held = [h for h in r["holding"] if h["cap"] == "SECURED PARTY"] if r else []
            if rid in wrong:
                o = wrong[rid]
                cause("WRONG NUMBER", -led, f"The token listed on this row is that of receipt {o}, which the Bank does hold; the row gives licence {R[rid]['licence']} where it should give {R[o]['licence']}. The Bank is not, and has not been, Holder of Record of receipt {rid}.",
                      f"Change the licence number on the ledger row to {R[o]['licence']}.", "Bank (Collateral)")
            elif rows and not held:
                at = attempts.get(rid)
                if at:
                    seen, outcome, block, tx = at[0]
                    how = "that block was then replaced and the transaction was not put through again" if outcome == "DROPPED" else f"that block was then replaced, and the transaction was put through again in block {block} and failed"
                    cause("NOT COMPLETED", -led, f"A transfer to the Bank was announced on {words(seen)}; {how}. The Bank is not, and has not been, Holder of Record.",
                          "Take off the ledger and give it no value. Take the matter up with the borrower and look to other collateral.", "Bank (Lending)", "tx " + tx)
                else: cause("NEVER HELD", -led, "The Bank is not, and has not been, Holder of Record.", "Take off the ledger.", "Bank (Collateral)")
            elif rows and not me:
                h = held[0]; before = [x for x in held if x["start"] <= m]
                split = next((g for g in r["events"] if g["event"] == "ReceiptSplit" and g["ts"] <= m), None)
                first = next(g for g in r["events"] if g["id"] == h["event"]).get("announced")
                early = f" It was first announced at {words(first).split(' at ')[1]}, in a block that was then replaced." if first and first <= m < h["start"] else ""
                if not before: cause("AFTER 5 PM", -led, f"The transfer to the Bank was completed on {words(h['start'])}, after the Measurement Time of 5:00 p.m." + early, "None for this statement; the receipt counts for later dates on which the Bank holds it. Apply the 5:00 p.m. test to the Ledger time when the ledger is made up.", "Bank (Collateral)", h["event"])
                elif split: cause("DIVIDED", -led, f"Divided on {words(split['ts'])} into " + " and ".join(f"{r['licence']}-{n}" for n in split["args"]["childReceiptNos"]) + ", which the ledger also lists. The original is no longer outstanding and has been counted twice.", "Take the original off the ledger.", "Bank (Collateral)", split["id"])
                else: cause("RETURNED", -led, f"The Bank transferred the receipt back to the borrower on {words(before[-1]['to'])}.", "Take off the ledger.", "Bank (Collateral)", before[-1]["end"])
            else:
                total, qev = me[1], me[5]
                if rid in right:
                    other = right[rid]; amount = sum(x[1] for x in theirs[other])
                    cause("WRONG NUMBER", amount, f"Held by the Bank, but listed under number {other} (see that entry).", f"Corrected when the row for {other} is corrected.", "Bank (Collateral)")
                elif not rows:
                    lock = next((g for g in r["events"] if g["event"] == "ReceiptLocked"), None)
                    back = next((g for g in r["events"] if g["event"] == "ReceiptMigrated"), None)
                    h = next(h for h in held if h["start"] <= m and (h["to"] is None or h["to"] > m))
                    if lock and lock["ts"] <= m and (back is None or back["ts"] > m):
                        when = f"It was recorded on WBR-2 on {words(back['ts'])}." if back else "It had still not been recorded on WBR-2 at the last extract."
                        cause("IN TRANSIT", total, f"Withdrawn from WBR-1 on {words(lock['ts'])} for removal. {when} Under clause 5.2 it remained outstanding in the Bank's hands.",
                              "Restore to the ledger." if back else "Restore to the ledger. Record the receipt on WBR-2.", "Bank (Collateral)" if back else "Bank (Collateral); Registry (Engineering) to record", lock["id"], back and back["id"])
                    elif h["to"] and h["to"] > m: cause("RETURNED LATER", total, f"The Bank transferred the receipt back to the borrower on {words(h['to'])}, after the Measurement Time. It was held, and counts, at 5:00 p.m.", "None for this statement; it is rightly off the ledger from then on.", "No action", h["end"])
                    else: cause("UNEXPLAINED", total, "Held by the Bank but not listed.", "Restore to the ledger.", "Bank (Collateral)", h["event"])
                if len(rows) > 1:
                    dup = next((g for g in r["events"] if g.get("duplicate") and g["event"] == "ReceiptCancelled"), None); one = next(g for g in r["events"] if g.get("duplicate"))
                    cause("DUPLICATE", -sum(x[1] for x in rows[1:]), f"On removal the Registry entered this receipt on WBR-2 twice, the second time on {words(one['ts'])}. It is one receipt (clause 5.1)" + (f"; the second entry was cancelled as entered in error on {words(dup['ts'])}." if dup else "."),
                          "Keep one row only." , "Bank (Collateral)", one["id"], dup and dup["id"])
                if rest != total and rows or rid in right and rest != total:
                    q = next(x for x in r["qty"] if x["event"] == qev); issued = r["qty"][0]; shown = [g for g in r["events"] if g["event"] == "ReceiptMigrated"]
                    later = [x for x in r["qty"] if x["eff"] > m and x["x100"] == rest]; earlier = [x for x in r["qty"] if x["x100"] == rest and x["rec"] < q["rec"]]
                    first_shown = cents(shown[0]["args"]["quantity"], r["grain"]) if shown else (r["shown"]["x100"] if r.get("shown") else None)
                    if issued["unit"].startswith("hund") and issued["rec"] >= scheduled and cents(issued["raw"], r["grain"]) == rest:
                        cause("UNIT", total - rest, f"The Ledger recorded {issued['raw']} on {words(issued['rec'])}, in hundredths of a bushel ({bu(issued['x100'])} bu). Read as pounds it gives {bu(rest)} bu. The change to pounds was planned for May 18 but took effect on {words(D['upgrade_ts'])}" + (", just after this receipt was written in the same block." if issued["rec"] == D["upgrade_ts"] else "."),
                              f"Correct the ledger to {bu(total)} bu.", "Bank (Collateral)", issued["event"])
                    elif r.get("tool_error") and abs(first_shown - rest) <= 1:
                        child = f" It was issued on division of {r['parent']}, whose figure was overstated." if r["parent"] and not shown else ""
                        cause("WBR-2 QUANTITY", total - rest, f"WBR-2 shows {bu(rest)} bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of {GRAIN[r['grain']].lower()} is 56 lb.{child} Removal does not change quantity (clause 5.1).",
                              f"Correct the ledger to {bu(total)} bu. Correct the quantity recorded on WBR-2.", "Bank (Collateral); Registry (Engineering) to correct WBR-2", (shown[0]["id"] if shown else r["shown"]["event"]), q["event"])
                    elif later: cause("AMENDED EARLY", total - rest, f"The amendment to {bu(rest)} bu was recorded on {words(later[0]['rec'])} but is effective {words(later[0]['eff'])}. {bu(total)} bu stood at the Measurement Time.", "None for this statement; the ledger figure is right from the effective date.", "No action", later[0]["event"])
                    elif earlier: cause("AMENDED", total - rest, f"Amended to {bu(total)} bu, effective {words(q['eff'])}, recorded {words(q['rec'])}, which is before the Record Cut-off.", f"Correct the ledger to {bu(total)} bu.", "Bank (Collateral)", q["event"])
                    else: cause("UNEXPLAINED", total - rest, "Quantity differs; cause not established.", "Compare records.", "Bank and Registry")
                if elig == 0 and me[3].startswith("Hold"):
                    k = next(k for k in r["hold"] if k["start"] <= m and (k["to"] is None or k["to"] > m))
                    who = re.sub(r" \[.*", "", names.account(rid, k["by"], k["start"]) or ""); who = re.sub(r" \(lic.*", "", who)
                    moved = date > "2026-07-11" and k["net"] == "WBR-1"
                    text = f"Hold for {k['reason'].lower()} placed by {who} on {words(k['start'])}, in force at the Measurement Time." + (" WBR-2 does not show it, but under clause 5.1 it continues until released." if moved else "")
                    if k["to"]: action, by = f"None now: the hold was released on {words(k['to'])} and the receipt counts from then.", "No action"
                    else: action, by = "Do not count until released. Ask the borrower to have the hold cleared. Show the hold on WBR-2.", "Bank (Lending); Registry (Engineering) to show the hold"
                    cause("HOLD", -total, text, action, by, k["event"], k["end"])
                elif elig == 0:
                    s = out.execute("SELECT effective_date,posted_central,notice_ref,entry_no,standing FROM licence_entry WHERE entry_no=?", (me[6],)).fetchone()
                    eff_day = dt.date.fromisoformat(s[0]); cause("LICENCE", -total, f"The licence of {house[r['licence']]} was {s[4].lower()} with effect from {eff_day:%B} {eff_day.day}, {eff_day.year} (notice {s[2]}), posted {words(central(s[1][:16]))}, before the Record Cut-off.",
                          "Do not count while the suspension lasts. Seek replacement collateral or delivery of the grain.", "Bank (Lending)", f"licence entry {s[3]}")
                if rows and b_led != b_me:
                    cause("BORROWER", 0, f"Transferred to the Bank by {b_me}, not {b_led}; clause 2.4 credits the Borrower who transferred it.", f"Move to the loan of {b_me}.", "Bank (Collateral)", next(h for h in held if h["pledge"])["pledge"])
            if rest != elig: raise Stop(f"Reconciliation of {rid} at {date} does not close")
            label = [CAUSES[c] for c, _ in eff]
            if len(eff) > 2: label, eff = [label[0], "; ".join(label[1:])], [eff[0], ("*", sum(x for _, x in eff[1:]))]
            label += [None] * (2 - len(label)); eff += [(None, None)] * (2 - len(eff)); acts = [a for a, _ in do]; bys = []
            for _, b in do:
                for part in b.split("; "):
                    if part not in bys and not (part == "No action" and len(do) > 1): bys.append(part)
            grain = rows[0][3] if rows else GRAIN[r["grain"]]
            out.execute("INSERT INTO reconciliation VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (date, rid, b_led, b_me, grain, led / 100, elig / 100, (elig - led) / 100, label[0], eff[0][1] / 100,
                label[1], eff[1][1] / 100 if label[1] else None, " ".join(say).replace("..", "."), " ".join(dict.fromkeys(acts)), "; ".join(bys), ", ".join(dict.fromkeys(ev))))


# ------------------------------------------------------------------- statements
LINE_SQL = """SELECT measurement_date,receipt_id,borrower,grain,bushels,eligible,reason_not_eligible,price,collateral_value,pledge_event_id,holder_event_id,quantity_event_id,hold_event_id,licence_entry_no
 FROM v_position_receipt WHERE measurement_date=? ORDER BY receipt_id"""
POS_SQL = "SELECT measurement_date,loan_no,borrower,eligible_bushels,collateral_value,principal,required_value,coverage_pct,required_coverage_met,over_or_short FROM v_position WHERE measurement_date=? ORDER BY loan_no"

def statement_body(der, date):
    body = json.dumps(dict(position=[list(r) for r in der.execute(POS_SQL, (date,))], lines=[list(r) for r in der.execute(LINE_SQL, (date,))]), separators=(",", ":"))
    return body, hashlib.sha256(body.encode()).hexdigest()

def check_statements(db, der):
    for date, digest, body in db.execute("SELECT measurement_date,sha256,body FROM statement ORDER BY 1").fetchall():
        new, d2 = statement_body(der, date)
        if hashlib.sha256(body.encode()).hexdigest() != digest: raise Stop(f"The stored statement for {date} has been altered")
        if d2 != digest:
            a, b = json.loads(body), json.loads(new)
            diff = [x for x in b["position"] + b["lines"] if x not in a["position"] + a["lines"]][:5]
            raise Stop(f"The statement made for {date} is not reproduced. First differences: {diff}")
        print(f"  statement for {date} reproduced exactly ({digest[:16]})")

def make_statement(db, der, date):
    m, c, status = der.execute("SELECT measurement_utc,record_cutoff_utc,records_status FROM measurement_calendar WHERE measurement_date=?", (date,)).fetchone()
    extract = db.execute("SELECT max(extract_utc) FROM load_run").fetchone()[0]
    if db.execute("SELECT 1 FROM statement WHERE measurement_date=?", (date,)).fetchone(): return print(f"  statement for {date} was already made; it stands")
    if not status.startswith("COMPLETE"): raise Stop(f"No statement can be made for {date}: its Record Cut-off ({show(c)}) is later than the extracts")
    if der.execute("SELECT count(*) FROM posted_price WHERE measurement_date=?", (date,)).fetchone()[0] < 4 or not der.execute("SELECT 1 FROM loan WHERE measurement_date=?", (date,)).fetchone():
        raise Stop(f"No statement can be made for {date}: the Bank has not supplied prices and principal")
    body, digest = statement_body(der, date)
    later = [list(r) for r in der.execute("SELECT * FROM v_subsequent_entry WHERE measurement_date=? ORDER BY receipt_id", (date,))]
    db.execute("INSERT INTO statement(measurement_date,extract_utc,measurement_utc,cutoff_utc,sha256,body,subsequent) VALUES(?,?,?,?,?,?,?)", (date, extract, m, c, digest, body, json.dumps(later)))
    print(f"  statement for {date} made ({digest[:16]})")


# --------------------------------------------------------------- Bank's edition
READ_ME = [
 ("What this is", "Collateral data repository under Agreement RS-2026-009, Bank's edition. It holds every receipt of which the Bank is or has been Holder of Record, each with its whole history on WBR-1 and WBR-2."),
 ("Position by borrower", "SELECT * FROM v_position WHERE measurement_date = '2026-07-31';   -- put any Measurement Date in place of the one shown"),
 ("Position by borrower and grain", "SELECT * FROM v_position_grain WHERE measurement_date = '2026-07-31';"),
 ("Position receipt by receipt", "SELECT * FROM v_position_receipt WHERE measurement_date = '2026-07-31';   -- each row names the ledger events its figures rest on"),
 ("Trace a figure", "SELECT * FROM ledger_event WHERE event_id = '<any event id from the row>';   -- gives network, block, transaction and log index"),
 ("History of a receipt", "SELECT * FROM v_receipt_history WHERE receipt_id = '3118-1009';   -- licence number, hyphen, receipt number"),
 ("Subsequent Entries (cl. 3.1)", "SELECT * FROM v_subsequent_entry WHERE measurement_date = '2026-07-31';"),
 ("Position with Subsequent Entries", "SELECT * FROM v_position_with_subsequent_entries WHERE measurement_date = '2026-07-31';   -- for information; not the statement"),
 ("Stock records in doubt (cl. 4.2)", "SELECT * FROM v_stock_doubt;"),
 ("Reconciliation to the Bank's ledger", "SELECT * FROM reconciliation WHERE measurement_date = '2026-07-31';"),
 ("Statements as made", "statement_made, statement_position and statement_line keep each statement as it was made. The views recompute the same figures from the events."),
 ("Dates without prices", "Prices and principal are held only for dates the Bank has supplied. For other dates v_position gives eligible bushels and leaves value and coverage blank."),
 ("records_status", "PROVISIONAL means the Record Cut-off for the date falls after the last extract, so later matters could still change the answer."),
 ("Names withheld (cl. 6.2)", "Other Participants appear as Participant A, B and so on. The letters start afresh for each receipt and carry no meaning between receipts."),
 ("Receipts never held (cl. 6.3)", "attempted_transfer describes transfers to the Bank that were announced and not completed, for receipts on the Bank's ledger. Nothing else about those receipts may be given."),
 ("Units", "Columns ending _x100 are hundredths of a bushel; _x10000 are ten-thousandths of a dollar; _utc are Unix seconds. ledger_value is the number as it stands on the ledger, in ledger_unit."),
 ("Quantity on WBR-2", "wbr2_quantity_check lists receipts whose quantity is still overstated on WBR-2 by the migration tool. The position uses the quantity before removal (cl. 5.1)."),
]

def write_release(path, db, D):
    tmp = path + ".tmp"
    if os.path.exists(tmp): os.remove(tmp)
    out = sqlite3.connect(tmp)
    out.execute("PRAGMA page_size=4096"); out.execute("CREATE TABLE read_me(line INTEGER PRIMARY KEY, topic TEXT, text TEXT)")
    out.executemany("INSERT INTO read_me(topic,text) VALUES(?,?)", READ_ME)
    out.execute("CREATE TABLE source_file(name TEXT, kind TEXT, sha256 TEXT, bytes INTEGER, extract_central TEXT)")
    for r in db.execute("SELECT name,kind,sha256,bytes,extract_utc FROM source_file JOIN load_run USING(load_id) ORDER BY file_id"): out.execute("INSERT INTO source_file VALUES(?,?,?,?,?)", r[:4] + (show(r[4]),))
    ids = fill(out, db, D, release=True)
    reconcile(out, D)
    for date, extract, digest, body in db.execute("SELECT measurement_date,extract_utc,sha256,body FROM statement ORDER BY 1"):
        m, c = out.execute("SELECT measurement_time_central,record_cutoff_central FROM measurement_calendar WHERE measurement_date=?", (date,)).fetchone()
        out.execute("INSERT INTO statement_made VALUES(?,?,?,?,?)", (date, m, c, show(extract), digest)); b = json.loads(body)
        out.executemany("INSERT INTO statement_position VALUES(?,?,?,?,?,?,?,?,?,?)", b["position"])
        out.executemany("INSERT INTO statement_line VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)", b["lines"])
        if statement_body(out, date)[1] != digest: raise Stop(f"The Bank's edition does not reproduce the statement for {date}")
    out.commit(); out.execute("ANALYZE"); out.commit(); out.execute("VACUUM"); out.close()
    gate(tmp, D, ids)
    os.replace(tmp, path)

def gate(path, D, ids):
    """Refuse to release a file that names anyone, or any receipt, clause 6 keeps from the Bank."""
    acc, names, R = D["acc"], D["names"], D["receipts"]
    out = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    people = [(n, c, a) for a, rows in acc.by.items() for n, c, _, _ in rows]
    raw = open(path, "rb").read().lower()
    ever = {b for s in names.concerned.values() for b in s} | names.borrowers
    for n, c, a in people:
        public = c in ("WAREHOUSE", "REGISTRY ADMINISTRATOR", "MIGRATION VAULT", "MIGRATOR", "AUTHORITY") or n.startswith(acc.lender) or n in ever
        if not public and (n.lower().encode() in raw or a[2:].encode() in raw or bytes.fromhex(a[2:]) in raw): raise Stop("RELEASE REFUSED: the Bank's edition identifies a Participant it may not")
    listed = {r for r, in out.execute("SELECT receipt_id FROM lender_ledger")}
    for t, in out.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite%'").fetchall():
        cols = [c[1] for c in out.execute(f"PRAGMA table_info({t})")]
        if "receipt_id" not in cols: continue
        at = cols.index("receipt_id")
        for row in out.execute(f"SELECT * FROM {t}"):
            rid = row[at]
            if rid not in ids and not (t in ("lender_ledger", "reconciliation", "attempted_transfer") and rid in listed): raise Stop(f"RELEASE REFUSED: {t} holds a receipt the Bank may not be told of")
            if t == "lender_ledger": continue                                                          # the Bank's own words
            text = " ".join(str(v) for v in row if v is not None)
            for n, c, a in people:
                if (n in text or a in text.lower()) and not names.allowed(rid, n, c) and not (n in {b for b, in out.execute("SELECT borrower FROM lender_ledger WHERE receipt_id=?", (rid,))}) and not any(n != m and n in m and m in text for m, _, _ in people):
                    raise Stop(f"RELEASE REFUSED: {t}, receipt {rid}, identifies a Participant it may not")
    for rid, r in R.items():
        if rid not in ids and any(str(t).encode() in raw for n, t, _ in r["tokens"] if n == "WBR-2"): raise Stop("RELEASE REFUSED: token of a receipt the Bank may not be told of")
    print(f"  Bank's edition passed the clause 6 check: {len(ids)} receipts")


# ------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="Build the RS-2026-009 collateral data repository")
    ap.add_argument("--inputs", required=True, help="folder holding this month's extracts and the Bank's new ledger")
    ap.add_argument("--master", required=True, help="the Registry's master file; created on the first run. NOT for release")
    ap.add_argument("--release", required=True, help="where to write the Bank's edition")
    ap.add_argument("--internal", help="also write the Registry's own edition, with every receipt and all names. NOT for release")
    ap.add_argument("--extract-time", required=True, help="Central time to which ALL the extracts are complete, e.g. '2026-08-10 06:00'")
    ap.add_argument("--statement", action="append", default=[], metavar="YYYY-MM-DD", help="make the statement for this Measurement Date (repeat as needed)")
    ap.add_argument("--lender", default="Verdigris Plains Bank, N.A.")
    a = ap.parse_args()
    for path in (a.master, a.release):
        if not os.path.isdir(os.path.dirname(os.path.abspath(path))): ap.error(f"no such folder: {os.path.dirname(path)}")
    db = sqlite3.connect(a.master); db.isolation_level = None
    try:
        db.executescript(MASTER_SQL); db.execute("BEGIN")
        print("Loading"); load_inputs(db, a.inputs, central(a.extract_time))
        print("Deriving receipt histories"); D = derive(db, a.lender)
        der = sqlite3.connect(":memory:"); fill(der, db, D, release=False)
        print(f"  {len(D['receipts'])} receipts, {len(D['logs'])} settled events")
        print("Statements"); check_statements(db, der)
        for date in sorted(set(a.statement)): make_statement(db, der, date)
        print("Writing the Bank's edition"); write_release(a.release, db, D)
        if a.internal:
            der.commit(); keep = sqlite3.connect(a.internal); der.backup(keep); keep.close(); print("Registry's own edition written: every receipt, every name. NOT for release")
        db.execute("COMMIT")
    except Stop as e:
        if db.in_transaction: db.execute("ROLLBACK")
        tmp = a.release + ".tmp"
        if os.path.exists(tmp): os.remove(tmp)
        sys.exit(f"STOPPED, nothing changed: {e}")
    print("Done")

if __name__ == "__main__":
    main()
