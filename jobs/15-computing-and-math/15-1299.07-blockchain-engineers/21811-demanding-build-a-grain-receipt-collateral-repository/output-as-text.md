# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## repository\_program/build\_repository.py

[Open the file](output/repository_program/build_repository.py) · Python code, 79 KB

```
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

… (the rest is in the original file)
```

## repository\_program/position\_query.sql

[Open the file](output/repository_program/position_query.sql) · SQL code, 1 KB

```
-- Position under Agreement RS-2026-009 for any Measurement Date.
-- sqlite3 verdigris_collateral_repository.db
-- .headers on
-- .mode column
-- .parameter set :measurement_date "'2026-07-31'"
-- .read position_query.sql
-- In a tool without parameters, put the date in quotes in place of :measurement_date.

-- 1. By borrower
SELECT * FROM v_position WHERE measurement_date = :measurement_date ORDER BY loan_no;

-- 2. By borrower and grain
SELECT * FROM v_position_grain WHERE measurement_date = :measurement_date ORDER BY borrower, grain;

-- 3. By receipt, each with the ledger events behind it
SELECT * FROM v_position_receipt WHERE measurement_date = :measurement_date ORDER BY borrower, receipt_id;

-- 4. Subsequent Entries (clause 3.1)
SELECT * FROM v_subsequent_entry WHERE measurement_date = :measurement_date ORDER BY borrower, receipt_id;
```

## repository\_program/README.md

[Open the file](output/repository_program/README.md) · text, 3 KB

# Running the repository program

`build_repository.py` needs Python 3.9 or later and one package: `pip install openpyxl`.

## Each month

1. Wait until the Record Cut-off for the month has passed: 12:00 noon Central on the third Business Day after the Measurement Date.
2. Take the extracts, all complete to the same time. Put them in a new folder with the Bank's new ledger. Keep the file name beginnings shown below.
3. Run the program against the **same master file** as last month:

```
python3 build_repository.py \
  --inputs  extracts/2026-09 \
  --master  registry_master.db \
  --release verdigris_collateral_repository.db \
  --extract-time "2026-09-04 06:00" \
  --statement 2026-08-31
```

Repeat `--statement` for more than one date. Leave it out to refresh the repository without making a statement.

| File name | When needed |
|---|---|
| `wbr2_getlogs*.json` | Every month. Whole ledger, first block to latest |
| `elevator_wms_receipts*.csv` | Every month |
| `warehouse_licence_standing*.csv`, `participant_accounts*.csv` | Every month. Whole record, old entries included |
| `*pledged_receipts_ledger*.xlsx` | Every month. Same layout as July: a `Pledged` sheet with its date in row 2, `Loans`, `Posted prices` |
| `wbr1_block_archive*.jsonl`, `wbr1_listener_capture*.jsonl`, `registry_event_interface*.json` | First run only. WBR-1 is closed |

The August 2026 release was made with all the files in one folder, `--extract-time "2026-08-10 06:00"`, `--statement 2026-06-30` and `--statement 2026-07-31`.

## What may leave the Registry

Only the file named by `--release`. It holds only receipts the Bank is or has been Holder of Record of, and withholds names as clause 6 requires. The program scans it before writing it and refuses if it finds anything it should not.

**Never send the master file.** It holds every raw extract. The same goes for the optional `--internal` file, which shows every receipt and every name for the Registry's own use. Back up the master file after each run and keep it six years (clause 3.2).

## How statements stay reproducible

- The master file only grows. The input files themselves are kept inside it.
- A statement counts only what was recorded by its Record Cut-off.
- Each statement is stored with a SHA-256 checksum. Every run recomputes all of them and stops if one differs.
- Once a statement is made, a price or principal restated in a later ledger is reported on screen and not used for that date.

## If it stops

A `STOPPED` message means nothing was changed and no file was written. The message says what was found. The usual ones:

| Message | What to do |
|---|---|
| Record Cut-off is later than the extracts | Take fresh extracts after the cut-off |
| Loaded earlier, is missing from ... | The WBR-2 extract is not complete. Take it again |
| ... was X when first loaded and is Y in the new extract | A past record has been changed at source. Find out why; do not edit the master file |
| WBR-2 quantity differs ... in a way not yet understood | Look at the receipt before going on |
| The Bank has not supplied prices and principal | Ask the Bank for them |
| RELEASE REFUSED | Do not release. Find what would have been disclosed |

Reading the repository: open the `read_me` table in it, or see `position_query.sql`.

## verdigris\_collateral\_repository.db

[Open the file](output/verdigris_collateral_repository.db) · SQLite database, 1.6 MB

**Table: read\_me** (17 rows)

| line | topic | text |
|---|---|---|
| 1 | What this is | Collateral data repository under Agreement RS-2026-009, Bank's edition. It holds every receipt of which the Bank is or has been Holder of Record, each with its whole history on WBR-1 and WBR-2. |
| 2 | Position by borrower | SELECT \* FROM v\_position WHERE measurement\_date = '2026-07-31';   -- put any Measurement Date in place of the one shown |
| 3 | Position by borrower and grain | SELECT \* FROM v\_position\_grain WHERE measurement\_date = '2026-07-31'; |
| 4 | Position receipt by receipt | SELECT \* FROM v\_position\_receipt WHERE measurement\_date = '2026-07-31';   -- each row names the ledger events its figures rest on |
| 5 | Trace a figure | SELECT \* FROM ledger\_event WHERE event\_id = '&lt;any event id from the row&gt;';   -- gives network, block, transaction and log index |
| 6 | History of a receipt | SELECT \* FROM v\_receipt\_history WHERE receipt\_id = '3118-1009';   -- licence number, hyphen, receipt number |
| 7 | Subsequent Entries (cl. 3.1) | SELECT \* FROM v\_subsequent\_entry WHERE measurement\_date = '2026-07-31'; |
| 8 | Position with Subsequent Entries | SELECT \* FROM v\_position\_with\_subsequent\_entries WHERE measurement\_date = '2026-07-31';   -- for information; not the statement |
| 9 | Stock records in doubt (cl. 4.2) | SELECT \* FROM v\_stock\_doubt; |
| 10 | Reconciliation to the Bank's ledger | SELECT \* FROM reconciliation WHERE measurement\_date = '2026-07-31'; |
| 11 | Statements as made | statement\_made, statement\_position and statement\_line keep each statement as it was made. The views recompute the same figures from the events. |
| 12 | Dates without prices | Prices and principal are held only for dates the Bank has supplied. For other dates v\_position gives eligible bushels and leaves value and coverage blank. |
| 13 | records\_status | PROVISIONAL means the Record Cut-off for the date falls after the last extract, so later matters could still change the answer. |
| 14 | Names withheld (cl. 6.2) | Other Participants appear as Participant A, B and so on. The letters start afresh for each receipt and carry no meaning between receipts. |
| 15 | Receipts never held (cl. 6.3) | attempted\_transfer describes transfers to the Bank that were announced and not completed, for receipts on the Bank's ledger. Nothing else about those receipts may be given. |

… (2 more rows in the original file)

**Table: source\_file** (8 rows)

| name | kind | sha256 | bytes | extract\_central |
|---|---|---|---|---|
| registry\_event\_interface.json | interface | 9bdecedc1f242546bfb0b1ca9f51cb6cf1887c71e634a1721fbf463d19651329 | 9393 | 2026-08-10 06:00:00 CDT |
| wbr1\_block\_archive.jsonl | wbr1 archive | 305aac9353f472880ebcade4857a486ad059304b3d0df490a7e71d75877b8c74 | 803502 | 2026-08-10 06:00:00 CDT |
| wbr1\_listener\_capture.jsonl | wbr1 listener | b7842869cf5ec20ad980c16bb7984f6dc21b0f39e8f9bb866869d7ffc3dc1487 | 1617948 | 2026-08-10 06:00:00 CDT |
| wbr2\_getlogs\_20260810.json | wbr2 logs | dae3efab5fdfe33c363ef612c6c874bbb7ce893400d5eb915c87536c1e0c5c43 | 800332 | 2026-08-10 06:00:00 CDT |
| participant\_accounts.csv | accounts | 5303a2d2bd2d317f3733c936e55e3e14e3a8f849ebd5a0dac8e551ef17acc4ff | 4109 | 2026-08-10 06:00:00 CDT |
| warehouse\_licence\_standing.csv | licences | 286ce87f1c3ffa1fb9b863bcbc144b8599248843386a0723c1a54a4fb5dcbd64 | 1526 | 2026-08-10 06:00:00 CDT |
| elevator\_wms\_receipts.csv | elevator stock | a7176f799cf82b21685ced9f1abc9f331f9df9ac144dc35594281a06e818db9b | 45617 | 2026-08-10 06:00:00 CDT |
| vpb\_pledged\_receipts\_ledger.xlsx | lender ledger | 31ae02b05d3281458dee36100229cc5c245bd4061c3e12f143fda20ac25f7ef6 | 25556 | 2026-08-10 06:00:00 CDT |

**Table: measurement\_calendar** (590 rows)

| measurement\_date | measurement\_utc | measurement\_time\_central | record\_cutoff\_utc | record\_cutoff\_central | records\_status |
|---|---|---|---|---|---|
| 2026-02-02 | 1770073200 | 2026-02-02 17:00:00 CST | 1770314400 | 2026-02-05 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-03 | 1770159600 | 2026-02-03 17:00:00 CST | 1770400800 | 2026-02-06 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-04 | 1770246000 | 2026-02-04 17:00:00 CST | 1770660000 | 2026-02-09 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-05 | 1770332400 | 2026-02-05 17:00:00 CST | 1770746400 | 2026-02-10 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-06 | 1770418800 | 2026-02-06 17:00:00 CST | 1770832800 | 2026-02-11 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-07 | 1770505200 | 2026-02-07 17:00:00 CST | 1770832800 | 2026-02-11 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-08 | 1770591600 | 2026-02-08 17:00:00 CST | 1770832800 | 2026-02-11 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-09 | 1770678000 | 2026-02-09 17:00:00 CST | 1770919200 | 2026-02-12 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-10 | 1770764400 | 2026-02-10 17:00:00 CST | 1771005600 | 2026-02-13 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-11 | 1770850800 | 2026-02-11 17:00:00 CST | 1771351200 | 2026-02-17 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-12 | 1770937200 | 2026-02-12 17:00:00 CST | 1771437600 | 2026-02-18 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-13 | 1771023600 | 2026-02-13 17:00:00 CST | 1771524000 | 2026-02-19 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-14 | 1771110000 | 2026-02-14 17:00:00 CST | 1771524000 | 2026-02-19 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-15 | 1771196400 | 2026-02-15 17:00:00 CST | 1771524000 | 2026-02-19 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |
| 2026-02-16 | 1771282800 | 2026-02-16 17:00:00 CST | 1771524000 | 2026-02-19 12:00:00 CST | COMPLETE TO RECORD CUT-OFF |

… (575 more rows in the original file)

**Table: receipt** (233 rows)

| receipt\_id | licence\_no | warehouse | receipt\_no | grain | deposited\_central | divided\_from |
|---|---|---|---|---|---|---|
| 3118-1001 | 3118 | Little Arkansas Grain Company | 1001 | Milo | 2026-02-05 16:35:05 CST |   |
| 3118-1006 | 3118 | Little Arkansas Grain Company | 1006 | Corn | 2026-03-09 00:00:43 CDT |   |
| 3118-1007 | 3118 | Little Arkansas Grain Company | 1007 | Milo | 2026-03-09 20:00:59 CDT |   |
| 3118-1008 | 3118 | Little Arkansas Grain Company | 1008 | HRW Wheat | 2026-03-17 13:41:42 CDT |   |
| 3118-1009 | 3118 | Little Arkansas Grain Company | 1009 | Corn | 2026-03-23 14:00:34 CDT |   |
| 3118-1011 | 3118 | Little Arkansas Grain Company | 1011 | Corn | 2026-03-29 16:56:21 CDT |   |
| 3118-1012 | 3118 | Little Arkansas Grain Company | 1012 | Milo | 2026-03-30 21:30:51 CDT |   |
| 3118-1013 | 3118 | Little Arkansas Grain Company | 1013 | Corn | 2026-04-08 11:10:22 CDT |   |
| 3118-1015 | 3118 | Little Arkansas Grain Company | 1015 | Milo | 2026-04-18 07:29:57 CDT |   |
| 3118-1019 | 3118 | Little Arkansas Grain Company | 1019 | HRW Wheat | 2026-05-10 21:48:00 CDT |   |
| 3118-1020 | 3118 | Little Arkansas Grain Company | 1020 | Corn | 2026-05-13 01:45:17 CDT |   |
| 3118-1022 | 3118 | Little Arkansas Grain Company | 1022 | HRW Wheat | 2026-05-20 12:37:11 CDT |   |
| 3118-1023 | 3118 | Little Arkansas Grain Company | 1023 | HRW Wheat | 2026-05-22 20:54:31 CDT |   |
| 3118-1027 | 3118 | Little Arkansas Grain Company | 1027 | HRW Wheat | 2026-06-08 02:07:24 CDT |   |
| 3118-1029 | 3118 | Little Arkansas Grain Company | 1029 | HRW Wheat | 2026-06-08 11:05:50 CDT |   |

… (218 more rows in the original file)

**Table: receipt\_token** (436 rows)

| receipt\_id | network | token\_id | role |
|---|---|---|---|
| 3118-1001 | WBR-1 | 10007 | RECEIPT |
| 3118-1001 | WBR-2 | 96317031630607109116660895833015022639123824888485981591531010811111259019448 | RECEIPT |
| 3118-1006 | WBR-1 | 10065 | RECEIPT |
| 3118-1006 | WBR-2 | 112210777349392003099118680000223733090598685366359977617697033987692344519512 | RECEIPT |
| 3118-1007 | WBR-1 | 10072 | RECEIPT |
| 3118-1007 | WBR-2 | 11317614851663159015799639022903783936326413704590859935336913344564568386562 | RECEIPT |
| 3118-1008 | WBR-1 | 10093 | RECEIPT |
| 3118-1008 | WBR-2 | 45150228244861059637664868586031200761294504112929090278702913413097720306531 | RECEIPT |
| 3118-1009 | WBR-1 | 10109 | RECEIPT |
| 3118-1009 | WBR-2 | 105259458834937642363676061055312257212503476106057715985367804982300830222967 | RECEIPT |
| 3118-1011 | WBR-1 | 10124 | RECEIPT |
| 3118-1012 | WBR-1 | 10125 | RECEIPT |
| 3118-1013 | WBR-1 | 10150 | RECEIPT |
| 3118-1013 | WBR-2 | 36432275065531564440057813051498599905324905338911044166539323720099177829600 | RECEIPT |
| 3118-1015 | WBR-1 | 10177 | RECEIPT |

… (421 more rows in the original file)

**Table: ledger\_event** (1,880 rows)

