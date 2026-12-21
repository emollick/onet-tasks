# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ITS-STD-014\_Logging\_rev4.docx

[Open the file](inputs/ITS-STD-014_Logging_rev4.docx) · Word document, 40 KB

| **Standard**   | ITS-STD-014, revision 4                                                                           |
|----------------|---------------------------------------------------------------------------------------------------|
| **Effective**  | March 2, 2026                                                                                     |
| **Owner**      | Ingrid Franklin, Enterprise Architecture                                                          |
| **Approved**   | Daniel Harrison, Security Operations                                                              |
| **Applies to** | Every in-house service in production at Coalsmouth Chemical Corporation, its plants and terminals |

#### 1. Output

- Write log records to standard output. The cluster collector forwards them to Splunk. Services do not write log files or talk to Splunk themselves.

- One JSON object per line, UTF-8, no line longer than 16 KB. Line breaks inside values are escaped.

- Nothing else goes to standard output or standard error. That includes banners, library loggers and the traceback of an unhandled exception.

#### 2. Fields on every record

| **Field**      | **Content**                                                                                     |
|----------------|-------------------------------------------------------------------------------------------------|
| timestamp      | When it happened. UTC, RFC 3339, milliseconds, ending in Z: 2026-03-02T14:05:09.318Z            |
| level          | DEBUG, INFO, WARN or ERROR. See section 4                                                       |
| service        | Service name as registered, for example custody-relay                                           |
| version        | Version of the running code                                                                     |
| env            | dev, test or prod                                                                               |
| instance       | Host or pod name                                                                                |
| event          | Event name. See section 3                                                                       |
| log_type       | ops or audit. See section 9                                                                     |
| message        | Short fixed sentence for a human reader. Values belong in their own fields, not in the sentence |
| correlation_id | On every record about one message, request or job. See section 5                                |

Other fields are up to the service. Names are snake_case, a field keeps one name and one type in all events, and a number with a unit carries it in the name (duration_ms, backlog_bytes). Leave a field out when there is no value; do not send null or an empty string. Hashes and addresses are strings with 0x.

#### 3. Event names

Every kind of record has a fixed name in the form service.object.what_happened, lower case. Hyphens in the service name become underscores: the service tank-gauge writes tank_gauge.reading.received. Searches, dashboards and alerts are built on the name and break when it changes, so a name that has been released is not reused for something else.

#### 4. Levels

| **Level** | **Use**                                                                               |
|-----------|---------------------------------------------------------------------------------------|
| ERROR     | Work was lost or cannot go on, and a person has to do something                       |
| WARN      | Something went wrong and was handled, or was refused, and nobody has to act right now |
| INFO      | Normal business progress and outcomes, start, stop, heartbeat                         |
| DEBUG     | Detail for a developer. Off in production                                             |

The level comes from the environment variable LOG_LEVEL, default INFO. A value that is not recognized means INFO. Section 7 applies at every level, DEBUG included.

#### 5. Correlation

- Use the identifier the upstream system sent. If there is none, make a UUID when the work arrives.

- Carry it through to the end, including work that is set aside and picked up later, or after a restart.

- Send it on outbound HTTP calls made for that work, in the header X-Correlation-ID.

#### 6. What has to be logged

- Start and stop, with version and the settings in effect. Secrets are left out or shown as set / not set.

- Arrival of each unit of work, and one final outcome for each, whichever way it ended. The outcome has the time from arrival in duration_ms.

- Work set aside to be finished later.

- Failed calls to other systems, with the system, the operation, the attempt number, the error and how long the call took.

- A dependency becoming unavailable and becoming available again.

- A heartbeat at least every 5 minutes with the figures that show whether the service is keeping up.

#### 7. What is never logged

- Passwords, tokens, API keys, private keys, seed phrases, signed but unsent transactions, and Authorization headers.

- Personal data: names, badge numbers, phone numbers, addresses, and free text that may hold them.

- Anything classified Restricted. For rail and barge movements this includes location, commodity, load status and seal numbers.

- Whole request or message bodies. Pick the fields you need.

Masking part of a value is not enough. Error texts count: a validation message or library exception that quotes a value has to be reworded or cleaned. Name the field and the rule that failed.

#### 8. Errors and repeats

- An exception is one record, with error_type, error_message and, where the cause is not obvious, the traceback as a single string in stack.

- An exception that is caught and passed over still gets a record.

- A condition that repeats is logged when it starts, at most once a minute while it lasts, and when it ends. Polling and waiting loops log at DEBUG only.

- Logging never stops or changes the work. If a record cannot be written, the service carries on.

#### 9. Log type and retention

| **log_type** | **Use**                                                               | **Kept**                  |
|--------------|-----------------------------------------------------------------------|---------------------------|
| audit        | The record that a business transaction was completed, refused or lost | 7 years, write-once index |
| ops          | Everything else                                                       | 30 days                   |

#### 10. Event register

Each service has an event register, an Excel workbook with one row for each event name. Security Operations builds the Splunk parsing and the alerts from it, so it must match what the code writes. Send it with the release. Columns:

| **Column**      | **Content**                                                       |
|-----------------|-------------------------------------------------------------------|
| Event           | Name as in the event field                                        |
| Level           | Level it is written at                                            |
| Log type        | ops or audit                                                      |
| When            | What has just happened when this is written                       |
| Fields          | Fields beyond those in section 2, with type                       |
| Alert           | None, Ticket (same working day) or Page (on call, any hour)       |
| Alert condition | What sets the alert off, as Splunk would count it. Blank for None |
| First action    | What the person who gets the alert does first. Blank for None     |

#### Revision history

| **Rev** | **Date**     | **Change**                                                                              |
|---------|--------------|-----------------------------------------------------------------------------------------|
| 1       | June 2019    | First issue                                                                             |
| 2       | October 2021 | JSON required                                                                           |
| 3       | May 2024     | Splunk replaces syslog relay; log_type added                                            |
| 4       | March 2026   | Correlation header; event register in Excel; transport security data added to section 7 |

## custody-relay/README.md

[Open the file](inputs/custody-relay/README.md) · text, 4 KB

# custody-relay

Takes rail car handoff messages and records them on the CustodyLedger contract
on the RailTrace network (Besu, QBFT, 2 s blocks, zero gas price). One instance,
in a container on the Charleston cluster. Image is `python:3.13-slim` and
standard library only; a new package needs an image request, which is about
two weeks, so we don't.

Parties: CCBL Belle Works, CCIN Institute Works, GNRR Gauley & New River
Railroad, OVMD Ohio Valley Midland, PTPL Point Pleasant Liquid Terminal,
MRSL Marmet Rail Services, HWTS Huntington Water Treatment Supply. GNRR and
OVMD also run relays of their own against the same contract.

## What happens to a message

One JSON object per line is appended to the inbox file by the MFT job. For each:

1. Parse and validate. Anything malformed goes to the dead letter file, `invalid`.
2. If the `handoff_ref` is already `confirmed` or `pending`, skip it. The
   railroads resend a lot. A `reverted` or `dead` one may be sent again.
3. Dry run with `eth_estimateGas`. If the contract says no, status `reverted`
   and we stop. The sending party has to fix it and resend, usually under the same ref.
4. Get a nonce, send through Web3signer, retry on failure. If the signer never
   takes it: dead letter, `signer`.
5. Poll for the receipt. Status 1 is `confirmed`, status 0 is `reverted` (Besu
   runs with `--revert-reason-enabled`, so the receipt has `revertReason`).
   QBFT blocks are final, so there are no confirmations to count.
6. No receipt in time: `pending`. The sweep looks again every health interval
   and after `MAX_SWEEPS` gives up: dead letter, `no receipt`.

Anything unexpected: dead letter, `error`. Support replays the dead letter file by hand.

## Message fields

