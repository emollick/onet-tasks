"""
TSS1 sealing protocol - reference implementation.

Section numbers in comments refer to Sealing_Protocol_Spec.docx.

This module holds only what the desk client does. The ledger, the stores and
the cards are passed in (fakes.py has in-memory versions). The only crypto
dependency is the `cryptography` package.

Every refusal raises Refused with one of the codes in section 5.2.
Nothing from a document is returned until every check has passed.
"""

import json
import os
from dataclasses import dataclass, field

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives import hashes, hmac
from cryptography.hazmat.primitives.asymmetric import ec, utils
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDFExpand
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

P256 = ec.SECP256R1()
MAGIC = b"TSSEAL\x00\x01"          # format name + suite number 1
PAD_BLOCK = 262144                  # sealed contents are padded to 256 KiB
MAX_DOCUMENT = 1 << 30              # 1 GiB; AESGCM takes one message in memory
WRAPPED_LEN = 65 + 48               # HPKE enc + encrypted 32-byte document key

ROLES = {"desk", "corporation", "counsel", "recovery", "it", "register"}
MAY_HOLD = {"desk", "corporation", "counsel", "recovery"}   # may be listed
MAY_FILE = {"desk", "corporation"}                          # may seal version 1


class Refused(Exception):
    def __init__(self, code, detail=""):
        super().__init__(f"{code}: {detail}" if detail else code)
        self.code = code


# ---------------------------------------------------------------- 3. Notation

def H(label, *parts):
    """SHA-256 over label, one zero byte, then the parts."""
    h = hashes.Hash(hashes.SHA256())
    h.update(label.encode("ascii") + b"\x00")
    for p in parts:
        h.update(p)
    return h.finalize()


def sha256(data):
    h = hashes.Hash(hashes.SHA256())
    h.update(data)
    return h.finalize()


def u32(n):
    return n.to_bytes(4, "big")


