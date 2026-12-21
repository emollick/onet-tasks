"""
In-memory stand-ins for the cards, the ledger and the stores. Replace these
with the real ones; tss_seal.py does not change.
"""

import json

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, utils
from cryptography.hazmat.primitives.serialization import load_pem_private_key

import tss_seal as t

DAY = 86400


class Card:
    """A PIV card: raw ECDH in slot 9D, signature over a digest in slot 9C.
    Counts uses, so the walkthrough can check rule 5's 'one or two touches'."""

    def __init__(self, entry):
        self.number, self.holder = entry["card"], entry["holder"]
        self._enc = load_pem_private_key(
            entry["encryption"]["private_key_pem"].encode(), None)
        s = entry.get("signing")
        self._sig = s and load_pem_private_key(s["private_key_pem"].encode(), None)
        self.enc_point = t.point_bytes(self._enc.public_key())
        self.enc_fp = t.fingerprint(self.enc_point)
        self.sig_point = self._sig and t.point_bytes(self._sig.public_key())
        self.sig_fp = self._sig and t.fingerprint(self.sig_point)
        self.touches = 0

    def ecdh(self, point):
        self.touches += 1
        return self._enc.exchange(ec.ECDH(), t.load_point(point))

    def sign(self, digest):
        """Returns r||s. A real card uses a fresh random nonce each time. This
        fake uses RFC 6979 so that re-running make_vectors.py gives one file."""
        if not self._sig:
            raise t.Refused("SIGNER_NOT_ALLOWED", "card has no signing key")
        self.touches += 1
        alg = utils.Prehashed(hashes.SHA256())
        try:
            scheme = ec.ECDSA(alg, deterministic_signing=True)
        except TypeError:                       # older cryptography
            scheme = ec.ECDSA(alg)
        return t.sig_from_der(self._sig.sign(digest, scheme))


def load_cards(path):
    with open(path, encoding="utf-8") as f:
        return {c["card"]: Card(c) for c in json.load(f)["cards"]}


class ContractError(Exception):
    """name is the Solidity error name."""
    def __init__(self, name, expected=None):
        super().__init__(name if expected is None else f"{name}({expected})")
        self.name, self.expected = name, expected


class Ledger:
    """RecordRegisterV2 with the same rules, errors and events."""
    RELAYER = "relayer"

    def __init__(self):
        self.latest, self.events, self.now = {}, [], 0

    def record(self, record_id, version, slot_a, slot_b, sender=RELAYER):
        if sender != self.RELAYER:
            raise ContractError("NotRelayer")
        assert all(len(x) == 32 for x in (record_id, slot_a, slot_b))
        e = self.latest.setdefault(record_id, {"version": 0, "closed": False})
        if e["closed"]:
            raise ContractError("RecordClosed")
        if version != e["version"] + 1:
            raise ContractError("WrongVersion", e["version"] + 1)
        e["version"] = version
        self.events.append({"event": "Recorded", "recordId": record_id.hex(),
                            "version": version, "slotA": slot_a.hex(),
                            "slotB": slot_b.hex(), "recordedAt": self.now})

    def close(self, record_id, sender=RELAYER):
        if sender != self.RELAYER:
            raise ContractError("NotRelayer")
        e = self.latest.get(record_id, {"version": 0})
        if e["version"] == 0:
            raise ContractError("UnknownRecord")
        if e["closed"]:
            raise ContractError("RecordClosed")
        e["closed"] = True
        self.events.append({"event": "Closed", "recordId": record_id.hex(),
                            "lastVersion": e["version"], "closedAt": self.now})

    def log(self):
        """The whole event log, as any node operator can read it."""
        return [dict(e) for e in self.events]


class FileHost:
    """Outside vendor. Deleting removes the live copy; backups keep everything."""
    def __init__(self):
        self.live, self.backups = {}, {}

    def put(self, name, data):
        self.live[name] = self.backups[name] = data

    def delete(self, name):
        self.live.pop(name, None)


class KeyShelf:
    """Our Postgres. Deleted rows stay in the nightly backups for 30 days."""
    def __init__(self):
        self.rows, self.deleted = [], []

    def add(self, rows):
        for r in rows:
            assert len(t.canon({**r, "wrapped": r["wrapped"].hex(), "grant_sig":
                                r["grant_sig"] and r["grant_sig"].hex()})) < 8192
        self.rows += rows

    def delete(self, now, test):
        gone = [r for r in self.rows if test(r)]
        self.rows = [r for r in self.rows if not test(r)]
        self.deleted += [(now, r) for r in gone]
        return gone

    def in_backups(self, now):
        return [r for when, r in self.deleted if now < when + 30 * DAY]


class Office:
    """The API and the case system: doc no. -> record ID, and which object holds
    which version. IT runs all of this, so the client trusts none of it."""

    def __init__(self):
        self.ledger, self.host, self.shelf = Ledger(), FileHost(), KeyShelf()
        self.record_ids = {}            # case system: doc no. -> 32 bytes
        self.objects = {}               # (record id, version) -> object name

    def fetch(self, doc_no, card_no, version=None):
        rid = self.record_ids[doc_no]
        version = version or self.ledger.latest[rid]["version"]
        row = next((r for r in self.shelf.rows if r["card"] == card_no
                    and r["record_id"] == rid.hex() and r["version"] == version),
                   None)
        name = self.objects.get((rid, version))
        return {"record_id": rid, "version": version, "key_row": row,
                "sealed_file": self.host.live.get(name, b"")}

    def rows_for(self, doc_no):
        rid = self.record_ids[doc_no].hex()
        return [r for r in self.shelf.rows if r["record_id"] == rid]

    def publish(self, sealed, object_name):
        """5.1 steps 5 to 8: stage, record, then clear out older versions."""
        rid, v = sealed.record_id, sealed.version
        self.host.put(object_name, sealed.file)
        self.shelf.add(sealed.rows)
        self.objects[(rid, v)] = object_name
        self.ledger.record(rid, v, sealed.slotA, sealed.slotB)
        self.purge(rid, keep=v)

    def purge(self, rid, keep=None):
        self.shelf.delete(self.ledger.now, lambda r: r["record_id"] == rid.hex()
                          and r["version"] != keep)
        for (r, v), name in list(self.objects.items()):
            if r == rid and v != keep:
                self.host.delete(name)
                del self.objects[(r, v)]

    def drop_person(self, doc_no, card_no):
        rid = self.record_ids[doc_no].hex()
        self.shelf.delete(self.ledger.now, lambda r: r["record_id"] == rid
                          and r["card"] == card_no)

    # ------------------------------------------------------- 5.8 Destroying
    CLOSE_NOW_LIMIT = 330 * DAY

    def destroy(self, doc_no):
        """Returns True if the ledger entry was closed, False if it is held
        for the year-group close because its age would give away its type."""
        rid = self.record_ids[doc_no]
        self.purge(rid)
        first = next(e for e in self.ledger.events
                     if e["recordId"] == rid.hex())["recordedAt"]
        if self.ledger.now - first < self.CLOSE_NOW_LIMIT:
            self.ledger.close(rid)
            return True
        return False
