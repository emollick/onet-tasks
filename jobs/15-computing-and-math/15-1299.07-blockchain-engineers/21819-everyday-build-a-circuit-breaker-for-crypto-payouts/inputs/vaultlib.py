"""
vaultlib.py - shared bits for the payout service

  settings     load_settings()
  database     open_db() and a few queries
  texts        text_people()
  vault        LiveVault (Base mainnet, needs web3) and FakeVault (recordings, no network)

Money: the database keeps US cents, the chain keeps USDC base units (6 decimals).
$1.00 = 100 cents = 1_000_000 units.  Use cents_to_units / units_to_cents.

Times: everything stored is UTC.  The office is America/Los_Angeles.
"""
from __future__ import annotations

import json
import os
import sqlite3
import tomllib
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

OVERLAP_BLOCKS = 10     # each poll re-reads this many blocks, see LiveVault.poll
PAYOUT_EVENTS = ("PayoutSent",)
ROLE_EVENTS = ("OperatorChanged", "GuardianChanged", "OwnershipTransferred")


class VaultError(Exception):
    """The node or the contract said no, and nothing was broadcast."""


class SendTimeout(Exception):
    """We broadcast it and never heard back.  It may or may not have landed."""

    def __init__(self, tx_hash: str):
        super().__init__(f"no receipt for {tx_hash}")
        self.tx_hash = tx_hash


# ---------------------------------------------------------------- small things

def load_settings(path: str | Path = "settings.toml") -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)


def parse_t(s: str | None) -> datetime | None:
    return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def fmt_t(t: datetime) -> str:
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def cents_to_units(cents: int) -> int:
    return cents * 10_000


def units_to_cents(units: int) -> int:
    return units // 10_000


def ref_to_hex(request_id: str) -> str:
    """Request id -> the bytes32 we pass as ref.  Plain ASCII, zero padded on the right."""
    raw = request_id.encode("ascii")
    if len(raw) > 32:
        raise ValueError(f"request id too long: {request_id}")
    return "0x" + raw.ljust(32, b"\0").hex()


def hex_to_ref(h: str) -> str | None:
    """bytes32 -> request id, or None if it isn't readable ASCII (so it isn't one of ours)."""
    try:
        s = bytes.fromhex(h.removeprefix("0x")).rstrip(b"\0").decode("ascii")
    except (ValueError, UnicodeDecodeError):
        return None
    return s if s and s.isprintable() else None


# ---------------------------------------------------------------- database

def open_db(path: str | Path) -> sqlite3.Connection:
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    return db


def approved_requests(db: sqlite3.Connection) -> list[sqlite3.Row]:
    """Approved and not sent yet, oldest approval first."""
    return db.execute(
        "SELECT * FROM payout_requests WHERE status='approved' ORDER BY approved_at, request_id"
    ).fetchall()


def set_status(db: sqlite3.Connection, request_id: str, status: str, **cols) -> None:
    names = ["status", *cols]
    db.execute(
        f"UPDATE payout_requests SET {', '.join(n + '=?' for n in names)} WHERE request_id=?",
        [status, *cols.values(), request_id],
    )
    db.commit()


# ---------------------------------------------------------------- texts

def text_people(settings: dict, names: list[str], message: str) -> None:
    """Send one SMS to each name.  Raises on failure, so wrap it if you can't afford that.
    The gateway cuts messages off at 320 characters."""
    a = settings["alerts"]
    for name in names:
        body = json.dumps({"to": a["phones"][name], "text": message[:320]}).encode()
        req = urllib.request.Request(
            a["gateway"], data=body,
            headers={"Content-Type": "application/json",
                     "Authorization": "Bearer " + os.environ["SMS_TOKEN"]})
        urllib.request.urlopen(req, timeout=10).read()


# ---------------------------------------------------------------- what a poll looks like

@dataclass(frozen=True)
class Event:
    block: int
    t: datetime             # block time
    tx: str
    log_index: int
    name: str               # PayoutSent, Deposited, OwnerWithdrawal, OperatorChanged, ...
    args: dict              # addresses lower case, amounts int (USDC units), ref as 0x hex


@dataclass(frozen=True)
class Poll:
    t: datetime             # our clock
    ok: bool
    head: int | None = None
    head_t: datetime | None = None
    bal: int | None = None  # USDC.balanceOf(vault), units
    paused: bool | None = None
    events: list[Event] = field(default_factory=list)
    err: str | None = None


def poll_to_dict(p: Poll) -> dict:
    if not p.ok:
        return {"t": fmt_t(p.t), "ok": False, "err": p.err}
    return {
        "t": fmt_t(p.t), "ok": True, "head": p.head, "head_t": fmt_t(p.head_t),
        "bal": str(p.bal), "paused": p.paused,
        "ev": [{"b": e.block, "bt": fmt_t(e.t), "tx": e.tx, "i": e.log_index, "n": e.name,
                "a": {k: str(v) for k, v in e.args.items()}} for e in p.events],
    }