| event\_id | receipt\_id | time\_utc | time\_central | network | block\_number | log\_index | tx\_hash | block\_hash | token\_id | event | from\_party | to\_party | detail | on\_duplicate\_entry | evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WBR-1:25325:0 | 3118-1001 | 1770391875 | 2026-02-06 09:31:15 CST | WBR-1 | 25325 | 0 | 0xeecdae9b64cffc3ff86c15e9b7b3ecb57158fefe91575d4f53215feec72a6c24 | 0x18c4f73edb21ab17c3d897eac950850740971140730b97ffadd4159ae797f947 | 10007 | Transfer |   | Bazaar Land &amp; Cattle Company \[0xa3acdbefafe06f6b8f70a0eb92f9c79eec77ae10\] | Issued | 0 | LISTENER, BLOCK CONFIRMED BY ARCHIVE |
| WBR-1:25325:1 | 3118-1001 | 1770391875 | 2026-02-06 09:31:15 CST | WBR-1 | 25325 | 1 | 0xeecdae9b64cffc3ff86c15e9b7b3ecb57158fefe91575d4f53215feec72a6c24 | 0x18c4f73edb21ab17c3d897eac950850740971140730b97ffadd4159ae797f947 | 10007 | ReceiptIssued |   | Bazaar Land &amp; Cattle Company \[0xa3acdbefafe06f6b8f70a0eb92f9c79eec77ae10\] | Quantity 227039, grade 1 | 0 | LISTENER, BLOCK CONFIRMED BY ARCHIVE |
| WBR-1:53591:0 | 3118-1001 | 1770815865 | 2026-02-11 07:17:45 CST | WBR-1 | 53591 | 0 | 0x415bd2fc48e85e8491ecf7082183f16cf9a89157626826b86fc6cacccc93cc09 | 0x51aaca9fb219d9b153cc113f390483b088ab65e751fccf5ebb00d177fd0225dc | 10007 | Transfer | Bazaar Land &amp; Cattle Company \[0xa3acdbefafe06f6b8f70a0eb92f9c79eec77ae10\] | Verdigris Plains Bank, N.A. \[0xf4ff3c566fc6e3cd56f27986a0bf1684e0b86980\] | Transferred | 0 | LISTENER, BLOCK CONFIRMED BY ARCHIVE |
| WBR-1:917760:12 | 3118-1001 | 1783778400 | 2026-07-11 09:00:00 CDT | WBR-1 | 917760 | 12 | 0x5c7d8db5297a123859905120b3c1466432755a5ff892b1071cd267366ae87cff | 0x1036bcddf34d370cbde29028cef090e3c573946ee240db594630b9fd1f68c22c | 10007 | Transfer | Verdigris Plains Bank, N.A. \[0xf4ff3c566fc6e3cd56f27986a0bf1684e0b86980\] | West Bottoms Grain Registry, Inc. (migration vault) \[0xa1340b38e9df8bde1c73c8e878000e8befa7b3fe\] | Withdrawn from WBR-1 for removal | 0 | LISTENER, BLOCK CONFIRMED BY ARCHIVE |
| WBR-1:917760:13 | 3118-1001 | 1783778400 | 2026-07-11 09:00:00 CDT | WBR-1 | 917760 | 13 | 0x5c7d8db5297a123859905120b3c1466432755a5ff892b1071cd267366ae87cff | 0x1036bcddf34d370cbde29028cef090e3c573946ee240db594630b9fd1f68c22c | 10007 | ReceiptLocked |   |   | Locked for removal to WBR-2 | 0 | LISTENER, BLOCK CONFIRMED BY ARCHIVE |
| WBR-2:20520:12 | 3118-1001 | 1783787400 | 2026-07-11 11:30:00 CDT | WBR-2 | 20520 | 12 | 0x822ee968911f088ed448272df99a6677b470896744166857d40371a33331b2dc | 0x088752839b53a30b760af21ebd538fd1054a4d50d49d72fd387a8a97a6456c80 | 96317031630607109116660895833015022639123824888485981591531010811111259019448 | Transfer |   | Verdigris Plains Bank, N.A. \[0xf4ff3c566fc6e3cd56f27986a0bf1684e0b86980\] | Recorded on WBR-2 after removal | 0 | ETH\_GETLOGS EXTRACT |
| WBR-2:20520:13 | 3118-1001 | 1783787400 | 2026-07-11 11:30:00 CDT | WBR-2 | 20520 | 13 | 0x822ee968911f088ed448272df99a6677b470896744166857d40371a33331b2dc | 0x088752839b53a30b760af21ebd538fd1054a4d50d49d72fd387a8a97a6456c80 | 96317031630607109116660895833015022639123824888485981591531010811111259019448 | ReceiptMigrated |   |   | Recorded on WBR-2: quantity 136223 lb, grade 1 | 0 | ETH\_GETLOGS EXTRACT |
| WBR-2:177136:15 | 3118-1001 | 1784570480 | 2026-07-20 13:01:20 CDT | WBR-2 | 177136 | 15 | 0xc0c712868a7a726f84763ecebc956a845501caeb14a79212387bff99eea1c917 | 0x1b7f151f84e282f9fb3fb43145285c3445ef222474640dca767b83fb38a4f96f | 96317031630607109116660895833015022639123824888485981591531010811111259019448 | Transfer | Verdigris Plains Bank, N.A. \[0xf4ff3c566fc6e3cd56f27986a0bf1684e0b86980\] | Verdigris Plains Bank, N.A. \[0x94c50d179d2af1b27f931eb18c27c22d26fc01c6\] | Transferred | 0 | ETH\_GETLOGS EXTRACT |
| WBR-1:203660:0 | 3118-1006 | 1773066900 | 2026-03-09 09:35:00 CDT | WBR-1 | 203660 | 0 | 0xe77244bb6fc9ba49df1b1b0bddbdbfbfea99c6517d0a794463d50e672bc547fd | 0x7416c64b871cb581333cd090ec7ee2dc5ec0b6db0e2b3f54ef399fca75be5248 | 10065 | Transfer |   | Bazaar Land &amp; Cattle Company \[0xa3acdbefafe06f6b8f70a0eb92f9c79eec77ae10\] | Issued | 0 | LISTENER, BLOCK CONFIRMED BY ARCHIVE |
| WBR-1:203660:1 | 3118-1006 | 1773066900 | 2026-03-09 09:35:00 CDT | WBR-1 | 203660 | 1 | 0xe77244bb6fc9ba49df1b1b0bddbdbfbfea99c6517d0a794463d50e672bc547fd | 0x7416c64b871cb581333cd090ec7ee2dc5ec0b6db0e2b3f54ef399fca75be5248 | 10065 | ReceiptIssued |   | Bazaar Land &amp; Cattle Company \[0xa3acdbefafe06f6b8f70a0eb92f9c79eec77ae10\] | Quantity 721000, grade 2 | 0 | LISTENER, BLOCK CONFIRMED BY ARCHIVE |
| WBR-1:215200:0 | 3118-1006 | 1773240000 | 2026-03-11 09:40:00 CDT | WBR-1 | 215200 | 0 | 0x64907c24d839d28928c893aa1f18c88243d14dd7c33e5eda67552fecc726bd23 | 0xa066531c2abe3698a60af3b1bcb67fa6636a43689553f5183701a760d9b1a83f | 10065 | Transfer | Bazaar Land &amp; Cattle Company \[0xa3acdbefafe06f6b8f70a0eb92f9c79eec77ae10\] | Verdigris Plains Bank, N.A. \[0xf4ff3c566fc6e3cd56f27986a0bf1684e0b86980\] | Transferred | 0 | LISTENER, BLOCK CONFIRMED BY ARCHIVE |
| WBR-1:274252:0 | 3118-1006 | 1774125780 | 2026-03-21 15:43:00 CDT | WBR-1 | 274252 | 0 | 0x60e977f0456b81b399b65ac1bf9cd0959a9498ee90d5785d8dbda37416cfb002 | 0xd4c63153f6ac359d4637c643b27883e192282a5c0dbf0798fc1ed2896b3145bc | 10065 | ReceiptAmended |   |   | Grade 2 to 3, effective 2026-03-21 13:42:56 CDT | 0 | LISTENER, BLOCK CONFIRMED BY ARCHIVE |
| WBR-1:917844:28 | 3118-1006 | 1783779660 | 2026-07-11 09:21:00 CDT | WBR-1 | 917844 | 28 | 0x3f7f941cd18b2617e04c7cd522a1f7a99f3a867c0f52466b74c0f591b2eda39b | 0x84922d0cf51c23f6f9107c20a7295d5938e5c03e8812eba51ca84d1c302d0317 | 10065 | Transfer | Verdigris Plains Bank, N.A. \[0xf4ff3c566fc6e3cd56f27986a0bf1684e0b86980\] | West Bottoms Grain Registry, Inc. (migration vault) \[0xa1340b38e9df8bde1c73c8e878000e8befa7b3fe\] | Withdrawn from WBR-1 for removal | 0 | LISTENER, BLOCK CONFIRMED BY ARCHIVE |
| WBR-1:917844:29 | 3118-1006 | 1783779660 | 2026-07-11 09:21:00 CDT | WBR-1 | 917844 | 29 | 0x3f7f941cd18b2617e04c7cd522a1f7a99f3a867c0f52466b74c0f591b2eda39b | 0x84922d0cf51c23f6f9107c20a7295d5938e5c03e8812eba51ca84d1c302d0317 | 10065 | ReceiptLocked |   |   | Locked for removal to WBR-2 | 0 | LISTENER, BLOCK CONFIRMED BY ARCHIVE |
| WBR-2:20772:28 | 3118-1006 | 1783788660 | 2026-07-11 11:51:00 CDT | WBR-2 | 20772 | 28 | 0x19c0dd3d8093c37a63a773109493e5e042170c3c24639ce69d303cdab6f872f4 | 0x3126a66fa0ddf9db5168b0d0055369eb6dd4ba70f494c1423dd555c2e6870b67 | 112210777349392003099118680000223733090598685366359977617697033987692344519512 | Transfer |   | Verdigris Plains Bank, N.A. \[0xf4ff3c566fc6e3cd56f27986a0bf1684e0b86980\] | Recorded on WBR-2 after removal | 0 | ETH\_GETLOGS EXTRACT |

… (1,865 more rows in the original file)

**Table: holding** (726 rows)

| holding\_id | receipt\_id | holder | lender\_capacity | credited\_borrower | from\_utc | to\_utc | from\_central | to\_central | from\_event\_id | to\_event\_id | pledge\_event\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3118-1001 | Bazaar Land &amp; Cattle Company \[0xa3acdbefafe06f6b8f70a0eb92f9c79eec77ae10\] |   |   | 1770391875 | 1770815865 | 2026-02-06 09:31:15 CST | 2026-02-11 07:17:45 CST | WBR-1:25325:0 | WBR-1:53591:0 |   |
| 2 | 3118-1001 | Verdigris Plains Bank, N.A. \[0xf4ff3c566fc6e3cd56f27986a0bf1684e0b86980\] | SECURED PARTY | Bazaar Land &amp; Cattle Company | 1770815865 | 1784570480 | 2026-02-11 07:17:45 CST | 2026-07-20 13:01:20 CDT | WBR-1:53591:0 | WBR-2:177136:15 | WBR-1:53591:0 |
| 3 | 3118-1001 | Verdigris Plains Bank, N.A. \[0x94c50d179d2af1b27f931eb18c27c22d26fc01c6\] | SECURED PARTY | Bazaar Land &amp; Cattle Company | 1784570480 |   | 2026-07-20 13:01:20 CDT |   | WBR-2:177136:15 |   | WBR-1:53591:0 |
| 4 | 3118-1006 | Bazaar Land &amp; Cattle Company \[0xa3acdbefafe06f6b8f70a0eb92f9c79eec77ae10\] |   |   | 1773066900 | 1773240000 | 2026-03-09 09:35:00 CDT | 2026-03-11 09:40:00 CDT | WBR-1:203660:0 | WBR-1:215200:0 |   |
| 5 | 3118-1006 | Verdigris Plains Bank, N.A. \[0xf4ff3c566fc6e3cd56f27986a0bf1684e0b86980\] | SECURED PARTY | Bazaar Land &amp; Cattle Company | 1773240000 | 1784570480 | 2026-03-11 09:40:00 CDT | 2026-07-20 13:01:20 CDT | WBR-1:215200:0 | WBR-2:177136:16 | WBR-1:215200:0 |
| 6 | 3118-1006 | Verdigris Plains Bank, N.A. \[0x94c50d179d2af1b27f931eb18c27c22d26fc01c6\] | SECURED PARTY | Bazaar Land &amp; Cattle Company | 1784570480 |   | 2026-07-20 13:01:20 CDT |   | WBR-2:177136:16 |   | WBR-1:215200:0 |
| 7 | 3118-1007 | Bazaar Land &amp; Cattle Company \[0xa3acdbefafe06f6b8f70a0eb92f9c79eec77ae10\] |   |   | 1773156360 | 1773334080 | 2026-03-10 10:26:00 CDT | 2026-03-12 11:48:00 CDT | WBR-1:209624:0 | WBR-1:221472:0 |   |
| 8 | 3118-1007 | Verdigris Plains Bank, N.A. \[0xf4ff3c566fc6e3cd56f27986a0bf1684e0b86980\] | SECURED PARTY | Bazaar Land &amp; Cattle Company | 1773334080 | 1782322395 | 2026-03-12 11:48:00 CDT | 2026-06-24 12:33:15 CDT | WBR-1:221472:0 | WBR-1:820693:0 | WBR-1:221472:0 |
| 9 | 3118-1007 | Bazaar Land &amp; Cattle Company \[0xa3acdbefafe06f6b8f70a0eb92f9c79eec77ae10\] |   |   | 1782322395 |   | 2026-06-24 12:33:15 CDT |   | WBR-1:820693:0 |   |   |
| 10 | 3118-1008 | Participant A (name withheld, cl. 6.2) |   |   | 1773850200 | 1775661600 | 2026-03-18 11:10:00 CDT | 2026-04-08 10:20:00 CDT | WBR-1:255880:0 | WBR-1:376640:0 |   |
| 11 | 3118-1008 | Verdigris Plains Bank, N.A. (Trust Services) \[0x1687054f791f11cd5a5b445f0021b8e36b8c087a\] | CUSTODIAN FOR OTHERS |   | 1775661600 |   | 2026-04-08 10:20:00 CDT |   | WBR-1:376640:0 |   |   |
| 12 | 3118-1009 | Saline County Producers Cooperative \[0x6c56a75e3a26a77e3e1ccf8fddd31e33020d0fda\] |   |   | 1774296450 | 1774646805 | 2026-03-23 15:07:30 CDT | 2026-03-27 16:26:45 CDT | WBR-1:285630:0 | WBR-1:308987:0 |   |
| 13 | 3118-1009 | Verdigris Plains Bank, N.A. \[0xf4ff3c566fc6e3cd56f27986a0bf1684e0b86980\] | SECURED PARTY | Saline County Producers Cooperative | 1774646805 | 1784570400 | 2026-03-27 16:26:45 CDT | 2026-07-20 13:00:00 CDT | WBR-1:308987:0 | WBR-2:177120:4 | WBR-1:308987:0 |
| 14 | 3118-1009 | Verdigris Plains Bank, N.A. \[0x94c50d179d2af1b27f931eb18c27c22d26fc01c6\] | SECURED PARTY | Saline County Producers Cooperative | 1784570400 |   | 2026-07-20 13:00:00 CDT |   | WBR-2:177120:4 |   | WBR-1:308987:0 |
| 15 | 3118-1011 | Bazaar Land &amp; Cattle Company \[0xa3acdbefafe06f6b8f70a0eb92f9c79eec77ae10\] |   |   | 1774891815 | 1775067285 | 2026-03-30 12:30:15 CDT | 2026-04-01 13:14:45 CDT | WBR-1:325321:0 | WBR-1:337019:1 |   |

… (711 more rows in the original file)

**Table: quantity\_state** (243 rows)

| quantity\_id | receipt\_id | bushels\_x100 | effective\_utc | recorded\_utc | effective\_central | recorded\_central | ledger\_value | ledger\_unit | event\_id | note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3118-1001 | 227039 | 1770391875 | 1770391875 | 2026-02-06 09:31:15 CST | 2026-02-06 09:31:15 CST | 227039 | hundredths of a bushel | WBR-1:25325:1 | As issued |
| 2 | 3118-1006 | 721000 | 1773066900 | 1773066900 | 2026-03-09 09:35:00 CDT | 2026-03-09 09:35:00 CDT | 721000 | hundredths of a bushel | WBR-1:203660:1 | As issued |
| 3 | 3118-1007 | 912000 | 1773156360 | 1773156360 | 2026-03-10 10:26:00 CDT | 2026-03-10 10:26:00 CDT | 912000 | hundredths of a bushel | WBR-1:209624:1 | As issued |
| 4 | 3118-1008 | 620000 | 1773850200 | 1773850200 | 2026-03-18 11:10:00 CDT | 2026-03-18 11:10:00 CDT | 620000 | hundredths of a bushel | WBR-1:255880:1 | As issued |
| 5 | 3118-1009 | 471700 | 1774296450 | 1774296450 | 2026-03-23 15:07:30 CDT | 2026-03-23 15:07:30 CDT | 471700 | hundredths of a bushel | WBR-1:285630:1 | As issued |
| 6 | 3118-1011 | 1544350 | 1774891815 | 1774891815 | 2026-03-30 12:30:15 CDT | 2026-03-30 12:30:15 CDT | 1544350 | hundredths of a bushel | WBR-1:325321:1 | As issued |
| 7 | 3118-1012 | 694000 | 1774965990 | 1774965990 | 2026-03-31 09:06:30 CDT | 2026-03-31 09:06:30 CDT | 694000 | hundredths of a bushel | WBR-1:330266:1 | As issued |
| 8 | 3118-1013 | 577700 | 1775753910 | 1775753910 | 2026-04-09 11:58:30 CDT | 2026-04-09 11:58:30 CDT | 577700 | hundredths of a bushel | WBR-1:382794:1 | As issued |
| 9 | 3118-1015 | 370039 | 1776538650 | 1776538650 | 2026-04-18 13:57:30 CDT | 2026-04-18 13:57:30 CDT | 370039 | hundredths of a bushel | WBR-1:435110:1 | As issued |
| 10 | 3118-1019 | 1075000 | 1778534475 | 1778534475 | 2026-05-11 16:21:15 CDT | 2026-05-11 16:21:15 CDT | 1075000 | hundredths of a bushel | WBR-1:568165:1 | As issued |
| 11 | 3118-1020 | 679350 | 1778706480 | 1778706480 | 2026-05-13 16:08:00 CDT | 2026-05-13 16:08:00 CDT | 679350 | hundredths of a bushel | WBR-1:579632:1 | As issued |
| 12 | 3118-1022 | 731000 | 1779373620 | 1779373620 | 2026-05-21 09:27:00 CDT | 2026-05-21 09:27:00 CDT | 731000 | hundredths of a bushel | WBR-1:624108:1 | As issued |
| 13 | 3118-1023 | 472700 | 1779560835 | 1779560835 | 2026-05-23 13:27:15 CDT | 2026-05-23 13:27:15 CDT | 283620 | pounds | WBR-1:636589:1 | As issued |
| 14 | 3118-1027 | 321000 | 1780936935 | 1780936935 | 2026-06-08 11:42:15 CDT | 2026-06-08 11:42:15 CDT | 192600 | pounds | WBR-1:728329:1 | As issued |
| 15 | 3118-1029 | 1515000 | 1781015760 | 1781015760 | 2026-06-09 09:36:00 CDT | 2026-06-09 09:36:00 CDT | 909000 | pounds | WBR-1:733584:1 | As issued |

… (228 more rows in the original file)

**Table: grade\_state** (245 rows)

| grade\_id | receipt\_id | grade | effective\_utc | recorded\_utc | event\_id |
|---|---|---|---|---|---|
| 1 | 3118-1001 | 1 | 1770391875 | 1770391875 | WBR-1:25325:1 |
| 2 | 3118-1006 | 2 | 1773066900 | 1773066900 | WBR-1:203660:1 |
| 3 | 3118-1006 | 3 | 1774118576 | 1774125780 | WBR-1:274252:0 |
| 4 | 3118-1007 | 1 | 1773156360 | 1773156360 | WBR-1:209624:1 |
| 5 | 3118-1008 | 1 | 1773850200 | 1773850200 | WBR-1:255880:1 |
| 6 | 3118-1009 | 1 | 1774296450 | 1774296450 | WBR-1:285630:1 |
| 7 | 3118-1009 | 2 | 1774955590 | 1774962795 | WBR-1:330053:0 |
| 8 | 3118-1011 | 1 | 1774891815 | 1774891815 | WBR-1:325321:1 |
| 9 | 3118-1012 | 3 | 1774965990 | 1774965990 | WBR-1:330266:1 |
| 10 | 3118-1013 | 2 | 1775753910 | 1775753910 | WBR-1:382794:1 |
| 11 | 3118-1015 | 2 | 1776538650 | 1776538650 | WBR-1:435110:1 |
| 12 | 3118-1019 | 2 | 1778534475 | 1778534475 | WBR-1:568165:1 |
| 13 | 3118-1020 | 2 | 1778706480 | 1778706480 | WBR-1:579632:1 |
| 14 | 3118-1022 | 3 | 1779373620 | 1779373620 | WBR-1:624108:1 |
| 15 | 3118-1023 | 3 | 1779560835 | 1779560835 | WBR-1:636589:1 |

… (230 more rows in the original file)

**Table: hold\_state** (7 rows)

| hold\_id | receipt\_id | reason | placed\_by | placed\_utc | released\_utc | placed\_central | released\_central | placed\_event\_id | released\_event\_id | shown\_on\_wbr2 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3205-1018 | LIEN SEARCH | Marais Grain &amp; Storage (lic. 3205) \[0x91c894351dbe82bcf31e65b3d69633c5234011ec\] | 1781198460 | 1783606380 | 2026-06-11 12:21:00 CDT | 2026-07-09 09:13:00 CDT | WBR-1:745764:0 | WBR-1:906292:0 |   |
| 2 | 3219-1004 | LIEN SEARCH | Chapman Creek Elevator Association (lic. 3219) \[0x571e4022a49d04ad9a97924388eaa1ba01f6c783\] | 1781620620 | 1782920940 | 2026-06-16 09:37:00 CDT | 2026-07-01 10:49:00 CDT | WBR-1:773908:0 | WBR-1:860596:0 |   |
| 3 | 3219-1016 | STATE EXAMINATION | State grain warehouse examiner \[0x7f45f6ee60e586e490d768e8809c0d4e7ad1937c\] | 1783534260 |   | 2026-07-08 13:11:00 CDT |   | WBR-1:901484:0 |   | NO - placed on WBR-1; continues under cl. 5.1 |
| 4 | 3219-1030 | WEIGHT DISPUTE | Chapman Creek Elevator Association (lic. 3219) \[0x571e4022a49d04ad9a97924388eaa1ba01f6c783\] | 1783011300 | 1784647200 | 2026-07-02 11:55:00 CDT | 2026-07-21 10:20:00 CDT | WBR-1:866620:0 | WBR-2:192480:0 |   |
| 5 | 3386-1014 | GRADE APPEAL | Pawnee Flats Grain LLC (lic. 3386) \[0xf03ddef9f5e0561633b72c32c681ca7799ea6bc3\] | 1779985200 | 1782410760 | 2026-05-28 11:20:00 CDT | 2026-06-25 13:06:00 CDT | WBR-1:664880:0 | WBR-1:826584:0 |   |
| 6 | 3412-1035 | GRADE APPEAL | Wakarusa Bins LLC (lic. 3412) \[0xc23d696bfc45292af242571867481d6caf54b500\] | 1783438920 |   | 2026-07-07 10:42:00 CDT |   | WBR-1:895128:0 |   | NO - placed on WBR-1; continues under cl. 5.1 |
| 7 | 3447-1005 | WEIGHT DISPUTE | Grand River Elevator &amp; Supply (lic. 3447) \[0xadf3891ea3f7683b31a29931a65d18d8671658ee\] | 1782860400 | 1783355460 | 2026-06-30 18:00:00 CDT | 2026-07-06 11:31:00 CDT | WBR-1:856560:0 | WBR-1:889564:0 |   |