| Field | Notes | Classification |
|---|---|---|
| message_id | Set by SAP and the EDI gateway. The terminal app (source `TERMINAL`) doesn't send one | Internal |
| source | SAP, EDI, TERMINAL | Internal |
| handoff_ref | Unique per handoff, our key and the contract's | Internal |
| waybill, car_id | | Internal |
| event_type, from_party, to_party, occurred_at | | Internal |
| location | 9 digit SPLC of where the car is | Restricted, transport security |
| un_number, load_status, seal_numbers | | Restricted, transport security |
| handler_name, handler_badge, handler_phone | Person who signed for the car | Personal |
| remarks | Free text, people type anything | treat as Personal |

Transaction hashes, block numbers, contract and relay addresses are Internal.
`docHash` on chain is SHA-256 over the message as it arrived, so don't add to or
change the message before `encode()`.

Hold codes on the contract: 1 inspection, 2 customer dispute, 3 regulatory.

## Settings

Environment variables, all with defaults at the top of `relay.py`.

| | Production | |
|---|---|---|
| NODE_URL, SIGNER_URL, SIGNER_TOKEN | from the vault | signer wants a bearer token |
| RELAY_ENV | prod | dev, test or prod |
| RECEIPT_TIMEOUT / RECEIPT_POLL | 30 / 1 | seconds |
| SIGNER_TRIES / SIGNER_BACKOFF | 4 / 2 | backoff doubles |
| HEALTH_EVERY | 60 | health check and sweep |
| STALL_AFTER | 20 | seconds without a new block |
| MAX_SWEEPS | 10 | |

Whatever is written to stdout or stderr is picked up by the cluster's log
collector and lands in Splunk.

## Running it on a laptop

    python devnode.py &
    rm -f state.db deadletter.jsonl
    SIGNER_TOKEN=dev-token RECEIPT_TIMEOUT=2.5 RECEIPT_POLL=0.1 SIGNER_BACKOFF=0.1 \
    HEALTH_EVERY=1 STALL_AFTER=2 MAX_SWEEPS=4 \
    python relay.py --inbox sample_handoffs.jsonl --once

About 20 seconds for the 40 lines. Restart `devnode.py` for each fresh run, it
holds the ledger in memory. The sample is made up in the shape of 8 September's traffic
and includes most of what goes wrong in real life.

## custody-relay/chain.py

[Open the file](inputs/custody-relay/chain.py) · Python code, 4 KB

```
"""JSON-RPC access and ABI encoding for the CustodyLedger contract.

Besu 24.x, QBFT, 2 s blocks, zero gas price. Signing is done by Web3signer,
which takes eth_sendTransaction, signs with the relay key in the vault and
forwards to Besu. This process never holds a private key.
"""
import json
import urllib.error
import urllib.request

# from CustodyLedger.json, build 2026-03-11
SEL_RECORD_HANDOFF = "0x70b0017c"  # recordHandoff(bytes32,bytes32,uint8,bytes32,bytes32,bytes32,uint64)
TOPIC_HANDOFF_RECORDED = (
    # HandoffRecorded(bytes32 indexed handoffRef, bytes32 indexed carId, uint256 ledgerSeq, address recordedBy)
    "0x6cb20e784579d2c74ea875eb7546d0d12e3b231c7902fb42a664b8c1480bae4d"
)
# Custom errors the contract can revert with. Nobody decodes these yet, they
# just get printed as hex.
#   0x4a432741  NotCurrentCustodian(bytes32 carId, bytes32 currentCustodian)
#   0x3619c041  HandoffAlreadyRecorded(bytes32 handoffRef)
#   0x3cb78b92  OccurredBeforeLast(uint64 lastOccurredAt, uint64 givenOccurredAt)
#   0x2b80b566  UnknownParty(bytes32 party)
#   0xe91f58a1  CarOnHold(bytes32 carId, uint8 holdCode)
#   0x08c379a0  Error(string)      <- plain require(), e.g. "Pausable: paused"

EVENT_TYPES = {"INTERCHANGE": 1, "PLANT_RELEASE": 2, "PLANT_RECEIPT": 3,
               "STORAGE_IN": 4, "STORAGE_OUT": 5}


class RpcError(Exception):
    """Either an HTTP level failure (code None) or a JSON-RPC error object."""

    def __init__(self, text, code=None, data=None, http_status=None):
        super().__init__(text)
        self.code = code
        self.data = data
        self.http_status = http_status


class Rpc:
    def __init__(self, url, token=None, timeout=5.0):
        self.url = url
        self.token = token
        self.timeout = timeout
        self._id = 0

    def call(self, method, *params):
        self._id += 1
        payload = {"jsonrpc": "2.0", "id": self._id, "method": method,
                   "params": list(params)}
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = "Bearer " + self.token
        req = urllib.request.Request(
            self.url, data=json.dumps(payload).encode(), headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                body = json.loads(resp.read())
        except urllib.error.HTTPError as e:
            print("RPC FAIL", self.url, headers, payload, flush=True)
            raise RpcError(f"{method} HTTP {e.code}", http_status=e.code)
        except (urllib.error.URLError, TimeoutError) as e:
            print("RPC FAIL", self.url, headers, payload, flush=True)
            raise RpcError(f"{method} {e}")
        if body.get("error"):
            err = body["error"]
            raise RpcError(f"{method}: {err.get('message')}",
                           code=err.get("code"), data=err.get("data"))
        return body.get("result")


def b32(text):
    """ASCII, right padded to 32 bytes, the way the contract stores refs."""
    raw = text.encode("ascii")
    if len(raw) > 32:
        raise ValueError("too long for bytes32")
    return raw.hex().ljust(64, "0")


def uint(n):
    return format(n, "064x")


def encode_record_handoff(ref, car, event_type, from_party, to_party,
                          doc_hash, occurred_epoch):
    return (SEL_RECORD_HANDOFF + b32(ref) + b32(car)
            + uint(EVENT_TYPES[event_type]) + b32(from_party) + b32(to_party)
            + doc_hash + uint(occurred_epoch))


def ledger_seq(receipt):
    """ledgerSeq from the HandoffRecorded event, or None if it isn't there."""
    for entry in receipt.get("logs", []):
        if entry["topics"][0] == TOPIC_HANDOFF_RECORDED:
            return int(entry["data"][2:66], 16)
    return None
```

## custody-relay/devnode.py

[Open the file](inputs/custody-relay/devnode.py) · Python code, 7 KB