def canon(obj):
    """Canonical JSON: sorted keys, no spaces, UTF-8. Same bytes as RFC 8785
    for the strings, integers, lists, objects and nulls used here."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def parse_canon(data):
    """Parse, and refuse anything that is not already in canonical form."""
    try:
        obj = json.loads(data.decode("utf-8"))
        ok = isinstance(obj, dict) and canon(obj) == bytes(data)
    except (ValueError, RecursionError):
        ok = False
    if not ok:
        raise Refused("BAD_FORMAT", "not canonical JSON")
    return obj


def need_fields(obj, names, kind):
    if not isinstance(obj, dict) or set(obj) != set(names.split()):
        raise Refused("BAD_FORMAT", f"{kind} has the wrong fields")
    if "type" in obj and (obj["type"] != kind or obj["v"] != 1):
        raise Refused("BAD_FORMAT", f"not a {kind} v1")


def unhex(s, n):
    if not isinstance(s, str) or len(s) != 2 * n or s != s.lower():
        raise Refused("BAD_FORMAT", "bad hex field")
    try:
        return bytes.fromhex(s)
    except ValueError:
        raise Refused("BAD_FORMAT", "bad hex field") from None


# ------------------------------------------------------------ keys and cards

def load_point(raw):
    """Load an uncompressed P-256 point. Rejects points not on the curve."""
    try:
        if len(raw) != 65 or raw[0] != 4:
            raise ValueError
        return ec.EllipticCurvePublicKey.from_encoded_point(P256, raw)
    except ValueError:
        raise Refused("BAD_FORMAT", "not a P-256 point") from None


def point_bytes(pub):
    return pub.public_bytes(Encoding.X962, PublicFormat.UncompressedPoint)


def fingerprint(raw_point):
    """SHA-256 of the SPKI, as printed in the card register."""
    return sha256(load_point(raw_point).public_bytes(
        Encoding.DER, PublicFormat.SubjectPublicKeyInfo)).hex()


def sig_from_der(der):
    r, s = utils.decode_dss_signature(der)
    return r.to_bytes(32, "big") + s.to_bytes(32, "big")


def verify_sig(raw_pub, digest, sig, what):
    try:
        if len(sig) != 64:
            raise InvalidSignature
        der = utils.encode_dss_signature(int.from_bytes(sig[:32], "big"),
                                         int.from_bytes(sig[32:], "big"))
        load_point(raw_pub).verify(der, digest,
                                   ec.ECDSA(utils.Prehashed(hashes.SHA256())))
    except InvalidSignature:
        raise Refused("BAD_SIGNATURE", what) from None


class SystemRandom:
    """Live source of random values. The names are used only by the test source."""
    def bytes(self, name, n):
        return os.urandom(n)

    def ephemeral(self, name):
        return ec.generate_private_key(P256)


# -------------------------------------------------------- 4.1 Card register

REG_FIELDS = "type v seq signed_by cards"
CARD_FIELDS = ("card holder organization role status issued lost_at "
               "enc_key sig_key")


class Register:
    """A card register whose signature has been checked against the pinned key."""

    def __init__(self, text, signature, pinned_fp, minimum_seq=0):
        try:
            body = parse_canon(text)
            need_fields(body, REG_FIELDS, "tss.card-register")
            self.seq = body["seq"]
            self.cards = {}
            for c in body["cards"]:
                need_fields(c, CARD_FIELDS, "card")
                if c["role"] not in ROLES or c["card"] in self.cards:
                    raise Refused("BAD_FORMAT", "card entry")
                self.cards[c["card"]] = c
            signer = self.cards[body["signed_by"]]
            key = unhex(signer["sig_key"], 65)
            if signer["role"] != "register" or fingerprint(key) != pinned_fp:
                raise Refused("BAD_FORMAT", "not signed off by the pinned card")
            verify_sig(key, H("TSS1/sign-register", text), signature, "register")
        except (Refused, KeyError, TypeError) as e:
            raise Refused("BAD_REGISTER", str(e)) from None
        if self.seq < minimum_seq:
            raise Refused("STALE_REGISTER", "older than one already seen")

    def holder_card(self, card_no):
        """A card that may be given a key row right now."""
        c = self.cards.get(card_no)
        if not c or c["status"] != "active" or c["role"] not in MAY_HOLD:
            raise Refused("CARD_NOT_ELIGIBLE", card_no)
        return c

    def may_sign(self, card_no, roles):
        """Checked by the signer's own client before it signs anything."""
        c = self.cards.get(card_no)
        if not c or c["status"] != "active" or c["role"] not in roles:
            raise Refused("SIGNER_NOT_ALLOWED", card_no)

    def signer(self, card_no, key_fp, roles, at):
        """A card whose signature, on the ledger at time `at`, counts."""
        c = self.cards.get(card_no)
        if not c or c["role"] not in roles or not c["sig_key"]:
            raise Refused("SIGNER_NOT_ALLOWED", card_no)
        key = unhex(c["sig_key"], 65)
        if fingerprint(key) != key_fp:
            raise Refused("SIGNER_NOT_ALLOWED", "key is not this card's")
        if (c["status"] == "spare" or at < c["issued"]
                or (c["lost_at"] is not None and at >= c["lost_at"])):
            raise Refused("SIGNER_NOT_VALID_THEN", card_no)
        return key


# ------------------------------------- 4.5 Key rows: HPKE base mode, RFC 9180
# KEM 0x0010 DHKEM(P-256, HKDF-SHA256), KDF 0x0001 HKDF-SHA256, AEAD 0x0002
# AES-256-GCM. Written out from the RFC because a card gives back only the raw
# ECDH result. tests.py checks it both ways against cryptography's own HPKE.

KEM_ID = b"KEM" + b"\x00\x10"
HPKE_ID = b"HPKE" + b"\x00\x10" + b"\x00\x01" + b"\x00\x02"


def _extract(suite, salt, label, ikm):
    h = hmac.HMAC(salt or bytes(32), hashes.SHA256())
    h.update(b"HPKE-v1" + suite + label + ikm)
    return h.finalize()


def _expand(suite, prk, label, info, n):
    info = n.to_bytes(2, "big") + b"HPKE-v1" + suite + label + info
    return HKDFExpand(hashes.SHA256(), n, info).derive(prk)


def hpke_keys(ecdh_x, enc, recipient_point, info):
    prk = _extract(KEM_ID, b"", b"eae_prk", ecdh_x)
    shared = _expand(KEM_ID, prk, b"shared_secret", enc + recipient_point, 32)
    context = (b"\x00" + _extract(HPKE_ID, b"", b"psk_id_hash", b"")
               + _extract(HPKE_ID, b"", b"info_hash", info))
    secret = _extract(HPKE_ID, shared, b"secret", b"")
    return {"shared_secret": shared,
            "key": _expand(HPKE_ID, secret, b"key", context, 32),
            "base_nonce": _expand(HPKE_ID, secret, b"base_nonce", context, 12)}