**Table: licence\_entry** (16 rows)

| entry\_no | licence\_no | warehouse | location | standing | effective\_date | posted\_utc | posted\_central | notice\_ref |
|---|---|---|---|---|---|---|---|---|
| 1 | 3118 | Little Arkansas Grain Company | Halstead, KS | LICENSED | 2026-01-20 | 1768921200 | 2026-01-20 09:00:00 CST |   |
| 2 | 3142 | Solomon Fork Elevator LLC | Beloit, KS | LICENSED | 2026-01-20 | 1768921200 | 2026-01-20 09:00:00 CST |   |
| 3 | 3177 | Prairie Junction Terminal | Salina, KS | LICENSED | 2026-01-20 | 1768921200 | 2026-01-20 09:00:00 CST |   |
| 4 | 3205 | Marais Grain &amp; Storage | Butler, MO | LICENSED | 2026-01-20 | 1768921200 | 2026-01-20 09:00:00 CST |   |
| 5 | 3219 | Chapman Creek Elevator Association | Chapman, KS | LICENSED | 2026-01-20 | 1768921200 | 2026-01-20 09:00:00 CST |   |
| 6 | 3264 | Armourdale Terminal Elevator | Kansas City, KS | LICENSED | 2026-01-20 | 1768921200 | 2026-01-20 09:00:00 CST |   |
| 7 | 3301 | Walnut Bend Storage Inc. | Great Bend, KS | LICENSED | 2026-01-20 | 1768921200 | 2026-01-20 09:00:00 CST |   |
| 8 | 3328 | Nodaway Bluffs Grain | Maryville, MO | LICENSED | 2026-01-27 | 1769526000 | 2026-01-27 09:00:00 CST |   |
| 9 | 3350 | Cow Creek Elevator Company | Lyons, KS | LICENSED | 2026-01-27 | 1769526000 | 2026-01-27 09:00:00 CST |   |
| 10 | 3386 | Pawnee Flats Grain LLC | Larned, KS | LICENSED | 2026-01-27 | 1769526000 | 2026-01-27 09:00:00 CST |   |
| 11 | 3412 | Wakarusa Bins LLC | Lawrence, KS | LICENSED | 2026-01-27 | 1769526000 | 2026-01-27 09:00:00 CST |   |
| 12 | 3447 | Grand River Elevator &amp; Supply | Chillicothe, MO | LICENSED | 2026-01-27 | 1769526000 | 2026-01-27 09:00:00 CST |   |
| 13 | 3205 | Marais Grain &amp; Storage | Butler, MO | SUSPENDED | 2026-06-09 | 1781032200 | 2026-06-09 14:10:00 CDT | MO-2026-0117 |
| 14 | 3205 | Marais Grain &amp; Storage | Butler, MO | REINSTATED | 2026-06-26 | 1782491700 | 2026-06-26 11:35:00 CDT | MO-2026-0131 |
| 15 | 3350 | Cow Creek Elevator Company | Lyons, KS | SUSPENDED | 2026-07-30 | 1785853200 | 2026-08-04 09:20:00 CDT | KS-2026-0288 |

… (1 more rows in the original file)

**Table: posted\_price** (8 rows)

| measurement\_date | grain | price\_x10000 |
|---|---|---|
| 2026-06-30 | Corn | 40800 |
| 2026-06-30 | HRW Wheat | 53100 |
| 2026-06-30 | Milo | 37900 |
| 2026-06-30 | Soybeans | 101200 |
| 2026-07-31 | Corn | 39400 |
| 2026-07-31 | HRW Wheat | 51800 |
| 2026-07-31 | Milo | 37100 |
| 2026-07-31 | Soybeans | 98700 |

**Table: loan** (20 rows)

| measurement\_date | loan\_no | borrower | principal\_x10000 |
|---|---|---|---|
| 2026-06-30 | AG-20417 | Saline County Producers Cooperative | 5701000000 |
| 2026-06-30 | AG-20422 | Haskett Brothers Farms LP | 4189000000 |
| 2026-06-30 | AG-20431 | Twin Forks Grain Merchandising LLC | 4915000000 |
| 2026-06-30 | AG-20438 | Osage Cuestas Feeders, Inc. | 4751000000 |
| 2026-06-30 | AG-20440 | Rolling Prairie Ag Partners | 8322000000 |
| 2026-06-30 | AG-20456 | Delaware Creek Farms LLC | 2836000000 |
| 2026-06-30 | AG-20463 | Republican Valley Grain Cooperative | 4930000000 |
| 2026-06-30 | AG-20471 | Bazaar Land &amp; Cattle Company | 3068000000 |
| 2026-06-30 | AG-20479 | Midland Divide Milling &amp; Feed | 5954000000 |
| 2026-06-30 | AG-20485 | Lone Elm Growers Association | 10588000000 |
| 2026-07-31 | AG-20417 | Saline County Producers Cooperative | 5527000000 |
| 2026-07-31 | AG-20422 | Haskett Brothers Farms LP | 5016000000 |
| 2026-07-31 | AG-20431 | Twin Forks Grain Merchandising LLC | 3649000000 |
| 2026-07-31 | AG-20438 | Osage Cuestas Feeders, Inc. | 6054000000 |
| 2026-07-31 | AG-20440 | Rolling Prairie Ag Partners | 9162000000 |

… (5 more rows in the original file)

**Table: elevator\_stock** (233 rows)

| receipt\_id | extract\_central | depositor | deposit\_date | gross\_lb | dockage\_pct | net\_lb | net\_bushels\_x100 | grade | stock\_status | status\_date | loadout\_ticket | record\_updated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3118-1001 | 2026-08-10 06:00:00 CDT | Bazaar Land &amp; Cattle Company | 02/05/2026 | 127142 | 0 | 127142 | 227039 | 1 | OPEN |   |   | 02/06/2026 10:31 |
| 3118-1006 | 2026-08-10 06:00:00 CDT | Bazaar Land &amp; Cattle Company | 03/09/2026 | 403760 | 0 | 403760 | 721000 | 3 | OPEN |   |   | 03/09/2026 09:35 |
| 3118-1007 | 2026-08-10 06:00:00 CDT | Bazaar Land &amp; Cattle Company | 03/09/2026 | 512771 | 0.4 | 510720 | 912000 | 1 | OPEN |   |   | 03/10/2026 10:26 |
| 3118-1008 | 2026-08-10 06:00:00 CDT | Participant A (name withheld, cl. 6.2) | 03/17/2026 | 372745 | 0.2 | 372000 | 620000 | 1 | OPEN |   |   | 03/18/2026 11:10 |
| 3118-1009 | 2026-08-10 06:00:00 CDT | Saline County Producers Cooperative | 03/23/2026 | 264416 | 0.1 | 264152 | 471700 | 2 | OPEN |   |   | 03/23/2026 15:07 |
| 3118-1011 | 2026-08-10 06:00:00 CDT | Bazaar Land &amp; Cattle Company | 03/29/2026 | 864836 | 0 | 864836 | 1544350 | 1 | SHIPPED | 04/28/2026 | LO-3118-4865 | 04/28/2026 19:19 |
| 3118-1012 | 2026-08-10 06:00:00 CDT | Bazaar Land &amp; Cattle Company | 03/30/2026 | 388640 | 0 | 388640 | 694000 | 3 | SHIPPED | 06/02/2026 | LO-3118-5852 | 06/02/2026 10:59 |
| 3118-1013 | 2026-08-10 06:00:00 CDT | Saline County Producers Cooperative | 04/08/2026 | 324485 | 0.3 | 323512 | 577700 | 2 | OPEN |   |   | 04/09/2026 11:58 |
| 3118-1015 | 2026-08-10 06:00:00 CDT | Participant A (name withheld, cl. 6.2) | 04/18/2026 | 208893 | 0.8 | 207222 | 370039 | 2 | OPEN |   |   | 04/18/2026 13:57 |
| 3118-1019 | 2026-08-10 06:00:00 CDT | Participant A (name withheld, cl. 6.2) | 05/10/2026 | 646941 | 0.3 | 645000 | 1075000 | 2 | OPEN |   |   | 05/11/2026 16:21 |
| 3118-1020 | 2026-08-10 06:00:00 CDT | Saline County Producers Cooperative | 05/13/2026 | 381581 | 0.3 | 380436 | 679350 | 2 | OPEN |   |   | 05/13/2026 16:08 |
| 3118-1022 | 2026-08-10 06:00:00 CDT | Saline County Producers Cooperative | 05/20/2026 | 442137 | 0.8 | 438600 | 731000 | 3 | OPEN |   |   | 05/21/2026 09:27 |
| 3118-1023 | 2026-08-10 06:00:00 CDT | Bazaar Land &amp; Cattle Company | 05/22/2026 | 283620 | 0 | 283620 | 472700 | 3 | OPEN |   |   | 05/23/2026 13:27 |
| 3118-1027 | 2026-08-10 06:00:00 CDT | Saline County Producers Cooperative | 06/08/2026 | 192793 | 0.1 | 192600 | 321000 | 1 | OPEN |   |   | 06/08/2026 11:42 |
| 3118-1029 | 2026-08-10 06:00:00 CDT | Bazaar Land &amp; Cattle Company | 06/08/2026 | 601200 | 0 | 601200 | 1002000 | 1 | OPEN |   |   | 07/06/2026 09:00 |

… (218 more rows in the original file)

**Table: wbr2\_quantity\_check** (58 rows)

| receipt\_id | grain | correct\_bushels\_x100 | wbr2\_recorded\_lb | wbr2\_bushels\_x100 | overstated\_x100 | event\_id |
|---|---|---|---|---|---|---|
| 3118-1001 | Milo | 227039 | 136223 | 243255 | 16216 | WBR-2:20520:13 |
| 3118-1006 | Corn | 721000 | 432600 | 772500 | 51500 | WBR-2:20772:29 |
| 3118-1007 | Milo | 912000 | 547200 | 977143 | 65143 | WBR-2:20856:13 |
| 3118-1009 | Corn | 471700 | 283020 | 505393 | 33693 | WBR-2:21024:21 |
| 3118-1013 | Corn | 577700 | 346620 | 618964 | 41264 | WBR-2:21276:5 |
| 3118-1015 | Milo | 370039 | 222023 | 396470 | 26431 | WBR-2:21360:29 |
| 3118-1020 | Corn | 679350 | 407610 | 727875 | 48525 | WBR-2:21696:23 |
| 3142-1001 | Corn | 711039 | 426623 | 761827 | 50788 | WBR-2:20604:23 |
| 3142-1002 | Corn | 406039 | 243623 | 435041 | 29002 | WBR-2:20688:27 |
| 3142-1005 | Corn | 1884000 | 1130400 | 2018571 | 134571 | WBR-2:20772:19 |
| 3142-1011 | Corn | 392000 | 235200 | 420000 | 28000 | WBR-2:21024:15 |
| 3142-1014 | Milo | 712350 | 427410 | 763232 | 50882 | WBR-2:21192:19 |
| 3142-1015 | Milo | 794000 | 476400 | 850714 | 56714 | WBR-2:21192:25 |
| 3142-1019 | Corn | 590000 | 354000 | 632143 | 42143 | WBR-2:21444:17 |
| 3142-1035 | Corn | 1130400 | 678240 | 1211143 | 80743 | WBR-2:209736:1 |

… (43 more rows in the original file)

**Table: attempted\_transfer** (4 rows)

| receipt\_id | reported\_central | from\_party | tx\_hash | outcome |
|---|---|---|---|---|
| 3301-1019 | 2026-06-10 14:02:01 CDT | Twin Forks Grain Merchandising LLC | 0x1ea93c8ec55bd6b1c3cc119032ccb7619b15ba49f350b14112f08d0b8f1a761c | Not completed. The block that carried it was replaced and the transaction was not put through again. |
| 3177-1030 | 2026-06-17 11:21:01 CDT | Twin Forks Grain Merchandising LLC | 0x0ec46321b09baa6d18df1d28700ad48f0635a6093ab19f702b12f88993d288b9 | Not completed. The block that carried it was replaced and the transaction was not put through again. |
| 3301-1030 | 2026-06-19 13:26:02 CDT | Twin Forks Grain Merchandising LLC | 0x807914506c3e34789905fbfa446d5601d326ecde8ac8d3180c1e1bc137c4ea50 | Not completed. The block that carried it was replaced; the transaction was put through again in WBR-1 block 792105 and failed. |
| 3412-1016 | 2026-06-22 09:57:01 CDT | Rolling Prairie Ag Partners | 0xce8677e9cd29f38887b33facc59df516d213b847bff5ae4504b25bcae2072d7d | Not completed. The block that carried it was replaced; the transaction was put through again in WBR-1 block 808549 and failed. |

**Table: lender\_ledger** (361 rows)

| measurement\_date | row\_no | loan\_no | borrower | receipt\_id | token\_as\_listed | grain | bushels\_x100 | pledged\_on |
|---|---|---|---|---|---|---|---|---|
| 2026-06-30 | 6 | AG-20417 | Saline County Producers Cooperative | 3177-1004 | 10030 | HRW Wheat | 1158040 | 2026-02-23 |
| 2026-06-30 | 7 | AG-20417 | Saline County Producers Cooperative | 3350-1002 | 10086 | Soybeans | 618000 | 2026-03-18 |
| 2026-06-30 | 8 | AG-20417 | Saline County Producers Cooperative | 3118-1009 | 10109 | Corn | 471700 | 2026-03-27 |
| 2026-06-30 | 9 | AG-20417 | Saline County Producers Cooperative | 3118-1013 | 10150 | Corn | 577700 | 2026-04-13 |
| 2026-06-30 | 10 | AG-20417 | Saline County Producers Cooperative | 3118-1020 | 10241 | Corn | 679350 | 2026-05-15 |
| 2026-06-30 | 11 | AG-20417 | Saline County Producers Cooperative | 3118-1019 | 10237 | HRW Wheat | 1075000 | 2026-05-18 |
| 2026-06-30 | 12 | AG-20417 | Saline County Producers Cooperative | 3118-1022 | 10255 | HRW Wheat | 1218333 | 2026-05-26 |
| 2026-06-30 | 13 | AG-20417 | Saline County Producers Cooperative | 3350-1012 | 10288 | HRW Wheat | 1336000 | 2026-06-03 |
| 2026-06-30 | 14 | AG-20417 | Saline County Producers Cooperative | 3350-1014 | 10310 | HRW Wheat | 1442000 | 2026-06-12 |
| 2026-06-30 | 15 | AG-20417 | Saline County Producers Cooperative | 3118-1031 | 10311 | HRW Wheat | 1162000 | 2026-06-15 |
| 2026-06-30 | 16 | AG-20417 | Saline County Producers Cooperative | 3118-1027 | 10302 | HRW Wheat | 321000 | 2026-06-15 |
| 2026-06-30 | 17 | AG-20417 | Saline County Producers Cooperative | 3177-1026 | 10314 | HRW Wheat | 1291500 | 2026-06-16 |
| 2026-06-30 | 18 | AG-20417 | Saline County Producers Cooperative | 3177-1028 | 10321 | HRW Wheat | 921500 | 2026-06-17 |
| 2026-06-30 | 19 | AG-20417 | Saline County Producers Cooperative | 3350-1017 | 10362 | HRW Wheat | 1207000 | 2026-06-26 |
| 2026-06-30 | 20 | AG-20417 | Saline County Producers Cooperative | 3177-1037 | 10372 | Soybeans | 478040 | 2026-06-30 |

… (346 more rows in the original file)

**Table: reconciliation** (94 rows)

| measurement\_date | receipt\_id | ledger\_borrower | statement\_borrower | grain | ledger\_bushels | eligible\_bushels | difference\_bushels | cause\_1 | effect\_1\_bushels | cause\_2 | effect\_2\_bushels | explanation | action | by\_whom | event\_ids |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-30 | 3118-1022 | Saline County Producers Cooperative | Saline County Producers Cooperative | HRW Wheat | 12183.3 | 7310 | -4873.33 | Hundredths of a bushel read as pounds | -4873.33 |   |   | The Ledger recorded 731000 on May 21, 2026 at 9:27 a.m., in hundredths of a bushel (7,310.00 bu). Read as pounds it gives 12,183.33 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m. | Correct the ledger to 7,310.00 bu. | Bank (Collateral) | WBR-1:624108:1 |
| 2026-06-30 | 3118-1031 | Saline County Producers Cooperative | Saline County Producers Cooperative | HRW Wheat | 11620 | 11145 | -475 | Quantity amendment not taken up | -475 |   |   | Amended to 11,145.00 bu, effective June 25, 2026 at 3:00 p.m., recorded July 2, 2026 at 10:00 a.m., which is before the Record Cut-off. | Correct the ledger to 11,145.00 bu. | Bank (Collateral) | WBR-1:866160:0 |
| 2026-06-30 | 3177-1019 | Lone Elm Growers Association | Lone Elm Growers Association | HRW Wheat | 19733.3 | 11840 | -7893.33 | Hundredths of a bushel read as pounds | -7893.33 |   |   | The Ledger recorded 1184000 on May 18, 2026 at 9:22 a.m., in hundredths of a bushel (11,840.00 bu). Read as pounds it gives 19,733.33 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m. | Correct the ledger to 11,840.00 bu. | Bank (Collateral) | WBR-1:606808:1 |
| 2026-06-30 | 3177-1020 | Lone Elm Growers Association | Lone Elm Growers Association | HRW Wheat | 23675 | 14205 | -9470 | Hundredths of a bushel read as pounds | -9470 |   |   | The Ledger recorded 1420500 on May 20, 2026 at 10:33 a.m., in hundredths of a bushel (14,205.00 bu). Read as pounds it gives 23,675.00 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m. | Correct the ledger to 14,205.00 bu. | Bank (Collateral) | WBR-1:618612:1 |
| 2026-06-30 | 3177-1021 | Lone Elm Growers Association | Lone Elm Growers Association | HRW Wheat | 17433.3 | 10460 | -6973.33 | Hundredths of a bushel read as pounds | -6973.33 |   |   | The Ledger recorded 1046000 on May 21, 2026 at 2:12 p.m., in hundredths of a bushel (10,460.00 bu). Read as pounds it gives 17,433.33 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m., just after this receipt was written in the same block. | Correct the ledger to 10,460.00 bu. | Bank (Collateral) | WBR-1:625248:1 |
| 2026-06-30 | 3177-1028 | Saline County Producers Cooperative | Saline County Producers Cooperative | HRW Wheat | 9215 | 9870 | 655 | Amendment taken up before it was effective | 655 |   |   | The amendment to 9,215.00 bu was recorded on June 29, 2026 at 3:40 p.m. but is effective July 1, 2026 at 12:00 a.m. 9,870.00 bu stood at the Measurement Time. | None for this statement; the ledger figure is right from the effective date. | No action | WBR-1:850240:0 |