```
#!/usr/bin/env python3
"""Stand-in for Besu + Web3signer on a laptop. Not deployed anywhere.

    python devnode.py            listens on 127.0.0.1:8545, Ctrl-C to stop

/node answers like Besu, /signer like Web3signer. It keeps the CustodyLedger
rules in memory, makes a block every 0.25 s and misbehaves on purpose for a few
refs in sample_handoffs.jsonl (tables below) so you can see the unhappy paths.
Each request gets an access line on stderr like the ones from the proxy in
front of the real nodes: path, method, status, X-Correlation-ID (- if none).
All state is lost on exit, so restart it whenever you delete state.db.
"""
import hashlib
import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import chain

BLOCK_SECS = 0.25
PARTIES = {"CCBL", "CCIN", "GNRR", "OVMD", "PTPL", "MRSL", "HWTS"}
HOLDS = {"CCHX 30552": 2}

SIGNER_503 = {"HO-260908-0011": 2, "HO-260908-0019": 4}   # this many 503s, then fine
NONCE_LOW = {"HO-260908-0014"}                            # once
STALL = {"HO-260908-0023": 4.0}                           # chain stops this long
DROPPED = {"HO-260908-0031"}                              # accepted, never mined
RACED = {"HO-260908-0027"}                                # someone else records it first
ESTIMATE_504 = {"HO-260908-0034"}                         # once
RECEIPT_504 = {"HO-260908-0008"}                          # once

lock = threading.RLock()
block = {"number": 4118200, "timestamp": int(time.time())}
stalled_until = 0.0
custody, last_at, recorded = {}, {}, set()
seq = 88410
nonce = 20977
pool, receipts, ref_of = [], {}, {}


def text(word):
    return bytes.fromhex(word).rstrip(b"\0").decode()


def decode(data):
    w = [data[10 + i * 64:74 + i * 64] for i in range(7)]
    return {"ref": text(w[0]), "car": text(w[1]), "type": int(w[2], 16),
            "from": text(w[3]), "to": text(w[4]), "at": int(w[6], 16)}


def check(h):
    """Revert data, or None if the contract would take it."""
    if h["ref"] in recorded:
        return "0x3619c041" + chain.b32(h["ref"])
    for p in (h["from"], h["to"]):
        if p not in PARTIES:
            return "0x2b80b566" + chain.b32(p)
    if h["car"] in HOLDS:
        return "0xe91f58a1" + chain.b32(h["car"]) + chain.uint(HOLDS[h["car"]])
    if custody.get(h["car"], h["from"]) != h["from"]:
        return "0x4a432741" + chain.b32(h["car"]) + chain.b32(custody[h["car"]])
    if h["at"] < last_at.get(h["car"], 0):
        return "0x3cb78b92" + chain.uint(last_at[h["car"]]) + chain.uint(h["at"])
    return None


def apply(h):
    global seq
    seq += 1
    recorded.add(h["ref"])
    custody[h["car"]] = h["to"]
    last_at[h["car"]] = h["at"]


def mine():
    while True:
        time.sleep(BLOCK_SECS)
        with lock:
            if time.time() < stalled_until:
                continue
            block["number"] += 1
            block["timestamp"] = int(time.time())
            for tx_hash, tx, h in pool:
                if h["ref"] in RACED:
                    RACED.discard(h["ref"])
                    apply(h)
                bad = check(h)
                r = {"transactionHash": tx_hash, "blockNumber": hex(block["number"]),
                     "transactionIndex": "0x0", "gasUsed": hex(31240 if bad else 128416),
                     "status": "0x0" if bad else "0x1", "logs": []}
                if bad:
                    r["revertReason"] = bad
                else:
                    apply(h)
                    r["logs"].append({
                        "address": tx["to"], "logIndex": "0x0",
                        "topics": [chain.TOPIC_HANDOFF_RECORDED, "0x" + chain.b32(h["ref"]),
                                   "0x" + chain.b32(h["car"])],
                        "data": "0x" + chain.uint(seq) + tx["from"][2:].rjust(64, "0")})
                receipts[tx_hash] = r
            pool.clear()


class Fail(Exception):
    pass


def node(method, params):
    if method == "eth_estimateGas":
        h = decode(params[0]["data"])
        if h["ref"] in ESTIMATE_504:
            ESTIMATE_504.discard(h["ref"])
            raise Fail(504)
        bad = check(h)
        if bad:
            return {"error": {"code": -32000, "message": "Execution reverted", "data": bad}}
        return {"result": hex(128416)}
    if method == "eth_getTransactionCount":
        return {"result": hex(nonce)}
    if method == "eth_getTransactionReceipt":
        ref = ref_of.get(params[0])
        if ref in RECEIPT_504:
            RECEIPT_504.discard(ref)
            raise Fail(504)
        return {"result": receipts.get(params[0])}
    if method == "eth_getBlockByNumber":
        return {"result": {"number": hex(block["number"]), "timestamp": hex(block["timestamp"])}}
    if method == "net_peerCount":
        return {"result": "0x5"}
    return {"error": {"code": -32601, "message": "Method not found"}}


def signer(method, params):
    global nonce, stalled_until
    tx = params[0]
    h = decode(tx["data"])
    if SIGNER_503.get(h["ref"], 0) > 0:
        SIGNER_503[h["ref"]] -= 1
        raise Fail(503)
    if h["ref"] in NONCE_LOW:
        NONCE_LOW.discard(h["ref"])
        nonce += 1
    if int(tx["nonce"], 16) < nonce:
        return {"error": {"code": -32001, "message": "Nonce too low"}}
    tx_hash = "0x" + hashlib.sha3_256((tx["data"] + tx["nonce"]).encode()).hexdigest()
    ref_of[tx_hash] = h["ref"]
    if h["ref"] in DROPPED:
        return {"result": tx_hash}
    if h["ref"] in STALL:
        stalled_until = time.time() + STALL.pop(h["ref"])
    nonce += 1
    pool.append((tx_hash, tx, h))
    return {"result": tx_hash}


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        req = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        status = 200
        try:
            with lock:
                out = (signer if self.path == "/signer" else node)(req["method"], req["params"])
            out = {"jsonrpc": "2.0", "id": req["id"], **out}
        except Fail as f:
            status, out = f.args[0], {"message": "upstream unavailable"}
        body = json.dumps(out).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
        corr = self.headers.get("X-Correlation-ID", "-")
        sys.stderr.write(f"{self.path} {req['method']} {status} {corr}\n")

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    threading.Thread(target=mine, daemon=True).start()
    try:
        ThreadingHTTPServer(("127.0.0.1", 8545), Handler).serve_forever()
    except KeyboardInterrupt:
        pass
```

## custody-relay/relay.py

[Open the file](inputs/custody-relay/relay.py) · Python code, 11 KB