def row_info(record_id, version, enc_key_fp):
    return (b"TSS1/key-row\x00" + record_id + u32(version)
            + bytes.fromhex(enc_key_fp))


def wrap_key(dek, recipient_point, info, eph, trace=None):
    ecdh_x = eph.exchange(ec.ECDH(), load_point(recipient_point))
    enc = point_bytes(eph.public_key())
    k = hpke_keys(ecdh_x, enc, recipient_point, info)
    if trace is not None:
        trace.update(ephemeral_private=eph.private_numbers().private_value
                     .to_bytes(32, "big"), ecdh_x=ecdh_x, info=info, **k)
    return enc + AESGCM(k["key"]).encrypt(k["base_nonce"], dek, b"")


def unwrap_key(card, wrapped, info):
    """One ECDH on the card: one PIN entry, one touch."""
    if len(wrapped) != WRAPPED_LEN:
        raise Refused("KEY_ROW_FAILS", "wrong length")
    enc, ct = wrapped[:65], wrapped[65:]
    try:
        load_point(enc)
        k = hpke_keys(card.ecdh(enc), enc, card.enc_point, info)
        return AESGCM(k["key"]).decrypt(k["base_nonce"], ct, b"")
    except (InvalidTag, Refused):
        raise Refused("KEY_ROW_FAILS") from None


# ------------------------------------------------------------ 4.4 Sealed file

def file_aad(record_id, version):
    return b"TSS1/file\x00" + MAGIC + record_id + u32(version)


def build_file(dek, nonce, record_id, version, contents, document):
    c = canon(contents)
    body = u32(len(c)) + c + document
    body += bytes(-len(body) % PAD_BLOCK)
    return MAGIC + nonce + AESGCM(dek).encrypt(nonce, body,
                                               file_aad(record_id, version))


def open_file(dek, sealed, record_id, version):
    """Returns (contents, everything after the contents)."""
    if len(sealed) < 36 or sealed[:8] != MAGIC:
        raise Refused("FILE_FAILS", "not a TSS1 sealed file")
    try:
        body = AESGCM(dek).decrypt(sealed[8:20], memoryview(sealed)[20:],
                                   file_aad(record_id, version))
    except InvalidTag:
        raise Refused("FILE_FAILS") from None
    if len(body) < 4 or len(body) % PAD_BLOCK:
        raise Refused("BAD_FORMAT", "sealed contents")
    n = int.from_bytes(body[:4], "big")
    return parse_canon(body[4:4 + n]), memoryview(body)[4 + n:]


# ---------------------------------- 4.2, 4.3, 4.6 Statements, hashes and slots

FILING_FIELDS = ("type v record_id filed_version doc_no doc_type title matter "
                 "corporation file_name filed_on doc_sha256 doc_bytes "
                 "signer signer_key")
SEAL_FIELDS = ("type v record_id version filed_version filing_hash cards "
               "register_seq signer signer_key")
GRANT_FIELDS = "type v record_id version card card_key signer signer_key"
CONTENT_FIELDS = ("filing filing_sig filing_salt origin_salt "
                  "seal seal_sig seal_salt")


def filing_hash(filing, sig):
    return H("TSS1/filing-record", sig, canon(filing))


def seal_hash(seal, sig):
    return H("TSS1/seal-record", sig, canon(seal))


def slot_a(salt, f_hash):
    return H("TSS1/slotA", salt, f_hash)


def slot_b(salt, s_hash):
    return H("TSS1/slotB", salt, s_hash)


# --------------------------------------------------------- 4.6 Reading the ledger

@dataclass
class RecordState:
    version: int
    closed: bool
    recorded: dict        # version -> its Recorded event