… (the rest is in the original file)

## VPB\_Memorandum\_Collateral\_Position.docx

[Open the file](output/VPB_Memorandum_Collateral_Position.docx) · Word document, 43 KB

**To** Elizabeth Woods, Senior Vice President, Agricultural Collateral, Verdigris Plains Bank, N.A.

**Copy** Jacqueline Hill, Collateral Analyst

**From** Tunde Ferguson, Blockchain Engineering, West Bottoms Grain Registry, Inc.

**Date** August 21, 2026

**Subject** Collateral position at June 30 and July 31, 2026, Agreement RS-2026-009

#### 1. Who was short, and by how much

Four borrowers were below Required Coverage at July 31, and three others at June 30. "Short by" is the further Collateral Value needed to reach 125% of principal.

| **Date** | **Borrower**                        | **Coverage** | **Short by** | **Main reason the ledger did not show it**                                                       |
|----------|-------------------------------------|--------------|--------------|--------------------------------------------------------------------------------------------------|
| July 31  | Saline County Producers Cooperative | 106.90%      | \$100,035.50 | Cow Creek Elevator's licence was suspended from July 30. Four receipts, 46,030 bu, do not count. |
| July 31  | Midland Divide Milling & Feed       | 113.81%      | \$79,949.70  | The ledger counts two receipts twice and five corn receipts too high.                            |
| July 31  | Delaware Creek Farms LLC            | 110.55%      | \$60,023.08  | Holds on 3219-1016 and 3412-1035, 33,440 bu, are still in force.                                 |
| July 31  | Haskett Brothers Farms LP           | 122.21%      | \$13,978.63  | Corn and milo quantities on the ledger are too high, and 3447-1015 is not Haskett's.             |
| June 30  | Lone Elm Growers Association        | 121.22%      | \$40,047.19  | A hold on 3205-1018, a divided receipt counted twice, and five quantities misread.               |
| June 30  | Twin Forks Grain Merchandising LLC  | 121.94%      | \$15,034.65  | Three receipts on the ledger, 52,860 bu, never reached the Bank.                                 |
| June 30  | Rolling Prairie Ag Partners         | 123.56%      | \$11,945.67  | 3264-1042, 14,260 bu, reached the Bank at 5:00:15 p.m., 15 seconds late.                         |

**Before you decide on calls:**

- **Republican Valley met coverage on the July 31 statement but falls far short once a later entry is counted.** Pawnee Flats Grain's licence was suspended from July 29, but the entry was posted on August 7, after the Record Cut-off of August 5. All 14 Pawnee Flats receipts, 106,824.79 bu, fall out. Counting that entry, July 31 coverage is 52.15%, short by \$298,314.16. Clause 3.1 keeps it off the statement and has us list it as a Subsequent Entry.

- **Haskett turns on one receipt.** Midland Divide, not Haskett, transferred 3447-1015 (5,975 bu of soybeans, \$58,973.25) to the Bank, so clause 2.4 credits Midland Divide. Were it Haskett's, Haskett would have met coverage at July 31 and Midland Divide would have been short by \$138,922.95. Please check the loan file before calling either.

- **Osage Cuestas was not short.** Your July ledger puts it at 108.07%. It had 149.78%. The ledger leaves out three receipts that were between networks on July 31.

- **The four July shortfalls remain.** On receipts held at August 9, at July 31 prices and principal, they are: Saline \$118,344.73; Midland Divide \$76,273.97; Delaware Creek \$65,203.08; Haskett \$13,978.63. Republican Valley would be short by \$283,652.68. After 5:00 p.m. on July 31 the Bank returned a receipt to each of Saline, Delaware Creek and Midland Divide. You may wish to stop releases to short borrowers.

- **The three June shortfalls had cleared by July 31.** Lone Elm, Twin Forks and Rolling Prairie all met coverage on that date.

#### 2. Positions

| **Borrower**                        | **June 30 by your ledger** | **June 30 statement** | **Over or (short)** | **July 31 by your ledger** | **July 31 statement** | **Over or (short)** |
|-------------------------------------|----------------------------|-----------------------|---------------------|----------------------------|-----------------------|---------------------|
| Saline County Producers Cooperative | 135.52%                    | 131.15%               | \$35,034.67         | 146.88%                    | 106.90%               | (\$100,035.50)      |
| Haskett Brothers Farms LP           | 165.65%                    | 141.71%               | \$69,981.82         | 139.44%                    | 122.21%               | (\$13,978.63)       |
| Twin Forks Grain Merchandising LLC  | 180.99%                    | 121.94%               | (\$15,034.65)       | 215.07%                    | 141.70%               | \$60,945.34         |
| Osage Cuestas Feeders, Inc.         | 144.99%                    | 144.99%               | \$94,977.88         | 108.07%                    | 149.78%               | \$149,999.37        |
| Rolling Prairie Ag Partners         | 149.08%                    | 123.56%               | (\$11,945.67)       | 151.69%                    | 140.28%               | \$139,986.73        |
| Delaware Creek Farms LLC            | 162.66%                    | 141.93%               | \$48,023.92         | 149.48%                    | 110.55%               | (\$60,023.08)       |
| Republican Valley Grain Cooperative | 137.16%                    | 130.08%               | \$25,027.06         | 176.91%                    | 173.84%               | \$200,018.64        |
| Bazaar Land & Cattle Company        | 133.14%                    | 133.14%               | \$24,976.29         | 159.79%                    | 145.10%               | \$72,016.06         |
| Midland Divide Milling & Feed       | 128.79%                    | 132.56%               | \$44,990.58         | 133.15%                    | 113.81%               | (\$79,949.70)       |
| Lone Elm Growers Association        | 166.80%                    | 121.22%               | (\$40,047.19)       | 143.64%                    | 136.80%               | \$117,951.67        |

Eligible Bushels were 1,281,613.28 at June 30 and 1,404,368.37 at July 31, against 1,475,267.65 and 1,593,684.51 on your ledger. The workbook gives each borrower by grain.

**June 30 and Bazaar Land & Cattle.** Two of its receipts (3301-1012 and 3118-1029) were reduced by 11,680 bu, effective before June 30 but recorded on July 3 at 3:10 p.m. and on July 6. The Record Cut-off was noon on July 3. It met coverage on the statement, at 133.14%; with those entries it would have had 115.55%, short by \$28,988.01. July 31 already counts the reductions. July 3 is a Business Day because July 4 fell on a Saturday, when the Reserve Banks open on the Friday. If the Bank reads the Agreement otherwise, this result changes.

#### 3. Why your ledger differs

We differ on 23 receipts at June 30 and 71 at July 31. Of the 71, 53 come from faults in our removal of receipts from WBR-1 to WBR-2, not from the Bank's bookkeeping.

| **Cause**                                                                                                                                                              | **June receipts** | **June bushels** | **July receipts** | **July bushels** |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|------------------|-------------------|------------------|
| **WBR-2 shows corn and milo 7.14% too high.** Our migration tool converted bushels to pounds at 60 lb. The standard weight is 56 lb.                                   | –                 | –                | 48                | -24,693.99       |
| **WBR-2 listed a receipt twice.** 3328-1013 and 3447-1012. We cancelled the second entries on August 6.                                                                | –                 | –                | 2                 | -30,454.29       |
| **Receipts between networks.** 3205-1012, 3264-1007 and 3264-1027. Clause 5.2 leaves them in the Bank's hands.                                                         | –                 | –                | 3                 | 39,950.00        |
| **Transfers that were never completed.** Our feed announced them and sent no withdrawal. 3177-1030, 3301-1019 and 3301-1030 (Twin Forks); 3412-1016 (Rolling Prairie). | 4                 | -64,940.00       | 4                 | -64,940.00       |
| **Hundredths of a bushel read as pounds.** The change to pounds was planned for May 18 but took effect on May 21 at 2:12 p.m.                                          | 8                 | -51,914.37       | –                 | –                |
| **Hold in force.** The two July holds were placed on WBR-1, and WBR-2 does not show them.                                                                              | 2                 | -18,020.00       | 2                 | -33,440.00       |
| **Warehouse licence suspended** (Cow Creek).                                                                                                                           | –                 | –                | 4                 | -46,030.00       |
| **Received after 5:00 p.m.** on the Measurement Date.                                                                                                                  | 2                 | -25,330.00       | 2                 | -19,770.00       |
| **Returned to the borrower,** before 5:00 p.m. but still listed, or after 5:00 p.m. but already taken off.                                                             | 2                 | -17,780.00       | 3                 | -7,867.86        |
| **Amendments** missed, or applied before their effective date.                                                                                                         | 3                 | -370.00          | 1                 | -2,070.00        |
| **Listing errors.** One divided receipt kept with its parts; two entries under the wrong licence number; 3447-1015 under the wrong borrower.                           | 2                 | -15,300.00       | 5                 | 0.00             |

Three July receipts have two causes each and are counted under both. The two wrong licence numbers affect four receipt numbers. The workbook takes each receipt in turn, with the action and who is to take it.

#### 4. What else the Bank should know about its receipts

- **Two receipts you hold are for grain the elevator shows as loaded out:** 3177-1034 (Lone Elm, 12,240 bu, July 22, Prairie Junction) and 3301-1013 (Twin Forks, 11,690 bu, July 27, Walnut Bend). A third, 3118-1033 (Bazaar, Little Arkansas), shows 11,989.08 bu in store against 13,060.00. We tell you this under clause 4.2. The Ledger governs, so all three count in the statement. Without the grain in doubt, all three borrowers would still have met coverage at July 31.

- **Four receipts, 29,350 bu, are in your Trust Services account,** held for others: 3118-1008, 3264-1017, 3301-1028 and 3447-1017. They are not collateral under clause 2.1(a). If any was meant as security, your trust records will show it; it would count only once moved to the secured party account.

- **Other late entries.** Amendments to 3177-1036 (Lone Elm) and 3412-1010 (Rolling Prairie) came after the August 5 cut-off. Neither changes whether the borrower met coverage.

- **Token numbers in your July ledger are incomplete.** Excel keeps only 15 digits. Please store them as text, or identify receipts by licence and receipt number together.

#### 5. How the repository works

The repository is one SQLite file. It stores each ledger event once, with its network, block, transaction and log position, and works out holders, quantities and holds from them. A receipt is identified by licence and receipt number, so its history runs unbroken across both networks. Ask for any date with:

> SELECT \* FROM v_position WHERE measurement_date = '2026-07-31';

Other dates return eligible bushels; value and coverage need your price and principal for that date. Every fact carries both the date it took effect and the time it was recorded, so a later entry cannot alter an earlier statement. Each statement is stored with a checksum, and each monthly run recomputes them all and stops if any has changed. Where sources disagreed we chose as follows:

| **Disagreement**                                | **Choice**                                                                                                                                                                        | **Reason**                                                                                                                                                                                                                      |
|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Message feed and WBR-1 block archive            | The archive decides. Two announced transfers were dropped and two failed. Three completed transfers that the feed did not repeat were restored (3118-1007, 3142-1027, 3177-1026). | The archive is the chain as it finally stood. We checked every archived block's event summary (logsBloom) against the events held. The two failures are inferred from it; transaction receipts were not kept when WBR-1 closed. |
| Planned and actual change to pounds             | The upgrade event on the Ledger, May 21, 2:12 p.m.                                                                                                                                | On this reading every receipt issued from May 18 to 21 agrees with the elevator's weight.                                                                                                                                       |
| WBR-1 and WBR-2 quantities                      | The quantity before removal, until amended. Parts of 3142-1005, divided on WBR-2, take their share of the right figure.                                                           | Clause 5.1. Elevator records agree.                                                                                                                                                                                             |
| Holds not shown on WBR-2                        | They continue until released.                                                                                                                                                     | Clause 5.1.                                                                                                                                                                                                                     |
| Two WBR-2 entries for one receipt; no entry yet | One receipt, counted once; still held by the Bank.                                                                                                                                | Clauses 5.1 and 5.2. The Bank's account changed on July 20. We treat both accounts as the Bank's, so receipts then in transit still count.                                                                                      |
| Elevator or Bank records and the Ledger         | The Ledger. Differences are reported, not applied.                                                                                                                                | Clause 4.1.                                                                                                                                                                                                                     |

**Prior holders are shown but not all named.** You asked for each prior holder. Every transfer is there with its time and transaction, but clause 6.2 does not let us identify Participants other than the Bank, the Borrower concerned, the issuing warehouse, the Registry and public authorities. Others appear as "Participant A", "Participant B", lettered afresh for each receipt. A Participant may waive this in writing (clause 6.4). For receipts the Bank lists but never held, clause 6.3 limits us to saying so and describing the attempted transfer.

#### 6. What remains to be done

| **Who**                      | **What**                                                                                                                                                                                                                                                  |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Bank                         | Decide on calls (section 1). Check the loan file on 3447-1015. Take up the four uncompleted transfers with Twin Forks and Rolling Prairie, and look for other collateral. Correct the ledger from the workbook.                                           |
| Registry                     | Correct the WBR-2 quantity of 49 receipts the Bank now holds, overstated by 25,756.86 bu in all. Record 3264-1027 on WBR-2. Show the holds on 3219-1016 and 3412-1035 there. Until it does, WBR-2 will show these wrongly; the repository has them right. |
| Registry, with the elevators | Find out why 3177-1034, 3301-1013 and 3118-1033 do not match the stock records, and report to the Bank.                                                                                                                                                   |

The figures rest on extracts taken August 10, 2026. Anything recorded since is not in them.

## VPB\_Position\_and\_Ledger\_Reconciliation\_June-July\_2026.xlsx

[Open the file](output/VPB_Position_and_Ledger_Reconciliation_June-July_2026.xlsx) · Excel workbook, 91 KB

**Sheet: Summary**

| Collateral position under Agreement RS-2026-009 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Verdigris Plains Bank, N.A.   \|   Measurement Dates June 30 and July 31, 2026   \|   West Bottoms Grain Registry, Inc. |   |   |   |   |   |   |   |   |   |
| Short at June 30: Twin Forks, Rolling Prairie and Lone Elm. Short at July 31: Saline County, Haskett Brothers, Delaware Creek and Midland Divide. |   |   |   |   |   |   |   |   |   |
| June 30, 2026 |   |   |   |   |   |   |   |   |   |
| Loan | Borrower | Eligible bushels | Collateral Value | Principal | Required Coverage (125%) | Coverage | Met? | Over, or (short) | Coverage with Subsequent Entries |
| AG-20417 | Saline County Producers Cooperative | 134878 | 747660 | 570100 | 712625 | 1.3115 | YES | 35034.7 | 1.3115 |
| AG-20422 | Haskett Brothers Farms LP | 142390 | 593607 | 418900 | 523625 | 1.4171 | YES | 69981.8 | 1.4141 |
| AG-20431 | Twin Forks Grain Merchandising LLC | 121973 | 599340 | 491500 | 614375 | 1.2194 | NO | -15034.6 | 1.2194 |
| AG-20438 | Osage Cuestas Feeders, Inc. | 113874 | 688853 | 475100 | 593875 | 1.4499 | YES | 94977.9 | 1.4499 |
| AG-20440 | Rolling Prairie Ag Partners | 134239 | 1,028,304.33 | 832200 | 1040250 | 1.2356 | NO | -11945.7 | 1.2356 |
| AG-20456 | Delaware Creek Farms LLC | 89061.7 | 402524 | 283600 | 354500 | 1.4193 | YES | 48023.9 | 1.4193 |
| AG-20463 | Republican Valley Grain Cooperative | 139965 | 641277 | 493000 | 616250 | 1.3008 | YES | 25027.1 | 1.3008 |
| AG-20471 | Bazaar Land &amp; Cattle Company | 89381.3 | 408476 | 306800 | 383500 | 1.3314 | YES | 24976.3 | 1.1555 |
| AG-20479 | Midland Divide Milling &amp; Feed | 122209 | 789241 | 595400 | 744250 | 1.3256 | YES | 44990.6 | 1.3256 |
| AG-20485 | Lone Elm Growers Association | 193642 | 1,283,452.81 | 1058800 | 1323500 | 1.2122 | NO | -40047.2 | 1.2122 |
| Total |   | 1,281,613.28 | 7,182,734.71 | 5525400 | 6906750 |   |   |   |   |
| July 31, 2026 |   |   |   |   |   |   |   |   |   |
| Loan | Borrower | Eligible bushels | Collateral Value | Principal | Required Coverage (125%) | Coverage | Met? | Over, or (short) | Coverage with Subsequent Entries |
| AG-20417 | Saline County Producers Cooperative | 113872 | 590840 | 552700 | 690875 | 1.069 | NO | -100036 | 1.069 |
| AG-20422 | Haskett Brothers Farms LP | 151229 | 613021 | 501600 | 627000 | 1.2221 | NO | -13978.6 | 1.2221 |
| AG-20431 | Twin Forks Grain Merchandising LLC | 110899 | 517070 | 364900 | 456125 | 1.417 | YES | 60945.3 | 1.417 |
| AG-20438 | Osage Cuestas Feeders, Inc. | 145581 | 906749 | 605400 | 756750 | 1.4978 | YES | 149999 | 1.4978 |
| AG-20440 | Rolling Prairie Ag Partners | 171376 | 1,285,236.73 | 916200 | 1145250 | 1.4028 | YES | 139987 | 1.3895 |
| AG-20456 | Delaware Creek Farms LLC | 103372 | 459102 | 415300 | 519125 | 1.1055 | NO | -60023.1 | 1.1055 |
| AG-20463 | Republican Valley Grain Cooperative | 156585 | 711894 | 409500 | 511875 | 1.7384 | YES | 200019 | 0.5215 |
| AG-20471 | Bazaar Land &amp; Cattle Company | 113065 | 519766 | 358200 | 447750 | 1.451 | YES | 72016.1 | 1.451 |
| AG-20479 | Midland Divide Milling &amp; Feed | 131966 | 813300 | 714600 | 893250 | 1.1381 | NO | -79949.7 | 1.1381 |
| AG-20485 | Lone Elm Growers Association | 206422 | 1,367,826.67 | 999900 | 1249875 | 1.368 | YES | 117952 | 1.352 |
| Total |   | 1,404,368.37 | 7,784,805.90 | 5838300 | 7297875 |   |   |   |   |
| How to read this workbook |   |   |   |   |   |   |   |   |   |
| Position sheets give each borrower by grain. Their bushels add up from the Receipts sheets, which name the ledger event behind every figure. |   |   |   |   |   |   |   |   |   |
| Ledger recon sheets list every receipt on which the Bank's ledger and the statement differ. Recon totals carries the ledger total to the statement total. |   |   |   |   |   |   |   |   |   |
| The last column above adds matters recorded after the Record Cut-off. It is for information. The statement is the other columns (clause 3.1). |   |   |   |   |   |   |   |   |   |
| Record Cut-off: third Business Day, noon. July 3, 2026 is a Business Day: July 4 fell on a Saturday, and the Reserve Banks are open on the Friday before a Saturday holiday. |   |   |   |   |   |   |   |   |   |
| Quantities are at 60 lb for wheat and soybeans and 56 lb for corn and milo, to two decimals. Values are rounded to the cent by borrower and grain. |   |   |   |   |   |   |   |   |   |
| Participants other than the Bank, the Borrower concerned, the issuing warehouse, the Registry and public authorities are not named (clause 6.2). |   |   |   |   |   |   |   |   |   |