```
#!/usr/bin/env python3
"""custody-relay: puts rail car handoff messages on the CustodyLedger contract.

    python relay.py --inbox /var/spool/custody/handoffs.jsonl
    python relay.py --inbox sample_handoffs.jsonl --once      (dev)

See README.md for settings and what each outcome means.
"""
import argparse
import hashlib
import json
import logging
import os
import re
import signal
import sqlite3
import time
import traceback
from datetime import datetime

import chain

__version__ = "2.3.1"

NODE_URL = os.environ.get("NODE_URL", "http://127.0.0.1:8545/node")
SIGNER_URL = os.environ.get("SIGNER_URL", "http://127.0.0.1:8545/signer")
SIGNER_TOKEN = os.environ.get("SIGNER_TOKEN", "")
CONTRACT = os.environ.get("CONTRACT", "0x5fa1c0de00000000000000000000000000002026")
RELAY_ADDR = os.environ.get("RELAY_ADDR", "0x7c30a9e1d4b85f2266c19e0b47fd8a3351e0c9aa")
STATE_DB = os.environ.get("STATE_DB", "state.db")
DEADLETTER = os.environ.get("DEADLETTER", "deadletter.jsonl")
RELAY_ENV = os.environ.get("RELAY_ENV", "dev")

RECEIPT_TIMEOUT = float(os.environ.get("RECEIPT_TIMEOUT", "30"))
RECEIPT_POLL = float(os.environ.get("RECEIPT_POLL", "1"))
SIGNER_TRIES = int(os.environ.get("SIGNER_TRIES", "4"))
SIGNER_BACKOFF = float(os.environ.get("SIGNER_BACKOFF", "2"))
HEALTH_EVERY = float(os.environ.get("HEALTH_EVERY", "60"))
STALL_AFTER = int(os.environ.get("STALL_AFTER", "20"))
MAX_SWEEPS = int(os.environ.get("MAX_SWEEPS", "10"))

PARTIES = re.compile(r"^[A-Z]{4}$")
CAR = re.compile(r"^[A-Z]{2,4} \d{1,6}$")
REQUIRED = ("handoff_ref", "car_id", "event_type", "from_party", "to_party",
            "location", "occurred_at")


def log(*a):
    print(datetime.now().strftime("%m/%d %H:%M:%S"), *a, flush=True)


class Store:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.executescript("""
            create table if not exists handoff(
                ref text primary key, status text, tx text, updated real);
            create table if not exists pending(
                tx text primary key, ref text, body text, first_seen real, sweeps int);
            create table if not exists inbox(path text primary key, pos int);
        """)

    def status(self, ref):
        row = self.db.execute("select status from handoff where ref=?", (ref,)).fetchone()
        return row[0] if row else None

    def set(self, ref, status, tx=None):
        self.db.execute("insert or replace into handoff values(?,?,?,?)",
                        (ref, status, tx, time.time()))
        self.db.commit()

    def park(self, tx, msg, first_seen):
        self.db.execute("insert into pending values(?,?,?,?,0)",
                        (tx, msg["handoff_ref"], json.dumps(msg), first_seen))
        self.db.commit()

    def parked(self):
        return self.db.execute(
            "select tx, body, first_seen, sweeps from pending order by first_seen").fetchall()

    def swept(self, tx):
        self.db.execute("update pending set sweeps=sweeps+1 where tx=?", (tx,))
        self.db.commit()

    def unpark(self, tx):
        self.db.execute("delete from pending where tx=?", (tx,))
        self.db.commit()

    def pos(self, path):
        row = self.db.execute("select pos from inbox where path=?", (path,)).fetchone()
        return row[0] if row else 0

    def set_pos(self, path, pos):
        self.db.execute("insert or replace into inbox values(?,?)", (path, pos))
        self.db.commit()


class Relay:
    def __init__(self, inbox):
        self.inbox = inbox
        self.node = chain.Rpc(NODE_URL)
        self.signer = chain.Rpc(SIGNER_URL, token=SIGNER_TOKEN)
        self.store = Store(STATE_DB)
        self.stopping = False
        self.last_health = 0.0

    # ---- one message ------------------------------------------------------

    def handle_line(self, line):
        received = time.time()
        try:
            msg = json.loads(line)
        except ValueError:
            print("bad line, skipping")
            self.dead_letter({"raw": line}, "invalid")
            return
        log("got message", msg)
        try:
            self.validate(msg)
        except ValueError as e:
            log("INVALID", e)
            self.dead_letter(msg, "invalid")
            return
        ref = msg["handoff_ref"]
        if self.store.status(ref) in ("confirmed", "pending"):
            log("already did this one")
            return
        data = self.encode(msg)
        tx = {"from": RELAY_ADDR, "to": CONTRACT, "data": data, "gasPrice": "0x0"}

        # dry run first so that contract rejections don't cost us a block
        try:
            gas = int(self.node.call("eth_estimateGas", tx), 16)
        except chain.RpcError as e:
            if e.data:
                log("revert", e.data)
                self.store.set(ref, "reverted")
                return
            raise
        tx["gas"] = hex(int(gas * 1.2))

        tx_hash = self.submit(tx)
        if tx_hash is None:
            self.dead_letter(msg, "signer")
            self.store.set(ref, "dead")
            return
        log("sent")
        receipt = self.wait_receipt(tx_hash)
        if receipt is None:
            log("no receipt, will look again later")
            self.store.park(tx_hash, msg, received)
            self.store.set(ref, "pending", tx_hash)
            return
        self.finish(msg, tx_hash, receipt)

    def validate(self, msg):
        for k in REQUIRED:
            if not msg.get(k):
                raise ValueError(f"missing {k} in {msg}")
        if not CAR.match(msg["car_id"]):
            raise ValueError(f"car_id {msg['car_id']!r} is not a reporting mark and number")
        if msg["event_type"] not in chain.EVENT_TYPES:
            raise ValueError(f"event_type {msg['event_type']!r}")
        for k in ("from_party", "to_party"):
            if not PARTIES.match(msg[k]):
                raise ValueError(f"{k} {msg[k]!r}")
        if not re.match(r"^\d{9}$", msg["location"]):
            raise ValueError(f"location {msg['location']!r} is not a 9 digit SPLC")
        datetime.fromisoformat(msg["occurred_at"])

    def encode(self, msg):
        doc_hash = hashlib.sha256(
            json.dumps(msg, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        when = int(datetime.fromisoformat(msg["occurred_at"]).timestamp())
        return chain.encode_record_handoff(
            msg["handoff_ref"], msg["car_id"], msg["event_type"],
            msg["from_party"], msg["to_party"], doc_hash, when)

    def submit(self, tx):
        """Send through the signer. Returns the tx hash, or None if we gave up."""
        for n in range(SIGNER_TRIES):
            # RELAY_ADDR is shared with the correction tool, so always ask
            nonce = self.node.call("eth_getTransactionCount", RELAY_ADDR, "pending")
            tx["nonce"] = nonce
            try:
                return self.signer.call("eth_sendTransaction", tx)
            except chain.RpcError as e:
                if e.code == -32001:     # Nonce too low, somebody got in first
                    log("nonce!!")
                    continue
                logging.warning("signer error %s", e)
                if n < SIGNER_TRIES - 1:
                    time.sleep(SIGNER_BACKOFF * 2 ** n)
        return None

    def wait_receipt(self, tx_hash):
        end = time.time() + RECEIPT_TIMEOUT
        while time.time() < end:
            try:
                receipt = self.node.call("eth_getTransactionReceipt", tx_hash)
                if receipt:
                    return receipt
            except Exception:
                pass
            log("waiting for receipt...")
            time.sleep(RECEIPT_POLL)
        return None

    def finish(self, msg, tx_hash, receipt):
        ref = msg["handoff_ref"]
        if receipt["status"] == "0x1":
            seq = chain.ledger_seq(receipt)
            log("OK", seq)
            self.store.set(ref, "confirmed", tx_hash)
        else:
            # got through the dry run but reverted in the block
            log("status 0x0 !!!", receipt.get("revertReason"))
            self.store.set(ref, "reverted", tx_hash)

    def dead_letter(self, msg, reason):
        with open(DEADLETTER, "a") as f:
            f.write(json.dumps({"reason": reason, "at": time.time(), "message": msg}) + "\n")
        log("dead letter")

    # ---- housekeeping -----------------------------------------------------

    def sweep(self):
        """Look again at transactions that had no receipt in time."""
        for tx_hash, body, first_seen, sweeps in self.store.parked():
            msg = json.loads(body)
            try:
                receipt = self.node.call("eth_getTransactionReceipt", tx_hash)
            except Exception:
                continue
            if receipt:
                print("found", tx_hash)
                self.store.unpark(tx_hash)
                self.finish(msg, tx_hash, receipt)
            elif sweeps + 1 >= MAX_SWEEPS:
                self.store.unpark(tx_hash)
                self.store.set(msg["handoff_ref"], "dead", tx_hash)
                self.dead_letter(msg, "no receipt")
            else:
                self.store.swept(tx_hash)

    def health(self):
        self.last_health = time.time()
        try:
            block = self.node.call("eth_getBlockByNumber", "latest", False)
            peers = int(self.node.call("net_peerCount"), 16)
        except Exception as e:
            log("health: node not answering", e)
            return
        age = int(time.time()) - int(block["timestamp"], 16)
        backlog = os.path.getsize(self.inbox) - self.store.pos(self.inbox)   # bytes
        if age >= STALL_AFTER:
            log("hmm, no new block for", age)
        else:
            log("health ok", int(block["number"], 16), peers, backlog)

    def housekeeping(self):
        if time.time() - self.last_health >= HEALTH_EVERY:
            self.health()
            self.sweep()

    def run(self, once):
        print("custody-relay starting", NODE_URL, SIGNER_URL)
        self.housekeeping()
        with open(self.inbox, "rb") as f:
            f.seek(self.store.pos(self.inbox))
            while not self.stopping:
                at = f.tell()
                line = f.readline()
                if line.endswith(b"\n"):
                    if line.strip():
                        try:
                            self.handle_line(line.decode("utf-8", "replace"))
                        except Exception:
                            traceback.print_exc()
                            self.dead_letter({"raw": line.decode("utf-8", "replace")}, "error")
                    self.store.set_pos(self.inbox, f.tell())
                else:
                    f.seek(at)      # nothing new, or half a line
                    if once:
                        break
                    time.sleep(1)
                self.housekeeping()
            while once and self.store.parked() and not self.stopping:
                time.sleep(HEALTH_EVERY)
                self.housekeeping()
        print("bye")

    def stop(self, *_):
        self.stopping = True


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--inbox", required=True)
    p.add_argument("--once", action="store_true", help="stop at the end of the file")
    args = p.parse_args()
    relay = Relay(args.inbox)
    signal.signal(signal.SIGTERM, relay.stop)
    signal.signal(signal.SIGINT, relay.stop)
    relay.run(args.once)


if __name__ == "__main__":
    main()
```