def ledger_state(logs, record_id):
    """logs: the full contract event log from two nodes run by different
    organizations. Ask for the whole log, never for one record (section 5.2)."""
    if len(logs) < 2:
        raise Refused("LEDGER_DISAGREES", "need logs from two nodes")
    rid = record_id.hex()
    views = [[e for e in log if e["recordId"] == rid] for log in logs]
    if any(v != views[0] for v in views[1:]):
        raise Refused("LEDGER_DISAGREES", "nodes differ on this record")
    rec = {e["version"]: e for e in views[0] if e["event"] == "Recorded"}
    if not rec:
        raise Refused("UNKNOWN_RECORD")
    return RecordState(max(rec), any(e["event"] == "Closed" for e in views[0]),
                       rec)


# ---------------------------------------------------------------- 5.1 Sealing

@dataclass
class Sealed:
    """Everything a sealing produces. trace holds intermediate values for the
    test vectors and is never stored in live use."""
    record_id: bytes
    version: int
    file: bytes
    rows: list
    slotA: bytes
    slotB: bytes
    trace: dict = field(default_factory=dict)


def key_row(record_id, version, card_entry, dek, rng, tag, trace=None):
    point = unhex(card_entry["enc_key"], 65)
    info = row_info(record_id, version, fingerprint(point))
    return {"record_id": record_id.hex(), "version": version,
            "card": card_entry["card"],
            "wrapped": wrap_key(dek, point, info,
                                rng.ephemeral(f"{tag}/ephemeral/{card_entry['card']}"),
                                trace),
            "grant": None, "grant_sig": None}


def _seal(register, signer, record_id, version, filing, filing_sig, origin_salt,
          document, card_nos, rng, tag):
    """Shared by first sealing, replacing and re-sealing."""
    card_nos = sorted(set(card_nos))
    entries = [register.holder_card(c) for c in card_nos]
    if not any(e["role"] == "recovery" for e in entries):
        raise Refused("CARD_NOT_ELIGIBLE", "the recovery card must be listed")
    if len(document) > MAX_DOCUMENT:
        raise Refused("BAD_FORMAT", "document too large")

    dek = rng.bytes(f"{tag}/document_key", 32)
    nonce = rng.bytes(f"{tag}/file_nonce", 12)
    filing_salt = rng.bytes(f"{tag}/filing_salt", 32)
    seal_salt = rng.bytes(f"{tag}/seal_salt", 32)

    f_hash = filing_hash(filing, filing_sig)
    seal = {"type": "tss.seal", "v": 1, "record_id": record_id.hex(),
            "version": version, "filed_version": filing["filed_version"],
            "filing_hash": f_hash.hex(),
            "cards": [{"card": e["card"],
                       "card_key": fingerprint(bytes.fromhex(e["enc_key"]))}
                      for e in entries],
            "register_seq": register.seq,
            "signer": signer.number, "signer_key": signer.sig_fp}
    seal_sig = signer.sign(H("TSS1/sign-seal", canon(seal)))
    s_hash = seal_hash(seal, seal_sig)

    contents = {"filing": filing, "filing_sig": filing_sig.hex(),
                "filing_salt": filing_salt.hex(),
                "origin_salt": (origin_salt or filing_salt).hex(),
                "seal": seal, "seal_sig": seal_sig.hex(),
                "seal_salt": seal_salt.hex()}
    sealed = build_file(dek, nonce, record_id, version, contents, document)

    rows, row_traces = [], {}
    for e in entries:
        t = row_traces[e["card"]] = {}
        rows.append(key_row(record_id, version, e, dek, rng, tag, t))
    return Sealed(record_id, version, sealed, rows,
                  slot_a(filing_salt, f_hash), slot_b(seal_salt, s_hash),
                  {"document_key": dek, "file_nonce": nonce,
                   "filing_salt": filing_salt, "seal_salt": seal_salt,
                   "contents": contents, "filing_hash": f_hash,
                   "seal_hash": s_hash, "rows": row_traces})


def seal_new(register, signer, record_id, version, details, document, card_nos,
             rng=None, tag=""):
    """First sealing (version 1) or a replacement paper (version > 1).
    details: doc_no, doc_type, title, matter, corporation, file_name, filed_on."""
    register.may_sign(signer.number, MAY_FILE if version == 1 else {"desk"})
    filing = {"type": "tss.filing", "v": 1, "record_id": record_id.hex(),
              "filed_version": version, **details,
              "doc_sha256": sha256(document).hex(), "doc_bytes": len(document),
              "signer": signer.number, "signer_key": signer.sig_fp}
    need_fields(filing, FILING_FIELDS, "tss.filing")
    filing_sig = signer.sign(H("TSS1/sign-filing", canon(filing)))
    return _seal(register, signer, record_id, version, filing, filing_sig, None,
                 document, card_nos, rng or SystemRandom(), tag)


