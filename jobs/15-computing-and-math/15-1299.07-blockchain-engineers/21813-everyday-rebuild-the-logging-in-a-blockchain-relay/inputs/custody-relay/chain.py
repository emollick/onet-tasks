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