## custody-relay/sample\_handoffs.jsonl

[Open the file](inputs/custody-relay/sample_handoffs.jsonl) · JSON data, 18 KB

```
{"message_id": "RTM-20260908-041733", "source": "SAP", "handoff_ref": "HO-260908-0001", "waybill": "WB723919", "car_id": "CCHX 28417", "event_type": "PLANT_RELEASE", "from_party": "CCBL", "to_party": "GNRR", "location": "266130000", "occurred_at": "2026-09-08T05:51:00-04:00", "un_number": "UN1017", "load_status": "L", "seal_numbers": ["4416558", "4425312"], "handler_name": "Test Handler 13", "handler_badge": "T4413", "handler_phone": "304-555-0123", "remarks": ""}
{"message_id": "RTM-20260908-041734", "source": "SAP", "handoff_ref": "HO-260908-0002", "waybill": "WB723940", "car_id": "CCHX 28420", "event_type": "PLANT_RELEASE", "from_party": "CCBL", "to_party": "GNRR", "location": "266130000", "occurred_at": "2026-09-08T06:08:00-04:00", "un_number": "UN1017", "load_status": "L", "seal_numbers": ["4417936", "4432432"], "handler_name": "Test Handler 03", "handler_badge": "T4403", "handler_phone": "304-555-0113", "remarks": "seals checked w/ Test Handler 04, call him if questions"}
{"message_id": "RTM-20260908-041736", "source": "SAP", "handoff_ref": "HO-260908-0003", "waybill": "WB700833", "car_id": "CCHX 30119", "event_type": "PLANT_RELEASE", "from_party": "CCIN", "to_party": "GNRR", "location": "266058000", "occurred_at": "2026-09-08T06:22:00-04:00", "un_number": "UN1230", "load_status": "L", "seal_numbers": ["4484130", "4403970"], "handler_name": "Test Handler 13", "handler_badge": "T4413", "handler_phone": "304-555-0123", "remarks": ""}
{"message_id": "RTM-20260908-041740", "source": "SAP", "handoff_ref": "HO-260908-0004", "waybill": "WB700889", "car_id": "CCHX 30127", "event_type": "PLANT_RELEASE", "from_party": "CCIN", "to_party": "GNRR", "location": "266058000", "occurred_at": "2026-09-08T06:35:00-04:00", "un_number": "UN1230", "load_status": "L", "seal_numbers": ["4451180", "4464878"], "handler_name": "Test Handler 15", "handler_badge": "T4415", "handler_phone": "304-555-0125", "remarks": ""}
{"message_id": "RTM-20260908-041742", "source": "EDI", "handoff_ref": "HO-260908-0005", "waybill": "WB723716", "car_id": "CCHX 28388", "event_type": "PLANT_RELEASE", "from_party": "HWTS", "to_party": "OVMD", "location": "265340000", "occurred_at": "2026-09-08T06:50:00-04:00", "un_number": "UN1017", "load_status": "E", "seal_numbers": [], "handler_name": "Test Handler 13", "handler_badge": "T4413", "handler_phone": "304-555-0123", "remarks": ""}
{"message_id": "RTM-20260908-041746", "source": "EDI", "handoff_ref": "HO-260908-0006", "waybill": "WB723814", "car_id": "CCHX 28402", "event_type": "PLANT_RELEASE", "from_party": "HWTS", "to_party": "OVMD", "location": "265340000", "occurred_at": "2026-09-08T06:57:00-04:00", "un_number": "UN1017", "load_status": "E", "seal_numbers": [], "handler_name": "Test Handler 08", "handler_badge": "T4408", "handler_phone": "304-555-0118", "remarks": "residue car, placards left on"}
{"message_id": "RTM-20260908-041736", "source": "SAP", "handoff_ref": "HO-260908-0003", "waybill": "WB700833", "car_id": "CCHX 30119", "event_type": "PLANT_RELEASE", "from_party": "CCIN", "to_party": "GNRR", "location": "266058000", "occurred_at": "2026-09-08T06:22:00-04:00", "un_number": "UN1230", "load_status": "L", "seal_numbers": ["4484130", "4403970"], "handler_name": "Test Handler 13", "handler_badge": "T4413", "handler_phone": "304-555-0123", "remarks": ""}
{"source": "TERMINAL", "handoff_ref": "HO-260908-0007", "waybill": "WB700966", "car_id": "CCHX 30138", "event_type": "STORAGE_OUT", "from_party": "MRSL", "to_party": "GNRR", "location": "266162000", "occurred_at": "2026-09-08T07:03:00-04:00", "un_number": "UN1230", "load_status": "E", "seal_numbers": [], "handler_name": "Test Handler 17", "handler_badge": "T4417", "handler_phone": "304-555-0127", "remarks": ""}
{"source": "TERMINAL", "handoff_ref": "HO-260908-0008", "waybill": "WB724017", "car_id": "CCHX 28431", "event_type": "STORAGE_OUT", "from_party": "MRSL", "to_party": "GNRR", "location": "266162000", "occurred_at": "2026-09-08T07:15:00-04:00", "un_number": "UN1017", "load_status": "E", "seal_numbers": [], "handler_name": "Test Handler 13", "handler_badge": "T4413", "handler_phone": "304-555-0123", "remarks": ""}
{"message_id": "RTM-20260908-041754", "source": "SAP", "handoff_ref": "HO-260908-0009", "waybill": "WB701442", "car_id": "GNRX 5206", "event_type": "PLANT_RELEASE", "from_party": "CCIN", "to_party": "GNRR", "location": "266058000", "occurred_at": "2026-09-08T07:32:00-04:00", "un_number": "UN1824", "load_status": "L", "seal_numbers": ["4412735", "4408269"], "handler_name": "Test Handler 09", "handler_badge": "T4409", "handler_phone": "304-555-0119", "remarks": ""}
{"message_id": "RTM-20260908-041758", "source": "SAP", "handoff_ref": "HO-260908-0010", "waybill": "WB701491", "car_id": "GNRX 5213", "event_type": "PLANT_RELEASE", "from_party": "CCIN", "to_party": "GNRR", "location": "266058000", "occurred_at": "2026-09-08T07:44:00-04:00", "un_number": "UN1824", "load_status": "L", "seal_numbers": ["4486618", "4407609"], "handler_name": "Test Handler 04", "handler_badge": "T4404", "handler_phone": "304-555-0114", "remarks": ""}
{"message_id": "RTM-20260908-041760", "source": "SAP", "handoff_ref": "HO-260908-0011", "waybill": "WB723765", "car_id": "CCHX 28395", "event_type": "PLANT_RELEASE", "from_party": "CCBL", "to_party": "GNRR", "location": "266130000", "occurred_at": "2026-09-08T07:55:00-04:00", "un_number": "UN1017", "load_status": "L", "seal_numbers": ["4465218", "4485160"], "handler_name": "Test Handler 03", "handler_badge": "T4403", "handler_phone": "304-555-0113", "remarks": ""}
{"message_id": "RTM-20260908-041762", "source": "SAP", "handoff_ref": "HO-260908-0012", "waybill": "WB700987", "car_id": "CCHX 30141", "event_type": "PLANT_RELEASE", "from_party": "CCIN", "to_party": "GNRR", "location": "266058000", "occurred_at": "2026-09-08T08:09:00-04:00", "un_number": "UN1230", "load_status": "L", "seal_numbers": ["4418630", "4479523"], "handler_name": "Test Handler 19", "handler_badge": "T4419", "handler_phone": "304-555-0129", "remarks": ""}
{"message_id": "RTM-20260908-041763", "source": "SAP", "handoff_ref": "HO-260908-0013", "waybill": "WB724080", "car_id": "CCHX 28440", "event_type": "PLANT_RELEASE", "from_party": "CCBL", "to_party": "GNRR", "location": "266130000", "occurred_at": "2026-09-08T08:16:00-04:00", "un_number": "UN1017", "load_status": "L", "seal_numbers": ["4491988", "4425408"], "handler_name": "Test Handler 16", "handler_badge": "T4416", "handler_phone": "304-555-0126", "remarks": ""}
{"message_id": "RTM-20260908-041767", "source": "SAP", "handoff_ref": "HO-260908-0014", "waybill": "WB701050", "car_id": "CCHX 30150", "event_type": "PLANT_RELEASE", "from_party": "CCIN", "to_party": "GNRR", "location": "266058000", "occurred_at": "2026-09-08T08:24:00-04:00", "un_number": "UN1230", "load_status": "L", "seal_numbers": ["4458344", "4437441"], "handler_name": "Test Handler 19", "handler_badge": "T4419", "handler_phone": "304-555-0129", "remarks": ""}
{"message_id": "RTM-20260908-041770", "source": "EDI", "handoff_ref": "HO-260908-0015", "waybill": "WB723919", "car_id": "CCHX 28417", "event_type": "INTERCHANGE", "from_party": "GNRR", "to_party": "OVMD", "location": "266410000", "occurred_at": "2026-09-08T08:38:00-04:00", "un_number": "UN1017", "load_status": "L", "seal_numbers": ["4417691", "4420748"], "handler_name": "Test Handler 14", "handler_badge": "T4414", "handler_phone": "304-555-0124", "remarks": ""}
{"message_id": "RTM-20260908-041771", "source": "EDI", "handoff_ref": "HO-260908-0016", "waybill": "WB723940", "car_id": "CCHX 28420", "event_type": "INTERCHANGE", "from_party": "GNRR", "to_party": "OVMD", "location": "266410000", "occurred_at": "2026-09-08T08:53:00-04:00", "un_number": "UN1017", "load_status": "L", "seal_numbers": ["4490463", "4441128"], "handler_name": "Test Handler 18", "handler_badge": "T4418", "handler_phone": "304-555-0128", "remarks": "held at gate 25 min, crew change"}
{"message_id": "RTM-20260908-041774", "source": "EDI", "handoff_ref": "HO-260908-0017", "waybill": "WB700833", "car_id": "CCHX 30119", "event_type": "PLANT_RECEIPT", "from_party": "GNRR", "to_party": "PTPT", "location": "264715000", "occurred_at": "2026-09-08T09:10:00-04:00", "un_number": "UN1230", "load_status": "L", "seal_numbers": ["4466010", "4481787"], "handler_name": "Test Handler 16", "handler_badge": "T4416", "handler_phone": "304-555-0126", "remarks": ""}
{"message_id": "RTM-20260908-041777", "source": "EDI", "handoff_ref": "HO-260908-0018", "waybill": "WB700889", "car_id": "CCHX 30127", "event_type": "PLANT_RECEIPT", "from_party": "GNRR", "to_party": "PTPL", "location": "264715000", "occurred_at": "2026-09-08T09:19:00-04:00", "un_number": "UN1230", "load_status": "L", "seal_numbers": ["4446627", "4469300"], "handler_name": "Test Handler 05", "handler_badge": "T4405", "handler_phone": "304-555-0115", "remarks": ""}
{"message_id": "RTM-20260908-041777", "source": "EDI", "handoff_ref": "HO-260908-0036", "waybill": "WB700889", "car_id": "CCHX 30127", "event_type": "PLANT_RECEIPT", "from
{"message_id": "RTM-20260908-041778", "source": "EDI", "handoff_ref": "HO-260908-0019", "waybill": "WB723716", "car_id": "CCHX 28388", "event_type": "INTERCHANGE", "from_party": "OVMD", "to_party": "GNRR", "location": "265872000", "occurred_at": "2026-09-08T09:29:00-04:00", "un_number": "UN1017", "load_status": "E", "seal_numbers": [], "handler_name": "Test Handler 17", "handler_badge": "T4417", "handler_phone": "304-555-0127", "remarks": ""}
{"message_id": "RTM-20260908-041780", "source": "EDI", "handoff_ref": "HO-260908-0020", "waybill": "WB723814", "car_id": "CCHX 28402", "event_type": "INTERCHANGE", "from_party": "CCBL", "to_party": "GNRR", "location": "265872000", "occurred_at": "2026-09-08T09:46:00-04:00", "un_number": "UN1017", "load_status": "E", "seal_numbers": [], "handler_name": "Test Handler 12", "handler_badge": "T4412", "handler_phone": "304-555-0122", "remarks": ""}
{"message_id": "RTM-20260908-041781", "source": "EDI", "handoff_ref": "HO-260908-0021", "waybill": "WB700966", "car_id": "CCHX 30138", "event_type": "PLANT_RECEIPT", "from_party": "GNRR", "to_party": "CCBL", "location": "266130000", "occurred_at": "2026-09-08T09:55:00-04:00", "un_number": "UN1230", "load_status": "E", "seal_numbers": [], "handler_name": "Test Handler 10", "handler_badge": "T4410", "handler_phone": "304-555-0120", "remarks": ""}
{"message_id": "RTM-20260908-041782", "source": "EDI", "handoff_ref": "HO-260908-0016", "waybill": "WB723940", "car_id": "CCHX 28420", "event_type": "INTERCHANGE", "from_party": "GNRR", "to_party": "OVMD", "location": "266410000", "occurred_at": "2026-09-08T08:53:00-04:00", "un_number": "UN1017", "load_status": "L", "seal_numbers": ["4490463", "4441128"], "handler_name": "Test Handler 18", "handler_badge": "T4418", "handler_phone": "304-555-0128", "remarks": "held at gate 25 min, crew change"}
{"message_id": "RTM-20260908-041783", "source": "EDI", "handoff_ref": "HO-260908-0022", "waybill": "WB724017", "car_id": "CCHX 28431", "event_type": "PLANT_RECEIPT", "from_party": "GNRR", "to_party": "CCBL", "location": "266130000", "occurred_at": "2026-09-08T10:06:00-04:00", "un_number": "UN1017", "load_status": "E", "seal_numbers": [], "handler_name": "Test Handler 09", "handler_badge": "T4409", "handler_phone": "304-555-0119", "remarks": ""}
{"message_id": "RTM-20260908-041787", "source": "EDI", "handoff_ref": "HO-260908-0023", "waybill": "WB701442", "car_id": "GNRX 5206", "event_type": "PLANT_RECEIPT", "from_party": "GNRR", "to_party": "PTPL", "location": "264715000", "occurred_at": "2026-09-08T10:12:00-04:00", "un_number": "UN1824", "load_status": "L", "seal_numbers": ["4449404", "4439105"], "handler_name": "Test Handler 09", "handler_badge": "T4409", "handler_phone": "304-555-0119", "remarks": ""}

… (the rest is in the original file)
```