**Sheet: Position 06-30**

| Position at June 30, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Measurement Time 5:00 p.m. Central. Record Cut-off 12:00 noon, July 3, 2026. Collateral Value is Eligible Bushels times the Bank's posted price. Bushels are added up from the sheet "Receipts 06-30". |   |   |   |   |   |   |   |   |   |   |
| Borrower | Grain | Eligible receipts | Eligible bushels | Price per bushel | Collateral Value | Principal | Required Coverage (125%) | Coverage | Met? | Over, or (short) |
| Saline County Producers Cooperative | HRW Wheat | 10 | 106630 | 5.31 | 566207 |   |   |   |   |   |
| Saline County Producers Cooperative | Corn | 3 | 17287.5 | 4.08 | 70533 |   |   |   |   |   |
| Saline County Producers Cooperative | Milo | 0 | 0 | 3.79 | 0 |   |   |   |   |   |
| Saline County Producers Cooperative | Soybeans | 2 | 10960.4 | 10.12 | 110919 |   |   |   |   |   |
| Saline County Producers Cooperative | All | 15 | 134878 |   | 747660 | 570100 | 712625 | 1.3115 | YES | 35034.7 |
| Haskett Brothers Farms LP | HRW Wheat | 2 | 17517 | 5.31 | 93015.3 |   |   |   |   |   |
| Haskett Brothers Farms LP | Corn | 11 | 94216.1 | 4.08 | 384402 |   |   |   |   |   |
| Haskett Brothers Farms LP | Milo | 3 | 30657 | 3.79 | 116190 |   |   |   |   |   |
| Haskett Brothers Farms LP | Soybeans | 0 | 0 | 10.12 | 0 |   |   |   |   |   |
| Haskett Brothers Farms LP | All | 16 | 142390 |   | 593607 | 418900 | 523625 | 1.4171 | YES | 69981.8 |
| Twin Forks Grain Merchandising LLC | HRW Wheat | 11 | 89366.1 | 5.31 | 474534 |   |   |   |   |   |
| Twin Forks Grain Merchandising LLC | Corn | 1 | 4227 | 4.08 | 17246.2 |   |   |   |   |   |
| Twin Forks Grain Merchandising LLC | Milo | 3 | 28380 | 3.79 | 107560 |   |   |   |   |   |
| Twin Forks Grain Merchandising LLC | Soybeans | 0 | 0 | 10.12 | 0 |   |   |   |   |   |
| Twin Forks Grain Merchandising LLC | All | 15 | 121973 |   | 599340 | 491500 | 614375 | 1.2194 | NO | -15034.6 |
| Osage Cuestas Feeders, Inc. | HRW Wheat | 0 | 0 | 5.31 | 0 |   |   |   |   |   |
| Osage Cuestas Feeders, Inc. | Corn | 9 | 64666.3 | 4.08 | 263838 |   |   |   |   |   |
| Osage Cuestas Feeders, Inc. | Milo | 2 | 11527.4 | 3.79 | 43688.8 |   |   |   |   |   |
| Osage Cuestas Feeders, Inc. | Soybeans | 5 | 37680.4 | 10.12 | 381326 |   |   |   |   |   |
| Osage Cuestas Feeders, Inc. | All | 16 | 113874 |   | 688853 | 475100 | 593875 | 1.4499 | YES | 94977.9 |
| Rolling Prairie Ag Partners | HRW Wheat | 2 | 17057 | 5.31 | 90572.7 |   |   |   |   |   |
| Rolling Prairie Ag Partners | Corn | 4 | 28134 | 4.08 | 114787 |   |   |   |   |   |
| Rolling Prairie Ag Partners | Milo | 2 | 12357 | 3.79 | 46833 |   |   |   |   |   |
| Rolling Prairie Ag Partners | Soybeans | 10 | 76690.9 | 10.12 | 776112 |   |   |   |   |   |
| Rolling Prairie Ag Partners | All | 18 | 134239 |   | 1,028,304.33 | 832200 | 1040250 | 1.2356 | NO | -11945.7 |
| Delaware Creek Farms LLC | HRW Wheat | 5 | 40857.4 | 5.31 | 216953 |   |   |   |   |   |
| Delaware Creek Farms LLC | Corn | 1 | 9920.39 | 4.08 | 40475.2 |   |   |   |   |   |
| Delaware Creek Farms LLC | Milo | 5 | 38283.9 | 3.79 | 145096 |   |   |   |   |   |
| Delaware Creek Farms LLC | Soybeans | 0 | 0 | 10.12 | 0 |   |   |   |   |   |
| Delaware Creek Farms LLC | All | 11 | 89061.7 |   | 402524 | 283600 | 354500 | 1.4193 | YES | 48023.9 |
| Republican Valley Grain Cooperative | HRW Wheat | 9 | 70507.9 | 5.31 | 374397 |   |   |   |   |   |
| Republican Valley Grain Cooperative | Corn | 3 | 12540 | 4.08 | 51163.2 |   |   |   |   |   |
| Republican Valley Grain Cooperative | Milo | 7 | 56917.4 | 3.79 | 215717 |   |   |   |   |   |
| Republican Valley Grain Cooperative | Soybeans | 0 | 0 | 10.12 | 0 |   |   |   |   |   |
| Republican Valley Grain Cooperative | All | 19 | 139965 |   | 641277 | 493000 | 616250 | 1.3008 | YES | 25027.1 |
| Bazaar Land &amp; Cattle Company | HRW Wheat | 5 | 39577 | 5.31 | 210154 |   |   |   |   |   |
| Bazaar Land &amp; Cattle Company | Corn | 3 | 32980 | 4.08 | 134558 |   |   |   |   |   |
| Bazaar Land &amp; Cattle Company | Milo | 3 | 16824.3 | 3.79 | 63764 |   |   |   |   |   |
| Bazaar Land &amp; Cattle Company | Soybeans | 0 | 0 | 10.12 | 0 |   |   |   |   |   |
| Bazaar Land &amp; Cattle Company | All | 11 | 89381.3 |   | 408476 | 306800 | 383500 | 1.3314 | YES | 24976.3 |
| Midland Divide Milling &amp; Feed | HRW Wheat | 3 | 21641.2 | 5.31 | 114915 |   |   |   |   |   |
| Midland Divide Milling &amp; Feed | Corn | 7 | 56857 | 4.08 | 231977 |   |   |   |   |   |
| Midland Divide Milling &amp; Feed | Milo | 0 | 0 | 3.79 | 0 |   |   |   |   |   |
| Midland Divide Milling &amp; Feed | Soybeans | 5 | 43710.4 | 10.12 | 442349 |   |   |   |   |   |
| Midland Divide Milling &amp; Feed | All | 15 | 122209 |   | 789241 | 595400 | 744250 | 1.3256 | YES | 44990.6 |
| Lone Elm Growers Association | HRW Wheat | 15 | 140583 | 5.31 | 746496 |   |   |   |   |   |
| Lone Elm Growers Association | Corn | 0 | 0 | 4.08 | 0 |   |   |   |   |   |
| Lone Elm Growers Association | Milo | 0 | 0 | 3.79 | 0 |   |   |   |   |   |
| Lone Elm Growers Association | Soybeans | 8 | 53059 | 10.12 | 536957 |   |   |   |   |   |
| Lone Elm Growers Association | All | 23 | 193642 |   | 1,283,452.81 | 1058800 | 1323500 | 1.2122 | NO | -40047.2 |
| All borrowers | All | 159 | 1,281,613.28 |   | 7,182,734.71 | 5525400 | 6906750 |   |   |   |

**Sheet: Position 07-31**

| Position at July 31, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Measurement Time 5:00 p.m. Central. Record Cut-off 12:00 noon, August 5, 2026. Collateral Value is Eligible Bushels times the Bank's posted price. Bushels are added up from the sheet "Receipts 07-31". |   |   |   |   |   |   |   |   |   |   |
| Borrower | Grain | Eligible receipts | Eligible bushels | Price per bushel | Collateral Value | Principal | Required Coverage (125%) | Coverage | Met? | Over, or (short) |
| Saline County Producers Cooperative | HRW Wheat | 10 | 91803.9 | 5.18 | 475544 |   |   |   |   |   |
| Saline County Producers Cooperative | Corn | 3 | 17287.5 | 3.94 | 68112.8 |   |   |   |   |   |
| Saline County Producers Cooperative | Milo | 0 | 0 | 3.71 | 0 |   |   |   |   |   |
| Saline County Producers Cooperative | Soybeans | 1 | 4780.4 | 9.87 | 47182.6 |   |   |   |   |   |
| Saline County Producers Cooperative | All | 14 | 113872 |   | 590840 | 552700 | 690875 | 1.069 | NO | -100036 |
| Haskett Brothers Farms LP | HRW Wheat | 2 | 20340.4 | 5.18 | 105363 |   |   |   |   |   |
| Haskett Brothers Farms LP | Corn | 12 | 95913.4 | 3.94 | 377899 |   |   |   |   |   |
| Haskett Brothers Farms LP | Milo | 4 | 34975.5 | 3.71 | 129759 |   |   |   |   |   |
| Haskett Brothers Farms LP | Soybeans | 0 | 0 | 9.87 | 0 |   |   |   |   |   |
| Haskett Brothers Farms LP | All | 18 | 151229 |   | 613021 | 501600 | 627000 | 1.2221 | NO | -13978.6 |
| Twin Forks Grain Merchandising LLC | HRW Wheat | 9 | 71198.7 | 5.18 | 368809 |   |   |   |   |   |
| Twin Forks Grain Merchandising LLC | Corn | 1 | 4227 | 3.94 | 16654.4 |   |   |   |   |   |
| Twin Forks Grain Merchandising LLC | Milo | 4 | 35473.5 | 3.71 | 131607 |   |   |   |   |   |
| Twin Forks Grain Merchandising LLC | Soybeans | 0 | 0 | 9.87 | 0 |   |   |   |   |   |
| Twin Forks Grain Merchandising LLC | All | 14 | 110899 |   | 517070 | 364900 | 456125 | 1.417 | YES | 60945.3 |
| Osage Cuestas Feeders, Inc. | HRW Wheat | 3 | 28927 | 5.18 | 149842 |   |   |   |   |   |
| Osage Cuestas Feeders, Inc. | Corn | 8 | 54546.3 | 3.94 | 214912 |   |   |   |   |   |
| Osage Cuestas Feeders, Inc. | Milo | 2 | 11527.4 | 3.71 | 42766.6 |   |   |   |   |   |
| Osage Cuestas Feeders, Inc. | Soybeans | 6 | 50580.4 | 9.87 | 499229 |   |   |   |   |   |
| Osage Cuestas Feeders, Inc. | All | 19 | 145581 |   | 906749 | 605400 | 756750 | 1.4978 | YES | 149999 |
| Rolling Prairie Ag Partners | HRW Wheat | 4 | 34817.4 | 5.18 | 180354 |   |   |   |   |   |
| Rolling Prairie Ag Partners | Corn | 4 | 28134 | 3.94 | 110848 |   |   |   |   |   |
| Rolling Prairie Ag Partners | Milo | 2 | 12357 | 3.71 | 45844.5 |   |   |   |   |   |
| Rolling Prairie Ag Partners | Soybeans | 12 | 96067.9 | 9.87 | 948190 |   |   |   |   |   |
| Rolling Prairie Ag Partners | All | 22 | 171376 |   | 1,285,236.73 | 916200 | 1145250 | 1.4028 | YES | 139987 |
| Delaware Creek Farms LLC | HRW Wheat | 7 | 48991.3 | 5.18 | 253775 |   |   |   |   |   |
| Delaware Creek Farms LLC | Corn | 2 | 15540.4 | 3.94 | 61229.1 |   |   |   |   |   |
| Delaware Creek Farms LLC | Milo | 5 | 38840.4 | 3.71 | 144098 |   |   |   |   |   |
| Delaware Creek Farms LLC | Soybeans | 0 | 0 | 9.87 | 0 |   |   |   |   |   |
| Delaware Creek Farms LLC | All | 14 | 103372 |   | 459102 | 415300 | 519125 | 1.1055 | NO | -60023.1 |
| Republican Valley Grain Cooperative | HRW Wheat | 12 | 87127.9 | 5.18 | 451323 |   |   |   |   |   |
| Republican Valley Grain Cooperative | Corn | 3 | 12540 | 3.94 | 49407.6 |   |   |   |   |   |
| Republican Valley Grain Cooperative | Milo | 7 | 56917.4 | 3.71 | 211164 |   |   |   |   |   |
| Republican Valley Grain Cooperative | Soybeans | 0 | 0 | 9.87 | 0 |   |   |   |   |   |
| Republican Valley Grain Cooperative | All | 22 | 156585 |   | 711894 | 409500 | 511875 | 1.7384 | YES | 200019 |
| Bazaar Land &amp; Cattle Company | HRW Wheat | 8 | 63031 | 5.18 | 326501 |   |   |   |   |   |
| Bazaar Land &amp; Cattle Company | Corn | 4 | 33210 | 3.94 | 130847 |   |   |   |   |   |
| Bazaar Land &amp; Cattle Company | Milo | 3 | 16824.3 | 3.71 | 62418.1 |   |   |   |   |   |
| Bazaar Land &amp; Cattle Company | Soybeans | 0 | 0 | 9.87 | 0 |   |   |   |   |   |
| Bazaar Land &amp; Cattle Company | All | 15 | 113065 |   | 519766 | 358200 | 447750 | 1.451 | YES | 72016.1 |
| Midland Divide Milling &amp; Feed | HRW Wheat | 4 | 27541.6 | 5.18 | 142665 |   |   |   |   |   |
| Midland Divide Milling &amp; Feed | Corn | 8 | 60714 | 3.94 | 239213 |   |   |   |   |   |
| Midland Divide Milling &amp; Feed | Milo | 0 | 0 | 3.71 | 0 |   |   |   |   |   |
| Midland Divide Milling &amp; Feed | Soybeans | 5 | 43710.4 | 9.87 | 431422 |   |   |   |   |   |
| Midland Divide Milling &amp; Feed | All | 17 | 131966 |   | 813300 | 714600 | 893250 | 1.1381 | NO | -79949.7 |
| Lone Elm Growers Association | HRW Wheat | 15 | 142763 | 5.18 | 739512 |   |   |   |   |   |
| Lone Elm Growers Association | Corn | 0 | 0 | 3.94 | 0 |   |   |   |   |   |
| Lone Elm Growers Association | Milo | 0 | 0 | 3.71 | 0 |   |   |   |   |   |
| Lone Elm Growers Association | Soybeans | 9 | 63659 | 9.87 | 628314 |   |   |   |   |   |
| Lone Elm Growers Association | All | 24 | 206422 |   | 1,367,826.67 | 999900 | 1249875 | 1.368 | YES | 117952 |
| All borrowers | All | 179 | 1,404,368.37 |   | 7,784,805.90 | 5838300 | 7297875 |   |   |   |

**Sheet: Ledger recon 06-30**