def poll_from_dict(d: dict) -> Poll:
    if not d["ok"]:
        return Poll(t=parse_t(d["t"]), ok=False, err=d.get("err"))
    evs = []
    for e in d["ev"]:
        args = dict(e["a"])
        if "amount" in args:
            args["amount"] = int(args["amount"])
        evs.append(Event(e["b"], parse_t(e["bt"]), e["tx"], e["i"], e["n"], args))
    return Poll(parse_t(d["t"]), True, d["head"], parse_t(d["head_t"]), int(d["bal"]), d["paused"], evs)


def read_feed(path: str | Path):
    """Yield Polls from an exported feed log.

    The service polls every 15 s.  The export leaves out quiet polls (good, nothing in them)
    because a month is 170,000 lines.  It keeps every failed poll, every poll with events in it,
    every poll where the balance looked off, the poll just before any of those, the 10 minutes
    after a failed or off one, and the first poll of each hour.  So a gap between two good lines
    means all was quiet, not that the feed was down.

    The first line is a header and is skipped.
    """
    with open(path, encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            if "export" in d:
                continue
            yield poll_from_dict(d)


# ---------------------------------------------------------------- the live vault

ABI = json.loads("""[
 {"type":"function","name":"payout","stateMutability":"nonpayable","outputs":[],
  "inputs":[{"name":"ref","type":"bytes32"},{"name":"to","type":"address"},{"name":"amount","type":"uint256"}]},
 {"type":"function","name":"pause","stateMutability":"nonpayable","inputs":[],"outputs":[]},
 {"type":"function","name":"paused","stateMutability":"view","inputs":[],"outputs":[{"name":"","type":"bool"}]},
 {"type":"event","name":"PayoutSent","anonymous":false,"inputs":[{"name":"ref","type":"bytes32","indexed":true},{"name":"to","type":"address","indexed":true},{"name":"amount","type":"uint256","indexed":false}]},
 {"type":"event","name":"Deposited","anonymous":false,"inputs":[{"name":"from","type":"address","indexed":true},{"name":"buyerRef","type":"bytes32","indexed":true},{"name":"amount","type":"uint256","indexed":false}]},
 {"type":"event","name":"OwnerWithdrawal","anonymous":false,"inputs":[{"name":"to","type":"address","indexed":true},{"name":"amount","type":"uint256","indexed":false}]},
 {"type":"event","name":"OperatorChanged","anonymous":false,"inputs":[{"name":"previous","type":"address","indexed":true},{"name":"current","type":"address","indexed":true}]},
 {"type":"event","name":"GuardianChanged","anonymous":false,"inputs":[{"name":"previous","type":"address","indexed":true},{"name":"current","type":"address","indexed":true}]},
 {"type":"event","name":"OwnershipTransferred","anonymous":false,"inputs":[{"name":"previous","type":"address","indexed":true},{"name":"current","type":"address","indexed":true}]},
 {"type":"event","name":"Paused","anonymous":false,"inputs":[{"name":"by","type":"address","indexed":true}]},
 {"type":"event","name":"Unpaused","anonymous":false,"inputs":[{"name":"by","type":"address","indexed":true}]}
]""")
ERC20_ABI = json.loads("""[{"type":"function","name":"balanceOf","stateMutability":"view",
 "inputs":[{"name":"a","type":"address"}],"outputs":[{"name":"","type":"uint256"}]}]""")


class LiveVault:
    """key_env names the environment variable that holds the private key:
    OPERATOR_KEY for the payout worker, GUARDIAN_KEY for anything that needs pause()."""

    def __init__(self, settings: dict, key_env: str | None = None, rpc: str = "primary"):
        from web3 import Web3
        v = settings["vault"]
        self.w3 = Web3(Web3.HTTPProvider(settings["rpc"][rpc], request_kwargs={"timeout": 8}))
        self.address = Web3.to_checksum_address(v["address"])
        self.vault = self.w3.eth.contract(address=self.address, abi=ABI)
        self.usdc = self.w3.eth.contract(address=Web3.to_checksum_address(v["usdc"]), abi=ERC20_ABI)
        self.chain_id = v["chain_id"]
        self.acct = self.w3.eth.account.from_key(os.environ[key_env]) if key_env else None
        self.last_head: int | None = None

    def poll(self) -> Poll:
        """One look at the chain.  Never raises: a failure comes back as Poll(ok=False).

        Starts OVERLAP_BLOCKS back from the last head in case the node was a little behind,
        so the same event normally turns up in two polls running.  (tx, log_index) is unique.
        Balance and logs are separate calls and our provider spreads them over several nodes,
        so once in a while the balance is one poll behind the events.
        """
        now = datetime.now(timezone.utc)
        try:
            head = self.w3.eth.get_block("latest")
            start = (self.last_head or head.number) - OVERLAP_BLOCKS
            events, times = [], {}
            for log in self.w3.eth.get_logs(
                    {"address": self.address, "fromBlock": start, "toBlock": head.number}):
                for ev in self.vault.events:
                    try:
                        d = ev().process_log(log)
                    except Exception:
                        continue
                    n = d["blockNumber"]
                    if n not in times:
                        times[n] = datetime.fromtimestamp(
                            self.w3.eth.get_block(n).timestamp, timezone.utc)
                    events.append(Event(n, times[n], "0x" + d["transactionHash"].hex().removeprefix("0x"),
                                        d["logIndex"], d["event"], _plain(d["args"])))
                    break
            p = Poll(now, True, head.number, datetime.fromtimestamp(head.timestamp, timezone.utc),
                     self.usdc.functions.balanceOf(self.address).call(block_identifier=head.number),
                     self.vault.functions.paused().call(), events)
            self.last_head = head.number
            return p
        except Exception as e:
            return Poll(now, False, err=f"{type(e).__name__}: {e}"[:200])

    def paused(self) -> bool:
        return self.vault.functions.paused().call()

    def send_payout(self, ref: str, to: str, amount: int) -> str:
        from web3 import Web3
        return self._send(self.vault.functions.payout(ref, Web3.to_checksum_address(to), amount))

    def pause(self, fee_multiplier: float = 1.0) -> str:
        """Needs the guardian key.  Reverts (VaultError) if the vault is already paused."""
        return self._send(self.vault.functions.pause(), fee_multiplier)

    def _send(self, call, fee_multiplier: float = 1.0) -> str:
        from web3.exceptions import TimeExhausted
        try:
            tip = int(self.w3.eth.max_priority_fee * fee_multiplier)
            base = self.w3.eth.get_block("latest").baseFeePerGas
            tx = call.build_transaction({
                "from": self.acct.address, "chainId": self.chain_id,
                "nonce": self.w3.eth.get_transaction_count(self.acct.address),
                "maxPriorityFeePerGas": tip,
                "maxFeePerGas": int(2 * base * fee_multiplier) + tip})
            h = self.w3.eth.send_raw_transaction(self.acct.sign_transaction(tx).raw_transaction)
        except Exception as e:
            raise VaultError(f"{type(e).__name__}: {e}") from e
        tx_hash = "0x" + h.hex().removeprefix("0x")
        try:
            r = self.w3.eth.wait_for_transaction_receipt(h, timeout=20)
        except TimeExhausted as e:
            raise SendTimeout(tx_hash) from e
        except Exception as e:
            raise SendTimeout(tx_hash) from e
        if r.status != 1:
            raise VaultError(f"reverted: {tx_hash}")
        return tx_hash


def _plain(args) -> dict:
    out = {}
    for k, v in dict(args).items():
        if isinstance(v, (bytes, bytearray)):
            v = "0x" + bytes(v).hex()
        elif isinstance(v, str):
            v = v.lower()
        out[k] = v
    return out


# ---------------------------------------------------------------- the fake one

class FakeVault:
    """Plays back recorded polls.  Same methods as LiveVault, no network.

    pause_failures=n   the first n pause() calls raise VaultError
    send_timeouts=n    the first n send_payout() calls go out but raise SendTimeout

    Look at .sent, .pause_calls and .is_paused afterwards.
    """

    def __init__(self, polls: list[Poll], pause_failures: int = 0, send_timeouts: int = 0):
        self._polls = list(polls)
        self._i = 0
        self._pause_failures = pause_failures
        self._send_timeouts = send_timeouts
        self.is_paused = False
        self.pause_calls: list[float] = []              # fee multipliers, in order
        self.sent: list[tuple[str, str, int]] = []      # (ref, to, amount)

    @property
    def done(self) -> bool:
        return self._i >= len(self._polls)

    def poll(self) -> Poll:
        p = self._polls[self._i]        # IndexError past the end, check .done
        self._i += 1
        if p.ok and self.is_paused and not p.paused:
            p = Poll(p.t, p.ok, p.head, p.head_t, p.bal, True, p.events, p.err)
        return p

    def paused(self) -> bool:
        return self.is_paused

    def send_payout(self, ref: str, to: str, amount: int) -> str:
        if self.is_paused:
            raise VaultError("reverted: VaultPaused")
        self.sent.append((ref, to, amount))
        tx = "0x" + f"{len(self.sent):064x}"
        if self._send_timeouts > 0:
            self._send_timeouts -= 1
            raise SendTimeout(tx)
        return tx

    def pause(self, fee_multiplier: float = 1.0) -> str:
        self.pause_calls.append(fee_multiplier)
        if self._pause_failures > 0:
            self._pause_failures -= 1
            raise VaultError("replacement transaction underpriced")
        if self.is_paused:
            raise VaultError("reverted: VaultPaused")
        self.is_paused = True
        return "0x" + "fa" * 32