## custody-relay\_2026-09-09.log

[Open the file](inputs/custody-relay_2026-09-09.log) · log, 62 KB

```
09/09 06:30:04 health ok 4160377 5 0
09/09 06:31:04 health ok 4160407 5 0
09/09 06:32:04 health ok 4160437 5 0
09/09 06:33:04 health ok 4160467 5 0
09/09 06:34:04 health ok 4160497 5 0
09/09 06:35:05 health ok 4160527 5 0
09/09 06:36:05 health ok 4160557 5 0
09/09 06:37:05 health ok 4160587 5 0
09/09 06:38:05 health ok 4160617 5 0
09/09 06:39:05 health ok 4160647 5 0
09/09 06:40:05 health ok 4160677 5 0
09/09 06:40:44 got message {'source': 'TERMINAL', 'handoff_ref': 'HO-260909-0001', 'waybill': 'WB701610', 'car_id': 'GNRX 5230', 'event_type': 'STORAGE_OUT', 'from_party': 'MRSL', 'to_party': 'GNRR', 'location': 'xxxx', 'occurred_at': '2026-09-09T06:34:00-04:00', 'un_number': 'xxxx', 'load_status': 'x', 'seal_numbers': 'xxxx', 'handler_name': 'xxxx', 'handler_badge': 'xxxx', 'handler_phone': 'xxxx', 'remarks': 'xxxx'}
09/09 06:40:45 sent
09/09 06:40:45 waiting for receipt...
09/09 06:40:46 OK 88791
09/09 06:41:06 health ok 4160708 5 0
09/09 06:42:06 health ok 4160738 5 0
09/09 06:43:06 health ok 4160768 5 0
09/09 06:44:06 health ok 4160798 5 0
09/09 06:45:06 health ok 4160828 5 0
09/09 06:46:07 health ok 4160858 5 0
09/09 06:47:07 health ok 4160888 5 0
09/09 06:48:07 health ok 4160918 5 0
09/09 06:49:07 health ok 4160948 5 0
09/09 06:50:07 health ok 4160978 5 0
09/09 06:51:08 health ok 4161009 5 0
09/09 06:52:08 health ok 4161039 5 0
09/09 06:53:08 health ok 4161069 5 0
09/09 06:54:08 health ok 4161099 5 0
09/09 06:55:08 health ok 4161129 5 0
09/09 06:56:08 health ok 4161159 5 0
09/09 06:57:09 health ok 4161189 5 0
09/09 06:58:09 health ok 4161219 5 0
09/09 06:59:09 health ok 4161249 5 0
09/09 07:00:09 health ok 4161279 5 0
09/09 07:01:09 health ok 4161309 5 0
09/09 07:01:55 got message {'message_id': 'RTM-20260909-044107', 'source': 'SAP', 'handoff_ref': 'HO-260909-0002', 'waybill': 'WB701694', 'car_id': 'GNRX 5242', 'event_type': 'PLANT_RELEASE', 'from_party': 'CCIN', 'to_party': 'GNRR', 'location': 'xxxx', 'occurred_at': '2026-09-09T06:40:00-04:00', 'un_number': 'xxxx', 'load_status': 'x', 'seal_numbers': 'xxxx', 'handler_name': 'xxxx', 'handler_badge': 'xxxx', 'handler_phone': 'xxxx', 'remarks': 'xxxx'}
09/09 07:01:56 sent
09/09 07:01:56 waiting for receipt...
09/09 07:01:57 waiting for receipt...
09/09 07:01:58 OK 88792
09/09 07:02:10 health ok 4161340 5 0
09/09 07:03:10 health ok 4161370 5 0
09/09 07:04:09 got message {'message_id': 'RTM-20260909-044110', 'source': 'SAP', 'handoff_ref': 'HO-260909-0003', 'waybill': 'WB723590', 'car_id': 'CCHX 28370', 'event_type': 'PLANT_RELEASE', 'from_party': 'CCBL', 'to_party': 'GNRR', 'location': 'xxxx', 'occurred_at': '2026-09-09T06:26:00-04:00', 'un_number': 'xxxx', 'load_status': 'x', 'seal_numbers': 'xxxx', 'handler_name': 'xxxx', 'handler_badge': 'xxxx', 'handler_phone': 'xxxx', 'remarks': 'xxxx'}
09/09 07:04:09 sent
09/09 07:04:09 waiting for receipt...
09/09 07:04:10 OK 88793
09/09 07:04:10 health ok 4161400 5 0
09/09 07:05:10 health ok 4161430 5 0
09/09 07:05:46 got message {'message_id': 'RTM-20260909-044112', 'source': 'EDI', 'handoff_ref': 'HO-260909-0004', 'waybill': 'WB723338', 'car_id': 'CCHX 28334', 'event_type': 'PLANT_RELEASE', 'from_party': 'HWTS', 'to_party': 'OVMD', 'location': 'xxxx', 'occurred_at': '2026-09-09T06:34:00-04:00', 'un_number': 'xxxx', 'load_status': 'x', 'seal_numbers': 'xxxx', 'handler_name': 'xxxx', 'handler_badge': 'xxxx', 'handler_phone': 'xxxx', 'remarks': 'xxxx'}
09/09 07:05:46 sent
09/09 07:05:46 waiting for receipt...
09/09 07:05:47 waiting for receipt...
09/09 07:05:48 OK 88794
09/09 07:06:11 health ok 4161460 5 0
09/09 07:07:11 health ok 4161490 5 0
09/09 07:08:11 health ok 4161520 5 0
09/09 07:09:11 health ok 4161550 5 0
09/09 07:09:24 got message {'message_id': 'RTM-20260909-044115', 'source': 'SAP', 'handoff_ref': 'HO-260909-0005', 'waybill': 'WB701204', 'car_id': 'CCHX 30172', 'event_type': 'PLANT_RELEASE', 'from_party': 'CCIN', 'to_party': 'GNRR', 'location': 'xxxx', 'occurred_at': '2026-09-09T06:52:00-04:00', 'un_number': 'xxxx', 'load_status': 'x', 'seal_numbers': 'xxxx', 'handler_name': 'xxxx', 'handler_badge': 'xxxx', 'handler_phone': 'xxxx', 'remarks': 'xxxx'}
09/09 07:09:25 nonce!!
09/09 07:09:25 sent
09/09 07:09:25 waiting for receipt...
09/09 07:09:26 OK 88795
09/09 07:10:12 health ok 4161581 5 0
09/09 07:11:12 health ok 4161611 5 0
09/09 07:12:12 health ok 4161641 5 0
09/09 07:12:30 got message {'message_id': 'RTM-20260909-044119', 'source': 'SAP', 'handoff_ref': 'HO-260909-0006', 'waybill': 'WB700952', 'car_id': 'CCHX 30136', 'event_type': 'PLANT_RELEASE', 'from_party': 'CCIN', 'to_party': 'GNRR', 'location': 'xxxx', 'occurred_at': '2026-09-09T07:06:00-04:00', 'un_number': 'xxxx', 'load_status': 'x', 'seal_numbers': 'xxxx', 'handler_name': 'xxxx', 'handler_badge': 'xxxx', 'handler_phone': 'xxxx', 'remarks': 'xxxx'}
RPC FAIL https://signer.ledger.coalsmouthchem.com {'Content-Type': 'application/json', 'Authorization': 'Bearer xxxxxxxxxxxxxxxx'} {'jsonrpc': '2.0', 'id': 7, 'method': 'eth_sendTransaction', 'params': [{'from': '0x7c30a9e1d4b85f2266c19e0b47fd8a3351e0c9aa', 'to': '0x5fa1c0de00000000000000000000000000002026', 'data': '0x70b0017c484f2d3236303930392d30303036000000000000000000000000000000000000434348582033303133360000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000024343494e00000000000000000000000000000000000000000000000000000000474e5252000000000000000000000000000000000000000000000000000000004ffdc112256313687f28617778e20fe43fe2a0bb2fbd2d91c668028785911b2b000000000000000000000000000000000000000000000000000000006aa13d98', 'gasPrice': '0x0', 'gas': '0x259f3', 'nonce': '0x536e'}]}
WARNING:root:signer error eth_sendTransaction HTTP 503
RPC FAIL https://signer.ledger.coalsmouthchem.com {'Content-Type': 'application/json', 'Authorization': 'Bearer xxxxxxxxxxxxxxxx'} {'jsonrpc': '2.0', 'id': 8, 'method': 'eth_sendTransaction', 'params': [{'from': '0x7c30a9e1d4b85f2266c19e0b47fd8a3351e0c9aa', 'to': '0x5fa1c0de00000000000000000000000000002026', 'data': '0x70b0017c484f2d3236303930392d30303036000000000000000000000000000000000000434348582033303133360000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000024343494e00000000000000000000000000000000000000000000000000000000474e5252000000000000000000000000000000000000000000000000000000004ffdc112256313687f28617778e20fe43fe2a0bb2fbd2d91c668028785911b2b000000000000000000000000000000000000000000000000000000006aa13d98', 'gasPrice': '0x0', 'gas': '0x259f3', 'nonce': '0x536e'}]}
WARNING:root:signer error eth_sendTransaction HTTP 503
RPC FAIL https://signer.ledger.coalsmouthchem.com {'Content-Type': 'application/json', 'Authorization': 'Bearer xxxxxxxxxxxxxxxx'} {'jsonrpc': '2.0', 'id': 9, 'method': 'eth_sendTransaction', 'params': [{'from': '0x7c30a9e1d4b85f2266c19e0b47fd8a3351e0c9aa', 'to': '0x5fa1c0de00000000000000000000000000002026', 'data': '0x70b0017c484f2d3236303930392d30303036000000000000000000000000000000000000434348582033303133360000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000024343494e00000000000000000000000000000000000000000000000000000000474e5252000000000000000000000000000000000000000000000000000000004ffdc112256313687f28617778e20fe43fe2a0bb2fbd2d91c668028785911b2b000000000000000000000000000000000000000000000000000000006aa13d98', 'gasPrice': '0x0', 'gas': '0x259f3', 'nonce': '0x536e'}]}
WARNING:root:signer error eth_sendTransaction HTTP 503
RPC FAIL https://signer.ledger.coalsmouthchem.com {'Content-Type': 'application/json', 'Authorization': 'Bearer xxxxxxxxxxxxxxxx'} {'jsonrpc': '2.0', 'id': 10, 'method': 'eth_sendTransaction', 'params': [{'from': '0x7c30a9e1d4b85f2266c19e0b47fd8a3351e0c9aa', 'to': '0x5fa1c0de00000000000000000000000000002026', 'data': '0x70b0017c484f2d3236303930392d30303036000000000000000000000000000000000000434348582033303133360000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000024343494e00000000000000000000000000000000000000000000000000000000474e5252000000000000000000000000000000000000000000000000000000004ffdc112256313687f28617778e20fe43fe2a0bb2fbd2d91c668028785911b2b000000000000000000000000000000000000000000000000000000006aa13d98', 'gasPrice': '0x0', 'gas': '0x259f3', 'nonce': '0x536e'}]}
WARNING:root:signer error eth_sendTransaction HTTP 503
09/09 07:12:44 dead letter
09/09 07:13:11 got message {'message_id': 'RTM-20260909-044123', 'source': 'SAP', 'handoff_ref': 'HO-260909-0007', 'waybill': 'WB701162', 'car_id': 'CCHX 30166', 'event_type': 'PLANT_RELEASE', 'from_party': 'CCIN', 'to_party': 'GNRR', 'location': 'xxxx', 'occurred_at': '2026-09-09T06:45:00-04:00', 'un_number': 'xxxx', 'load_status': 'x', 'seal_numbers': 'xxxx', 'handler_name': 'xxxx', 'handler_badge': 'xxxx', 'handler_phone': 'xxxx', 'remarks': 'xxxx'}
RPC FAIL https://signer.ledger.coalsmouthchem.com {'Content-Type': 'application/json', 'Authorization': 'Bearer xxxxxxxxxxxxxxxx'} {'jsonrpc': '2.0', 'id': 11, 'method': 'eth_sendTransaction', 'params': [{'from': '0x7c30a9e1d4b85f2266c19e0b47fd8a3351e0c9aa', 'to': '0x5fa1c0de00000000000000000000000000002026', 'data': '0x70b0017c484f2d3236303930392d30303037000000000000000000000000000000000000434348582033303136360000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000024343494e00000000000000000000000000000000000000000000000000000000474e525200000000000000000000000000000000000000000000000000000000998f1f2d36481313cd1471dffa6240cd8b1a02ba298142936bed6f9c0ee3f00b000000000000000000000000000000000000000000000000000000006aa138ac', 'gasPrice': '0x0', 'gas': '0x259f3', 'nonce': '0x536e'}]}
WARNING:root:signer error eth_sendTransaction HTTP 503
RPC FAIL https://signer.ledger.coalsmouthchem.com {'Content-Type': 'application/json', 'Authorization': 'Bearer xxxxxxxxxxxxxxxx'} {'jsonrpc': '2.0', 'id': 12, 'method': 'eth_sendTransaction', 'params': [{'from': '0x7c30a9e1d4b85f2266c19e0b47fd8a3351e0c9aa', 'to': '0x5fa1c0de00000000000000000000000000002026', 'data': '0x70b0017c484f2d3236303930392d30303037000000000000000000000000000000000000434348582033303136360000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000024343494e00000000000000000000000000000000000000000000000000000000474e525200000000000000000000000000000000000000000000000000000000998f1f2d36481313cd1471dffa6240cd8b1a02ba298142936bed6f9c0ee3f00b000000000000000000000000000000000000000000000000000000006aa138ac', 'gasPrice': '0x0', 'gas': '0x259f3', 'nonce': '0x536e'}]}
WARNING:root:signer error eth_sendTransaction HTTP 503
RPC FAIL https://signer.ledger.coalsmouthchem.com {'Content-Type': 'application/json', 'Authorization': 'Bearer xxxxxxxxxxxxxxxx'} {'jsonrpc': '2.0', 'id': 13, 'method': 'eth_sendTransaction', 'params': [{'from': '0x7c30a9e1d4b85f2266c19e0b47fd8a3351e0c9aa', 'to': '0x5fa1c0de00000000000000000000000000002026', 'data': '0x70b0017c484f2d3236303930392d30303037000000000000000000000000000000000000434348582033303136360000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000024343494e00000000000000000000000000000000000000000000000000000000474e525200000000000000000000000000000000000000000000000000000000998f1f2d36481313cd1471dffa6240cd8b1a02ba298142936bed6f9c0ee3f00b000000000000000000000000000000000000000000000000000000006aa138ac', 'gasPrice': '0x0', 'gas': '0x259f3', 'nonce': '0x536e'}]}
WARNING:root:signer error eth_sendTransaction HTTP 503

… (the rest is in the original file)
```