| Reconciliation to the Bank's ledger, June 30, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 23 receipts on which the ledger and the statement differ. A minus sign means the ledger is too high. Every other receipt on the ledger agrees in borrower, grain and bushels. Receipts held in the Trust Services account are on neither side and are listed under "Other matters". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Receipt | Grain | Borrower | Ledger bushels | Eligible bushels | Difference, bushels | Difference at posted price | Cause | Bushels, this cause | Second cause | Bushels, second cause | Explanation | What is to be done | By whom | Ledger event or entry |
| 3177-1028 | HRW Wheat | Saline County Producers Cooperative | 9215 | 9870 | 655 | 3478.05 | Amendment taken up before it was effective | 655 |   |   | The amendment to 9,215.00 bu was recorded on June 29, 2026 at 3:40 p.m. but is effective July 1, 2026 at 12:00 a.m. 9,870.00 bu stood at the Measurement Time. | None for this statement; the ledger figure is right from the effective date. | No action | WBR-1:850240:0 |
| 3205-1018 | Soybeans | Lone Elm Growers Association | 8260 | 0 | -8260 | -83591.2 | Hold in force | -8260 |   |   | Hold for lien search placed by Marais Grain &amp; Storage on June 11, 2026 at 12:21 p.m., in force at the Measurement Time. | None now: the hold was released on July 9, 2026 at 9:13 a.m. and the receipt counts from then. | No action | WBR-1:745764:0, WBR-1:906292:0 |
| 3219-1004 | Corn | Haskett Brothers Farms LP | 9760 | 0 | -9760 | -39820.8 | Hold in force | -9760 |   |   | Hold for lien search placed by Chapman Creek Elevator Association on June 16, 2026 at 9:37 a.m., in force at the Measurement Time. | None now: the hold was released on July 1, 2026 at 10:49 a.m. and the receipt counts from then. | No action | WBR-1:773908:0, WBR-1:860596:0 |
| 3118-1022 | HRW Wheat | Saline County Producers Cooperative | 12183.3 | 7310 | -4873.33 | -25877.4 | Hundredths of a bushel read as pounds | -4873.33 |   |   | The Ledger recorded 731000 on May 21, 2026 at 9:27 a.m., in hundredths of a bushel (7,310.00 bu). Read as pounds it gives 12,183.33 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m. | Correct the ledger to 7,310.00 bu. | Bank (Collateral) | WBR-1:624108:1 |
| 3177-1019 | HRW Wheat | Lone Elm Growers Association | 19733.3 | 11840 | -7893.33 | -41913.6 | Hundredths of a bushel read as pounds | -7893.33 |   |   | The Ledger recorded 1184000 on May 18, 2026 at 9:22 a.m., in hundredths of a bushel (11,840.00 bu). Read as pounds it gives 19,733.33 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m. | Correct the ledger to 11,840.00 bu. | Bank (Collateral) | WBR-1:606808:1 |
| 3177-1020 | HRW Wheat | Lone Elm Growers Association | 23675 | 14205 | -9470 | -50285.7 | Hundredths of a bushel read as pounds | -9470 |   |   | The Ledger recorded 1420500 on May 20, 2026 at 10:33 a.m., in hundredths of a bushel (14,205.00 bu). Read as pounds it gives 23,675.00 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m. | Correct the ledger to 14,205.00 bu. | Bank (Collateral) | WBR-1:618612:1 |
| 3177-1021 | HRW Wheat | Lone Elm Growers Association | 17433.3 | 10460 | -6973.33 | -37028.4 | Hundredths of a bushel read as pounds | -6973.33 |   |   | The Ledger recorded 1046000 on May 21, 2026 at 2:12 p.m., in hundredths of a bushel (10,460.00 bu). Read as pounds it gives 17,433.33 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m., just after this receipt was written in the same block. | Correct the ledger to 10,460.00 bu. | Bank (Collateral) | WBR-1:625248:1 |
| 3205-1022 | Soybeans | Lone Elm Growers Association | 16025.8 | 9615.5 | -6410.33 | -64872.5 | Hundredths of a bushel read as pounds | -6410.33 |   |   | The Ledger recorded 961550 on May 18, 2026 at 2:47 p.m., in hundredths of a bushel (9,615.50 bu). Read as pounds it gives 16,025.83 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m. | Correct the ledger to 9,615.50 bu. | Bank (Collateral) | WBR-1:608108:1 |
| 3301-1022 | HRW Wheat | Twin Forks Grain Merchandising LLC | 14716.7 | 8830 | -5886.67 | -31258.2 | Hundredths of a bushel read as pounds | -5886.67 |   |   | The Ledger recorded 883000 on May 19, 2026 at 3:14 p.m., in hundredths of a bushel (8,830.00 bu). Read as pounds it gives 14,716.67 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m. | Correct the ledger to 8,830.00 bu. | Bank (Collateral) | WBR-1:613976:1 |
| 3412-1028 | Corn | Rolling Prairie Ag Partners | 12410.7 | 6950 | -5460.71 | -22279.7 | Hundredths of a bushel read as pounds | -5460.71 |   |   | The Ledger recorded 695000 on May 20, 2026 at 12:41 p.m., in hundredths of a bushel (6,950.00 bu). Read as pounds it gives 12,410.71 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m. | Correct the ledger to 6,950.00 bu. | Bank (Collateral) | WBR-1:619124:1 |
| 3447-1019 | Soybeans | Lone Elm Growers Association | 12366.7 | 7420 | -4946.67 | -50060.3 | Hundredths of a bushel read as pounds | -4946.67 |   |   | The Ledger recorded 742000 on May 19, 2026 at 11:05 a.m., in hundredths of a bushel (7,420.00 bu). Read as pounds it gives 12,366.67 bu. The change to pounds was planned for May 18 but took effect on May 21, 2026 at 2:12 p.m. | Correct the ledger to 7,420.00 bu. | Bank (Collateral) | WBR-1:612980:1 |
| 3447-1015 | Soybeans | Haskett Brothers Farms LP on the ledger; Midland Divide Milling &amp; Feed on the statement | 5975 | 5975 | 0 | 0 | Listed under the wrong borrower | 0 |   |   | Transferred to the Bank by Midland Divide Milling &amp; Feed, not Haskett Brothers Farms LP; clause 2.4 credits the Borrower who transferred it. | Move to the loan of Midland Divide Milling &amp; Feed. | Bank (Collateral) | WBR-1:537672:0 |
| 3118-1031 | HRW Wheat | Saline County Producers Cooperative | 11620 | 11145 | -475 | -2522.25 | Quantity amendment not taken up | -475 |   |   | Amended to 11,145.00 bu, effective June 25, 2026 at 3:00 p.m., recorded July 2, 2026 at 10:00 a.m., which is before the Record Cut-off. | Correct the ledger to 11,145.00 bu. | Bank (Collateral) | WBR-1:866160:0 |
| 3386-1024 | HRW Wheat | Republican Valley Grain Cooperative | 12480 | 11930 | -550 | -2920.5 | Quantity amendment not taken up | -550 |   |   | Amended to 11,930.00 bu, effective June 27, 2026 at 1:00 p.m., recorded July 3, 2026 at 11:05 a.m., which is before the Record Cut-off. | Correct the ledger to 11,930.00 bu. | Bank (Collateral) | WBR-1:872180:0 |
| 3205-1014 | Soybeans | Lone Elm Growers Association | 15300 | 0 | -15300 | -154836 | Receipt divided; original no longer outstanding | -15300 |   |   | Divided on June 12, 2026 at 1:52 p.m. into 3205-1025 and 3205-1026 and 3205-1027, which the ledger also lists. The original is no longer outstanding and has been counted twice. | Take the original off the ledger. | Bank (Collateral) | WBR-1:751888:1 |
| 3219-1032 | HRW Wheat | Delaware Creek Farms LLC | 11070 | 0 | -11070 | -58781.7 | Received after the Measurement Time | -11070 |   |   | The transfer to the Bank was completed on June 30, 2026 at 6:20 p.m., after the Measurement Time of 5:00 p.m. | None for this statement; the receipt counts for later dates on which the Bank holds it. Apply the 5:00 p.m. test to the Ledger time when the ledger is made up. | Bank (Collateral) | WBR-1:856640:0 |
| 3264-1042 | Soybeans | Rolling Prairie Ag Partners | 14260 | 0 | -14260 | -144311 | Received after the Measurement Time | -14260 |   |   | The transfer to the Bank was completed on June 30, 2026 at 5:00:15 p.m., after the Measurement Time of 5:00 p.m. It was first announced at 4:59:45 p.m., in a block that was then replaced. | None for this statement; the receipt counts for later dates on which the Bank holds it. Apply the 5:00 p.m. test to the Ledger time when the ledger is made up. | Bank (Collateral) | WBR-1:856321:0 |
| 3301-1007 | Milo | Republican Valley Grain Cooperative | 8450 | 0 | -8450 | -32025.5 | Returned to the borrower before the Measurement Time | -8450 |   |   | The Bank transferred the receipt back to the borrower on June 29, 2026 at 10:27 a.m. | Take off the ledger. | Bank (Collateral) | WBR-1:848988:0 |
| 3328-1006 | Corn | Midland Divide Milling &amp; Feed | 9330 | 0 | -9330 | -38066.4 | Returned to the borrower before the Measurement Time | -9330 |   |   | The Bank transferred the receipt back to the borrower on June 29, 2026 at 2:48 p.m. | Take off the ledger. | Bank (Collateral) | WBR-1:850032:0 |
| 3177-1030 | HRW Wheat | Twin Forks Grain Merchandising LLC | 21870 | 0 | -21870 | -116130 | Transfer announced on the message feed but never completed | -21870 |   |   | A transfer to the Bank was announced on June 17, 2026 at 11:21:01 a.m.; that block was then replaced and the transaction was not put through again. The Bank is not, and has not been, Holder of Record. | Take off the ledger and give it no value. Take the matter up with the borrower and look to other collateral. | Bank (Lending) | tx 0x0ec46321…d288b9 |
| 3301-1019 | Corn | Twin Forks Grain Merchandising LLC | 17640 | 0 | -17640 | -71971.2 | Transfer announced on the message feed but never completed | -17640 |   |   | A transfer to the Bank was announced on June 10, 2026 at 2:02:01 p.m.; that block was then replaced and the transaction was not put through again. The Bank is not, and has not been, Holder of Record. | Take off the ledger and give it no value. Take the matter up with the borrower and look to other collateral. | Bank (Lending) | tx 0x1ea93c8e…1a761c |
| 3301-1030 | HRW Wheat | Twin Forks Grain Merchandising LLC | 13350 | 0 | -13350 | -70888.5 | Transfer announced on the message feed but never completed | -13350 |   |   | A transfer to the Bank was announced on June 19, 2026 at 1:26:02 p.m.; that block was then replaced, and the transaction was put through again in block 792105 and failed. The Bank is not, and has not been, Holder of Record. | Take off the ledger and give it no value. Take the matter up with the borrower and look to other collateral. | Bank (Lending) | tx 0x80791450…c4ea50 |
| 3412-1016 | Milo | Rolling Prairie Ag Partners | 12080 | 0 | -12080 | -45783.2 | Transfer announced on the message feed but never completed | -12080 |   |   | A transfer to the Bank was announced on June 22, 2026 at 9:57:01 a.m.; that block was then replaced, and the transaction was put through again in block 808549 and failed. The Bank is not, and has not been, Holder of Record. | Take off the ledger and give it no value. Take the matter up with the borrower and look to other collateral. | Bank (Lending) | tx 0xce8677e9…072d7d |
| Total |   |   | 309205 | 115550 | -193654 | -1,181,745.90 |   | -193654 |   | 0 |   |   |   |   |

**Sheet: Ledger recon 07-31**