def reseal(register, signer, opened, card_nos, rng=None, tag=""):
    """Housekeeping: same paper and same filing, new key, new version."""
    register.may_sign(signer.number, {"desk"})
    c = opened.contents
    return _seal(register, signer, opened.record_id, opened.version + 1,
                 c["filing"], bytes.fromhex(c["filing_sig"]),
                 bytes.fromhex(c["origin_salt"]), opened.document, card_nos,
                 rng or SystemRandom(), tag)


# ---------------------------------------------------------------- 5.2 Opening

@dataclass
class Opened:
    record_id: bytes
    version: int
    document: bytes
    contents: dict
    document_key: bytes
    filed_by: str
    filed_org: str
    filed_card: str
    filed_recorded_at: int
    sealed_by: str


def check_filing(register, filing, filing_sig, origin_salt, state, record_id):
    """Who filed it, and that it was on the ledger while their card was good.
    Also what a reader runs on a filing proof shown by someone else (5.3)."""
    need_fields(filing, FILING_FIELDS, "tss.filing")
    if filing["record_id"] != record_id.hex():
        raise Refused("WRONG_DOCUMENT", "filing is for another record")
    event = state.recorded.get(filing["filed_version"])
    if not event or event["slotA"] != slot_a(
            origin_salt, filing_hash(filing, filing_sig)).hex():
        raise Refused("SLOT_MISMATCH", "filing was not recorded as claimed")
    roles = MAY_FILE if filing["filed_version"] == 1 else {"desk"}
    key = register.signer(filing["signer"], filing["signer_key"], roles,
                          event["recordedAt"])
    verify_sig(key, H("TSS1/sign-filing", canon(filing)), filing_sig, "filing")
    return register.cards[filing["signer"]], event["recordedAt"]


def check_grant(register, row, card_key):
    """A key row added after sealing must carry a records-desk grant."""
    g = row.get("grant")
    if not g:
        return False
    try:
        need_fields(g, GRANT_FIELDS, "tss.grant")
        if (g["record_id"], g["version"], g["card"], g["card_key"]) != (
                row["record_id"], row["version"], row["card"], card_key):
            return False
        by = register.cards.get(g["signer"])
        if not by or by["status"] != "active":
            return False
        key = register.signer(g["signer"], g["signer_key"], {"desk"},
                              by["issued"])
        verify_sig(key, H("TSS1/sign-grant", canon(g)), row["grant_sig"], "grant")
    except (Refused, TypeError):
        return False
    return True