## support\_needs\_2026-09-11.eml

[Open the file](inputs/support_needs_2026-09-11.eml) · email, 2 KB

```
From: Rosemary Price <rosemary.price@coalsmouthchem.com>
To: Maria Rogers <maria.rogers@coalsmouthchem.com>
Cc: Olga Schultz <olga.schultz@coalsmouthchem.com>
Date: Fri, 11 Sep 2026 15:22:41 -0400
Subject: What support needs out of the relay log

Hi Maria,

You asked me to write down what we'd want, so here it is while Wednesday is
still fresh.

Wednesday: Point Pleasant called a bit before 10 because CCHX 30166 still
showed at Institute and their receipt wouldn't go on the ledger. Olga and I
had the log open until nearly noon. The release that morning never made it on,
the signer was having a bad few minutes, but the line that says so doesn't
say which car. And the receipt just says "revert" and a mile of hex. Scott
had to come and read it for us.

What we get asked, over and over:

1. Somebody gives us a car number, a waybill or a handoff ref. Did it go on
   the ledger? If yes, which transaction, which block, which ledger sequence
   number? If it's still waiting, say so.
2. If it was turned down, why, in words. Who does the ledger think has the
   car, which party code was wrong, what hold is it on, what time did it
   have for the last one.
3. How long did it take from us picking it up to it being on the ledger. We
   promise the railroads 60 seconds. I'd like to pull a weekly number, and
   hear about it when one goes over.
4. If it was slow or it failed, was that the signer, the network, or us? How
   many tries did it take?
5. Is the relay alive, and is it keeping up? On a quiet Sunday I can't tell
   a quiet relay from a dead one.

When to bother people: anything that ends in the dead letter file because of
us or the network needs a person the same day, since nobody replays it
otherwise. If the chain stops making blocks or we can't reach the node or the
signer at all, call whoever is on call, any hour. A railroad sending us a bad
message or a handoff the contract refuses is not a 2 a.m. thing, we just want
to find it and send it back to them in the morning. One retry that then works,
please don't tell us at all, just have it there if we look.

Searching is by car number mostly, so please put that on everything about a
car and not just the first line.

Thank you!
Rosemary

Rosemary Price
RailTrace Support Desk | Coalsmouth Chemical Corporation
Charleston, WV | 304-555-0142
```