| Reconciliation to the Bank's ledger, July 31, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 71 receipts on which the ledger and the statement differ. A minus sign means the ledger is too high. Every other receipt on the ledger agrees in borrower, grain and bushels. Receipts held in the Trust Services account are on neither side and are listed under "Other matters". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Receipt | Grain | Borrower | Ledger bushels | Eligible bushels | Difference, bushels | Difference at posted price | Cause | Bushels, this cause | Second cause | Bushels, second cause | Explanation | What is to be done | By whom | Ledger event or entry |
| 3142-1015 | Milo | Republican Valley Grain Cooperative | 0 | 7940 | 7940 | 29457.4 | Entered under another warehouse's licence number | 8507.14 | Quantity overstated on WBR-2 by the migration tool | -567.14 | Held by the Bank, but listed under number 3177-1015 (see that entry). WBR-2 shows 8,507.14 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Corrected when the row for 3177-1015 is corrected. Correct the ledger to 7,940.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21192:25, WBR-1:376824:1 |
| 3177-1015 | Milo | Republican Valley Grain Cooperative | 8507.14 | 0 | -8507.14 | -31561.5 | Entered under another warehouse's licence number | -8507.14 |   |   | The token listed on this row is that of receipt 3142-1015, which the Bank does hold; the row gives licence 3177 where it should give 3142. The Bank is not, and has not been, Holder of Record of receipt 3177-1015. | Change the licence number on the ledger row to 3142. | Bank (Collateral) |   |
| 3301-1020 | Soybeans | Rolling Prairie Ag Partners | 8610 | 0 | -8610 | -84980.7 | Entered under another warehouse's licence number | -8610 |   |   | The token listed on this row is that of receipt 3412-1020, which the Bank does hold; the row gives licence 3301 where it should give 3412. The Bank is not, and has not been, Holder of Record of receipt 3301-1020. | Change the licence number on the ledger row to 3412. | Bank (Collateral) |   |
| 3412-1020 | Soybeans | Rolling Prairie Ag Partners | 0 | 8610 | 8610 | 84980.7 | Entered under another warehouse's licence number | 8610 |   |   | Held by the Bank, but listed under number 3301-1020 (see that entry). | Corrected when the row for 3301-1020 is corrected. | Bank (Collateral) |   |
| 3412-1035 | HRW Wheat | Delaware Creek Farms LLC | 17480 | 0 | -17480 | -90546.4 | Hold in force | -17480 |   |   | Hold for grade appeal placed by Wakarusa Bins LLC on July 7, 2026 at 10:42 a.m., in force at the Measurement Time. WBR-2 does not show it, but under clause 5.1 it continues until released. | Do not count until released. Ask the borrower to have the hold cleared. Show the hold on WBR-2. | Bank (Lending); Registry (Engineering) to show the hold | WBR-1:895128:0 |
| 3447-1015 | Soybeans | Haskett Brothers Farms LP on the ledger; Midland Divide Milling &amp; Feed on the statement | 5975 | 5975 | 0 | 0 | Listed under the wrong borrower | 0 |   |   | Transferred to the Bank by Midland Divide Milling &amp; Feed, not Haskett Brothers Farms LP; clause 2.4 credits the Borrower who transferred it. | Move to the loan of Midland Divide Milling &amp; Feed. | Bank (Collateral) | WBR-1:537672:0 |
| 3328-1013 | Corn | Midland Divide Milling &amp; Feed | 39128.6 | 18260 | -20868.6 | -82222.2 | One receipt entered twice on WBR-2 | -19564.3 | Quantity overstated on WBR-2 by the migration tool | -1304.29 | On removal the Registry entered this receipt on WBR-2 twice, the second time on July 12, 2026 at 4:30 a.m. It is one receipt (clause 5.1); the second entry was cancelled as entered in error on August 6, 2026 at 11:48 a.m. WBR-2 shows 19,564.29 bu because the Registry's migration tool converted … | Keep one row only. Correct the ledger to 18,260.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:32760:0, WBR-2:470016:1, WBR-2:21108:1, WBR-1:296096:1 |
| 3447-1012 | Soybeans | Midland Divide Milling &amp; Feed | 21780 | 10890 | -10890 | -107484 | One receipt entered twice on WBR-2 | -10890 |   |   | On removal the Registry entered this receipt on WBR-2 twice, the second time on July 12, 2026 at 4:30 a.m. It is one receipt (clause 5.1); the second entry was cancelled as entered in error on August 6, 2026 at 11:48 a.m. | Keep one row only. | Bank (Collateral) | WBR-2:32760:2, WBR-2:470016:3 |
| 3177-1035 | HRW Wheat | Twin Forks Grain Merchandising LLC | 12760 | 10690 | -2070 | -10722.6 | Quantity amendment not taken up | -2070 |   |   | Amended to 10,690.00 bu, effective July 24, 2026 at 2:00 p.m., recorded August 5, 2026 at 11:20 a.m., which is before the Record Cut-off. | Correct the ledger to 10,690.00 bu. | Bank (Collateral) | WBR-2:452400:0 |
| 3118-1001 | Milo | Bazaar Land &amp; Cattle Company | 2432.55 | 2270.39 | -162.16 | -601.61 | Quantity overstated on WBR-2 by the migration tool | -162.16 |   |   | WBR-2 shows 2,432.55 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 2,270.39 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20520:13, WBR-1:25325:1 |
| 3118-1006 | Corn | Bazaar Land &amp; Cattle Company | 7725 | 7210 | -515 | -2029.1 | Quantity overstated on WBR-2 by the migration tool | -515 |   |   | WBR-2 shows 7,725.00 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 7,210.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20772:29, WBR-1:203660:1 |
| 3118-1009 | Corn | Saline County Producers Cooperative | 5053.93 | 4717 | -336.93 | -1327.5 | Quantity overstated on WBR-2 by the migration tool | -336.93 |   |   | WBR-2 shows 5,053.93 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 4,717.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21024:21, WBR-1:285630:1 |
| 3118-1013 | Corn | Saline County Producers Cooperative | 6189.64 | 5777 | -412.64 | -1625.8 | Quantity overstated on WBR-2 by the migration tool | -412.64 |   |   | WBR-2 shows 6,189.64 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 5,777.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21276:5, WBR-1:382794:1 |
| 3118-1015 | Milo | Bazaar Land &amp; Cattle Company | 3964.7 | 3700.39 | -264.31 | -980.59 | Quantity overstated on WBR-2 by the migration tool | -264.31 |   |   | WBR-2 shows 3,964.70 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 3,700.39 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21360:29, WBR-1:435110:1 |
| 3118-1020 | Corn | Saline County Producers Cooperative | 7278.75 | 6793.5 | -485.25 | -1911.89 | Quantity overstated on WBR-2 by the migration tool | -485.25 |   |   | WBR-2 shows 7,278.75 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 6,793.50 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21696:23, WBR-1:579632:1 |
| 3142-1001 | Corn | Haskett Brothers Farms LP | 7618.27 | 7110.39 | -507.88 | -2001.05 | Quantity overstated on WBR-2 by the migration tool | -507.88 |   |   | WBR-2 shows 7,618.27 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 7,110.39 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20604:23, WBR-1:72396:1 |
| 3142-1002 | Corn | Haskett Brothers Farms LP | 4350.41 | 4060.39 | -290.02 | -1142.68 | Quantity overstated on WBR-2 by the migration tool | -290.02 |   |   | WBR-2 shows 4,350.41 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 4,060.39 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20688:27, WBR-1:146495:1 |
| 3142-1011 | Corn | Republican Valley Grain Cooperative | 4200 | 3920 | -280 | -1103.2 | Quantity overstated on WBR-2 by the migration tool | -280 |   |   | WBR-2 shows 4,200.00 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 3,920.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21024:15, WBR-1:284798:1 |
| 3142-1014 | Milo | Republican Valley Grain Cooperative | 7632.32 | 7123.5 | -508.82 | -1887.72 | Quantity overstated on WBR-2 by the migration tool | -508.82 |   |   | WBR-2 shows 7,632.32 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 7,123.50 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21192:19, WBR-1:370905:1 |
| 3142-1019 | Corn | Republican Valley Grain Cooperative | 6321.43 | 5900 | -421.43 | -1660.43 | Quantity overstated on WBR-2 by the migration tool | -421.43 |   |   | WBR-2 shows 6,321.43 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 5,900.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21444:17, WBR-1:463073:1 |
| 3142-1035 | Corn | Haskett Brothers Farms LP | 12111.4 | 11304 | -807.43 | -3181.27 | Quantity overstated on WBR-2 by the migration tool | -807.43 |   |   | WBR-2 shows 12,111.43 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. It was issued on division of 3142-1005, whose figure was overstated. Removal does not change quantity (clause 5.1). | Correct the ledger to 11,304.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:209736:1 |
| 3177-1008 | Corn | Twin Forks Grain Merchandising LLC | 4528.93 | 4227 | -301.93 | -1189.6 | Quantity overstated on WBR-2 by the migration tool | -301.93 |   |   | WBR-2 shows 4,528.93 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 4,227.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20856:1, WBR-1:203778:1 |
| 3177-1010 | Milo | Twin Forks Grain Merchandising LLC | 3139.29 | 2930 | -209.29 | -776.47 | Quantity overstated on WBR-2 by the migration tool | -209.29 |   |   | WBR-2 shows 3,139.29 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 2,930.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20856:15, WBR-1:209685:1 |
| 3205-1005 | Corn | Osage Cuestas Feeders, Inc. | 10730.4 | 10015 | -715.36 | -2818.52 | Quantity overstated on WBR-2 by the migration tool | -715.36 |   |   | WBR-2 shows 10,730.36 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 10,015.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20772:13, WBR-1:618760:0 |
| 3205-1007 | Corn | Osage Cuestas Feeders, Inc. | 7825.18 | 7303.5 | -521.68 | -2055.42 | Quantity overstated on WBR-2 by the migration tool | -521.68 |   |   | WBR-2 shows 7,825.18 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 7,303.50 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20940:1, WBR-1:222160:1 |
| 3205-1009 | Milo | Osage Cuestas Feeders, Inc. | 8686.07 | 8107 | -579.07 | -2148.35 | Quantity overstated on WBR-2 by the migration tool | -579.07 |   |   | WBR-2 shows 8,686.07 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 8,107.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20940:29, WBR-1:261887:1 |
| 3205-1011 | Corn | Osage Cuestas Feeders, Inc. | 4411.07 | 4117 | -294.07 | -1158.64 | Quantity overstated on WBR-2 by the migration tool | -294.07 |   |   | WBR-2 shows 4,411.07 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 4,117.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21108:7, WBR-1:302804:1 |
| 3205-1019 | Milo | Osage Cuestas Feeders, Inc. | 3664.7 | 3420.39 | -244.31 | -906.39 | Quantity overstated on WBR-2 by the migration tool | -244.31 |   |   | WBR-2 shows 3,664.70 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 3,420.39 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21528:27, WBR-1:509133:1 |
| 3219-1001 | Milo | Haskett Brothers Farms LP | 11196.4 | 10450 | -746.43 | -2769.26 | Quantity overstated on WBR-2 by the migration tool | -746.43 |   |   | WBR-2 shows 11,196.43 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 10,450.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20604:3, WBR-1:48723:1 |
| 3219-1004 | Corn | Haskett Brothers Farms LP | 10457.1 | 9760 | -697.14 | -2746.73 | Quantity overstated on WBR-2 by the migration tool | -697.14 |   |   | WBR-2 shows 10,457.14 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 9,760.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20688:11, WBR-1:129168:1 |
| 3219-1007 | Corn | Haskett Brothers Farms LP | 8360.89 | 7803.5 | -557.39 | -2196.12 | Quantity overstated on WBR-2 by the migration tool | -557.39 |   |   | WBR-2 shows 8,360.89 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 7,803.50 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20772:15, WBR-1:175690:1 |
| 3219-1010 | Corn | Haskett Brothers Farms LP | 8360.89 | 7803.5 | -557.39 | -2196.12 | Quantity overstated on WBR-2 by the migration tool | -557.39 |   |   | WBR-2 shows 8,360.89 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 7,803.50 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21024:13, WBR-1:284669:1 |
| 3219-1013 | Corn | Haskett Brothers Farms LP | 23732.1 | 22150 | -1582.14 | -6233.63 | Quantity overstated on WBR-2 by the migration tool | -1582.14 |   |   | WBR-2 shows 23,732.14 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 22,150.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21108:19, WBR-1:330596:1 |
| 3219-1016 | Milo | Delaware Creek Farms LLC | 17100 | 0 | -17100 | -63441 | Quantity overstated on WBR-2 by the migration tool | -1140 | Hold in force | -15960 | WBR-2 shows 17,100.00 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). Hold for state examination placed by State grain warehouse examiner on July 8, 2026 at 1:11 p.m., in force at the … | Correct the ledger to 15,960.00 bu. Correct the quantity recorded on WBR-2. Do not count until released. Ask the borrower to have the hold cleared. Show the hold on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2; Bank (Lending); Registry (Engineering) to show the hold | WBR-2:21192:17, WBR-1:370756:1, WBR-1:901484:0 |
| 3219-1019 | Corn | Haskett Brothers Farms LP | 3661.07 | 3417 | -244.07 | -961.64 | Quantity overstated on WBR-2 by the migration tool | -244.07 |   |   | WBR-2 shows 3,661.07 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 3,417.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21612:1, WBR-1:510453:1 |
| 3219-1020 | Corn | Haskett Brothers Farms LP | 6257.55 | 5840.39 | -417.16 | -1643.61 | Quantity overstated on WBR-2 by the migration tool | -417.16 |   |   | WBR-2 shows 6,257.55 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 5,840.39 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21612:3, WBR-1:514858:1 |
| 3219-1023 | Milo | Haskett Brothers Farms LP | 9618.21 | 8977 | -641.21 | -2378.89 | Quantity overstated on WBR-2 by the migration tool | -641.21 |   |   | WBR-2 shows 9,618.21 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 8,977.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21696:11, WBR-1:567958:1 |
| 3264-1001 | Corn | Osage Cuestas Feeders, Inc. | 3986.12 | 3720.39 | -265.73 | -1046.98 | Quantity overstated on WBR-2 by the migration tool | -265.73 |   |   | WBR-2 shows 3,986.12 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 3,720.39 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20520:27, WBR-1:43863:1 |
| 3264-1018 | Corn | Osage Cuestas Feeders, Inc. | 2775.41 | 2590.39 | -185.02 | -728.98 | Quantity overstated on WBR-2 by the migration tool | -185.02 |   |   | WBR-2 shows 2,775.41 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 2,590.39 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21276:21, WBR-1:393570:1 |
| 3264-1019 | Corn | Rolling Prairie Ag Partners | 4118.04 | 3843.5 | -274.54 | -1081.69 | Quantity overstated on WBR-2 by the migration tool | -274.54 |   |   | WBR-2 shows 4,118.04 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 3,843.50 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21360:5, WBR-1:406058:1 |
| 3301-1013 | Milo | Twin Forks Grain Merchandising LLC | 12525 | 11690 | -835 | -3097.85 | Quantity overstated on WBR-2 by the migration tool | -835 |   |   | WBR-2 shows 12,525.00 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 11,690.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21108:25, WBR-1:336172:1 |
| 3301-1017 | Milo | Republican Valley Grain Cooperative | 7200 | 6720 | -480 | -1780.8 | Quantity overstated on WBR-2 by the migration tool | -480 |   |   | WBR-2 shows 7,200.00 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 6,720.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21444:23, WBR-1:475626:1 |
| 3328-1014 | Corn | Midland Divide Milling &amp; Feed | 10214.5 | 9533.5 | -680.96 | -2682.98 | Quantity overstated on WBR-2 by the migration tool | -680.96 |   |   | WBR-2 shows 10,214.46 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 9,533.50 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21108:27, WBR-1:336875:1 |
| 3328-1017 | Corn | Midland Divide Milling &amp; Feed | 5860.71 | 5470 | -390.71 | -1539.4 | Quantity overstated on WBR-2 by the migration tool | -390.71 |   |   | WBR-2 shows 5,860.71 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 5,470.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21444:3, WBR-1:445919:1 |
| 3386-1005 | Milo | Republican Valley Grain Cooperative | 4832.55 | 4510.39 | -322.16 | -1195.21 | Quantity overstated on WBR-2 by the migration tool | -322.16 |   |   | WBR-2 shows 4,832.55 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 4,510.39 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20772:25, WBR-1:182152:1 |
| 3386-1010 | Milo | Republican Valley Grain Cooperative | 11421.4 | 10660 | -761.43 | -2824.91 | Quantity overstated on WBR-2 by the migration tool | -761.43 |   |   | WBR-2 shows 11,421.43 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 10,660.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21444:15, WBR-1:457192:1 |
| 3412-1001 | Corn | Rolling Prairie Ag Partners | 9335.89 | 8713.5 | -622.39 | -2452.22 | Quantity overstated on WBR-2 by the migration tool | -622.39 |   |   | WBR-2 shows 9,335.89 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 8,713.50 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20520:1, WBR-1:8665:1 |
| 3412-1002 | Milo | Rolling Prairie Ag Partners | 3200.36 | 2987 | -213.36 | -791.57 | Quantity overstated on WBR-2 by the migration tool | -213.36 |   |   | WBR-2 shows 3,200.36 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 2,987.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20520:7, WBR-1:9220:1 |
| 3412-1003 | Milo | Delaware Creek Farms LLC | 8593.27 | 8020.39 | -572.88 | -2125.38 | Quantity overstated on WBR-2 by the migration tool | -572.88 |   |   | WBR-2 shows 8,593.27 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 8,020.39 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20520:21, WBR-1:42483:1 |
| 3412-1004 | Milo | Delaware Creek Farms LLC | 3835.71 | 3580 | -255.71 | -948.68 | Quantity overstated on WBR-2 by the migration tool | -255.71 |   |   | WBR-2 shows 3,835.71 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 3,580.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20520:23, WBR-1:42515:1 |
| 3412-1014 | Milo | Delaware Creek Farms LLC | 7414.29 | 6920 | -494.29 | -1833.82 | Quantity overstated on WBR-2 by the migration tool | -494.29 |   |   | WBR-2 shows 7,414.29 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of milo is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 6,920.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21276:7, WBR-1:383744:1 |
| 3412-1024 | Corn | Delaware Creek Farms LLC | 10629 | 9920.39 | -708.59 | -2791.84 | Quantity overstated on WBR-2 by the migration tool | -708.59 |   |   | WBR-2 shows 10,628.98 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 9,920.39 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21528:29, WBR-1:509986:1 |
| 3412-1028 | Corn | Rolling Prairie Ag Partners | 7446.43 | 6950 | -496.43 | -1955.93 | Quantity overstated on WBR-2 by the migration tool | -496.43 |   |   | WBR-2 shows 7,446.43 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 6,950.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21780:19, WBR-1:619124:1 |
| 3447-1005 | Corn | Midland Divide Milling &amp; Feed | 8335.71 | 7780 | -555.71 | -2189.5 | Quantity overstated on WBR-2 by the migration tool | -555.71 |   |   | WBR-2 shows 8,335.71 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 7,780.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:20940:27, WBR-1:261852:1 |
| 3447-1014 | Corn | Midland Divide Milling &amp; Feed | 4007.14 | 3740 | -267.14 | -1052.53 | Quantity overstated on WBR-2 by the migration tool | -267.14 |   |   | WBR-2 shows 4,007.14 bu because the Registry's migration tool converted bushels to pounds at 60 lb; the standard weight of corn is 56 lb. Removal does not change quantity (clause 5.1). | Correct the ledger to 3,740.00 bu. Correct the quantity recorded on WBR-2. | Bank (Collateral); Registry (Engineering) to correct WBR-2 | WBR-2:21612:9, WBR-1:526479:1 |
| 3301-1042 | HRW Wheat | Bazaar Land &amp; Cattle Company | 9460 | 0 | -9460 | -49002.8 | Received after the Measurement Time | -9460 |   |   | The transfer to the Bank was completed on July 31, 2026 at 5:52 p.m., after the Measurement Time of 5:00 p.m. | None for this statement; the receipt counts for later dates on which the Bank holds it. Apply the 5:00 p.m. test to the Ledger time when the ledger is made up. | Bank (Collateral) | WBR-2:370704:1 |
| 3412-1047 | HRW Wheat | Rolling Prairie Ag Partners | 10310 | 0 | -10310 | -53405.8 | Received after the Measurement Time | -10310 |   |   | The transfer to the Bank was completed on July 31, 2026 at 5:40 p.m., after the Measurement Time of 5:00 p.m. | None for this statement; the receipt counts for later dates on which the Bank holds it. Apply the 5:00 p.m. test to the Ledger time when the ledger is made up. | Bank (Collateral) | WBR-2:370560:0 |

… (15 more rows in the original file)

**Sheet: Recon totals**

| Ledger to statement, by cause and by borrower |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Totals of the two reconciliation sheets. A receipt with two causes is counted under each, and its bushels are split between them, so the causes add to more than the number of receipts. |   |   |   |   |   |   |
| Cause | June 30 receipts | June 30 bushels | July 31 receipts | July 31 bushels |   |   |
| Total of the Bank's ledger (rows listed) | 170 | 1,475,267.65 | 191 | 1,593,684.51 |   |   |
| Transfer announced on the message feed but never completed | 4 | -64940 | 4 | -64940 |   |   |
| Hundredths of a bushel read as pounds | 8 | -51914.4 | 0 | 0 |   |   |
| Hold in force | 2 | -18020 | 2 | -33440 |   |   |
| Warehouse licence suspended | 0 | 0 | 4 | -46030 |   |   |
| Received after the Measurement Time | 2 | -25330 | 2 | -19770 |   |   |
| Withdrawn from WBR-1, not yet on WBR-2 | 0 | 0 | 3 | 39950 |   |   |
| Returned to the borrower before the Measurement Time | 2 | -17780 | 2 | -17772.9 |   |   |
| Entered under another warehouse's licence number | 0 | 0 | 4 | 0 |   |   |
| One receipt entered twice on WBR-2 | 0 | 0 | 2 | -30454.3 |   |   |
| Quantity overstated on WBR-2 by the migration tool | 0 | 0 | 48 | -24694 |   |   |
| Receipt divided; original no longer outstanding | 1 | -15300 | 0 | 0 |   |   |
| Returned only after the Measurement Time | 0 | 0 | 1 | 9905 |   |   |
| Quantity amendment not taken up | 2 | -1025 | 1 | -2070 |   |   |
| Amendment taken up before it was effective | 1 | 655 | 0 | 0 |   |   |
| Listed under the wrong borrower | 1 | 0 | 1 | 0 |   |   |
| Receipts on which we differ; total difference | 23 | -193654 | 71 | -189316 |   |   |
| Eligible Bushels on the statement |   | 1,281,613.28 |   | 1,404,368.37 |   |   |
| Check: agrees with the Position sheets |   | agrees |   | agrees |   |   |
| Borrower, June 30, 2026 | Ledger rows | Ledger bushels | Coverage by ledger | Statement bushels | Difference, bushels | Coverage on statement |
| Saline County Producers Cooperative | 15 | 139572 | 1.3552 | 134878 | -4693.33 | 1.3115 |
| Haskett Brothers Farms LP | 18 | 158125 | 1.6565 | 142390 | -15735 | 1.4171 |
| Twin Forks Grain Merchandising LLC | 18 | 180720 | 1.8099 | 121973 | -58746.7 | 1.2194 |
| Osage Cuestas Feeders, Inc. | 16 | 113874 | 1.4499 | 113874 | 0 | 1.4499 |
| Rolling Prairie Ag Partners | 20 | 166040 | 1.4908 | 134239 | -31800.7 | 1.2356 |
| Delaware Creek Farms LLC | 12 | 100132 | 1.6266 | 89061.7 | -11070 | 1.4193 |
| Republican Valley Grain Cooperative | 20 | 148965 | 1.3716 | 139965 | -9000 | 1.3008 |
| Bazaar Land &amp; Cattle Company | 11 | 89381.3 | 1.3314 | 89381.3 | 0 | 1.3314 |
| Midland Divide Milling &amp; Feed | 15 | 125564 | 1.2879 | 122209 | -3355 | 1.3256 |
| Lone Elm Growers Association | 25 | 252896 | 1.668 | 193642 | -59253.7 | 1.2122 |
| Total | 170 | 1,475,267.65 |   | 1,281,613.28 | -193654 |   |
| Borrower, July 31, 2026 | Ledger rows | Ledger bushels | Coverage by ledger | Statement bushels | Difference, bushels | Coverage on statement |
| Saline County Producers Cooperative | 17 | 151232 | 1.4688 | 113872 | -37359.8 | 1.069 |
| Haskett Brothers Farms LP | 19 | 164253 | 1.3944 | 151229 | -13023.3 | 1.2221 |
| Twin Forks Grain Merchandising LLC | 17 | 167175 | 2.1507 | 110899 | -56276.2 | 1.417 |
| Osage Cuestas Feeders, Inc. | 17 | 119279 | 1.0807 | 145581 | 26301.9 | 1.4978 |
| Rolling Prairie Ag Partners | 24 | 195373 | 1.5169 | 171376 | -23996.7 | 1.4028 |
| Delaware Creek Farms LLC | 16 | 139984 | 1.4948 | 103372 | -36611.5 | 1.1055 |
| Republican Valley Grain Cooperative | 22 | 159926 | 1.7691 | 156585 | -3340.98 | 1.7384 |
| Bazaar Land &amp; Cattle Company | 16 | 123467 | 1.5979 | 113065 | -10401.5 | 1.451 |
| Midland Divide Milling &amp; Feed | 18 | 159644 | 1.3315 | 131966 | -27678.1 | 1.1381 |
| Lone Elm Growers Association | 25 | 213352 | 1.4364 | 206422 | -6930 | 1.368 |
| Total | 191 | 1,593,684.51 |   | 1,404,368.37 | -189316 |   |

**Sheet: Subsequent Entries**

| Subsequent Entries (clause 3.1) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Matters first recorded or posted after the Record Cut-off which, had they been in time, would have changed the statement. They do not alter it. |   |   |   |   |   |   |   |   |   |   |
| Measurement Date | Receipt | Borrower | Grain | Bushels on statement | Bushels with the entry | Change, bushels | Change in value | Matter | Recorded or posted (Central) | Ledger event |
| June 30, 2026 | 3118-1029 | Bazaar Land &amp; Cattle Company | HRW Wheat | 15150 | 10020 | -5130 | -27240.3 | Quantity amended, effective 2026-06-28 12:00 | 2026-07-06 09:00 | WBR-1:888962:0 |
| June 30, 2026 | 3301-1012 | Bazaar Land &amp; Cattle Company | Corn | 16400 | 9850 | -6550 | -26724 | Quantity amended, effective 2026-06-29 14:30 | 2026-07-03 15:10 | WBR-1:873160:0 |
| June 30, 2026 | 3142-1008 | Haskett Brothers Farms LP | Milo | 11230 | 10905 | -325 | -1231.75 | Quantity amended, effective 2026-06-20 12:00 | 2026-07-28 10:35 | WBR-2:313620:0 |
| Total, June 30, 2026 |   |   |   | 42780 | 30775 | -12005 | -55196.1 |   |   |   |
| July 31, 2026 | 3177-1036 | Lone Elm Growers Association | HRW Wheat | 13330 | 10240 | -3090 | -16006.2 | Quantity amended, effective 2026-07-22 13:00 | 2026-08-05 12:40 | WBR-2:453360:0 |
| July 31, 2026 | 3386-1004 | Republican Valley Grain Cooperative | HRW Wheat | 9640 | 0 | -9640 | -49935.2 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1005 | Republican Valley Grain Cooperative | Milo | 4510.39 | 0 | -4510.39 | -16733.5 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1007 | Republican Valley Grain Cooperative | HRW Wheat | 3720.4 | 0 | -3720.4 | -19271.7 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1010 | Republican Valley Grain Cooperative | Milo | 10660 | 0 | -10660 | -39548.6 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1014 | Republican Valley Grain Cooperative | HRW Wheat | 8120 | 0 | -8120 | -42061.6 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1017 | Republican Valley Grain Cooperative | Milo | 9460 | 0 | -9460 | -35096.6 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1020 | Republican Valley Grain Cooperative | Milo | 10503.5 | 0 | -10503.5 | -38968 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1021 | Republican Valley Grain Cooperative | HRW Wheat | 5877 | 0 | -5877 | -30442.9 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1022 | Republican Valley Grain Cooperative | HRW Wheat | 13890 | 0 | -13890 | -71950.2 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1023 | Republican Valley Grain Cooperative | Corn | 2720 | 0 | -2720 | -10716.8 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1024 | Republican Valley Grain Cooperative | HRW Wheat | 11930 | 0 | -11930 | -61797.4 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1025 | Republican Valley Grain Cooperative | HRW Wheat | 1703.5 | 0 | -1703.5 | -8824.13 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1026 | Republican Valley Grain Cooperative | HRW Wheat | 7700 | 0 | -7700 | -39886 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3386-1029 | Republican Valley Grain Cooperative | HRW Wheat | 6390 | 0 | -6390 | -33100.2 | Warehouse licence suspended, effective 2026-07-29 (entry 16, KS-2026-0293) | 2026-08-07 10:45 | licence record |
| July 31, 2026 | 3412-1010 | Rolling Prairie Ag Partners | Soybeans | 9420 | 8190 | -1230 | -12140.1 | Quantity amended, effective 2026-07-27 15:00 | 2026-08-06 09:25 | WBR-2:468300:0 |
| Total, July 31, 2026 |   |   |   | 129575 | 18430 | -111145 | -526479 |   |   |   |
| Coverage if the Subsequent Entries are taken in (for information; not the statement) |   |   |   |   |   |   |   |   |   |   |
| Measurement Date |   | Borrower |   | Coverage on statement | Coverage with entries |   | Over or (short) with entries |   |   |   |
| June 30, 2026 |   | Haskett Brothers Farms LP |   | 1.4171 | 1.4141 |   | 68750.1 |   |   |   |
| June 30, 2026 |   | Bazaar Land &amp; Cattle Company |   | 1.3314 | 1.1555 |   | -28988 |   |   |   |
| July 31, 2026 |   | Rolling Prairie Ag Partners |   | 1.4028 | 1.3895 |   | 127847 |   |   |   |
| July 31, 2026 |   | Republican Valley Grain Cooperative |   | 1.7384 | 0.5215 |   | -298314 |   |   |   |
| July 31, 2026 |   | Lone Elm Growers Association |   | 1.368 | 1.352 |   | 101945 |   |   |   |