def open_document(card, register, logs, doc_no, package, highest_seen=None):
    """package: what the API hands back for doc_no:
    record_id (32 bytes), version, sealed_file, key_row.
    highest_seen: dict record_id hex -> highest version this client has seen."""
    record_id, version = package["record_id"], package["version"]
    rid = record_id.hex()

    # 1. The ledger says which version is current.
    state = ledger_state(logs, record_id)
    if state.closed:
        raise Refused("RECORD_CLOSED")
    if version != state.version:
        raise Refused("NOT_CURRENT", f"ledger has version {state.version}")
    if highest_seen is not None and version < highest_seen.get(rid, 0):
        raise Refused("NOT_CURRENT", "a later version was seen before")

    # 2. Key row, then file.
    row = package["key_row"]
    if not row:
        raise Refused("NO_KEY_ROW")
    dek = unwrap_key(card, row["wrapped"], row_info(record_id, version, card.enc_fp))
    c, rest = open_file(dek, package["sealed_file"], record_id, version)

    # 3. This sealing is the one on the ledger, and a permitted card made it.
    need_fields(c, CONTENT_FIELDS, "contents")
    filing, seal = c["filing"], c["seal"]
    need_fields(filing, FILING_FIELDS, "tss.filing")
    need_fields(seal, SEAL_FIELDS, "tss.seal")
    filing_sig, seal_sig = unhex(c["filing_sig"], 64), unhex(c["seal_sig"], 64)
    event = state.recorded[version]
    if seal["record_id"] != rid or seal["version"] != version:
        raise Refused("SLOT_MISMATCH", "seal is for another record or version")
    f_hash = filing_hash(filing, filing_sig)
    if (seal["filing_hash"] != f_hash.hex()
            or seal["filed_version"] != filing["filed_version"]
            or event["slotA"] != slot_a(unhex(c["filing_salt"], 32), f_hash).hex()
            or event["slotB"] != slot_b(unhex(c["seal_salt"], 32),
                                        seal_hash(seal, seal_sig)).hex()):
        raise Refused("SLOT_MISMATCH")
    key = register.signer(seal["signer"], seal["signer_key"],
                          MAY_FILE if version == 1 else {"desk"},
                          event["recordedAt"])
    verify_sig(key, H("TSS1/sign-seal", canon(seal)), seal_sig, "seal")
    if filing["filed_version"] == version and filing["signer"] != seal["signer"]:
        raise Refused("SIGNER_NOT_ALLOWED", "a new filing is sealed by its filer")
    if seal["register_seq"] > register.seq:
        raise Refused("STALE_REGISTER", "sealed under a newer card register")

    # 4. Who filed it.
    filer, filed_at = check_filing(register, filing, filing_sig,
                                   unhex(c["origin_salt"], 32), state, record_id)

    # 5. It is the paper asked for, whole and unaltered.
    if filing["doc_no"] != doc_no:
        raise Refused("WRONG_DOCUMENT", f"this is {filing['doc_no']}")
    n = filing["doc_bytes"]
    if type(n) is not int or not 0 <= n <= len(rest):
        raise Refused("DOCUMENT_MISMATCH")
    document = bytes(rest[:n])
    if (sha256(document).hex() != filing["doc_sha256"]
            or len(rest) - n >= PAD_BLOCK or any(rest[n:])):
        raise Refused("DOCUMENT_MISMATCH")

    # 6. The desk put this card on the document.
    if ({"card": card.number, "card_key": card.enc_fp} not in seal["cards"]
            and not check_grant(register, row, card.enc_fp)):
        raise Refused("NOT_LISTED")

    if highest_seen is not None:
        highest_seen[rid] = version
    return Opened(record_id, version, document, c, dek, filer["holder"],
                  filer["organization"], filer["card"], filed_at,
                  register.cards[seal["signer"]]["holder"])


# ------------------------------------------------- 5.3 Showing who filed it

def filing_proof(opened):
    c = opened.contents
    return {k: c[k] for k in ("filing", "filing_sig", "origin_salt")}


def check_filing_proof(register, logs, proof):
    """Returns (filer's register entry, time recorded)."""
    need_fields(proof, "filing filing_sig origin_salt", "proof")
    rid = unhex(proof["filing"]["record_id"], 32)
    return check_filing(register, proof["filing"], unhex(proof["filing_sig"], 64),
                        unhex(proof["origin_salt"], 32), ledger_state(logs, rid), rid)


# ----------------------------------------------------------- 5.4 Adding a person

def add_person(register, signer, opened, card_no, rng=None, tag="", trace=None):
    """One new key row. No new file, no ledger entry, nobody else involved."""
    register.may_sign(signer.number, {"desk"})
    e = register.holder_card(card_no)
    row = key_row(opened.record_id, opened.version, e, opened.document_key,
                  rng or SystemRandom(), tag, trace)
    row["grant"] = {"type": "tss.grant", "v": 1, "record_id": row["record_id"],
                    "version": opened.version, "card": card_no,
                    "card_key": fingerprint(bytes.fromhex(e["enc_key"])),
                    "signer": signer.number, "signer_key": signer.sig_fp}
    row["grant_sig"] = signer.sign(H("TSS1/sign-grant", canon(row["grant"])))
    return row


def access_list(register, opened, rows):
    """Cards the desk has cleared for this version: the signed list in the file
    plus rows with a valid grant. Rows that are neither are ignored (5.5)."""
    cards = {c["card"] for c in opened.contents["seal"]["cards"]}
    for r in rows:
        e = register.cards.get(r["card"])
        if (e and r["record_id"] == opened.record_id.hex()
                and r["version"] == opened.version
                and check_grant(register, r,
                                fingerprint(bytes.fromhex(e["enc_key"])))):
            cards.add(r["card"])
    return sorted(cards)