**Sheet: Other matters**

| Other matters on receipts the Bank holds, at the extracts of August 10, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Receipts the Bank should look into or that the Registry has to put right. None of these changes a statement by itself. |   |   |   |   |   |   |
| 1. Elevator stock records give reason to doubt the grain (clause 4.2) |   |   |   |   |   |   |
| Receipt | Borrower | Grain | Bushels on Ledger | Bushels in store | Bushels in doubt | What the stock record shows |
| 3177-1034 | Lone Elm Growers Association | HRW Wheat | 12240 | 0 | 12240 | Prairie Junction Terminal shows the grain loaded out on 07/22/2026, ticket LO-3177-5518. The receipt is still outstanding in the Bank's hands and no cancellation is on the Ledger. |
| 3301-1013 | Twin Forks Grain Merchandising LLC | Milo | 11690 | 0 | 11690 | Walnut Bend Storage Inc. shows the grain loaded out on 07/27/2026, ticket LO-3301-4402. The receipt is still outstanding in the Bank's hands and no cancellation is on the Ledger. |
| 3118-1033 | Bazaar Land &amp; Cattle Company | HRW Wheat | 13060 | 11989.1 | 1070.92 | Little Arkansas Grain Company shows 11,989.08 bu in store (record changed 07/16/2026 09:12) against 13,060.00 bu on the receipt. No amendment is on the Ledger. |
| 2. Holds in force that WBR-2 does not show |   |   |   |   |   |   |
| Receipt | Borrower | Grain | Bushels |   |   | Hold |
| 3219-1016 | Delaware Creek Farms LLC | Milo | 15960 |   |   | State examination: placed 2026-07-08 13:11 by State grain warehouse examiner. Not released. WBR-2 does not show the hold; it continues under clause 5.1. |
| 3412-1035 | Delaware Creek Farms LLC | HRW Wheat | 17480 |   |   | Grade appeal: placed 2026-07-07 10:42 by Wakarusa Bins LLC. Not released. WBR-2 does not show the hold; it continues under clause 5.1. |
| 3. Receipt not yet recorded on WBR-2 |   |   |   |   |   |   |
| Receipt | Borrower | Grain | Bushels |   |   | State |
| 3264-1027 | Osage Cuestas Feeders, Inc. | Soybeans | 11350 |   |   | Withdrawn from WBR-1 2026-07-11 10:38; no entry on WBR-2 by August 10. Outstanding in the Bank's hands under clause 5.2. |
| 4. Receipts in the Bank's Trust Services account |   |   |   |   |   |   |
| Receipt | Held for | Grain | Bushels |   |   | State |
| 3118-1008 | Held for others (Trust Services) | HRW Wheat | 6200 |   |   | Held since 2026-04-08. Not held as secured party, so not collateral under clause 2.1(a). Transferor withheld (clause 6.2). |
| 3264-1017 | Held for others (Trust Services) | Soybeans | 7850 |   |   | Held since 2026-04-17. Not held as secured party, so not collateral under clause 2.1(a). Transferor withheld (clause 6.2). |
| 3301-1028 | Held for others (Trust Services) | HRW Wheat | 9940 |   |   | Held since 2026-06-18. Not held as secured party, so not collateral under clause 2.1(a). Transferor withheld (clause 6.2). |
| 3447-1017 | Held for others (Trust Services) | Soybeans | 5360 |   |   | Held since 2026-06-03. Not held as secured party, so not collateral under clause 2.1(a). Transferor withheld (clause 6.2). |
| 5. Quantity still overstated on WBR-2 by the migration tool (49 receipts now held) |   |   |   |   |   |   |
| Receipt | Borrower | Grain | Right bushels | Bushels shown on WBR-2 | Overstated by | Correction the Registry has to make |
| 3118-1001 | Bazaar Land &amp; Cattle Company | Milo | 2270.39 | 2432.55 | 162.16 | WBR-2 records 136,223 lb; the right figure is 127,142 lb. |
| 3118-1006 | Bazaar Land &amp; Cattle Company | Corn | 7210 | 7725 | 515 | WBR-2 records 432,600 lb; the right figure is 403,760 lb. |
| 3118-1015 | Bazaar Land &amp; Cattle Company | Milo | 3700.39 | 3964.7 | 264.31 | WBR-2 records 222,023 lb; the right figure is 207,222 lb. |
| 3219-1016 | Delaware Creek Farms LLC | Milo | 15960 | 17100 | 1140 | WBR-2 records 957,600 lb; the right figure is 893,760 lb. |
| 3412-1003 | Delaware Creek Farms LLC | Milo | 8020.39 | 8593.27 | 572.88 | WBR-2 records 481,223 lb; the right figure is 449,142 lb. |
| 3412-1004 | Delaware Creek Farms LLC | Milo | 3580 | 3835.71 | 255.71 | WBR-2 records 214,800 lb; the right figure is 200,480 lb. |
| 3412-1014 | Delaware Creek Farms LLC | Milo | 6920 | 7414.29 | 494.29 | WBR-2 records 415,200 lb; the right figure is 387,520 lb. |
| 3412-1024 | Delaware Creek Farms LLC | Corn | 9920.39 | 10629 | 708.59 | WBR-2 records 595,223 lb; the right figure is 555,542 lb. |
| 3142-1001 | Haskett Brothers Farms LP | Corn | 7110.39 | 7618.27 | 507.88 | WBR-2 records 426,623 lb; the right figure is 398,182 lb. |
| 3142-1002 | Haskett Brothers Farms LP | Corn | 4060.39 | 4350.41 | 290.02 | WBR-2 records 243,623 lb; the right figure is 227,382 lb. |
| 3142-1035 | Haskett Brothers Farms LP | Corn | 11304 | 12111.4 | 807.43 | WBR-2 records 678,240 lb; the right figure is 633,024 lb. |
| 3219-1001 | Haskett Brothers Farms LP | Milo | 10450 | 11196.4 | 746.43 | WBR-2 records 627,000 lb; the right figure is 585,200 lb. |
| 3219-1004 | Haskett Brothers Farms LP | Corn | 9760 | 10457.1 | 697.14 | WBR-2 records 585,600 lb; the right figure is 546,560 lb. |
| 3219-1007 | Haskett Brothers Farms LP | Corn | 7803.5 | 8360.89 | 557.39 | WBR-2 records 468,210 lb; the right figure is 436,996 lb. |
| 3219-1010 | Haskett Brothers Farms LP | Corn | 7803.5 | 8360.89 | 557.39 | WBR-2 records 468,210 lb; the right figure is 436,996 lb. |
| 3219-1013 | Haskett Brothers Farms LP | Corn | 22150 | 23732.1 | 1582.14 | WBR-2 records 1,329,000 lb; the right figure is 1,240,400 lb. |
| 3219-1019 | Haskett Brothers Farms LP | Corn | 3417 | 3661.07 | 244.07 | WBR-2 records 205,020 lb; the right figure is 191,352 lb. |
| 3219-1020 | Haskett Brothers Farms LP | Corn | 5840.39 | 6257.55 | 417.16 | WBR-2 records 350,423 lb; the right figure is 327,062 lb. |
| 3219-1023 | Haskett Brothers Farms LP | Milo | 8977 | 9618.21 | 641.21 | WBR-2 records 538,620 lb; the right figure is 502,712 lb. |
| 3328-1013 | Midland Divide Milling &amp; Feed | Corn | 18260 | 19564.3 | 1304.29 | WBR-2 records 1,095,600 lb; the right figure is 1,022,560 lb. |
| 3328-1014 | Midland Divide Milling &amp; Feed | Corn | 9533.5 | 10214.5 | 680.96 | WBR-2 records 572,010 lb; the right figure is 533,876 lb. |
| 3328-1017 | Midland Divide Milling &amp; Feed | Corn | 5470 | 5860.71 | 390.71 | WBR-2 records 328,200 lb; the right figure is 306,320 lb. |
| 3447-1005 | Midland Divide Milling &amp; Feed | Corn | 7780 | 8335.71 | 555.71 | WBR-2 records 466,800 lb; the right figure is 435,680 lb. |
| 3447-1014 | Midland Divide Milling &amp; Feed | Corn | 3740 | 4007.14 | 267.14 | WBR-2 records 224,400 lb; the right figure is 209,440 lb. |
| 3205-1005 | Osage Cuestas Feeders, Inc. | Corn | 10015 | 10730.4 | 715.36 | WBR-2 records 600,900 lb; the right figure is 560,840 lb. |
| 3205-1007 | Osage Cuestas Feeders, Inc. | Corn | 7303.5 | 7825.18 | 521.68 | WBR-2 records 438,210 lb; the right figure is 408,996 lb. |
| 3205-1009 | Osage Cuestas Feeders, Inc. | Milo | 8107 | 8686.07 | 579.07 | WBR-2 records 486,420 lb; the right figure is 453,992 lb. |
| 3205-1011 | Osage Cuestas Feeders, Inc. | Corn | 4117 | 4411.07 | 294.07 | WBR-2 records 247,020 lb; the right figure is 230,552 lb. |
| 3205-1019 | Osage Cuestas Feeders, Inc. | Milo | 3420.39 | 3664.7 | 244.31 | WBR-2 records 205,223 lb; the right figure is 191,542 lb. |
| 3264-1001 | Osage Cuestas Feeders, Inc. | Corn | 3720.39 | 3986.13 | 265.74 | WBR-2 records 223,223 lb; the right figure is 208,342 lb. |
| 3264-1007 | Osage Cuestas Feeders, Inc. | Corn | 14880 | 15942.9 | 1062.86 | WBR-2 records 892,800 lb; the right figure is 833,280 lb. |
| 3264-1018 | Osage Cuestas Feeders, Inc. | Corn | 2590.39 | 2775.41 | 185.02 | WBR-2 records 155,423 lb; the right figure is 145,062 lb. |
| 3142-1011 | Republican Valley Grain Cooperative | Corn | 3920 | 4200 | 280 | WBR-2 records 235,200 lb; the right figure is 219,520 lb. |
| 3142-1014 | Republican Valley Grain Cooperative | Milo | 7123.5 | 7632.32 | 508.82 | WBR-2 records 427,410 lb; the right figure is 398,916 lb. |
| 3142-1015 | Republican Valley Grain Cooperative | Milo | 7940 | 8507.14 | 567.14 | WBR-2 records 476,400 lb; the right figure is 444,640 lb. |
| 3142-1019 | Republican Valley Grain Cooperative | Corn | 5900 | 6321.43 | 421.43 | WBR-2 records 354,000 lb; the right figure is 330,400 lb. |
| 3301-1017 | Republican Valley Grain Cooperative | Milo | 6720 | 7200 | 480 | WBR-2 records 403,200 lb; the right figure is 376,320 lb. |
| 3386-1005 | Republican Valley Grain Cooperative | Milo | 4510.39 | 4832.55 | 322.16 | WBR-2 records 270,623 lb; the right figure is 252,582 lb. |

… (12 more rows in the original file)

**Sheet: After July 31**

| Where each borrower stood after July 31 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| For information only: this is not a statement. Eligible Bushels are taken from v\_position\_grain for August 9, 2026, the last full day in the extracts, which counts every matter recorded by August 10. They are valued at July 31 prices against July 31 principal, because later ones have not been … |   |   |   |   |   |   |   |
| Borrower | Eligible bushels, July 31 | Eligible bushels, August 9 | Value at July 31 prices | Principal, July 31 | Required Coverage (125%) | Coverage | Over, or (short) |
| Saline County Producers Cooperative | 113872 | 110337 | 572530 | 552700 | 690875 | 1.0359 | -118345 |
| Haskett Brothers Farms LP | 151229 | 151229 | 613021 | 501600 | 627000 | 1.2221 | -13978.6 |
| Twin Forks Grain Merchandising LLC | 110899 | 122476 | 577039 | 364900 | 456125 | 1.5814 | 120914 |
| Osage Cuestas Feeders, Inc. | 145581 | 145581 | 906749 | 605400 | 756750 | 1.4978 | 149999 |
| Rolling Prairie Ag Partners | 171376 | 180456 | 1,326,502.43 | 916200 | 1145250 | 1.4478 | 181252 |
| Delaware Creek Farms LLC | 103372 | 102372 | 453922 | 415300 | 519125 | 1.093 | -65203.1 |
| Republican Valley Grain Cooperative | 156585 | 52590.9 | 228222 | 409500 | 511875 | 0.5573 | -283653 |
| Bazaar Land &amp; Cattle Company | 113065 | 122525 | 568769 | 358200 | 447750 | 1.5879 | 121019 |
| Midland Divide Milling &amp; Feed | 131966 | 132676 | 816976 | 714600 | 893250 | 1.1433 | -76274 |
| Lone Elm Growers Association | 206422 | 207122 | 1,371,452.67 | 999900 | 1249875 | 1.3716 | 121578 |
| Total | 1,404,368.37 | 1,327,365.98 | 7,435,184.44 | 5838300 | 7297875 |   |   |
| Receipts received and returned after 5:00 p.m. on July 31 |   |   |   |   |   |   |   |
| Borrower | Receipt | Grain | Bushels | Received or returned | Time (Central) |   | Ledger event |
| Bazaar Land &amp; Cattle Company | 3301-1042 | HRW Wheat | 9460 | Received | 2026-07-31 17:52 |   | WBR-2:370704:1 |
| Delaware Creek Farms LLC | 3412-1032 | HRW Wheat | 5620.4 | Returned | 2026-08-04 13:18 |   | WBR-2:436541:0 |
| Delaware Creek Farms LLC | 3219-1036 | HRW Wheat | 4620.4 | Received | 2026-08-07 10:13 |   | WBR-2:486166:0 |
| Lone Elm Growers Association | 3447-1030 | HRW Wheat | 3790 | Received | 2026-08-01 15:10 |   | WBR-2:386051:1 |
| Midland Divide Milling &amp; Feed | 3447-1028 | HRW Wheat | 5900.4 | Returned | 2026-08-03 10:15 |   | WBR-2:417060:0 |
| Midland Divide Milling &amp; Feed | 3447-1031 | HRW Wheat | 6610 | Received | 2026-08-03 14:00 |   | WBR-2:419769:1 |
| Republican Valley Grain Cooperative | 3142-1038 | HRW Wheat | 2830.4 | Received | 2026-08-03 08:33 |   | WBR-2:415842:0 |
| Rolling Prairie Ag Partners | 3412-1047 | HRW Wheat | 10310 | Received | 2026-07-31 17:40 |   | WBR-2:370560:0 |
| Saline County Producers Cooperative | 3177-1038 | HRW Wheat | 9905 | Returned | 2026-07-31 18:10 |   | WBR-2:370920:0 |
| Saline County Producers Cooperative | 3118-1041 | HRW Wheat | 6370.4 | Received | 2026-08-07 11:18 |   | WBR-2:486947:1 |
| Twin Forks Grain Merchandising LLC | 3301-1043 | HRW Wheat | 11577 | Received | 2026-08-07 10:12 |   | WBR-2:486144:1 |

**Sheet: Receipts 06-30**

| Receipts held by the Bank at 5:00 p.m. Central, June 30, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every receipt of which the Bank was Holder of Record. Event references are network:block:log index; look them up in ledger\_event in the repository. "Pledge" is the transfer from the borrower; "holder" is the transfer into the account in which the Bank held the receipt. |   |   |   |   |   |   |   |   |   |   |   |   |
| Receipt | Borrower | Grain | Grade | Bushels on receipt | Eligible | Reason not eligible | Eligible bushels | Pledge event | Holder event | Quantity event | Hold event | Licence entry |
| 3118-1006 | Bazaar Land &amp; Cattle Company | Corn | 3 | 7210 | YES |   | 7210 | WBR-1:215200:0 | WBR-1:215200:0 | WBR-1:203660:1 |   | 1 |
| 3301-1012 | Bazaar Land &amp; Cattle Company | Corn | 2 | 16400 | YES |   | 16400 | WBR-1:308040:1 | WBR-1:308040:1 | WBR-1:290204:1 |   | 7 |
| 3301-1023 | Bazaar Land &amp; Cattle Company | Corn | 2 | 9370 | YES |   | 9370 | WBR-1:665769:0 | WBR-1:665769:0 | WBR-1:637141:1 |   | 7 |
| 3118-1023 | Bazaar Land &amp; Cattle Company | HRW Wheat | 3 | 4727 | YES |   | 4727 | WBR-1:654528:0 | WBR-1:654528:0 | WBR-1:636589:1 |   | 1 |
| 3118-1029 | Bazaar Land &amp; Cattle Company | HRW Wheat | 1 | 15150 | YES |   | 15150 | WBR-1:751140:1 | WBR-1:751140:1 | WBR-1:733584:1 |   | 1 |
| 3118-1033 | Bazaar Land &amp; Cattle Company | HRW Wheat | 1 | 13060 | YES |   | 13060 | WBR-1:809440:1 | WBR-1:809440:1 | WBR-1:785328:1 |   | 1 |

… (the rest is in the original file)
